"""一键固件更新（v1.10.18）：mus4_update 库 / Web API / 开机自动安装 / 前端顶栏按钮
的源码级断言（沿用本仓库 feature-flag 测试范式：断言关键实现片段存在且次序正确）。"""

import pathlib
import re

PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
UPDATER_H = PROJECT_ROOT / "libraries" / "mus4_update" / "src" / "FirmwareUpdater.h"
UPDATER_CPP = PROJECT_ROOT / "libraries" / "mus4_update" / "src" / "FirmwareUpdater.cpp"
WEB_SERVER = PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp"
WEB_ASSETS = PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h"
SKETCH = PROJECT_ROOT / "MUS4_FW.ino"
CONFIG = PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "FirmwareConfig.h"
PUBLISH = PROJECT_ROOT / "tools" / "publish_release.py"
CLOUD_REPORTER = PROJECT_ROOT / "libraries" / "mus4_cloud" / "src" / "CloudReporter.cpp"


def test_config_defines_auto_update_gate_and_repo():
    source = CONFIG.read_text(encoding="utf-8")
    assert "#define ENABLE_FIRMWARE_AUTO_UPDATE" in source
    assert '#define MUS4_UPDATE_REPO_DEFAULT "DonkeyDrift/Firmware"' in source


def test_updater_stages_with_seed_semantics_and_pending_flag():
    source = UPDATER_CPP.read_text(encoding="utf-8")
    # 下载后补种语义：Update.end(true) 后把启动标志拨回当前运行槽位（重试一次）
    assert "esp_ota_set_boot_partition(running)" in source
    # NVS 待装标志（namespace "mus4"，与固件其它偏好转key风格一致）
    assert '"upd_pending"' in source
    assert '"upd_pending_tag"' in source
    assert '"upd_pending_slot"' in source
    assert '"upd_pending_size"' in source
    assert '"upd_pending_sha"' in source
    assert '"upd_channel"' in source
    # 摘要校验：digest 存在即强制校验，格式不符拒绝下载
    assert 'target.digest.startsWith(prefix)' in source
    assert '"sha256 mismatch (release digest)"' in source
    assert '"asset digest format invalid, refusing"' in source
    # TLS 堆门限（Issue #222）与低堆零分配跳过；门限必须匹配实车画像
    # （free8≈42–47KB、max_blk≈40.9KB），严格 64KB 会把唯一查新窗口关死
    assert "heap_caps_get_free_size(MALLOC_CAP_8BIT)" in source
    assert "heap_caps_get_largest_free_block(MALLOC_CAP_8BIT)" in source
    assert "kHeapFreeFloorBoot = 40 * 1024" in source
    assert "kHeapMaxBlockFloorBoot = 34 * 1024" in source
    assert "kHeapFreeFloorStrict = 64 * 1024" in source
    assert "kHeapMaxBlockFloorStrict = 49 * 1024" in source
    assert "kEarlyWindowMs" in source
    assert "const bool strict = millis() >= kEarlyWindowMs" in source
    # 云端上报与一键更新共享 TLS 锁，禁止双握手并发打穿 8BIT 池（Issue #222）
    assert '#include "CloudReporter.h"' in source
    assert "mus4cloud::sharedTlsMutex()" in source
    assert source.count("TlsLease tlsLease;") >= 2
    # HTTPS 超时必须短于 loopTask 看门狗，避免 GitHub 慢握手触发 TASK_WDT
    assert "kConnectTimeoutMs = 3000" in source
    assert "kReadTimeoutMs = 5000" in source
    # NetworkClientSecure::peek() 内部无 yield 忙等，查新 JSON 必须走 JsonInput
    assert "class JsonInput" in source
    assert "JsonInput input(*body)" in source
    assert "vTaskDelay(pdMS_TO_TICKS(1))" in source
    # DNS/TLS 阻塞期间必须让控制 loop 与 idle 可调度：core1/priority0
    assert "nullptr, 0, nullptr, 1" in source
    # 正常路径复用云端 TLS worker，避免额外 8KB 任务栈压垮 TLS 堆
    assert "mus4cloud::requestTlsJob(runFirmwareUpdateJob)" in source
    assert "void runFirmwareUpdateJob()" in source
    # 版本比较容忍 v 前缀；Beta 渠道按 semver 取最新 prerelease
    assert "semverGreater(" in source
    assert "prerelease" in source
    assert "/releases?per_page=10" in source
    assert "/releases/latest" in source


def test_updater_yields_to_manual_ota_and_park_guard():
    source = UPDATER_CPP.read_text(encoding="utf-8")
    # 下载写闪存期间 Park Locked + 故障灯效，结束归还
    assert "forceWifiOtaParkLocked()" in source
    assert "startLedOtaGlitch()" in source
    assert "stopLedOtaGlitch()" in source
    assert "otaRuntime.parkGuardActive = false" in source
    # 手动优先：让位钩子清目标与待装标志，中止标志被 worker 消费（不残留误中止后续下载）
    assert "bool noteManualOverride()" in source
    assert "pendingFlagClear();" in source
    assert "if (s_abortRequested) s_abortRequested = false;" in source
    # 下载目标在状态锁内快照，noteManualOverride 清目标与 worker 读取互斥（Issue #238）
    assert "takeDownloadTargetSnapshot" in source
    assert "manual override refused: background download still running" in source


def test_dev_mode_open_window_does_not_block_background_download():
    source = UPDATER_CPP.read_text(encoding="utf-8")
    # DEV 模式常驻 OTA 窗口只是「开放/监听」，不应占住下载互斥；
    # 互斥只看真实上传（inProgress）与非 DEV 的普通手动窗口（Issue #236）
    assert "otaRuntime.inProgress || (otaRuntime.windowOpen && !wifiRuntime.devModeEnabled)" in source
    assert "extern WifiRuntimeState wifiRuntime" in source
    # 与真实 OTA 上传的互斥由下载循环内的 inProgress 检查兜底
    assert source.count("if (otaRuntime.inProgress) {") >= 1


def test_boot_applies_staged_install_before_partition_cleanup():
    sketch = SKETCH.read_text(encoding="utf-8")
    assert "#include \"FirmwareUpdater.h\"" in sketch
    assert "mus4update::loadUpdateChannelPreference();" in sketch
    assert "mus4update::consumePendingBootInstall()" in sketch
    assert "mus4update::updateFirmwareUpdater();" in sketch
    # 次序：偏好加载在 Web 控制台启动前；待装检查在 OTA 分区清理之后立即执行，
    # 且检查通过时立即重启进入暂存固件（断电重启的自动安装路径）
    assert sketch.index("loadUpdateChannelPreference();") < sketch.index("setupWifiConsole();")
    consume_at = sketch.index("mus4update::consumePendingBootInstall()")
    restart_at = sketch.index("ESP.restart();", consume_at)
    assert restart_at - consume_at < 200


def test_boot_install_binds_pending_flag_to_slot_identity():
    source = UPDATER_CPP.read_text(encoding="utf-8")
    # 待装标志记录槽位标签/镜像大小/SHA-256，消费时逐项校验（Issue #235）
    assert "PendingInstallInfo" in source
    assert "sha256OfSlot" in source
    consume_at = source.index("bool consumePendingBootInstall()")
    consume_body = source[consume_at:consume_at + 3200]
    # 槽位标签不匹配（含旧版残留标志）→ 清标志不切槽
    assert "strcmp(next->label, pending.slot)" in consume_body
    assert "pending slot" in consume_body
    # 镜像大小越界/摘要缺失 → 清标志不切槽
    assert "pending.imageSize == 0 || pending.imageSize > next->size" in consume_body
    # 摘要与槽位实际内容不符 → 清标志不切槽
    assert "sha256OfSlot(next, pending.imageSize, slotSha)" in consume_body
    assert "slot digest mismatch" in consume_body
    # 校验次序：身份校验全部在版本比较与切槽之前
    assert consume_body.index("strcmp(next->label, pending.slot)") < consume_body.index("semverGreater")
    assert consume_body.index("sha256OfSlot") < consume_body.index("esp_ota_set_boot_partition")
    # staged 恢复路径同款身份校验（查新恢复内存态前不得放行被覆盖的槽位）
    restore_at = source.index("bool restoreStagedFromNvs()")
    restore_body = source[restore_at:restore_at + 1600]
    assert "sha256OfSlot(next, pending.imageSize, slotSha)" in restore_body


def test_web_console_update_api_registered_and_install_restarts():
    source = WEB_SERVER.read_text(encoding="utf-8")
    for route in [
        '"/api/update-status"',
        '"/api/update-check"',
        '"/api/update-install"',
        '"/api/update-channel"',
    ]:
        assert route in source
    install_at = source.index("static void handleWifiWebUpdateInstall()")
    install_body = source[install_at:install_at + 2400]
    # 安装端点与手动 OTA 同款鉴权；未暂存 409；切槽前 Park Locked；成功后重启
    assert "isWifiWebUpdateAuthOk()" in install_body
    assert "NACK:NO_STAGED_UPDATE" in install_body
    assert "forceWifiOtaParkLocked()" in install_body
    assert "ESP.restart();" in install_body
    # 手动 OTA 上传与手动切槽都先让一键更新让位；worker 不让位时拒绝（409/OTA_BUSY）
    assert source.count("mus4update::noteManualOverride()") >= 2
    assert source.count("if (!mus4update::noteManualOverride())") >= 2
    assert source.count("NACK:OTA_BUSY") >= 2


def test_channel_set_requires_auth_before_nvs_write():
    source = WEB_SERVER.read_text(encoding="utf-8")
    set_at = source.index("static void handleWifiWebUpdateChannelSet()")
    set_body = source[set_at:set_at + 1200]
    # 渠道切换与更新检查/安装同款鉴权：未认证 401，且不得触达 NVS 写入
    assert "isWifiWebUpdateAuthOk()" in set_body
    assert "NACK:AUTH_REQUIRED" in set_body
    assert set_body.index("isWifiWebUpdateAuthOk()") < set_body.index("hasArg")
    assert set_body.index("NACK:AUTH_REQUIRED") < set_body.index("saveUpdateChannelPreference")


def test_web_console_frontend_button_states_and_settings_row():
    source = WEB_ASSETS.read_text(encoding="utf-8")
    # 顶栏按钮：版本号前、椭圆胶囊展开、下载百分比、staged 安装态样式
    assert 'id="updBtn"' in source
    assert source.index('id="updBtn"') < source.index('id="versionLabel"')
    assert ".updBtn.expanded" in source
    assert "updPct" in source
    assert ".updBtn.staged" in source
    # 轮询接入初始化序列；自适应节奏函数存在
    assert "pollUpdateStatus();scheduleUpdPoll();" in source
    assert "function scheduleUpdPoll()" in source
    # 设置页渠道行与切换函数
    assert 'id="updChannelGroup"' in source
    assert "setUpdateChannel('stable')" in source
    assert "setUpdateChannel('beta')" in source
    assert 'data-i18n="settings.update"' in source
    # i18n zh/en 键完全成对（15 个 upd/toast.upd 键）
    zh = set(re.findall(r"I18N\.zh\['((?:toast\.)?upd\.[^']+)'\]", source))
    en = set(re.findall(r"I18N\.en\['((?:toast\.)?upd\.[^']+)'\]", source))
    assert zh and zh == en
    # 确认弹窗带版本号占位符替换
    assert "upd.confirmTitle" in source and "%V" in source


def test_cloud_reporter_has_single_tls_job_definition():
    source = CLOUD_REPORTER.read_text(encoding="utf-8")
    # The ENABLE_CLOUD_REPORT implementation owns the queue; the disabled stub
    # must not redefine the same external symbol.
    assert source.count("void requestTlsJob(") == 1


def test_publish_script_encodes_release_convention():
    source = PUBLISH.read_text(encoding="utf-8")
    assert 'PRERELEASE_BRANCH = "Tony"' in source
    assert 'STABLE_BRANCH = "main"' in source
    assert "MUS4_FW.ino.bin" in source
