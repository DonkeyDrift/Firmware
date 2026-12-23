#include "WebConsoleServer.h"
#include "HostIp.h"

#ifdef ENABLE_WIFI_CONSOLE

#include "JsonUtil.h"
#include "Mus4Log.h"
#include "BuildInfo.h"
#include "LoopDiagnostics.h"
#include "MutePreference.h"
#include "LedBlinkPreference.h"
#include "LedStatus.h"
#include "SharedTypes.h"
#include "StringPrint.h"
#include "WebConsoleAssets.h"
#include "WebConsoleFavicon.h"
#include "WebLogBuffer.h"
#include "WifiConsoleTypes.h"
#include "WirelessConsole.h"
#include "JoystickCalibration.h"
#include "WifiIdentity.h"
#include "WifiManager.h"
#include "WifiOta.h"
#include "FirmwareUpdater.h"
#include "WifiStaConfig.h"
#include "WifiStaHistory.h"
#include "DriftAssist.h"

#include <WebServer.h>
#include <WiFi.h>
#include <Update.h>
#include <Preferences.h>
#include <esp_ota_ops.h>
#include <esp_partition.h>
#include <esp_system.h>
#include <errno.h>
#include <lwip/sockets.h>

// Hardware/framework globals defined in MUS4_FW.ino
// wifiWebServer 的 Mus4WebServer 类型与实例定义见 WebConsoleServer.h / 主 sketch。

// Runtime state aggregates defined in MUS4_FW.ino
extern WifiRuntimeState wifiRuntime;
extern OtaRuntimeState otaRuntime;
extern bool& wifiStaApplyFromAp;
extern uint8_t& wifiStaTargetChannel;

// Wi-Fi runtime state aliases (kept in MUS4_FW.ino via reference aliases)
#define ws wifiRuntime
#define os otaRuntime

// Control / sensor globals defined in MUS4_FW.ino (to be migrated later)
extern ControlData car_output;
extern SerialBuf wifiConsoleBuf;
extern int servo_mid_v;
extern int motor_mid_v;

// Web telemetry globals defined in MUS4_FW.ino (to be migrated to WebTelemetry)
extern WebDataPoint wifiWebData[WIFI_WEB_DATA_CAPACITY];
extern uint32_t wifiWebDataSeq;
extern uint16_t wifiWebDataHead;
extern uint16_t wifiWebDataCount;
extern unsigned long lastWifiWebDataSampleMs;
// 环形缓冲 head/count 的发布/读取临界区（定义在 MUS4_FW.ino，v1.10.17 起
// /api/data 的读者在 Web 任务里，与主 loop 写者需互斥快照）。
extern portMUX_TYPE wifiWebDataMux;

#ifdef ENABLE_WIFI_WEBSOCKET_TELEMETRY
#include "WebTelemetry.h"
#endif

// Wi-Fi scan cache globals defined in MUS4_FW.ino (to be migrated with WebConsoleServer later)
extern WifiScanEntry wifiScanCache[16];
extern uint8_t wifiScanCacheCount;

// Wi-Fi runtime helpers still in MUS4_FW.ino (to be migrated to WifiManager in slice 4)
extern void startWifiStaHandoff(const String& targetSsid);
extern void clearWifiStaHandoff();
extern void scheduleWifiStaApply();
extern void scheduleWifiApRestart();
extern bool saveDevModePreference(bool enabled);
extern bool saveWifiApPreference(const String& ssid);

// Web telemetry sampler still in MUS4_FW.ino (to be migrated to WebTelemetry in slice 3)
extern void sampleWifiWebData();

// Web-local state (moved from MUS4_FW.ino)
static String wifiWebUpdateErrorMsg;
static size_t wifiWebUpdateReceived = 0;
// HTTP OTA 上传会话状态：仅在 UPLOAD_FILE_START 鉴权通过后置位，POST 完成
// 处理器据此区分"真实发生过的上传"与空 POST（后者绝不重启）；每次写块刷新
// 活动时间戳，供 updateWifiOta() 做空闲超时兜底（客户端 abort 时 core
// 3.3.10 的 WebServer 不会执行 POST handler）。
static bool s_wifiWebUpdateStarted = false;
// POST /update?boot=0 补种模式：镜像只写入对面槽位并拨回启动标志，不重启——
// 用于在不打断当前固件的前提下给对面槽位补种 RC_BLE_Bridge 桥固件
static bool s_otaSeedNoBoot = false;
static unsigned long s_lastOtaActivityMs = 0;
static unsigned long lastWifiWebUpdateMs = 0;
static uint32_t wifiWebUpdateMaxDtMs = 0;
static uint32_t wifiWebSampleMaxDtMs = 0;
static uint32_t wifiWebHttpMaxDtMs = 0;
static uint32_t wifiWebStatusRequests = 0;
static uint32_t wifiWebLogRequests = 0;
static uint32_t wifiWebDataRequests = 0;
static uint32_t wifiWebCommandRequests = 0;
static uint32_t wifiWebStatusMaxDtMs = 0;
static uint32_t wifiWebLogMaxDtMs = 0;
static uint32_t wifiWebDataMaxDtMs = 0;
static uint32_t wifiWebCommandMaxDtMs = 0;

// ─── 停滞客户端写防护（v1.10.17）──────────────────────────────────────────
// 根因（core 3.3.10 源码核实）：NetworkClient::write() = select(1s) ×
// WIFI_CLIENT_MAX_WRITE_RETRY(10) 的内部重试循环，send() 本身带 MSG_DONTWAIT
// 从不阻塞，阻塞全部来自 select 等 socket 可写；对端停读（TCP 发送缓冲满）时
// 单次 write 最长 ~10s（实测 web_http_dt_max=10038，期间 wifi_web 任务被串行
// 卡死、其他 HTTP 请求全部超时）。重试次数与 select 超时均不可从 sketch 配置；
// setTimeout()/SO_SNDTIMEO 对这条路径无效（send 不阻塞，超时无从生效）；
// NetworkClient 也没有 availableForWrite() 实现（继承基类默认恒 0）。WebServer
// 每个响应都带 Connection: close、一连接一请求，因此阻塞点唯一：大响应体那
// 一次 write()。
//
// 机制：大响应体不再交给 NetworkClient::write，改裸 lwip send(fd, buf, n,
// MSG_DONTWAIT) 分块直写——只写发送缓冲当前装得下的字节数，立即返回，彻底
// 绕开 1s×10 重试；以「无进展超时」判定停滞（任何字节进展都重置 deadline，
// 慢而活着的客户端不受影响），连续 WIFI_WEB_STALL_TIMEOUT_MS 无进展即
// client.stop() 放弃连接。响应头（~150B）远小于 lwip 初始发送缓冲，且发送前
// 先做一次短超时可写探测，不会进入 write() 的重试循环。头部仍由
// setContentLength(len)+send(code, type) 生成，与原 send()/send_P() 字节等价
// （Content-Length 正确、sendHeader 注册的自定义头全部保留），鉴权与 503
// 中间件语义不变；OTA 上传走 _parseForm 读路径，不受本防护影响。
static const uint32_t WIFI_WEB_STALL_TIMEOUT_MS = 1000;  // 无进展放弃阈值（1s，配合任务优先级避免误杀）
static const uint32_t WIFI_WEB_HEADER_PROBE_MS = 100;   // 发响应头前的可写探测上限
static const size_t WIFI_WEB_SEND_CHUNK = 512;          // PROGMEM 响应体的 RAM 中转块
static uint32_t s_wifiWebStallAborts = 0;               // 停滞放弃计数（STATUS web_stall_aborts）

// Web UI language preference (runtime mirror of NVS "webui"/"lang";
// "auto"/"zh"/"en", default "auto" so first boot follows the browser language)
static String webUiLang = "auto";

// 上位机配网状态（通过 Serial2 接收来自 Linux 上位机的响应）。
// v1.10.17：主 loop（handleSerial2）写、Web 任务读，原 String 改 char 数组——
// 跨任务共享可变 static String 会并发 realloc 撕堆（v1.7.16/17 前科）。
char hostWifiStatus[32] = "IDLE";
char hostWifiSsid[40] = "";
char hostWifiIp[20] = "";
char hostWifiError[80] = "";

// OTA 槽位身份缓存助手，定义在本文件 OTA 段（见「OTA 双启动槽位」注释块）
static const char* otherSlotKind();
static void otherSlotKindText(char* buf, size_t len);

void printWirelessStatus(Print& out)
{
    // v1.10.17：min_free_heap 由编译期常量冒充实测改为 esp_get_minimum_free_heap_size()
    // 真实低水位；新增 reset_reason 可读文本与 loop_dt_max_ms 帧（间隔）峰值。
    // 本函数同时服务 STATUS 命令（主 loop 任务）与 /api/status（Web 任务），
    // 帧统计经 loopDiagnosticsSnapshot() 临界区读取。
    char resetReasonBuf[16];
    espResetReasonText(resetReasonBuf, sizeof(resetReasonBuf));
    char otherSlotBuf[16];
    otherSlotKindText(otherSlotBuf, sizeof(otherSlotBuf));
    LoopDiagnosticsSnapshot loopDiag;
    loopDiagnosticsSnapshot(loopDiag);
    SerialBufStats wifiStats = serialBufSnapshot(wifiConsoleBuf);
    out.printf("STATUS mode=%d park=%d throttle=%d steering=%d wifi_frames=%lu wifi_errors=%lu ota_window=%d ota_progress=%u ota_ttl_ms=%lu dev_mode=%d park_guard=%d version=%s build=\"%s %s\" web_port=%u free_heap=%lu min_free_heap=%lu ws_port=%u ws_client=%d ws_dropped=%lu ws_queue_full_skip=%lu ws_heap_skip=%lu ws_frames=%lu ws_max_backlog=%lu ws_connects=%lu ws_disconnects=%lu web_update_dt_max=%lu web_sample_dt_max=%lu web_http_dt_max=%lu web_ws_dt_max=%lu http_status_count=%lu http_log_count=%lu http_data_count=%lu http_cmd_count=%lu http_status_dt_max=%lu http_log_dt_max=%lu http_data_dt_max=%lu http_cmd_dt_max=%lu ap_ssid=\"%s\" ap_ip=%s ap_clients=%u sta_configured=%d sta_connected=%d sta_ssid=\"%s\" sta_ip=%s mdns_host=\"%s\" mdns_url=%s mdns_started=%d host_ip=%s host_ip_age_s=%lu web_log_dropped=%lu running_slot=%s other_slot_kind=%s reset_reason=%s loop_dt_max_ms=%lu web_stall_aborts=%lu\n",
        car_output.mode,
        car_output.park ? 1 : 0,
        car_output.throttle,
        car_output.steering,
        wifiStats.frames,
        wifiStats.errors,
        os.windowOpen ? 1 : 0,
        os.lastProgressPct,
        wifiOtaTtlMs(otaRuntime, wifiRuntime),
        wifiRuntime.devModeEnabled ? 1 : 0,
        otaRuntime.parkGuardActive ? 1 : 0,
        MUS4_FIRMWARE_VERSION,
        MUS4_BUILD_DATE,
        MUS4_BUILD_TIME,
        WIFI_WEB_CONSOLE_PORT,
        (unsigned long)ESP.getFreeHeap(),
        (unsigned long)esp_get_minimum_free_heap_size(),
#ifdef ENABLE_WIFI_WEBSOCKET_TELEMETRY
        WIFI_WEB_SOCKET_PORT,
        wifiWebSocket.count(),
        wifiWebSocketDroppedPoints,
        wifiWebSocketQueueFullSkips,
        wifiWebSocketHeapSkips,
        wifiWebSocketFramesSent,
        wifiWebSocketMaxBacklog,
        wifiWebSocketConnects,
        wifiWebSocketDisconnects,
#else
        0,
        0,
        0UL,
        0UL,
        0UL,
        0UL,
        0UL,
        0UL,
        0UL,
#endif
        wifiWebUpdateMaxDtMs,
        wifiWebSampleMaxDtMs,
        wifiWebHttpMaxDtMs,
        wifiWebSocketMaxDtMs,
        wifiWebStatusRequests,
        wifiWebLogRequests,
        wifiWebDataRequests,
        wifiWebCommandRequests,
        wifiWebStatusMaxDtMs,
        wifiWebLogMaxDtMs,
        wifiWebDataMaxDtMs,
        wifiWebCommandMaxDtMs,
        getActiveWifiApSsid().c_str(),
        wifiApIpText().c_str(),
        WiFi.softAPgetStationNum(),
        wifiRuntime.staConfigured ? 1 : 0,
        wifiRuntime.staConnected ? 1 : 0,
        wifiRuntime.staSsid,
        wifiStaIpText().c_str(),
        wifiMdnsHostText().c_str(),
        wifiMdnsUrlText().c_str(),
        wifiRuntime.mdnsStarted ? 1 : 0,
        hostReportedIp,
        hostReportedIpMs ? (millis() - hostReportedIpMs) / 1000UL : 0UL,
        (unsigned long)webLogBufferDropped(),
        esp_ota_get_running_partition() ? esp_ota_get_running_partition()->label : "?",
        otherSlotBuf,
        resetReasonBuf,
        (unsigned long)loopDiag.maxDtMs,
        (unsigned long)s_wifiWebStallAborts);
}

static void redirectWifiWebCaptivePortalToRoot()
{
    String url = String("http://") + WiFi.softAPIP().toString() + "/";
    wifiWebServer.sendHeader("Cache-Control", "no-store");
    wifiWebServer.sendHeader("Location", url);
    wifiWebServer.send(302, "text/plain", "");
}

// ─── 停滞客户端写防护实现（机制见文件上方常量段注释）──────────────────────

// select 短探测 socket 当前是否可写（本地发送缓冲是否还有空间）
static bool wifiWebFdWritable(int fd, uint32_t timeoutMs)
{
    fd_set set;
    struct timeval tv;
    FD_ZERO(&set);
    FD_SET(fd, &set);
    tv.tv_sec = timeoutMs / 1000U;
    tv.tv_usec = (timeoutMs % 1000U) * 1000U;
    return select(fd + 1, nullptr, &set, nullptr, &tv) > 0;
}

// 非阻塞直写：只写发送缓冲当前装得下的字节数并立即返回推进量；
// 缓冲满/暂不可写返回 0，连接已断返回 -1，任何情况都不阻塞
static int wifiWebSendNonblock(int fd, const char* data, size_t len)
{
    int sent = send(fd, data, len, MSG_DONTWAIT);
    if (sent > 0) return sent;
    if (sent == 0) return 0;
    if (errno == EAGAIN || errno == EWOULDBLOCK) return 0;
    return -1;
}

// 守卫写响应体（RAM）：连续 WIFI_WEB_STALL_TIMEOUT_MS 无字节进展即判定对端
// 停滞，client.stop() 放弃该连接。任何进展都会重置 deadline——慢而活着的
// 客户端不会被误伤，被放弃的只有真正停读的对端。
static bool wifiWebWriteBodyGuarded(const char* data, size_t len)
{
    if (len == 0) return true;
    NetworkClient& c = wifiWebServer.client();
    int fd = c ? c.fd() : -1;
    if (fd < 0) return false;
    unsigned long deadline = millis() + WIFI_WEB_STALL_TIMEOUT_MS;
    size_t off = 0;
    while (off < len) {
        int w = wifiWebSendNonblock(fd, data + off, len - off);
        if (w > 0) {
            off += (size_t)w;
            deadline = millis() + WIFI_WEB_STALL_TIMEOUT_MS;
            continue;
        }
        if (w < 0) break;  // 对端已断开（RST/FIN），无需继续
        if ((long)(millis() - deadline) >= 0) {
            s_wifiWebStallAborts++;
            mus4Logf("web", "response stalled: abort %u/%u bytes, peer not reading", (unsigned)off, (unsigned)len);
            c.stop();
            return false;
        }
        vTaskDelay(1);  // 等对端排空发送缓冲期间让出 CPU（本函数只跑在 wifi_web 任务/loop）
    }
    if (off < len) c.stop();  // 对端断开：统一关闭
    return off >= len;
}

// 守卫写响应体（PROGMEM）：分块拷到 RAM 再走守卫直写（ESP32 的 memcpy_P 即
// memcpy，写法保持 PROGMEM 语义）
static bool wifiWebWriteBodyGuarded_P(PGM_P data, size_t len)
{
    if (len == 0) return true;
    char buf[WIFI_WEB_SEND_CHUNK];
    size_t off = 0;
    while (off < len) {
        size_t n = len - off;
        if (n > sizeof(buf)) n = sizeof(buf);
        memcpy_P(buf, data + off, n);
        if (!wifiWebWriteBodyGuarded(buf, n)) return false;
        off += n;
    }
    return true;
}

// 守卫发送的公共头部流程：发头前先探测可写（停滞连接直接放弃）。响应头由
// WebServer 既有 _prepareHeader 原样生成（Content-Length、Cache-Control 等
// 自定义头全部保留），但同样走非阻塞守卫写出——core 的 send() 在发送缓冲
// 几乎占满时会让小小响应头也陷入 1s×10 重试（实车残留 ~9s 尖峰）。
static bool wifiWebSendHeadersGuarded(int code, const char* contentType, size_t len)
{
    NetworkClient& c = wifiWebServer.client();
    int fd = c ? c.fd() : -1;
    if (fd < 0) return false;
    if (!wifiWebFdWritable(fd, WIFI_WEB_HEADER_PROBE_MS)) {
        s_wifiWebStallAborts++;
        mus4Logf("web", "response stalled before headers: abort %u bytes, socket not writable", (unsigned)len);
        c.stop();
        return false;
    }
    String header;
    wifiWebServer.setContentLength(len);
    wifiWebServer.prepareResponseHeader(header, code, contentType, len);
    wifiWebServer.setContentLength(CONTENT_LENGTH_NOT_SET);
    return wifiWebWriteBodyGuarded(header.c_str(), header.length());
}

static void wifiWebSendGuardedString(int code, const char* contentType, const String& content)
{
    if (!wifiWebSendHeadersGuarded(code, contentType, (size_t)content.length())) return;
    wifiWebWriteBodyGuarded(content.c_str(), (size_t)content.length());
}

static void wifiWebSendGuarded_P(int code, const char* contentType, PGM_P content, size_t len)
{
    if (!wifiWebSendHeadersGuarded(code, contentType, len)) return;
    wifiWebWriteBodyGuarded_P(content, len);
}

static void handleWifiWebRoot()
{
    wifiWebServer.sendHeader("Cache-Control", "no-store");
    wifiWebSendGuarded_P(200, "text/html", WIFI_WEB_CONSOLE_HTML, strlen_P(WIFI_WEB_CONSOLE_HTML));
}

static void handleWifiWebJudge()
{
    wifiWebServer.sendHeader("Cache-Control", "no-store");
    wifiWebSendGuarded_P(200, "text/html", WIFI_WEB_JUDGE_HTML, strlen_P(WIFI_WEB_JUDGE_HTML));
}

static void handleWifiWebDrift()
{
    wifiWebServer.sendHeader("Cache-Control", "no-store");
    wifiWebSendGuarded_P(200, "text/html", WIFI_WEB_DRIFT_HTML, strlen_P(WIFI_WEB_DRIFT_HTML));
}

static void handleWifiWebFavicon()
{
    // 浏览器标签页图标为嵌入的静态资源，内容不变，可长缓存
    wifiWebServer.sendHeader("Cache-Control", "max-age=86400");
    wifiWebSendGuarded_P(200, "image/png", (PGM_P)WEB_CONSOLE_FAVICON_PNG, WEB_CONSOLE_FAVICON_PNG_LEN);
}

static void handleWifiWebCaptivePortal()
{
    redirectWifiWebCaptivePortalToRoot();
}

static void handleWifiWebCaptivePortalRedirectPage()
{
    // 直接返回根页面，不做跳转，避免触发 Windows 强制门户弹窗。
    wifiWebServer.sendHeader("Cache-Control", "no-store");
    wifiWebSendGuarded_P(200, "text/html", WIFI_WEB_CONSOLE_HTML, strlen_P(WIFI_WEB_CONSOLE_HTML));
}

static void handleWifiWebWindowsConnectTest()
{
    wifiWebServer.sendHeader("Cache-Control", "no-store");
    wifiWebServer.send(200, "text/plain", "Microsoft Connect Test");
}

static void handleWifiWebWindowsNcsi()
{
    wifiWebServer.sendHeader("Cache-Control", "no-store");
    wifiWebServer.send(200, "text/plain", "Microsoft NCSI");
}

static void handleWifiWebCaptivePortalNotFound()
{
    String uri = wifiWebServer.uri();
    if (uri.startsWith("/api/")) {
        wifiWebServer.sendHeader("Cache-Control", "no-store");
        wifiWebServer.send(404, "application/json", "{\"error\":\"not_found\"}");
        return;
    }
    redirectWifiWebCaptivePortalToRoot();
}

static void recordWifiWebHandlerDt(unsigned long startedMs, uint32_t& maxDtMs)
{
    uint32_t dt = (uint32_t)(millis() - startedMs);
    if (dt > maxDtMs) maxDtMs = dt;
}

static void sendWifiWebApiHeaders()
{
    wifiWebServer.sendHeader("Cache-Control", "no-store");
}

static void handleWifiWebStatus()
{
    unsigned long startedMs = millis();
    wifiWebStatusRequests++;
    String response;
    StringPrint out(response);
    printWirelessStatus(out);
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "text/plain", response);
    recordWifiWebHandlerDt(startedMs, wifiWebStatusMaxDtMs);
}

static void handleWifiWebCommand()
{
    unsigned long startedMs = millis();
    wifiWebCommandRequests++;
    String line = wifiWebServer.arg("plain");
    line.trim();
    if (line.length() == 0) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(400, "text/plain", "NACK:EMPTY\n");
        appendWebLog("web", "> <empty>");
        appendWebLog("cmd", "NACK:EMPTY");
        recordWifiWebHandlerDt(startedMs, wifiWebCommandMaxDtMs);
        return;
    }
    String target = wifiWebServer.arg("target");
    target.trim();
    String response;
    StringPrint out(response);
    if (target.equalsIgnoreCase("serial") || target.equalsIgnoreCase("serial1")) {
        // serial/serial1 直转 Serial2（上位机配网通道），与 Web 配置接口同款门禁；
        // 前端识别 403 {"error":"auth_required"} 弹出认证提示。
        if (!ws.consoleAuthenticated && !ws.devModeEnabled && !isWirelessConsoleAuthDisabled()) {
            sendWifiWebApiHeaders();
            wifiWebServer.send(403, "application/json", "{\"error\":\"auth_required\"}");
            recordWifiWebHandlerDt(startedMs, wifiWebCommandMaxDtMs);
            return;
        }
        // v1.7.29：启用串口转发，支持上位机配网（WIFI|ssid|password 协议）。
        // 将 Web 命令原样转发到 Serial2（ESP32→Linux 上位机），并等待响应。
        appendWebLog("web", String("> [serial2] ") + redactWirelessConsoleLine(line));
        String cmdLine = line + "\n";
        Serial2.print(cmdLine);
        // 如果是配网命令，更新状态并提取 SSID
        if (line.startsWith("WIFI|")) {
            int firstPipe = line.indexOf('|');
            int secondPipe = line.indexOf('|', firstPipe + 1);
            if (firstPipe > 0 && secondPipe > firstPipe) {
                String ssid = line.substring(firstPipe + 1, secondPipe);
                strlcpy(hostWifiSsid, ssid.c_str(), sizeof(hostWifiSsid));
            }
            strlcpy(hostWifiStatus, "connecting", sizeof(hostWifiStatus));
            strlcpy(hostWifiIp, "", sizeof(hostWifiIp));
            strlcpy(hostWifiError, "", sizeof(hostWifiError));
            appendWebLog("serial2", String("HOST-WIFI: provisioning started ssid=") + hostWifiSsid);
        }
        String ack = String("ACK:SERIAL2_SENT");
        out.println(ack);
        appendWebLog("serial2", ack);
    } else {
        appendWebLog("web", String("> ") + redactWirelessConsoleLine(line));
        processWirelessConsoleLine(line, out, WIRELESS_ORIGIN_WEB);
        appendWebLogLines("web", response);
    }
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "text/plain", response);
    recordWifiWebHandlerDt(startedMs, wifiWebCommandMaxDtMs);
}

static void handleWifiWebDevMode()
{
    String response = String("{\"enabled\":") + (ws.devModeEnabled ? "true" : "false") + "}";
    wifiWebSendGuardedString(200, "application/json", response);
}

static void handleWifiWebDevModeSet()
{
    if (!ws.consoleAuthenticated && !ws.devModeEnabled && !isWirelessConsoleAuthDisabled()) {
        wifiWebServer.send(403, "application/json", "{\"error\":\"auth_required\"}");
        return;
    }
    String body = wifiWebServer.arg("plain");
    body.trim();
    body.toLowerCase();
    bool enabled;
    if (body == "1" || body == "true" || body == "on") {
        enabled = true;
    } else if (body == "0" || body == "false" || body == "off") {
        enabled = false;
    } else {
        wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_value\"}");
        return;
    }
    if (!saveDevModePreference(enabled)) {
        wifiWebServer.send(500, "application/json", "{\"saved\":false}");
        return;
    }
    String response = String("{\"enabled\":") + (ws.devModeEnabled ? "true" : "false") + ",\"saved\":true}";
    wifiWebSendGuardedString(200, "application/json", response);
}

static void handleWifiWebJoystickCal()
{
    String response;
    StringPrint out(response);
    processWirelessConsoleLine("JOYSTICK_STATUS", out, WIRELESS_ORIGIN_WEB);
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "text/plain", response);
}

static void handleWifiWebJoystickCalSet()
{
    String action = wifiWebServer.arg("action");
    String cmd;
    if (action.equalsIgnoreCase("start")) cmd = "JOYSTICK_CAL";
    else if (action.equalsIgnoreCase("save")) cmd = "JOYSTICK_SAVE";
    else if (action.equalsIgnoreCase("retry")) cmd = "JOYSTICK_RETRY";
    else if (action.equalsIgnoreCase("abort")) cmd = "JOYSTICK_ABORT";
    else if (action.equalsIgnoreCase("reset")) cmd = "JOYSTICK_RESET";

    if (cmd.length() == 0) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(400, "text/plain", "NACK:UNKNOWN_ACTION");
        return;
    }

    String response;
    StringPrint out(response);
    processWirelessConsoleLine(cmd, out, WIRELESS_ORIGIN_WEB);
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "text/plain", response);
}

static String wifiApJson()
{
    String response;
    response.reserve(128);
    // Return the configured base SSID (<prefix>-ESP) so the config dialog
    // can edit the prefix. The live broadcast SSID may differ in DEV mode.
    response += "{\"ssid\":";
    appendJsonString(response, ws.apSsid);
    response += ",\"ip\":";
    appendJsonString(response, wifiApIpText().c_str());
    response += ",\"clients\":";
    response += WiFi.softAPgetStationNum();
    response += "}";
    return response;
}

static void handleWifiWebAp()
{
    wifiWebSendGuardedString(200, "application/json", wifiApJson());
}

static void handleWifiWebApSet()
{
    if (!ws.consoleAuthenticated && !ws.devModeEnabled && !isWirelessConsoleAuthDisabled()) {
        wifiWebServer.send(403, "application/json", "{\"error\":\"auth_required\"}");
        return;
    }
    String prefix = wifiWebServer.arg("ssid");
    prefix.trim();
    if (!isValidApSsidPrefix(prefix)) {
        wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_ssid\"}");
        return;
    }
    String fullSsid = prefix + WIFI_AP_SSID_SUFFIX;
    if (!saveWifiApPreference(fullSsid)) {
        wifiWebServer.send(500, "application/json", "{\"saved\":false}");
        return;
    }
    appendWebLog("web", String("wifi ap saved ssid=") + ws.apSsid);
    wifiWebSendGuardedString(200, "application/json", String("{\"saved\":true,\"restart_pending\":true,\"state\":") + wifiApJson() + "}");
    scheduleWifiApRestart();
}

static String wifiStaJson()
{
    String response;
    response.reserve(320);
    response += "{\"configured\":";
    response += ws.staConfigured ? "true" : "false";
    response += ",\"connected\":";
    response += ws.staConnected ? "true" : "false";
    response += ",\"timed_out\":";
    response += ws.staTimedOut ? "true" : "false";
    response += ",\"connecting\":";
    response += ws.staConnecting ? "true" : "false";
    // 从收到新配置到 deferred apply 真正执行（WIFI_STA_APPLY_DELAY_MS 窗口）
    // 期间为 true，前端据此忽略 connected/last_error 等上一轮陈旧状态。
    response += ",\"apply_pending\":";
    response += ws.staApplyPending ? "true" : "false";
    response += ",\"last_error\":";
    appendJsonString(response, ws.staConnected ? "" : ws.staLastError);
    response += ",\"last_error_message\":";
    appendJsonString(response, ws.staConnected ? "" : ws.staLastErrorMessage);
    response += ",\"ssid\":";
    appendJsonString(response, ws.staSsid);
    response += ",\"password_set\":";
    response += ws.staPasswordSet ? "true" : "false";
    response += ",\"password_len\":";
    response += ws.staPasswordSet ? strlen(ws.staPassword) : 0;
    response += ",\"ap_ip\":";
    appendJsonString(response, wifiApIpText().c_str());
    response += ",\"sta_ip\":";
    appendJsonString(response, wifiStaIpText().c_str());
    response += ",\"mdns_host\":";
    appendJsonString(response, wifiMdnsHostText().c_str());
    response += ",\"mdns_url\":";
    appendJsonString(response, wifiMdnsUrlText().c_str());
    response += ",\"mdns_started\":";
    response += ws.mdnsStarted ? "true" : "false";
    response += ",\"handoff_active\":";
    response += ws.staHandoffActive ? "true" : "false";
    response += ",\"handoff_target_ssid\":";
    appendJsonString(response, ws.staHandoffTargetSsid);
    response += ",\"handoff_sta_ip\":";
    appendJsonString(response, ws.staHandoffStaIp[0] ? ws.staHandoffStaIp : wifiStaIpText().c_str());
    response += ",\"handoff_ap_ssid\":";
    appendJsonString(response, ws.staHandoffApSsid[0] ? ws.staHandoffApSsid : getActiveWifiApSsid().c_str());
    response += ",\"handoff_ap_url\":";
    appendJsonString(response, "http://192.168.4.1/");
    response += ",\"handoff_mdns_url\":";
    appendJsonString(response, wifiMdnsUrlText().c_str());
    response += "}";
    return response;
}

static void handleWifiWebSta()
{
    wifiWebSendGuardedString(200, "application/json", wifiStaJson());
}

static void appendJudgeConfigJson(String& response, const JudgeConfig& config)
{
    response += "{\"collisionThreshold\":";
    response += String(config.collisionThreshold, 2);
    response += ",\"bigTurnThreshold\":";
    response += String(config.bigTurnThreshold, 2);
    response += ",\"windowSize\":";
    response += config.windowSize;
    response += ",\"collisionPenalty\":";
    response += String(config.collisionPenalty, 1);
    response += ",\"turnSmoothnessWeight\":";
    response += String(config.turnSmoothnessWeight, 1);
    response += ",\"rangeMatchWeight\":";
    response += String(config.rangeMatchWeight, 1);
    response += ",\"gyroStabilityWeight\":";
    response += String(config.gyroStabilityWeight, 1);
    response += ",\"bigTurnStabilityWeight\":";
    response += String(config.bigTurnStabilityWeight, 1);
    response += ",\"speedStabilityWeight\":";
    response += String(config.speedStabilityWeight, 1);
    response += ",\"throttleStabilityWeight\":";
    response += String(config.throttleStabilityWeight, 1);
    response += ",\"defaults\":{\"collisionThreshold\":";
    response += String(WIFI_JUDGE_COLLISION_THRESHOLD_DEFAULT, 2);
    response += ",\"bigTurnThreshold\":";
    response += String(WIFI_JUDGE_BIG_TURN_THRESHOLD_DEFAULT, 2);
    response += ",\"windowSize\":";
    response += WIFI_JUDGE_WINDOW_SIZE_DEFAULT;
    response += ",\"collisionPenalty\":";
    response += String(WIFI_JUDGE_COLLISION_PENALTY_DEFAULT, 1);
    response += ",\"turnSmoothnessWeight\":";
    response += String(WIFI_JUDGE_TURN_SMOOTHNESS_WEIGHT_DEFAULT, 1);
    response += ",\"rangeMatchWeight\":";
    response += String(WIFI_JUDGE_RANGE_MATCH_WEIGHT_DEFAULT, 1);
    response += ",\"gyroStabilityWeight\":";
    response += String(WIFI_JUDGE_GYRO_STABILITY_WEIGHT_DEFAULT, 1);
    response += ",\"bigTurnStabilityWeight\":";
    response += String(WIFI_JUDGE_BIG_TURN_STABILITY_WEIGHT_DEFAULT, 1);
    response += ",\"speedStabilityWeight\":";
    response += String(WIFI_JUDGE_SPEED_STABILITY_WEIGHT_DEFAULT, 1);
    response += ",\"throttleStabilityWeight\":";
    response += String(WIFI_JUDGE_THROTTLE_STABILITY_WEIGHT_DEFAULT, 1);
    response += "},\"limits\":{\"collisionThresholdMin\":";
    response += String(WIFI_JUDGE_COLLISION_THRESHOLD_MIN, 2);
    response += ",\"collisionThresholdMax\":";
    response += String(WIFI_JUDGE_COLLISION_THRESHOLD_MAX, 2);
    response += ",\"bigTurnThresholdMin\":";
    response += String(WIFI_JUDGE_BIG_TURN_THRESHOLD_MIN, 2);
    response += ",\"bigTurnThresholdMax\":";
    response += String(WIFI_JUDGE_BIG_TURN_THRESHOLD_MAX, 2);
    response += ",\"windowSizeMin\":";
    response += WIFI_JUDGE_WINDOW_SIZE_MIN;
    response += ",\"windowSizeMax\":";
    response += WIFI_JUDGE_WINDOW_SIZE_MAX;
    response += ",\"collisionPenaltyMin\":";
    response += String(WIFI_JUDGE_COLLISION_PENALTY_MIN, 1);
    response += ",\"collisionPenaltyMax\":";
    response += String(WIFI_JUDGE_COLLISION_PENALTY_MAX, 1);
    response += ",\"turnSmoothnessWeightMin\":";
    response += String(WIFI_JUDGE_TURN_SMOOTHNESS_WEIGHT_MIN, 1);
    response += ",\"turnSmoothnessWeightMax\":";
    response += String(WIFI_JUDGE_TURN_SMOOTHNESS_WEIGHT_MAX, 1);
    response += ",\"rangeMatchWeightMin\":";
    response += String(WIFI_JUDGE_RANGE_MATCH_WEIGHT_MIN, 1);
    response += ",\"rangeMatchWeightMax\":";
    response += String(WIFI_JUDGE_RANGE_MATCH_WEIGHT_MAX, 1);
    response += ",\"gyroStabilityWeightMin\":";
    response += String(WIFI_JUDGE_GYRO_STABILITY_WEIGHT_MIN, 1);
    response += ",\"gyroStabilityWeightMax\":";
    response += String(WIFI_JUDGE_GYRO_STABILITY_WEIGHT_MAX, 1);
    response += ",\"bigTurnStabilityWeightMin\":";
    response += String(WIFI_JUDGE_BIG_TURN_STABILITY_WEIGHT_MIN, 1);
    response += ",\"bigTurnStabilityWeightMax\":";
    response += String(WIFI_JUDGE_BIG_TURN_STABILITY_WEIGHT_MAX, 1);
    response += ",\"speedStabilityWeightMin\":";
    response += String(WIFI_JUDGE_SPEED_STABILITY_WEIGHT_MIN, 1);
    response += ",\"speedStabilityWeightMax\":";
    response += String(WIFI_JUDGE_SPEED_STABILITY_WEIGHT_MAX, 1);
    response += ",\"throttleStabilityWeightMin\":";
    response += String(WIFI_JUDGE_THROTTLE_STABILITY_WEIGHT_MIN, 1);
    response += ",\"throttleStabilityWeightMax\":";
    response += String(WIFI_JUDGE_THROTTLE_STABILITY_WEIGHT_MAX, 1);
    response += "}}";
}

static String wifiJudgeConfigJson()
{
    String response;
    response.reserve(256);
    appendJudgeConfigJson(response, ws.judgeConfig);
    return response;
}

static void handleWifiWebJudgeConfig()
{
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "application/json", wifiJudgeConfigJson());
}

static void handleWifiWebJudgeConfigSet()
{
    if (!wifiWebServer.hasArg("collisionThreshold") ||
        !wifiWebServer.hasArg("bigTurnThreshold") ||
        !wifiWebServer.hasArg("windowSize") ||
        !wifiWebServer.hasArg("collisionPenalty") ||
        !wifiWebServer.hasArg("turnSmoothnessWeight") ||
        !wifiWebServer.hasArg("rangeMatchWeight") ||
        !wifiWebServer.hasArg("gyroStabilityWeight") ||
        !wifiWebServer.hasArg("bigTurnStabilityWeight") ||
        !wifiWebServer.hasArg("speedStabilityWeight") ||
        !wifiWebServer.hasArg("throttleStabilityWeight")) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(400, "application/json", "{\"error\":\"missing_fields\"}");
        return;
    }

    JudgeConfig config = ws.judgeConfig;
    config.collisionThreshold = wifiWebServer.arg("collisionThreshold").toFloat();
    config.bigTurnThreshold = wifiWebServer.arg("bigTurnThreshold").toFloat();
    int windowSize = wifiWebServer.arg("windowSize").toInt();
    config.collisionPenalty = wifiWebServer.arg("collisionPenalty").toFloat();
    config.turnSmoothnessWeight = wifiWebServer.arg("turnSmoothnessWeight").toFloat();
    config.rangeMatchWeight = wifiWebServer.arg("rangeMatchWeight").toFloat();
    config.gyroStabilityWeight = wifiWebServer.arg("gyroStabilityWeight").toFloat();
    config.bigTurnStabilityWeight = wifiWebServer.arg("bigTurnStabilityWeight").toFloat();
    config.speedStabilityWeight = wifiWebServer.arg("speedStabilityWeight").toFloat();
    config.throttleStabilityWeight = wifiWebServer.arg("throttleStabilityWeight").toFloat();
    if (windowSize < WIFI_JUDGE_WINDOW_SIZE_MIN || windowSize > WIFI_JUDGE_WINDOW_SIZE_MAX) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_window_size\"}");
        return;
    }
    config.windowSize = (uint8_t)windowSize;
    if (!isValidJudgeConfig(config)) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_value\"}");
        return;
    }
    if (!saveJudgeConfigPreference(config)) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(500, "application/json", "{\"saved\":false}");
        return;
    }

    String response;
    response.reserve(280);
    response += "{\"saved\":true,\"config\":";
    appendJudgeConfigJson(response, ws.judgeConfig);
    response += "}";
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "application/json", response);
}

static void handleWifiWebJudgeConfigReset()
{
    if (!resetJudgeConfigPreference()) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(500, "application/json", "{\"reset\":false}");
        return;
    }

    String response;
    response.reserve(280);
    response += "{\"reset\":true,\"config\":";
    appendJudgeConfigJson(response, ws.judgeConfig);
    response += "}";
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "application/json", response);
}

// ---------------------------------------------------------------------------
// Web UI mute preference
//
// State and NVS persistence (namespace "webui", key "muted" UChar 0/1,
// default unmuted) live in mus4_core's MutePreference, so every firmware
// sound producer (the Buzzer) shares one gate; the preference is loaded
// early in setup() before Wi-Fi setup can play the AP start melody. Open
// endpoints like judge-config: the wireless command permission layering
// only applies to console commands.

static void handleWifiWebMuteGet()
{
    String response;
    response.reserve(16);
    response += "{\"muted\":";
    response += (isSystemMuted() ? '1' : '0');
    response += "}";
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "application/json", response);
}

static void handleWifiWebMuteSet()
{
    if (!wifiWebServer.hasArg("muted")) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_value\"}");
        return;
    }
    String mutedArg = wifiWebServer.arg("muted");
    if (mutedArg != "0" && mutedArg != "1") {
        sendWifiWebApiHeaders();
        wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_value\"}");
        return;
    }
    if (!saveMutePreference(mutedArg == "1")) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(500, "application/json", "{\"saved\":false}");
        return;
    }

    String response;
    response.reserve(28);
    response += "{\"saved\":true,\"muted\":";
    response += (isSystemMuted() ? '1' : '0');
    response += "}";
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "application/json", response);
}

// ---------------------------------------------------------------------------
// Web UI language preference
//
// Persisted in NVS namespace "webui", key "lang" (String "auto"/"zh"/"en"),
// default "auto" when the key is absent so a fresh device follows the browser
// language (web pages resolve "auto" via navigator.language). An explicit
// zh/en choice overrides auto-detection and survives reboots. Open endpoints
// like mute/judge-config: the wireless command permission layering only
// applies to console commands.

static bool isValidWebUiLang(const String& lang)
{
    return lang == "zh" || lang == "en" || lang == "auto";
}

static void loadWebUiLanguagePreference()
{
    Preferences prefs;
    if (!prefs.begin("webui", true)) {
        webUiLang = "auto";
        mus4LogLine("web", "lang pref load failed, default auto");
        return;
    }
    String lang = prefs.getString("lang", "auto");
    prefs.end();
    webUiLang = isValidWebUiLang(lang) ? lang : "auto";
}

static bool saveWebUiLanguagePreference(const String& lang)
{
    Preferences prefs;
    if (!prefs.begin("webui", false)) return false;
    size_t written = prefs.putString("lang", lang);
    prefs.end();
    if (written == 0) return false;
    webUiLang = lang;
    return true;
}

static void handleWifiWebLanguageGet()
{
    String response;
    response.reserve(16);
    response += "{\"lang\":\"";
    response += webUiLang;
    response += "\"}";
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "application/json", response);
}

static void handleWifiWebLanguageSet()
{
    if (!wifiWebServer.hasArg("lang")) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_value\"}");
        return;
    }
    String langArg = wifiWebServer.arg("lang");
    if (!isValidWebUiLang(langArg)) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_value\"}");
        return;
    }
    if (!saveWebUiLanguagePreference(langArg)) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(500, "application/json", "{\"saved\":false}");
        return;
    }

    String response;
    response.reserve(30);
    response += "{\"saved\":true,\"lang\":\"";
    response += webUiLang;
    response += "\"}";
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "application/json", response);
}

// ---------------------------------------------------------------------------
// Web UI idle LED blink color selection
//
// State and NVS persistence (namespace "webui", key "ledblink" UChar 0-7,
// default 7 = red+green+blue) live in mus4_core's LedBlinkPreference, shared
// with the ControlMixer idle (MANUAL + Park locked) blink logic; the mixer
// polls getLedBlinkMask() every loop so a POST here takes effect immediately.
// Open endpoints like mute/judge-config: the wireless command permission
// layering only applies to console commands.

static void handleWifiWebLedBlinkGet()
{
    String response;
    response.reserve(18);
    response += "{\"colors\":";
    response += getLedBlinkMask();
    response += "}";
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "application/json", response);
}

static void handleWifiWebLedBlinkSet()
{
    if (!wifiWebServer.hasArg("colors")) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_value\"}");
        return;
    }
    String colorsArg = wifiWebServer.arg("colors");
    if (colorsArg.length() != 1 || colorsArg[0] < '0' || colorsArg[0] > '7') {
        sendWifiWebApiHeaders();
        wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_value\"}");
        return;
    }
    if (!saveLedBlinkPreference(colorsArg[0] - '0')) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(500, "application/json", "{\"saved\":false}");
        return;
    }

    String response;
    response.reserve(30);
    response += "{\"saved\":true,\"colors\":";
    response += getLedBlinkMask();
    response += "}";
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "application/json", response);
}

static void appendDriftConfigJson(String& response, const DriftConfig& config)
{
    response += "{\"steeringGyroSign\":";
    response += config.steeringGyroSign;
    response += ",\"maxYawRate\":";
    response += String(config.maxYawRate, 2);
    response += ",\"kp\":";
    response += String(config.kp, 3);
    response += ",\"kd\":";
    response += String(config.kd, 3);
    response += ",\"maxSteeringCorrection\":";
    response += String(config.maxSteeringCorrection, 2);
    response += ",\"gyroFilterAlpha\":";
    response += String(config.gyroFilterAlpha, 2);
    response += ",\"spinThreshold\":";
    response += String(config.spinThreshold, 2);
    response += ",\"steeringThreshold\":";
    response += String(config.steeringThreshold, 2);
    response += ",\"continuousThrottle\":";
    response += String(config.continuousThrottle, 2);
    response += ",\"pulseThrottle\":";
    response += String(config.pulseThrottle, 2);
    response += ",\"pulseFreqHz\":";
    response += String(config.pulseFreqHz, 2);
    response += ",\"pulseDuty\":";
    response += String(config.pulseDuty, 2);
    response += ",\"defaults\":{";
    response += "\"steeringGyroSign\":";
    response += WIFI_DRIFT_STEERING_GYRO_SIGN_DEFAULT;
    response += ",\"maxYawRate\":";
    response += String(WIFI_DRIFT_MAX_YAW_RATE_DEFAULT, 2);
    response += ",\"kp\":";
    response += String(WIFI_DRIFT_KP_DEFAULT, 3);
    response += ",\"kd\":";
    response += String(WIFI_DRIFT_KD_DEFAULT, 3);
    response += ",\"maxSteeringCorrection\":";
    response += String(WIFI_DRIFT_MAX_STEERING_CORRECTION_DEFAULT, 2);
    response += ",\"gyroFilterAlpha\":";
    response += String(WIFI_DRIFT_GYRO_FILTER_ALPHA_DEFAULT, 2);
    response += ",\"spinThreshold\":";
    response += String(WIFI_DRIFT_SPIN_THRESHOLD_DEFAULT, 2);
    response += ",\"steeringThreshold\":";
    response += String(WIFI_DRIFT_STEERING_THRESHOLD_DEFAULT, 2);
    response += ",\"continuousThrottle\":";
    response += String(WIFI_DRIFT_CONTINUOUS_THROTTLE_DEFAULT, 2);
    response += ",\"pulseThrottle\":";
    response += String(WIFI_DRIFT_PULSE_THROTTLE_DEFAULT, 2);
    response += ",\"pulseFreqHz\":";
    response += String(WIFI_DRIFT_PULSE_FREQ_HZ_DEFAULT, 2);
    response += ",\"pulseDuty\":";
    response += String(WIFI_DRIFT_PULSE_DUTY_DEFAULT, 2);
    response += "},\"limits\":{\"steeringGyroSignMin\":";
    response += WIFI_DRIFT_STEERING_GYRO_SIGN_MIN;
    response += ",\"steeringGyroSignMax\":";
    response += WIFI_DRIFT_STEERING_GYRO_SIGN_MAX;
    response += ",\"maxYawRateMin\":";
    response += String(WIFI_DRIFT_MAX_YAW_RATE_MIN, 2);
    response += ",\"maxYawRateMax\":";
    response += String(WIFI_DRIFT_MAX_YAW_RATE_MAX, 2);
    response += ",\"kpMin\":";
    response += String(WIFI_DRIFT_KP_MIN, 3);
    response += ",\"kpMax\":";
    response += String(WIFI_DRIFT_KP_MAX, 3);
    response += ",\"kdMin\":";
    response += String(WIFI_DRIFT_KD_MIN, 3);
    response += ",\"kdMax\":";
    response += String(WIFI_DRIFT_KD_MAX, 3);
    response += ",\"maxSteeringCorrectionMin\":";
    response += String(WIFI_DRIFT_MAX_STEERING_CORRECTION_MIN, 2);
    response += ",\"maxSteeringCorrectionMax\":";
    response += String(WIFI_DRIFT_MAX_STEERING_CORRECTION_MAX, 2);
    response += ",\"gyroFilterAlphaMin\":";
    response += String(WIFI_DRIFT_GYRO_FILTER_ALPHA_MIN, 2);
    response += ",\"gyroFilterAlphaMax\":";
    response += String(WIFI_DRIFT_GYRO_FILTER_ALPHA_MAX, 2);
    response += ",\"spinThresholdMin\":";
    response += String(WIFI_DRIFT_SPIN_THRESHOLD_MIN, 2);
    response += ",\"spinThresholdMax\":";
    response += String(WIFI_DRIFT_SPIN_THRESHOLD_MAX, 2);
    response += ",\"steeringThresholdMin\":";
    response += String(WIFI_DRIFT_STEERING_THRESHOLD_MIN, 2);
    response += ",\"steeringThresholdMax\":";
    response += String(WIFI_DRIFT_STEERING_THRESHOLD_MAX, 2);
    response += ",\"continuousThrottleMin\":";
    response += String(WIFI_DRIFT_CONTINUOUS_THROTTLE_MIN, 2);
    response += ",\"continuousThrottleMax\":";
    response += String(WIFI_DRIFT_CONTINUOUS_THROTTLE_MAX, 2);
    response += ",\"pulseThrottleMin\":";
    response += String(WIFI_DRIFT_PULSE_THROTTLE_MIN, 2);
    response += ",\"pulseThrottleMax\":";
    response += String(WIFI_DRIFT_PULSE_THROTTLE_MAX, 2);
    response += ",\"pulseFreqHzMin\":";
    response += String(WIFI_DRIFT_PULSE_FREQ_HZ_MIN, 2);
    response += ",\"pulseFreqHzMax\":";
    response += String(WIFI_DRIFT_PULSE_FREQ_HZ_MAX, 2);
    response += ",\"pulseDutyMin\":";
    response += String(WIFI_DRIFT_PULSE_DUTY_MIN, 2);
    response += ",\"pulseDutyMax\":";
    response += String(WIFI_DRIFT_PULSE_DUTY_MAX, 2);
    response += "}}";
}

static String wifiDriftConfigJson()
{
    String response;
    response.reserve(512);
    appendDriftConfigJson(response, ws.driftConfig);
    return response;
}

static void handleWifiWebDriftConfig()
{
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "application/json", wifiDriftConfigJson());
}

static void handleWifiWebDriftConfigSet()
{
    if (!ws.consoleAuthenticated && !ws.devModeEnabled && !isWirelessConsoleAuthDisabled()) {
        wifiWebServer.send(403, "application/json", "{\"error\":\"auth_required\"}");
        return;
    }
    if (!wifiWebServer.hasArg("steeringGyroSign") ||
        !wifiWebServer.hasArg("maxYawRate") ||
        !wifiWebServer.hasArg("kp") ||
        !wifiWebServer.hasArg("kd") ||
        !wifiWebServer.hasArg("maxSteeringCorrection") ||
        !wifiWebServer.hasArg("gyroFilterAlpha") ||
        !wifiWebServer.hasArg("spinThreshold") ||
        !wifiWebServer.hasArg("steeringThreshold") ||
        !wifiWebServer.hasArg("continuousThrottle") ||
        !wifiWebServer.hasArg("pulseThrottle") ||
        !wifiWebServer.hasArg("pulseFreqHz") ||
        !wifiWebServer.hasArg("pulseDuty")) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(400, "application/json", "{\"error\":\"missing_fields\"}");
        return;
    }

    DriftConfig config = ws.driftConfig;
    int sign = wifiWebServer.arg("steeringGyroSign").toInt();
    config.steeringGyroSign = (int8_t)sign;
    config.maxYawRate = wifiWebServer.arg("maxYawRate").toFloat();
    config.kp = wifiWebServer.arg("kp").toFloat();
    config.kd = wifiWebServer.arg("kd").toFloat();
    config.maxSteeringCorrection = wifiWebServer.arg("maxSteeringCorrection").toFloat();
    config.gyroFilterAlpha = wifiWebServer.arg("gyroFilterAlpha").toFloat();
    config.spinThreshold = wifiWebServer.arg("spinThreshold").toFloat();
    config.steeringThreshold = wifiWebServer.arg("steeringThreshold").toFloat();
    config.continuousThrottle = wifiWebServer.arg("continuousThrottle").toFloat();
    config.pulseThrottle = wifiWebServer.arg("pulseThrottle").toFloat();
    config.pulseFreqHz = wifiWebServer.arg("pulseFreqHz").toFloat();
    config.pulseDuty = wifiWebServer.arg("pulseDuty").toFloat();
    if (!isValidDriftConfig(config)) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_value\"}");
        return;
    }
    if (!saveDriftConfigPreference(config)) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(500, "application/json", "{\"saved\":false}");
        return;
    }
    // 使新配置立即在控制循环中生效
    load_drift_config(ws.driftConfig);

    String response;
    response.reserve(520);
    response += "{\"saved\":true,\"config\":";
    appendDriftConfigJson(response, ws.driftConfig);
    response += "}";
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "application/json", response);
}

static void handleWifiWebDriftConfigReset()
{
    if (!ws.consoleAuthenticated && !ws.devModeEnabled && !isWirelessConsoleAuthDisabled()) {
        wifiWebServer.send(403, "application/json", "{\"error\":\"auth_required\"}");
        return;
    }
    if (!resetDriftConfigPreference()) {
        sendWifiWebApiHeaders();
        wifiWebServer.send(500, "application/json", "{\"reset\":false}");
        return;
    }
    load_drift_config(ws.driftConfig);

    String response;
    response.reserve(520);
    response += "{\"reset\":true,\"config\":";
    appendDriftConfigJson(response, ws.driftConfig);
    response += "}";
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "application/json", response);
}

static void handleWifiWebStaPassword()
{
    if (!ws.consoleAuthenticated && !ws.devModeEnabled && !isWirelessConsoleAuthDisabled()) {
        wifiWebServer.send(403, "application/json", "{\"error\":\"auth_required\"}");
        return;
    }
    // ?ssid=<已保存网络> 时返回该历史条目的密码（与当前配置密码同等鉴权），
    // 供历史列表点击回填；不传 ssid 时保持原行为（当前配置）。
    String historySsid = wifiWebServer.arg("ssid");
    historySsid.trim();
    if (historySsid.length() > 0) {
        String historyPassword;
        if (!findWifiStaHistoryEntry(historySsid, historyPassword)) {
            wifiWebServer.send(404, "application/json", "{\"error\":\"not_found\"}");
            return;
        }
        String historyResponse;
        historyResponse.reserve(128);
        historyResponse += "{\"password_set\":";
        historyResponse += historyPassword.length() > 0 ? "true" : "false";
        historyResponse += ",\"password_len\":";
        historyResponse += historyPassword.length();
        historyResponse += ",\"password\":";
        appendJsonString(historyResponse, historyPassword.c_str());
        historyResponse += '}';
        wifiWebSendGuardedString(200, "application/json", historyResponse);
        return;
    }
    String response;
    response.reserve(128);
    response += "{\"password_set\":";
    response += ws.staPasswordSet ? "true" : "false";
    response += ",\"password_len\":";
    response += ws.staPasswordSet ? strlen(ws.staPassword) : 0;
    response += ",\"password\":";
    if (ws.staPasswordSet) appendJsonString(response, ws.staPassword);
    else appendJsonString(response, "");
    response += '}';
    wifiWebSendGuardedString(200, "application/json", response);
}

static void startWifiStaScan()
{
    if (WiFi.scanComplete() == WIFI_SCAN_RUNNING) return;
    WiFi.scanNetworks(true, true);
}

static void cacheWifiStaScanResults(int count)
{
    wifiScanCacheCount = 0;
    for (int i = 0; i < count && wifiScanCacheCount < 16; i++) {
        String ssid = WiFi.SSID(i);
        ssid.trim();
        int32_t channel = WiFi.channel(i);
        if (ssid.length() == 0 || channel < 1 || channel > 14) continue;
        int32_t rssi = WiFi.RSSI(i);
        int existing = -1;
        for (uint8_t j = 0; j < wifiScanCacheCount; j++) {
            if (ssid.equals(wifiScanCache[j].ssid)) {
                existing = j;
                break;
            }
        }
        if (existing >= 0 && rssi <= wifiScanCache[existing].rssi) continue;
        WifiScanEntry& entry = existing >= 0 ? wifiScanCache[existing] : wifiScanCache[wifiScanCacheCount++];
        ssid.toCharArray(entry.ssid, sizeof(entry.ssid));
        entry.rssi = rssi;
        entry.channel = channel;
        entry.secure = WiFi.encryptionType(i) != WIFI_AUTH_OPEN;
    }
    for (uint8_t i = 0; i < wifiScanCacheCount; i++) {
        for (uint8_t j = i + 1; j < wifiScanCacheCount; j++) {
            if (wifiScanCache[j].rssi > wifiScanCache[i].rssi) {
                WifiScanEntry tmp = wifiScanCache[i];
                wifiScanCache[i] = wifiScanCache[j];
                wifiScanCache[j] = tmp;
            }
        }
    }
}

static bool isWifiWebRequestFromAp(const String& sourceArg)
{
    if (sourceArg == "ap") return true;
    IPAddress apIp = WiFi.softAPIP();
    if (apIp == IPAddress(0, 0, 0, 0)) return false;
    if (WiFi.softAPgetStationNum() > 0) return true;
    if (!ws.staConnected) return true;
    WiFiClient client = wifiWebServer.client();
    if (client && client.localIP() == apIp) return true;
    String host = wifiWebServer.hostHeader();
    return host.indexOf(apIp.toString()) >= 0;
}

static void handleWifiWebStaScan()
{
    int result = WiFi.scanComplete();
    bool scanning = result == WIFI_SCAN_RUNNING;
    if (result >= 0) {
        cacheWifiStaScanResults(result);
        WiFi.scanDelete();
        startWifiStaScan();
        scanning = false;
    } else if (result != WIFI_SCAN_RUNNING) {
        startWifiStaScan();
        scanning = true;
    }
    String response;
    response.reserve(640);
    response += "{\"scanning\":";
    response += scanning ? "true" : "false";
    response += ",\"networks\":[";
    for (uint8_t i = 0; i < wifiScanCacheCount; i++) {
        if (i > 0) response += ',';
        response += "{\"ssid\":";
        appendJsonString(response, wifiScanCache[i].ssid);
        response += ",\"rssi\":";
        response += wifiScanCache[i].rssi;
        response += ",\"channel\":";
        response += wifiScanCache[i].channel;
        response += ",\"secure\":";
        response += wifiScanCache[i].secure ? "true" : "false";
        response += '}';
    }
    response += "]}";
    wifiWebSendGuardedString(200, "application/json", response);
}

static void handleWifiWebStaSet()
{
    if (!ws.consoleAuthenticated && !ws.devModeEnabled && !isWirelessConsoleAuthDisabled()) {
        wifiWebServer.send(403, "application/json", "{\"error\":\"auth_required\"}");
        return;
    }
    String ssid = wifiWebServer.arg("ssid");
    String password = wifiWebServer.arg("password");
    String sourceArg = wifiWebServer.arg("source");
    bool requestFromAp = isWifiWebRequestFromAp(sourceArg);
    int targetChannel = wifiWebServer.arg("channel").toInt();
    bool keepPassword = wifiWebServer.arg("keep_password") == "1";
    ssid.trim();
    if (ssid.length() == 0 || ssid.length() > WIFI_STA_SSID_MAX_LEN) {
        wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_ssid\"}");
        return;
    }
    bool staHandoffRequested = ws.staConnected && sourceArg == "sta" && !ssid.equals(WiFi.SSID());
    if (keepPassword) {
        if (!ws.staPasswordSet) {
            wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_password\"}");
            return;
        }
        if (!saveWifiStaSsidPreference(ssid)) {
            wifiWebServer.send(500, "application/json", "{\"saved\":false}");
            return;
        }
    } else {
        if (password.length() > 0 && (password.length() < WIFI_STA_PASSWORD_MIN_LEN || password.length() > WIFI_STA_PASSWORD_MAX_LEN)) {
            wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_password\"}");
            return;
        }
        if (!saveWifiStaPreference(ssid, password)) {
            wifiWebServer.send(500, "application/json", "{\"saved\":false}");
            return;
        }
    }
    if (staHandoffRequested) {
        startWifiStaHandoff(ssid);
    } else {
        clearWifiStaHandoff();
    }
    wifiStaApplyFromAp = requestFromAp;
    wifiStaTargetChannel = (requestFromAp && targetChannel >= 1 && targetChannel <= 14) ? (uint8_t)targetChannel : 0;
    // 新配置要等 WIFI_STA_APPLY_DELAY_MS 后才真正 apply；先清掉上一轮的
    // 错误状态，避免 apply 窗口内 /api/wifi-sta 读到陈旧失败。
    clearWifiStaLastError();
    appendWebLog("web", String("wifi sta saved ssid=") + ws.staSsid + " password=<redacted>");
    wifiWebSendGuardedString(200, "application/json", String("{\"saved\":true,\"applied\":true,\"state\":") + wifiStaJson() + "}");
    scheduleWifiStaApply();
}

static void handleWifiWebStaClear()
{
    if (!ws.consoleAuthenticated && !ws.devModeEnabled && !isWirelessConsoleAuthDisabled()) {
        wifiWebServer.send(403, "application/json", "{\"error\":\"auth_required\"}");
        return;
    }
    if (!clearWifiStaPreference()) {
        wifiWebServer.send(500, "application/json", "{\"cleared\":false}");
        return;
    }
    appendWebLog("web", "wifi sta cleared");
    wifiWebServer.send(200, "application/json", "{\"cleared\":true}");
}

// STA connection history is read-only and public (same visibility as the
// scan list); passwords are never emitted, only a "password_set" flag.
static void handleWifiWebStaHistory()
{
    String response;
    response.reserve(256);
    response += "{\"count\":";
    response += wifiStaHistoryCount();
    response += ",\"entries\":[";
    bool firstEntry = true;
    for (uint8_t slot = 0; slot < WIFI_STA_HISTORY_SIZE; slot++) {
        String ssid;
        if (!copyWifiStaHistorySsid(slot, ssid)) continue;
        String password;
        findWifiStaHistoryEntry(ssid, password);
        if (!firstEntry) response += ',';
        firstEntry = false;
        response += "{\"rank\":";
        response += slot + 1;
        response += ",\"ssid\":";
        appendJsonString(response, ssid.c_str());
        response += ",\"password_set\":";
        response += password.length() > 0 ? "true" : "false";
        response += '}';
    }
    response += "]}";
    wifiWebSendGuardedString(200, "application/json", response);
}

static void handleWifiWebStaHistoryDelete()
{
    if (!ws.consoleAuthenticated && !ws.devModeEnabled && !isWirelessConsoleAuthDisabled()) {
        wifiWebServer.send(403, "application/json", "{\"error\":\"auth_required\"}");
        return;
    }
    String ssid = wifiWebServer.arg("ssid");
    ssid.trim();
    // Only the history record is removed: the configured credentials and the
    // live STA connection (ws.staSsid/staPassword) are intentionally kept,
    // so deleting the currently connected WiFi does not drop the link.
    if (ssid.length() == 0 || !removeWifiStaHistoryEntry(ssid)) {
        wifiWebServer.send(404, "application/json", "{\"error\":\"not_found\"}");
        return;
    }
    mus4Logf("web", "wifi sta history deleted ssid=%s", ssid.c_str());
    String response;
    response.reserve(48);
    response += "{\"deleted\":true,\"count\":";
    response += wifiStaHistoryCount();
    response += "}";
    wifiWebSendGuardedString(200, "application/json", response);
}

// 上位机配网状态查询（通过 Serial2 发送 WIFI|ssid|password 给 Linux 上位机后，
// Linux 上位机会回复 STATUS|CONNECTING / OK|<ip> / FAIL|<reason>）。
static void handleWifiWebHostWifiStatus()
{
    sendWifiWebApiHeaders();
    String json;
    json.reserve(224);
    json += "{\"status\":";
    appendJsonString(json, hostWifiStatus);
    json += ",\"ssid\":";
    appendJsonString(json, hostWifiSsid);
    json += ",\"ip\":";
    appendJsonString(json, hostWifiIp);
    json += ",\"error\":";
    appendJsonString(json, hostWifiError);
    json += ",\"host_ip\":";
    appendJsonString(json, hostReportedIp);
    json += ",\"host_ip_age_s\":";
    json += String(hostReportedIpMs ? (millis() - hostReportedIpMs) / 1000UL : 0UL);
    json += "}";
    wifiWebSendGuardedString(200, "application/json", json);
}

// 上位机通过 WiFi 上报自身当前局域网 IP（launcher HOSTIP over WiFi）。
// 与 Serial2 的 HOSTIP|<ipv4> 帧共用 hostReportedIp/hostReportedIpMs，
// 让 /api/status 的 host_ip 在主机的 DHCP 地址变化时自动跟随。
// 安全：要求固定 query key（轻量门禁，避免误触发）；该接口只影响展示用 IP。
static bool isValidHostIpv4Text(const String& value)
{
    if (value.length() == 0 || value.length() > 15) return false;
    int octets = 0;
    int digits = 0;
    int number = 0;
    for (size_t i = 0; i < value.length(); i++)
    {
        char c = value[i];
        if (c >= '0' && c <= '9')
        {
            number = number * 10 + (c - '0');
            if (number > 255) return false;
            digits++;
        }
        else if (c == '.')
        {
            if (digits == 0) return false;
            octets++;
            if (octets >= 4) return false;
            number = 0;
            digits = 0;
        }
        else
        {
            return false;
        }
    }
    return octets == 3 && digits > 0;
}

// ── 上位机 IP 持久化（Issue #270） ─────────────────────────────────
// DC 顶栏 Donkey/DonkeyDrifter 入口在拿到合法 host_ip 前默认 mDNS 主机名
// （tony007.local），不支持 mDNS 的客户端会打不开（This site can't be
// reached）；上位机 HOSTIP 上报周期 30s，ESP32 重启后有失效窗口期。
// 持久化 NVS 后重启即可恢复，首屏 /api/status 立即带 host_ip，页面
// 加载即把链接改写为 IP。值未变化不写 NVS——30s 周期上报不得磨损 NVS。

static const char HOSTIP_NVS_NS[] = "webui";
static const char HOSTIP_NVS_KEY[] = "hostip";

static void loadHostReportedIpPreference()
{
    Preferences prefs;
    if (!prefs.begin(HOSTIP_NVS_NS, true))
    {
        return;
    }
    String ip = prefs.getString(HOSTIP_NVS_KEY, "");
    prefs.end();
    ip.trim();
    if (isValidHostIpv4Text(ip))
    {
        strlcpy(hostReportedIp, ip.c_str(), sizeof(hostReportedIp));
        // age 从本次启动起算：首屏即“新鲜”，无需等待下一次上报
        hostReportedIpMs = millis();
    }
}

static void saveHostReportedIpPreference(const String& ip)
{
    Preferences prefs;
    if (!prefs.begin(HOSTIP_NVS_NS, false))
    {
        return;
    }
    prefs.putString(HOSTIP_NVS_KEY, ip);
    prefs.end();
}

// 统一入口：Serial2 HOSTIP|<ipv4> 帧与 WiFi /api/hostip 共用。
// 校验通过才更新；值变化才写 NVS（防 30s 周期上报磨损）。
void setHostReportedIp(const char* ip)
{
    if (!ip || !*ip)
    {
        return;
    }
    String value(ip);
    value.trim();
    if (!isValidHostIpv4Text(value))
    {
        return;
    }
    const bool changed = (value != String(hostReportedIp));
    strlcpy(hostReportedIp, value.c_str(), sizeof(hostReportedIp));
    hostReportedIpMs = millis();
    if (changed)
    {
        saveHostReportedIpPreference(value);
    }
}

static void handleWifiWebHostIpSet()
{
    unsigned long startedMs = millis();
    if (wifiWebServer.arg("key") != "donkey-hostip")
    {
        sendWifiWebApiHeaders();
        wifiWebServer.send(403, "text/plain", "NACK:FORBIDDEN\n");
        recordWifiWebHandlerDt(startedMs, wifiWebCommandMaxDtMs);
        return;
    }
    String ip = wifiWebServer.arg("ip");
    ip.trim();
    if (!isValidHostIpv4Text(ip))
    {
        sendWifiWebApiHeaders();
        wifiWebServer.send(400, "text/plain", "NACK:INVALID_IP\n");
        recordWifiWebHandlerDt(startedMs, wifiWebCommandMaxDtMs);
        return;
    }
    setHostReportedIp(ip.c_str());
    appendWebLog("web", String("HOST-IP: ") + String(hostReportedIp));
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "text/plain", "ACK:HOSTIP_OK\n");
    recordWifiWebHandlerDt(startedMs, wifiWebCommandMaxDtMs);
}

static void handleWifiWebLog()
{
    unsigned long startedMs = millis();
    wifiWebLogRequests++;
    uint32_t since = wifiWebServer.hasArg("since") ? (uint32_t)wifiWebServer.arg("since").toInt() : 0;
    String response;
    response.reserve(512);
    writeWebLogsJson(response, since);
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "application/json", response);
    recordWifiWebHandlerDt(startedMs, wifiWebLogMaxDtMs);
}

static void appendWifiWebPlotPointJson(String& response, WebDataPoint& point)
{
    response += "{\"seq\":";
    response += point.seq;
    response += ",\"t\":";
    response += point.t;
    response += ",\"dt\":";
    response += point.dtMs;
    response += ",\"thr\":";
    response += point.throttle;
    response += ",\"str\":";
    response += point.steering;
    response += ",\"gz\":";
    response += String(point.gyroZ, 3);
    response += '}';
}

static void appendWifiWebStateJson(String& response, WebDataPoint& point)
{
    response += "{\"seq\":";
    response += point.seq;
    response += ",\"t\":";
    response += point.t;
    response += ",\"dt\":";
    response += point.dtMs;
    response += ",\"thr\":";
    response += point.throttle;
    response += ",\"str\":";
    response += point.steering;
    response += ",\"mode\":";
    response += point.mode;
    response += ",\"park\":";
    response += point.park ? 1 : 0;
    response += ",\"rct\":";
    response += point.rcThrottle;
    response += ",\"rcs\":";
    response += point.rcSteering;
    response += ",\"ch1\":";
    response += point.rcChannels[CH_STEERING];
    response += ",\"ch2\":";
    response += point.rcChannels[CH_THROTTLE];
    response += ",\"ch3\":";
    response += point.rcChannels[CH_PARK];
    response += ",\"ch4\":";
    response += point.rcChannels[CH_MODE];
    response += ",\"ch5\":";
    response += point.rcChannels[CH_DRIFT];
    response += ",\"ch6\":";
    response += point.rcChannels[CH_DRIFT_SCALE];
    response += ",\"pt\":";
    response += point.pilotThrottle;
    response += ",\"ps\":";
    response += point.pilotSteering;
    response += ",\"cur\":";
    response += String(point.currentMa, 2);
    response += ",\"vol\":";
    response += String(point.voltage, 2);
    response += ",\"gz\":";
    response += String(point.gyroZ, 3);
    response += ",\"gx\":";
    response += String(point.gyroX, 3);
    response += ",\"gy\":";
    response += String(point.gyroY, 3);
    response += ",\"ax\":";
    response += String(point.accelX, 3);
    response += ",\"ay\":";
    response += String(point.accelY, 3);
    response += ",\"az\":";
    response += String(point.accelZ, 3);
    response += ",\"de\":";
    response += point.driftEnabled ? 1 : 0;
    response += ",\"da\":";
    response += point.driftActive ? 1 : 0;
    response += ",\"dc\":";
    response += String(point.driftCompensation, 2);
    response += ",\"gzf\":";
    response += String(point.gyroZFiltered, 3);
    response += ",\"dye\":";
    response += String(point.driftYawError, 3);
    response += ",\"dsc\":";
    response += String(point.driftSteeringCorrection, 2);
    response += ",\"dtm\":";
    response += point.driftThrottleMode;
    response += ",\"pseudoSpeed\":";
    response += String(point.pseudoSpeed, 1);
    response += ",\"sd\":";
    response += point.actuatorSteeringDuty;
    response += ",\"ed\":";
    response += point.actuatorThrottleDuty;
    response += ",\"sm\":";
    response += servo_mid_v;
    response += ",\"mm\":";
    response += motor_mid_v;
    response += ",\"tl\":";
    response += joystick_cal.throttle_min_duty;
    response += ",\"tu\":";
    response += joystick_cal.throttle_max_duty;
    response += '}';
}

static void handleWifiWebData()
{
    unsigned long startedMs = millis();
    wifiWebDataRequests++;
    uint32_t since = wifiWebServer.hasArg("since") ? (uint32_t)wifiWebServer.arg("since").toInt() : 0;
    // v1.10.17：写者（sampleWifiWebData，主 loop）与读者（本函数，Web 任务）跨任务，
    // head/count 必须整体原子地取快照。写入槽位（head 指向）不在快照遍历范围内，
    // 且读到的点内容先于指针发布写完；环深 256 × 16ms ≈ 4.1s 远大于单次应答构建
    // 耗时，快照期内不会被回卷覆盖。
    uint16_t headSnap = 0;
    uint16_t countSnap = 0;
    portENTER_CRITICAL(&wifiWebDataMux);
    headSnap = wifiWebDataHead;
    countSnap = wifiWebDataCount;
    portEXIT_CRITICAL(&wifiWebDataMux);
    String response;
    response.reserve(768);
    response += "{\"points\":[";
    bool first = true;
    for (uint16_t i = 0; i < countSnap; i++) {
        uint16_t index = (headSnap + WIFI_WEB_DATA_CAPACITY - countSnap + i) % WIFI_WEB_DATA_CAPACITY;
        WebDataPoint& point = wifiWebData[index];
        if (point.seq <= since) continue;
        if (!first) response += ',';
        first = false;
        appendWifiWebPlotPointJson(response, point);
    }
    response += "],\"latest\":";
    if (countSnap > 0) {
        uint16_t latestIndex = (headSnap + WIFI_WEB_DATA_CAPACITY - 1) % WIFI_WEB_DATA_CAPACITY;
        appendWifiWebStateJson(response, wifiWebData[latestIndex]);
    } else {
        response += "null";
    }
    response += '}';
    sendWifiWebApiHeaders();
    wifiWebSendGuardedString(200, "application/json", response);
    recordWifiWebHandlerDt(startedMs, wifiWebDataMaxDtMs);
}

// ---------- OTA 双启动槽位（A/B 切换：车固件 ↔ RC_BLE_Bridge 手柄桥） ----------
static bool isWifiWebUpdateAuthOk(); // 定义在下方 /update 段，切换接口复用同款鉴权
// 槽位身份标记：桥固件（examples/RC_BLE_Bridge）嵌入 "MUS4APP:BRIDGE"，本固件
// 嵌入 "MUS4APP:CAR"，互相通过分区扫描识别对端槽位装的是什么。扫描约定与
// 测试断言在 tests/test_firmware_feature_flags.py / test_rc_ble_bridge_example.py 钉住。
static const char MUS4_SLOT_ID_MARKER[] __attribute__((used)) = "MUS4APP:CAR";

// 返回当前运行分区的「对面」OTA 应用分区；无则 nullptr
static const esp_partition_t* otherOtaAppPartition()
{
    const esp_partition_t* running = esp_ota_get_running_partition();
    if (!running) return nullptr;
    return esp_ota_get_next_update_partition(running);
}

// 识别分区里装的是哪类固件：扫 "MUS4APP:" 身份标记得 "car"/"bridge"；
// 镜像有效但没有标记（旧固件）返回 "unknown"；无有效镜像返回 "empty"。
// 标记在 .rodata 里的位置不做假设，整分区扫描（仅端点低频调用时执行）。
static String identifyOtaPartitionKind(const esp_partition_t* part)
{
    if (!part) return "empty";
    esp_app_desc_t desc;
    if (esp_ota_get_partition_description(part, &desc) != ESP_OK) return "empty";
    static const char MAGIC[] = "MUS4APP:";
    const size_t MAGIC_LEN = sizeof(MAGIC) - 1;
    uint8_t buf[1024 + 16];
    for (uint32_t off = 0; off < part->size; off += 1024) {
        size_t chunk = (part->size - off > 1024) ? 1024 : (part->size - off);
        // 与上一块重叠 16 字节，防止标记跨块边界漏检
        uint32_t readOff = (off >= 16) ? off - 16 : 0;
        size_t readLen = chunk + ((off >= 16) ? 16 : 0);
        if (esp_partition_read(part, readOff, buf, readLen) != ESP_OK) break;
        for (size_t i = 0; i + MAGIC_LEN <= readLen; i++) {
            if (memcmp(buf + i, MAGIC, MAGIC_LEN) != 0) continue;
            // 后缀比对各自做边界判断，杜绝 memcmp 栈越界读（#181）；
            // 后缀被本块截断的标记由下一块的 16 字节重叠重新覆盖，不会漏检
            if (i + MAGIC_LEN + 3 <= readLen && memcmp(buf + i + MAGIC_LEN, "CAR", 3) == 0) return "car";
            if (i + MAGIC_LEN + 6 <= readLen && memcmp(buf + i + MAGIC_LEN, "BRIDGE", 6) == 0) return "bridge";
        }
    }
    return "unknown";
}

// 对端槽位种类的惰性缓存：/api/status 轮询高频，不能每次都整分区扫描；
// 首次请求时扫描一次，OTA 写入对端槽位后失效重来。
// v1.10.17：printWirelessStatus 现在可能同时从主 loop（STATUS 命令）与 Web
// 任务（/api/status）并发执行——缓存 String 的重建必须互斥，且返回值改为
// 锁内拷贝到调用方缓冲，杜绝把共享 String 的 .c_str() 指针泄漏出锁的悬垂风险。
static String s_otherSlotKind;
static bool s_otherSlotKindCached = false;
static SemaphoreHandle_t s_otherSlotKindMutex = nullptr;

static void otherSlotKindText(char* buf, size_t len)
{
    if (!buf || len == 0) return;
    buf[0] = '\0';
    if (!s_otherSlotKindMutex) s_otherSlotKindMutex = xSemaphoreCreateMutex();
    if (s_otherSlotKindMutex && xSemaphoreTake(s_otherSlotKindMutex, pdMS_TO_TICKS(3000)) == pdTRUE) {
        if (!s_otherSlotKindCached) {
            s_otherSlotKind = identifyOtaPartitionKind(otherOtaAppPartition());
            s_otherSlotKindCached = true;
        }
        strlcpy(buf, s_otherSlotKind.c_str(), len);
        xSemaphoreGive(s_otherSlotKindMutex);
    }
}

static void handleWifiWebSlotInfo()
{
    sendWifiWebApiHeaders();
    const esp_partition_t* running = esp_ota_get_running_partition();
    const esp_partition_t* other = otherOtaAppPartition();
    char otherSlotBuf[16];
    otherSlotKindText(otherSlotBuf, sizeof(otherSlotBuf));
    // id 字段引用身份标记字符串：既让响应对端自描述，也确保链接器保留该标记
    //（对端固件靠整分区扫描它识别本槽位；无人引用的 static const 会被 GC 掉）
    String json = "{\"app\":\"car\",\"id\":\"";
    json += MUS4_SLOT_ID_MARKER;
    json += "\",\"running\":\"";
    json += running ? running->label : "?";
    json += "\",\"other\":\"";
    json += other ? other->label : "";
    json += "\",\"other_kind\":\"";
    json += otherSlotBuf;
    json += "\"}";
    wifiWebSendGuardedString(200, "application/json", json);
}

// 切到对面槽位重启：车 → 手柄桥（或旧车固件）。与 HTTP OTA 同款鉴权；
// 切换前强制 Park Locked，保证重启期间输出安全态。
static void handleWifiWebSwitchSlot()
{
    unsigned long startedMs = millis();
    sendWifiWebApiHeaders();
    if (!isWifiWebUpdateAuthOk()) {
        wifiWebServer.send(401, "text/plain", "NACK:AUTH_REQUIRED\n");
        recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
        return;
    }
    // 手动切槽优先：让后台一键更新干净让位（中止下载/清暂存与待装标志）；
    // worker 未让出时拒绝切槽，避免切进正在被后台下载覆盖的槽位（Issue #238）
    if (!mus4update::noteManualOverride()) {
        wifiWebServer.send(409, "text/plain", "NACK:OTA_BUSY\n");
        recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
        return;
    }
    const esp_partition_t* other = otherOtaAppPartition();
    String kind = identifyOtaPartitionKind(other); // 切换前实时扫，不用缓存
    s_otherSlotKindCached = false;                 // 扫描结果可能比缓存新，顺手失效
    if (!other || kind == "empty") {
        wifiWebServer.send(400, "text/plain", "NACK:NO_IMAGE\n");
        recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
        return;
    }
    os.parkGuardActive = true;
    forceWifiOtaParkLocked();
    mus4Logf("ota", "switch-slot: %s -> %s (kind=%s)",
             esp_ota_get_running_partition()->label, other->label, kind.c_str());
    if (esp_ota_set_boot_partition(other) != ESP_OK) {
        wifiWebServer.send(500, "text/plain", "NACK:SET_BOOT_FAILED\n");
        recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
        return;
    }
    wifiWebServer.send(200, "text/plain", "ACK:SWITCHING\n");
    recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
    // v1.10.16: delay(100) -> yield() 让 WDT 喂狗；HTTP 响应已 send() 完成，
    // ESP.restart() 前无需阻塞等待。yield() 循环保持相同的 100ms 窗口。
    { unsigned long _t = millis(); while ((unsigned long)(millis() - _t) < 100) yield(); }
    ESP.restart();
}

// ---------------------------------------------------------------------------
// 一键固件更新（mus4_update）：状态查询 / 立即检查 / 重启安装 / 渠道切换
//
// 交互模型（对齐 gym-donkeycar simulator_updater 的分阶段更新）：后台任务自动
// 查新并下载暂存；安装必须用户显式触发（本组 API），或断电重启后由开机时的
// consumePendingBootInstall() 自动完成。渠道 stable / beta 持久化于 NVS。
// ---------------------------------------------------------------------------

static const char* firmwareUpdateStateText(mus4update::UpdState state)
{
    switch (state) {
        case mus4update::UPD_CHECKING: return "checking";
        case mus4update::UPD_AVAILABLE: return "available";
        case mus4update::UPD_DOWNLOADING: return "downloading";
        case mus4update::UPD_STAGED: return "staged";
        case mus4update::UPD_ERROR: return "error";
        case mus4update::UPD_IDLE: return "idle";
    }
    return "idle";
}

static void handleWifiWebUpdateStatus()
{
    unsigned long startedMs = millis();
    sendWifiWebApiHeaders();
    mus4update::UpdStatus st = mus4update::getFirmwareUpdateStatus();
    String json;
    json.reserve(160);
    json = "{\"current\":\"";
    json += MUS4_FIRMWARE_VERSION;
    json += "\",\"state\":\"";
    json += firmwareUpdateStateText(st.state);
    json += "\",\"percent\":";
    json += st.percent;
    json += ",\"latest\":\"";
    json += st.latestTag;
    json += "\",\"staged\":\"";
    json += st.stagedTag;
    json += "\",\"channel\":\"";
    json += mus4update::updateChannelName();
    json += "\",\"error\":\"";
    json += st.error;
    json += "\"}";
    wifiWebSendGuardedString(200, "application/json", json);
    recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
}

static void handleWifiWebUpdateCheck()
{
    unsigned long startedMs = millis();
    sendWifiWebApiHeaders();
    if (!isWifiWebUpdateAuthOk()) {
        wifiWebServer.send(401, "text/plain", "NACK:AUTH_REQUIRED\n");
        recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
        return;
    }
    mus4update::requestFirmwareUpdateCheck();
    wifiWebSendGuardedString(200, "application/json", "{\"started\":true}");
    recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
}

// 重启安装：切换启动标志到暂存镜像并重启（用户显式点击；断电重启的自动
// 安装路径在 MUS4_FW.ino setup 的 consumePendingBootInstall()）。与手动
// OTA / 切槽同款鉴权；重启前强制 Park Locked 保证输出安全态。
static void handleWifiWebUpdateInstall()
{
    unsigned long startedMs = millis();
    sendWifiWebApiHeaders();
    if (!isWifiWebUpdateAuthOk()) {
        wifiWebServer.send(401, "text/plain", "NACK:AUTH_REQUIRED\n");
        recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
        return;
    }
    if (!mus4update::hasStagedFirmwareUpdate()) {
        wifiWebServer.send(409, "text/plain", "NACK:NO_STAGED_UPDATE\n");
        recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
        return;
    }
    os.parkGuardActive = true;
    forceWifiOtaParkLocked();
    if (!mus4update::applyStagedFirmwareInstall()) {
        os.parkGuardActive = false;
        wifiWebServer.send(500, "text/plain", "NACK:INSTALL_FAILED\n");
        recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
        return;
    }
    wifiWebServer.send(200, "text/plain", "ACK:REBOOTING\n");
    recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
    delay(100);
    ESP.restart();
}

static void handleWifiWebUpdateChannelGet()
{
    unsigned long startedMs = millis();
    sendWifiWebApiHeaders();
    String json = "{\"channel\":\"";
    json += mus4update::updateChannelName();
    json += "\"}";
    wifiWebSendGuardedString(200, "application/json", json);
    recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
}

static void handleWifiWebUpdateChannelSet()
{
    unsigned long startedMs = millis();
    sendWifiWebApiHeaders();
    // 渠道切换会改写 NVS 并触发重新检查，与更新检查/安装同款鉴权；
    // 未认证请求不得修改渠道（Issue #237）。
    if (!isWifiWebUpdateAuthOk()) {
        wifiWebServer.send(401, "text/plain", "NACK:AUTH_REQUIRED\n");
        recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
        return;
    }
    if (!wifiWebServer.hasArg("channel")) {
        wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_value\"}");
        recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
        return;
    }
    String channel = wifiWebServer.arg("channel");
    if (!mus4update::saveUpdateChannelPreference(channel.c_str())) {
        wifiWebServer.send(400, "application/json", "{\"error\":\"invalid_value\"}");
        recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
        return;
    }
    // 渠道切换成功后后台任务会立即重新检查；顺带返回当前渠道供前端确认
    String json = "{\"saved\":true,\"channel\":\"";
    json += mus4update::updateChannelName();
    json += "\"}";
    wifiWebSendGuardedString(200, "application/json", json);
    recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
}

static void handleWifiWebUpdateGet()
{
    wifiWebServer.sendHeader("Cache-Control", "no-store");
    wifiWebSendGuarded_P(200, "text/html", WIFI_WEB_UPDATE_HTML, strlen_P(WIFI_WEB_UPDATE_HTML));
}

static bool isWifiWebUpdateAuthOk()
{
    if (isWirelessConsoleAuthDisabled()) return true;
    if (ws.devModeEnabled) return true;
    if (ws.consoleAuthenticated) return true;
    // Allow one-shot auth via query parameter for scripted uploads
    if (wifiWebServer.hasArg("auth") && wifiWebServer.arg("auth").equals(WIFI_CONSOLE_AP_PASSWORD)) {
        return true;
    }
    return false;
}

// 非 static：updateWifiOta()（WifiOta.cpp）的空闲超时兜底也要调用。
void resetOtaAfterFailedUpload()
{
    // 失败/中止后恢复空闲闪烁，避免 OTA 故障灯效停在最后一色（红/绿/蓝常亮）。
    stopLedOtaGlitch();
    // 确保 Update 对象不会卡在 running 状态，否则后续 Update.begin() 会报
    // "already running" 而彻底拒绝新的 OTA 请求。
    if (Update.isRunning()) {
        Update.abort();
    }
    s_wifiWebUpdateStarted = false;
    s_lastOtaActivityMs = 0;
    os.inProgress = false;
    os.parkGuardActive = false;
    os.closeWsPending = false;
    os.lastProgressPct = 0;
    if (ws.devModeEnabled) {
        // DEV 模式下保持窗口 open，方便继续调试；重设 TTL 避免立即超时。
        os.windowOpen = true;
        os.deadlineMs = millis() + WIFI_OTA_WINDOW_MS;
    } else {
        os.windowOpen = false;
        os.deadlineMs = 0;
    }
}

// 非 static：updateWifiOta()（WifiOta.cpp）的空闲超时兜底据此判断当前是否有
// HTTP 上传在传输及其最近活动时间；0 表示无 HTTP 上传（如 ArduinoOTA 通道），
// 不参与空闲判断，避免误 abort ArduinoOTA 上传。
unsigned long wifiWebOtaLastActivityMs()
{
    return s_wifiWebUpdateStarted ? s_lastOtaActivityMs : 0;
}

static void handleWifiWebUpdateUpload()
{
    HTTPUpload& upload = wifiWebServer.upload();
    if (upload.status == UPLOAD_FILE_START) {
        wifiWebUpdateErrorMsg = "";
        wifiWebUpdateReceived = 0;
        s_wifiWebUpdateStarted = false;
        if (!isWifiWebUpdateAuthOk()) {
            wifiWebUpdateErrorMsg = "NACK:AUTH_REQUIRED";
            mus4LogLine("ota", "http update rejected: auth required");
            return;
        }
        // 手动 OTA 优先：后台一键更新若有下载/暂存，先干净让位（最多等 2s）。
        // 手动上传会改写对面槽位，staged 镜像与 NVS 待装标志一并作废；
        // worker 未让出时拒绝本次上传（后台下载仍在写对面槽位，Issue #238）。
        if (!mus4update::noteManualOverride()) {
            wifiWebUpdateErrorMsg = "NACK:OTA_BUSY";
            mus4LogLine("ota", "http update rejected: background download still running");
            return;
        }
        // 鉴权通过且让位成功才计为一次真实上传：POST 完成处理器据此拒绝空 POST 重启。
        s_wifiWebUpdateStarted = true;
        s_lastOtaActivityMs = millis();
        // 补种模式（?boot=0）：镜像写入对面槽位但不切换启动、不重启
        s_otaSeedNoBoot = wifiWebServer.hasArg("boot") && wifiWebServer.arg("boot") == "0";
        // 上传会改写对面槽位内容，槽位身份缓存作废
        s_otherSlotKindCached = false;
        // 防御：如果上次更新异常退出导致 Update 对象仍处 running 状态，
        // 先 abort 再 begin，避免 "already running" 导致新上传无法开始。
        // 必须在鉴权通过之后再 abort，避免未认证请求干扰进行中的 OTA。
        if (Update.isRunning()) {
            Update.abort();
        }
        // v1.7.34：HTTP OTA 上传开始时若 Park 未锁定，自动强制锁定而非拒绝。
        // OTA 传输期间本就会通过 forceWifiOtaParkLocked() 强制 Park Locked，
        // 前置检查反而导致开发模式下仍需手动按遥控器锁定，与 "OTA 传输期间
        // 自动 Park Locked" 的文档描述不一致。
        os.parkGuardActive = true;
        forceWifiOtaParkLocked();
        os.inProgress = true;
        os.windowOpen = true;
        os.closeWsPending = true;
        os.lastProgressPct = 0;
        startLedOtaGlitch(); // 传输期间状态灯随机乱闪（故障灯效）
        // v1.7.27：同步 WebServer 默认 read timeout 仅 5000ms，OTA 期间 Flash
        // erase/write 可能让 TCP 接收窗口长时间为 0，触发 read timeout 导致
        // "http update aborted"。上传开始时把客户端 timeout 提高到 30s，给
        // Flash 写入和 TCP 流控恢复留出足够余量。
        wifiWebServer.client().setTimeout(30000);
        if (!Update.begin(upload.totalSize > 0 ? upload.totalSize : UPDATE_SIZE_UNKNOWN)) {
            wifiWebUpdateErrorMsg = "NACK:BEGIN_FAILED:" + String(Update.errorString());
            mus4Logf("ota", "http update begin failed: %s", Update.errorString());
        } else {
            mus4LogLine("ota", "http update begin");
        }
    } else if (upload.status == UPLOAD_FILE_WRITE) {
        if (wifiWebUpdateErrorMsg.length() > 0) return;
        s_lastOtaActivityMs = millis(); // 每写一块刷新活动时间戳（空闲超时兜底用）
        if (Update.write(upload.buf, upload.currentSize) != upload.currentSize) {
            wifiWebUpdateErrorMsg = "NACK:WRITE_FAILED";
            mus4Logf("ota", "http update write failed at %u", wifiWebUpdateReceived);
        } else {
            wifiWebUpdateReceived += upload.currentSize;
            if (upload.totalSize > 0) {
                os.lastProgressPct = (uint8_t)((wifiWebUpdateReceived * 100U) / upload.totalSize);
            }
            scanLedOtaGlitch(); // 每写一块推进一步故障灯效（内部按随机间隔门控）
            // v1.7.26：每收到一块 OTA 数据后让出 CPU，避免长时间连续写 Flash
            // 阻塞 Wi-Fi/AsyncTCP task 触发 Task WDT，导致上传中途断连。
            // 使用 yield() 而非 delay(n)，既能让其他任务（包括 idle/WDT）获得时间片，
            // 又不会人为拖慢 HTTP 上传节奏。
            yield();
        }
    } else if (upload.status == UPLOAD_FILE_END) {
        stopLedOtaGlitch(); // 传输结束（无论成败）归还状态灯给正常状态机
        if (wifiWebUpdateErrorMsg.length() > 0) {
            Update.end();
            return;
        }
        if (!Update.end(true)) {
            wifiWebUpdateErrorMsg = "NACK:END_FAILED:" + String(Update.errorString());
            mus4Logf("ota", "http update end failed: %s", Update.errorString());
        } else {
            os.lastProgressPct = 100;
            if (s_otaSeedNoBoot) {
                // Update.end() 已把启动标志指到新写入的对面槽位；补种模式
                // 立刻拨回当前运行槽位——镜像落盘但本次不启动它、不重启。
                // 拨回失败时启动标志仍指向对面槽位的新镜像，下次任何原因的
                // 重启都会进入对面固件（#183）——先重试一次，仍失败则高显著度告警。
                esp_err_t bootFlagErr = esp_ota_set_boot_partition(esp_ota_get_running_partition());
                if (bootFlagErr != ESP_OK) {
                    delay(10);  // NVS 瞬时异常：稍候重试一次
                    bootFlagErr = esp_ota_set_boot_partition(esp_ota_get_running_partition());
                }
                if (bootFlagErr == ESP_OK) {
                    mus4LogLine("ota", "seed mode: image written to other slot, boot flag kept on running slot");
                } else {
                    wifiWebUpdateErrorMsg = "NACK:SEED_BOOTFLAG_FAILED";
                    mus4LogLine("ota", "SEED BOOTFLAG RESTORE FAILED: boot flag still points to the OTHER slot - next reboot will enter the other firmware image!");
                }
            } else {
                mus4LogLine("ota", "http update success");
            }
        }
    } else if (upload.status == UPLOAD_FILE_ABORTED) {
        // ESP32 core 3.3.10：客户端 abort 时 _parseForm() 返回 false，POST
        // handler 不会执行（但 _parseFormUploadAborted() 会把 UPLOAD_FILE_ABORTED
        // 送达本 handler），因此状态清理必须在这里直接完成，否则
        // inProgress/parkGuardActive/windowOpen 会永久卡死。
        stopLedOtaGlitch();
        wifiWebUpdateErrorMsg = "NACK:ABORTED";
        mus4LogLine("ota", "http update aborted");
        resetOtaAfterFailedUpload();
        closeWifiOtaWindow("UPLOAD_ABORTED", os);
    }
}

static void handleWifiWebUpdatePost()
{
    unsigned long startedMs = millis();
    sendWifiWebApiHeaders();
    if (wifiWebUpdateErrorMsg.length() > 0) {
        // v1.7.27：上传失败后必须完整清理 OTA 状态，否则 os.inProgress /
        // parkGuardActive / windowOpen 会长期卡住，导致后续 OTA（包括
        // Reset 前的多次尝试）行为异常；Update 对象若仍处 running 状态，
        // 下一次 Update.begin() 会直接失败。
        resetOtaAfterFailedUpload();
        wifiWebSendGuardedString(500, "text/plain", wifiWebUpdateErrorMsg + "\n");
        recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
        return;
    }
    if (!s_wifiWebUpdateStarted) {
        // 未发生鉴权通过的上传（如空 POST）：绝不走成功分支，更不重启。
        wifiWebServer.send(400, "text/plain", "NACK:NO_UPLOAD\n");
        recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
        return;
    }
    if (s_otaSeedNoBoot) {
        // 补种模式：镜像已落对面槽位、启动标志已拨回，不重启。
        // 复用失败路径的清理把 OTA 运行时状态归位（inProgress/parkGuard/window），
        // 否则不重启会让这些状态永久卡住。
        s_otaSeedNoBoot = false;
        wifiWebServer.send(200, "text/plain", "ACK:SEED_OK\n");
        recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
        resetOtaAfterFailedUpload();
        return;
    }
    wifiWebServer.send(200, "text/plain", "ACK:UPDATE_OK\n");
    recordWifiWebHandlerDt(startedMs, wifiWebHttpMaxDtMs);
    // 故障灯效延续到重启后：setup() 取标记重新启动乱闪，直到开机蜂鸣器播完
    markLedOtaGlitchAfterReboot();
    // v1.10.16: delay(100) -> yield() 让 WDT 喂狗；HTTP 响应已 send() 完成，
    // ESP.restart() 前无需阻塞等待。yield() 循环保持相同的 100ms 窗口。
    { unsigned long _t = millis(); while ((unsigned long)(millis() - _t) < 100) yield(); }
    ESP.restart();
}

// ─── wifi_web 任务（v1.10.17 loop-hang fix）─────────────────────────────
// 历史：handleClient() 跑在主 loopTask 内，core 3.3.10 的 NetworkClient::write()
// = select(1s)×10 次重试，客户端 TCP 停滞时单次 HTTP 应答（send 头/体两次写）
// 最长阻塞 ~20s，主 loop 跟着停摆（实测 web_http_dt_max=18997ms）。现在由本
// 独立任务周期驱动 handleClient()，阻塞只影响 HTTP 应答延迟，不再冻结控制回路。
// v1.10.17 起，响应体走文件上方的停滞客户端写防护（非阻塞分块直写 + 无进展
// 放弃），停滞客户端在 WIFI_WEB_STALL_TIMEOUT_MS 量级内被关闭，本任务不再
// 被单个客户端卡 ~10s，其他 HTTP 请求也不会随之整体超时。
//
// 看门狗策略：本任务不订阅 esp_task_wdt——一次 HTTP OTA 上传会在 handleClient()
// 内合法运行数分钟，任何小于它的超时都会把正常 OTA 误判成死机复位。改用软看护：
// 单次 handleClient 超过 WIFI_WEB_TASK_STALL_WARN_MS 且非 OTA 上传时打告警日志，
// 叠加 STATUS 已有的 web_http_dt_max 指标；控制安全由 loopTask 的 TWDT 兜底
// （LoopDiagnostics）。OTA 期间的 503 中间件、遥测抑制、parkGuard 强制语义不变。
static TaskHandle_t s_wifiWebTaskHandle = nullptr;
// true = 任务创建成功；false = 回退主 loop 直驱（低堆下 8KB 栈分配可能失败）
static volatile bool s_wifiWebTaskRunning = false;
static uint32_t s_wifiWebTaskStallWarns = 0;

static void wifiWebConsoleTask(void* arg)
{
    (void)arg;
    for (;;) {
        vTaskDelay(pdMS_TO_TICKS(WIFI_WEB_TASK_POLL_INTERVAL_MS));
        // 驱动门槛与原 updateWebConsoleServer 一致：AP console 或 STA 任一就绪才驱动；
        // consoleStarted/staConnected 由主 loop 维护，bool 读跨任务安全。
        if (!wifiRuntime.consoleStarted && !wifiRuntime.staConnected) continue;
        unsigned long stageStart = millis();
        wifiWebServer.handleClient();
        unsigned long stageDt = millis() - stageStart;
        if (stageDt > wifiWebHttpMaxDtMs) wifiWebHttpMaxDtMs = stageDt;
        // 软看护：OTA 上传期间豁免（合法长跑），其余场景说明有客户端 TCP 停滞
        if (stageDt > WIFI_WEB_TASK_STALL_WARN_MS && !otaRuntime.inProgress) {
            s_wifiWebTaskStallWarns++;
            mus4Logf("web", "http task busy %lums (client TCP stall?)", stageDt);
        }
    }
}

void setupWebConsoleServer()
{
    // v1.7.28：OTA 上传期间，浏览器轮询 /api/status、/api/log、/api/data 等会
    // 占用同步 WebServer 的单客户端处理能力和 LWIP TCP socket。通过 middleware
    // 在 inProgress 期间对非 /update 请求快速返回 503，让浏览器立即释放连接，
    // 避免 OTA 大文件传输被并发 HTTP 请求挤占资源导致连接被 reset。
    wifiWebServer.addMiddleware([](WebServer &server, Middleware::Callback next) -> bool {
        if (otaRuntime.inProgress && server.uri() != "/update") {
            server.send(503, "text/plain", "OTA in progress\n");
            return false;
        }
        return next();
    });
    wifiWebServer.on("/", HTTP_GET, handleWifiWebRoot);
    wifiWebServer.on("/judge", HTTP_GET, handleWifiWebJudge);
    wifiWebServer.on("/drift", HTTP_GET, handleWifiWebDrift);
    wifiWebServer.on("/favicon.png", HTTP_GET, handleWifiWebFavicon);
    wifiWebServer.on("/favicon.ico", HTTP_GET, handleWifiWebFavicon);
    wifiWebServer.on("/connecttest.txt", HTTP_GET, handleWifiWebWindowsConnectTest);
    wifiWebServer.on("/ncsi.txt", HTTP_GET, handleWifiWebWindowsNcsi);
    wifiWebServer.on("/redirect", HTTP_GET, handleWifiWebCaptivePortalRedirectPage);
    wifiWebServer.on("/hotspot-detect.html", HTTP_GET, handleWifiWebCaptivePortal);
    wifiWebServer.on("/library/test/success.html", HTTP_GET, handleWifiWebCaptivePortal);
    wifiWebServer.on("/success.txt", HTTP_GET, handleWifiWebCaptivePortal);
    wifiWebServer.on("/generate_204", HTTP_GET, handleWifiWebCaptivePortal);
    wifiWebServer.on("/gen_204", HTTP_GET, handleWifiWebCaptivePortal);
    wifiWebServer.on("/mobile/status.php", HTTP_GET, handleWifiWebCaptivePortal);
    wifiWebServer.on("/connectivity-check.html", HTTP_GET, handleWifiWebCaptivePortal);
    wifiWebServer.on("/api/status", HTTP_GET, handleWifiWebStatus);
    wifiWebServer.on("/api/slot-info", HTTP_GET, handleWifiWebSlotInfo);
    wifiWebServer.on("/api/switch-slot", HTTP_POST, handleWifiWebSwitchSlot);
    wifiWebServer.on("/api/update-status", HTTP_GET, handleWifiWebUpdateStatus);
    wifiWebServer.on("/api/update-check", HTTP_POST, handleWifiWebUpdateCheck);
    wifiWebServer.on("/api/update-install", HTTP_POST, handleWifiWebUpdateInstall);
    wifiWebServer.on("/api/update-channel", HTTP_GET, handleWifiWebUpdateChannelGet);
    wifiWebServer.on("/api/update-channel", HTTP_POST, handleWifiWebUpdateChannelSet);
    wifiWebServer.on("/api/cmd", HTTP_POST, handleWifiWebCommand);
    wifiWebServer.on("/api/devmode", HTTP_GET, handleWifiWebDevMode);
    wifiWebServer.on("/api/devmode", HTTP_POST, handleWifiWebDevModeSet);
    wifiWebServer.on("/api/joystick-cal", HTTP_GET, handleWifiWebJoystickCal);
    wifiWebServer.on("/api/joystick-cal", HTTP_POST, handleWifiWebJoystickCalSet);
    wifiWebServer.on("/api/wifi-ap", HTTP_GET, handleWifiWebAp);
    wifiWebServer.on("/api/wifi-ap", HTTP_POST, handleWifiWebApSet);
    wifiWebServer.on("/api/wifi-sta", HTTP_GET, handleWifiWebSta);
    wifiWebServer.on("/api/wifi-sta", HTTP_POST, handleWifiWebStaSet);
    wifiWebServer.on("/api/wifi-sta/password", HTTP_GET, handleWifiWebStaPassword);
    wifiWebServer.on("/api/wifi-sta/scan", HTTP_GET, handleWifiWebStaScan);
    wifiWebServer.on("/api/wifi-sta/clear", HTTP_POST, handleWifiWebStaClear);
    wifiWebServer.on("/api/wifi-sta/history", HTTP_GET, handleWifiWebStaHistory);
    wifiWebServer.on("/api/wifi-sta/history/delete", HTTP_POST, handleWifiWebStaHistoryDelete);
    wifiWebServer.on("/api/host-wifi-status", HTTP_GET, handleWifiWebHostWifiStatus);
    wifiWebServer.on("/api/hostip", HTTP_POST, handleWifiWebHostIpSet);
    wifiWebServer.on("/api/judge-config", HTTP_GET, handleWifiWebJudgeConfig);
    wifiWebServer.on("/api/judge-config", HTTP_POST, handleWifiWebJudgeConfigSet);
    wifiWebServer.on("/api/judge-config/reset", HTTP_POST, handleWifiWebJudgeConfigReset);
    wifiWebServer.on("/api/mute", HTTP_GET, handleWifiWebMuteGet);
    wifiWebServer.on("/api/mute", HTTP_POST, handleWifiWebMuteSet);
    wifiWebServer.on("/api/language", HTTP_GET, handleWifiWebLanguageGet);
    wifiWebServer.on("/api/language", HTTP_POST, handleWifiWebLanguageSet);
    wifiWebServer.on("/api/led-blink", HTTP_GET, handleWifiWebLedBlinkGet);
    wifiWebServer.on("/api/led-blink", HTTP_POST, handleWifiWebLedBlinkSet);
    wifiWebServer.on("/api/drift-config", HTTP_GET, handleWifiWebDriftConfig);
    wifiWebServer.on("/api/drift-config", HTTP_POST, handleWifiWebDriftConfigSet);
    wifiWebServer.on("/api/drift-config/reset", HTTP_POST, handleWifiWebDriftConfigReset);
    wifiWebServer.on("/api/log", HTTP_GET, handleWifiWebLog);
    wifiWebServer.on("/api/data", HTTP_GET, handleWifiWebData);
    wifiWebServer.on("/update", HTTP_GET, handleWifiWebUpdateGet);
    wifiWebServer.on("/update", HTTP_POST, handleWifiWebUpdatePost, handleWifiWebUpdateUpload);
    wifiWebServer.onNotFound(handleWifiWebCaptivePortalNotFound);
    // Load the persisted Web UI language preference once at server init (default: auto)
    loadWebUiLanguagePreference();
    // 恢复上位机上报的局域网 IP（Issue #270）：重启后 DC 顶栏 Donkey /
    // DonkeyDrifter 链接首屏即用 IP，不等下一次 30s 周期上报
    loadHostReportedIpPreference();
    wifiWebServer.begin();
#if WIFI_WEB_TASK_ENABLED
    // v1.10.17：在 server.begin() 之后创建驱动任务，保证路由注册与监听先就绪。
    // 语言偏好在 setup（主 loop）阶段加载、此后仅 Web 任务读写，跨任务边界安全。
    if (xTaskCreatePinnedToCore(wifiWebConsoleTask, WIFI_WEB_TASK_NAME, WIFI_WEB_TASK_STACK_SIZE,
                                nullptr, WIFI_WEB_TASK_PRIORITY, &s_wifiWebTaskHandle,
                                WIFI_WEB_TASK_CORE) == pdPASS) {
        s_wifiWebTaskRunning = true;
    } else {
        // 低堆回退：保持 v1.10.16 行为（主 loop 直驱，见 updateWebConsoleServer），
        // Web 仍可用但阻塞风险回归；STATUS 的 web_http_dt_max 会随之变大。
        mus4LogLine("web", "wifi_web task create failed, fallback to loop");
    }
#endif
}

void updateWebConsoleServer()
{
    // v1.7.18 起 AP/STA 互斥切换：STA-only 状态下 wifiConsoleStarted 会被
    // stopWifiApForStaOnly() 主动置 false（含义聚焦到「AP 服务是否就绪」），
    // 但 wifiWebServer 仍在 STA 接口监听，HTTP 必须继续被驱动；否则浏览器
    // 通过 STA IP 访问会被 TCP RST。Web Console 的驱动门槛改为「AP 或 STA
    // 有一个就绪」，与 AP 入口生命周期解耦。
    if (!ws.consoleStarted && !ws.staConnected) return;
    unsigned long now = millis();
    if (lastWifiWebUpdateMs != 0) {
        uint32_t dt = (uint32_t)(now - lastWifiWebUpdateMs);
        if (dt > wifiWebUpdateMaxDtMs) wifiWebUpdateMaxDtMs = dt;
    }
    lastWifiWebUpdateMs = now;
    // OTA 上传期间（v1.10.17 起在 wifi_web 任务内进行）继续采样遥测数据没有
    // 意义，还会增加主循环开销；跳过采样，遥测抑制语义与 v1.10.16 保持一致。
    unsigned long stageStart = millis();
    uint32_t stageDt = 0;
    if (!otaRuntime.inProgress) {
        stageStart = millis();
        sampleWifiWebData();
        stageDt = (uint32_t)(millis() - stageStart);
        if (stageDt > wifiWebSampleMaxDtMs) wifiWebSampleMaxDtMs = stageDt;
    }
    // 配网响应（STATUS|/OK|/FAIL|）由 MUS4_FW.ino 的 handleSerial2() 统一解析并
    // 更新 hostWifiStatus/hostWifiIp/hostWifiError（v1.10.17 起为 char 数组）。
    // 此处不再直接读 Serial2，避免与 handleSerial2() 的逐字节状态机形成双消费
    // 者竞争，也避免 readStringUntil 在半行数据上阻塞拖慢 Web 主循环。
    //
    // v1.10.17：handleClient() 已移至 wifi_web 任务；仅当任务创建失败时在主
    // loop 直驱兜底（保留 v1.10.16 行为，阻塞风险回归但 Web 可用）。
#if WIFI_WEB_TASK_ENABLED
    if (!s_wifiWebTaskRunning) {
        unsigned long httpStart = millis();
        wifiWebServer.handleClient();
        uint32_t httpDt = (uint32_t)(millis() - httpStart);
        if (httpDt > wifiWebHttpMaxDtMs) wifiWebHttpMaxDtMs = httpDt;
    }
#else
    stageStart = millis();
    wifiWebServer.handleClient();
    stageDt = (uint32_t)(millis() - stageStart);
    if (stageDt > wifiWebHttpMaxDtMs) wifiWebHttpMaxDtMs = stageDt;
#endif
}

#endif
