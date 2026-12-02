#include "FirmwareUpdater.h"

#if defined(ENABLE_WIFI_CONSOLE) && defined(ENABLE_FIRMWARE_AUTO_UPDATE)

#include <WiFi.h>
#include <HTTPClient.h>
#include <WiFiClientSecure.h>
#include <Update.h>
#include <Preferences.h>

#include "mbedtls/sha256.h"
#include <esp_partition.h>
#include <esp_ota_ops.h>
#include <esp_heap_caps.h>
#include <ctype.h>

#include "BuildInfo.h"
#include "CloudReporter.h"
#include "Mus4Log.h"
#include "RuntimeState.h"
#include "WifiOta.h"
#include "LedStatus.h"

// otaRuntime 定义在主 sketch（MUS4_FW.ino）；这里只读写 windowOpen / inProgress /
// parkGuardActive 三个字段，与 WebConsoleServer.cpp 的用法一致。
extern OtaRuntimeState otaRuntime;
extern WifiRuntimeState wifiRuntime;

namespace mus4update {

namespace {

// ── 配置 ────────────────────────────────────────────────────────────────────
const char* const kUpdateRepo = MUS4_UPDATE_REPO_DEFAULT; // owner/name
const char* const kAssetName = "MUS4_FW.ino.bin";         // Release 资产名约定
const char* const kUserAgent = "MUS4-Firmware-Updater/1.0";
const unsigned long kCheckIntervalMs = 24UL * 60UL * 60UL * 1000UL; // 稳态查新节奏
const unsigned long kFirstCheckDelayMs = 60UL * 1000UL;   // 联网后首查延迟，避开开机拥塞
const unsigned long kTaskPollMs = 1000;                   // worker 空闲轮询节奏
const unsigned long kStallTimeoutMs = 30UL * 1000UL;      // 下载流空闲兜底
const unsigned long kOverrideWaitMs = 2000;               // 手动覆盖时等待后台中止的上限
// GitHub 握手/读取必须短于 loopTask 看门狗（5s）：v1.10.24 实车用
// 10s/15s 超时，网络稍慢就把 core0 阻塞到 TASK_WDT。3s/5s 失败即退避，
// 下次再试，绝不长时间占住 WiFi/LWIP 所在核。
const int kConnectTimeoutMs = 3000;
const int kReadTimeoutMs = 5000;
const int kMaxApiCandidates = 64;                         // releases 数组扫描上限（per_page=10 足够）
const size_t kChunkSize = 1024;                           // 下载块大小（堆上缓冲）
const uint32_t kUpdateTaskStack = 8192;                   // 与 cloud-report 同级（TLS 握手 ~48KB 堆峰值）
const unsigned long kBackoffStepMs = 60UL * 1000UL;       // 检查/下载失败退避步长
const unsigned long kBackoffCapMs = 1800UL * 1000UL;      // 退避封顶 30min：TLS 失败会把
                                                          // 8BIT 池打到见底，必须留足恢复时间
const unsigned long kEarlyWindowMs = 5UL * 60UL * 1000UL; // 开机干净窗口（与 CloudReporter 同款）

// TLS 堆门限（Issue #222，v1.10.23）：与 CloudReporter 完全同款的双档语义。
//   - 开机干净窗口（5min 内）用宽松档 free8≥40KB/max_blk≥34KB（实测开机画像
//     free8≈42–48KB，正好覆盖；worker 首查延迟 60s 就在该窗口内）；
//   - 窗口之后用严格档 free8≥64KB/max_blk≥49KB，只在堆真正健康时握手，
//     避免在长跑碎片堆上把 8BIT 池打到见底（实测宽松档在碎片期导致
//     min_heap8=184B、云端上报一起 -1）。窗口外不满足即零分配跳过，不硬试。
const size_t kHeapFreeFloorBoot = 40 * 1024;
const size_t kHeapMaxBlockFloorBoot = 34 * 1024;
const size_t kHeapFreeFloorStrict = 64 * 1024;
const size_t kHeapMaxBlockFloorStrict = 49 * 1024;

// OTA 分区状态：esp_ota_get_state_partition 的取值里仅这两个视为无效
//（与 WifiOta.cpp cleanupInvalidOtaPartition 的判定一致）。
const uint8_t kAppImageMagic = 0xE9; // ESP image magic（esp_image_format.h 未暴露，硬编码）

/// 一条 release 的下载所需信息（仅 worker 任务持有）。
struct ReleaseInfo {
    String tag;
    String url;
    size_t size = 0;
    String digest; // "sha256:<hex>" 或空（为空时跳过摘要校验）
};

// 与云端上报共享 TLS 锁：查新/下载和心跳不得同时握手，否则双会话会把
// 8BIT 池打穿并触发 TASK_WDT（Issue #222 实车复现）。
class TlsLease {
public:
    TlsLease() { xSemaphoreTake(mus4cloud::sharedTlsMutex(), portMAX_DELAY); }
    ~TlsLease() { xSemaphoreGive(mus4cloud::sharedTlsMutex()); }
};

// ── 状态（s_stateMutex 保护；volatile 标志除外）────────────────────────────
SemaphoreHandle_t s_stateMutex = nullptr;
UpdState s_state = UPD_IDLE;
uint8_t s_percent = 0;
char s_latestTag[24] = "";
char s_stagedTag[24] = "";
char s_error[96] = "";
bool s_channelIsBeta = false;     // NVS "mus4"/upd_channel 的运行时镜像
unsigned long s_lastCheckMs = 0;  // 上次推进检查的时刻（0=尚未查过）
unsigned long s_backoffMs = 0;    // 检查/下载失败退避（60s→120s→300s 封顶），成功清零
bool s_taskStarted = false;

// 原子标志（无锁写、单消费者读）
volatile bool s_forceCheck = false;
volatile bool s_abortRequested = false;
volatile bool s_jobQueued = false; // 已提交给云端 TLS worker，防止重复排队

// 下载目标（仅 worker 任务读写；noteManualOverride 经互斥锁清 g_hasTarget）
ReleaseInfo g_target;
bool g_hasTarget = false;

void stateLock()
{
    xSemaphoreTake(s_stateMutex, portMAX_DELAY);
}

void stateUnlock()
{
    xSemaphoreGive(s_stateMutex);
}

void stateMutexInit()
{
    if (s_stateMutex == nullptr) {
        s_stateMutex = xSemaphoreCreateMutex();
    }
}

void setState(UpdState next)
{
    stateLock();
    s_state = next;
    if (next != UPD_DOWNLOADING) s_percent = 0;
    stateUnlock();
}

UpdState currentState()
{
    stateLock();
    UpdState st = s_state;
    stateUnlock();
    return st;
}

void setError(const String& msg)
{
    stateLock();
    strlcpy(s_error, msg.c_str(), sizeof(s_error));
    s_state = UPD_ERROR;
    stateUnlock();
}

void clearError()
{
    stateLock();
    s_error[0] = '\0';
    stateUnlock();
}

void setPercent(uint8_t pct)
{
    stateLock();
    s_percent = pct;
    stateUnlock();
}

// ── NVS（namespace "mus4"，局部 Preferences 实例，照 MutePreference 模式）──
static void sha256ToHex(const unsigned char digest[32], char out[65])
{
    static const char kHexDigits[] = "0123456789abcdef";
    for (int i = 0; i < 32; i++) {
        out[i * 2] = kHexDigits[digest[i] >> 4];
        out[i * 2 + 1] = kHexDigits[digest[i] & 0x0F];
    }
    out[64] = '\0';
}

// 待装标志的完整身份：目标槽位标签 + 暂存镜像大小 + SHA-256。
// 开机自动安装逐项校验后才允许切槽（Issue #235）。
struct PendingInstallInfo {
    char tag[24] = "";
    char slot[16] = "";
    uint32_t imageSize = 0;
    char shaHex[65] = "";
};

void pendingFlagSet(const char* tag, const char* slotLabel, uint32_t imageSize, const unsigned char sha256[32])
{
    Preferences prefs;
    if (!prefs.begin("mus4", false)) return;
    prefs.putUChar("upd_pending", 1);
    prefs.putString("upd_pending_tag", tag);
    prefs.putString("upd_pending_slot", slotLabel);
    prefs.putUInt("upd_pending_size", imageSize);
    char hex[65];
    sha256ToHex(sha256, hex);
    prefs.putString("upd_pending_sha", hex);
    prefs.end();
}

void pendingFlagClear()
{
    Preferences prefs;
    if (!prefs.begin("mus4", false)) return;
    prefs.putUChar("upd_pending", 0);
    prefs.remove("upd_pending_tag");
    prefs.remove("upd_pending_slot");
    prefs.remove("upd_pending_size");
    prefs.remove("upd_pending_sha");
    prefs.end();
}

bool pendingFlagGet(PendingInstallInfo& out)
{
    Preferences prefs;
    if (!prefs.begin("mus4", true)) return false;
    bool pending = prefs.getUChar("upd_pending", 0) != 0;
    if (pending) {
        strlcpy(out.tag, prefs.getString("upd_pending_tag", "").c_str(), sizeof(out.tag));
        strlcpy(out.slot, prefs.getString("upd_pending_slot", "").c_str(), sizeof(out.slot));
        out.imageSize = prefs.getUInt("upd_pending_size", 0);
        strlcpy(out.shaHex, prefs.getString("upd_pending_sha", "").c_str(), sizeof(out.shaHex));
    }
    prefs.end();
    return pending;
}

// ── 版本比较（容忍 v 前缀与 -后缀，比较 X.Y.Z 三元组）────────────────────
bool semverParse(const char* tag, int out[3])
{
    while (*tag == ' ' || *tag == 'v' || *tag == 'V') tag++;
    int vals[3] = {0, 0, 0};
    int idx = 0;
    bool digits = false;
    for (; *tag; ++tag) {
        if (*tag >= '0' && *tag <= '9') {
            vals[idx] = vals[idx] * 10 + (*tag - '0');
            if (vals[idx] > 99999) return false;
            digits = true;
        } else if (*tag == '.') {
            if (!digits) return false;
            if (++idx > 2) return false;
            digits = false;
        } else {
            break; // 后缀（如 -beta1）忽略：只比较主版本三元组
        }
    }
    if (idx != 2 || !digits) return false;
    out[0] = vals[0];
    out[1] = vals[1];
    out[2] = vals[2];
    return true;
}

/// cand 是否比 cur 更新（任一侧解析失败时保守返回 false）。
bool semverGreater(const char* cand, const char* cur)
{
    int va[3], vb[3];
    if (!semverParse(cand, va)) return false;
    if (!semverParse(cur, vb)) return false;
    for (int i = 0; i < 3; i++) {
        if (va[i] != vb[i]) return va[i] > vb[i];
    }
    return false;
}

// ── 流式 JSON 扫描 ─────────────────────────────────────────────────────────
// 只为拿到 release 对象的 tag_name / prerelease 与平台资产（name==MUS4_FW.ino.bin）
// 的 browser_download_url / size / digest；其余值跳过。全程无大缓冲（GitHub
// /releases 列表可达几十 KB，不能整读进堆）。

// NetworkClientSecure::peek() 在 core 3.3.12 内部走 Stream::timedRead()，
// 该实现无 yield 地忙等 read()，JSON 扫描频繁 peek 时会饿死 idle/loopTask
// 并触发 TASK_WDT（Issue #222 实车复现）。这里用单字节回推 + available()
// 实现非阻塞 peek；等待数据时 vTaskDelay(1) 主动让出 CPU。
class JsonInput {
public:
    explicit JsonInput(Stream& stream) : _stream(stream) {}

    int peek()
    {
        if (_pushback >= 0) return _pushback;
        const unsigned long startMs = millis();
        for (;;) {
            if (_stream.available() > 0) {
                int c = _stream.read();
                if (c >= 0) _pushback = c;
                return c;
            }
            if (millis() - startMs > (unsigned long)kReadTimeoutMs) return -1;
            vTaskDelay(pdMS_TO_TICKS(1));
        }
    }

    int read()
    {
        int c = peek();
        if (c >= 0) _pushback = -1;
        return c;
    }

private:
    Stream& _stream;
    int _pushback = -1;
};

void scanSkipWs(JsonInput& s)
{
    int c;
    while ((c = s.peek()) != -1 && (c == ' ' || c == '\t' || c == '\n' || c == '\r')) {
        s.read();
    }
}

bool scanExpect(JsonInput& s, char c)
{
    scanSkipWs(s);
    return s.read() == c;
}

bool scanReadString(JsonInput& s, String& out, size_t maxLen)
{
    scanSkipWs(s);
    if (s.read() != '"') return false;
    out = "";
    for (;;) {
        int c = s.read();
        if (c == -1) return false;
        if (c == '"') return true;
        if (c == '\\') {
            int e = s.read();
            if (e == -1) return false;
            switch (e) {
                case '"': case '\\': case '/': out += (char)e; break;
                case 'n': out += '\n'; break;
                case 't': out += '\t'; break;
                case 'r': out += '\r'; break;
                case 'b': out += '\b'; break;
                case 'f': out += '\f'; break;
                case 'u': {
                    unsigned code = 0;
                    for (int i = 0; i < 4; i++) {
                        int h = s.read();
                        if (h == -1) return false;
                        int nibble;
                        if (h >= '0' && h <= '9') nibble = h - '0';
                        else if (h >= 'a' && h <= 'f') nibble = h - 'a' + 10;
                        else if (h >= 'A' && h <= 'F') nibble = h - 'A' + 10;
                        else return false;
                        code = (code << 4) | (unsigned)nibble;
                    }
                    if (code < 0x80) out += (char)code; // 非 ASCII 在 tag/url 中不会出现，容忍性丢弃
                    break;
                }
                default: return false;
            }
            continue;
        }
        out += (char)c;
        if (out.length() > maxLen) return false;
    }
}

/// 跳过任意 JSON 值（string/number/literal/object/array），depth 限制防失控。
bool scanSkipValue(JsonInput& s, int depth = 0)
{
    scanSkipWs(s);
    int c = s.peek();
    if (c == -1) return false;
    if (c == '"') {
        String tmp;
        return scanReadString(s, tmp, 4096);
    }
    if (c == '{' || c == '[') {
        if (depth > 6) return false;
        const char close = (c == '{') ? '}' : ']';
        s.read();
        scanSkipWs(s);
        if (s.peek() == close) {
            s.read();
            return true;
        }
        for (;;) {
            if (close == '}') {
                if (!scanExpect(s, '"')) return false;
                String key;
                if (!scanReadString(s, key, 256)) return false;
                if (!scanExpect(s, ':')) return false;
            }
            if (!scanSkipValue(s, depth + 1)) return false;
            scanSkipWs(s);
            int d = s.read();
            if (d == ',') continue;
            if (d == close) return true;
            return false;
        }
    }
    // 数字 / true / false / null：读到分隔符为止（peek 不消耗分隔符，留给上层）
    for (;;) {
        c = s.peek();
        if (c == -1) return false;
        if (c == ',' || c == '}' || c == ']') return true;
        s.read();
    }
}

bool scanReadNumber(JsonInput& s, long& out)
{
    scanSkipWs(s);
    bool any = false;
    long v = 0;
    for (;;) {
        int c = s.peek();
        if (c >= '0' && c <= '9') {
            v = v * 10 + (c - '0');
            s.read();
            any = true;
        } else {
            break;
        }
    }
    if (!any) return false;
    out = v;
    return true;
}

/// 扫描 assets 数组，捕获平台资产（name==kAssetName）的下载信息。
bool scanAssetsArray(JsonInput& s, ReleaseInfo& out, bool& assetFound)
{
    if (!scanExpect(s, '[')) return false;
    scanSkipWs(s);
    if (s.peek() == ']') {
        s.read();
        return true;
    }
    for (;;) {
        bool inAsset = false;
        if (!scanExpect(s, '{')) return false;
        scanSkipWs(s);
        if (s.peek() == '}') {
            s.read();
        } else {
            for (;;) {
                if (!scanExpect(s, '"')) return false;
                String key;
                if (!scanReadString(s, key, 64)) return false;
                if (!scanExpect(s, ':')) return false;
                scanSkipWs(s);
                if (key == "name") {
                    String name;
                    if (!scanReadString(s, name, 128)) return false;
                    inAsset = (name == kAssetName);
                } else if (key == "browser_download_url") {
                    String url;
                    if (!scanReadString(s, url, 256)) return false;
                    if (inAsset) out.url = url;
                } else if (key == "size") {
                    long sizeVal = 0;
                    if (!scanReadNumber(s, sizeVal)) return false;
                    if (inAsset) out.size = (size_t)sizeVal;
                } else if (key == "digest") {
                    String digest;
                    if (!scanReadString(s, digest, 96)) return false;
                    if (inAsset) out.digest = digest;
                } else {
                    if (!scanSkipValue(s)) return false;
                }
                scanSkipWs(s);
                int d = s.read();
                if (d == ',') continue;
                if (d == '}') break;
                return false;
            }
        }
        scanSkipWs(s);
        int d = s.read();
        if (d == ',') continue;
        if (d == ']') return true;
        return false;
    }
}

/// 扫描单个 release 对象（当前位置在 '{'）。
bool scanReleaseObject(JsonInput& s, ReleaseInfo& out, bool& isPrerelease, bool& assetFound)
{
    if (!scanExpect(s, '{')) return false;
    scanSkipWs(s);
    if (s.peek() == '}') {
        s.read();
        return true;
    }
    for (;;) {
        if (!scanExpect(s, '"')) return false;
        String key;
        if (!scanReadString(s, key, 64)) return false;
        if (!scanExpect(s, ':')) return false;
        scanSkipWs(s);
        if (key == "tag_name") {
            if (!scanReadString(s, out.tag, 32)) return false;
        } else if (key == "prerelease") {
            int c = s.peek();
            if (c == 't') {
                isPrerelease = true;
            } else if (c == 'f') {
                isPrerelease = false;
            } else {
                return false;
            }
            if (!scanSkipValue(s)) return false;
        } else if (key == "assets") {
            if (!scanAssetsArray(s, out, assetFound)) return false;
        } else {
            if (!scanSkipValue(s)) return false;
        }
        scanSkipWs(s);
        int d = s.read();
        if (d == ',') continue;
        if (d == '}') return true;
        return false;
    }
}

/// Beta 渠道：扫描 releases 数组，取「带平台资产的 prerelease 中 semver 最新」。
///（GitHub 列表按 created_at 排序，重发布的 draft 会保持旧 created_at，
/// 因此必须按 tag 排序 —— gym-donkeycar simulator_updater 的同一教训。）
bool scanReleasesArray(JsonInput& s, ReleaseInfo& best, bool& foundAny)
{
    if (!scanExpect(s, '[')) return false;
    scanSkipWs(s);
    if (s.peek() == ']') {
        s.read();
        return true;
    }
    int scanned = 0;
    for (;;) {
        ReleaseInfo info;
        bool pre = false;
        bool assetFound = false;
        if (!scanReleaseObject(s, info, pre, assetFound)) return false;
        scanned++;
        if (pre && assetFound && !info.tag.isEmpty() && !info.url.isEmpty()) {
            if (!foundAny || semverGreater(info.tag.c_str(), best.tag.c_str())) {
                best = info;
            }
            foundAny = true;
        }
        if (scanned >= kMaxApiCandidates) return false;
        scanSkipWs(s);
        int d = s.read();
        if (d == ',') continue;
        if (d == ']') return true;
        return false;
    }
}

// ── 槽位校验（/api/update-install 与开机自动安装共用）────────────────────
const esp_partition_t* stagedTargetPartition()
{
    const esp_partition_t* running = esp_ota_get_running_partition();
    const esp_partition_t* next = esp_ota_get_next_update_partition(running);
    if (next == nullptr || next == running) return nullptr;
    return next;
}

bool stagedSlotImageValid(const esp_partition_t* next, esp_ota_img_states_t* stateOut = nullptr)
{
    esp_ota_img_states_t state = ESP_OTA_IMG_VALID;
    esp_err_t err = esp_ota_get_state_partition(next, &state);
    if (stateOut != nullptr) *stateOut = state;
    if (err != ESP_OK) return false;
    if (state == ESP_OTA_IMG_INVALID || state == ESP_OTA_IMG_ABORTED) return false;
    uint8_t magic = 0;
    if (esp_partition_read(next, 0, &magic, 1) != ESP_OK) return false;
    return magic == kAppImageMagic;
}

// 计算 OTA 槽位前 imageSize 字节的 SHA-256（小写十六进制）。开机自动安装用
// 它校验槽位镜像与待装标志记录的身份一致；读取失败返回 false（Issue #235）。
static bool sha256OfSlot(const esp_partition_t* part, uint32_t imageSize, char hexOut[65])
{
    mbedtls_sha256_context sha;
    mbedtls_sha256_init(&sha);
    mbedtls_sha256_starts(&sha, 0);
    uint8_t buf[1024];
    uint32_t remaining = imageSize;
    uint32_t off = 0;
    bool ok = true;
    while (remaining > 0) {
        size_t chunk = remaining > sizeof(buf) ? sizeof(buf) : (size_t)remaining;
        if (esp_partition_read(part, off, buf, chunk) != ESP_OK) {
            ok = false;
            break;
        }
        mbedtls_sha256_update(&sha, buf, chunk);
        off += (uint32_t)chunk;
        remaining -= (uint32_t)chunk;
    }
    if (ok) {
        unsigned char digest[32];
        mbedtls_sha256_finish(&sha, digest);
        sha256ToHex(digest, hexOut);
    }
    mbedtls_sha256_free(&sha);
    return ok;
}

// ── 网络动作（只在 worker 上下文执行）──────────────────────────────────────
enum FetchOutcome {
    FETCH_OK = 0,
    FETCH_HTTP_ERROR,
    FETCH_PARSE_ERROR,
    FETCH_LOW_HEAP,
};

bool heapGateOk()
{
    size_t free8 = heap_caps_get_free_size(MALLOC_CAP_8BIT);
    size_t maxBlk = heap_caps_get_largest_free_block(MALLOC_CAP_8BIT);
    // 开机干净窗口用宽松档抢首查窗口，窗口后用严格档防碎片期硬握手。
    const bool strict = millis() >= kEarlyWindowMs;
    const size_t freeFloor = strict ? kHeapFreeFloorStrict : kHeapFreeFloorBoot;
    const size_t maxFloor = strict ? kHeapMaxBlockFloorStrict : kHeapMaxBlockFloorBoot;
    if (free8 < freeFloor || maxBlk < maxFloor) {
        mus4Logf("ota", "update skipped low heap%s free8=%u max_blk=%u",
                 strict ? " (strict)" : "", (unsigned)free8, (unsigned)maxBlk);
        return false;
    }
    return true;
}

void bumpBackoff()
{
    s_backoffMs = s_backoffMs == 0 ? kBackoffStepMs : (s_backoffMs * 2 > kBackoffCapMs ? kBackoffCapMs : s_backoffMs * 2);
}

/// 查询 GitHub Releases（stable=releases/latest；beta=最新 prerelease）。
FetchOutcome fetchReleaseInfo(bool beta, ReleaseInfo& out, bool& foundAny, int* httpCodeOut)
{
    foundAny = false;
    TlsLease tlsLease;
    // 必须在拿到共享锁后重新测堆：等待云端握手期间堆可能已被消耗/碎化。
    if (!heapGateOk()) return FETCH_LOW_HEAP;
    // HTTPClient 的 connect timeout 不覆盖 lwIP getaddrinfo；单独解析并记录，
    // 区分 DNS 失败与 TLS/HTTP 失败（Issue #222 实车诊断）。
    IPAddress apiIp;
    int dnsOk = WiFi.hostByName("api.github.com", apiIp);
    mus4Logf("ota", "update dns=%d ip=%s", dnsOk, apiIp.toString().c_str());
    if (!dnsOk) {
        if (httpCodeOut != nullptr) *httpCodeOut = -2;
        return FETCH_HTTP_ERROR;
    }
    // 一次性 TCP 连通性诊断：区分路由器禁止出站与 TLS/堆问题。
    static bool tcpProbed = false;
    if (!tcpProbed) {
        tcpProbed = true;
        WiFiClient probe443;
        WiFiClient probe80;
        int ok443 = probe443.connect("api.github.com", 443, 3000);
        probe443.stop();
        int ok80 = probe80.connect("api.github.com", 80, 3000);
        probe80.stop();
        mus4Logf("ota", "update tcp443=%d tcp80=%d", ok443, ok80);
    }
    // TLS 会话每次新建、用完即弃（v1.10.17 经验：不跨跳复用 keep-alive）
    WiFiClientSecure client;
    client.setInsecure();
    HTTPClient http;
    String url = String("https://api.github.com/repos/") + kUpdateRepo +
                 (beta ? "/releases?per_page=10" : "/releases/latest");
    if (!http.begin(client, url)) {
        return FETCH_HTTP_ERROR;
    }
    http.addHeader("User-Agent", kUserAgent);
    http.addHeader("Accept", "application/vnd.github+json");
    http.setFollowRedirects(HTTPC_STRICT_FOLLOW_REDIRECTS);
    http.setConnectTimeout(kConnectTimeoutMs);
    http.setTimeout(kReadTimeoutMs);
    yield();
    int code = http.GET();
    yield();
    if (httpCodeOut != nullptr) *httpCodeOut = code;
    if (code != 200) {
        http.end();
        return FETCH_HTTP_ERROR;
    }
    Stream* body = http.getStreamPtr();
    if (body == nullptr) {
        http.end();
        return FETCH_PARSE_ERROR;
    }
    bool ok;
    JsonInput input(*body);
    if (beta) {
        ok = scanReleasesArray(input, out, foundAny);
    } else {
        bool pre = false;
        bool assetFound = false;
        ok = scanReleaseObject(input, out, pre, assetFound);
        foundAny = ok && assetFound && !out.tag.isEmpty() && !out.url.isEmpty();
    }
    http.end();
    return ok ? FETCH_OK : FETCH_PARSE_ERROR;
}

/// 把 NVS 待装标志还原成 staged 状态（开机/重启后内存态丢失时的恢复路径）。
/// 返回 true 表示状态已恢复为 STAGED。
bool restoreStagedFromNvs()
{
    PendingInstallInfo pending;
    if (!pendingFlagGet(pending)) return false;
    const esp_partition_t* next = stagedTargetPartition();
    if (next == nullptr || !stagedSlotImageValid(next)) {
        pendingFlagClear(); // 槽位已失效（如被手动 OTA 覆盖）：标志作废
        return false;
    }
    // 与开机自动安装同款身份校验：槽位标签 + 镜像摘要任一不符即作废（Issue #235）
    if (pending.slot[0] == '\0' || strcmp(next->label, pending.slot) != 0) {
        pendingFlagClear();
        return false;
    }
    char slotSha[65];
    if (pending.imageSize == 0 || pending.imageSize > next->size || pending.shaHex[0] == '\0' ||
        !sha256OfSlot(next, pending.imageSize, slotSha) || strcmp(slotSha, pending.shaHex) != 0) {
        pendingFlagClear();
        return false;
    }
    if (!semverGreater(pending.tag, MUS4_FIRMWARE_VERSION)) {
        // 暂存版本不比当前新（例如手动刷入更新固件后标志残留）：作废
        pendingFlagClear();
        return false;
    }
    stateLock();
    strlcpy(s_stagedTag, pending.tag, sizeof(s_stagedTag));
    s_state = UPD_STAGED;
    stateUnlock();
    return true;
}

// ── worker 主流程 ──────────────────────────────────────────────────────────

/// 一次查新：拉取渠道最新 release，比较版本，必要时设置下载目标。
void doCheck()
{
    setState(UPD_CHECKING);
    clearError();
    // 已有暂存镜像时先恢复内存态（重启后首次检查走这里，避免重复下载）
    bool stagedRestored = restoreStagedFromNvs();

    bool beta = s_channelIsBeta;
    ReleaseInfo info;
    bool foundAny = false;
    int httpCode = 0;
    FetchOutcome outcome = fetchReleaseInfo(beta, info, foundAny, &httpCode);
    s_lastCheckMs = millis();
    if (outcome == FETCH_LOW_HEAP) {
        bumpBackoff();
        stateLock();
        strlcpy(s_error, "low heap, will retry", sizeof(s_error));
        // 已恢复的 STAGED 状态不能被冲掉（用户还要点「重启安装」）
        if (!stagedRestored) s_state = UPD_IDLE;
        stateUnlock();
        return;
    }
    if (outcome != FETCH_OK) {
        bumpBackoff();
        String msg;
        if (outcome == FETCH_HTTP_ERROR) {
            if (httpCode == -2) {
                msg = "GitHub dns failed";
            } else if (httpCode == 403 || httpCode == 429) {
                msg = String("GitHub rate limited (") + httpCode + ")";
            } else {
                msg = String("GitHub http ") + httpCode;
            }
        } else {
            msg = "unexpected GitHub response";
        }
        // 检查失败只记错误与日志；已有暂存镜像时保持 STAGED（安装比报错重要）
        if (!stagedRestored) {
            setError(msg);
        }
        mus4Logf("ota", "update check failed: %s%s",
                 msg.c_str(), stagedRestored ? " (staged update kept)" : "");
        return;
    }
    s_backoffMs = 0;
    if (!foundAny) {
        stateLock();
        s_latestTag[0] = '\0';
        if (!stagedRestored) s_state = UPD_IDLE;
        stateUnlock();
        if (!stagedRestored) setError("no release asset for this channel");
        return;
    }
    stateLock();
    strlcpy(s_latestTag, info.tag.c_str(), sizeof(s_latestTag));
    stateUnlock();

    if (stagedRestored && s_stagedTag[0] != '\0' && strcmp(s_stagedTag, info.tag.c_str()) == 0) {
        // 暂存镜像就是渠道最新版：保持 STAGED，无需重新下载
        g_hasTarget = false;
        setState(UPD_STAGED);
        mus4Logf("ota", "staged %s already matches latest (channel=%s)", info.tag.c_str(), beta ? "beta" : "stable");
        return;
    }
    if (semverGreater(info.tag.c_str(), MUS4_FIRMWARE_VERSION)) {
        stateLock();
        g_target = info;
        g_hasTarget = true;
        s_state = UPD_AVAILABLE;
        stateUnlock();
        mus4Logf("ota", "update available: %s -> %s (channel=%s)",
                 MUS4_FIRMWARE_VERSION, info.tag.c_str(), beta ? "beta" : "stable");
    } else {
        g_hasTarget = false;
        setState(UPD_IDLE);
        mus4Logf("ota", "up to date: %s (latest %s)", MUS4_FIRMWARE_VERSION, info.tag.c_str());
    }
}

/// 下载结果分类：DONE=已暂存；BUSY=槽位/窗口忙（不退避，下轮重试）；FAILED=失败（退避）。
enum StageOutcome { STAGE_DONE = 0, STAGE_BUSY, STAGE_FAILED };

// 在状态锁内快照下载目标。noteManualOverride 会清 g_hasTarget/g_target，
// worker 必须在锁内取副本，避免下载期间引用的 String 被并发清空（Issue #238）。
static bool takeDownloadTargetSnapshot(ReleaseInfo& out)
{
    stateLock();
    bool ok = g_hasTarget;
    if (ok) out = g_target;
    stateUnlock();
    return ok;
}

StageOutcome downloadAndStageImage(const ReleaseInfo& target)
{
    const esp_partition_t* running = esp_ota_get_running_partition();
    const esp_partition_t* next = esp_ota_get_next_update_partition(running);
    if (next == nullptr || next == running) {
        setError("no OTA slot available");
        return STAGE_FAILED;
    }
    // 互斥语义区分「窗口开放/监听」与「实际上传中」：真实上传（inProgress）必让；
    // 普通手动 OTA 窗口也保持让位。DEV 模式的常驻窗口只是保持监听，不再阻塞
    // 后台自动下载（Issue #236）；上传真正开始时会置 inProgress，下载循环内的
    // inProgress 检查仍保证与真实 OTA 上传互斥。
    if (otaRuntime.inProgress || (otaRuntime.windowOpen && !wifiRuntime.devModeEnabled)) {
        return STAGE_BUSY; // 本轮不抢，状态保持 AVAILABLE 下轮再试
    }

    setState(UPD_DOWNLOADING);
    setPercent(0);
    clearError();
    // 下载写闪存期间强制 Park Locked + OTA 故障灯效（与手动 OTA 传输同约定）；
    // 不设 os.inProgress —— middleware 不会对 Web Console 其它请求回 503。
    otaRuntime.parkGuardActive = true;
    forceWifiOtaParkLocked();
    startLedOtaGlitch();

    StageOutcome outcome = STAGE_FAILED;
    String errMsg;
    bool aborted = false;
    // 防御：上次异常退出可能残留 Update 会话（同 handleWifiWebUpdateUpload 的兜底）
    if (Update.isRunning()) Update.abort();

    size_t total = target.size;
    if (!Update.begin(total > 0 ? total : UPDATE_SIZE_UNKNOWN)) {
        errMsg = String("begin failed: ") + Update.errorString();
    } else {
        TlsLease tlsLease;
        WiFiClientSecure client;
        client.setInsecure();
        HTTPClient http;
        if (!http.begin(client, target.url)) {
            errMsg = "asset http begin failed";
        } else {
            http.addHeader("User-Agent", kUserAgent);
            http.addHeader("Accept", "application/octet-stream");
            http.setFollowRedirects(HTTPC_STRICT_FOLLOW_REDIRECTS);
            http.setConnectTimeout(kConnectTimeoutMs);
            http.setTimeout(kReadTimeoutMs);
            yield();
    int code = http.GET();
    yield();
            if (code != 200) {
                errMsg = String("asset download http ") + code;
            } else {
                long serverLen = http.getSize();
                if (total == 0 && serverLen > 0) total = (size_t)serverLen;
                Stream* in = http.getStreamPtr();
                uint8_t* buf = (uint8_t*)malloc(kChunkSize);
                if (buf == nullptr) {
                    errMsg = "no heap for download buffer";
                } else {
                    mbedtls_sha256_context sha;
                    mbedtls_sha256_init(&sha);
                    mbedtls_sha256_starts(&sha, 0);
                    size_t written = 0;
                    uint8_t lastPct = 255;
                    unsigned long lastDataMs = millis();
                    for (;;) {
                        if (s_abortRequested) {
                            aborted = true;
                            break;
                        }
                        if (otaRuntime.inProgress) {
                            aborted = true;
                            errMsg = "cancelled (OTA window busy)";
                            break;
                        }
                        int avail = in->available();
                        if (avail > 0) {
                            size_t want = (size_t)avail < kChunkSize ? (size_t)avail : kChunkSize;
                            size_t n = in->readBytes(buf, want);
                            if (n == 0) {
                                errMsg = "asset read failed";
                                break;
                            }
                            if (Update.write(buf, (size_t)n) != (size_t)n) {
                                errMsg = String("flash write failed: ") + Update.errorString();
                                break;
                            }
                            mbedtls_sha256_update(&sha, buf, (size_t)n);
                            written += (size_t)n;
                            if (total > 0) {
                                uint8_t pct = (uint8_t)((written * 100ULL) / total);
                                if (pct > 100) pct = 100;
                                if (pct != lastPct) {
                                    lastPct = pct;
                                    setPercent(pct);
                                }
                            }
                            scanLedOtaGlitch(); // 每块推进一步故障灯效（与手动 OTA 一致）
                            lastDataMs = millis();
                            yield(); // 让出 CPU，避免长时间写 Flash 触发 Task WDT
                            continue;
                        }
                        if (total > 0 && written >= total) break; // 下载完成
                        if (avail < 0) {
                            errMsg = "connection closed early";
                            break;
                        }
                        if (millis() - lastDataMs > kStallTimeoutMs) {
                            errMsg = "download stalled";
                            break;
                        }
                        vTaskDelay(pdMS_TO_TICKS(10));
                    }

                    if (!aborted && errMsg.length() == 0 && total > 0 && written != total) {
                        errMsg = String("size mismatch: got ") + written + ", expected " + total;
                    }

                    // 流式下载全程算 SHA-256：成功路径既用于 release digest 校验，
                    // 也随待装标志记录槽位镜像身份（Issue #235）。
                    unsigned char computedSha[32] = {0};
                    if (!aborted && errMsg.length() == 0) {
                        mbedtls_sha256_finish(&sha, computedSha);
                    }

                    if (!aborted && errMsg.length() == 0 && !target.digest.isEmpty()) {
                        // 仅接受 "sha256:<hex>" 形式（gym-donkeycar 同约定），不匹配即拒绝
                        const String prefix = "sha256:";
                        if (target.digest.length() == prefix.length() + 64 &&
                            target.digest.startsWith(prefix)) {
                            char hex[65];
                            sha256ToHex(computedSha, hex);
                            for (int i = 0; i < 64 && errMsg.length() == 0; i++) {
                                if (hex[i] != (char)tolower(target.digest[prefix.length() + i])) {
                                    errMsg = "sha256 mismatch (release digest)";
                                }
                            }
                        } else {
                            errMsg = "asset digest format invalid, refusing";
                        }
                    }
                    mbedtls_sha256_free(&sha);
                    free(buf);

                    if (!aborted && errMsg.length() == 0) {
                        if (!Update.end(true)) {
                            errMsg = String("end failed: ") + Update.errorString();
                            if (Update.isRunning()) Update.abort();
                        } else {
                            // Update.end(true) 已把启动标志指到新写入的对面槽位；补种语义
                            // 立刻拨回当前运行槽位——镜像落盘但本次不启动它、不重启。
                            // 拨回失败时先重试一次；仍失败则启动标志指向新镜像，下次任何
                            // 重启都会直接进入新固件（等效提前安装，高显著度告警，#183 同场景）。
                            esp_err_t bootFlagErr = esp_ota_set_boot_partition(running);
                            if (bootFlagErr != ESP_OK) {
                                vTaskDelay(pdMS_TO_TICKS(10)); // NVS 瞬时异常：稍候重试一次
                                bootFlagErr = esp_ota_set_boot_partition(running);
                            }
                            if (bootFlagErr != ESP_OK) {
                                mus4LogLine("ota",
                                            "SEED BOOTFLAG RESTORE FAILED: next reboot boots the staged firmware directly");
                            } else {
                                mus4Logf("ota", "staged %s to %s (seed mode), waiting for install",
                                         target.tag.c_str(), next->label);
                            }
                            pendingFlagSet(target.tag.c_str(), next->label, (uint32_t)written, computedSha);
                            stateLock();
                            strlcpy(s_stagedTag, target.tag.c_str(), sizeof(s_stagedTag));
                            s_state = UPD_STAGED;
                            stateUnlock();
                            g_hasTarget = false;
                            outcome = STAGE_DONE;
                        }
                    }
                }
            }
            http.end();
        }
    }

    stopLedOtaGlitch(); // 无论成败归还状态灯
    otaRuntime.parkGuardActive = false;
    if (aborted) {
        if (Update.isRunning()) Update.abort();
        if (errMsg.length() == 0) errMsg = "cancelled (manual override)";
        mus4Logf("ota", "background download cancelled: %s", errMsg.c_str());
        setState(UPD_IDLE); // 手动镜像优先，静默退出；下次检查重新评估
        return STAGE_BUSY;
    }
    if (errMsg.length() > 0) {
        if (Update.isRunning()) Update.abort();
        setError(errMsg);
        mus4Logf("ota", "background download failed: %s", errMsg.c_str());
        return STAGE_FAILED;
    }
    return outcome;
}

bool updateDue()
{
    unsigned long now = millis();
    if (s_forceCheck) {
        s_forceCheck = false;
        return true;
    }
    if (s_lastCheckMs == 0) return now >= kFirstCheckDelayMs;
    unsigned long interval = s_backoffMs > 0 ? s_backoffMs : kCheckIntervalMs;
    return (now - s_lastCheckMs) >= interval;
}

void runUpdateJobOnce()
{
    if (s_abortRequested) s_abortRequested = false;
    doCheck();
    ReleaseInfo target;
    if (takeDownloadTargetSnapshot(target) && currentState() == UPD_AVAILABLE) {
        StageOutcome outcome = downloadAndStageImage(target);
        if (outcome == STAGE_FAILED) {
            // 失败退避后重查重下；AVAILABLE 状态保留，用户也可手动「立即检查」
            s_lastCheckMs = millis();
            bumpBackoff();
            setState(UPD_AVAILABLE);
        }
    }
}

// 仅在云端未启用时使用的回退 worker；正常固件 ENABLE_CLOUD_REPORT 开启，
// 查新/下载交给云端 TLS worker，避免额外 8KB 任务栈压垮 TLS 堆。
void firmwareUpdateTask(void*)
{
    for (;;) {
        vTaskDelay(pdMS_TO_TICKS(kTaskPollMs));
        if (WiFi.status() != WL_CONNECTED) continue;
        if (updateDue()) {
            runUpdateJobOnce();
            continue;
        }
        ReleaseInfo target;
        if (takeDownloadTargetSnapshot(target) && currentState() == UPD_AVAILABLE) {
            StageOutcome outcome = downloadAndStageImage(target);
            if (outcome == STAGE_FAILED) {
                s_lastCheckMs = millis();
                bumpBackoff();
                setState(UPD_AVAILABLE);
            }
        }
    }
}

}  // namespace

// ── 公开 API ────────────────────────────────────────────────────────────────

void runFirmwareUpdateJob()
{
    runUpdateJobOnce();
    s_jobQueued = false;
}

void loadUpdateChannelPreference()
{
    stateMutexInit();
    Preferences prefs;
    if (!prefs.begin("mus4", true)) return;
    String channel = prefs.getString("upd_channel", "stable");
    prefs.end();
    s_channelIsBeta = (channel == "beta");
}

const char* updateChannelName()
{
    return s_channelIsBeta ? "beta" : "stable";
}

bool saveUpdateChannelPreference(const char* channel)
{
    if (channel == nullptr) return false;
    bool beta;
    if (strcmp(channel, "stable") == 0) beta = false;
    else if (strcmp(channel, "beta") == 0) beta = true;
    else return false;
    stateLock();
    Preferences prefs;
    if (!prefs.begin("mus4", false)) {
        stateUnlock();
        return false;
    }
    size_t written = prefs.putString("upd_channel", channel);
    prefs.end();
    if (written == 0) {
        stateUnlock();
        return false;
    }
    s_channelIsBeta = beta;
    s_stagedTag[0] = '\0'; // 渠道变了，staged 内存态不再可靠（NVS 标志仍由槽位校验兜底）
    stateUnlock();
    s_forceCheck = true; // 切渠道立即重新检查
    return true;
}

UpdStatus getFirmwareUpdateStatus()
{
    UpdStatus st;
    stateLock();
    st.state = s_state;
    st.percent = s_percent;
    strlcpy(st.latestTag, s_latestTag, sizeof(st.latestTag));
    strlcpy(st.stagedTag, s_stagedTag, sizeof(st.stagedTag));
    strlcpy(st.error, s_error, sizeof(st.error));
    stateUnlock();
    return st;
}

void requestFirmwareUpdateCheck()
{
    s_forceCheck = true;
}

bool hasStagedFirmwareUpdate()
{
    if (currentState() == UPD_STAGED) return true;
    PendingInstallInfo info;
    return pendingFlagGet(info);
}

bool applyStagedFirmwareInstall()
{
    if (!hasStagedFirmwareUpdate()) return false;
    const esp_partition_t* next = stagedTargetPartition();
    if (next == nullptr) return false;
    esp_ota_img_states_t state = ESP_OTA_IMG_VALID;
    if (!stagedSlotImageValid(next, &state)) {
        mus4Logf("ota", "install refused: staged slot %s invalid (state=%d)", next->label, state);
        pendingFlagClear();
        return false;
    }
    if (esp_ota_set_boot_partition(next) != ESP_OK) {
        mus4LogLine("ota", "install failed: cannot set boot partition");
        return false;
    }
    pendingFlagClear();
    mus4Logf("ota", "install: boot flag -> %s, restarting", next->label);
    return true;
}

void updateFirmwareUpdater()
{
    if (WiFi.status() != WL_CONNECTED) return;
    if (WiFi.localIP() == IPAddress(0, 0, 0, 0)) return;

    if (mus4cloud::isConfigured()) {
        // 正常路径：复用云端 TLS worker 的 8KB 任务栈。独立 update worker 的
        // 8KB 栈会把 8BIT 池从 ~49.7KB 压到 ~41.7KB，低于 TLS 握手峰值，
        // 导致 DNS 成功但握手必败（Issue #222 实车取证）。
        if (s_jobQueued) return;
        if (updateDue()) {
            s_jobQueued = true;
            mus4cloud::requestTlsJob(runFirmwareUpdateJob);
            mus4Logf("ota", "update job queued (repo=%s channel=%s)",
                     kUpdateRepo, updateChannelName());
        }
        return;
    }

    // 云端未启用时的回退路径：独立 worker（core1/priority0，低于控制 loop）。
    if (s_taskStarted) return;
    if (xTaskCreatePinnedToCore(firmwareUpdateTask, "ota-update", kUpdateTaskStack,
                                nullptr, 0, nullptr, 1) == pdPASS) {
        s_taskStarted = true;
        mus4Logf("ota", "auto update worker armed (repo=%s channel=%s)",
                 kUpdateRepo, updateChannelName());
    } else {
        mus4LogLine("ota", "auto update worker create failed, will retry");
    }
}

bool consumePendingBootInstall()
{
    PendingInstallInfo pending;
    if (!pendingFlagGet(pending)) return false;
    const esp_partition_t* next = stagedTargetPartition();
    if (next == nullptr) {
        pendingFlagClear();
        return false;
    }
    esp_ota_img_states_t state = ESP_OTA_IMG_VALID;
    if (!stagedSlotImageValid(next, &state)) {
        mus4Logf("ota", "auto-install: staged slot %s invalid (state=%d), flag cleared",
                 next->label, state);
        pendingFlagClear();
        return false;
    }
    // 待装标志绑定槽位身份与镜像摘要（Issue #235）：身份缺失（旧版残留标志）
    // 或与对面槽现状不符（槽位被其它刷写路径覆盖）一律作废，不切槽。
    if (pending.slot[0] == '\0' || strcmp(next->label, pending.slot) != 0) {
        mus4Logf("ota", "auto-install: pending slot '%s' != %s, flag cleared",
                 pending.slot, next->label);
        pendingFlagClear();
        return false;
    }
    if (pending.imageSize == 0 || pending.imageSize > next->size || pending.shaHex[0] == '\0') {
        mus4Logf("ota", "auto-install: pending image identity missing/invalid (size=%u), flag cleared",
                 (unsigned)pending.imageSize);
        pendingFlagClear();
        return false;
    }
    char slotSha[65];
    if (!sha256OfSlot(next, pending.imageSize, slotSha)) {
        mus4Logf("ota", "auto-install: slot hash failed, flag cleared");
        pendingFlagClear();
        return false;
    }
    if (strcmp(slotSha, pending.shaHex) != 0) {
        mus4Logf("ota", "auto-install: slot digest mismatch (slot was overwritten), flag cleared");
        pendingFlagClear();
        return false;
    }
    if (!semverGreater(pending.tag, MUS4_FIRMWARE_VERSION)) {
        // 暂存版本不比当前新（如手动刷过更新固件）：标志作废，照常启动
        pendingFlagClear();
        return false;
    }
    if (esp_ota_set_boot_partition(next) != ESP_OK) {
        mus4LogLine("ota", "auto-install: set boot failed, keep running");
        pendingFlagClear();
        return false;
    }
    pendingFlagClear(); // 标志消费掉：新固件启动后不再重复切换
    mus4Logf("ota", "auto-install: boot flag -> %s (staged %s), restarting once",
             next->label, pending.tag);
    return true;
}

bool noteManualOverride()
{
    // 后台下载让位：手动 OTA / 手动切槽优先。下载中置中止标志并最多等 2s。
    // 超时后 worker 仍在下（如 Flash 写卡死）则拒绝手动操作并保持 g_target
    // 原样——绝不清空 worker 仍在使用的目标引用（Issue #238）。
    if (currentState() == UPD_DOWNLOADING) {
        s_abortRequested = true;
        unsigned long waitStart = millis();
        while (currentState() == UPD_DOWNLOADING && millis() - waitStart < kOverrideWaitMs) {
            vTaskDelay(pdMS_TO_TICKS(10));
        }
        if (currentState() == UPD_DOWNLOADING) {
            mus4LogLine("ota", "manual override refused: background download still running");
            return false;
        }
    }
    stateLock();
    s_abortRequested = true; // worker 下一拍消费
    g_hasTarget = false;
    g_target = ReleaseInfo();
    s_stagedTag[0] = '\0';
    if (s_state == UPD_STAGED || s_state == UPD_AVAILABLE || s_state == UPD_ERROR) {
        s_state = UPD_IDLE;
        s_error[0] = '\0';
    }
    stateUnlock();
    pendingFlagClear(); // 手动镜像优先，清掉待装标志
    return true;
}

}  // namespace mus4update

#endif  // ENABLE_WIFI_CONSOLE && ENABLE_FIRMWARE_AUTO_UPDATE
