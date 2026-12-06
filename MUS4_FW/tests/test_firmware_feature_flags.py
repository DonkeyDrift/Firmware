import pathlib
import re


PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
MUS4_SKETCH = PROJECT_ROOT / "MUS4_FW.ino"
FIRMWARE_SOURCE_PATHS = [
    MUS4_SKETCH,
    PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "FirmwareConfig.h",
    PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h",
    PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "StringPrint.h",
    PROJECT_ROOT / "libraries" / "mus4_log" / "src" / "JsonUtil.h",
    PROJECT_ROOT / "libraries" / "mus4_log" / "src" / "JsonUtil.cpp",
    PROJECT_ROOT / "libraries" / "mus4_i2c" / "src" / "I2CBusTools.h",
    PROJECT_ROOT / "libraries" / "mus4_i2c" / "src" / "I2CBusTools.cpp",
    PROJECT_ROOT / "libraries" / "mus4_ui" / "src" / "LedStatus.h",
    PROJECT_ROOT / "libraries" / "mus4_ui" / "src" / "LedStatus.cpp",
    PROJECT_ROOT / "libraries" / "mus4_log" / "src" / "Mus4Log.h",
    PROJECT_ROOT / "libraries" / "mus4_log" / "src" / "Mus4Log.cpp",
    PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "JoystickCalibration.h",
    PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "JoystickCalibration.cpp",
    PROJECT_ROOT / "libraries" / "mus4_i2c" / "src" / "Sensors.h",
    PROJECT_ROOT / "libraries" / "mus4_i2c" / "src" / "Sensors.cpp",
    PROJECT_ROOT / "libraries" / "mus4_diag" / "src" / "GamepadMode.h",
    PROJECT_ROOT / "libraries" / "mus4_diag" / "src" / "GamepadMode.cpp",
    PROJECT_ROOT / "libraries" / "mus4_rc" / "src" / "RcFilter.h",
    PROJECT_ROOT / "libraries" / "mus4_rc" / "src" / "RcFilter.cpp",
    PROJECT_ROOT / "libraries" / "mus4_rc" / "src" / "RcPwmCapture.h",
    PROJECT_ROOT / "libraries" / "mus4_rc" / "src" / "RcPwmCapture.cpp",
    PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "ControlMixer.h",
    PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "ControlMixer.cpp",
    PROJECT_ROOT / "libraries" / "mus4_safety" / "src" / "SafetyState.h",
    PROJECT_ROOT / "libraries" / "mus4_safety" / "src" / "SafetyState.cpp",
    PROJECT_ROOT / "libraries" / "mus4_safety" / "src" / "ActuatorOutput.h",
    PROJECT_ROOT / "libraries" / "mus4_safety" / "src" / "ActuatorOutput.cpp",
    PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "CommandParser.h",
    PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "CommandParser.cpp",
    PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "CommandDispatcher.h",
    PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "CommandDispatcher.cpp",
    PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "LocalCommands.h",
    PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "LocalCommands.cpp",
    PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "SerialLineReader.h",
    PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "SerialLineReader.cpp",
    PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "WifiConsoleTypes.h",
    PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "WirelessConsole.h",
    PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "WirelessConsole.cpp",
    PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiStaConfig.h",
    PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiStaConfig.cpp",
    PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiStaHistory.h",
    PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiStaHistory.cpp",
    PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiIdentity.h",
    PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiIdentity.cpp",
    PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "DriftAssist.h",
    PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "DriftAssist.cpp",
    PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "SteeringControl.h",
    PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "SteeringControl.cpp",
    PROJECT_ROOT / "libraries" / "mus4_diag" / "src" / "Diagnostics.h",
    PROJECT_ROOT / "libraries" / "mus4_diag" / "src" / "Diagnostics.cpp",
    PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "SerialBufferTypes.h",
    PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebLogBuffer.h",
    PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebLogBuffer.cpp",
    PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp",
    PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "WirelessConsole.cpp",
    PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiOta.h",
    PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiOta.cpp",
    PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebTelemetry.h",
    PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebTelemetry.cpp",
    PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.h",
    PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.cpp",
    PROJECT_ROOT / "libraries" / "mus4_auth" / "src" / "AuthService.h",
    PROJECT_ROOT / "libraries" / "mus4_auth" / "src" / "AuthService.cpp",
    PROJECT_ROOT / "libraries" / "mus4_auth" / "library.properties",
]
ARDUINO_WSL_SCRIPT = PROJECT_ROOT / "arduino-cli-wsl.ps1"
CONFIG_YAML = PROJECT_ROOT / "config.yaml"
WSLBUILD_YAML = PROJECT_ROOT / "wslbuild.yaml"
BUILD_INFO = PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "BuildInfo.h"
CHANGELOG = PROJECT_ROOT / "CHANGELOG.md"
SMART_PROVISIONING_SKETCH = PROJECT_ROOT / "examples" / "smart_provisioning" / "smart_provisioning.ino"
SMART_PROVISIONING_WEB_UI = PROJECT_ROOT / "examples" / "smart_provisioning" / "web_ui.h"


def firmware_source_text():
    return "\n".join(
        path.read_text(encoding="utf-8")
        for path in FIRMWARE_SOURCE_PATHS
        if path.exists()
    )


def test_local_libraries_path_is_configured_for_build_tools():
    wsl_script = ARDUINO_WSL_SCRIPT.read_text(encoding="utf-8")
    config = CONFIG_YAML.read_text(encoding="utf-8")
    wsl_config = WSLBUILD_YAML.read_text(encoding="utf-8")

    assert 'libraries_path: "libraries"' in config
    assert "libraries_path: libraries" in wsl_config
    assert "libraries_path" in wsl_script
    assert "--libraries" in wsl_script
    assert "$WSLWorkDir/$script:LibrariesPath" in wsl_script
    assert "$WSLProjectRoot/$script:LibrariesPath" in wsl_script


def test_wsl_upload_prefers_app_firmware_bin_and_excludes_auxiliary_bins():
    wsl_script = ARDUINO_WSL_SCRIPT.read_text(encoding="utf-8")

    assert "function Test-IsAppFirmwareBin" in wsl_script
    assert "function Get-AppFirmwareBin" in wsl_script
    for excluded in [
        "*_flashed.bin",
        "*.partitions.bin",
        "*.bootloader.bin",
        "*.merged.bin",
        "boot_app0*.bin",
    ]:
        assert excluded in wsl_script
    assert "Sort-Object @{Expression = { if ($_.Name -eq $PreferredName) { 0 } else { 1 } }}" in wsl_script
    assert "Get-AppFirmwareBin -SearchDirs $candidateBuildDirs -PreferredName $PreferredBinName" in wsl_script


def test_smart_provisioning_example_returns_ip_before_closing_ap():
    source = SMART_PROVISIONING_SKETCH.read_text(encoding="utf-8")

    assert "WiFi.mode(WIFI_AP_STA)" in source
    assert "server.on(\"/config\", HTTP_POST, handleConfig)" in source
    assert "server.send(statusCode, \"application/json\", body)" in source
    assert "WiFi.localIP().toString()" in source
    assert "scheduleApShutdown()" in source
    assert "WiFi.softAPdisconnect(true)" in source
    assert "dnsServer.processNextRequest()" in source
    assert "MDNS.begin(MDNS_HOSTNAME)" in source
    assert "Password: <redacted>" in source
    assert "WiFi.mode(WIFI_STA)" in source
    assert "delay(AP_SHUTDOWN_DELAY_MS)" not in source


def test_smart_provisioning_web_ui_polls_new_ip_and_falls_back_to_mdns():
    source = SMART_PROVISIONING_WEB_UI.read_text(encoding="utf-8")

    assert "fetch('/config'" in source
    assert "'Content-Type':'application/json'" in source
    assert "JSON.stringify({ssid,password})" in source
    assert "http://${ip}/" in source
    assert "mode:'no-cors'" in source
    assert "await sleep(2000)" in source
    assert "http://esp32.local/" in source
    assert "location.href=url" in source
    assert "手动打开" in source


def test_websocket_curve_data_feature_is_enabled_and_streams_logs():
    source = firmware_source_text()
    web_telemetry = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebTelemetry.cpp").read_text(encoding="utf-8")

    assert re.search(r"^#define\s+ENABLE_WIFI_WEBSOCKET_TELEMETRY\b", source, re.MULTILINE)
    assert "sendWebLogToSocket" in web_telemetry
    assert "webLogBufferSetSocketSink(sendWebLogToSocket)" in web_telemetry
    assert r'\"type\":\"log\"' in web_telemetry


def test_websocket_event_callback_does_not_invoke_log_sink_in_async_task():
    """v1.7.16：AsyncTCP task 上的 onEvent 回调不得直接调用 mus4LogLine / mus4Logf /
    appendWebLog —— 否则会触发 sendWebLogToSocket 在 AsyncTCP task 上写共享 String
    `wifiWebSocketPayload`，与 main loop 上的同一 String 操作并发 realloc 撕裂堆，
    最终表现为 `bad magic` 与设备 reboot。改为只在 main loop 消费连接事件标志。

    v1.7.17 进一步：onEvent 回调也不得调 sendWifiWebSocketHello —— 它内部也写
    共享 String。Hello 帧改由 main loop 在消费 pendingWsConnectEvent 时发出。"""

    web_telemetry = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebTelemetry.cpp").read_text(encoding="utf-8")

    handler_match = re.search(
        r"static void handleWifiWebSocketEvent\([^)]*\)\s*\{(.*?)^\}",
        web_telemetry,
        re.DOTALL | re.MULTILINE,
    )
    assert handler_match is not None, "未找到 handleWifiWebSocketEvent 函数体"
    body = handler_match.group(1)
    assert "mus4LogLine(" not in body, "handleWifiWebSocketEvent 不得调 mus4LogLine（会在 AsyncTCP task 触发 sink）"
    assert "mus4Logf(" not in body, "handleWifiWebSocketEvent 不得调 mus4Logf（同上）"
    assert "appendWebLog(" not in body, "handleWifiWebSocketEvent 不得调 appendWebLog（同上）"
    # v1.7.17：hello 帧也不能在 AsyncTCP task 发，否则继续与 main loop 撕共享 String。
    assert "sendWifiWebSocketHello(" not in body, "handleWifiWebSocketEvent 不得调 sendWifiWebSocketHello（共享 String race）"

    # 改用主循环消费的 volatile 标志。
    assert "volatile bool pendingWsConnectEvent" in web_telemetry
    assert "volatile bool pendingWsDisconnectEvent" in web_telemetry
    # updateWifiWebSocket 主循环里读标志后打日志 + 发 hello（sink/hello 唯一安全的触发点）。
    update_match = re.search(
        r"void updateWifiWebSocket\(\)\s*\{(.*?)^\}",
        web_telemetry,
        re.DOTALL | re.MULTILINE,
    )
    assert update_match is not None
    update_body = update_match.group(1)
    assert "pendingWsConnectEvent" in update_body
    assert "pendingWsDisconnectEvent" in update_body
    assert 'mus4LogLine("web", "ws connected")' in update_body
    assert 'mus4LogLine("web", "ws disconnected")' in update_body
    assert "sendWifiWebSocketHello(" in update_body, "main loop 必须在消费 pendingWsConnectEvent 时发 hello"


def test_websocket_text_payloads_never_share_a_static_string():
    """v1.7.17：杀掉 race 的根本一刀 —— 不再保留任何跨函数/跨上下文共享的 text 缓冲
    `static String wifiWebSocketPayload`。hello 和 log JSON 各自用栈上局部 String，
    Arduino `String::operator+=` 的 realloc 只触碰本函数私有堆块，永远不会被另一
    上下文 realloc 同一块。"""

    web_telemetry = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebTelemetry.cpp").read_text(encoding="utf-8")

    # 共享 String 必须消失（任何形式的命名 / 任何作用域）。
    assert "static String wifiWebSocketPayload" not in web_telemetry, (
        "static String wifiWebSocketPayload 必须删除：跨上下文共享会撕堆"
    )
    assert "wifiWebSocketPayload.reserve" not in web_telemetry, (
        "v1.7.17 后不再有共享 String，setup 也不应再 reserve 它"
    )

    # 两个发送函数体内必须各自声明 `String payload`（局部）。
    hello_match = re.search(
        r"static void sendWifiWebSocketHello\([^)]*\)\s*\{(.*?)^\}",
        web_telemetry,
        re.DOTALL | re.MULTILINE,
    )
    assert hello_match, "找不到 sendWifiWebSocketHello 函数体"
    assert "String payload" in hello_match.group(1), (
        "sendWifiWebSocketHello 必须用栈上局部 String payload"
    )

    sink_match = re.search(
        r"static void sendWebLogToSocket\([^)]*\)\s*\{(.*?)^\}",
        web_telemetry,
        re.DOTALL | re.MULTILINE,
    )
    assert sink_match, "找不到 sendWebLogToSocket 函数体"
    assert "String payload" in sink_match.group(1), (
        "sendWebLogToSocket 必须用栈上局部 String payload"
    )


def test_websocket_uses_broadcast_not_raw_client_pointer():
    """v1.7.16：消除裸 `wifiWebSocketClient` 指针 deref —— `WS_EVT_DISCONNECT` 在
    AsyncTCP task 上把指针置 nullptr 与 main loop 在 pushWifiWebSocketData /
    sendWebLogToSocket 中的检查 + 调用之间存在 TOCTOU。
    v1.7.26：支持多客户端并发观看曲线，日志与数据改为广播
    `wifiWebSocket.textAll(...)` / `wifiWebSocket.binaryAll(...)`，只序列化一次并
    通过共享 buffer 分发给所有 client，避免每个客户端重复序列化导致卡顿。"""

    web_telemetry = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebTelemetry.cpp").read_text(encoding="utf-8")

    # sendWebLogToSocket / pushWifiWebSocketData 必须用广播路径
    assert "wifiWebSocket.textAll(" in web_telemetry
    assert "wifiWebSocket.binaryAll(" in web_telemetry
    # 不再出现裸指针 ->text / ->binary，也不再按单 client id 发送
    assert "wifiWebSocketClient->text(" not in web_telemetry
    assert "wifiWebSocketClient->binary(" not in web_telemetry
    assert "wifiWebSocket.text(wifiWebSocketClientId," not in web_telemetry
    assert "wifiWebSocket.binary(wifiWebSocketClientId," not in web_telemetry


def test_websocket_supports_limited_multi_client():
    """v1.7.26：WebSocket 曲线通道应支持有限并发客户端（默认 2），避免第二个
    浏览器标签被强制关闭后回退到 HTTP 轮询，造成曲线卡顿。"""

    types_h = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "WifiConsoleTypes.h").read_text(encoding="utf-8")
    telemetry_cpp = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebTelemetry.cpp").read_text(encoding="utf-8")

    assert "WIFI_WEB_SOCKET_MAX_CLIENTS" in types_h
    assert "cleanupClients(WIFI_WEB_SOCKET_MAX_CLIENTS)" in telemetry_cpp
    assert "wifiWebSocket.count() >= WIFI_WEB_SOCKET_MAX_CLIENTS" in telemetry_cpp


def test_websocket_connect_limit_counts_the_new_client():
    async_ws = (PROJECT_ROOT / "libraries" / "ESP_Async_WebServer" / "src" / "AsyncWebSocket.cpp").read_text(encoding="utf-8")
    telemetry_cpp = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebTelemetry.cpp").read_text(encoding="utf-8")

    assert async_ws.index("_clients.emplace_back(request, this);") < async_ws.index(
        "_handleEvent(&_clients.back(), WS_EVT_CONNECT"
    )
    handler_match = re.search(
        r"static void handleWifiWebSocketEvent\([^)]*\)\s*\{(.*?)^\}",
        telemetry_cpp,
        re.DOTALL | re.MULTILINE,
    )
    assert handler_match is not None
    handler = handler_match.group(1)
    assert re.search(
        r"if \(wifiWebSocket\.count\(\) >= WIFI_WEB_SOCKET_MAX_CLIENTS\) \{\s*"
        r"client->close\(\);\s*return;",
        handler,
    )


def test_firmware_version_is_current_and_changelog_is_ordered():
    build_info = BUILD_INFO.read_text(encoding="utf-8")
    changelog = CHANGELOG.read_text(encoding="utf-8")

    assert '#define MUS4_FIRMWARE_VERSION "v1.10.39"' in build_info
    assert "v1.10.21" in changelog
    assert "v1.10.22" in changelog
    assert "v1.10.23" in changelog
    assert "v1.10.24" in changelog
    assert "v1.10.25" in changelog
    assert "v1.10.26" in changelog
    assert "v1.10.27" in changelog
    assert "v1.10.28" in changelog
    assert "v1.10.29" in changelog
    assert "v1.10.25" in changelog
    assert "v1.10.24" in changelog
    assert "v1.10.23" in changelog
    assert "v1.10.22" in changelog
    assert "v1.10.21" in changelog
    assert "v1.10.20" in changelog
    assert "v1.10.19" in changelog
    assert "v1.10.18" in changelog
    assert "v1.10.17" in changelog
    assert "v1.10.16" in changelog
    assert "v1.10.15" in changelog
    assert "v1.10.14" in changelog
    assert "v1.10.13" in changelog
    assert "v1.10.12" in changelog
    assert "v1.10.11" in changelog
    assert "v1.10.10" in changelog
    assert "v1.10.9" in changelog
    assert "v1.10.8" in changelog
    assert "v1.10.7" in changelog
    assert "v1.10.6" in changelog
    assert "v1.10.5" in changelog
    assert "v1.10.4" in changelog
    assert "v1.10.3" in changelog
    assert "v1.10.2" in changelog
    assert "v1.10.1" in changelog
    assert "v1.10.0" in changelog
    assert "v1.9.4" in changelog
    assert "v1.9.1" in changelog
    assert "v1.9.0" in changelog
    assert "v1.8.79" in changelog
    assert "v1.8.78" in changelog
    assert "v1.8.77" in changelog
    assert "v1.8.76" in changelog
    assert "v1.8.75" in changelog
    assert "v1.8.74" in changelog
    assert "v1.8.73" in changelog
    assert "v1.8.72" in changelog
    assert "v1.8.71" in changelog
    assert "v1.8.70" in changelog
    assert "v1.8.69" in changelog
    assert "v1.8.68" in changelog
    assert "v1.8.67" in changelog
    assert "v1.8.66" in changelog
    assert "v1.8.65" in changelog
    assert "v1.8.64" in changelog
    assert "v1.8.63" in changelog
    assert "v1.8.62" in changelog
    assert "v1.8.61" in changelog
    assert "v1.8.60" in changelog
    assert "v1.8.59" in changelog
    assert "v1.8.57" in changelog
    assert "v1.8.54" in changelog
    assert "v1.8.53" in changelog
    assert "v1.8.52" in changelog
    assert "v1.8.51" in changelog
    assert "v1.8.50" in changelog
    assert "v1.8.49" in changelog
    # 注意：v1.8.55/v1.8.56 被有意跳过（并行会话先占后弃、最终改跳 v1.8.57，本地 CHANGELOG 无这两条目的标题）
    assert "v1.8.48" in changelog
    assert "v1.8.47" in changelog
    assert "v1.8.46" in changelog
    assert "v1.8.45" in changelog
    assert "v1.8.44" in changelog
    # 注意：v1.8.43 被有意跳过（其它会话基于旧基点的构建正在车上运行、未以该形态回本仓库）
    assert "v1.8.42" in changelog
    assert "v1.8.41" in changelog
    assert "v1.8.39" in changelog
    assert "v1.8.38" in changelog
    assert "v1.8.37" in changelog
    assert "v1.8.36" in changelog
    assert "v1.8.35" in changelog
    assert "v1.8.33" in changelog
    assert "v1.8.32" in changelog
    assert "v1.8.31" in changelog
    assert "v1.8.30" in changelog
    assert "v1.8.29" in changelog
    assert "v1.8.28" in changelog
    assert "v1.8.27" in changelog
    assert "v1.8.26" in changelog
    assert "v1.8.25" in changelog
    assert "v1.8.24" in changelog
    assert "v1.8.23" in changelog
    assert "v1.8.22" in changelog
    assert "v1.8.20" in changelog
    assert "v1.8.19" in changelog
    assert "v1.8.18" in changelog
    assert "v1.8.17" in changelog
    assert "v1.8.16" in changelog
    assert "v1.8.15" in changelog
    assert "v1.8.14" in changelog
    assert "v1.8.13" in changelog
    assert "v1.8.12" in changelog
    assert "v1.8.11" in changelog
    assert "v1.8.8" in changelog
    assert "v1.8.7" in changelog
    assert "v1.8.6" in changelog
    assert "v1.8.4" in changelog
    assert "v1.8.3" in changelog
    assert "v1.8.2" in changelog
    assert "v1.8.1" in changelog
    assert "v1.8.0" in changelog
    assert "v1.7.99" in changelog
    assert "v1.7.98" in changelog
    assert "v1.7.97" in changelog
    assert "v1.7.96" in changelog
    assert "v1.7.95" in changelog
    assert "v1.7.94" in changelog
    assert "v1.7.93" in changelog
    assert "v1.7.92" in changelog
    assert "v1.7.91" in changelog
    assert "v1.7.90" in changelog
    assert "v1.7.89" in changelog
    assert "v1.7.88" in changelog
    assert "v1.7.87" in changelog
    assert "v1.7.86" in changelog
    assert "v1.7.85" in changelog
    assert "v1.7.84" in changelog
    assert "v1.7.83" in changelog
    assert "v1.7.82" in changelog
    assert "v1.7.80" in changelog
    assert "v1.7.79" in changelog
    assert "v1.7.78" in changelog
    assert "v1.7.77" in changelog
    assert "v1.7.76" in changelog
    assert "v1.7.75" in changelog
    assert "v1.7.74" in changelog
    assert "v1.7.73" in changelog
    # 条目顺序按日期+版本标题行比较（条目正文允许交叉引用其它版本号，不受影响）
    assert changelog.index("## 2026-09-11 v1.9.0") < changelog.index("## 2026-09-11 v1.8.79")
    assert changelog.index("## 2026-09-11 v1.8.79") < changelog.index("## 2026-09-10 v1.8.78")
    assert changelog.index("## 2026-09-10 v1.8.78") < changelog.index("## 2026-09-08 v1.8.77")
    assert changelog.index("## 2026-09-08 v1.8.77") < changelog.index("## 2026-09-07 v1.8.76")
    assert changelog.index("## 2026-09-07 v1.8.75") < changelog.index("## 2026-09-06 v1.8.74")
    assert changelog.index("## 2026-09-06 v1.8.73") < changelog.index("## 2026-09-06 v1.8.72")
    assert changelog.index("## 2026-09-06 v1.8.72") < changelog.index("## 2026-09-06 v1.8.71")
    assert changelog.index("## 2026-09-06 v1.8.71") < changelog.index("## 2026-09-06 v1.8.70")
    assert changelog.index("## 2026-09-06 v1.8.70") < changelog.index("## 2026-09-06 v1.8.69")
    assert changelog.index("## 2026-09-06 v1.8.69") < changelog.index("## 2026-09-06 v1.8.68")
    assert changelog.index("## 2026-09-06 v1.8.68") < changelog.index("## 2026-09-06 v1.8.67")
    assert changelog.index("## 2026-09-06 v1.8.67") < changelog.index("## 2026-09-03 v1.8.66")
    assert changelog.index("## 2026-09-03 v1.8.66") < changelog.index("## 2026-08-23 v1.8.65")
    assert changelog.index("## 2026-08-23 v1.8.65") < changelog.index("## 2026-08-23 v1.8.64")
    assert changelog.index("## 2026-08-23 v1.8.64") < changelog.index("## 2026-08-23 v1.8.63")
    assert changelog.index("## 2026-08-23 v1.8.63") < changelog.index("## 2026-08-23 v1.8.62")
    assert changelog.index("## 2026-08-23 v1.8.62") < changelog.index("## 2026-08-23 v1.8.61")
    assert changelog.index("## 2026-08-23 v1.8.61") < changelog.index("## 2026-08-23 v1.8.60")
    assert changelog.index("## 2026-08-23 v1.8.60") < changelog.index("## 2026-08-23 v1.8.58")
    assert changelog.index("## 2026-08-23 v1.8.58") < changelog.index("## 2026-08-22 v1.8.59")
    assert changelog.index("## 2026-08-22 v1.8.59") < changelog.index("## 2026-08-22 v1.8.57")
    assert changelog.index("## 2026-08-22 v1.8.57") < changelog.index("## 2026-08-22 v1.8.54")
    assert changelog.index("## 2026-08-22 v1.8.54") < changelog.index("## 2026-08-22 v1.8.53")
    assert changelog.index("## 2026-08-22 v1.8.53") < changelog.index("## 2026-08-22 v1.8.52")
    assert changelog.index("## 2026-08-22 v1.8.52") < changelog.index("## 2026-08-22 v1.8.51")
    assert changelog.index("## 2026-08-22 v1.8.51") < changelog.index("## 2026-08-22 v1.8.50")
    assert changelog.index("## 2026-08-22 v1.8.50") < changelog.index("## 2026-08-22 v1.8.49")
    assert changelog.index("## 2026-08-22 v1.8.49") < changelog.index("## 2026-08-22 v1.8.48")
    assert changelog.index("## 2026-08-22 v1.8.48") < changelog.index("## 2026-08-22 v1.8.47")
    assert changelog.index("## 2026-08-22 v1.8.47") < changelog.index("## 2026-08-22 v1.8.46")
    assert changelog.index("## 2026-08-22 v1.8.46") < changelog.index("## 2026-08-22 v1.8.45")
    assert changelog.index("## 2026-08-22 v1.8.45") < changelog.index("## 2026-08-22 v1.8.44")
    assert changelog.index("## 2026-08-22 v1.8.44") < changelog.index("## 2026-08-22 v1.8.42")
    assert changelog.index("## 2026-08-22 v1.8.42") < changelog.index("## 2026-08-22 v1.8.41")
    assert changelog.index("## 2026-08-22 v1.8.41") < changelog.index("## 2026-08-22 v1.8.39")
    assert changelog.index("## 2026-08-22 v1.8.39") < changelog.index("## 2026-08-21 v1.8.38")
    assert changelog.index("## 2026-08-21 v1.8.38") < changelog.index("## 2026-08-21 v1.8.37")
    assert changelog.index("## 2026-08-21 v1.8.37") < changelog.index("## 2026-08-21 v1.8.36")
    assert changelog.index("## 2026-08-21 v1.8.36") < changelog.index("## 2026-08-21 v1.8.35")
    assert changelog.index("## 2026-08-21 v1.8.35") < changelog.index("## 2026-08-21 v1.8.34")
    assert changelog.index("## 2026-08-21 v1.8.34") < changelog.index("## 2026-08-21 v1.8.33")
    assert changelog.index("## 2026-08-21 v1.8.33") < changelog.index("## 2026-08-21 v1.8.32")
    assert changelog.index("## 2026-08-21 v1.8.32") < changelog.index("## 2026-08-21 v1.8.31")
    assert changelog.index("## 2026-08-21 v1.8.31") < changelog.index("## 2026-08-21 v1.8.30")
    assert changelog.index("## 2026-08-21 v1.8.30") < changelog.index("## 2026-08-21 v1.8.29")
    assert changelog.index("## 2026-08-21 v1.8.29") < changelog.index("## 2026-08-21 v1.8.28")
    assert changelog.index("## 2026-08-21 v1.8.28") < changelog.index("## 2026-08-20 v1.8.27")
    assert changelog.index("## 2026-08-20 v1.8.27") < changelog.index("## 2026-08-20 v1.8.26")
    assert changelog.index("## 2026-08-20 v1.8.26") < changelog.index("## 2026-08-20 v1.8.25")
    assert changelog.index("## 2026-08-20 v1.8.25") < changelog.index("## 2026-08-20 v1.8.24")
    assert changelog.index("## 2026-08-20 v1.8.24") < changelog.index("## 2026-08-20 v1.8.23")
    assert changelog.index("## 2026-08-20 v1.8.23") < changelog.index("## 2026-08-20 v1.8.22")
    assert changelog.index("## 2026-08-20 v1.8.22") < changelog.index("## 2026-08-19 v1.8.20")
    assert changelog.index("## 2026-08-19 v1.8.20") < changelog.index("## 2026-08-19 v1.8.19")
    assert changelog.index("## 2026-08-19 v1.8.19") < changelog.index("## 2026-08-19 v1.8.18")
    assert changelog.index("## 2026-08-19 v1.8.18") < changelog.index("## 2026-08-19 v1.8.17")
    assert changelog.index("## 2026-08-19 v1.8.17") < changelog.index("## 2026-08-19 v1.8.16")
    assert changelog.index("## 2026-08-19 v1.8.16") < changelog.index("## 2026-08-19 v1.8.15")
    assert changelog.index("## 2026-08-19 v1.8.15") < changelog.index("## 2026-08-19 v1.8.14")
    assert changelog.index("## 2026-08-19 v1.8.14") < changelog.index("## 2026-08-19 v1.8.13")
    assert changelog.index("## 2026-08-19 v1.8.13") < changelog.index("## 2026-08-18 v1.8.12")
    assert changelog.index("## 2026-08-18 v1.8.12") < changelog.index("## 2026-08-18 v1.8.11")
    assert changelog.index("## 2026-08-18 v1.8.7") < changelog.index("## 2026-08-17 v1.8.6")
    assert changelog.index("## 2026-08-17 v1.8.6") < changelog.index("## 2026-08-17 v1.8.5")
    assert changelog.index("## 2026-08-17 v1.8.5") < changelog.index("## 2026-08-17 v1.8.4")
    assert changelog.index("## 2026-08-17 v1.8.4") < changelog.index("## 2026-08-17 v1.8.3")
    assert changelog.index("## 2026-08-17 v1.8.3") < changelog.index("## 2026-08-16 v1.8.2")
    assert changelog.index("## 2026-08-16 v1.8.2") < changelog.index("## 2026-08-16 v1.8.1")
    assert changelog.index("## 2026-08-16 v1.8.1") < changelog.index("## 2026-08-16 v1.8.0")
    assert changelog.index("## 2026-08-16 v1.8.0") < changelog.index("## 2026-08-16 v1.7.99")
    assert changelog.index("## 2026-08-16 v1.7.99") < changelog.index("## 2026-08-16 v1.7.98")
    assert changelog.index("## 2026-08-16 v1.7.98") < changelog.index("## 2026-08-16 v1.7.97")
    assert changelog.index("## 2026-08-16 v1.7.97") < changelog.index("## 2026-08-16 v1.7.96")
    assert changelog.index("## 2026-08-16 v1.7.96") < changelog.index("## 2026-08-15 v1.7.95")
    assert changelog.index("## 2026-08-15 v1.7.95") < changelog.index("## 2026-08-15 v1.7.94")
    assert changelog.index("## 2026-08-15 v1.7.94") < changelog.index("## 2026-08-15 v1.7.93")
    assert changelog.index("## 2026-08-15 v1.7.93") < changelog.index("## 2026-08-15 v1.7.92")
    assert changelog.index("## 2026-08-15 v1.7.92") < changelog.index("## 2026-08-15 v1.7.91")
    assert changelog.index("## 2026-08-15 v1.7.91") < changelog.index("## 2026-08-15 v1.7.90")
    assert changelog.index("## 2026-08-15 v1.7.90") < changelog.index("## 2026-08-15 v1.7.89")
    assert changelog.index("## 2026-08-15 v1.7.89") < changelog.index("## 2026-08-15 v1.7.88")
    assert changelog.index("## 2026-08-15 v1.7.88") < changelog.index("## 2026-08-15 v1.7.87")
    assert changelog.index("## 2026-08-15 v1.7.87") < changelog.index("## 2026-08-15 v1.7.86")
    assert changelog.index("## 2026-08-15 v1.7.86") < changelog.index("## 2026-08-15 v1.7.85")
    assert changelog.index("## 2026-08-15 v1.7.85") < changelog.index("## 2026-08-15 v1.7.84")
    assert changelog.index("## 2026-08-15 v1.7.84") < changelog.index("## 2026-08-15 v1.7.83")
    assert changelog.index("## 2026-08-15 v1.7.83") < changelog.index("## 2026-08-15 v1.7.82")
    assert changelog.index("## 2026-08-15 v1.7.82") < changelog.index("## 2026-08-15 v1.7.80")
    assert changelog.index("## 2026-08-15 v1.7.80") < changelog.index("## 2026-08-15 v1.7.79")
    assert changelog.index("## 2026-08-15 v1.7.79") < changelog.index("## 2026-08-15 v1.7.78")
    assert changelog.index("## 2026-08-15 v1.7.78") < changelog.index("## 2026-08-15 v1.7.77")
    assert changelog.index("## 2026-08-15 v1.7.77") < changelog.index("## 2026-08-15 v1.7.76")
    assert changelog.index("## 2026-08-15 v1.7.76") < changelog.index("## 2026-08-15 v1.7.75")


def test_console_state_cards_restore_apple_first_look():
    """v1.10.5：五张状态卡回到 v1.9.2 时代 Apple 初版外观——基础规则恢复共享变量
    （--line2 边框 + --cardGrad 底 + --cardShadow 阴影；v1.10.6 起圆角统一收敛为
    12px 档、过渡走 --ease）；v1.10.1 引入的座舱卡片专属变量
    （--stateCardGrad/--stateCardLine/--stateCardShadow，含 v1.10.4 的基础卡色
    统一取值）整体删除；网络卡 AP/STA/HOST 激活页签回到 var(--accentFill) 蓝。"""
    assets = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h"
    ).read_text(encoding="utf-8")

    # 基础规则恢复共享变量（v1.10.6：圆角 16/10 收敛为统一 12px 档，transition 走 --ease）
    assert ".stateCard{position:relative;overflow:hidden;border:1px solid var(--line2);border-radius:12px;padding:12px;background:var(--cardGrad);box-shadow:var(--cardShadow);transition:.25s var(--ease)}" in assets
    assert "html:root .stateCard{border-radius:12px}" in assets
    # 座舱卡片专属变量（深浅两套）整体删除，引用点随之消失
    assert "--stateCardGrad" not in assets
    assert "--stateCardLine" not in assets
    assert "--stateCardShadow" not in assets
    assert "background:var(--stateCardGrad)" not in assets
    assert "border:1px solid var(--stateCardLine)" not in assets
    # Apple 深化压平覆写不复活
    assert "html:root .stateValue{font-weight:600;letter-spacing:-.02em;line-height:1.15}" not in assets
    assert "html:root .stateMeta,html:root .stateHead{line-height:1.35}" not in assets
    # 微标签大写恢复：深化期 text-transform:none 覆写已删除
    # （v1.10.6：去全大写改 letter-spacing:0/font-weight:500，uppercase 全站仅保留 .stateHead）
    assert "html:root .stateMeta b,html:root .toggleLabel" not in assets
    assert "html:root .toggleLabel,html:root .settingsView .setRow h3{text-transform:none" not in assets
    assert ".stateMeta b{color:var(--ink3);font-size:11px;letter-spacing:0;font-weight:500}" in assets
    # 网络卡 AP/STA/HOST 激活页签回到 var(--accentFill) 蓝（v1.10.1 座舱青色覆写已删除）
    assert "#networkCard .netTabs button.active{background:#5cc8ff;color:#061019}" not in assets
    assert ".netTabs button.active{background:var(--accentFill);color:var(--onAccent);font-weight:800}" in assets


def test_refresh_wifi_sta_no_longer_auto_pops_handoff_modal():
    """v1.10.1：进入控制台不再自动弹出「STA 切换提示」——handoffShownForStaIp
    是 window 级变量、每次加载重置，只要车辆连着家用 Wi-Fi 就必弹；现仅保留
    Wi-Fi 切换流程内（saveWifiSta/waitWifiStaConnectionResult）的主动弹窗。"""
    assets = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h"
    ).read_text(encoding="utf-8")

    body = re.search(
        r"function refreshWifiSta\(forceFill=false\)\{(?P<body>.*?)\}\nfunction openWifiScanPopover",
        assets,
        re.DOTALL,
    ).group("body")
    assert "showWifiStaHandoffModal" not in body, "refreshWifiSta 不得再自动弹 handoff 窗"
    assert "sees connected IP" not in assets
    # 切换流程内的主动弹窗保留
    assert "showWifiStaHandoffModal({...j,connecting:true})" in assets

def test_sta_scan_popover_light_theme_selector():
    """v1.8.54：STA 配网「搜索网络」扫描弹层的浅色覆盖选择器必须带逗号。

    浅色主题块中 `.scanPopover` 与 `.foldHead` 之间漏逗号会拼成无效选择器
    `scanpopoverhtml`（元素不存在），导致浅色模式下扫描弹层与折叠头仍为深色。
    """
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")

    # Apple UI 改造：浅色差异收敛进 html[data-theme="light"] 变量块，
    # 扫描弹层只剩颜色/阴影覆盖（底色/边框由基础规则经 CSS 变量随主题切换）
    assert 'html[data-theme="light"] .scanPopover{color:var(--popInk);box-shadow:var(--scanShadow)}' in assets
    assert "scanPopoverhtml" not in assets
    # 弹层深浅底都齐全（基础规则 background:var(--card)，v1.10.0 起深色值为 Apple #1c1c1e，在 :root 变量块）
    assert ".scanPopover{display:none" in assets
    assert "--card:#1c1c1e" in assets


def test_mode_command_channel_and_arbitration():
    """Issue #111：固件支持通过命令设置车控模式，并与遥控器切换双向兼容。

    - ControlMixer 新增 setCarModeCommand + 后到者生效仲裁（hostMode/lastRcMode）。
    - CommandDispatcher 新增 MODE 命令（ACK:MODE / NACK:MODE_INVALID）。
    - WirelessConsole 放行模式命令（需认证，Park 下也允许）。
    - M:P 遥测帧提升为所有模式发送。
    """

    control_mixer_h = (PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "ControlMixer.h").read_text(encoding="utf-8")
    control_mixer_cpp = (PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "ControlMixer.cpp").read_text(encoding="utf-8")
    dispatcher_cpp = (PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "CommandDispatcher.cpp").read_text(encoding="utf-8")
    wireless_cpp = (PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "WirelessConsole.cpp").read_text(encoding="utf-8")
    sketch = MUS4_SKETCH.read_text(encoding="utf-8")

    assert "bool setCarModeCommand(int mode)" in control_mixer_h
    assert "bool setCarModeCommand(int mode)" in control_mixer_cpp
    assert "hostMode" in control_mixer_cpp
    assert "lastRcMode" in control_mixer_cpp

    assert r'out.printf("ACK:MODE %d\n", m)' in dispatcher_cpp
    assert 'out.println("NACK:MODE_INVALID")' in dispatcher_cpp
    assert "setCarModeCommand(m)" in dispatcher_cpp

    assert "bool isWirelessModeCommand(const String& line)" in wireless_cpp
    assert "if (isWirelessModeCommand(line)) return true" in wireless_cpp

    assert r'"M%d:P%d\n"' in sketch
    assert "模式帧 (所有模式" in sketch


def test_throttle_midpoint_commands_use_web_target():
    """v1.10.36：中点/上下限快捷操作固定 target=web（Issue #254）。

    #cmdTarget 默认是 serial；此前这些快捷操作把 SERVO_MID/MOTOR_MID/
    THROTTLE_MIN/MAX 发到 Serial2，固件不处理，表现为“没反应”。
    """
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")
    assert "async function sendWebCmd(v){const r=await fetch('/api/cmd?target=web'" in assets
    assert "await sendWebCmd('SERVO_MID '+sd)" in assets
    assert "await sendWebCmd('MOTOR_MID '+ed)" in assets
    assert "function setThrottleMin(v){sendWebCmd('THROTTLE_MIN '+v)}" in assets
    assert "function setThrottleMax(v){sendWebCmd('THROTTLE_MAX '+v)}" in assets


def test_throttle_slider_drag_not_overwritten_by_status():
    """v1.10.35：油门上下限滑条拖动期间不被状态回写覆盖（Issue #254）。

    旧实现 oninput 立即发命令且 updateState 每 200ms 把 tl/tu 写回滑块，
    导致拖动回弹/改不了值。新实现 input 只预览，change（松手）才提交，
    且拖动/焦点期间不回写滑块。
    """
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")
    assert 'oninput="rcThrottleRangeInput(\'min\',this)"' in assets
    assert 'onchange="rcThrottleRangeCommit(\'min\',this)"' in assets
    assert 'oninput="rcThrottleRangeInput(\'max\',this)"' in assets
    assert 'onchange="rcThrottleRangeCommit(\'max\',this)"' in assets
    assert "rcThrottleRangeLocked('min',tls)" in assets
    assert "rcThrottleRangeLocked('max',tus)" in assets
    assert "rcRangeEditing" in assets
    assert 'oninput="setThrottleMin(this.value)"' not in assets
    assert 'oninput="setThrottleMax(this.value)"' not in assets


def test_host_ip_report_channel():
    """v1.7.39：Serial2 新增 HOSTIP|<ipv4> 上行帧，ESP32 存运行时状态并在
    /api/status 输出 host_ip/host_ip_age_s，Web Console Network 卡片新增 HOST 分页。"""

    sketch = MUS4_SKETCH.read_text(encoding="utf-8")
    server = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp").read_text(encoding="utf-8")
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")

    # 固件侧：HOSTIP| 帧处理 + IPv4 严格校验
    assert 'strncmp(line, "HOSTIP|", 7)' in sketch
    assert "isValidIpv4Text(line + 7)" in sketch
    assert "hostReportedIpMs = millis();" in sketch

    # 状态输出：host_ip / host_ip_age_s 字段与运行时存储
    # v1.10.17：hostReportedIp 改 char[20]，STATUS printf 直接作 %s 参数
    assert 'char hostReportedIp[20] = "";' in server
    assert "host_ip=%s host_ip_age_s=%lu" in server
    assert "hostReportedIp.c_str()" not in server
    assert "\n        hostReportedIp,\n" in server

    # Web Console：Network 卡片 HOST 分页
    host_tab = '<button id="networkHostTab" type="button" onclick="setNetworkTab(' + chr(39) + 'host' + chr(39) + ')">HOST</button>'
    assert host_tab in assets
    assert "selected==='host'" in assets
    assert "s.host_ip||''" in assets

    # v1.7.41：HOST 分页隐藏齿轮设置按钮（AP/STA 分页保留，HOST 页无网络设置）
    assert '<button id="networkGear" class="gear"' in assets
    assert "networkGear.style.display=selected==='host'?'none':''" in assets


def test_wifi_hostip_report_endpoint():
    """v1.10.32：新增 WiFi HOSTIP 上报接口（Issue #252）。

    launcher 不接串口/USB 时，通过 HTTP POST /api/hostip?ip=<ipv4> 更新
    hostReportedIp/hostReportedIpMs，/api/status 的 host_ip 与 Serial2
    HOSTIP 共用；要求自定义请求头阻止浏览器跨站表单伪造。
    """

    server = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp").read_text(encoding="utf-8")

    assert 'wifiWebServer.on("/api/hostip", HTTP_POST, handleWifiWebHostIpSet);' in server
    assert "static void handleWifiWebHostIpSet()" in server
    assert 'wifiWebServer.arg("key") != "donkey-hostip"' in server
    assert "isValidHostIpv4Text(ip)" in server
    assert "strlcpy(hostReportedIp, ip.c_str(), sizeof(hostReportedIp));" in server
    assert "hostReportedIpMs = millis();" in server
    assert "ACK:HOSTIP_OK" in server
    assert "NACK:INVALID_IP" in server
    assert "NACK:FORBIDDEN" in server

    # 既有 Serial2 HOSTIP 通道保持
    sketch = MUS4_SKETCH.read_text(encoding="utf-8")
    assert 'strncmp(line, "HOSTIP|", 7)' in sketch
    assert "isValidIpv4Text(line + 7)" in sketch


def test_apply_wifi_sta_credentials_restores_ap_before_begin():
    """v1.7.19 起：发起 STA 连接前必须确保 AP_STA + AP 服务在线，否则 STA 在
    STA-only 状态下保存错误密码后会彻底失联（既无 AP 也无 STA）。"""

    source = firmware_source_text()
    apply_body = re.search(
        r"(?:static )?void applyWifiStaCredentials\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")

    assert "WiFi.getMode() != WIFI_AP_STA" in apply_body
    assert "WiFi.mode(WIFI_AP_STA)" in apply_body
    assert "WiFi.softAPIP() == IPAddress(0, 0, 0, 0)" in apply_body
    assert 'startWifiApServices("AP restored for STA apply")' in apply_body
    assert apply_body.index("WiFi.mode(WIFI_AP_STA)") < apply_body.index("WiFi.begin")
    assert apply_body.index("startWifiApServices") < apply_body.index("WiFi.begin")
    # v1.7.21：mode 切换后需要一小段时间让 STA netif 完成重建，否则 WiFi.begin()
    # 拿不到信道导致 timeout。
    # v1.10.16：delay(50) → wifiYieldDelay(50)（非阻塞，yield 循环）。
    assert "wifiYieldDelay(50)" in apply_body
    assert apply_body.index("WiFi.mode(WIFI_AP_STA)") < apply_body.index("wifiYieldDelay(50)") < apply_body.index("WiFi.begin")


def test_web_console_serial_log_display_is_limited_to_20_lines():
    source = firmware_source_text()

    assert "#serialPanel .log{flex:1 1 auto;min-height:calc(5 * 1.35em + 16px);max-height:calc(20 * 1.35em + 16px)}" in source
    assert "#serialPanel .log{height:" not in source


def test_web_console_buttons_use_compact_radius():
    """v1.10.37：console 页按钮回到 v1.10.5 的 8px 方角（折叠头/操作按钮/终端标签），
    Judge/Update 页维持原胶囊，避免误改。"""
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")
    console = assets[assets.index("WIFI_WEB_CONSOLE_HTML"):assets.index("WIFI_WEB_JUDGE_HTML")]

    assert "html:root h1{font-weight:700}html:root button{font-weight:600!important;border-radius:8px}" in console
    assert "html:root button{font-weight:600!important;border-radius:9999px}" not in console
    assert "html:root button{font-weight:600!important;border-radius:9999px}" in assets[assets.index("WIFI_WEB_JUDGE_HTML"):]


def test_web_console_has_multi_source_log_selector_and_megabyte_buffers():
    source = firmware_source_text()

    assert 'id="cmdTarget"' in source
    # v1.10.37：目标选择器文案改「终端」；自绘箭头让右侧留白与左侧内边距对称；焦点不再用蓝色描边
    assert "I18N.zh['cmd.serial']='终端'" in source
    assert "I18N.en['cmd.serial']='Terminal'" in source
    assert "#cmdTarget{font-size:15px;border-radius:8px;border:1px solid var(--line3);background:var(--control);color:var(--controlInk);padding:8px 26px 8px 8px;flex:0 0 auto;" in source
    assert "-webkit-appearance:none;appearance:none" in source
    assert "background-position:right 8px center" in source
    assert "#cmdTarget:focus,#cmdTarget:focus-visible{outline:none;border-color:var(--ink4)}" in source
    assert 'id="logSource"' not in source
    assert '<option value="web" data-i18n="cmd.web">Web</option>' in source
    assert '<option value="serial" data-i18n="cmd.serial">Terminal</option>' in source
    assert '<option value="serial1">Serial1</option>' not in source
    # Serial（上位机终端）排第一位，是默认目标
    assert source.index('<option value="serial" data-i18n="cmd.serial">Terminal</option>') < \
        source.index('<option value="web" data-i18n="cmd.web">Web</option>')
    assert "const LOG_SOURCE_MAX_BYTES=1024*1024" in source
    assert "const LOG_DISPLAY_MAX_BYTES=16000" in source
    assert "sourceBuffers={web:'',serial:'',serial1:''}" in source
    assert "function appendLogLine(" in source
    assert "function switchLogSource(" in source
    assert "function trimLogDisplay(" not in source
    assert "cmdTarget.addEventListener('change'" in source
    assert "function canonicalLogSource(" in source
    assert "if(src==='serial'||src==='serial1')return src;return 'web';" in source
    assert "typeof e.data==='string'" in source
    assert "j.type==='log'" in source
    assert "appendLogLine('['+j.t+']['+j.src+'] '+j.line,j.src)" in source


def test_web_console_serial_option_is_host_terminal_with_persistent_default():
    """cmdTarget 的 Serial 选项 = 上位机终端（xterm.js iframe），浏览器式标签页。

    选择 Serial 时日志区切换为 iframe 嵌入的上位机终端页面
    （http://<host_ip>:8090/terminal，由上位机 Launcher 服务提供）；
    目标选择持久化到 localStorage，下次打开页面时恢复，默认 Serial。
    终端数据走局域网 WebSocket（不走 115200 串口，带宽不足以跑 TUI）。
    ➕ 位于标签条右端（v1.7.88 起，垃圾桶按钮移除），每点一次新增一个终端标签页
    （独立 iframe/PTY 会话）；每个标签左侧的 × 关闭对应终端（v1.7.87）。
    """
    source = firmware_source_text()

    # 终端视图容器与标签条（iframe 改为动态创建，不再有静态 #terminalFrame）
    assert 'id="terminalWrap"' in source
    assert 'id="terminalHint"' in source
    assert 'id="termTabs"' in source
    assert 'id="terminalFrame"' not in source
    # 终端 URL 由上位机 HOSTIP 上报自动发现（_launcherIp），不硬编码；
    # 拼 ?theme= 把当前页面主题带给终端页（终端配色跟随 DC 页面，
    # 与 initEmbedTuneFrames 同一惯例；launcher 终端页缺省保持原深色）；
    # v1.10.0 起 UI 风格恒为 Apple，不再拼 ui 参数
    assert "function terminalUrl(){var de=document.documentElement;return 'http://'+_launcherIp+':8090/terminal?theme='+(de.getAttribute('data-theme')||'dark');}" in source
    # 选择持久化：localStorage 键 + 写入/读取 + 默认 serial + 启动时恢复
    assert "const CMD_TARGET_KEY='donkeydrifter.ui.cmdTarget'" in source
    assert "localStorage.setItem(CMD_TARGET_KEY,src)" in source
    assert "localStorage.getItem(CMD_TARGET_KEY)" in source
    assert "applyCmdTarget(saved||'serial',false)" in source
    assert "restoreCmdTarget();" in source
    # 切换目标时显示终端与标签条、隐藏日志区；Serial 模式隐藏暂停/发送/输入框，
    # 显示"新建终端"加号按钮（v1.7.88 起位于标签条右端）；切回 Web 恢复
    # 日志视图与完整工具行；首次进入 Serial 自动建第一个
    # 标签（termInited），用户杀光后切回不自动重建
    assert "function applyCmdTarget(src,save)" in source
    assert "newTermBtn.style.display=term?'':'none';" in source
    assert "termTabs.style.display=term?'flex':'none';" in source
    assert "pauseBtn.style.display=term?'none':'';" in source
    assert "sendBtn.style.display=term?'none':'';" in source
    assert "cmd.style.display=term?'none':'';" in source
    assert "if(term){if(!termInited)addTerminalTab();fitTermTabLabels()}else switchLogSource('web');" in source
    assert "cmdTarget.addEventListener('change',e=>{applyCmdTarget(e.target.value)});" in source
    # 标签页管理：动态 iframe（保留 #57 白边修复 scrolling="no"）+ 探活后设 src，
    # 每个 iframe 独立 PTY 会话；点标签只切换显示（其余 display:none 保活）；
    # v1.7.88 起垃圾桶按钮移除（Serial 用标签上的 × 关闭，Web 清空日志按钮一并移除）；
    # v1.7.93 起 ➕ 移出标签滚动区、作为其右邻兄弟钉在行尾（始终靠右），新标签 appendChild 进滚动区
    assert 'id="newTermBtn"' in source
    assert 'id="clearBtn"' not in source
    assert "onClearBtn" not in source
    assert "killActiveTerminalTab" not in source
    assert "function addTerminalTab()" in source
    assert "termTabs.appendChild(b);" in source
    assert "document.createElement('iframe')" in source
    assert "f.setAttribute('scrolling','no')" in source
    assert "function selectTerminalTab(id)" in source
    # 标签默认编号取最小空闲编号（#149）：freeTermNumber 找未被占用的最小 N（改名置空 num、关闭标签即释放）；
    # 标签文字放在 .termTabLabel 子 span（v1.7.87 起）；v1.7.93 起默认名智能缩写（放得下显示"终端 N"、放不下缩写为 N）；
    # #90 修复：fitTermTabLabels 每次先按长名统一测量、溢出才缩写（原按改名前布局判 packed，
    # 临界宽度下长名↔短名振荡，用户看到长名+溢出"没生效"）
    assert "function freeTermNumber(){let n=1;const used=new Set();termList.forEach(x=>{if(x.num)used.add(x.num)});while(used.has(n))n++;return n;}" in source
    assert "const num=freeTermNumber();const l=document.createElement('span');l.className='termTabLabel';l.textContent=t('terminal.tab')+' '+num;" in source
    assert "function fitTermTabLabels()" in source
    assert "termTabs.scrollWidth>termTabs.clientWidth" in source
    assert "termList.forEach(x=>{if(!x.name&&x.num)x.l.textContent=t('terminal.tab')+' '+x.num})" in source
    assert "if(termTabs.scrollWidth>termTabs.clientWidth)termList.forEach(x=>{if(!x.name&&x.num)x.l.textContent=''+x.num})" in source
    assert "packed?" not in source
    assert "window.addEventListener('resize',fitTermTabLabels)" in source
    # × 单独关闭钮（v1.7.87）：每个标签左侧一个 ×，按 id 杀对应终端，
    # 点击 stopPropagation 不触发标签切换
    assert "c.className='termTabClose'" in source
    assert "c.onclick=e=>{e.stopPropagation();killTerminalTab(id)};" in source
    assert "function killTerminalTab(id)" in source
    # 保底一个终端（v1.7.97）：仅剩一个标签时 × 关闭钮隐藏（updateTermTabClose），
    # killTerminalTab 入口守卫拒绝关闭最后一个；term 对象持 × 元素引用 c 以控制显隐
    assert "const term={id:id,f:f,b:b,l:l,c:c,name:null,num:num,state:'loading'}" in source
    # 改名经 window message 写入 cur.name 并置空 num 释放默认编号（#149）
    assert "cur.name=d.name;cur.num=null;cur.l.textContent=d.name;cur.b.title=d.name;" in source
    assert "function updateTermTabClose(){const hide=termList.length<=1;" in source
    assert "x.c.style.display=hide?'none':''" in source
    assert "function killTerminalTab(id){if(termList.length<=1)return;" in source
    assert "fitTermTabLabels();updateTermTabClose();if(termList.length===0)" in source
    # 标签名跟随终端内输入命令（v1.7.90）：上位机终端页把每行输入的首词
    # postMessage 给父页，父页按 e.source 匹配 iframe 改名；重编号时自定义名优先；
    # v1.7.96 起首次命名后锁定：cur.name 非空即忽略后续上报
    #（如已命名 kimi，再输入 /web 标签仍保持 kimi 不变）
    assert "window.addEventListener('message',e=>{" in source
    assert "d.type!=='donkeydrifter.term.name'" in source
    assert "x.f.contentWindow===e.source" in source
    assert "if(!cur||cur.name)return;" in source
    assert "cur.name=d.name;cur.num=null;cur.l.textContent=d.name;" in source
    assert ".termTabClose{" in source
    assert "I18N.zh['terminal.closeTab']" in source
    assert "I18N.en['terminal.closeTab']" in source
    # 标签浅色皮肤（v1.7.87）：未选中白底深字、选中蓝字浅蓝底；终端画布保持深色
    # Apple UI 改造：基础规则改用 CSS 变量，浅色值收敛进 html[data-theme="light"] 变量块
    # v1.10.37：标签随工具行拉伸，与左侧 select 等高
    assert '.termTab{flex:0 0 auto;display:inline-flex;align-items:center;gap:6px;padding:2px 8px;height:auto;min-height:22px;align-self:stretch;border:1px solid var(--termTabLine);border-radius:6px;background:var(--termTabBg);color:var(--inkT);' in source
    assert '.termTab.active{color:var(--tabActiveInk);border-color:var(--tabActiveInk);background:var(--tabActiveBg)}' in source
    assert '.termTabClose:hover{opacity:1;color:var(--bad2);background:var(--badSoft)}' in source
    # v1.10.37：× 提到外层 44pt 命中区之上，点 × 不再被 .termTab 抢走
    assert '.termTabClose{display:inline-flex;align-items:center;justify-content:center;width:14px;height:14px;min-width:0;padding:0;border:none;background:transparent;font-family:inherit;border-radius:4px;font-size:13px;font-weight:700;line-height:1;color:inherit;opacity:.55;cursor:pointer;z-index:1}' in source
    assert '--termTabLine:rgba(0,0,0,.08);--termTabBg:#fff' in source
    assert '--tabActiveInk:#0066cc;--tabActiveBg:#fff' in source
    # 新开浏览器标签的旧逻辑已删除
    assert "openNewTerminal" not in source
    assert "window.open(terminalUrl" not in source
    # .termFrame CSS 保留 #57 白边修复属性（标识符由 #terminalFrame 改为 .termFrame；v1.10.6 圆角 6→8）
    assert ".termFrame{display:block;flex:1 1 auto;width:100%;min-height:0;border:0;border-radius:8px;background:var(--termBg)}" in source
    # 终端窗口全屏按钮（v1.7.99）：右下角图标按钮，UI/行为完全对齐 chartFullscreenBtn；
    # 按钮居 #terminalWrap DOM 末尾（#terminalHint 之后），压在 insertBefore 插入的 iframe 上；
    # #terminalWrap 加 position:relative 作定位父级；:fullscreen 抵消原 height/min-height/max-height 的 calc 钳制，
    # 并去掉 padding/border-radius、统一深色背景，消除终端全屏四周白边（不再给亮色主题单独设全屏背景）
    assert 'id="termFullscreenBtn"' in source
    assert 'onclick="toggleTerminalFullscreen()"' in source
    assert '#termFullscreenBtn{position:absolute;right:8px;bottom:8px;z-index:2}' in source
    assert '#terminalWrap:fullscreen{background:var(--termBg);height:auto;min-height:0;max-height:none;padding:0;border-radius:0}' in source
    assert 'html[data-theme="light"] #terminalWrap:fullscreen' not in source
    assert 'function toggleTerminalFullscreen(){if(document.fullscreenElement===terminalWrap)document.exitFullscreen();else terminalWrap.requestFullscreen()}' in source
    assert "tf.innerHTML=document.fullscreenElement===terminalWrap?ICON_FULLSCREEN_EXIT:ICON_FULLSCREEN" in source
    # 标签条样式：横向滚动 + 选中态高亮
    assert "#termTabs{display:none;align-items:center;gap:4px;overflow-x:auto;flex:1 1 auto;min-width:0;scrollbar-width:none;align-self:stretch}" in source
    assert ".termTab.active{" in source
    # v1.7.93：标签条隐藏滚动条（溢出时行高与布局不变、窗口比例不被修改）；➕ 钉在行尾右端
    assert "scrollbar-width:none" in source
    assert "#termTabs::-webkit-scrollbar{display:none}" in source
    assert "#newTermBtn{width:22px;height:22px;flex:0 0 auto}" in source
    assert "#termTabs .iconButton" not in source
    # i18n：新建/标签/关闭/空态词条 + 加载/失败提示（中英双语）；terminal.tab 保留（放得下时默认名"终端 N"）
    assert "I18N.zh['terminal.new']" in source
    assert "I18N.en['terminal.new']" in source
    assert "I18N.zh['terminal.tab']" in source
    assert "I18N.en['terminal.tab']" in source
    # v1.7.88 起 terminal.kill 词条随垃圾桶按钮一并移除
    assert "terminal.kill" not in source
    assert "I18N.zh['terminal.empty']" in source
    assert "I18N.en['terminal.empty']" in source
    assert "I18N.zh['terminal.loading']" in source
    assert "I18N.en['terminal.loading']" in source
    assert "I18N.zh['terminal.unreachable']" in source
    assert "I18N.en['terminal.unreachable']" in source
    # #89 修复：终端探测失败后周期重试（scheduleTermRetry 每 4s 刷新 _launcherIp 再重探），
    # host_ip 年龄>90s 视为过期并在提示中标注；探测逻辑抽为可重入的 probeTerminal
    assert "function probeTerminal(term)" in source
    assert "selectTerminalTab(id);fitTermTabLabels();updateTermTabClose();_fetchLauncherIp().then(()=>probeTerminal(term));}" in source
    assert "function scheduleTermRetry()" in source
    assert "_termRetryTimer=setInterval" in source
    assert "if(!termList.some(x=>x.state==='fail')){clearInterval(_termRetryTimer)" in source
    assert "await _fetchLauncherIp();termList.forEach(x=>{if(x.state==='fail')probeTerminal(x)})" in source
    assert "_applyLauncherStatus" in source
    assert "host_ip_age_s=(\\d+)" in source
    assert "_launcherIpAge" in source
    assert "function termFailHint()" in source
    assert "_launcherIpAge>90" in source
    assert "t('terminal.staleIp')" in source
    assert "I18N.zh['terminal.staleIp']" in source
    assert "I18N.en['terminal.staleIp']" in source
    # 首探等待真实 IP：addTerminalTab 探测前先 await _fetchLauncherIp()（.then 链式），
    # 消灭页面加载时用默认回退 IP 首探必败的窗口（DC 终端一直「正在连接」的根因）；
    # 从未收到上报（age=-1）时 termFailHint 明确提示 IP 未知，不显示误导性回退地址
    assert "_fetchLauncherIp().then(()=>probeTerminal(term))" in source
    assert "if(_launcherIpAge===-1)return t('terminal.unknownIp');" in source
    assert "I18N.zh['terminal.unknownIp']" in source
    assert "I18N.en['terminal.unknownIp']" in source
    # #101 修复：loading 态加超时兜底——no-cors fetch 因 IP 不可达长时间挂起时，
    # 未落定一律按 fail 处理（复用失败提示与 4s 自动重试），不再无限期停在「正在连接」；
    # AbortController 主动中止；探测序号防旧探测迟到结果覆盖新探测状态；
    # 超时由 10s 缩短为 5s，配合 4s 重试更快收敛
    assert "term._probe=(term._probe||0)+1" in source
    assert "const seq=term._probe,ctrl=new AbortController(),timer=setTimeout(()=>ctrl.abort(),5000)" in source
    assert "signal:ctrl.signal" in source
    assert "if(seq!==term._probe)return" in source
    assert ".then(()=>done('ok')).catch(()=>done('fail'))" in source


def test_web_console_screen_saver_activates_after_60_seconds():
    source = firmware_source_text()

    assert "now-parkLockedAt>=60000&&range<10" in source
    assert "now-parkLockedAt>=3000&&range<10" not in source


def test_web_console_keeps_original_ui_and_direct_curve_path():
    source = firmware_source_text()

    assert "Drifter Console" in source
    assert "DonkeyDrift Console" not in source
    assert "Donkey Console" not in source
    assert "MUS4 Web Console" not in source
    assert "MUS4 Compact Console" not in source
    assert "pendingPoints.push" not in source
    assert "const interp={...prev}" not in source
    assert "chartLatencyMs=160" not in source
    assert "ws.send('ping')" not in source
    assert "\"pong\"" not in source


def test_web_console_pages_share_embedded_png_favicon():
    """四个 Web 页面（Console/Judge/Drift/OTA）统一引用 /favicon.png，
    由 WebConsoleServer 以嵌入 PNG（WebConsoleFavicon.h）提供。"""
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")
    server = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp").read_text(encoding="utf-8")
    favicon = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleFavicon.h").read_text(encoding="utf-8")

    icon_link = '<link rel="icon" type="image/png" href="/favicon.png">'
    for title in ("Drifter Console", "Drift Judge", "Drift Assist Tuning", "MUS4 OTA Update"):
        idx = assets.find(f"<title>{title}</title>")
        assert idx != -1, title
        # favicon <link> 必须紧跟在同页 <title> 之前，不能跨页面误匹配
        assert assets[max(0, idx - 200):idx].count(icon_link) == 1, title

    assert 'wifiWebServer.on("/favicon.png", HTTP_GET, handleWifiWebFavicon);' in server
    assert '"image/png"' in server
    assert "WEB_CONSOLE_FAVICON_PNG" in server

    # PNG 文件头魔数：‰PNG
    assert "0x89, 0x50, 0x4E, 0x47" in favicon
    assert "WEB_CONSOLE_FAVICON_PNG_LEN" in favicon


def test_web_console_has_help_floating_modal():
    source = firmware_source_text()

    assert 'id="helpFab"' in source
    assert 'id="helpOverlay"' in source
    assert 'id="helpModal"' in source
    assert 'class="helpClose"' in source
    assert "function openHelpModal()" in source
    assert "function closeHelpModal()" in source
    assert "状态卡片：查看模式、Park、OTA、连接状态" in source
    assert "Network：查看 AP/STA IP，配置 Wi-Fi" in source
    assert "Diagnostics：运行测试、回归、维护命令" in source
    assert "Serial Log：查看设备日志" in source
    assert "Tub JSON：记录并下载遥测样本" in source
    assert "OTA / DEV：固件更新与开发模式开关" in source
    assert "Status Cards: view mode, Park, OTA, and connection status" in source


def test_web_console_help_modal_mirrors_donkeydrifter_layout():
    source = firmware_source_text()

    # 帮助弹窗完全模仿 DonkeyDrifter：右下角锚定（v1.10.6：蓝边改中性 --line，圆角 14→18）
    assert '.helpModal{position:fixed;right:18px;bottom:74px;width:min(340px,calc(100vw - 36px))' in source
    assert 'background:var(--cardGrad);border:1px solid var(--line);border-radius:18px;padding:14px' in source
    # 幽灵关闭按钮（与 DonkeyDrifter 一致：透明底 + zinc-400 ×，hover zinc-800）
    assert '.helpClose{min-width:0;width:28px;height:28px;padding:0;border:none;border-radius:50%;background:transparent;color:var(--closeInk)' in source
    assert '.helpClose:hover{background:var(--closeHoverBg);color:var(--closeHoverInk)}' in source
    # 功能分类 + 小标题（双语 i18n；v1.10.6：去全大写，改 letter-spacing:0 灰色小标题样式）
    assert 'class="helpSection"' in source
    assert '.helpSection h3{margin:0 0 8px;font-size:12px;font-weight:500;letter-spacing:0;color:var(--ink3)}' in source
    assert 'data-i18n="help.groupStatus"' in source
    assert 'data-i18n="help.groupNetwork"' in source
    assert 'data-i18n="help.groupData"' in source
    assert "'help.groupStatus':'状态与日志'" in source
    assert "'help.groupStatus':'Status & Logs'" in source
    assert "'help.groupNetwork':'Network & Diagnostics'" in source
    assert "'help.groupData':'Data & Maintenance'" in source
    # 功能说明内容条目保持不变
    assert 'data-i18n="help.statusCards"' in source
    assert "状态卡片：查看模式、Park、OTA、连接状态" in source


def test_web_console_help_fab_is_always_on_without_fab_toggle():
    """帮助 FAB 常显（v1.10.6 Apple 打磨）：fabToggle 18px 蓝点中间态与 fabActions
    展开组整体移除——#helpFab 常显（46px 圆形，满足 ≥44px 触控目标），点击直接
    openHelpModal()，不再有展开/收起逻辑与全局滚动/触摸收起监听；--fabBg/--fabGlow
    系列死变量一并清理（--fabAction*/--fabShadow* 仍被 helpFab 使用，保留）。
    （v1.8.3 Issue #92：语言入口早已移到顶栏 #langToggle，langFab/langMenu 不残留。）"""

    source = firmware_source_text()

    # v1.10.6：中间态与展开组（CSS/HTML/JS）不残留
    assert "fabToggle" not in source
    assert "fabActions" not in source
    assert "toggleFabActions" not in source
    assert "collapseFabActions" not in source
    assert "--fabBg" not in source
    assert "--fabGlow" not in source
    # helpFab 常显 FAB：46px 圆形固定右下，点击直接打开帮助弹窗
    assert '<button id="helpFab" class="helpFab" onclick="openHelpModal()" aria-label="功能说明" data-i18n-aria="help.title">?</button>' in source
    assert ".helpFab{position:fixed;right:18px;bottom:18px;width:46px;height:46px" in source
    assert ".helpFab:hover,.helpFab:focus-visible{background:var(--accentHi);border-color:var(--accentHi);box-shadow:var(--fabShadowHover)}" in source
    # Issue #92：语言 FAB/弹出菜单死代码不残留
    assert "langFab" not in source
    assert "langMenu" not in source
    assert "🌐" not in source
    assert "toggleLanguageMenu" not in source
    assert "closeLanguageMenu" not in source


def test_web_console_language_selection_uses_local_storage_and_i18n_dictionary():
    source = firmware_source_text()

    assert "mus4.ui.lang" in source
    assert "localStorage.getItem" in source
    assert "localStorage.setItem" in source
    assert "const I18N" in source
    assert "zh:" in source
    assert "en:" in source
    assert "function applyLanguage" in source
    assert "function setLanguage" in source
    assert "document.documentElement.lang" in source
    assert "return lang==='en'?'en':'zh'" in source


def test_web_console_reads_dd_lang_url_param():
    """DD 内嵌 DC 时经 iframe src 的 `?lang=` 传入语言；DC 需优先读取
    该参数，跨源 localStorage / 车端 /api/language 各自独立时仍与 DD
    语言一致，避免“DD 已英文、DC 仍中文”。"""
    source = firmware_source_text()

    assert "readUrlLanguage" in source
    assert "window.location.search" in source
    assert "lang=(zh|en)" in source
    assert "let lang=readUrlLanguage()" in source


def test_web_console_static_core_copy_is_marked_for_i18n():
    source = firmware_source_text()

    assert "data-i18n=" in source
    assert "data-i18n-placeholder=" in source
    assert "data-i18n-aria=" in source
    assert 'data-i18n="state.mode"' in source
    assert 'data-i18n="state.park"' in source
    assert 'data-i18n="state.drift"' in source
    assert 'data-i18n="state.voltage"' in source
    assert 'data-i18n="state.network"' in source
    assert 'data-i18n="help.title"' in source


def test_web_console_english_dictionary_covers_core_interface_copy():
    source = firmware_source_text()

    assert "Language" in source
    assert "Status Cards" in source
    assert "Network" in source
    assert "Diagnostics" in source
    assert "Serial Log" in source
    assert "Tub JSON" in source
    assert "OTA / DEV" in source
    assert "Send" in source
    assert "Clear" in source
    assert "Pause" in source
    assert "Resume" in source
    assert "Fullscreen" in source
    assert "Split" in source
    assert "Copy IP" in source
    assert "STA connection failed" in source


def test_web_console_dynamic_visible_copy_uses_current_language():
    source = firmware_source_text()

    assert "function t(" in source
    assert "function refreshDynamicLabels" in source
    assert "pauseBtn" in source
    assert "chartBtn" in source
    assert "chartFullscreenBtn" in source
    assert "p.innerHTML=logPaused?ICON_PLAY:ICON_PAUSE" in source
    assert "f.innerHTML=document.fullscreenElement===chartPanel?ICON_FULLSCREEN_EXIT:ICON_FULLSCREEN" in source
    assert "showToast(t('toast.copyFailed')" in source
    assert "explainCommandError" in source
    assert "PARK_REQUIRED" in source
    assert "AUTH_REQUIRED" in source
    assert "UNAUTHORIZED" in source


def test_diagnostic_code_is_not_built_by_default():
    source = firmware_source_text()

    assert re.search(r"^//\s*#define\s+ENABLE_DIAGNOSTIC_COMMANDS\b", source, re.MULTILINE)
    assert re.search(r"^//\s*#define\s+ENABLE_BOOT_STEERING_SELF_TEST\b", source, re.MULTILINE)



def test_firmware_config_centralizes_core_compile_time_defaults():
    config = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "FirmwareConfig.h").read_text(encoding="utf-8")
    sketch = MUS4_SKETCH.read_text(encoding="utf-8")

    assert '#include "FirmwareConfig.h"' in sketch
    assert re.search(r"^#define\s+ENABLE_WIFI_CONSOLE\b", config, re.MULTILINE)
    assert re.search(r"^#define\s+ENABLE_WIFI_WEBSOCKET_TELEMETRY\b", config, re.MULTILINE)
    assert "#define CH1_PIN 36" in config
    assert "#define THROTTLE_PIN 25" in config
    assert "#define RC_CHANNEL_COUNT 6" in config
    assert "#define CAR_MODE_MANUAL 0" in config
    assert "#define CAR_MODE_SEMI_AUTO 1" in config
    assert "#define CAR_MODE_FULL_AUTO 2" in config
    assert "#define PWM_FILTER_SIZE 5" in config
    assert "#define I2C_SPEED 400000L" in config
    assert "#define UI_UPDATE_INTERVAL 2" in config
    assert "#define WAVE_WIDTH 20" in config
    assert "#define WAVE_HEIGHT 6" in config
    assert "#define CAR_MODE_MANUAL" not in (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "SharedTypes.h").read_text(encoding="utf-8")
    assert "#define WAVE_WIDTH" not in (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "SharedTypes.h").read_text(encoding="utf-8")
    assert "#define ENABLE_WIFI_CONSOLE" not in sketch
    assert "#define CH1_PIN 36" not in sketch
    assert "#define PWM_FILTER_SIZE 5" not in sketch


def test_cloud_report_url_has_in_repo_default_not_only_gitignored_secret():
    """「找小车」上报地址保留仓库内默认值；开关已停用（2026-11-30）。

    域名 find-dkc.pages.dev 的权威 DNS 已无记录，用户确认功能不要了；开关关闭后
    CloudReporter.cpp 走 #else 空操作。保留库与默认地址 dormant，日后恢复服务
    直接取消注释即可；v1.8.77 的教训（地址只放 gitignore 导致整块被编译掉）仍
    要求默认地址在仓库内。
    """
    config = (
        PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "FirmwareConfig.h"
    ).read_text(encoding="utf-8")
    reporter = (
        PROJECT_ROOT / "libraries" / "mus4_cloud" / "src" / "CloudReporter.cpp"
    ).read_text(encoding="utf-8")
    sketch = MUS4_SKETCH.read_text(encoding="utf-8")

    # 开关已注释（dormant），不再发起 HTTPS 上报
    assert re.search(r"^\s*//\s*#define ENABLE_CLOUD_REPORT", config, re.MULTILINE)
    assert not re.search(r"^\s*#define ENABLE_CLOUD_REPORT", config, re.MULTILINE)
    # 默认地址与库代码保留（日后恢复服务用）
    assert '#define CLOUD_REPORT_URL_DEFAULT "https://find-dkc.pages.dev/report"' in config
    assert '#include "FirmwareConfig.h"' in reporter
    assert re.search(
        r"#ifndef\s+CLOUD_REPORT_URL\s*\n#define\s+CLOUD_REPORT_URL\s+CLOUD_REPORT_URL_DEFAULT",
        reporter,
    )
    assert "#if defined(ENABLE_CLOUD_REPORT) && defined(CLOUD_REPORT_URL)" not in reporter
    assert "mus4cloud::update();" in sketch
    assert "#else  // 未启用：FirmwareConfig.h 未打开 ENABLE_CLOUD_REPORT 时退化为空操作" in reporter
    # 上报节奏常量保留（dormant 代码，日后恢复用）
    assert "CLOUD_REPORT_INTERVAL_MS = 300000UL" in reporter
    assert "CLOUD_REPORT_RETRY_MS = 60000UL" in reporter


def test_cloud_report_retry_policy_is_bounded_and_ip_change_cannot_spin():
    """上报重试不得把主循环拖死（同步 HTTPS 最长各 5 秒，主循环还要跑控制）。

    两个约束：① 重试节奏统一由 `retryIntervalMs` 推导——成功过 → 5 分钟稳态；
    未成功且仍在开机早期窗口 → 积极重试抢低碎片窗口；窗口结束后按
    60s→120s→300s 退避阶梯（封顶 = 5 分钟稳态间隔，低堆跳过计入同一阶梯），
    连续失败不会无限密集开火；② 换 IP 触发补报后无论成败都记住这次尝试过
    的 IP，否则「换 IP + 上报失败」会让 ipChanged 每轮都为真，退化成死循环
    重试。
    """
    reporter = (
        PROJECT_ROOT / "libraries" / "mus4_cloud" / "src" / "CloudReporter.cpp"
    ).read_text(encoding="utf-8")

    assert "retryIntervalMs(now, everSucceeded, consecutiveFailures)" in reporter
    assert "lastReportedIp = ip;" in reporter
    # 必须无条件记录尝试过的 IP，不能只在成功分支里记
    assert "if (ok) {\n            lastReportedIp = ip;" not in reporter
    assert "everSucceeded = true;" in reporter



def test_firmware_entrypoints_remain_in_main_sketch():
    source = MUS4_SKETCH.read_text(encoding="utf-8")

    assert len(re.findall(r"^void\s+setup\s*\(", source, re.MULTILINE)) == 1
    assert len(re.findall(r"^void\s+loop\s*\(", source, re.MULTILINE)) == 1



def test_rc_filter_helpers_remain_available_after_module_split():
    source = firmware_source_text()

    for symbol in [
        "uint16_t medianFilter(uint16_t* buf, int size)",
        "bool isAuxiliaryRcChannel(int ch)",
        "bool isPrimaryRcChannel(int ch)",
        "uint16_t smoothPrimaryPWM(int ch, uint16_t value, bool valid)",
        "uint16_t stabilizeAuxiliaryPWM(int ch, uint16_t value, bool valid)",
        "bool runFilterTests()",
        "Running Filter Tests...",
    ]:
        assert symbol in source


def test_command_parser_helpers_remain_available_after_module_split():
    source = firmware_source_text()

    for symbol in [
        "uint8_t parseHex2(const char* s)",
        "uint8_t calcChecksum(const char* s, int n)",
        "bool parsePilotCommandLine(const String& line, int* throttle, int* steering, int* seq)",
        "bool processLine(const String& line, int* throttle, int* steering, int* seq)",
        "bool parseAndValidateCommand(String cmd, int* throttle, int* steering)",
        "bool runUnitTests()",
        "20:-20:255",
    ]:
        assert symbol in source

    parser_source = (PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "CommandParser.cpp").read_text(encoding="utf-8")
    local_commands_source = (PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "LocalCommands.cpp").read_text(encoding="utf-8")
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")
    assert "bool runUnitTests()" in parser_source
    assert "static bool runUnitTests()" not in sketch_source
    assert "bool processLine(const String& line, int* throttle, int* steering, int* seq)" in local_commands_source
    assert "Filter Debug: %s" in local_commands_source
    assert "bool processLine(const String& line, int* throttle, int* steering, int* seq)" not in sketch_source


def test_sketch_drops_legacy_tui_dirty_rectangle_state_after_module_split():
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")

    for symbol in [
        "cursorDownN",
        "cursorUpN",
        "cursorRightN",
        "cursorLeftN",
        "lastModePrinted",
        "lastParkPrinted",
        "lastCh1",
        "lastOutTh",
        "lastSensorsPrint",
        "lastINAStr",
        "lastMPUStr",
        "lastWaveTh",
        "lastWaveSt",
        "forceRedraw = false",
    ]:
        assert symbol not in sketch_source


def test_command_dispatcher_replaces_command_line_macro_after_module_split():
    source = firmware_source_text()
    dispatcher_header = (PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "CommandDispatcher.h").read_text(encoding="utf-8")
    dispatcher_source = (PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "CommandDispatcher.cpp").read_text(encoding="utf-8")
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")

    assert "bool dispatchCommandLine(const String& line, Print& out, SerialBuf& sb, bool pilotSilent = false)" in dispatcher_header
    assert "bool dispatchCommandLine(const String& line, Print& out, SerialBuf& sb, bool pilotSilent)" in dispatcher_source
    assert "extern ControlData pilot_data;" in dispatcher_source
    assert "struct struct_message" not in dispatcher_source
    assert "ControlData esp_now_data" in sketch_source
    assert "ControlData rc_data" in sketch_source
    assert "ControlData pilot_data" in sketch_source
    assert "ControlData car_output" in sketch_source
    assert "struct struct_message" not in sketch_source
    assert "dispatchCommandLine(line, out, sb, /*pilotSilent=*/true);" in source
    assert "dispatchCommandLine(String(sb.buf), ser, sb);" not in source
    assert "#define PROCESS_COMMAND_LINE" not in sketch_source
    assert "PROCESS_COMMAND_LINE" not in sketch_source

    for symbol in [
        "ACK:LOG_WEB",
        "ACK:LOG_SERIAL",
        "ACK:JOYSTICK_SAVED",
        "NACK:JOYSTICK_SAVE_FAILED",
        "NACK:JOYSTICK_INVALID_RANGE",
        "NACK:JOYSTICK_NOT_DONE",
        "ACK:JOYSTICK_RETRY",
        "ACK:JOYSTICK_ABORTED",
        "ACK:JOYSTICK_RESET",
        "ACK:DEPRECATED_USE_JOYSTICK_CAL",
        "ACK:DEPRECATED_USE_JOYSTICK_SAVE",
        "ACK:DEPRECATED_USE_JOYSTICK_RETRY",
        "ACK:DEPRECATED_USE_JOYSTICK_ABORT",
        "ACK:DEPRECATED_USE_JOYSTICK_RESET",
        "ACK:%d\\n",
        "NACK:%d\\n",
    ]:
        assert symbol in source


def test_serial_line_reader_is_split_from_sketch():
    source = firmware_source_text()
    reader_header = (PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "SerialLineReader.h").read_text(encoding="utf-8")
    reader_source = (PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "SerialLineReader.cpp").read_text(encoding="utf-8")
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")

    assert "void readSerialBuf(HardwareSerial& ser, SerialBuf& sb)" in reader_header
    assert "void readSerialBuf(HardwareSerial& ser, SerialBuf& sb)" in reader_source
    assert "dispatchCommandLine(line, out, sb, /*pilotSilent=*/true);" in reader_source
    assert "if (c == '\\r') continue;" in reader_source
    assert "if (c == '\\n')" in reader_source
    assert "sb.overflow = true;" in reader_source
    assert "#include \"SerialLineReader.h\"" in sketch_source
    assert "readSerialBuf(Serial, serial0Buf);" in sketch_source
    assert "readSerialBuf(Serial1, serial1Buf);" in sketch_source
    assert "static void readSerialBuf" not in sketch_source
    assert "dispatchCommandLine(String(sb.buf), ser, sb);" not in reader_source
    assert "dispatchCommandLine(String(sb.buf), ser, sb);" not in sketch_source
    assert "#include \"SerialLineReader.h\"" in source


def test_serial1_telemetry_has_dedicated_web_log_buffer():
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")
    web_log_header = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebLogBuffer.h").read_text(encoding="utf-8")
    web_log_source = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebLogBuffer.cpp").read_text(encoding="utf-8")
    wifi_types = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "WifiConsoleTypes.h").read_text(encoding="utf-8")

    # Serial1 telemetry is only emitted in MANUAL mode and only logged to the
    # web console when the hardware telemetry line is also emitted.
    assert "appendWebLog(\"serial1\", telem)" in sketch_source
    assert "if (shouldEmitSerial1Telemetry(otaRuntime)) {" in sketch_source
    # v1.7.33 起 T<t>S<s> 与 $IMU、M:P 统一拼入 s1Buf 后一次性 Serial1.write 发出，
    # 不再使用单独的 Serial1.print(telem)。
    assert "serialTelemetry.write((const uint8_t*)s1Buf" in sketch_source
    assert "car_output.mode == CAR_MODE_MANUAL" in sketch_source

    # Dedicated compact buffer for high-rate Serial1 telemetry.
    assert "static const uint8_t SERIAL1_WEB_LOG_CAPACITY = 64;" in wifi_types
    assert "struct Serial1WebLogEntry" in web_log_source
    assert "s_serial1LogEntries[SERIAL1_WEB_LOG_CAPACITY]" in web_log_source
    assert "appendSerial1WebLog" in web_log_source

    # Real-time WebSocket sink for log streaming.
    assert "typedef void (*WebLogSocketSink)" in web_log_header
    assert "(uint32_t seq, unsigned long t, const char* source, const char* line)" in web_log_header
    assert "void webLogBufferSetSocketSink(WebLogSocketSink sink)" in web_log_header
    assert "webLogBufferSetSocketSink" in web_log_source


def test_serial1_uplink_matches_host_pilot_protocol():
    """v1.7.9 起 Serial1 上行协议对齐上位机 DonkeyCar `ArdImu` / `Arduino` part：

    - MANUAL 模式以 `T<t>S<s>\n` 推送人工油门转向（去掉历史 `:` 分隔符）。
    - MANUAL 模式以 `M<m>:P<p>\n` 推送模式 + Park，状态变化时立即发 + 1 Hz 心跳。
    - 所有模式以 `$IMU,seq,ts_ms,ax,ay,az,gx,gy,gz\n` 推送 MPU6050 6 轴，
      seq 用 `uint16_t` 自然回绕；MPU 未在线时静默不发。
    - 三类上行帧都受 `shouldEmitSerial1Telemetry(otaRuntime)` 闸门保护。
    """

    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")
    config_source = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "FirmwareConfig.h").read_text(encoding="utf-8")

    # 无冒号 T..S.. 字面量，旧的 ":S" 拼装必须消失。
    assert 'String("T") + car_output.throttle + "S" + car_output.steering' in sketch_source
    assert 'String("T") + car_output.throttle + ":S" + car_output.steering' not in sketch_source

    # M:P 触发条件：维护 last 状态 + 心跳节流。
    assert "lastEmittedMode" in sketch_source
    assert "lastEmittedPark" in sketch_source
    assert "lastModeParkEmitMs" in sketch_source
    assert "MODE_PARK_HEARTBEAT_MS" in sketch_source
    # 状态变化或 1Hz 心跳到期才会触发；保证两条件二选一。
    assert re.search(
        r"car_output\.mode\s*!=\s*lastEmittedMode|car_output\.park\s*!=\s*lastEmittedPark",
        sketch_source,
    )

    # $IMU 帧组装：固定前缀 + seq + ts_ms + 6 轴。
    # v1.7.33 起：T<t>S<s>、M<m>:P<p>、$IMU 三类帧统一拼入 char s1Buf[512]，
    # 通过一次 Serial1.write 发出，彻底消除多次 print/write 导致的 TX 缓冲区
    # 指针竞争与帧拼接。v1.7.34 进一步将 setTxBufferSize 提到 begin 之前，
    # 确保 1024B TX 缓冲区真正生效。
    assert '"$IMU,%u,%lu,' in sketch_source  # snprintf 格式串前缀（含逗号）
    assert "static uint16_t imuSeq" in sketch_source
    assert "lastImuEmitMs" in sketch_source
    assert "IMU_TELEMETRY_INTERVAL_MS" in sketch_source
    assert "char s1Buf[512]" in sketch_source
    assert "snprintf(s1Buf + s1Len, sizeof(s1Buf) - s1Len," in sketch_source
    assert "serialTelemetry.write((const uint8_t*)s1Buf" in sketch_source
    # MPU 未在线时静默：必须显式判 valid。
    assert "mpu6050Data.valid" in sketch_source
    # $IMU 文本流不能镜像进 Web Console 日志窗口：100Hz JSON 会顶爆 AsyncWebSocket
    # 发送队列，导致前端 ws 不断断连重连、曲线卡顿。IMU 走 WebSocket 二进制
    # schema v2 的 latest 区即可（见 test_websocket_binary_frame_schema_v2_carries_imu_five_axes）。
    assert 'appendWebLog("serial1", imuLine)' not in sketch_source
    assert 'appendWebLog("serial1", imuBuf)' not in sketch_source

    # T..S.. 文本 web log 推送 100ms 节流（~10Hz）：Serial1 上行仍 60Hz 给上位机，
    # 浏览器日志窗口降频，避免和曲线二进制帧抢 AsyncWebSocket 队列。
    assert "lastTelemWebLogMs" in sketch_source
    assert "TELEM_WEB_LOG_INTERVAL_MS" in sketch_source

    # 节奏常量。
    assert re.search(r"^#define\s+IMU_TELEMETRY_INTERVAL_MS\s+10\b", config_source, re.MULTILINE)
    assert re.search(r"^#define\s+MODE_PARK_HEARTBEAT_MS\s+1000\b", config_source, re.MULTILINE)


def test_wireless_console_policy_mirrors_serial1_uplink_format():
    """桌面侧 `wireless_console_policy.py` 必须提供与固件一一对应的格式化函数，
    供 Tub 录制回放、上位机解析单测、桌面仿真使用。"""

    policy_source = (PROJECT_ROOT / "wireless_console_policy.py").read_text(encoding="utf-8")
    assert "def format_serial1_manual_frame(" in policy_source
    assert "def format_serial1_mode_park_frame(" in policy_source
    assert "def format_imu_telemetry_line(" in policy_source


def test_web_console_serial_targets_forward_to_serial2():
    server_source = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp").read_text(encoding="utf-8")

    # Web Console 的 serial/serial1 目标不再直接转发到硬件 Serial/Serial1，
    # 而是通过 Serial2 转发到 Linux 上位机（v1.7.29 配网协议），避免干扰
    # 车辆控制串口。
    assert "Serial.println(line);" not in server_source
    assert "Serial1.println(line);" not in server_source
    assert 'target.equalsIgnoreCase("serial")' in server_source
    assert "Serial2.print(cmdLine);" in server_source


def test_wifi_console_types_are_split_from_sketch():
    source = firmware_source_text()
    wifi_types = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "WifiConsoleTypes.h").read_text(encoding="utf-8")
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")

    for symbol in [
        "const char* WIFI_CONSOLE_AP_DEFAULT_SSID = \"MUS4-ESP\";",
        "const char* WIFI_CONSOLE_AP_PASSWORD = \"\";",
        "const uint16_t WIFI_CONSOLE_PORT = 2323;",
        "const uint16_t WIFI_WEB_CONSOLE_PORT = 80;",
        "const uint32_t WIFI_WEB_TELEMETRY_MIN_FREE_HEAP = 60000;",
        "const uint8_t WIFI_CONSOLE_CHANNEL = 6;",
        "const uint8_t WIFI_CONSOLE_MAX_CLIENTS = 1;",
        "const unsigned long WIFI_CONSOLE_RETRY_INTERVAL_MS = 5000;",
        "const unsigned long WIFI_STA_CONNECT_TIMEOUT_MS = 15000;",
        "const unsigned long WIFI_STA_APPLY_DELAY_MS = 800;",
        "const unsigned long WIFI_STA_IP_DISPLAY_MS = 60000;",
        "const char* WIFI_OTA_HOSTNAME = \"mus4-ota\";",
        "const char* WIFI_OTA_PASSWORD = \"mus4-debug\";",
        "const uint16_t WIFI_OTA_PORT = 3232;",
        "const unsigned long WIFI_OTA_WINDOW_MS = 120000UL;",
        "const uint8_t WIFI_AP_SSID_MAX_LEN = 32;",
        "const uint8_t WIFI_STA_SSID_MAX_LEN = 32;",
        "const uint8_t WIFI_STA_PASSWORD_MAX_LEN = 63;",
        "const uint8_t WIFI_STA_PASSWORD_MIN_LEN = 8;",
        "const uint8_t WIFI_WEB_LOG_CAPACITY = 64;",
        "const uint16_t WIFI_WEB_DATA_CAPACITY = 256;",
        "const unsigned long WIFI_WEB_DATA_INTERVAL_MS = 16;",
        "struct WebLogEntry",
        "struct WifiScanEntry",
        "struct WebDataPoint",
        "int rcChannels[RC_CHANNEL_COUNT];",
        "int actuatorSteeringDuty;",
        "int actuatorThrottleDuty;",
    ]:
        assert symbol in wifi_types

    # 密码为空时全通道免认证的 helper：空密码下 AUTH: 必然成功，门禁只剩摩擦。
    assert "static inline bool isWirelessConsoleAuthDisabled() { return WIFI_CONSOLE_AP_PASSWORD[0] == '\\0'; }" in wifi_types

    assert "#include \"WifiConsoleTypes.h\"" in sketch_source
    assert "WebLogEntry s_webLogEntries[WIFI_WEB_LOG_CAPACITY];" in source
    assert "static WebLogEntry s_webLogEntries[WIFI_WEB_LOG_CAPACITY];" in source
    assert "WifiScanEntry wifiScanCache[16];" in sketch_source
    assert "WebDataPoint wifiWebData[WIFI_WEB_DATA_CAPACITY];" in sketch_source
    assert "struct WebLogEntry" not in sketch_source
    assert "struct WifiScanEntry" not in sketch_source
    assert "struct WebDataPoint" not in sketch_source
    assert "#include \"WifiConsoleTypes.h\"" in source


def test_wifi_sta_config_command_entry_is_split_from_sketch():
    source = firmware_source_text()
    sta_header = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiStaConfig.h").read_text(encoding="utf-8")
    sta_source = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiStaConfig.cpp").read_text(encoding="utf-8")
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")

    assert "bool processWifiStaConfigCommand(const String& line, Print& out, WifiRuntimeState& ws)" in sta_header
    assert "bool processWifiStaConfigCommand(const String& line, Print& out, WifiRuntimeState&" in sta_source
    assert "void printWifiStaStatus(Print& out)" in sta_header
    assert "void printWifiStaStatus(Print& out)" in sta_source
    assert "bool copyWifiStaSsid(const String& ssid)" in sta_header
    assert "bool copyWifiStaPassword(const String& password)" in sta_header
    assert "String wifiStaIpText()" in sta_header
    assert "void clearWifiStaLastError()" in sta_header
    assert "void setWifiStaLastError(const char* code, const char* message, bool timedOut)" in sta_header
    assert "void scheduleWifiStaApply()" in sta_header
    assert "bool saveWifiStaPreference(const String& ssid, const String& password)" in sta_header
    assert "bool saveWifiStaSsidPreference(const String& ssid)" in sta_header
    assert "bool saveWifiStaPasswordPreference(const String& password)" in sta_header
    assert "void clearWifiStaRuntimeStateWithoutDisconnect()" in sta_header
    assert "bool clearWifiStaPreference()" in sta_header
    assert "void loadWifiStaPreference()" in sta_header
    assert "bool copyWifiStaSsid(const String& ssid)" in sta_source
    assert "bool copyWifiStaPassword(const String& password)" in sta_source
    assert "String wifiStaIpText()" in sta_source
    assert "void clearWifiStaLastError()" in sta_source
    assert "void setWifiStaLastError(const char* code, const char* message, bool timedOut)" in sta_source
    assert "void scheduleWifiStaApply()" in sta_source
    assert "bool saveWifiStaPreference(const String& ssid, const String& password)" in sta_source
    assert "bool saveWifiStaSsidPreference(const String& ssid)" in sta_source
    assert "bool saveWifiStaPasswordPreference(const String& password)" in sta_source
    assert re.search(r"^void\s+clearWifiStaRuntimeStateWithoutDisconnect\s*\(\)", sta_source, re.MULTILINE)
    assert re.search(r"^bool\s+clearWifiStaPreference\s*\(\)", sta_source, re.MULTILINE)
    assert re.search(r"^void\s+loadWifiStaPreference\s*\(\)", sta_source, re.MULTILINE)
    assert "#include \"WifiStaConfig.h\"" in sketch_source
    assert "bool processWifiStaConfigCommand(const String& line, Print& out, WifiRuntimeState& ws)" not in sketch_source
    assert "void printWifiStaStatus(Print& out)" not in sketch_source
    assert "String wifiStaIpText()" not in sketch_source
    assert "static void clearWifiStaLastError" not in sketch_source
    assert "static void setWifiStaLastError" not in sketch_source
    assert "static void scheduleWifiStaApply" not in sketch_source
    assert "static bool saveWifiStaPreference" not in sketch_source
    assert "bool saveWifiStaSsidPreference(const String& ssid)" not in sketch_source
    assert "bool saveWifiStaPasswordPreference(const String& password)" not in sketch_source
    assert "static void clearWifiStaRuntimeStateWithoutDisconnect" not in sketch_source
    assert "bool clearWifiStaPreference()" not in sketch_source
    assert "static void loadWifiStaPreference" not in sketch_source
    assert "static bool copyWifiStaSsid" not in sketch_source
    assert "static bool copyWifiStaPassword" not in sketch_source

    for symbol in [
        "WIFI_STA configured=%d connected=%d timed_out=%d connecting=%d",
        "last_error_message=\\\"%s\\\"",
        "ssid.length() == 0 || ssid.length() > WIFI_STA_CONFIG_SSID_MAX_LEN",
        "password.length() > 0 && (password.length() < WIFI_STA_CONFIG_PASSWORD_MIN_LEN || password.length() > WIFI_STA_CONFIG_PASSWORD_MAX_LEN)",
        "ws().staPasswordSet = password.length() > 0",
        "ws().staConnected ? WiFi.localIP().toString() : String(\"0.0.0.0\")",
        "保留本轮连接的首个失败原因",
        "if (ws().staLastError[0] != 0) return",
        "snprintf(ws().staLastError, 24, \"%s\", code)",
        "snprintf(ws().staLastErrorMessage, 128, \"%s\", message)",
        "ws().staTimedOut = timedOut",
        "STA failed: %s",
        "ws().staApplyPending = true",
        "WIFI_STA_CONFIG_APPLY_DELAY_MS = 800",
        "ws().staApplyDeadlineMs = millis() + WIFI_STA_CONFIG_APPLY_DELAY_MS",
        "WIFI_STA_CONFIG_PREF_ENABLED_KEY = \"sta_en\"",
        "WIFI_STA_CONFIG_PREF_SSID_KEY = \"sta_ssid\"",
        "WIFI_STA_CONFIG_PREF_PASSWORD_KEY = \"sta_pass\"",
        "ws().prefs->putBool(WIFI_STA_CONFIG_PREF_ENABLED_KEY, false)",
        "ws().prefs->remove(WIFI_STA_CONFIG_PREF_SSID_KEY)",
        "ws().prefs->remove(WIFI_STA_CONFIG_PREF_PASSWORD_KEY)",
        "clearWifiStaRuntimeStateWithoutDisconnect()",
        "WIFI_STA_SSID",
        "WIFI_STA_PASSWORD",
        "STA disabled by preference",
        "STA config invalid",
        "ws().staConfigured = true",
        "WIFI_STA_STATUS",
        "WIFI_STA_SSID:",
        "WIFI_STA_PASSWORD:",
        "WIFI_STA_APPLY",
        "WIFI_STA_CLEAR",
        "WIFI_STA_SSID_SAVED configured=%d",
        "WIFI_STA_PASSWORD_SAVED password_set=%d",
        "NACK:WIFI_STA_NOT_CONFIGURED",
        "WIFI_STA_APPLY_OK ssid=\\\"%s\\\"",
        "Serial2.printf(\"WIFI|%s|%s\\n\", ws().staSsid, ws().staPassword);",
        "HOST_WIFI_PROVISIONING_SENT ssid=\\\"%s\\\"",
        "host wifi provisioning sent ssid=%s",
        "WIFI_STA_CLEARED",
    ]:
        assert symbol in sta_source

    assert "processWifiStaConfigCommand(line, out, wifiRuntime)" in source


def test_wireless_command_policy_helpers_are_split_from_sketch():
    source = firmware_source_text()
    wireless_header = (PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "WirelessConsole.h").read_text(encoding="utf-8")
    wireless_source = (PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "WirelessConsole.cpp").read_text(encoding="utf-8")
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")

    assert "enum WirelessCommandOrigin" in wireless_header
    assert "bool isWirelessCommandAllowed(const String& line, WirelessCommandOrigin origin, WifiRuntimeState& ws)" in wireless_header
    assert "bool isParkLockedWirelessCommand(const String& line)" in wireless_header
    assert "bool isWirelessOtaOpenCommand(const String& line)" in wireless_header
    assert "bool isWirelessOtaStatusCommand(const String& line)" in wireless_header
    assert "bool isWirelessOtaCloseCommand(const String& line)" in wireless_header
    assert "bool isLocalOtaOpenCommand(const String& line)" in wireless_header
    assert "bool isWifiStaConfigCommand(const String& line)" in wireless_header
    assert "bool isWirelessControlCommand(const String& line)" in wireless_header
    assert "String redactWirelessConsoleLine(const String& line)" in wireless_header
    assert "String redactWirelessConsoleLine(const String& line)" in wireless_source
    assert "#include \"WirelessConsole.h\"" in sketch_source

    for symbol in [
        "line.equalsIgnoreCase(\"PING\")",
        "line.equalsIgnoreCase(\"STATUS\")",
        "line.startsWith(\"AUTH:\")",
        "car_output.park == PARK_LOCKED",
        "line.equalsIgnoreCase(\"FILTER_TEST\")",
        "line.startsWith(\"WIFI_STA_PASSWORD:\")",
        "AUTH:<redacted>",
        "WIFI_STA_PASSWORD:<redacted>",
        "return isWirelessControlCommand(line);",
    ]:
        assert symbol in wireless_source

    assert "static bool isWirelessCommandAllowed" not in sketch_source
    assert "static bool isWirelessControlCommand" not in sketch_source
    assert "static bool isParkLockedWirelessCommand" not in sketch_source
    assert "static String redactWirelessConsoleLine" not in sketch_source


def test_drift_assist_helpers_remain_available_after_module_split():
    source = firmware_source_text()

    for symbol in [
        "#define DRIFT_ASSIST_ENABLED     1",
        "void update_drift_assist_control(bool driftValid, bool driftScaleValid)",
        "int apply_drift_assist(int driver_steering)",
        "if (!drift_assist_enabled)",
        "constrain(final_steering, -100, 100)",
    ]:
        assert symbol in source


def test_steering_control_helpers_remain_available_after_module_split():
    source = firmware_source_text()

    for symbol in [
        "struct PIDConfig",
        "struct PIDState",
        "void reset_steering_filter()",
        "int process_steering_signal(int raw_pwm)",
        "constrain((int)pid_state.current_smooth_output, -100, 100)",
        "safe_mode_active = true",
        "mus4LogLine(\"steering\", \"ALARM: Steering Sensor Fault! Safe Mode Activated.\")",
        "void run_steering_tests()",
        "Starting Steering Signal Processing Unit Tests (PID Enabled)",
    ]:
        assert symbol in source



def test_diagnostic_helpers_remain_available_after_module_split():
    source = firmware_source_text()
    diagnostics_source = (PROJECT_ROOT / "libraries" / "mus4_diag" / "src" / "Diagnostics.cpp").read_text(encoding="utf-8")
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")

    for symbol in [
        "bool runBenchmarks()",
        "BENCH: loops=%lu duration=%lums",
        "bool runRegression()",
        "REGRESS: ok=%d",
        "bool runStress()",
        "STRESS: errors_delta=%lu",
        "void notifyDegrade()",
        "void evalDegrade()",
        "DEGRADED MODE ACTIVE",
    ]:
        assert symbol in source

    assert "bool runBenchmarks()" in diagnostics_source
    assert "static bool runBenchmarks()" not in sketch_source
    assert "bool runRegression()" in diagnostics_source
    assert "static bool runRegression()" not in sketch_source
    assert "bool runStress()" in diagnostics_source
    assert "static bool runStress()" not in sketch_source
    assert "void evalDegrade()" in diagnostics_source
    assert "static void evalDegrade()" not in sketch_source


def test_serial_buffer_type_is_shared_after_module_split():
    source = firmware_source_text()
    serial_buffer_types = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "SerialBufferTypes.h").read_text(encoding="utf-8")
    diagnostics_source = (PROJECT_ROOT / "libraries" / "mus4_diag" / "src" / "Diagnostics.cpp").read_text(encoding="utf-8")
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")

    assert "struct SerialBuf" in serial_buffer_types
    assert "char buf[256]" in serial_buffer_types
    assert "uint32_t errors" in serial_buffer_types
    assert "#include \"SerialBufferTypes.h\"" in source
    assert "struct SerialBuf" not in diagnostics_source
    assert "struct SerialBuf" not in sketch_source



def test_gamepad_mode_remains_available_after_module_split():
    source = firmware_source_text()

    assert "void sendGamepadPacket()" in source
    assert "bleGamepad.setLeftThumb(0, ly)" in source
    assert "bleGamepad.setRightThumb(lx, 0)" in source



def test_sensor_helpers_remain_available_after_module_split():
    source = firmware_source_text()

    for symbol in [
        "void printLastI2CScanSummary()",
        "void read_ina219()",
        "void setup_ina219()",
        "void read_mpu6050()",
        "void scanI2CBus()",
        "bool tryInitMPU6050OnCurrentBus(uint8_t *activeAddress, int maxRetriesPerAddress)",
        "void setup_mpu6050()",
    ]:
        assert symbol in source



def test_joystick_calibration_remains_available_after_module_split():
    source = firmware_source_text()

    assert "struct AxisCalibration" in source
    assert "struct JoystickCalibrationData" in source
    assert "enum class JoystickCalState" in source
    assert "void loadJoystickCalibration()" in source
    assert "bool saveJoystickCalibration()" in source
    assert "void resetJoystickCalibration()" in source
    assert "int mapJoystickAxis(" in source
    assert "bool startJoystickCalibration(Print& out)" in source
    assert "void updateJoystickCalibration()" in source
    assert "MUS4_PREF_JOYSTICK_STEER_MIN_KEY" in source
    assert "MUS4_PREF_JOYSTICK_STEER_EN_KEY" in source
    assert "MUS4_PREF_STEER_MIN_KEY" in source
    assert "MUS4_PREF_STEER_CAL_EN_KEY" in source



def test_log_bridge_remains_available_after_module_split():
    source = firmware_source_text()

    assert "void mus4SetWebLogSink(Mus4LogSink sink)" in source
    assert "void setMus4LogTargetWeb()" in source
    assert "void mus4LogLine(const char* source, const String& line)" in source
    assert "void mus4Logf(const char* source, const char* fmt, ...)" in source
    assert "extern uint8_t mus4LogTarget" in source
    assert "mus4SetWebLogSink(appendWebLog)" in source


def test_web_log_buffer_is_split_from_sketch():
    sketch = MUS4_SKETCH.read_text(encoding="utf-8")
    source = firmware_source_text()

    assert "void appendWebLog(const char* source, const String& line)" in source
    assert "void appendWebLogLines(const char* source, const String& text)" in source
    assert "void writeWebLogsJson(String& response, uint32_t since)" in source
    assert "static void appendWifiWebLog" not in sketch
    assert "appendWifiWebLog(" not in sketch
    assert "void processWirelessConsoleLine(const String& line, Print& out, WirelessCommandOrigin origin)" in source
    assert "void printWirelessStatus(Print& out)" in source
    assert "static void processWirelessConsoleLine" not in sketch
    assert "static void printWirelessStatus" not in sketch



def test_i2c_and_led_helpers_remain_available_after_module_split():
    source = firmware_source_text()

    for symbol in [
        "bool I2CRead(uint8_t Address, uint8_t Register, uint8_t Nbytes, uint8_t *Data)",
        "uint16_t I2CReadValue(uint8_t addr, uint8_t reg)",
        "void I2CWriteValue(uint8_t Address, uint8_t Register, uint16_t Data)",
        "const char *identifyI2CDeviceByAddress(uint8_t address)",
        "bool I2CReadRegister8(uint8_t address, uint8_t reg, uint8_t *value)",
        "bool probeMPU6050AtAddress(uint8_t address, uint8_t *whoAmI)",
        "void setLEDColor(CRGB targetColor)",
        "void setLEDToggle(CRGB color1, CRGB color2)",
        "void setLEDToggle(CRGB color1, CRGB color2, CRGB color3)",
        "void scanLEDToggle()",
        "void runLedPowerOnSelfTest()",
        "runLedPowerOnSelfTest();",
    ]:
        assert symbol in source



def test_rc_interrupt_state_keeps_iram_and_volatile_guards():
    source = firmware_source_text()

    assert re.search(r"^volatile\s+uint16_t\s+pwm_value\[RC_CHANNEL_COUNT\]", source, re.MULTILINE)
    assert re.search(r"^volatile\s+unsigned\s+long\s+last_valid_time\[RC_CHANNEL_COUNT\]", source, re.MULTILINE)
    assert "void IRAM_ATTR handle_interrupt" in source
    assert "void IRAM_ATTR CH1_interrupt()" in source
    assert "static bool IRAM_ATTR onRcModeCapture" in source
    assert "void setupRcPwmCapture()" in source


def test_rc_pwm_capture_is_split_from_sketch():
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")
    capture_source = (PROJECT_ROOT / "libraries" / "mus4_rc" / "src" / "RcPwmCapture.cpp").read_text(encoding="utf-8")

    assert "#include \"RcPwmCapture.h\"" in sketch_source
    assert "static void IRAM_ATTR acceptRcPulse" not in sketch_source
    assert "void IRAM_ATTR handle_interrupt" not in sketch_source
    assert "void IRAM_ATTR CH1_interrupt()" not in sketch_source
    assert "void (*isr_functions[RC_CHANNEL_COUNT])()" not in sketch_source
    assert "mcpwm_new_capture_timer" not in sketch_source
    assert "static void IRAM_ATTR acceptRcPulse" in capture_source
    assert "void IRAM_ATTR handle_interrupt" in capture_source
    assert "void IRAM_ATTR CH1_interrupt()" in capture_source
    assert "void (*isr_functions[RC_CHANNEL_COUNT])()" in capture_source
    assert "void setupRcPwmCapture()" in capture_source


def test_control_mixer_is_split_from_sketch():
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")
    mixer_source = (PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "ControlMixer.cpp").read_text(encoding="utf-8")

    assert "#include \"ControlMixer.h\"" in sketch_source
    assert "void mode_change(bool modeValid)" not in sketch_source
    assert "void updateControlOutput()" not in sketch_source
    assert "int lastCarMode = -1" not in sketch_source
    assert "int carOutputModeLast = -1" not in sketch_source
    assert "void mode_change(bool modeValid)" in mixer_source
    assert "void updateControlOutput()" in mixer_source
    assert "buzzer.playModeSound" in mixer_source
    assert "sendGamepadPacket()" in mixer_source
    assert "apply_drift_assist" in mixer_source


def test_safety_state_is_split_from_sketch():
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")
    safety_header = (PROJECT_ROOT / "libraries" / "mus4_safety" / "src" / "SafetyState.h").read_text(encoding="utf-8")
    safety_source = (PROJECT_ROOT / "libraries" / "mus4_safety" / "src" / "SafetyState.cpp").read_text(encoding="utf-8")

    assert "#include \"SafetyState.h\"" in sketch_source
    assert "void emergencyStop()" not in sketch_source
    assert "void park_change()" not in sketch_source
    assert "enum EmergencyStopState" not in sketch_source
    assert "EmergencyStopState emergencyStopState" not in sketch_source
    assert "enum EmergencyStopState" in safety_header
    assert "extern EmergencyStopState emergencyStopState" in safety_header
    assert "void emergencyStop()" in safety_source
    assert "void park_change()" in safety_source
    assert "EmergencyStopState emergencyStopState = EST_IDLE" in safety_source
    assert "buzzer.playParkUnlockSound()" in safety_source
    assert "buzzer.playParkLockSound()" in safety_source


def test_actuator_output_is_split_from_sketch():
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")
    actuator_source = (PROJECT_ROOT / "libraries" / "mus4_safety" / "src" / "ActuatorOutput.cpp").read_text(encoding="utf-8")

    assert "#include \"ActuatorOutput.h\"" in sketch_source
    assert "ledcAttachChannel(STEERING_PIN" not in sketch_source
    assert "ledcWriteChannel(CH_STEERING" not in sketch_source
    assert "ledcAttachChannel(THROTTLE_PIN" not in sketch_source
    assert "ledcWriteChannel(CH_THROTTLE" not in sketch_source
    assert "setupActuatorOutput()" in sketch_source
    assert "updateActuatorOutput()" in sketch_source
    assert "void setupActuatorOutput()" in actuator_source
    assert "void updateActuatorOutput()" in actuator_source
    assert "ledcAttachChannel(STEERING_PIN" in actuator_source
    assert "ledcWriteChannel(CH_STEERING" in actuator_source
    assert "int servo_mid_v = 7372" in actuator_source
    assert "int motor_mid_v = 7372" in actuator_source
    assert "extern const int SERVO_RANGE_V = 2458" in actuator_source
    assert "extern const int MOTOR_RANGE_V = 2458" in actuator_source


def test_wifi_ota_status_helpers_are_split_from_sketch():
    source = firmware_source_text()
    ota_header = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiOta.h").read_text(encoding="utf-8")
    ota_source = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiOta.cpp").read_text(encoding="utf-8")
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")

    assert "#include \"WifiOta.h\"" in sketch_source
    assert "unsigned long wifiOtaTtlMs(OtaRuntimeState& os, WifiRuntimeState& ws)" in ota_header
    assert "void printWifiOtaStatus(Print& out, OtaRuntimeState& os, WifiRuntimeState& ws)" in ota_header
    assert "void closeWifiOtaWindow(const char* reason, OtaRuntimeState& os)" in ota_header
    assert "void forceWifiOtaParkLocked()" in ota_header
    assert "void keepDevModeOtaWindowActive(OtaRuntimeState& os, WifiRuntimeState& ws)" in ota_header
    assert "bool shouldEmitSerial1Telemetry(OtaRuntimeState& os)" in ota_header
    assert "void openLocalWifiOtaWindow(const String& line, Print& out, SerialBuf& sb, OtaRuntimeState& os)" in ota_header
    assert "bool processLocalOtaMaintenanceCommand(const String& line, Print& out, SerialBuf& sb, OtaRuntimeState& os, WifiRuntimeState& ws)" in ota_header
    assert "void openWifiOtaWindow(Print& out, WirelessCommandOrigin origin, OtaRuntimeState& os, WifiRuntimeState& ws)" in ota_header
    assert "void updateWifiOta(OtaRuntimeState& os, WifiRuntimeState& ws)" in ota_header
    assert re.search(r"^unsigned long\s+wifiOtaTtlMs\s*\(OtaRuntimeState& os, WifiRuntimeState& ws\)", ota_source, re.MULTILINE)
    assert re.search(r"^void\s+printWifiOtaStatus\s*\(Print& out, OtaRuntimeState& os, WifiRuntimeState& ws\)", ota_source, re.MULTILINE)
    assert re.search(r"^void\s+closeWifiOtaWindow\s*\(const char\* reason, OtaRuntimeState& os\)", ota_source, re.MULTILINE)
    assert re.search(r"^void\s+forceWifiOtaParkLocked\s*\(\)", ota_source, re.MULTILINE)
    assert re.search(r"^void\s+keepDevModeOtaWindowActive\s*\(OtaRuntimeState& os, WifiRuntimeState& ws\)", ota_source, re.MULTILINE)
    assert re.search(r"^bool\s+shouldEmitSerial1Telemetry\s*\(OtaRuntimeState& os\)", ota_source, re.MULTILINE)
    assert re.search(r"^void\s+openLocalWifiOtaWindow\s*\(const String& line, Print& out, SerialBuf& sb, OtaRuntimeState& os\)", ota_source, re.MULTILINE)
    assert re.search(r"^bool\s+processLocalOtaMaintenanceCommand\s*\(const String& line, Print& out, SerialBuf& sb, OtaRuntimeState& os, WifiRuntimeState& ws\)", ota_source, re.MULTILINE)
    assert re.search(r"^void\s+openWifiOtaWindow\s*\(Print& out, WirelessCommandOrigin origin, OtaRuntimeState& os, WifiRuntimeState& ws\)", ota_source, re.MULTILINE)
    assert re.search(r"^void\s+updateWifiOta\s*\(OtaRuntimeState& os, WifiRuntimeState& ws\)", ota_source, re.MULTILINE)
    assert "static void printWifiOtaStatus" not in sketch_source
    assert "static void closeWifiOtaWindow" not in sketch_source
    assert "static void forceWifiOtaParkLocked" not in sketch_source
    assert "static void keepDevModeOtaWindowActive" not in sketch_source
    assert "static bool shouldEmitSerial1Telemetry" not in sketch_source
    assert "static void openLocalWifiOtaWindow" not in sketch_source
    assert not re.search(r"^bool\s+processLocalOtaMaintenanceCommand\s*\(", sketch_source, re.MULTILINE)
    assert "static void openWifiOtaWindow" not in sketch_source
    assert "static void updateWifiOta" not in sketch_source
    assert "OTA_STATUS started=%d window=%d in_progress=%d ttl_ms=%lu progress=%u park=%d dev_mode=%d park_guard=%d" in ota_source
    assert "if (!os.windowOpen) return 0" in ota_source
    assert "WIFI_CONSOLE_AP_PASSWORD" in ota_source
    assert "WIFI_OTA_PORT" in ota_source
    assert "WIFI_OTA_WINDOW_MS" in ota_source
    assert "if (ws.devModeEnabled) return WIFI_OTA_WINDOW_MS" in ota_source
    assert "os.deadlineMs - now" in ota_source
    assert "os.started ? 1 : 0" in ota_source
    assert "os.lastProgressPct" in ota_source
    assert "car_output.park ? 1 : 0" in ota_source
    assert "os.parkGuardActive ? 1 : 0" in ota_source
    assert "os.windowOpen = false" in ota_source
    assert "os.deadlineMs = 0" in ota_source
    assert "os.inProgress = false" in ota_source
    assert "os.parkGuardActive = false" in ota_source
    assert "os.lastProgressPct = 0" in ota_source
    assert "ArduinoOTA.end()" in ota_source
    assert "os.started = false" in ota_source
    assert "mus4LogLine(\"ota\", String(\"closed: \") + reason)" in ota_source
    assert "rc_data.park = PARK_LOCKED" in ota_source
    assert "car_output.park = PARK_LOCKED" in ota_source
    assert "car_output.throttle = 0" in ota_source
    assert "if (!ws.devModeEnabled) return" in ota_source
    assert "ensureWifiOtaStarted()" in ota_source
    assert "os.windowOpen = true" in ota_source
    assert "os.deadlineMs = millis() + WIFI_OTA_WINDOW_MS" in ota_source
    # v1.7.8 起：仅在 OTA 真正传输期间暂停 Serial1，避免 DEV ON 时窗口长期打开阻塞通信。
    assert "return !os.inProgress;" in ota_source
    assert "line.substring(11).equals(WIFI_CONSOLE_AP_PASSWORD)" in ota_source
    assert "out.println(\"NACK:AUTH_REQUIRED\")" in ota_source
    assert "serialBufIncrementErrors(sb);" in ota_source
    assert "os.lastProgressPct = 0" in ota_source
    assert "OTA_READY ip=%s port=%u ttl_ms=%lu" in ota_source
    assert "mus4LogLine(\"ota\", \"ready: local\")" in ota_source
    assert "isLocalOtaOpenCommand(line)" in ota_source
    assert "openLocalWifiOtaWindow(line, out, sb, os)" in ota_source
    assert "isWirelessOtaStatusCommand(line)" in ota_source
    assert "printWifiOtaStatus(out, os, ws)" in ota_source
    assert "isWirelessOtaCloseCommand(line)" in ota_source
    assert "closeWifiOtaWindow(\"LOCAL\", os)" in ota_source
    assert "out.println(\"OTA_CLOSED\")" in ota_source
    assert "return false" in ota_source
    assert "ws.devModeEnabled && origin == WIRELESS_ORIGIN_WEB" in ota_source
    assert "if (!webDevMode && !ws.consoleAuthenticated && !isWirelessConsoleAuthDisabled())" in ota_source
    assert "out.println(\"NACK:AUTH_REQUIRED\")" in ota_source
    assert "if (car_output.park != PARK_LOCKED)" in ota_source
    assert "out.println(\"NACK:PARK_REQUIRED\")" in ota_source
    assert ota_source.count("serialBufIncrementErrors(wifiConsoleBuf);") == 2
    assert "mus4LogLine(\"ota\", webDevMode ? \"ready: web_dev\" : \"ready\")" in ota_source
    assert "if (ws.devModeEnabled) keepDevModeOtaWindowActive(os, ws)" in ota_source
    assert "if (!os.windowOpen) return" in ota_source
    assert "if (os.inProgress || os.parkGuardActive)" in ota_source
    assert "forceWifiOtaParkLocked()" in ota_source
    assert "unsigned long now = millis()" in ota_source
    assert "!ws.devModeEnabled && !os.inProgress && (long)(now - os.deadlineMs) >= 0" in ota_source
    assert "closeWifiOtaWindow(\"TIMEOUT\", os)" in ota_source
    assert "ArduinoOTA.handle()" in ota_source
    assert "inline bool shouldEmitSerial1Telemetry(OtaRuntimeState& os) { (void)os; return true; }" in ota_header
    assert "printWifiOtaStatus(out, otaRuntime, wifiRuntime)" in source
    assert "closeWifiOtaWindow(\"USER\", otaRuntime)" in source
    assert "closeWifiOtaWindow(\"DEV_MODE_OFF\", otaRuntime)" in source


def test_wireless_ota_and_control_safety_guards_remain_present():
    source = firmware_source_text()

    assert "bool parseAndValidateCommand(String cmd, int* throttle, int* steering)" in source
    assert "t < -100 || t > 100 || s < -100 || s > 100" in source
    assert "isWirelessOtaOpenCommand(line)" in source
    assert "car_output.park == PARK_LOCKED" in source
    # v1.7.8 起：Serial1 暂停语义仅看 inProgress（见 WifiOta.cpp::shouldEmitSerial1Telemetry）
    assert "return !os.inProgress;" in source
    assert "forceWifiOtaParkLocked" in source
    assert "AUTH:<redacted>" in source
    assert "WIFI_STA_PASSWORD:<redacted>" in source


def test_web_console_uses_dev_label_for_development_switch():
    """v1.8.24：DEV 开关由滑珠开关改为 DonkeyDrifter 同款文字胶囊按钮
    （#devModeToggle 直接显示 "DEV"，devOn 态 cyan 高亮）；滑珠 / devModeSwitchText /
    devModeCheck / requestDevModeToggle 死代码全部移除，状态改由 uiDevMode 维护。"""
    source = firmware_source_text()

    assert "DEV <b id=\"devModeSwitchText\">OFF</b>" not in source
    assert "devModeSwitchText" not in source
    assert "devModeCheck" not in source
    assert "requestDevModeToggle" not in source
    # v1.8.21：DEV 开关恢复至 DC 头部（PR #124 曾移至 DonkeyDrifter 顶栏，现加回）
    # v1.8.24：改为 DD 同款文字胶囊按钮，role=switch + aria-checked 由 renderDevMode 同步
    assert 'id="devModeToggle" onclick="toggleDevModeFromSwitch()" role="switch" aria-checked="false">DEV</button>' in source
    assert '#devModeToggle' in source
    assert '#devModeToggle.devOn{' in source
    assert "function renderDevMode(v){uiDevMode=!!v" in source
    assert "function toggleDevModeFromSwitch(){if(uiDevMode)" in source
    assert "DEV MODE <b id=\"devModeSwitchText\">OFF</b>" not in source
    assert "DEBUG MODE <b id=\"devModeSwitchText\">OFF</b>" not in source
    assert "Auto OTA <b id=\"devModeSwitchText\">OFF</b>" not in source


def test_web_console_header_and_state_cards_keep_compact_layout():
    source = firmware_source_text()

    # v1.8.21：OTA 按钮与 DEV 开关恢复至 DC 头部（PR #124 曾移至 DonkeyDrifter 顶栏，现加回）
    # v1.8.24：OTA 改为 .otaLink 文字胶囊，DEV 改为 #devModeToggle 文字胶囊（DD 同款）
    assert '.otaLink{display:inline-flex;align-items:center;justify-content:center;height:32px' in source
    assert '#devModeToggle{display:inline-flex;align-items:center;justify-content:center;height:32px' in source
    assert '#devModeToggle' in source
    # v1.8.20：主 DC 页标题行默认显示，仅在 DD 嵌入（?embedded=1）时经 body.embedded 隐藏
    assert ".headerRow{display:flex;align-items:center;" in source
    assert "body.embedded .headerRow{display:none}" in source
    assert ".toggleSwitch{position:relative;display:inline-flex;align-items:center;gap:8px;cursor:pointer}" in source
    assert ".otaLink" in source
    # Apple UI 改造：devHint 悬停小字已删除；安全提示由开启 DEV 时的确认弹窗 devModeModal 承担
    assert "devHint" not in source
    assert 'data-i18n="dev.body"' in source
    # v1.10.6：版本号标签去全大写（letter-spacing:0;font-weight:500），uppercase 全站仅保留 .stateHead 一处
    assert ".version{color:var(--ink3);font-size:12px;letter-spacing:0;font-weight:500;display:inline-block}" in source
    assert ".ghLink{display:inline-flex;align-items:center;color:var(--ink3);margin-left:6px}" in source
    # v1.10.6：卡片网格间距 10→12
    assert ".stateGrid{display:grid;gap:12px;align-items:stretch;grid-template-columns:" in source
    assert "#modeCard{grid-area:mode}" in source
    assert "#parkCard{grid-area:park}" in source
    assert "#driftCard{grid-area:drift}" in source
    assert "#voltageCard{grid-area:voltage}" in source
    assert "#networkCard{grid-area:network}" in source
    assert 'grid-template-areas:"mode park drift voltage network"' in source
    assert 'grid-template-areas:"mode park drift" "voltage network network"' in source


def test_web_console_header_logo_left_of_title():
    """顶栏主标题左侧 logo：与 Donkey 页面（launcher）同款 .headerLogo
    （32x32、8px 圆角、1px 描边、align-self:center），直接复用固件内嵌的
    /favicon.png（与 Projects/logo.png 同一头盔图），浅色主题描边同步切换。"""

    source = firmware_source_text()

    assert ".headerLogo{width:32px;height:32px;border-radius:8px;border:1px solid var(--line);align-self:center}" in source
    # 浅色描边经变量块切换（Apple UI 改造：元素级浅色覆盖规则已收敛为 CSS 变量）
    assert '--line:rgba(0,0,0,.08)' in source
    # 位置：logo 在 headerRow 内、主标题 <h1> 左边
    header_pos = source.index('<div class="headerRow">')
    logo_pos = source.index('<img class="headerLogo" src="/favicon.png" alt="Drifter Console">')
    h1_pos = source.index('<h1><a class="titleLink" href="https://www.donkeydrift.com" target="_blank" rel="noopener" data-i18n="app.title">Drifter Console</a></h1>')
    assert header_pos < logo_pos < h1_pos
    # v1.7.97 起 logo 包锚点：点击在新标签页打开 donkeydrift.com，布局不变
    assert '<a class="logoLink" href="https://www.donkeydrift.com" target="_blank" rel="noopener"><img class="headerLogo" src="/favicon.png" alt="Drifter Console"></a>' in source
    assert ".logoLink{display:inline-flex}" in source
    # Issue #179 起标题文字也包锚点：与 logo 同 URL、新标签页打开，颜色继承标题、无下划线
    assert '<h1><a class="titleLink" href="https://www.donkeydrift.com" target="_blank" rel="noopener" data-i18n="app.title">Drifter Console</a></h1>' in source
    assert ".titleLink{color:inherit;text-decoration:none}" in source
    # v1.8.15：标题字号/字重/字色与间距对齐 DD 主导航（text-xl 20px / font-bold 700 /
    # zinc-100 前景色；标题↔功能 32px = gap 12 + margin-right 20）
    assert "h1{margin:0;font-size:1.25rem;font-weight:700;line-height:1.75rem}" in source
    assert ".headerRow h1{color:var(--ink);margin:0 20px 0 0}" in source
    # v1.10.11：标题字重恢复 700——v1.9.0 引入的 html:root h1{font-weight:600;letter-spacing:-0.02em}
    # 高优先级覆写把四页标题压成 600 细体+紧字距，用户实机评审要求恢复 v1.9.0 前的粗标题
    assert 'html:root h1{font-weight:700}' in source
    assert 'html:root h1{font-weight:600' not in source
    assert 'html[data-theme="light"]{--bg:#f5f5f7;--ink:#1d1d1f;' in source


def test_web_console_mobile_header_layout():
    """窄屏（手机/平板竖屏，max-width:820px）头部重排为固定 4 行：
    第 1 行 logo + 标题 + GitHub + 版本号（紧跟 GitHub 右侧，整体左排）；
    第 2 行 打开 Donkey / 打开 DonkeyDrifter / 打开 Kimi Code Web / ZCode / 打开 DeepSeek Harness；
    第 3 行 红绿蓝（最左）+ OTA + 静音 + DEV（margin-left:auto 贴合最右端）；
    第 4 行 主题切换（左）+ 语言切换（右）。
    实现方式：headerRow 保持 flex-wrap，DOM 中三个 .rowBreak 分隔 span 桌面
    display:none，窄屏下 display:block + flex-basis:100% 强制换行，各元素用
    order 重排。桌面布局规则不动，仅靠媒体查询覆盖。
    v1.7.70 第 2 行新增"打开 Kimi Code Web"占位按钮，order 插入 8，后续顺移 +1。
    v1.8.7 第 2 行再新增"打开 DeepSeek Harness"按钮，order 插入 9，后续顺移 +1。
    v1.8.42 第 2 行再新增"ZCode"按钮（#openZCodeBtn，插在 Kimi Code Web 与
    DeepSeek Harness 之间），order 插入 9，后续顺移 +1。
    v1.8.67 第 2 行再新增"ZCode Remote"按钮（#openZCodeRemoteBtn，localStorage 远程控制
    链接入口，排在 DeepSeek Harness 之后、GitHub 链接之前），order 追加 11，
    .br2 换行分隔顺移 11→12。
    v1.8.68 #openZCodeRemoteBtn 撤下——旧「ZCode」按钮（#openZCodeBtn）原地替换为
    远程控制链接入口（有意行为变更，用户不要两个 ZCode 按钮并存），第 2 行恢复
    5 个入口，order 复原（#openZCodeBtn 仍 9），.br2 回到 11。"""

    source = firmware_source_text()

    assert ".rowBreak{display:none}" in source
    assert '<span class="rowBreak br1"></span>' in source
    # v1.8.21：Donkey / OTA / DEV 恢复至 DC 头部，br2/br3 随之加回
    assert '<span class="rowBreak br2"></span>' in source
    assert '<span class="rowBreak br3"></span>' in source
    # v1.10.0：座舱/Apple 切换器随座舱象限整体移除——版本号后直接接 br1，全仓库不得再有切换器残留
    assert '<span class="version" id="versionLabel">--</span><span class="rowBreak br1"></span>' in source
    assert 'skinSwitch' not in source and 'skinSeg' not in source
    assert 'skinCockpit' not in source and 'skinApple' not in source
    assert "@media (max-width:820px){.headerRow{align-items:center;gap:8px}" in source
    assert ".rowBreak{display:block;flex-basis:100%;height:0}" in source
    # 第 1 行：logo + 标题 + GitHub + 版本号
    assert ".headerLogo{order:1}" in source
    assert ".headerRow h1{order:2}" in source
    assert ".ghLink{order:3}" in source
    assert "#versionLabel{order:4}" in source
    assert "#versionLabel{order:4;margin-left:auto}" not in source
    assert ".br1{order:5}" in source
    # 第 2 行：Donkey / DonkeyDrifter / Kimi Code Web / ZCode / DeepSeek Harness（包在 .navLinks 里整组换行、可横向滚动）
    assert '</h1><span class="navLinks"><a class="navTab" data-i18n="button.enterDonkey" id="enterDonkeyBtn"' in source
    assert '<span data-i18n="button.openDsh">DeepSeek Harness</span></button></span><a class="ghLink"' in source
    assert ".navLinks{display:inline-flex;align-items:center;gap:12px}" in source
    assert ".navLinks{order:6;flex-basis:100%;overflow-x:auto;scrollbar-width:none}" in source
    assert ".navLinks::-webkit-scrollbar{display:none}" in source
    assert ".navLinks>*{flex:0 0 auto}" in source
    assert "#enterDonkeyBtn{order:6}" not in source
    assert "#enterDonkeyDrifterBtn{order:7}" not in source
    assert "#openKimiCodeWebBtn{order:8}" not in source
    assert "#openZCodeBtn{order:9}" not in source
    assert "#openDshBtn{order:10}" not in source
    # v1.8.68：v1.8.67 的 #openZCodeRemoteBtn 撤下，.br2 复原回 11
    assert "#openZCodeRemoteBtn" not in source
    assert ".br2{order:11}" in source
    # 第 3 行：静音（桌面右推 margin-left:auto 复位）+ 主题 + 语言（右对齐）
    assert ".headerRow .otaLink{order:13}" in source
    assert "#muteToggle{order:14;margin-left:0}" in source
    assert "#ledBlinkTabs{order:15}" in source
    assert "#devModeToggle{order:16;margin-left:auto}" in source
    assert "#themeToggle{order:18}" in source
    assert "#langToggle{order:19;margin-left:auto}" in source


def test_web_console_language_tabs_wired_to_set_language():
    """Issue #92（v1.8.3）：顶栏语言切换改为静音式单按钮 #langToggle
    （形态参照 #muteToggle/.muteButton），单击即在中↔英间来回切换，不弹菜单；
    按钮文字反映当前语言（中文态显"中"、英文态显"EN"，由 renderLangButton 渲染）。
    默认语言跟随浏览器：readStoredLanguage 对非 zh/en 存值回退
    detectBrowserLanguage()（navigator.language zh* → zh，其余 → en）；
    手动选择仍经 setLanguage 持久化 localStorage（mus4.ui.lang）。
    原 .langSwitch 中文/English 分段控件移除。
    v1.10.6：#ledBlinkTabs 元素早已移除，仅剩空壳定义的 .langTabs 分段控件 CSS
    （容器/分段/选中态 3 条规则）作为死样式整体清理，源中不再残留 langTabs。"""

    source = firmware_source_text()

    # v1.10.6：.langTabs 分段控件 CSS（容器/分段/选中态）已随死样式清理整体移除
    # （#ledBlinkTabs 元素早已不存在，规则无任何元素使用）
    assert ".langTabs" not in source
    # Issue #92 后续样式统一：三页面（DC/D/DD）语言按钮配色对齐 DC/D 深浅切换
    # （themeButton）——32×32 圆形、深色 #111820 底 + #344154 边框 + inset 1px
    # #2b3441 内圈、字色 #b9c5d3、hover #e8edf2；浅色 #f4f6f9/#ccd5df/#d5dce4/
    # #3f4f63、hover #1a2330；字体栈沿用 DD index.css :root（含 font-synthesis/
    # text-rendering/font-smoothing）；hover 补 background 锁定，抵消 DC 通用
    # button:hover 的背景覆盖
    assert ".langButton{display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;min-width:0;padding:0;border:1px solid var(--line2);border-radius:9999px;background:var(--card);box-shadow:inset 0 0 0 1px var(--line);color:var(--inkPill);font-family:-apple-system,BlinkMacSystemFont,\"Segoe UI\",\"Noto Sans\",Helvetica,Arial,sans-serif,\"Apple Color Emoji\",\"Segoe UI Emoji\";font-synthesis:none;text-rendering:optimizeLegibility;-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;font-size:12px;font-weight:600;line-height:1;cursor:pointer;transition:color .15s var(--ease),background-color .15s var(--ease),border-color .15s var(--ease)}" in source
    assert ".langButton:hover,.langButton:focus-visible{color:var(--ink);background:var(--card)}" in source
    # Apple UI 改造：浅色值收敛进变量块（--card:#f4f6f9 / --inkPill:#3f4f63 / --ink:#1a2330），元素级浅色覆盖规则已移除
    assert 'html[data-theme="light"] .langButton' not in source
    # DOM：单按钮 + 单击切换 + aria 标题走 i18n（沿用 language.title 词条）
    assert '<button type="button" id="langToggle" class="langButton" onclick="toggleLanguage()" aria-label="语言" data-i18n-aria="language.title">中</button>' in source
    # 分段控件死代码不残留（.langSwitch、data-lang 双按钮已随 Issue #92 移除）
    assert "langSwitch" not in source
    assert 'data-lang="zh"' not in source
    assert 'data-lang="en"' not in source
    assert ">English</button>" not in source
    # v1.8.21：OTA 按钮恢复至 DC 头部，otaLink 随之加回
    assert '<a href="/update" class="otaLink"' in source
    assert ".otaLink" in source
    # v1.8.3：单击切换 + 按钮文字渲染（applyLanguage 内调用 renderLangButton）
    assert "function toggleLanguage(){setLanguage(uiLang==='zh'?'en':'zh')}" in source
    assert "function renderLangButton(){const b=document.getElementById('langToggle');if(b)b.textContent=uiLang==='zh'?'中':'EN'}" in source
    assert "renderLangButton();refreshDynamicLabels()" in source
    # 默认语言跟随浏览器：存值非法/缺失时回退 detectBrowserLanguage（zh* → zh，其余 → en）
    assert "function readStoredLanguage(){try{const v=localStorage.getItem(LANG_STORAGE_KEY);return v==='zh'||v==='en'?v:detectBrowserLanguage()}catch(e){return detectBrowserLanguage()}}" in source
    assert "function detectBrowserLanguage(){try{return String(navigator.language||'').toLowerCase().indexOf('zh')===0?'zh':'en'}catch(e){return 'zh'}}" in source
    assert "function setLanguage(lang){uiLang=normalizeLanguage(lang);writeStoredLanguage(uiLang);applyLanguage(uiLang);fetch('/api/language?lang='+uiLang,{method:'POST'}).catch(()=>{})}" in source
    assert 'grid-template-areas:"mode park voltage" "drift drift drift" "network network network"' in source
    assert "minmax(160px,.56fr)" in source
    assert "grid-template-columns:84px 154px 100px" in source
    assert "#modeCard .stateValue,#parkCard .stateValue,#voltageCard .stateValue,#driftCard .stateValue,#networkCard .stateValue{font-size:18px}" in source
    assert "#modeCard .stateSub,#parkCard .stateSub,#driftCard .stateSub{font-size:11px}" in source
    assert "#voltageCard .stateMeta span,#networkCard .stateMeta span{font-size:13px}" in source
    assert "@media(max-width:620px){" in source
    assert ".rcGrid{grid-template-columns:repeat(3,minmax(72px,1fr))}" in source
    # v1.10.5：状态卡基础规则恢复共享变量 --line2 边框（v1.10.1 的 --stateCardLine 已删除）
    # v1.10.6：状态卡圆角收敛 10→12（全站圆角四档 8/12/18/胶囊）
    assert ".stateCard{position:relative;overflow:hidden;border:1px solid var(--line2);border-radius:12px;padding:12px" in source
    # v1.10.6：大数字字重 800→700
    assert ".stateValue{font-size:24px;font-weight:700;margin-top:4px;white-space:normal;overflow:visible;text-overflow:clip;word-break:normal;overflow-wrap:normal;line-height:1.08}" in source
    assert ".stateMeta span{font-size:15px;font-weight:700;white-space:normal;overflow:visible;text-overflow:clip;word-break:normal;overflow-wrap:normal;line-height:1.2}" in source
    assert "text-overflow:ellipsis" not in source


def test_web_console_header_github_link_replaces_version_label():
    """标题右侧（原版本号位置）放 GitHub 图标链接，新标签页打开
    DonkeyDrift/Firmware 仓库；图标用 currentColor 内嵌 SVG，
    默认暗色 #8fa1b5、悬停 ESP32 蓝 #5cc8ff。"""

    source = firmware_source_text()

    assert '<a class="ghLink" href="https://github.com/DonkeyDrift/Firmware" target="_blank" rel="noopener"' in source
    assert 'aria-label="GitHub: DonkeyDrift/Firmware"' in source
    assert '<svg viewBox="0 0 16 16" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58' in source
    # 位置：紧跟主标题 </h1>（原版本号位置）、在语言单按钮 langToggle 左边
    assert source.index('<h1><a class="titleLink" href="https://www.donkeydrift.com" target="_blank" rel="noopener" data-i18n="app.title">Drifter Console</a></h1>') < source.index('<a class="ghLink"') < source.index('id="langToggle"')
    assert '.ghLink{display:inline-flex;align-items:center;color:var(--ink3);' in source
    assert '.ghLink:hover{color:var(--accent)}' in source


def test_web_console_drift_card_tune_link_left_of_state_dot():
    """DRIFT 卡片右上角：Tune 文字与状态灯包在 .tunePair 行内容器里。状态灯
    inline-block + vertical-align:middle、无额外位移，圆点中心与其它卡片
    状态灯同为 cy=83 保持平行（圆点位置不再调整）；Tune 文字用
    vertical-align:-1px 下移 1px，使其视觉中心与圆点对齐（文字偏上的反馈）。
    卡片末尾不再有独立状态灯，避免与 Tune 文字挤在同一角落。"""

    source = firmware_source_text()

    drift = source[source.index('id="driftCard"'):source.index('id="voltageCard"')]
    assert '<span class="tunePair"><a href="/drift" id="driftTuneLink" data-i18n="state.tune">Tune</a><span class="stateDot"></span></span>' in drift
    assert 'id="driftNeedle"></i></div><span class="stateDot"></span></div>' not in drift
    assert '.tunePair{position:absolute;right:12px;top:11px;font-size:11px;line-height:10px;' in source
    assert '.tunePair a{color:var(--accent);text-decoration:none;vertical-align:-1px}' in source
    # 圆点无 transform 位移，保持与其它卡片平行；只调 Tune 文字
    assert '.tunePair .stateDot{position:static;display:inline-block;vertical-align:middle;margin-left:5px;width:10px;height:10px}' in source
    assert '.stateDot{position:absolute;right:12px;top:12px;width:10px;height:10px;' in source


def test_web_console_places_voltage_before_combined_network_card():
    source = firmware_source_text()

    drift_index = source.index('id="driftCard"')
    voltage_index = source.index('id="voltageCard"')
    network_index = source.index('id="networkCard"')

    assert 'id="apCard"' not in source
    assert 'id="staCard"' not in source
    assert drift_index < voltage_index < network_index


def test_web_console_network_card_uses_ap_sta_tabs_with_ssid_and_ip():
    source = firmware_source_text()

    assert 'id="networkApTab"' in source
    assert 'id="networkStaTab"' in source
    assert 'id="networkSsidValue"' in source
    assert 'id="networkMdnsValue"' not in source
    assert 'id="networkIpValue"' not in source
    assert 'id="networkSub"' not in source
    assert '<b data-i18n="state.ssid">SSID</b><span id="networkSsidValue">--</span>' in source
    assert '<b>LAN</b><span id="networkMdnsValue" onclick="openNetworkLanUrl()">--</span>' not in source
    # v1.10.6：state.remain 去全大写（REMAIN→Remain，与 .stateMeta b 去 uppercase 同步）
    assert '<b data-i18n="state.remain">Remain</b><span id="voltageSub">--</span>' in source
    assert 'onclick="event.stopPropagation();openNetworkSettings()"' in source
    # v1.7.42：无可复制 IP 时去掉 copyValue，悬停不再出现"点击复制 IP"；
    # v1.7.44 起统一抽为 netIpValid()（含大写 Disabled——固件 ap_ip 直报 Disabled）
    assert "function netIpValid(v){return !!v&&v!=='--'&&v!=='0.0.0.0'&&v.toLowerCase()!=='disabled'}" in source
    assert "networkValue.classList.toggle('copyValue',netIpValid(networkCopyIp))" in source
    # v1.7.44：AP Disabled（STA-only 关 AP）与 HOST 未上报时卡片边框与小点变红（#ff6b6b）
    assert ".netDown{border-color:var(--bad)}" in source
    assert ".netDown .stateDot{background:var(--bad)}" in source
    assert "'stateCard '+(hostIp?'mode0':'netDown')" in source
    assert "'stateCard '+(netIpValid(ap)?'mode0':'netDown')" in source
    assert "'stateCard '+(hostIp?'mode0':'driftOff')" not in source
    assert "networkCard.className='stateCard mode0'" not in source
    assert '<button class="gear" onclick="event.stopPropagation();openWifiStaModal()">' not in source
    assert 'ap_ssid=\\"%s\\"' in source
    assert 'sta_ssid=\\"%s\\"' in source
    assert "networkTabPinned" in source
    assert "staConnected?'sta':'ap'" in source
    assert ".netTabs{position:absolute;right:28px;top:8px;" in source
    assert "networkSub.textContent" not in source
    assert "networkIpValue.textContent" not in source
    assert "networkMdnsValue" not in source
    assert "openNetworkLanUrl" not in source
    assert ".local 打不开时请使用 STA IP" not in source
    assert "LAN 名称不可用，请使用 STA IP" not in source
    assert "v.toFixed(1)+'V'" in source
    assert "if(!isNaN(v)&&v>=5)" in source
    assert "voltageValue.textContent='--'" in source
    assert "voltageSub.textContent='--'" in source
    assert "if(!isNaN(v)&&v>0)" not in source
    assert "v.toFixed(2)+'V'" not in source


def test_web_console_ap_ssid_modal_and_api_are_present():
    source = firmware_source_text()

    assert 'id="wifiApModal"' in source
    assert 'AP 名称配置' in source
    assert 'id="apSsid"' in source
    assert '保存并重启 AP' in source
    assert 'openNetworkSettings()' in source
    assert 'openWifiApModal()' in source
    assert "selected==='ap'?openWifiApModal():openWifiStaModal()" in source
    assert "fetch('/api/wifi-ap')" in source
    assert "fetch('/api/wifi-ap',{method:'POST'" in source
    assert 'wifiWebServer.on("/api/wifi-ap", HTTP_GET, handleWifiWebAp)' in source
    assert 'wifiWebServer.on("/api/wifi-ap", HTTP_POST, handleWifiWebApSet)' in source
    assert 'MUS4_PREF_AP_SSID_KEY' in source
    assert 'wifiApSsid' in source
    assert 'scheduleWifiApRestart()' in source
    assert 'restartWifiAp()' in source
    assert 'WIFI_CONSOLE_AP_DEFAULT_SSID' in source
    assert 'WIFI_CONSOLE_AP_SSID' not in source
    # v1.8.62 起：AP 前缀规则提示行 #apNotice 默认隐藏，仅在输入含非法字符时
    # 显示（updateApPreview 比对剔除前后的原始值），改回合法输入即重新隐藏；
    # 保存流程消息（无效/保存中/失败）仍强制可见。
    assert '<p id="apNotice" data-i18n="wifi.apNotice" style="display:none">' in source
    assert 'raw!==clean' in source
    assert "apNotice.style.display=''" in source
    assert "apNotice.style.display='none'" in source


def test_wifi_ap_ssid_is_restricted_to_mdns_safe_hostname():
    source = firmware_source_text()
    identity_header = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiIdentity.h").read_text(encoding="utf-8")
    identity_source = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiIdentity.cpp").read_text(encoding="utf-8")
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")

    assert "bool isMdnsSafeHostnameChar(char c)" in identity_header
    assert "bool isMdnsSafeHostname(const String& value)" in identity_header
    assert "bool copyWifiApSsid(const String& ssid)" in identity_header
    assert "bool isValidApSsidPrefix(const String& value)" in identity_header
    assert "String wifiMdnsHostText()" in identity_header
    assert "String wifiMdnsUrlText()" in identity_header
    assert "#include \"WifiIdentity.h\"" in sketch_source
    assert "if (!isMdnsSafeHostname(ssid)) return false;" in identity_source
    assert "bool isValidApSsidPrefix" in identity_source
    assert "WIFI_IDENTITY_AP_SSID_MAX_LEN = 32" in identity_source
    assert "c >= 'A' && c <= 'Z'" in identity_source
    assert "c >= 'a' && c <= 'z'" in identity_source
    assert "c >= '0' && c <= '9'" in identity_source
    assert "c == '-'" in identity_source
    assert "value[0] == '-'" in identity_source
    assert "value[value.length() - 1] == '-'" in identity_source
    assert "host.toLowerCase()" in identity_source
    assert "String(\"http://\") + wifiMdnsHostText() + \".local/\"" in identity_source
    assert "static bool isMdnsSafeHostname" not in sketch_source
    assert "static String wifiMdnsHostText" not in sketch_source
    assert "前缀只能使用大小写字母和数字" in source
    assert "invalid_ssid" in source


def test_wifi_ap_ssid_prefix_is_limited_to_six_chars():
    """v1.7.22 起：AP/STA 互斥切换下 AP 与 STA 不会同时广播，派生 SSID 失去意义，
    getActiveWifiApSsid() 简化为直接返回基础 wifiApSsid；
    `buildWifiDevApSsid` / `wifiStaSsidShortUpper` / `wifiStaIpTailText` 三个
    辅助函数与对应文案一并退役。"""

    wifi_types = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "WifiConsoleTypes.h").read_text(encoding="utf-8")
    manager_header = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.h").read_text(encoding="utf-8")
    manager_source = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.cpp").read_text(encoding="utf-8")
    assets_source = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")
    source = firmware_source_text()

    # 基础 AP SSID 命名规则保留：6 位前缀 + "-ESP" 后缀
    assert 'const uint8_t WIFI_AP_SSID_PREFIX_MAX_LEN = 6;' in wifi_types
    assert 'const char* WIFI_AP_SSID_SUFFIX = "-ESP";' in wifi_types
    assert "String getActiveWifiApSsid()" in manager_header
    assert "String getActiveWifiApSsid()" in manager_source

    # 派生函数与派生分支均被移除
    assert "buildWifiDevApSsid" not in manager_source
    assert "wifiStaSsidShortUpper" not in manager_source
    assert "wifiStaIpTailText" not in manager_source
    assert "if (!wifiStaConnected) return String(wifiApSsid);" not in manager_source

    # 前端输入校验保留
    assert 'maxlength="6"' in assets_source
    assert '/^([A-Za-z0-9]{1,6})$/' in assets_source
    assert "长度为 1-6 位" in assets_source

    # UI 文案中派生说明已删除
    assert "前 3 位大写" not in source
    assert "last two IP octets" not in source
    assert "追加 STA" not in source
    assert "appends the first 3 uppercase chars of STA SSID" not in source


def test_web_console_exposes_ap_name_mdns_lan_console_entry():
    source = firmware_source_text()

    assert "#include <ESPmDNS.h>" in source
    assert "bool& wifiMdnsStarted" in source
    assert "void startWifiMdnsIfNeeded()" in source
    assert "void stopWifiMdnsIfNeeded()" in source
    assert "String wifiMdnsHostText()" in source
    assert "String wifiMdnsUrlText()" in source
    assert "MDNS.begin(wifiMdnsHostText().c_str())" in source
    assert 'MDNS.addService("http", "tcp", WIFI_WEB_CONSOLE_PORT)' in source
    assert "ESP.getEfuseMac" not in source


def test_web_status_and_sta_api_include_ap_name_mdns_console_url():
    source = firmware_source_text()

    status_body = re.search(
        r"void printWirelessStatus\(Print& out\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    sta_json_body = re.search(
        r"static String wifiStaJson\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")

    assert "mdns_host=\\\"%s\\\"" in status_body
    assert "mdns_url=%s" in status_body
    assert "mdns_started=%d" in status_body
    assert "web_log_dropped=%lu" in status_body
    assert "wifiMdnsHostText().c_str()" in status_body
    assert "wifiMdnsUrlText().c_str()" in status_body
    assert "wifiRuntime.mdnsStarted ? 1 : 0" in status_body
    assert "webLogBufferDropped()" in status_body
    assert "\\\"mdns_host\\\"" in sta_json_body
    assert "\\\"mdns_url\\\"" in sta_json_body
    assert "\\\"mdns_started\\\"" in sta_json_body
    assert "wifiMdnsHostText().c_str()" in sta_json_body
    assert "wifiMdnsUrlText().c_str()" in sta_json_body
    assert "host.toLowerCase()" in source
    assert "String(\"http://\") + wifiMdnsHostText() + \".local/\"" in source


def test_wifi_sta_to_sta_handoff_keeps_ap_as_transition_page():
    """v1.7.18 起 AP/STA 互斥切换：STA→STA 切换不再走旧的 handoff 三态共存路径——
    新保存的 SSID 由 applyWifiStaCredentials() 走「短暂回到 AP_STA → 1s grace 后切
    STA_ONLY」的统一链路。下列三个接口被保留为 no-op，只为减小调用方扰动。"""

    source = firmware_source_text()

    assert "WIFI_STA_HANDOFF_AP_KEEP_MS" not in source
    assert "WIFI_AP_STOP_AFTER_STA_CONNECTED_DELAY_MS" not in source
    assert "bool& wifiStaHandoffActive" in source
    assert "bool& wifiStaApplyFromAp" in source
    assert "char* const wifiStaHandoffTargetSsid" in source
    assert "void startWifiStaHandoff" in source
    assert "void finishWifiStaHandoff" in source
    assert "void clearWifiStaHandoff" in source

    handoff_body = re.search(
        r"void startWifiStaHandoff\(const String& /\*targetSsid\*/\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    # handoff 已退役 → no-op，只调用 clearWifiStaHandoff() 清残留字段
    assert "clearWifiStaHandoff()" in handoff_body
    assert "ensureWifiApAvailable()" not in handoff_body
    assert "restartWifiAp()" not in handoff_body

    # 调用方仍保留，HTTP POST 时按需触发但实际只是 no-op；source 仅作为后端 AP 判定的提示。
    assert "function wifiStaSaveSource()" in source
    assert "body.set('source',wifiStaSaveSource())" in source
    assert "wifiWebServer.arg(\"source\")" in source
    assert "startWifiStaHandoff(ssid)" in source


def test_wifi_sta_handoff_status_api_and_web_prompt_are_present():
    """v1.7.18 起：JSON 的 handoff_* 字段保留以避免前端解析报错；
    modal UI 复用为 STA 成功后的局域网访问提示，不恢复旧 handoff 状态机。"""

    source = firmware_source_text()
    sta_json_body = re.search(
        r"static String wifiStaJson\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")

    assert "handoff_active" in sta_json_body
    assert "handoff_target_ssid" in sta_json_body
    assert "handoff_sta_ip" in sta_json_body
    assert "handoff_ap_ssid" in sta_json_body
    assert "handoff_ap_url" in sta_json_body
    assert "handoff_mdns_url" in sta_json_body
    assert "http://192.168.4.1/" in source
    assert "恢复 AP" in source
    assert "打开新地址" in source
    assert "复制地址" in source



def test_web_console_sta_success_shows_lan_url_before_ap_closes():
    source = firmware_source_text()

    wait_body = re.search(
        r"async function waitWifiStaConnectionResult\(\)\{(?P<body>.*?)\}\nasync function saveWifiSta",
        source,
        re.DOTALL,
    ).group("body")
    handoff_url_body = re.search(
        r"function handoffStaUrl\(j\)\{(?P<body>.*?)\}\nfunction showWifiStaHandoffModal",
        source,
        re.DOTALL,
    ).group("body")
    handoff_modal_body = re.search(
        r"function showWifiStaHandoffModal\(j\)\{(?P<body>.*?)\}\nasync function copyHandoffIp",
        source,
        re.DOTALL,
    ).group("body")
    copy_body = re.search(
        r"async function copyHandoffIp\(\)\{(?P<body>.*?)\}\nasync function openHandoffUrl",
        source,
        re.DOTALL,
    ).group("body")

    assert "if(j&&j.connected)" in wait_body
    assert "j.sta_ip&&j.sta_ip!=='0.0.0.0'" in wait_body
    assert "showWifiStaHandoffModal(j)" in wait_body
    assert "redirectToStaConsole(j.sta_ip)" not in wait_body
    assert "if(j.handoff_active){showWifiStaHandoffModal(j);return true}" not in wait_body
    assert "staNotice.textContent=t('wifi.staConnected')+'\\n'+t('wifi.handoffLanIp')+j.sta_ip+'\\n'+t('wifi.handoffUrl')+'http://'+j.sta_ip+'/'" in wait_body
    assert "wifiStaModal.classList.remove('show')" not in wait_body
    assert "closeWifiStaModal();return true" not in wait_body
    assert "await new Promise(resolve=>setTimeout(resolve,800))" in wait_body
    assert "await new Promise(resolve=>setTimeout(resolve,1000))" not in wait_body

    assert "(j&&j.sta_ip)||(j&&j.handoff_sta_ip)||''" in handoff_url_body
    assert "'http://'+ip+'/'" in handoff_url_body

    # v1.7.46：handoff 弹窗文案走 i18n（t()），中英文案在 I18N 字典
    assert "t('wifi.handoffLanIp')" in handoff_modal_body
    assert "t('wifi.handoffUrl')" in handoff_modal_body
    assert "t('wifi.handoffSwitch')" in handoff_modal_body
    assert "t('wifi.handoffConnecting')" in handoff_modal_body
    assert "t('wifi.handoffHint')" in handoff_modal_body
    assert "I18N.zh['wifi.handoffSwitch']='请将电脑/手机切换到 Wi-Fi：'" in source
    assert "I18N.zh['wifi.handoffLanIp']='局域网 IP：'" in source
    # 带 IP AP 名新方案：引导去 Wi-Fi 列表看 MUS4-<设备IP>，不再让用户连 AP 开 192.168.4.1
    assert "MUS4-" in source
    assert "Wi-Fi 列表" in source
    assert "恢复 AP" in source
    assert "连接设备 AP" not in handoff_modal_body
    assert "192.168.4.1" not in handoff_modal_body

    assert 'data-i18n="button.copyUrl"' in source
    assert "'button.copyUrl':'复制地址'" in source
    assert "'button.copyUrl':'Copy URL'" in source
    assert "'toast.copiedUrl':'已复制地址：'" in source
    assert "'toast.copiedUrl':'Copied URL: '" in source
    assert "navigator.clipboard.writeText(url)" in copy_body
    assert "fallbackCopyText(url)" in copy_body
    assert "t('toast.copiedUrl')+url" in copy_body


def test_web_console_header_ota_button_and_log_area_are_compact():
    source = firmware_source_text()
    assets_source = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")

    assert "static const char WIFI_WEB_UPDATE_HTML[] PROGMEM" in assets_source
    assert "static const char WIFI_WEB_JUDGE_HTML[] PROGMEM" in assets_source
    assert "WebSocket first / pseudoSpeed monitor-first scoring" not in assets_source  # Apple UI 改造：Judge 页旧英文副标题小字已删除
    assert "<h1>Drift Judge</h1>" in assets_source
    assert "MUS4 HTTP OTA" in assets_source
    assert "static const char WIFI_WEB_UPDATE_HTML[] PROGMEM" not in sketch_source
    assert source.index('<section class="panel" id="chartPanel">') < source.index('<section class="panel" id="serialPanel">')
    assert '<section class="panel" id="serialPanel">' in source
    assert "#serialPanel{display:flex;flex-direction:column;gap:8px;padding-bottom:6px}" in source
    assert "#serialPanel .log{flex:1 1 auto;min-height:calc(5 * 1.35em + 16px);max-height:calc(20 * 1.35em + 16px)}" in source
    assert "@media(min-width:900px){.grid{grid-template-columns:minmax(0,2fr) minmax(0,1fr)}.wide{grid-column:1/-1}#diagnosticsPanel{grid-column:1/-1}}" in source
    # Issue #90：grid 列必须 minmax(0,…) 可收缩，否则终端标签条永远不会溢出、智能缩写不触发
    # v1.10.6：网格间距 10→12
    assert ".grid{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}" in source
    assert "grid-template-columns:2fr 1fr}" not in source
    assert "canvas{width:100%;height:auto;aspect-ratio:38/13;" in source
    assert "#chartPanel:fullscreen .chartCanvasWrap{width:min(100%,calc((100vh - 118px) * 38 / 13))}" in source
    assert "#chartPanel:fullscreen canvas{width:100%;height:auto;max-height:calc(100vh - 118px);aspect-ratio:38/13}" in source
    assert '<div class="chartCanvasWrap">' in source
    assert '.chartCanvasWrap{position:relative}' in source
    assert '#chartFullscreenBtn{position:absolute;right:8px;bottom:8px;z-index:2}' in source
    assert "dataMeta.textContent=transport+' realtime seq='+lastDataSeq+' +'+added" not in source
    assert "dataMeta.textContent=transport+' +'+added" not in source
    assert 'id="dataMeta"' not in source
    assert "data ready" not in source
    assert "dataMeta" not in source
    assert "@media(min-width:900px){.grid{grid-template-columns:2fr 1fr}.wide{grid-column:1/-1}}" not in source
    assert "@media(min-width:900px){.grid{grid-template-columns:1fr 2fr}.wide{grid-column:1/-1}}" not in source
    assert '.chartFooter{display:flex;gap:10px;align-items:center;justify-content:space-between;flex-wrap:wrap;margin-top:8px}.chartToolbar{display:flex;gap:6px;align-items:center}.chartTools{display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end;margin-top:8px}' in source
    assert '.chartControls' not in source
    assert 'class="iconButton" onclick="toggleChart()" id="chartBtn" title="暂停"' in source
    assert 'class="iconButton" onclick="clearChart()" title="清空"' in source
    assert 'class="iconButton" onclick="toggleChartFullscreen()" id="chartFullscreenBtn" title="全屏"' in source
    assert 'class="iconButton" onclick="toggleTub()" id="tubRecordBtn"' in source
    assert 'class="iconButton" onclick="td()" id="tubDownloadBtn"' in source
    assert 'ICON_RECORD=' in source
    assert 'ICON_RECORDING=' in source
    assert 'ICON_DOWNLOAD=' in source
    assert 'tubRecordBtn.classList.toggle' in source
    assert 'id="tubMeta"' in source
    assert 'class="recMeta"' in source
    assert 'function updateTubMeta()' in source
    assert 'tubMeta.textContent=tubSamples.length' in source
    assert '<span class="recMeta"><span data-i18n="tub.recorded">录制量</span><b id="tubMeta">0</b></span>' in source
    assert "function clearChart(){const wasRecording=tubRecording;pointHead=0;pointCount=0;points.fill(null);scrollOffset=0;smoothedDt=16;gridReady=false;tubSamples=[];tubStartedMs=0;tubStoppedMs=0;tubLastSeq=0;tubRecording=false;updateTubMeta();refreshDynamicLabels();if(wasRecording)line(t('tub.clearedWhileRecording'));draw()}" in source
    assert "c.innerHTML=chartPaused?ICON_PLAY:ICON_PAUSE" in source
    assert "f.innerHTML=document.fullscreenElement===chartPanel?ICON_FULLSCREEN_EXIT:ICON_FULLSCREEN" in source
    assert '<button onclick="clearChart()">清空曲线</button>' not in source
    assert '<button onclick="toggleChart()" id="chartBtn">暂停曲线</button>' not in source
    assert "'暂停曲线'" not in source
    assert "'继续曲线'" not in source
    assert "'退出全屏'" not in source
    assert "'全屏曲线'" not in source
    # v1.8.21：OTA 按钮与 DEV 开关恢复至 DC 头部（PR #124 曾移至 DonkeyDrifter 顶栏，现加回）
    assert '<a href="/update" class="otaLink"' in source
    assert 'id="devModeToggle"' in source
    assert '<select id="cmdTarget"><option value="serial" data-i18n="cmd.serial">Terminal</option><option value="web" data-i18n="cmd.web">Web</option></select><div id="termTabs"></div><button class="iconButton" onclick="addTerminalTab()" id="newTermBtn" title="新建终端" data-i18n-title="terminal.new"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg></button><button class="iconButton" onclick="togglePause()" id="pauseBtn" title="暂停" data-i18n-title="button.pause"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="4" width="4" height="16" rx="1"/><rect x="14" y="4" width="4" height="16" rx="1"/></svg></button><button class="iconButton" onclick="sendCmd()" id="sendBtn" title="发送" data-i18n-title="button.send"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M2 21l21-9L2 3v7l15 2-15 2v7z"/></svg></button><input id="cmd">' in source
    assert 'placeholder="PING / STATUS / AUTH:mus4-debug / 0:0"' not in source
    assert "input{flex:0 1 180px;min-width:120px;max-width:220px}" in source
    assert "p.innerHTML=logPaused?ICON_PLAY:ICON_PAUSE" in source
    assert '>暂停日志</button>' not in source
    assert "'继续日志'" not in source
    assert "'暂停日志'" not in source
    assert '<button>OTA Upload</button>' not in source
    assert '<button onclick="quick(\'PING\')">PING</button>' not in source
    assert '<button onclick="quick(\'STATUS\')">STATUS</button>' not in source
    assert '<button onclick="quick(\'AUTH:mus4-debug\')">AUTH</button>' not in source
    assert '<button onclick="quick(\'ENABLE_OTA\')">ENABLE_OTA</button>' not in source
    assert '<button onclick="quick(\'OTA_STATUS\')">OTA_STATUS</button>' not in source
    assert '<div class="muted" style="margin:8px 0">开发模式会持久化；Web Console 免 AUTH，但仍保留 Park Locked 安全限制。OTA 传输期间会默认 Park Locked。</div>' not in source
    assert ".log{height:calc(5 * 1.35em + 16px);" in source
    assert ".log{height:280px;" not in source
    assert '<span class="version" id="versionLabel">--</span>' in source
    assert "versionLabel.textContent" in source
    assert source.index('<a class="ghLink"') < source.index('id="versionLabel"') < source.index('id="muteToggle"')
    assert '<div id="log" class="log"></div>' in source
    assert 'id="logMeta"' not in source
    assert "logMeta" not in source
    assert "log ready" not in source
    assert "logMeta.textContent='seq='+lastLogSeq+' dropped='+j.dropped" not in source


def test_web_console_network_ip_click_copies_with_non_blocking_toast():
    source = firmware_source_text()

    assert 'id="networkValue" onclick="copyNetworkIp()"' in source
    assert 'title="点击复制 IP"' not in source
    assert 'id="toast" class="toast"' in source
    assert ".copyValue{cursor:pointer;position:relative}" in source
    assert ".copyValue:hover:after{content:'点击复制 IP';position:absolute;left:72px;top:-26px;background:var(--card);border:1px solid var(--popBorder);border-radius:8px;padding:4px 8px;color:var(--popInk);font-size:12px;font-weight:600;white-space:nowrap;pointer-events:none;z-index:4}" in source
    assert ".gear{position:absolute;right:10px;top:32px;width:30px;height:30px;min-width:0;padding:0;border-radius:50%;font-size:16px;line-height:1;z-index:6}" in source
    assert "text-decoration:underline" not in source
    assert "text-decoration-style:dotted" not in source
    assert "text-underline-offset" not in source
    assert ".toast.show" in source
    assert "toastTimer=0" in source
    assert "networkCopyIp" in source
    assert "function showToast" in source
    assert "async function copyNetworkIp()" in source
    assert "navigator.clipboard.writeText" in source
    assert "document.execCommand('copy')" in source
    assert "复制失败，请手动选择 IP" in source
    assert "alert('已复制" not in source


def test_web_console_groups_rc_and_status_into_collapsible_sections():
    source = firmware_source_text()

    state_panel = '<section class="panel wide">'
    chart_panel = '<section class="panel" id="chartPanel">'
    serial_panel = '<section class="panel" id="serialPanel">'
    diagnostics_panel = '<section class="panel wide" id="diagnosticsPanel">'

    assert 'id="rcFold" class="fold"' in source
    assert 'id="statusFold" class="fold"' in source
    assert '<span class="foldIcon">▸</span><span data-i18n="panel.rcChannels">RC Channels</span>' in source
    assert '<span class="foldIcon">▸</span><span data-i18n="panel.statusDetails">STATUS Details</span>' in source
    assert 'aria-expanded="false"><span class="foldIcon">▸</span><span data-i18n="panel.rcChannels">RC Channels</span>' in source
    assert 'id="servoDutyValue"' in source
    assert 'id="escDutyValue"' in source
    assert '.fold:not(.open) .foldBody{display:none}' in source
    assert diagnostics_panel in source
    assert source.index(state_panel) < source.index(chart_panel)
    assert source.index(chart_panel) < source.index(serial_panel)
    assert source.index(serial_panel) < source.index(diagnostics_panel)
    assert source.index(diagnostics_panel) < source.index('id="rcFold" class="fold"')
    assert source.index('id="rcFold" class="fold"') < source.index('id="statusFold" class="fold"')
    assert '@media(min-width:900px){.grid{grid-template-columns:minmax(0,2fr) minmax(0,1fr)}.wide{grid-column:1/-1}#diagnosticsPanel{grid-column:1/-1}}' in source
    assert "function toggleFold(id)" in source
    assert "function renderStatus(t)" in source
    assert "function parseStatusPairs(t)" in source
    assert "statusBox.textContent=t;updateNetworkCard" not in source


def test_web_console_settings_view_shows_rc_channels_panel():
    """Issue #234（v1.8.41）：?settings=1 / ?wifi=1 内嵌视图选择性显示 .grid，
    只露出 Diagnostics 面板里的 #rcFold（RC Channels 校准面板，含中点 Set 与
    油门 Min/Max 滑块），供 DD Car Connector 内嵌同屏调整 RC 校准。
    v1.8.52 起：rcFold 折叠头在该作用域压平为静态标题（常开不可折叠），
    且 wifi=1 时配网板块（AP+STA）上移到 settingsView 之前成为最顶部板块。
    v1.8.64 起：settings 模式初始化时把整个 #diagnosticsPanel（该作用域只露出 rcFold）
    insertBefore 到 #settingsView 之前——RC Channels 成为内嵌设置视图第一个板块
    （?embedded=1&settings=1 最终顺序：RC Channels → 漂移 → Judge）；同步段执行，
    preinit 隐藏期内完成不重排闪烁，带空引用保护；settings+wifi 视图顺序不苛求。"""
    source = firmware_source_text()

    assert 'body.settings .grid,body.wifi .grid{display:block}' in source
    assert 'body.settings .grid>section.panel,body.wifi .grid>section.panel{display:none}' in source
    # 基础规则 #serialPanel{display:flex}（ID 特异性）会穿透 .grid>section.panel 的整藏，需单独按 ID 藏
    assert 'body.settings #serialPanel,body.wifi #serialPanel{display:none}' in source
    assert 'body.settings #diagnosticsPanel,body.wifi #diagnosticsPanel{display:block}' in source
    assert 'body.settings #diagnosticsPanel>div,body.wifi #diagnosticsPanel>div{display:none}' in source
    assert 'body.settings #diagnosticsPanel #rcFold,body.wifi #diagnosticsPanel #rcFold{display:block}' in source
    # 旧的整藏规则已移除（与 display:block 冲突，同特异性后者胜出会导致 grid 仍被藏）
    assert 'body.settings .grid{display:none}' not in source
    assert 'body.wifi .grid{display:none}' not in source
    # v1.8.52：settings/wifi 内嵌视图里 RC Channels 折叠头压平为静态标题——初始化强制展开且不可折叠
    # （旧 toggleFold('rcFold') 初始化调用已移除；toggleFold 函数本身保留，车端独立 DC 页不受影响）
    assert "if(location.search.indexOf('settings=1')>=0||location.search.indexOf('wifi=1')>=0)toggleFold('rcFold');" not in source
    assert "rcFold.classList.add('open')" in source
    assert "rcFold.querySelector('.foldHead')" in source
    assert "rcHead.removeAttribute('onclick')" in source
    assert "rcHead.setAttribute('aria-expanded','true')" in source
    # 压平 CSS（body.settings/body.wifi 作用域限定）：透明背景/无边框/无 hover/cursor:default/pointer-events:none、
    # 隐藏 ▸ 箭头（Apple UI 改造：titleHint/hintSpan 悬停小字已全部删除，原 pointer-events 恢复规则随之移除）
    assert 'body.settings #rcFold .foldHead,body.wifi #rcFold .foldHead{background:transparent;border:none;cursor:default;pointer-events:none}' in source
    assert 'body.settings #rcFold .foldHead:hover,body.wifi #rcFold .foldHead:hover{background:transparent}' in source
    assert 'titleHint' not in source
    assert 'body.settings #rcFold .foldIcon,body.wifi #rcFold .foldIcon{display:none}' in source
    # settingsView（车辆设置标题 + 调校行）移到 .grid 之前，内嵌视图里排在 RC Channels 面板前
    assert source.index('<div id="settingsView" class="settingsView">') < source.index('<div class="grid">')
    # v1.8.52：wifi=1 初始化时把配网两板块 insertBefore 到 settingsView 之前（先 AP 后 STA，
    # 最终顺序 AP、STA、settingsView），配网成为内嵌视图最顶部板块；带空引用保护
    assert "const settingsView=document.getElementById('settingsView');const wifiAp=document.getElementById('wifiApModal');const wifiSta=document.getElementById('wifiStaModal');" in source
    assert "if(settingsView&&wifiAp&&wifiSta){settingsView.parentNode.insertBefore(wifiAp,settingsView);settingsView.parentNode.insertBefore(wifiSta,settingsView);}" in source
    # v1.8.64：settings=1 初始化时把整个 #diagnosticsPanel insertBefore 到 #settingsView 之前
    # （RC Channels 置顶为第一板块；wifi 分支先执行，故 settings+wifi 视图顺序为 AP、STA、RC、设置）；
    # 带空引用保护（settingsView/diagPanel/parentNode），且在 rcFold 压平块之前的同一同步段执行
    rc_first = "if(location.search.indexOf('settings=1')>=0){const settingsView=document.getElementById('settingsView');const diagPanel=document.getElementById('diagnosticsPanel');if(settingsView&&diagPanel&&settingsView.parentNode){settingsView.parentNode.insertBefore(diagPanel,settingsView);}}"
    assert rc_first in source
    assert source.index(rc_first) > source.index("if(settingsView&&wifiAp&&wifiSta){settingsView.parentNode.insertBefore(wifiAp,settingsView)")
    assert source.index(rc_first) < source.index("rcFold.classList.add('open')")
    # v1.8.45：融合单卡去掉 STA 卡上边框（浅色主题 .dialog 边框色 #d99a17 会在 AP/STA 之间形成一条黄杠）
    # v1.10.6：融合卡圆角随弹窗统一 14→18
    assert 'body.wifi #wifiApModal .dialog{margin:0;border-bottom:none;border-radius:18px 18px 0 0;padding-bottom:8px;box-shadow:none}' in source
    assert 'body.wifi #wifiStaModal .dialog{margin:0 0 14px;border-top:none;border-radius:0 0 18px 18px;padding-top:4px}' in source


def test_web_console_embedded_main_view_hides_settings_panels():
    """Issue #234 后续（v1.8.44）：DD 内嵌主视图（?embedded=1 且无 settings/wifi 参数）
    隐藏设置类板块/入口——RC Channels 校准面板（#rcFold）、手柄校准/漂移设置按钮行
    （#diagSettingsRow）、Network 卡 ⚙ 配网入口（#networkGear）、Drift 卡 Tune 链接
    （#driftTuneLink）——这些已全部移至 DD Car Connector 的车辆设置。
    规则必须带 :not(.settings):not(.wifi) 守卫，避免误伤 DD Car Connector 的
    settings/wifi 内嵌视图（其 URL 同样带 embedded=1）；车端独立 DC 页面（无参数）不受影响。"""
    source = firmware_source_text()

    guard = 'body.embedded:not(.settings):not(.wifi)'
    assert f'{guard} #rcFold{{display:none}}' in source
    assert f'{guard} #diagSettingsRow{{display:none}}' in source
    assert f'{guard} #networkGear{{display:none}}' in source
    assert f'{guard} #driftTuneLink{{display:none}}' in source
    # 按钮行加了 id 供 CSS 定点隐藏（原本是无 id 的裸 div）
    assert '<div id="diagSettingsRow" style="margin:10px 0">' in source
    # 守卫必须存在：不允许出现不带 :not 的裸 body.embedded 隐藏规则（会误伤 settings/wifi 内嵌视图里的 rcFold）
    assert 'body.embedded #rcFold{display:none}' not in source
    assert 'body.embedded #diagSettingsRow{display:none}' not in source
    assert 'body.embedded #networkGear{display:none}' not in source
    assert 'body.embedded #driftTuneLink{display:none}' not in source


def test_web_console_settings_view_embeds_tune_sections():
    """Issue #234 后续（v1.8.47/v1.8.48）：CC 车辆设置内嵌视图（?embedded=1&settings=1&wifi=1，
    即 body.embedded.settings 作用域）默认展开漂移设置与 Judge 设置——两个跳转按钮
    改为同页内嵌子 iframe 板块（/drift?embedded=1、/judge?embedded=1）；v1.8.48 起「车辆设置」
    标题与「调校」行（含跳转按钮与手柄校准按钮）在该作用域整行隐藏，手柄校准移至 DD CC 页
    顶栏经 postMessage(dd-open-joystick-cal) 打开弹窗；车端独立 DC 页面与独立设置视图不受
    影响；/drift、/judge 子页支持 embedded=1 时隐藏自身头部。"""
    source = firmware_source_text()

    # 主页：内嵌板块 HTML（默认 display:none，仅 body.embedded.settings 显示）；
    # v1.8.50 起 iframe 改 data-src 懒加载（仅嵌入设置视图才赋值 src），其余视图不加载子页；
    # v1.8.51 起去掉「漂移设置/Judge 设置」h3 分类标题与 .embedTuneSection 包装——两个 iframe 直接相接融合为一页
    assert '<div class="embedTuneSections"><iframe class="embedTuneFrame driftFrame" data-src="/drift?embedded=1"' in source
    assert '<iframe class="embedTuneFrame judgeFrame" data-src="/judge?embedded=1"' in source
    assert 'class="embedTuneFrame driftFrame" src=' not in source
    assert 'class="embedTuneFrame judgeFrame" src=' not in source
    assert 'class="embedTuneSection"' not in source
    assert '.embedTuneSection h3' not in source
    assert '.embedTuneSections{display:none}' in source
    assert 'body.embedded.settings .embedTuneSections{display:block}' in source
    assert '.embedTuneFrame{display:block;width:100%;border:0' in source
    # v1.8.50：子 iframe 按内容自动撑高（无内部滚动条），仅 embedded+settings 视图初始化
    assert 'function initEmbedTuneFrames()' in source
    assert 'new ResizeObserver(fit)' in source
    # v1.10.3：同一条件块内追加 initEmbedHeightReporter()（向 DD 父页面上报文档高度，整页滚动配套）
    assert "if(document.body.classList.contains('embedded')&&document.body.classList.contains('settings')){initEmbedTuneFrames();initEmbedHeightReporter();}" in source
    # v1.8.64：fit() 高度公式只量 body（scrollHeight/offsetHeight 取大）+ getComputedStyle 上下外边距，
    # 不再取 documentElement——其 scrollHeight 被 iframe 自身视口高度钳制（>=占位高 820/1000），
    # 内容较短时 iframe 底部留出大片空白（漂移子页实测多出 ~158px），是两 iframe 间过大间隙的根因
    assert "var h=Math.max(b.scrollHeight,b.offsetHeight)+mt+mb" in source
    assert "parseFloat(cs.marginTop)||0" in source
    assert "parseFloat(cs.marginBottom)||0" in source
    assert "doc.documentElement?doc.documentElement.scrollHeight:0" not in source
    # v1.10.3：initEmbedHeightReporter 本体——postMessage(dd-embed-height) 仅发到父窗口、
    # load/resize + ResizeObserver 覆盖懒加载子 iframe 撑高；独立打开车端页面不调用
    assert 'function initEmbedHeightReporter()' in source
    assert "window.parent.postMessage({type:'dd-embed-height',height:h},'*')" in source
    assert "new ResizeObserver(post).observe(document.body)" in source
    # 主页：两个跳转按钮保留 id（v1.8.47 引入）；v1.8.48 起整个「车辆设置」标题与「调校」行在
    # body.embedded.settings 作用域整行隐藏（含手柄校准按钮——已移至 DD CC 页顶栏）
    assert 'id="driftSettingsBtn"' in source
    assert 'id="judgeSettingsBtn"' in source
    assert 'body.embedded.settings #settingsView .setTitle{display:none}' in source
    assert 'body.embedded.settings #settingsView .setRow{display:none}' in source
    # v1.8.47 的跳转按钮定点隐藏规则已被 setRow 整行隐藏覆盖，不应再存在
    assert 'body.embedded.settings #driftSettingsBtn,body.embedded.settings #judgeSettingsBtn{display:none}' not in source
    # 主页：message 监听追加 dd-open-joystick-cal 分支（DD CC 页顶栏「手柄校准」按钮经 postMessage 打开弹窗）
    assert "else if(d.type==='dd-open-joystick-cal'){openJoystickCalModal()}" in source

    # /judge 页（JUDGE 段在 DRIFT 段之前）：头部 panel 加 id 并在 embedded 时隐藏；init 检测 embedded=1；
    # v1.8.51：embedded 时撑满 iframe 宽度（去 760px 限宽），隐藏显示类区域（得分 hero、gyroZ 曲线），只留设置表单
    judge = source[source.index('WIFI_WEB_JUDGE_HTML'):source.index('WIFI_WEB_DRIFT_HTML')]
    assert 'id="judgeHeadPanel"' in judge
    assert 'body.embedded #judgeHeadPanel{display:none}' in judge
    assert "if(location.search.indexOf('embedded=1')>=0)document.body.classList.add('embedded');syncJudgeConfigInputs();" in judge
    assert 'body.embedded{max-width:none;margin-top:0}' in judge
    # v1.8.64：embedded 下上边距清零（原 margin:16px auto 的 16px 顶边距在融合页形成大间隙）；
    # .panel 的 margin:12px 0 顶边距同样清零（embedded 下头部/hero/gyro 面板全隐藏后，
    # 「评分阈值调参」面板的 12px 顶边距成为唯一可见面板的上间隙来源）
    assert 'body.embedded .panel{margin-top:0}' in judge
    assert 'id="judgeHero"' in judge
    assert 'body.embedded #judgeHero{display:none}' in judge
    assert 'id="gyroChartPanel"' in judge
    assert 'body.embedded #gyroChartPanel{display:none}' in judge

    # /drift 页：embedded 时隐藏自身 headerRow（主页也有同名规则，必须切片到 DRIFT 段断言）；init 检测 embedded=1
    drift = source[source.index('WIFI_WEB_DRIFT_HTML'):]
    assert 'body.embedded .headerRow{display:none}' in drift
    assert "if(location.search.indexOf('embedded=1')>=0)document.body.classList.add('embedded');initLanguage();initTheme();loadDriftConfig();" in drift
    # v1.8.53：embedded 时隐藏漂移页顶部 Status 状态栏面板（CC 设置页只留设置表单，与 v1.8.51 judge 页
    # #judgeHero/#gyroChartPanel 同款做法；JS 仍更新其元素、隐藏不影响运行）；车端独立 /drift 页完整保留
    assert '<div class="panel" id="driftStatusPanel">' in drift
    assert 'body.embedded #driftStatusPanel{display:none}' in drift
    # v1.8.64：embedded 下 drift 页 body 上边距清零、下边距收紧为 10px（对齐板块间距）——
    # 与 judge 页 margin-top:0 配合，把「保存漂移配置」行到 Judge 首个板块的可见间隙压到 ~22px
    # v1.10.7：drift 页正文恢复全宽（撤下 v1.10.6 的 760px 限宽居中，用户反馈宽屏比例不对），embedded 规则同步撤掉 max-width:none
    assert 'body.embedded{margin-top:0;margin-bottom:10px}' in drift


def test_web_console_embedded_view_dd_native_styling():
    """v1.8.65：CC 内嵌设置视图 UI 对齐 DonkeyDrifter 原生风格——三切片各注入 #dd-embed-native
    样式块（body.embedded 作用域）：6 个板块小标题加粗+字距+前缀图标（mask+currentColor 跟随标题色），
    卡片圆角 8px、浅色白底细框；initEmbedTuneFrames 给子 iframe src 追加 &theme=<父页 data-theme>
    使漂移/Judge 子页跟随主视图显式主题。独立页（无 embedded 类）不受影响。"""
    source = firmware_source_text()

    # 三切片各注入一份 #dd-embed-native 样式块
    assert source.count('id="dd-embed-native"') == 3
    console = source[source.index('WIFI_WEB_CONSOLE_HTML'):source.index('WIFI_WEB_JUDGE_HTML')]
    judge = source[source.index('WIFI_WEB_JUDGE_HTML'):source.index('WIFI_WEB_DRIFT_HTML')]
    drift = source[source.index('WIFI_WEB_DRIFT_HTML'):]
    for seg, label in [(console, 'CONSOLE'), (judge, 'JUDGE'), (drift, 'DRIFT')]:
        assert 'id="dd-embed-native"' in seg, f'{label} 切片缺 #dd-embed-native 注入'

    # 6 个板块标题（data-i18n）加粗+字距+图标 ::before（mask + currentColor）
    titles = (
        'panel.rcChannels',
        'drift.steering.label',
        'drift.throttle.label',
        'judge.section.thresholds',
        'judge.section.scoring',
        'judge.dimLabel',
    )
    for key in titles:
        assert f'[data-i18n="{key}"]' in source, f'缺标题选择器 {key}'
    assert 'font-weight:600!important;letter-spacing:-0.02em!important;font-size:15px!important' in source
    # 深色 #e4e7eb / 浅色 #1a2330
    assert 'color:#e4e7eb' in source
    assert 'html[data-theme="light"]' in source and '#1a2330' in source
    # 图标 mask + currentColor
    assert '::before{content:"";display:inline-block;width:18px;height:18px' in source
    assert 'background:currentColor' in source
    assert '-webkit-mask:url("data:image/svg+xml,' in source

    # 卡片圆角 8px + 浅色白底细框
    assert 'body.embedded .panel,body.embedded .rcCell,body.embedded .summaryItem,body.embedded .field,body.embedded .card{border-radius:8px}' in source
    assert 'html[data-theme="light"] body.embedded .rcCell' in source
    assert '#ccd5df' in source

    # initEmbedTuneFrames：子 iframe src 追加 &theme=<父页 data-theme>
    assert "theme='+(document.documentElement.getAttribute('data-theme')||'dark')" in source


def test_web_console_preinit_reveal_no_first_paint_flash():
    """v1.8.60 引入 preinit 隐藏机制：三切片（CONSOLE/JUDGE/DRIFT）在 <body> 后插入微型同步脚本
    立即加 preinit/embedded（主页另有 settings/wifi）类 + 2s 兜底，CSS 前部加
    body.preinit{visibility:hidden}；尾部 init 原有类赋值与 wifi 弹窗逻辑保留（幂等保险）。
    v1.8.61 修复揭示时机：initLanguage() 改「同步先应用+揭示，后台再对齐服务器偏好」——
    同步段 readUrlLanguage→readStoredLanguage→detectBrowserLanguage 后立即 applyLanguage+remove('preinit')，
    揭示不再 await fetch('/api/language')（原实现对 ESP32 单线程拥塞敏感，CC iframe 场景会卡纯黑屏）。"""
    source = firmware_source_text()

    console = source[source.index('WIFI_WEB_CONSOLE_HTML'):source.index('WIFI_WEB_JUDGE_HTML')]
    judge = source[source.index('WIFI_WEB_JUDGE_HTML'):source.index('WIFI_WEB_DRIFT_HTML')]
    drift = source[source.index('WIFI_WEB_DRIFT_HTML'):source.index('WIFI_WEB_UPDATE_HTML')]
    update = source[source.index('WIFI_WEB_UPDATE_HTML'):]

    # 早期同步脚本紧贴 <body> 后（任何可见元素之前），加 preinit + embedded 类并带 2s 兜底与 try/catch
    early_common = ("<body>\n<script>try{var _q=location.search,_b=document.body;_b.classList.add('preinit');"
                    "if(_q.indexOf('embedded=1')>=0)_b.classList.add('embedded');")
    early_tail = ("setTimeout(function(){_b.classList.remove('preinit')},2000)}catch(e){"
                  "try{document.body.classList.remove('preinit')}catch(_e){}}</script>\n")
    for page in (console, judge, drift):
        assert early_common in page
        assert early_tail in page
    # 主页早期脚本另有 settings/wifi 类；drift/judge 无 settings/wifi 视图、早期脚本不得加这两类
    assert "if(_q.indexOf('settings=1')>=0)_b.classList.add('settings');" in console
    assert "if(_q.indexOf('wifi=1')>=0)_b.classList.add('wifi');" in console
    assert "_b.classList.add('settings')" not in judge
    assert "_b.classList.add('settings')" not in drift
    assert "_b.classList.add('wifi')" not in judge
    assert "_b.classList.add('wifi')" not in drift

    # preinit CSS 在各切片首个 <style> 块内（其 </style> 之前）
    for page in (console, judge, drift):
        css_at = page.index('body.preinit{visibility:hidden}')
        assert page.index('<style>') < css_at < page.index('</style>')

    # v1.8.61 同步段：URL 参数 > localStorage 缓存 > 浏览器检测，applyLanguage 后立即 reveal
    sync_head = ("async function initLanguage(){const urlLang=readUrlLanguage();let lang=urlLang;"
                 "if(!lang)lang=readStoredLanguage();if(!lang)lang=detectBrowserLanguage();")
    reveal = "applyLanguage(lang);if(document.body)document.body.classList.remove('preinit');"
    # v1.8.61 后台对齐段：仅无 URL ?lang= 时拉服务器偏好（保持原优先级），差异才 writeStored+re-apply，catch 吞掉
    bg_fetch = "if(!urlLang){fetch('/api/language',{cache:'no-store'})"
    bg_apply = "if(srv&&srv!==uiLang){writeStoredLanguage(srv);applyLanguage(srv)}"
    for page in (console, judge, drift):
        assert sync_head in page
        assert reveal in page
        assert bg_fetch in page
        assert bg_apply in page
        assert "else if(j.lang==='auto')srv=detectBrowserLanguage();" in page
        # 揭示不再依赖网络：三切片内 fetch-first 旧实现（await fetch 先于 reveal）已不存在
        assert "await fetch('/api/language'" not in page
        # 同一 initLanguage 内 reveal 先于后台 fetch（reveal 标记只此一处，切片内顺序即函数内顺序）
        assert page.index(reveal) < page.index(bg_fetch)

    # 尾部 init 原有类赋值保留（幂等保险）；主页 wifi 分支弹窗逻辑不动
    tail_judge = "if(location.search.indexOf('embedded=1')>=0)document.body.classList.add('embedded');syncJudgeConfigInputs();"
    tail_drift = "if(location.search.indexOf('embedded=1')>=0)document.body.classList.add('embedded');initLanguage();initTheme();loadDriftConfig();"
    assert tail_judge in judge
    assert tail_drift in drift
    assert "if(location.search.indexOf('settings=1')>=0)document.body.classList.add('settings');if(location.search.indexOf('wifi=1')>=0){document.body.classList.add('wifi');openWifiApModal();openWifiStaModal();" in console

    # UPDATE 页不在本次范围：不含 preinit，initLanguage 仍是旧 fetch-first 形态（无揭示需求）
    assert 'preinit' not in update
    assert "await fetch('/api/language'" in update


def test_web_console_status_parser_preserves_quoted_values_with_spaces():
    source = firmware_source_text()

    assert "t.trim().split(/\\s+/)" not in source
    assert "while(i<n&&t[i]!==q)" in source
    assert "parseStatusPairs(t).forEach" in source


def test_web_console_status_details_use_responsive_columns():
    source = firmware_source_text()

    assert ".statusTable{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));" in source
    assert "@media(max-width:900px){.statusTable{grid-template-columns:repeat(2,minmax(0,1fr))}}" in source
    assert "@media(max-width:560px){.statusTable{grid-template-columns:1fr}}" in source


def test_web_console_explains_auth_and_park_rejections():
    source = firmware_source_text()

    assert "function explainCommandError(text)" in source
    assert "'error.parkRequired':'当前操作需要 Park Locked。请将 CH3/Park 切到锁定状态后重试。'" in source
    assert "'error.authRequired':'当前操作需要授权。请先 AUTH，或开启 DEV MODE 后重试。'" in source
    assert "请先 AUTH，或开启 DEBUG MODE 后重试" not in source
    # v1.10.6：错误提示从原生 alert 改为非阻塞 toast（showToast(msg,false)）
    assert "showToast(msg,false)" in source
    assert "alert(msg)" not in source


def test_web_console_tub_recorder_is_browser_side_and_reuses_telemetry_points():
    source = firmware_source_text()

    assert "mus4.web_data_point.tub.v2" in source
    assert "tubRecording" in source
    assert "tubSamples" in source
    assert "function ts()" in source
    assert "function te()" in source
    assert "function td()" in source
    assert "function tp(p)" in source
    assert "function toggleTub()" in source
    assert "function updateTubMeta()" in source
    assert "handleDataPayload" in source
    assert "tp(latest)" in source
    assert "TUB_MAX_SAMPLES" in source
    assert "tubRecordBtn" in source
    assert "tubDownloadBtn" in source
    assert "LittleFS" not in source
    assert "SPIFFS" not in source


def test_web_console_sta_refresh_does_not_overwrite_open_modal_input():
    source = firmware_source_text()

    assert "function isWifiStaModalOpen()" in source
    assert "async function refreshWifiSta(forceFill=false)" in source
    assert "if(forceFill||(!isWifiStaModalOpen()&&document.activeElement!==staSsid))" in source
    assert "async function openWifiStaModal()" in source
    assert "await refreshWifiSta(true)" in source
    assert "wifiStaModal.classList.add('show')" in source


def test_web_console_sta_modal_defaults_host_provisioning_on():
    """v1.7.43：STA 配网弹窗默认开启"上位机配网"——绑定新 Wi-Fi 时默认
    同步把凭据发给 Linux 上位机，避免车辆换网后与上位机失联。"""

    source = firmware_source_text()

    assert "document.getElementById('hostWifiToggle').checked=true;onHostWifiToggle()" in source
    assert "document.getElementById('hostWifiToggle').checked=false" not in source
    # v1.7.46：按钮文案走 i18n
    assert "connectBtn.textContent=t('wifi.hostSendBtn')" in source
    assert "I18N.zh['wifi.hostSendBtn']='发送到上位机'" in source
    assert "I18N.en['wifi.hostSendBtn']='Send to host'" in source
    assert "connectBtn.onclick=saveHostWifi" in source


def test_web_console_host_wifi_status_bar_shows_host_report_state():
    """v1.8.58：「上位机配网」状态条不再永远停在「等待...」——

    STA 板块打开（onHostWifiToggle checked 分支）立即拉取 /api/host-wifi-status 并
    5s 慢轮询；接口新增 host_ip/host_ip_age_s 字段（上位机 HOSTIP| 周期上报），
    IDLE 分支按上报新鲜度显示「上位机在线 IP: x.x.x.x」或「等待上位机上报」。
    """

    server = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp").read_text(encoding="utf-8")
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")

    # 后端：/api/host-wifi-status 新增 host_ip / host_ip_age_s（age 算法与 /api/status 一致）
    assert 'json += ",\\"host_ip\\":";' in server
    assert "appendJsonString(json, hostReportedIp);" in server
    assert 'json += ",\\"host_ip_age_s\\":";' in server
    assert "json += String(hostReportedIpMs ? (millis() - hostReportedIpMs) / 1000UL : 0UL);" in server
    assert "json.reserve(224);" in server

    # 前端：打开 STA 板块（toggle checked 分支）立即拉取真实状态 + 5s 慢轮询
    assert "bar.style.display='block';pollHostWifiStatus();stopHostWifiPoll();hostWifiPollTimer=setInterval(pollHostWifiStatus,5000)" in assets
    # 关闭 STA 弹窗停止轮询（修补轮询泄漏）
    assert "function closeWifiStaModal(){closeWifiScanPopover();maskStaPassword();stopHostWifiPoll();wifiStaModal.classList.remove('show')}" in assets

    # IDLE 分支：host_ip 非空且上报不超过 60s 视为上位机在线，否则等待上位机上报
    assert "if(j.status==='IDLE'){if(j.host_ip&&j.host_ip_age_s<=60){setHostWifiLabel('wifi.hostStatus.hostOnline');ipEl.style.display='';ipEl.textContent='IP: '+j.host_ip}" in assets
    assert "else{setHostWifiLabel('wifi.hostStatus.waitingHost');ipEl.style.display='none'}errEl.style.display='none'}" in assets
    # connected/failed 分支保持现有自愈（拿到终态后停止轮询）
    # connected 分支：拿到终态后停止轮询并 toast（v1.8.63 在中间插入「完成」按钮改写，两者不再相邻，分开断言）
    assert "stopHostWifiPoll();const doneBtn=document.getElementById('staConnectBtn')" in assets
    assert "showToast(t('wifi.hostOkToast')+j.ip,true)" in assets

    # i18n：新增 hostOnline/waitingHost 中英键，旧 idle 键不再被引用、已删除
    assert "I18N.zh['wifi.hostStatus.hostOnline']='上位机在线'" in assets
    assert "I18N.en['wifi.hostStatus.hostOnline']='Host online'" in assets
    assert "I18N.zh['wifi.hostStatus.waitingHost']='等待上位机上报'" in assets
    assert "I18N.en['wifi.hostStatus.waitingHost']='Waiting for host report'" in assets
    # v1.9.3：状态条 label 改为 data-i18n（原硬编码中文在 en 模式残留）。
    # 原「不走 data-i18n」的理由是 applyLanguage() 会按 data-i18n 重写 textContent、把已显示的
    # 真实状态覆盖回占位文字（最长 5s 才自愈）。现在状态经 setHostWifiLabel() 记录词条键，
    # 且 refreshDynamicLabels()（applyLanguage 末尾调用）会立刻按记录键重渲染，窗口消失。
    assert 'id="hostWifiStatusLabel" style="color:var(--ink3)" data-i18n="wifi.hostStatus.waitingHost">等待上位机上报</b>' in assets
    assert "let hostWifiLabelKey='wifi.hostStatus.waitingHost'" in assets
    assert "function refreshDynamicLabels(){setHostWifiLabel(hostWifiLabelKey);" in assets
    assert "setHostWifiLabel('wifi.hostStatus.hostOnline')" in assets
    assert "setHostWifiLabel('wifi.hostStatus.waitingHost')" in assets
    assert "lbl.textContent={connecting:t('wifi.hostStatus.connecting')" not in assets
    assert "wifi.hostStatus.idle" not in assets


def test_web_console_host_wifi_done_button_and_plaintext_password():
    """v1.8.63：①上位机配网成功后「发送到上位机」变为「完成」（点击关闭弹窗）；
    ②密码框为掩码占位（用户未改动）时，saveHostWifi 先拉取真实明文再组 WIFI| 帧，
    修复上位机收到字面量 '********' 导致 nmcli 配网失败。"""

    source = firmware_source_text()

    # ① 成功后按钮改「完成」：connected 分支改写文案与 onclick
    assert "I18N.zh['wifi.hostDoneBtn']='完成'" in source
    assert "I18N.en['wifi.hostDoneBtn']='Done'" in source
    assert "doneBtn.textContent=t('wifi.hostDoneBtn')" in source
    assert "doneBtn.onclick=closeWifiStaModal" in source
    # 「完成」态在用户改配另一网络时复位：辅助函数 + 历史回填/扫描选择/密码输入三处调用
    assert "function resetStaConnectBtn()" in source
    assert "b.textContent=t('wifi.hostSendBtn');b.onclick=saveHostWifi" in source
    assert "staPasswordDirty=true;updateStaPasswordEye();resetStaConnectBtn();staConnectBtn.focus()" in source
    assert "closeWifiScanPopover();resetStaConnectBtn();staPassword.focus()" in source
    assert "staSavedPasswordKnown=false;resetStaConnectBtn()});" in source

    # ② 掩码占位 -> 明文：saveHostWifi 内的两路拉取与失败中止
    save_body = re.search(
        r"async function saveHostWifi\(\)\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    )
    assert save_body, "saveHostWifi() 定义缺失"
    body = save_body.group("body")
    assert "if(!staPasswordDirty&&staPasswordPlaceholder)" in body
    assert "fetch('/api/wifi-sta/password?ssid='+encodeURIComponent(ssid))" in body
    assert "p=await fetchSavedStaPassword();if(p===null)return" in body
    # 组帧仍在拉取之后（pwd 为 let、发送前已被明文覆盖）
    assert "let pwd=staPassword.value" in body
    assert body.index("let pwd=staPassword.value") < body.index("if(!staPasswordDirty&&staPasswordPlaceholder)") < body.index("const cmd='WIFI|'")


def test_web_console_sta_settings_support_scan_and_password_visibility():
    source = firmware_source_text()

    assert 'id="staNotice"' in source
    assert "注意只能连接2.4G WiFi" in source
    assert "Wi-Fi 列表" in source
    # v1.7.46：STA 结果提示走 i18n（t() 拼接）
    assert "staNotice.textContent=t('wifi.staConnected')+'\\n'+t('wifi.handoffLanIp')+j.sta_ip+'\\n'+t('wifi.handoffUrl')+'http://'+j.sta_ip+'/'" in source
    assert "staNotice.textContent=t('wifi.connectFailed')" in source
    assert ">连接</button>" in source
    assert ">保存并连接</button>" not in source
    assert "保存前请先 AUTH；密码不会回显，凭据会保存到设备 NVS。" not in source
    assert 'id="staSsidSearchBtn"' in source
    assert 'id="wifiScanPopover"' in source
    assert 'id="wifiScanList"' in source
    assert "function openWifiScanPopover" in source
    assert "function closeWifiScanPopover" in source
    assert "async function refreshWifiScan" in source
    assert "function selectWifiSsid" in source
    assert "setInterval(refreshWifiScan,1000)" in source
    assert "fetch('/api/wifi-sta/scan')" in source
    select_body = re.search(
        r"function selectWifiSsid\(ssid,channel\)\{(?P<body>.*?)\}\n",
        source,
        re.DOTALL,
    ).group("body")
    assert "staSsid.value=ssid" in select_body
    assert "staPassword.value=''" in select_body
    assert "staPasswordPlaceholder=false" in select_body
    assert "staPasswordDirty=false" in select_body
    assert "staPasswordVisible=false" in select_body
    assert "staSavedPassword=''" in select_body
    assert "staSavedPasswordKnown=false" in select_body
    assert "updateStaPasswordEye()" in select_body
    assert '<label for="staSsid">SSID</label>' in source
    assert '<label for="staPassword" data-i18n="wifi.passwordLabel">密码</label>' in source
    # v1.8.59：抑制苹果「存储密码？」弹窗——SSID 框不当登录用户名识别（autocomplete=off），
    # 密码框声明 new-password（非登录凭据）并加主流密码管理器忽略属性
    assert '<input id="staSsid" placeholder="STA SSID" data-i18n-placeholder="wifi.staPlaceholder" autocomplete="off" autocapitalize="none" spellcheck="false">' in source
    assert '<input id="staPassword" type="password" placeholder="Wi-Fi 密码，留空表示开放网络" data-i18n-placeholder="wifi.passwordPlaceholder" autocomplete="new-password" data-1p-ignore="true" data-lpignore="true" data-form-type="other">' in source
    assert 'id="staPasswordEye"' in source
    assert 'onclick="toggleStaPasswordVisibility()"' in source
    assert "onmousedown=\"showStaPassword()\"" not in source
    assert "onmouseup=\"hideStaPassword()\"" not in source
    assert "ontouchstart=\"showStaPassword()\"" not in source
    assert "ontouchend=\"hideStaPassword()\"" not in source
    assert "staPasswordPlaceholder" in source
    assert "staPasswordDirty" in source
    assert "staPasswordVisible" in source
    assert "staSavedPassword" in source
    assert "staSavedPasswordKnown" in source
    assert "staPassword.value='*'.repeat(Number(j.password_len||0))" in source
    assert "keep_password" in source
    assert "function toggleStaPasswordVisibility" in source
    assert "async function fetchSavedStaPassword" in source
    assert "function maskStaPassword" in source
    assert "function updateStaPasswordEye" in source
    # v1.10.6：眼睛 emoji（👁/🙈）改 lucide 风格描边 SVG 图标（innerHTML 渲染）
    assert "staPasswordEye.innerHTML=staPasswordVisible?ICON_EYE_OFF:ICON_EYE" in source
    assert "const ICON_EYE=" in source
    assert "const ICON_EYE_OFF=" in source
    assert "fetch('/api/wifi-sta/password')" in source
    assert "staPassword.type='text'" in source
    assert "staPassword.type='password'" in source


def test_web_console_sta_password_endpoint_is_protected_and_public_state_has_no_secret():
    source = firmware_source_text()

    assert "static void handleWifiWebStaPassword()" in source
    assert 'wifiWebServer.on("/api/wifi-sta/password", HTTP_GET, handleWifiWebStaPassword)' in source
    assert "if (!ws.consoleAuthenticated && !ws.devModeEnabled && !isWirelessConsoleAuthDisabled())" in source
    assert "\\\"password_len\\\":" in source
    assert "appendJsonString(response, ws.staPassword)" in source

    # v1.8.57：?ssid= 分支返回历史条目密码（同鉴权），未命中返回 404，不向前端列表暴露明文
    password_body = re.search(
        r"static void handleWifiWebStaPassword\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert 'wifiWebServer.arg("ssid")' in password_body
    assert "findWifiStaHistoryEntry(historySsid, historyPassword)" in password_body
    assert '\\"error\\":\\"not_found\\"' in password_body
    assert "appendJsonString(historyResponse, historyPassword.c_str())" in password_body

    public_body = re.search(
        r"static String wifiStaJson\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "password_len" in public_body
    assert "appendJsonString(response, wifiStaPassword)" not in public_body
    assert "\"password\":" not in public_body


def test_web_console_sta_scan_api_uses_async_wifi_scan():
    source = firmware_source_text()

    assert "static void handleWifiWebStaScan()" in source
    assert 'wifiWebServer.on("/api/wifi-sta/scan", HTTP_GET, handleWifiWebStaScan)' in source
    assert "WiFi.scanNetworks(true" in source
    assert "WiFi.scanComplete()" in source
    assert "WiFi.scanDelete()" in source
    assert "WiFi.RSSI" in source
    assert "WiFi.channel" in source
    assert "\\\"rssi\\\":" in source
    assert "\\\"channel\\\":" in source


def test_web_console_closes_ap_after_sta_grace():
    """STA 进入 WL_CONNECTED 后等待 grace，由 updateWifiSta 调用 stopWifiApForStaOnly()
    停用 SoftAP；底层保持 WIFI_AP_STA 不变，避免 AP↔AP_STA 切换重置接口、踢掉客户端。"""

    source = firmware_source_text()
    wifi_types = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "WifiConsoleTypes.h").read_text(encoding="utf-8")

    assert "WIFI_STA_GRACE_UP_MS = 1000" in wifi_types
    assert "WIFI_STA_GRACE_DOWN_MS = 1000" in wifi_types
    assert "WIFI_STA_IP_DISPLAY_MS = 60000" in wifi_types

    stop_body = re.search(
        r"static void stopWifiApForStaOnly\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "WiFi.softAPdisconnect(true)" in stop_body
    # Pre-existing: stopWifiApForStaOnly() switches to WIFI_STA to fully shut down SoftAP.
    assert "WiFi.mode(WIFI_STA)" in stop_body
    assert "wifiWebServer.close()" in stop_body
    assert "wifiWebServer.begin()" in stop_body
    assert "wifiInApOnlyMode = false" in stop_body
    assert "wifiCaptiveDnsServer.stop()" in stop_body
    assert "AP stopped after STA connected" in stop_body

    update_sta_body = re.search(
        r"(?:static )?void updateWifiSta\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    connected_branch = update_sta_body.split("if (status == WL_CONNECTED)", 1)[1].split("if (wifiStaConnected)", 1)[0]
    assert "wifiStaUpGraceDeadlineMs = millis() + WIFI_STA_IP_DISPLAY_MS" in connected_branch
    assert "showStaIpInApName()" in connected_branch
    assert "stopWifiApForStaOnly()" in connected_branch
    assert "finishWifiStaHandoff()" in connected_branch
    # 不应该在连接成功分支里再次调度 AP 重启——AP 即将被关闭，没有重启意义。
    assert "scheduleWifiApRestart" not in connected_branch

    restart_body = re.search(
        r"(?:static )?bool restartWifiAp\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "wifiCaptiveDnsServer.stop()" in restart_body
    assert "WiFi.softAPdisconnect(true)" in restart_body


def test_web_console_keeps_ap_available_when_wifi_sta_connection_fails():
    source = firmware_source_text()

    failure_body = re.search(
        r"(?:static )?void setWifiStaLastError\(const char\* code, const char\* message, bool timedOut\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "wifiApStopPending" not in source
    assert "保留本轮连接的首个失败原因" in failure_body
    assert "if (ws().staLastError[0] != 0) return" in failure_body
    assert "ws().staConnecting = false" in failure_body
    assert "ws().staConnected = false" in failure_body


def test_web_console_redirects_to_sta_ip_after_successful_wifi_sta_connection():
    source = firmware_source_text()

    assert "async function probeStaConsoleUrl(url)" in source
    assert "async function redirectToStaConsole(ip)" in source
    assert "mode:'no-cors'" in source
    assert "cache:'no-store'" in source
    assert "await new Promise(resolve=>setTimeout(resolve,2000))" not in source
    assert "await new Promise(resolve=>setTimeout(resolve,300))" not in source
    assert "setTimeout(()=>{location.href=url},100)" not in source
    assert "redirectToStaConsole(j.sta_ip)" not in source
    assert "j.sta_ip&&j.sta_ip!=='0.0.0.0'" in source
    assert "const url='http://'+ip+'/'" in source
    # v1.7.46：跳转提示走 i18n
    assert "staNotice.textContent=t('wifi.staConnectedIp')+ip+t('wifi.staSwitchAndOpen')+url" in source
    assert "I18N.zh['wifi.staConnectedIp']='STA 已连接，IP：'" in source
    assert "I18N.zh['wifi.staSwitchAndOpen']='，请切换到该 Wi-Fi 后打开 '" in source


def test_web_console_sta_save_defers_wifi_reconnect_until_after_http_response():
    source = firmware_source_text()

    save_body = re.search(
        r"(?:static )?bool saveWifiStaPreference\(const String& ssid, const String& password\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    handler_body = re.search(
        r"static void handleWifiWebStaSet\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")

    assert "applyWifiStaCredentials" not in save_body
    assert "scheduleWifiStaApply()" in handler_body
    assert handler_body.index("wifiWebSendGuardedString(200") < handler_body.index("scheduleWifiStaApply()")
    assert "wifiStaApplyPending" in source
    assert "WIFI_STA_APPLY_DELAY_MS" in source



def test_ap_sta_configuration_keeps_ap_open_long_enough_to_show_ip():
    source = firmware_source_text()
    runtime_header = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "RuntimeState.h").read_text(encoding="utf-8")
    wifi_types = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "WifiConsoleTypes.h").read_text(encoding="utf-8")

    assert "bool staApplyFromAp = false" in runtime_header
    assert "bool& wifiStaApplyFromAp = wifiRuntime.staApplyFromAp" in source
    assert "WIFI_STA_IP_DISPLAY_MS = 60000" in wifi_types

    handler_body = re.search(
        r"static void handleWifiWebStaSet\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    connected_branch = re.search(
        r"if \(status == WL_CONNECTED\) \{(?P<body>.*?)if \(wifiStaUpGraceDeadlineMs != 0",
        source,
        re.DOTALL,
    ).group("body")
    stop_body = re.search(
        r"static void stopWifiApForStaOnly\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    restore_body = re.search(
        r"static void restoreApAfterStaLost\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")

    assert "wifiStaApplyFromAp = sourceArg == \"ap\"" not in handler_body
    request_source_body = re.search(
        r"static bool isWifiWebRequestFromAp\(const String& sourceArg\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "sourceArg == \"ap\"" in request_source_body
    assert "WiFi.softAPIP()" in request_source_body
    assert "IPAddress(0, 0, 0, 0)" in request_source_body
    assert "WiFi.softAPgetStationNum() > 0" in request_source_body
    assert "!ws.staConnected" in request_source_body
    assert "bool requestFromAp = isWifiWebRequestFromAp(sourceArg)" in handler_body
    assert "wifiStaApplyFromAp = requestFromAp" in handler_body
    assert "function wifiStaSaveSource()" in source
    assert "body.set('source',wifiStaSaveSource())" in source
    assert "location.hostname==='192.168.4.1'?'ap':'sta'" not in source
    assert "wifiStaUpGraceDeadlineMs = millis() + WIFI_STA_IP_DISPLAY_MS" in connected_branch
    assert "showStaIpInApName()" in connected_branch
    assert "wifiStaApplyFromAp = false" in stop_body
    assert "wifiStaApplyFromAp = false" in restore_body


def test_sta_ip_is_encoded_into_ap_name_for_ten_seconds():
    source = firmware_source_text()
    wifi_types = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "WifiConsoleTypes.h").read_text(encoding="utf-8")

    assert "WIFI_STA_IP_DISPLAY_MS = 60000" in wifi_types
    assert "WIFI_STA_IP_AP_PREFIX = \"MUS4-\"" in wifi_types
    assert "WIFI_STA_AP_CONFIG_SUCCESS_GRACE_MS" not in wifi_types

    show_body = re.search(
        r"static void showStaIpInApName\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "WiFi.localIP().toString()" in show_body
    assert "String(WIFI_STA_IP_AP_PREFIX)" in show_body
    assert "WiFi.channel()" in show_body
    assert "startWifiApServices(" in show_body

    # getActiveWifiApSsid 在显示窗口返回带 IP 名（override），关闭后恢复基础名
    active_body = re.search(
        r"String getActiveWifiApSsid\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "g_staIpApSsidOverride" in active_body

    stop_body = re.search(
        r"static void stopWifiApForStaOnly\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    restore_body = re.search(
        r"static void restoreApAfterStaLost\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    # 定长 char 缓冲后清空方式为置首字节 NUL（防跨任务堆 String 撕裂）
    assert "g_staIpApSsidOverride[0] = '\\0';" in stop_body
    assert "g_staIpApSsidOverride[0] = '\\0';" in restore_body


def test_ap_sta_configuration_prealigns_softap_to_scan_channel_before_begin():
    source = firmware_source_text()
    runtime_header = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "RuntimeState.h").read_text(encoding="utf-8")
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")

    # 运行时一次性目标信道
    assert "uint8_t staTargetChannel = 0" in runtime_header
    assert "uint8_t& wifiStaTargetChannel = wifiRuntime.staTargetChannel" in sketch_source

    # 前端扫描结果携带 channel 并提交
    assert "let staSelectedChannel=0" in source
    assert "selectWifiSsid(n.ssid,n.channel" in source
    assert "function selectWifiSsid(ssid,channel)" in source
    assert "staSelectedChannel=Number(channel)||0" in source
    assert "body.set('channel',String(staSelectedChannel))" in source
    assert "staSelectedChannel=0" in source

    # 后端读取并仅在 AP 配网路径记录目标信道
    handler_body = re.search(
        r"static void handleWifiWebStaSet\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "wifiWebServer.arg(\"channel\")" in handler_body
    assert "wifiStaTargetChannel = (requestFromAp && targetChannel >= 1 && targetChannel <= 14)" in handler_body

    # SoftAP 启动支持指定 channel
    start_ap_body = re.search(
        r"bool startWifiApServices\(const char\* logPrefix, uint8_t channel\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "WIFI_CONSOLE_CHANNEL" in start_ap_body
    assert "WiFi.softAP(" in start_ap_body
    assert "apChannel" in start_ap_body

    # 预对齐函数在 WiFi.begin 之前
    apply_body = re.search(
        r"(?:static )?void applyWifiStaCredentials\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "prealignWifiApChannelForStaApply()" in apply_body
    assert apply_body.index("prealignWifiApChannelForStaApply()") < apply_body.index("WiFi.begin")

    prealign_body = re.search(
        r"static void prealignWifiApChannelForStaApply\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "wifiStaApplyFromAp" in prealign_body
    assert "wifiStaTargetChannel" in prealign_body
    assert "restartWifiApOnChannel" in prealign_body

    restart_channel_body = re.search(
        r"static bool restartWifiApOnChannel\(uint8_t channel\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "isValidWifiChannel(channel)" in restart_channel_body
    assert "startWifiApServices(\"AP channel prealigned for STA\", channel)" in restart_channel_body

    # 成功关闭 AP 与失败恢复 AP 路径清理目标信道
    stop_body = re.search(
        r"static void stopWifiApForStaOnly\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    restore_body = re.search(
        r"static void restoreApAfterStaLost\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "wifiStaTargetChannel = 0" in stop_body
    assert "wifiStaTargetChannel = 0" in restore_body


def test_web_console_sta_setup_guides_wifi_list_and_drops_mdns_probe():
    source = firmware_source_text()

    # mDNS 跨网探测与 CORS 已移除
    sta_get_body = re.search(
        r"static void handleWifiWebSta\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "Access-Control-Allow-Origin" not in sta_get_body
    assert "Access-Control-Allow-Private-Network" not in sta_get_body
    assert "staProbeMdnsUrl" not in source
    assert "mode:'cors'" not in source

    # 保存提示引导带外查看 Wi-Fi 列表里的 MUS4-<IP>
    save_body = re.search(
        r"async function saveWifiSta\(\)\{(?P<body>.*?)\}\n\s*async function clearWifiSta",
        source,
        re.DOTALL,
    ).group("body")
    # v1.7.46：引导文案走 i18n，Wi-Fi 列表/MUS4-<IP> 在字典值里
    assert "staNotice.textContent=t('wifi.staConnecting')" in save_body
    assert "I18N.zh['wifi.staConnecting']='设备正在连接 Wi-Fi。连上后请在电脑/手机的 Wi-Fi 列表中查看名为 MUS4-<设备IP> 的网络（约 60 秒后该 AP 自动关闭）'" in source


def test_boot_button_long_press_clears_sta_and_restores_ap_without_restart():
    source = firmware_source_text()
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")
    wifi_types = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "WifiConsoleTypes.h").read_text(encoding="utf-8")
    wifi_manager_header = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.h").read_text(encoding="utf-8")

    assert "WIFI_BOOT_RESET_PIN = 0" in wifi_types
    assert "WIFI_BOOT_RESET_HOLD_MS = 3000" in wifi_types
    assert "pinMode(WIFI_BOOT_RESET_PIN, INPUT_PULLUP)" in sketch_source
    assert "updateWifiBootResetButton()" in sketch_source
    assert "bool clearWifiStaAndRestoreAp()" in wifi_manager_header
    assert "void updateWifiBootResetButton()" in wifi_manager_header

    reset_body = re.search(
        r"void updateWifiBootResetButton\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    clear_body = re.search(
        r"bool clearWifiStaAndRestoreAp\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")

    assert "digitalRead(WIFI_BOOT_RESET_PIN)" in reset_body
    assert "WIFI_BOOT_RESET_HOLD_MS" in reset_body
    assert "bootWifiResetPressedAtMs" in source
    assert "bootWifiResetTriggered" in source
    assert "clearWifiStaAndRestoreAp()" in reset_body
    assert "wifiOtaInProgress" in reset_body
    assert "ESP.restart()" not in reset_body
    assert "clearWifiStaPreference()" in clear_body
    assert "restoreApAfterStaLost()" in clear_body
    assert "STA cleared by BOOT long press" in clear_body


def test_web_console_sta_failure_uses_page_modal_and_waits_for_result():
    source = firmware_source_text()

    assert "id=\"wifiStaFailureModal\"" in source
    assert "function showWifiStaFailureModal" in source
    assert "function waitWifiStaConnectionResult" in source
    assert "last_error_message" in source
    assert "STA 连接失败" in source

    save_body = re.search(
        r"async function saveWifiSta\(\)\{(?P<body>.*?)\}\n\s*async function clearWifiSta",
        source,
        re.DOTALL,
    ).group("body")
    wait_body = re.search(
        r"async function waitWifiStaConnectionResult\(\)\{(?P<body>.*?)\}\nasync function saveWifiSta",
        source,
        re.DOTALL,
    ).group("body")
    assert "setTimeout(resolve,1000)" not in save_body
    assert "waitWifiStaConnectionResult()" in save_body
    assert "await refreshWifiSta(true);refreshStatus();await waitWifiStaConnectionResult()" in save_body
    assert "showCommandError(t)" not in save_body
    assert "await refreshStatus();cmd.value=''" in wait_body
    assert "staNotice.textContent=t('wifi.staConnected')+'\\n'+t('wifi.handoffLanIp')+j.sta_ip+'\\n'+t('wifi.handoffUrl')+'http://'+j.sta_ip+'/'" in wait_body
    assert "AP 可能已关闭，STA 可能已连接" not in wait_body
    assert "showWifiStaFailureModal({ssid:staSsid.value.trim(),last_error_message:'AP 可能已关闭" not in wait_body
    assert "Date.now()+17000" not in wait_body
    assert "Date.now()+22000" not in wait_body
    assert "Date.now()+60000" in wait_body
    assert "[sta-debug] poll null, retry" in wait_body
    save_prompt_body = re.search(
        r"async function saveWifiSta\(\)\{(?P<body>.*?)\}\n\s*async function clearWifiSta",
        source,
        re.DOTALL,
    ).group("body")
    # v1.7.46：引导文案走 i18n，Wi-Fi 列表/MUS4-<IP> 在字典值里
    assert "staNotice.textContent=t('wifi.staConnecting')" in save_prompt_body
    assert "Wi-Fi 列表中查看名为 MUS4-" in source
    assert wait_body.index("staNotice.textContent=t('wifi.staConnected')") < wait_body.index("await refreshStatus();cmd.value=''")


def test_wifi_mdns_lifecycle_follows_sta_connection():
    source = firmware_source_text()

    apply_body = re.search(
        r"(?:static )?void applyWifiStaCredentials\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    update_sta_body = re.search(
        r"(?:static )?void updateWifiSta\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    connected_branch = update_sta_body.split("if (status == WL_CONNECTED)", 1)[1].split("if (wifiStaConnected)", 1)[0]
    disconnected_branch = update_sta_body.split("if (wifiStaConnected)", 1)[1].split("if (!wifiStaConnecting)", 1)[0]

    assert "stopWifiMdnsIfNeeded()" in apply_body
    assert "startWifiMdnsIfNeeded()" in connected_branch
    # v1.7.18 起：mDNS 停止迁到 restoreApAfterStaLost()，disconnected_branch
    # 只武装 down grace；grace 通过后由 restore 函数统一停 mDNS。
    restore_body = re.search(
        r"static void restoreApAfterStaLost\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "stopWifiMdnsIfNeeded()" in restore_body
    assert "restoreApAfterStaLost()" in disconnected_branch
    assert "stopWifiApAfterStaConnected" not in source


def test_wifi_console_applies_sta_after_console_is_ready():
    source = firmware_source_text()

    setup_body = re.search(
        r"(?:static )?void setupWifiConsole\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    console_services_body = re.search(
        r"(?:static )?bool startWifiConsoleServices\(const char\* logPrefix\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "setupWifiWebConsole()" in setup_body
    assert setup_body.index("setupWifiWebConsole()") < setup_body.index("startWifiApServices(")
    assert console_services_body.index("wifiCaptiveDnsServer.start(53, \"*\", WiFi.softAPIP())") < console_services_body.index("wifiConsoleServer.begin()")
    assert console_services_body.index("wifiConsoleServer.begin()") < console_services_body.index("wifiWebServer.begin()")
    assert console_services_body.index("wifiWebServer.begin()") < console_services_body.index("wifiConsoleStarted = true")
    assert setup_body.index("startWifiApServices(") < setup_body.index("applyWifiStaCredentials()")


def test_wifi_softap_uses_explicit_ipv4_gateway_configuration():
    source = firmware_source_text()

    restart_body = re.search(
        r"(?:static )?bool restartWifiAp\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    setup_body = re.search(
        r"(?:static )?void setupWifiConsole\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")

    assert "bool configureWifiSoftApNetwork()" in source
    assert "IPAddress apIp(192, 168, 4, 1)" in source
    assert "IPAddress subnet(255, 255, 255, 0)" in source
    assert "WiFi.softAPConfig(apIp, apIp, subnet)" in source
    start_services_body = re.search(
        r"(?:static )?bool startWifiApServices\(const char\* logPrefix, uint8_t channel\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "configureWifiSoftApNetwork()" in start_services_body
    assert start_services_body.index("configureWifiSoftApNetwork()") < start_services_body.index("WiFi.softAP(")
    assert "startWifiApServices(\"AP restarted\")" in restart_body
    assert "startWifiApServices(\"AP started\"" in setup_body


def test_wifi_console_retry_skips_active_sta_attempt():
    """console 重试走完整 setupWifiConsole（含 WIFI_OFF + 阻塞扫描），
    STA 握手/凭据应用进行中不得打断——connecting/apply 均有超时兜底，
    此处跳过只会推迟重试，不会永久挂起。"""
    source = firmware_source_text()
    body = re.search(
        r"void updateWifiConsole\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "!wifiStaConnected && !wifiStaConnecting && !wifiStaApplyPending" in body


def test_sta_disconnect_restores_ap_after_grace():
    """STA 脱离 WL_CONNECTED 后等待 WIFI_STA_GRACE_DOWN_MS=1000ms，由 updateWifiSta
    调用 restoreApAfterStaLost() 确保 AP 兜底；底层保持 WIFI_AP_STA 不变，避免
    AP↔AP_STA 切换重置接口、踢掉客户端；grace 期间链路恢复则取消重启。"""

    source = firmware_source_text()

    restore_body = re.search(
        r"static void restoreApAfterStaLost\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    update_sta_body = re.search(
        r"(?:static )?void updateWifiSta\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    disconnected_branch = update_sta_body.split("if (wifiStaConnected)", 1)[1].split("if (!wifiStaConnecting)", 1)[0]

    assert "WiFi.mode(WIFI_AP_STA)" in restore_body
    assert "wifiInApOnlyMode = true" in restore_body
    assert "ensureWifiApAvailable()" in restore_body
    assert "esp_wifi_disconnect()" in restore_body
    # 链路恢复路径在 grace 内取消 down deadline
    connected_branch = update_sta_body.split("if (status == WL_CONNECTED)", 1)[1].split("if (wifiStaConnected)", 1)[0]
    assert "STA recovered within grace window" in connected_branch

    assert "wifiStaDownGraceDeadlineMs = millis() + WIFI_STA_GRACE_DOWN_MS" in disconnected_branch
    assert "restoreApAfterStaLost()" in disconnected_branch
    assert "STA link lost, arming down grace" in disconnected_branch

    start_services_body = re.search(
        r"(?:static )?bool startWifiApServices\(const char\* logPrefix, uint8_t channel\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    console_services_body = re.search(
        r"(?:static )?bool startWifiConsoleServices\(const char\* logPrefix\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "WiFi.softAP(" in start_services_body
    assert "wifiCaptiveDnsServer.start(53, \"*\", WiFi.softAPIP())" in console_services_body
    assert "wifiConsoleServer.begin()" in console_services_body
    assert "wifiConsoleServer.setNoDelay(true)" in console_services_body
    assert "wifiWebServer.begin()" in console_services_body
    assert "wifiConsoleStarted = true" in console_services_body


def test_update_wifi_sta_failure_paths_restore_ap():
    """STA 失败三条路径（no_ssid / auth_failed / timeout）以及 WIFI_STA_CLEAR
    路径都必须调 restoreApAfterStaLost() 恢复 AP 兜底；函数内保持 WIFI_AP_STA 不变，
    只启停接口，避免 AP↔AP_STA 切换重置 SoftAP、踢掉配置客户端。"""

    source = firmware_source_text()
    update_sta_body = re.search(
        r"(?:static )?void updateWifiSta\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")

    # 四条收敛路径都必须调 restoreApAfterStaLost()（注释里出现的也算字符串匹配；
    # 这里只保证 ≥4 次，分别由四个独立分支断言精确覆盖位置）。
    assert update_sta_body.count("restoreApAfterStaLost()") >= 4

    # WL_NO_SSID_AVAIL 路径
    no_ssid_block = update_sta_body.split("if (status == WL_NO_SSID_AVAIL)", 1)[1].split("if (status == WL_CONNECT_FAILED)", 1)[0]
    assert 'setWifiStaLastError("no_ssid"' in no_ssid_block
    assert "restoreApAfterStaLost()" in no_ssid_block
    assert no_ssid_block.index("setWifiStaLastError") < no_ssid_block.index("restoreApAfterStaLost")

    # WL_CONNECT_FAILED 路径
    auth_failed_block = update_sta_body.split("if (status == WL_CONNECT_FAILED)", 1)[1].split("if (!wifiStaTimedOut", 1)[0]
    assert 'setWifiStaLastError("auth_failed"' in auth_failed_block
    assert "restoreApAfterStaLost()" in auth_failed_block

    # 超时路径
    timeout_block = update_sta_body.split("if (!wifiStaTimedOut && millis() - wifiStaConnectStartMs", 1)[1]
    assert 'setWifiStaLastError("timeout"' in timeout_block
    assert "restoreApAfterStaLost()" in timeout_block

    # WIFI_STA_CLEAR / staConfigured=false 路径
    cleared_block = update_sta_body.split("if (!wifiStaConfigured)", 1)[1].split("wl_status_t status", 1)[0]
    assert "restoreApAfterStaLost()" in cleared_block
    assert "AP restored after STA cleared" in cleared_block

    # restoreApAfterStaLost() 内不应再写 lastError；错误码由调用方按场景写入。
    restore_body = re.search(
        r"static void restoreApAfterStaLost\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "setWifiStaLastError(" not in restore_body
    assert "esp_wifi_disconnect()" in restore_body
    assert "WiFi.mode(WIFI_AP_STA)" in restore_body
    assert "ensureWifiApAvailable()" in restore_body


def test_runtime_sta_disconnect_does_not_reset_soft_ap():
    source = firmware_source_text()

    disconnect_body = re.search(
        r"(?:static )?void disconnectWifiStaOnly\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    apply_body = re.search(
        r"(?:static )?void applyWifiStaCredentials\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    runtime_clear_body = re.search(
        r"(?:static )?void clearWifiStaRuntimeStateWithoutDisconnect\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    clear_body = re.search(
        r"(?:static )?bool clearWifiStaPreference\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    setup_body = re.search(
        r"(?:static )?void setupWifiConsole\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")

    assert "void disconnectWifiStaOnly()" in source
    assert "esp_wifi_disconnect()" in disconnect_body
    assert "disconnectWifiStaOnly()" in apply_body
    assert "clearWifiStaRuntimeStateWithoutDisconnect()" in clear_body
    assert "disconnectWifiStaOnly()" not in clear_body
    assert "esp_wifi_disconnect()" not in clear_body
    assert "WiFi.disconnect(" not in clear_body
    assert "WiFi.mode(" not in clear_body
    assert "WiFi.softAP(" not in clear_body
    assert "disconnectWifiStaOnly" not in runtime_clear_body
    assert "esp_wifi_disconnect" not in runtime_clear_body
    assert "WiFi.disconnect" not in runtime_clear_body
    assert "WiFi.mode" not in runtime_clear_body
    assert "ws().staConfigured = false" in runtime_clear_body
    assert "ws().staConnected = false" in runtime_clear_body
    assert "ws().staConnecting = false" in runtime_clear_body
    assert "ws().staApplyPending = false" in runtime_clear_body
    assert "clearWifiStaLastError()" in runtime_clear_body
    # v1.7.31：WiFi.disconnect(true, true) 被替换为 WiFi.mode(WIFI_OFF)，
    # 避免擦除 Wi-Fi 驱动层 NVS 配置导致 STA 接口状态异常。
    assert "WiFi.mode(WIFI_OFF)" in setup_body
    assert "WiFi.disconnect(true, true)" not in setup_body


def test_soft_ap_disconnect_is_limited_to_explicit_ap_restart():
    """v1.7.18 起 AP/STA 互斥切换：softAPdisconnect(true) 允许出现两次，
    一次在 restartWifiAp（AP SSID 修改），一次在 stopWifiApForStaOnly
    （STA 稳定后关 AP）。setupWifiConsole、applyWifiStaCredentials、
    updateWifiSta 主体里不应直接出现这条调用。WiFi.mode(WIFI_STA) /
    WiFi.mode(WIFI_AP) 出现是允许的——分别对应 STA_ONLY 与恢复 AP-only。"""

    source = firmware_source_text()

    restart_body = re.search(
        r"(?:static )?bool restartWifiAp\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    setup_body = re.search(
        r"(?:static )?void setupWifiConsole\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    apply_body = re.search(
        r"(?:static )?void applyWifiStaCredentials\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    update_sta_body = re.search(
        r"(?:static )?void updateWifiSta\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    stop_body = re.search(
        r"static void stopWifiApForStaOnly\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")

    assert source.count("WiFi.softAPdisconnect(true)") == 2
    assert "WiFi.softAPdisconnect(true)" in restart_body
    assert "WiFi.softAPdisconnect(true)" in stop_body
    assert "WiFi.softAPdisconnect(true)" not in setup_body
    assert "WiFi.softAPdisconnect(true)" not in apply_body
    assert "WiFi.softAPdisconnect(true)" not in update_sta_body
    assert "WiFi.mode(WIFI_OFF)" not in restart_body
    assert "WiFi.mode(WIFI_OFF)" not in apply_body
    assert "WiFi.mode(WIFI_OFF)" not in update_sta_body


def test_web_console_handles_common_captive_portal_probes_locally():
    source = firmware_source_text()

    assert "#include <DNSServer.h>" in source
    assert "DNSServer wifiCaptiveDnsServer" in source
    assert "wifiCaptiveDnsServer.start" in source
    assert "wifiCaptiveDnsServer.processNextRequest()" in source
    assert "static void redirectWifiWebCaptivePortalToRoot()" in source
    assert "static void handleWifiWebCaptivePortal()" in source
    assert "static void handleWifiWebCaptivePortalRedirectPage()" in source
    assert "static void handleWifiWebCaptivePortalNotFound()" in source
    assert "handleWifiWebWindowsConnectTest" in source
    assert "handleWifiWebWindowsNcsi" in source
    assert "Microsoft Connect Test" in source
    assert "Microsoft NCSI" in source
    assert "String url = String(\"http://\") + WiFi.softAPIP().toString() + \"/\"" in source
    assert "wifiWebServer.sendHeader(\"Location\", url)" in source
    assert "wifiWebServer.send(302, \"text/plain\", \"\")" in source
    assert 'wifiWebServer.on("/connecttest.txt", HTTP_GET, handleWifiWebWindowsConnectTest)' in source
    assert 'wifiWebServer.on("/ncsi.txt", HTTP_GET, handleWifiWebWindowsNcsi)' in source
    assert 'wifiWebServer.on("/redirect", HTTP_GET, handleWifiWebCaptivePortalRedirectPage)' in source
    assert 'wifiWebServer.on("/hotspot-detect.html", HTTP_GET, handleWifiWebCaptivePortal)' in source
    assert 'wifiWebServer.on("/library/test/success.html", HTTP_GET, handleWifiWebCaptivePortal)' in source
    assert 'wifiWebServer.on("/success.txt", HTTP_GET, handleWifiWebCaptivePortal)' in source
    assert 'wifiWebServer.on("/generate_204", HTTP_GET, handleWifiWebCaptivePortal)' in source
    assert 'wifiWebServer.on("/gen_204", HTTP_GET, handleWifiWebCaptivePortal)' in source
    assert 'wifiWebServer.on("/mobile/status.php", HTTP_GET, handleWifiWebCaptivePortal)' in source
    assert 'wifiWebServer.on("/connectivity-check.html", HTTP_GET, handleWifiWebCaptivePortal)' in source
    assert "wifiWebServer.onNotFound(handleWifiWebCaptivePortalNotFound)" in source

    redirect_body = re.search(
        r"static void handleWifiWebCaptivePortalRedirectPage\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "location.replace" not in redirect_body
    assert "http-equiv=\\\"refresh\\\"" not in redirect_body
    assert "WIFI_WEB_CONSOLE_HTML" in redirect_body
    assert "wifiWebSendGuarded_P" in redirect_body

    not_found_body = re.search(
        r"static void handleWifiWebCaptivePortalNotFound\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert 'uri.startsWith("/api/")' in not_found_body
    assert 'wifiWebServer.send(404, "application/json", "{\\"error\\":\\"not_found\\"}")' in not_found_body
    assert "redirectWifiWebCaptivePortalToRoot()" in not_found_body


def test_wifi_discovery_compile_switches_exist():
    source = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "FirmwareConfig.h").read_text(encoding="utf-8")
    # v1.7.14 起默认关闭三种主机名发现（mDNS / NetBIOS / LLMNR），避免它们在弱 Wi-Fi
    # 下的查询风暴 + 周期重启对 AsyncWebSocket 的干扰。代码路径与 STATUS 字段全部保留，
    # 通过 DISABLE_WIFI_NAME_DISCOVERY 这一个总开关短路实际启动。
    assert "#define DISABLE_WIFI_NAME_DISCOVERY" in source
    # NetBIOS / LLMNR 编译开关仍存在，但被 DISABLE_WIFI_NAME_DISCOVERY 包住，
    # 默认编译不再生成相关 ISR/包处理代码。
    assert "#ifndef DISABLE_WIFI_NAME_DISCOVERY" in source
    netbios_idx = source.index("#define ENABLE_WIFI_NETBIOS_DISCOVERY")
    llmnr_idx = source.index("#define ENABLE_WIFI_LLMNR_DISCOVERY")
    gate_idx = source.index("#ifndef DISABLE_WIFI_NAME_DISCOVERY")
    assert gate_idx < netbios_idx < llmnr_idx, (
        "NETBIOS / LLMNR define 必须位于 DISABLE_WIFI_NAME_DISCOVERY gate 之内"
    )


def test_wifi_mdns_startup_short_circuits_when_name_discovery_disabled():
    """v1.7.14：startWifiMdnsIfNeeded 在 DISABLE_WIFI_NAME_DISCOVERY 下短路返回，
    保留函数与状态字段 (wifiMdnsStarted=0 / mdns_url="") 让 STATUS 不变。"""

    wifi_source = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.cpp").read_text(encoding="utf-8")
    # 函数仍存在
    assert "void startWifiMdnsIfNeeded()" in wifi_source
    # 短路：在 begin 之前显式 return
    short_circuit_pattern = (
        "#ifdef DISABLE_WIFI_NAME_DISCOVERY\n"
        "    return;\n"
        "#endif"
    )
    assert short_circuit_pattern in wifi_source, "startWifiMdnsIfNeeded 必须在 DISABLE_WIFI_NAME_DISCOVERY 下首行短路"


def test_wifi_netbios_lifecycle_follows_sta_connection():
    source = firmware_source_text()

    apply_body = re.search(
        r"(?:static )?void applyWifiStaCredentials\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    update_sta_body = re.search(
        r"(?:static )?void updateWifiSta\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    connected_branch = update_sta_body.split("if (status == WL_CONNECTED)", 1)[1].split("if (wifiStaConnected)", 1)[0]
    disconnected_branch = update_sta_body.split("if (wifiStaConnected)", 1)[1].split("if (!wifiStaConnecting)", 1)[0]

    assert "stopWifiNetbiosIfNeeded()" in apply_body
    assert "startWifiNetbiosIfNeeded()" in connected_branch
    # v1.7.18 起：NetBIOS 停止迁到 restoreApAfterStaLost()，disconnected_branch
    # 只武装 down grace；grace 通过后由 restore 函数统一停 NetBIOS。
    restore_body = re.search(
        r"static void restoreApAfterStaLost\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "stopWifiNetbiosIfNeeded()" in restore_body
    assert "restoreApAfterStaLost()" in disconnected_branch


def test_wifi_llmnr_lifecycle_follows_sta_connection():
    source = firmware_source_text()

    apply_body = re.search(
        r"(?:static )?void applyWifiStaCredentials\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    update_sta_body = re.search(
        r"(?:static )?void updateWifiSta\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    update_console_body = re.search(
        r"(?:static )?void updateWifiConsole\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    connected_branch = update_sta_body.split("if (status == WL_CONNECTED)", 1)[1].split("if (wifiStaConnected)", 1)[0]
    disconnected_branch = update_sta_body.split("if (wifiStaConnected)", 1)[1].split("if (!wifiStaConnecting)", 1)[0]

    assert "stopWifiLlmnrIfNeeded()" in apply_body
    assert "startWifiLlmnrIfNeeded()" in connected_branch
    # v1.7.18 起：LLMNR 停止迁到 restoreApAfterStaLost()，disconnected_branch
    # 只武装 down grace；grace 通过后由 restore 函数统一停 LLMNR。
    restore_body = re.search(
        r"static void restoreApAfterStaLost\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")
    assert "stopWifiLlmnrIfNeeded()" in restore_body
    assert "restoreApAfterStaLost()" in disconnected_branch
    assert "processLlmnrPacket()" in update_console_body


def test_wifi_sta_credentials_set_dhcp_hostname():
    source = firmware_source_text()

    apply_body = re.search(
        r"(?:static )?void applyWifiStaCredentials\(\)\s*\{(?P<body>.*?)\n\}",
        source,
        re.DOTALL,
    ).group("body")

    assert "WiFi.setHostname(" in apply_body
    assert "wifiMdnsHostText().c_str()" in apply_body
    assert apply_body.index("WiFi.setHostname(") < apply_body.index("WiFi.begin(")


def test_web_data_point_carries_imu_five_axes_for_tub_export():
    """
    刀 1 (v1.7.9)：为 DonkeyDrift 漂移模型数据采集做铺垫，
    WebDataPoint 必须把 mpu6050Data 里已经在采的 gyroX/gyroY/accelX/accelY/accelZ
    透传到 Web 遥测缓冲。结构体扩字段后，sampleWifiWebData 必须把这 5 个 float
    一并写入，否则 HTTP/WS/Tub 三条链路都拿不到完整 IMU 数据。
    """
    wifi_console_types = (
        PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "WifiConsoleTypes.h"
    ).read_text(encoding="utf-8")
    sketch = MUS4_SKETCH.read_text(encoding="utf-8")

    # WebDataPoint 结构体新增 5 轴
    for field in ("float gyroX;", "float gyroY;", "float accelX;", "float accelY;", "float accelZ;"):
        assert field in wifi_console_types, f"WifiConsoleTypes.h 缺少字段 {field}"

    # sampleWifiWebData 把 mpu6050Data 的 5 轴抄进 point
    for assignment in (
        "point.gyroX = mpu6050Data.gyroX;",
        "point.gyroY = mpu6050Data.gyroY;",
        "point.accelX = mpu6050Data.accelX;",
        "point.accelY = mpu6050Data.accelY;",
        "point.accelZ = mpu6050Data.accelZ;",
    ):
        assert assignment in sketch, f"MUS4_FW.ino sampleWifiWebData 缺少赋值 {assignment}"


def test_http_api_data_latest_exposes_imu_five_axes():
    """
    刀 2 (v1.7.10)：/api/data 的 latest 对象必须把 gx/gy/ax/ay/az 五个 float
    缩写键透出，前端 tp(latest) 写入 tubSamples 后，下载的 mus4-tub.json 在
    polling 路径下立刻能携带漂移建模所需的 IMU 通道。
    采用 String(.., 3) 三位小数与现有 gz 保持精度一致。
    """
    server = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp"
    ).read_text(encoding="utf-8")

    state_body = re.search(
        r"appendWifiWebStateJson\(String& response, WebDataPoint& point\)\s*\{(?P<body>.*?)\n\}",
        server,
        re.DOTALL,
    )
    assert state_body, "找不到 appendWifiWebStateJson 函数体"
    body = state_body.group("body")

    for key in ('\\"gx\\":', '\\"gy\\":', '\\"ax\\":', '\\"ay\\":', '\\"az\\":'):
        assert key in body, f"appendWifiWebStateJson 缺少 JSON 键 {key}"

    # 五个新字段都要走 String(..., 3) 三位小数（与 gz 保持一致）
    for field in ("point.gyroX", "point.gyroY", "point.accelX", "point.accelY", "point.accelZ"):
        assert f"String({field}, 3)" in body, f"appendWifiWebStateJson 缺少 String({field}, 3)"

    # 新字段必须出现在 gz 之后、de 之前，保证 JSON 顺序贴近 IMU 块
    assert body.index('\\"gx\\":') > body.index('\\"gz\\":')
    assert body.index('\\"az\\":') < body.index('\\"de\\":')


def test_web_data_point_and_http_latest_expose_pseudo_speed():
    """
    刀 4：为漂移裁判系统提供统一的速度代理量。
    WebDataPoint 必须包含 pseudoSpeed，sampleWifiWebData 必须写入它，
    /api/data latest 也必须把该字段透出给后续 Judge 页面消费。
    """
    wifi_console_types = (
        PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "WifiConsoleTypes.h"
    ).read_text(encoding="utf-8")
    sketch = MUS4_SKETCH.read_text(encoding="utf-8")
    server = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp"
    ).read_text(encoding="utf-8")

    assert "float pseudoSpeed;" in wifi_console_types
    assert "static float computePseudoSpeed()" in sketch
    assert "point.pseudoSpeed = computePseudoSpeed();" in sketch

    state_body = re.search(
        r"appendWifiWebStateJson\(String& response, WebDataPoint& point\)\s*\{(?P<body>.*?)\n\}",
        server,
        re.DOTALL,
    )
    assert state_body, "找不到 appendWifiWebStateJson 函数体"
    body = state_body.group("body")
    assert '\\"pseudoSpeed\\":' in body
    assert 'String(point.pseudoSpeed, 1)' in body


def test_websocket_binary_frame_schema_v2_carries_imu_five_axes():
    """
    刀 3 (v1.7.11)：WS 二进制遥测帧升级到 schema v2，latest 区在 gyroZ 之后追加
    gyroX/gyroY/accelX/accelY/accelZ 五个 float32；缓冲区扩容到 ≥384 B，避免
    header+latest(v2) ≈100B + 8 个点×24B 共 ≈292 B 超过原 256 B 限制。
    前端 decodeBinaryDataPayload 同步升级 version 检查并解出新字段，保证 WS 路径
    下 tp(latest) 也能拿到完整 IMU 通道（Tub 录制不再依赖 polling 路径）。
    """
    telemetry = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebTelemetry.cpp"
    ).read_text(encoding="utf-8")
    assets = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h"
    ).read_text(encoding="utf-8")

    # schema version 1 → 2
    assert "writeU8(2);" in telemetry, "WebTelemetry.cpp 应把 schema version 写为 2"
    assert "writeU8(1);" not in telemetry, "WebTelemetry.cpp 还残留 writeU8(1) 的旧 schema"

    # latest 区追加 5 个 float
    for write in (
        "writeF32(latest.gyroX);",
        "writeF32(latest.gyroY);",
        "writeF32(latest.accelX);",
        "writeF32(latest.accelY);",
        "writeF32(latest.accelZ);",
    ):
        assert write in telemetry, f"WebTelemetry.cpp 缺少 {write}"

    # 缓冲区扩容到 ≥384 B
    capacity_match = re.search(r"wifiWebSocketBinaryPayload\[(\d+)\]", telemetry)
    assert capacity_match, "找不到 wifiWebSocketBinaryPayload 容量声明"
    capacity = int(capacity_match.group(1))
    assert capacity >= 384, f"wifiWebSocketBinaryPayload 容量 {capacity} < 384"

    # 前端解码同步升级
    assert "version!==2" in assets, "前端 decodeBinaryDataPayload 应严格校验 version!==2"
    assert "version!==1" not in assets, "前端仍残留旧的 version!==1 判断"
    # 与原 gz=f32() 一致的逗号链赋值风格
    for token in ("gx=f32()", "gy=f32()", "ax=f32()", "ay=f32()", "az=f32()"):
        assert token in assets, f"前端 decodeBinaryDataPayload 缺少 {token}"
    # 解码后必须注入 latest 对象供 tp(latest) 录制
    for key in (",gx,", ",gy,", ",ax,", ",ay,", ",az,"):
        assert key in assets, f"前端 latest 对象缺少键 {key}"


def test_websocket_and_http_assets_carry_pseudo_speed_for_judge():
    telemetry = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebTelemetry.cpp"
    ).read_text(encoding="utf-8")
    assets = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h"
    ).read_text(encoding="utf-8")
    server = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp"
    ).read_text(encoding="utf-8")
    wifi_manager = (
        PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.cpp"
    ).read_text(encoding="utf-8")
    runtime_state = (
        PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "RuntimeState.h"
    ).read_text(encoding="utf-8")
    wifi_console_types = (
        PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "WifiConsoleTypes.h"
    ).read_text(encoding="utf-8")

    assert "writeF32(latest.pseudoSpeed);" in telemetry
    assert "pseudoSpeed:f32()" in assets
    assert "function connectJudgeSocket()" in assets
    assert "new WebSocket(dataWsUrl())" in assets
    assert "function pollJudgeData()" in assets
    assert 'fetch(\'/api/data?since=\'+lastSeq' in assets
    # v1.7.46 起按钮文案走 i18n
    assert "startBtn.textContent=t('judge.button.stop')" in assets
    assert "I18N.zh['judge.button.stop']='结束计分'" in assets
    assert "I18N.en['judge.button.stop']='Stop Scoring'" in assets
    assert "function resetScore()" in assets
    assert "function updateScore(latest)" in assets
    assert "dim1-fill" in assets
    assert 'fetch(\'/api/judge-config\'' in assets
    assert "function saveJudgeConfig()" in assets
    assert "function resetJudgeConfigToDefault()" in assets
    assert "judgeConfigSummary" in assets
    assert "基础阈值" in assets
    assert "评分参数" in assets
    assert "基础阈值管判定边界，评分参数管评分手感" not in assets  # Apple UI 改造：该说明小字已删除
    assert "越小越容易触发碰撞。" in assets
    assert "越大越容易因为 pseudoSpeed 波动掉分。" in assets
    assert "已写入设备，设备重启后仍保留；后续样本立即生效" in assets
    assert "已恢复默认值并写回设备，设备重启后仍保留" in assets
    assert "lowestDimension" in assets
    assert "weakestTrend" in assets
    assert "weakestTrendReason" in assets
    assert "当前最低项：" in assets
    assert "最近拖分项：" in assets
    assert "拖分原因：" in assets
    assert "dim1-trend" in assets
    assert "function computeDimensionTrend(values)" in assets
    assert "function refreshScoreBreakdown()" in assets
    assert "function getWeakestTrendReason(key)" in assets
    assert "SCORE_TREND_WINDOW=8" in assets
    assert "速度稳定敏感度" in assets
    assert "大弯阈值" in assets
    assert "collisionThresholdInput" in assets
    assert "bigTurnThresholdInput" in assets
    assert "windowSizeInput" in assets
    assert "collisionPenaltyInput" in assets
    assert "turnSmoothnessWeightInput" in assets
    assert "rangeMatchWeightInput" in assets
    assert "gyroStabilityWeightInput" in assets
    assert "bigTurnStabilityWeightInput" in assets
    assert "speedStabilityWeightInput" in assets
    assert "throttleStabilityWeightInput" in assets
    assert "judgeConfig.collisionPenalty" in assets
    assert "judgeConfig.turnSmoothnessWeight" in assets
    assert "judgeConfig.rangeMatchWeight" in assets
    assert "judgeConfig.gyroStabilityWeight" in assets
    assert "judgeConfig.bigTurnStabilityWeight" in assets
    assert "judgeConfig.speedStabilityWeight" in assets
    assert "judgeConfig.throttleStabilityWeight" in assets
    assert "static void handleWifiWebJudge()" in server
    assert "static void handleWifiWebJudgeConfig()" in server
    assert "static void handleWifiWebJudgeConfigSet()" in server
    assert "static void handleWifiWebJudgeConfigReset()" in server
    assert 'wifiWebServer.on("/judge", HTTP_GET, handleWifiWebJudge);' in server
    assert 'wifiWebSendGuarded_P(200, "text/html", WIFI_WEB_JUDGE_HTML, strlen_P(WIFI_WEB_JUDGE_HTML));' in server
    assert 'wifiWebServer.on("/api/judge-config", HTTP_GET, handleWifiWebJudgeConfig);' in server
    assert 'wifiWebServer.on("/api/judge-config", HTTP_POST, handleWifiWebJudgeConfigSet);' in server
    assert 'wifiWebServer.on("/api/judge-config/reset", HTTP_POST, handleWifiWebJudgeConfigReset);' in server
    assert "JudgeConfig judgeConfig" in runtime_state
    assert "void loadJudgeConfigPreference()" in wifi_manager
    assert "bool saveJudgeConfigPreference(const JudgeConfig& config)" in wifi_manager
    assert "bool resetJudgeConfigPreference()" in wifi_manager
    assert "MUS4_PREF_JUDGE_COLLISION_THRESHOLD_KEY" in wifi_manager
    assert "MUS4_PREF_JUDGE_COLLISION_PENALTY_KEY" in wifi_manager
    assert "turnSmoothnessWeight" in wifi_console_types
    assert "rangeMatchWeight" in wifi_console_types
    assert "gyroStabilityWeight" in wifi_console_types
    assert "bigTurnStabilityWeight" in wifi_console_types
    assert "speedStabilityWeight" in wifi_console_types
    assert "throttleStabilityWeight" in wifi_console_types
    assert '\\"collisionPenalty\\":' in server
    assert '\\"turnSmoothnessWeight\\":' in server
    assert '\\"rangeMatchWeight\\":' in server


def test_tub_schema_bumps_to_v2_with_imu_five_axes():
    """
    刀 4 (v1.7.12)：前端 Tub schema 升级到 v2 显式宣告字段集合扩展，
    避免下游训练脚本误把 v1 与 v2 混在同一批次（v1 缺 gx/gy/ax/ay/az）。
    """
    assets = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h"
    ).read_text(encoding="utf-8")

    assert "TUB_SCHEMA='mus4.web_data_point.tub.v2'" in assets, "前端 TUB_SCHEMA 应升级到 v2"
    assert "TUB_SCHEMA='mus4.web_data_point.tub.v1'" not in assets, "前端仍残留旧版 v1 TUB_SCHEMA"


def test_joystick_cal_modal_handles_auth_and_nack():
    """
    手柄校准浮窗的按钮需要在未认证或 Park 未锁定时给出明确反馈，
    而不是静默失败。
    """
    assets = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h"
    ).read_text(encoding="utf-8")

    assert "function postJoystickCalAction" in assets, "前端缺少 postJoystickCalAction 统一处理"
    assert "function sendAuthCommand" in assets, "前端缺少 sendAuthCommand 认证辅助"
    assert "text.startsWith('NACK')" in assets, "前端应识别 NACK 响应并停止刷新状态"
    assert "const pwd=await openAuthModal()" in assets, "未认证时应弹出自定义密码弹窗 authModal（v1.10.6 起取代原生 prompt）"
    assert "prompt(t('cal.prompt.auth'))" not in assets, "原生 prompt 已由 authModal 取代"
    assert 'data-i18n="cal.prompt.auth"' in assets, "authModal 提示语应复用 cal.prompt.auth 词条"
    assert "showCommandError(text)" in assets, "NACK 响应应通过 showCommandError 提示用户"
    assert "I18N.zh['cal.prompt.auth']" in assets, "缺少中文 cal.prompt.auth 提示文案"
    assert "I18N.en['cal.prompt.auth']" in assets, "缺少英文 cal.prompt.auth 提示文案"
    assert "I18N.zh['error.authRequired']" in assets, "缺少中文 error.authRequired 错误文案"
    assert "I18N.en['error.authRequired']" in assets, "缺少英文 error.authRequired 错误文案"


def test_drift_settings_button_next_to_joystick_calibration():
    """
    Diagnostics 面板的"手柄校准"按钮旁需提供"漂移设置"入口，
    方便用户携带当前主题跳转到 ESP32 自身的漂移配置页 /drift。
    """
    assets = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h"
    ).read_text(encoding="utf-8")

    assert "button.driftSettings" in assets, "前端缺少漂移设置按钮的 data-i18n key"
    assert "window.open('/drift?theme='+resolvedTheme(),'_blank')" in assets, "漂移设置按钮应携带当前主题跳转到 ESP32 自身 drift 配置页（v1.10.0 起 UI 风格恒 Apple，不再携带 ui 参数）"
    assert "I18N.zh['button.driftSettings']" in assets, "缺少中文漂移设置文案"
    assert "I18N.en['button.driftSettings']" in assets, "缺少英文漂移设置文案"
    # 漂移设置按钮应与手柄校准按钮位于同一容器（设置视图调校行 / 诊断面板按钮行）
    # 阈值 320：v1.8.47 起按钮加 id、v1.8.48 起 Judge 入口带 ?theme= 参数，同行字符串变长
    cal_btn = assets.index("openJoystickCalModal()")
    drift_btn = assets.index("button.driftSettings")
    assert abs(cal_btn - drift_btn) < 320, "漂移设置按钮应紧邻手柄校准按钮"


def test_drift_page_theme_and_title_hints():
    """漂移调参页（/drift）应跟随控制台深浅色主题，且所有标题采用悬停灰字提示样式：

    - <head> 内有防闪烁主题脚本（读 ?theme= URL 参数，缺省按系统 prefers-color-scheme）。
    - 控制台三处 /drift 入口（Drift 卡 Tune 链接 / Diagnostics 漂移设置按钮 /
      设置视图漂移设置按钮）都携带当前主题参数，实现"跟随 Drifter Console 深浅色"。
    - 头部自带主题切换按钮（Console 同款日月单图标 #themeToggle，内存态不写
      localStorage），进入时以控制台 ?theme= 参数为初值、缺省 auto 跟随系统。
    - Apple UI 改造：标题悬停灰字提示（.titleHint + .hintSpan）已全部删除（无意义小字
      清理），drift.versionTag/status.desc/steering.desc/throttle.desc 键一并移除。
    - 头部提供「返回 Drifter Console」链接（#backLink，data-i18n="drift.backLink"），
      href 由 syncBackLink() 同步当前主题与 UI 风格参数。
    """
    assets = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h"
    ).read_text(encoding="utf-8")
    page = _page_region(assets, "WIFI_WEB_DRIFT_HTML")

    # 主题：防闪烁脚本 + 浅色覆盖 + 内存态 JS（进入时以控制台 ?theme= 参数为初值）
    assert "document.documentElement.dataset.theme" in page, "漂移页缺少防闪烁主题脚本"
    assert 'html[data-theme="light"]{--bg:#f5f5f7;--ink:#1d1d1f;' in page, "漂移页缺少浅色主题变量块"
    assert "function initTheme()" in page, "漂移页缺少 initTheme"
    assert "function readUrlTheme()" in page, "漂移页缺少 ?theme= 参数解析"
    assert "function initTheme(){uiTheme=readUrlTheme()||'auto';applyTheme();" in page, "漂移页 initTheme 应以 ?theme= 参数优先、缺省 auto"
    assert "mus4.ui.theme" not in page, "漂移页主题不应写 localStorage（与控制台一致的内存态）"
    # 头部自带主题切换按钮（Console 同款日月单图标，内存态切换）
    assert 'id="themeToggle"' in page, "漂移页应有主题切换按钮"
    assert "function toggleTheme(){setTheme(resolvedTheme()==='light'?'dark':'light')}" in page, "漂移页缺少 toggleTheme"
    assert "function setTheme(theme){uiTheme=theme;applyTheme()}" in page, "漂移页缺少 setTheme"
    assert "drift.theme.title" not in page, "主题按钮用共享 theme.title 键，不应有 drift.theme.title"
    assert 'data-i18n-aria="theme.title"' in page, "漂移页主题按钮缺少 theme.title aria i18n"
    assert 'id="langToggle"' in page, "漂移页应有语言切换按钮"

    # 控制台三处入口携带主题参数
    assert "href=\"/drift\" id=\"driftTuneLink\"" in assets, "Drift 卡 Tune 链接缺少 driftTuneLink id"
    assert "dl.href='/drift?theme='+resolvedTheme()" in assets, "applyTheme 未同步 Tune 链接主题参数"
    assert "window.open('/drift?theme='+resolvedTheme(),'_blank')" in assets
    assert "location.href='/drift?theme='+resolvedTheme()" in assets
    assert "'&ui='" not in assets, "v1.10.0 起任何跳转均不携带 ui 参数（UI 风格恒 Apple，残留 ?ui= 被忽略）"

    # Apple UI 改造：标题悬停灰字提示（.titleHint + .hintSpan）作为无意义小字全部删除，
    # 原 4 处包装（h1 版本小字/Status/Steering/Throttle 描述）连同 i18n 键一并移除
    assert page.count('class="titleHint"') == 0, "漂移页 titleHint 应已全部删除"
    assert page.count('class="hintSpan"') == 0, "漂移页 hintSpan 应已全部删除"
    assert ".titleHint:hover .hintSpan{" not in page
    for key in ["drift.versionTag", "drift.status.desc", "drift.steering.desc", "drift.throttle.desc"]:
        assert f'data-i18n="{key}"' not in page, f"{key} 悬停提示应已删除"
        assert f"I18N.zh['{key}']" not in page, f"中文 i18n 键应已删除 {key}"
        assert f"I18N.en['{key}']" not in page, f"英文 i18n 键应已删除 {key}"

    # 返回 Drifter Console 链接（#backLink），href 由 syncBackLink() 同步主题参数
    assert 'data-i18n="drift.backLink"' in page, "漂移页缺少返回 Drifter Console 链接"
    assert 'href="/"' in page, "漂移页缺少返回首页链接"
    assert "function syncBackLink()" in page, "漂移页缺少 syncBackLink"
    assert "'drift.backLink':'返回 Drifter Console'" in page, "缺少中文 drift.backLink 文案"
    assert "'drift.backLink':'Back to Drifter Console'" in page, "缺少英文 drift.backLink 文案"


def test_joystick_cal_and_rc_panel_title_hints():
    """标题悬停灰字提示（.titleHint + .hintSpan）已在 Apple UI 改造中全部删除（无意义小字清理）：

    - 主控制台页面 titleHint/hintSpan CSS（含 light 主题变体）整体移除。
    - 原 v1.8.51 保留的 2 处标题级提示（手柄校准弹窗大标题 cal.title.hint、RC Channels
      折叠头 rc.hint.panel）连同其 i18n 键一并删除。
    - CH1~CH6 / OUT / Mid / Min / Max 共 12 个 rcCell 字段标签的 titleHint 包装与
      12 组 rc.hint.* i18n 键保持已删除状态，不回潮。
    """
    assets = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h"
    ).read_text(encoding="utf-8")
    console = _page_region(assets, "WIFI_WEB_CONSOLE_HTML")

    # 主控制台 titleHint/hintSpan CSS 与全部包装已删除（Apple UI 改造，无意义小字清理）
    assert 'class="titleHint"' not in console, "主控制台 titleHint 包装应已全部删除"
    assert 'class="hintSpan"' not in console, "主控制台 hintSpan 应已全部删除"
    assert ".titleHint{" not in console, "主控制台 titleHint CSS 应已删除"
    assert ".hintSpan{" not in console, "主控制台 hintSpan CSS 应已删除"
    assert 'html[data-theme="light"] .hintSpan{' not in console

    # 弹窗大标题恢复纯 h3（原 cal.title.hint 悬停提示一并删除）
    assert '<h3 id="joystickCalTitle" data-i18n="cal.title">手柄校准</h3>' in console, "手柄校准弹窗大标题应为纯 h3（v1.10.6 起带 id 供弹窗 aria-labelledby）"

    # RC Channels 折叠头恢复纯文本（原 rc.hint.panel 悬停提示一并删除）
    assert '<span class="foldIcon">▸</span><span data-i18n="panel.rcChannels">RC Channels</span>' in console, "RC Channels 折叠头应为纯文本"
    for key in ["cal.title.hint", "rc.hint.panel"]:
        assert f'data-i18n="{key}"' not in console, f"{key} 悬停提示应已删除"
        assert f"I18N.zh['{key}']" not in assets, f"中文 i18n 键应已删除 {key}"
        assert f"I18N.en['{key}']" not in assets, f"英文 i18n 键应已删除 {key}"

    # 12 个 rcCell 字段标签：v1.8.51 起不再有悬停特效（无 titleHint 包装、无 i18n 键）
    removed_keys = [
        "rc.hint.ch1", "rc.hint.ch2", "rc.hint.ch3", "rc.hint.ch4",
        "rc.hint.ch5", "rc.hint.ch6", "rc.hint.outSteering",
        "rc.hint.outThrottle", "rc.hint.midS", "rc.hint.midT",
        "rc.hint.minT", "rc.hint.maxT",
    ]
    for key in removed_keys:
        assert f'data-i18n="{key}"' not in console, f"rcCell 字段标签仍有悬停提示 {key}"
        assert f"I18N.zh['{key}']" not in assets, f"中文 i18n 键未删除 {key}"
        assert f"I18N.en['{key}']" not in assets, f"英文 i18n 键未删除 {key}"
    # rcCell 标题为 <b> 标签（无悬停包装），文案走 i18n 键 rc.*
    assert '<div class="rcCell"><b data-i18n="rc.ch1">CH1 Steering</b>' in console, "CH1 字段标签应为无包装 <b> + data-i18n"
    assert '<div class="rcCell" style="flex:1"><b data-i18n="rc.maxT">Max T</b>' in console, "Max T 字段标签应为无包装 <b> + data-i18n"

    # 控制台页面 titleHint/hintSpan 包装总数为 0（Apple UI 改造全部删除）
    assert console.count('class="titleHint"') == 0, "控制台 titleHint 应已全部删除"
    assert console.count('class="hintSpan"') == 0, "控制台 hintSpan 应已全部删除"


def test_judge_page_theme_and_title_hints():
    """Drift Judge 页（/judge）应跟随控制台深浅色主题，且所有标题采用悬停灰字
    提示样式（v1.8.48，对齐 /drift 调参页）：

    - <head> 内有防闪烁主题脚本（读 ?theme= URL 参数，缺省按系统 prefers-color-scheme）。
    - 控制台设置视图「Judge 设置」入口携带当前主题参数，实现"跟随 Drifter Console 深浅色"。
    - 头部自带主题切换按钮（Console 同款日月单图标 #themeToggle，内存态不写
      localStorage），进入时以控制台 ?theme= 参数为初值、缺省 auto 跟随系统。
    - drawChart() 图表底色/网格线/曲线色按 resolvedTheme() 取色，浅色主题下图表不变黑。
    - Apple UI 改造：标题悬停灰字提示（.titleHint + .hintSpan，原 6 处：h1/gyroZ 曲线/
      评分阈值调参/基础阈值/评分参数/评分维度）已全部删除，相关 i18n 键一并移除。
    - 「返回 Drifter Console」链接保留（本次未要求删除）。
    """
    assets = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h"
    ).read_text(encoding="utf-8")
    page = _page_region(assets, "WIFI_WEB_JUDGE_HTML")

    # 主题：防闪烁脚本 + 浅色覆盖 + 内存态 JS（头部自带切换按钮，进入时以控制台 ?theme= 参数为初值）
    assert "document.documentElement.dataset.theme" in page, "Judge 页缺少防闪烁主题脚本"
    assert 'html[data-theme="light"]{--bg:#f5f5f7;--ink:#1d1d1f;' in page, "Judge 页缺少浅色主题变量块"
    assert '--chartBg:#f5f5f7' in page, "Judge 页缺少浅色图表底色变量"
    assert "function initTheme()" in page, "Judge 页缺少 initTheme"
    assert "function readUrlTheme()" in page, "Judge 页缺少 ?theme= 参数解析"
    assert "function initTheme(){uiTheme=readUrlTheme()||readParentTheme()||'auto';applyTheme();" in page, "Judge 页 initTheme 应以 ?theme= 参数优先、内嵌时读父页主题、缺省 auto"
    assert "function readParentTheme()" in page, "Judge 页缺少同源父页主题读取（CC 内嵌 iframe 跟随控制台）"
    assert "window.parent.document.documentElement.dataset.theme" in page
    assert "mus4.ui.theme" not in page, "Judge 页主题不应写 localStorage（与控制台一致的内存态）"
    assert 'id="themeToggle"' in page, "Judge 页应有主题切换按钮"
    assert "function toggleTheme(){setTheme(resolvedTheme()==='light'?'dark':'light')}" in page, "Judge 页缺少 toggleTheme"
    assert "function setTheme(theme){uiTheme=theme;applyTheme()}" in page, "Judge 页缺少 setTheme"
    assert 'id="langToggle"' in page, "Judge 页应有语言切换按钮"

    # drawChart 按主题取色（浅色底/网格/曲线）
    assert "const light=resolvedTheme()==='light'" in page, "drawChart 未按主题取色"
    assert "light?'#f4f6f9':'#0f1720'" in page, "drawChart 缺浅色底色"
    assert "light?'#d5dce4':'#223042'" in page, "drawChart 缺浅色网格色"
    assert "light?'#0c9bd6':'#5cc8ff'" in page, "drawChart 缺浅色曲线色"
    assert "initTheme();drawChart();" in page, "初始化序列应先 initTheme 再 drawChart（v1.10.0 起无 applyUiStyle）"

    # 控制台「Judge 设置」入口携带主题参数
    assert "location.href='/judge?theme='+resolvedTheme()" in assets, "控制台 Judge 设置入口未携带 ?theme= 参数"

    # Apple UI 改造：标题悬停灰字提示（.titleHint + .hintSpan，原 6 处）作为无意义小字
    # 全部删除（含 h1 硬编码英文副标题），标题恢复纯文本，相关 i18n 键一并移除
    assert page.count('class="titleHint"') == 0, "Judge 页 titleHint 应已全部删除"
    assert page.count('class="hintSpan"') == 0, "Judge 页 hintSpan 应已全部删除"
    assert ".titleHint:hover .hintSpan{" not in page
    assert "sectionDesc" not in page, "常驻 sectionDesc 小字应已删除"
    assert '<h1>Drift Judge</h1>' in page, "h1 应为纯文本"
    for key in ["judge.gyroChartHint", "judge.tuneDesc", "judge.section.thresholdsDesc", "judge.section.scoringDesc", "judge.dimDesc"]:
        assert f'data-i18n="{key}"' not in page, f"{key} 悬停提示应已删除"
        assert f"I18N.zh['{key}']" not in page, f"中文 i18n 键应已删除 {key}"
        assert f"I18N.en['{key}']" not in page, f"英文 i18n 键应已删除 {key}"

    # 返回链接保留（本次未要求删除）
    assert 'data-i18n="judge.backLink"' in page, "返回 Drifter Console 链接应保留"


def test_ota_closes_websocket_during_upload():
    """
    OTA 窗口打开或 HTTP OTA 上传开始时，应请求主循环关闭并发的 WebSocket
    遥测连接，避免 WS 数据流与 OTA 挤占 AsyncTCP 资源导致传输中断。
    """
    runtime_state = (
        PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "RuntimeState.h"
    ).read_text(encoding="utf-8")
    ota_cpp = (
        PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiOta.cpp"
    ).read_text(encoding="utf-8")
    telemetry_cpp = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebTelemetry.cpp"
    ).read_text(encoding="utf-8")
    server_cpp = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp"
    ).read_text(encoding="utf-8")

    assert "bool closeWsPending = false;" in runtime_state, "OtaRuntimeState 缺少 closeWsPending 标志"
    assert "os.closeWsPending = true;" in ota_cpp, "OTA 窗口打开时应设置 closeWsPending"
    assert "os.closeWsPending = false;" in ota_cpp, "OTA 窗口关闭时应清除 closeWsPending"
    assert "os.closeWsPending = true;" in server_cpp, "HTTP OTA 上传开始时应设置 closeWsPending"
    assert "otaRuntime.closeWsPending" in telemetry_cpp, "WebTelemetry 应消费 closeWsPending 标志"
    assert "wifiWebSocket.closeAll(" in telemetry_cpp, "WebTelemetry 应在主循环中广播关闭所有 WS 客户端"


def test_http_ota_sets_longer_client_timeout():
    """v1.7.27：HTTP OTA 上传开始时把同步 WebServer 客户端 read timeout 从默认
    5000ms 提高到 30000ms，避免 Flash 写入导致 TCP 零窗口期间触发 read timeout。"""
    server_cpp = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp"
    ).read_text(encoding="utf-8")
    upload_body = re.search(
        r"static void handleWifiWebUpdateUpload\(\)\s*\{(?P<body>.*?)\n\}",
        server_cpp,
        re.DOTALL,
    ).group("body")

    assert "upload.status == UPLOAD_FILE_START" in upload_body
    assert "wifiWebServer.client().setTimeout(30000)" in upload_body
    # timeout 设置必须在上传实际开始（Update.begin）之前生效
    assert upload_body.index("setTimeout(30000)") < upload_body.index("Update.begin")


def test_arduino_ota_sets_longer_timeout():
    """v1.7.27：ArduinoOTA 默认 read timeout 仅 1000ms，OTA 期间 Flash 写入容易
    触发 OTA_RECEIVE_ERROR。setupWifiOtaCallbacks 中应设置为 30000ms。"""
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")
    setup_body = re.search(
        r"static void setupWifiOtaCallbacks\(\)\s*\{(?P<body>.*?)\n\}",
        sketch_source,
        re.DOTALL,
    ).group("body")

    assert "ArduinoOTA.setTimeout(30000)" in setup_body


def test_ota_mark_app_valid_cancel_rollback_on_boot():
    """v1.7.28：启动后必须调用 esp_ota_mark_app_valid_cancel_rollback()，
    否则新固件分区长期处于 PENDING_VERIFY，下次 reset 可能被 bootloader
    回滚到旧固件，导致 OTA 反复失败。"""
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")
    setup_body = re.search(
        r"void setup\(\)\s*\{(?P<body>.*?)\n\}",
        sketch_source,
        re.DOTALL,
    ).group("body")

    assert "#include <esp_ota_ops.h>" in sketch_source
    assert "esp_ota_mark_app_valid_cancel_rollback()" in setup_body
    assert "cleanupInvalidOtaPartition()" in setup_body
    assert setup_body.index("cleanupInvalidOtaPartition()") < setup_body.index(
        "esp_ota_mark_app_valid_cancel_rollback()"
    )


def test_http_ota_resets_state_after_failed_upload():
    """v1.7.28：HTTP OTA 上传失败后必须完整清理 otaRuntime 状态并 abort Update
    对象，否则 Update 可能卡在 running 状态，后续 Update.begin() 报
    already running；otaRuntime 标志也会长期占用。"""
    server_cpp = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp"
    ).read_text(encoding="utf-8")
    post_body = re.search(
        r"static void handleWifiWebUpdatePost\(\)\s*\{(?P<body>.*?)\n\}",
        server_cpp,
        re.DOTALL,
    ).group("body")
    upload_body = re.search(
        r"static void handleWifiWebUpdateUpload\(\)\s*\{(?P<body>.*?)\n\}",
        server_cpp,
        re.DOTALL,
    ).group("body")

    assert "resetOtaAfterFailedUpload()" in post_body
    # 错误路径：先清理状态，再发送 500 响应
    assert post_body.index("resetOtaAfterFailedUpload()") < post_body.index(
        "wifiWebSendGuardedString(500"
    )
    # Update.abort() 用于释放 Updater 内部 buffer
    assert "Update.abort()" in server_cpp
    assert "Update.isRunning()" in upload_body
    # 关键状态必须被重置
    assert "os.inProgress = false" in server_cpp
    assert "os.parkGuardActive = false" in server_cpp
    assert "os.closeWsPending = false" in server_cpp


def test_ota_blocks_non_update_handlers_with_503():
    """v1.7.29：Web Console 打开后浏览器轮询会占用 TCP/WebServer 资源，
    HTTP OTA 上传期间应通过 middleware 对非 /update 请求返回 503，
    让浏览器立即释放连接，避免 OTA 被挤占。"""
    server_cpp = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp"
    ).read_text(encoding="utf-8")
    setup_body = re.search(
        r"void setupWebConsoleServer\(\)\s*\{(?P<body>.*?)\n\}",
        server_cpp,
        re.DOTALL,
    ).group("body")

    assert "addMiddleware" in setup_body
    assert "otaRuntime.inProgress" in setup_body
    assert 'server.uri() != "/update"' in setup_body
    assert "503" in setup_body


def test_ota_dual_boot_slot_switching():
    """v1.10.12：OTA 双启动槽位 A/B 切换（车固件 ↔ RC_BLE_Bridge 手柄桥）。
    车端提供 /api/slot-info（JSON 身份）与 /api/switch-slot（切对面槽位重启），
    切换前强制 Park Locked；/update?boot=0 补种模式只写对面槽位不重启，
    用于给对面槽位装桥固件。"""
    server_cpp = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp"
    ).read_text(encoding="utf-8")

    # 槽位身份标记（桥固件侧为 "MUS4APP:BRIDGE"，由 test_rc_ble_bridge_example 钉住）
    assert '"MUS4APP:CAR"' in server_cpp
    assert "__attribute__((used))" in server_cpp
    # 标记必须被 /api/slot-info 实际引用——仅定义+used 不足以防链接器 GC（实测教训）
    assert "json += MUS4_SLOT_ID_MARKER" in server_cpp

    # 分区识别：esp_ota_get_partition_description 验有效镜像 + 整分区扫标记
    assert "esp_ota_get_partition_description" in server_cpp
    assert "esp_partition_read" in server_cpp
    assert '"MUS4APP:"' in server_cpp
    assert '"BRIDGE"' in server_cpp

    # 路由注册
    assert 'wifiWebServer.on("/api/slot-info", HTTP_GET, handleWifiWebSlotInfo)' in server_cpp
    assert 'wifiWebServer.on("/api/switch-slot", HTTP_POST, handleWifiWebSwitchSlot)' in server_cpp

    # 切换接口：鉴权 → 空槽位拒绝 → 强制 Park Locked → 设启动分区 → 重启
    switch_body = re.search(
        r"static void handleWifiWebSwitchSlot\(\)\s*\{(?P<body>.*?)\n\}",
        server_cpp,
        re.DOTALL,
    ).group("body")
    assert "isWifiWebUpdateAuthOk()" in switch_body
    assert "NACK:AUTH_REQUIRED" in switch_body
    assert "NACK:NO_IMAGE" in switch_body
    assert "forceWifiOtaParkLocked()" in switch_body
    assert "esp_ota_set_boot_partition(other)" in switch_body
    assert "ACK:SWITCHING" in switch_body
    assert "ESP.restart()" in switch_body
    # Park Locked 必须先于重启
    assert switch_body.index("forceWifiOtaParkLocked()") < switch_body.index("ESP.restart()")

    # /api/status 追加槽位字段（追加在末尾，不破坏既有解析）
    assert "running_slot=%s other_slot_kind=%s" in server_cpp

    # 补种模式：?boot=0 → Update.end 后把启动标志拨回运行槽位、不重启、状态归位
    assert 'wifiWebServer.arg("boot") == "0"' in server_cpp
    assert "esp_ota_set_boot_partition(esp_ota_get_running_partition())" in server_cpp
    assert "ACK:SEED_OK" in server_cpp
    post_body = re.search(
        r"static void handleWifiWebUpdatePost\(\)\s*\{(?P<body>.*?)\n\}",
        server_cpp,
        re.DOTALL,
    ).group("body")
    seed_idx = post_body.index("s_otaSeedNoBoot")
    restart_idx = post_body.index("ESP.restart()")
    assert seed_idx < restart_idx  # 补种分支在重启之前 return


def test_ota_partition_scan_suffix_bounds_checks():
    """v1.10.13（#181）：槽位身份扫描的后缀 memcmp 必须各自做边界判断，
    杜绝标记落在缓冲区末尾时的栈越界读；旧的 +1 单一循环守卫不得回归。"""
    server_cpp = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp"
    ).read_text(encoding="utf-8")
    bridge_ino = (
        PROJECT_ROOT / "examples" / "RC_BLE_Bridge" / "RC_BLE_Bridge.ino"
    ).read_text(encoding="utf-8")

    for source in (server_cpp, bridge_ino):
        # "CAR"（3 字节）与 "BRIDGE"（6 字节）各自先判界再 memcmp
        assert "i + MAGIC_LEN + 3 <= readLen" in source
        assert "i + MAGIC_LEN + 6 <= readLen" in source
        # 旧的单一守卫（只保证 MAGIC 后 1 字节在界内）必须移除
        assert "i + MAGIC_LEN + 1 <= readLen" not in source


def test_ota_seed_bootflag_restore_failure_retry_and_alarm():
    """v1.10.13（#183）：补种模式 boot 标志拨回失败时先重试一次，仍失败则
    高显著度告警「下次重启将进入对面槽位」——拨回失败不能静默 500 了事。"""
    server_cpp = (
        PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp"
    ).read_text(encoding="utf-8")

    seed_branch = re.search(
        r"if \(s_otaSeedNoBoot\) \{(?P<body>.*?)\n            \} else \{",
        server_cpp,
        re.DOTALL,
    ).group("body")
    # 重试：seed 分支内 set_boot_partition 至少出现两次（首试 + 重试）
    assert seed_branch.count("esp_ota_set_boot_partition") >= 2
    # 失败告警必须点明后果（下次重启进对面槽位）
    assert "SEED BOOTFLAG RESTORE FAILED" in seed_branch
    assert "other firmware image" in seed_branch
    assert "NACK:SEED_BOOTFLAG_FAILED" in server_cpp


def test_ota_button_opens_in_same_tab():
    """v1.7.29：OTA 按钮原本 target=\"_blank\"，导致主页面在后台持续轮询，
    与 OTA 上传竞争资源。应改为当前标签页打开 /update。"""
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(
        encoding="utf-8"
    )

    # v1.8.21：头部 OTA 链接恢复至 DC（href="/update" 当前标签页打开，无 target=_blank）；
    # OTA 上传表单仍通过 XHR POST /update 在当前页完成
    assert 'href="/update"' in assets
    assert "xhr.open('POST','/update')" in assets
    assert 'target="_blank" class="otaLink"' not in assets


# ============================================================================
# mus4_auth — eFuse 芯片 ID 身份识别服务 源码断言
# ============================================================================

def test_auth_service_compile_switch_enabled():
    """ENABLE_AUTH_SERVICE 宏应在 FirmwareConfig.h 中定义且未注释。"""
    fw_config = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "FirmwareConfig.h").read_text(
        encoding="utf-8"
    )
    # 必须存在未注释的 #define ENABLE_AUTH_SERVICE
    assert re.search(r'^#define ENABLE_AUTH_SERVICE', fw_config, re.MULTILINE)


def test_auth_service_includes_efuse_mac_api():
    """AuthService.cpp 应调用 esp_efuse_mac_get_default() 读取 eFuse MAC。"""
    cpp = (PROJECT_ROOT / "libraries" / "mus4_auth" / "src" / "AuthService.cpp").read_text(
        encoding="utf-8"
    )
    assert "esp_efuse_mac_get_default" in cpp


def test_auth_service_nvs_namespace():
    """AuthService.cpp 应使用独立的 \"auth\" 命名空间存储 user_id。"""
    cpp = (PROJECT_ROOT / "libraries" / "mus4_auth" / "src" / "AuthService.cpp").read_text(
        encoding="utf-8"
    )
    assert '"auth"' in cpp
    assert '"user_id"' in cpp


def test_auth_service_handles_all_four_commands():
    """AuthService.cpp 应处理全部 4 条 Auth 命令。"""
    cpp = (PROJECT_ROOT / "libraries" / "mus4_auth" / "src" / "AuthService.cpp").read_text(
        encoding="utf-8"
    )
    assert "READ_HW_ID" in cpp
    assert "READ_UID" in cpp
    assert "WRITE_UID" in cpp
    assert "CLEAR_UID" in cpp


def test_auth_service_has_error_codes():
    """AuthService.cpp 应包含全部 5 个错误码（01-05）。"""
    cpp = (PROJECT_ROOT / "libraries" / "mus4_auth" / "src" / "AuthService.cpp").read_text(
        encoding="utf-8"
    )
    assert "ERR:01" in cpp  # unknown command
    assert "ERR:02" in cpp  # invalid argument
    assert "ERR:03" in cpp  # NVS write/erase fail
    assert "ERR:04" in cpp  # NVS read fail
    assert "ERR:05" in cpp  # timeout waiting for argument


def test_auth_service_multi_line_state_machine():
    """AuthService.cpp 应有处理 CMD:WRITE_UID + ARG:... 多行协议的状态机。"""
    cpp = (PROJECT_ROOT / "libraries" / "mus4_auth" / "src" / "AuthService.cpp").read_text(
        encoding="utf-8"
    )
    assert "AUTH_WAIT_ARG" in cpp
    assert "AUTH_ARG_TIMEOUT_MS" in cpp


def test_command_dispatcher_includes_auth_service():
    """CommandDispatcher.cpp 应在 ENABLE_AUTH_SERVICE 下调用 processAuthCommand。"""
    cpp = (PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "CommandDispatcher.cpp").read_text(
        encoding="utf-8"
    )
    assert "processAuthCommand" in cpp


def test_command_dispatcher_header_includes_auth():
    """CommandDispatcher.h 应在 ENABLE_AUTH_SERVICE 下包含 AuthService.h。"""
    hdr = (PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "CommandDispatcher.h").read_text(
        encoding="utf-8"
    )
    assert "AuthService.h" in hdr


def test_auth_library_properties_exists():
    """mus4_auth 的 library.properties 应存在且声明 esp32 架构。"""
    props = (PROJECT_ROOT / "libraries" / "mus4_auth" / "library.properties").read_text(
        encoding="utf-8"
    )
    assert "mus4_auth" in props
    assert "architectures=esp32" in props


def test_handle_serial2_includes_auth_service():
    """MUS4_FW.ino 的 handleSerial2() 应在 ENABLE_AUTH_SERVICE 下调用 processAuthCommand。"""
    ino = (PROJECT_ROOT / "MUS4_FW.ino").read_text(encoding="utf-8")
    assert "processAuthCommand" in ino
    # 验证三路路由结构存在（PING → Auth → ECHO）
    assert 'strncmp(line, "CMD:", 4)' in ino
    assert 'strncmp(line, "ARG:", 4)' in ino
    assert 'strncmp(line, "PING,", 5)' in ino


def test_handle_serial2_parses_host_wifi_responses():
    """handleSerial2() 应解析上位机配网响应 STATUS|/OK|/FAIL| 三路。"""
    ino = (PROJECT_ROOT / "MUS4_FW.ino").read_text(encoding="utf-8")
    assert 'strncmp(line, "STATUS|", 7)' in ino
    assert 'strncmp(line, "OK|", 3)' in ino
    assert 'strncmp(line, "FAIL|", 5)' in ino


def test_update_web_console_server_does_not_read_serial2():
    """updateWebConsoleServer() 不应直接读 Serial2。

    配网响应（STATUS|/OK|/FAIL|）解析由 MUS4_FW.ino 的 handleSerial2() 统一负责，
    Web 侧再读一遍会造成双消费者竞争 + readStringUntil 阻塞。
    """
    cpp = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp").read_text(encoding="utf-8")
    m = re.search(r"void updateWebConsoleServer\(\)\s*\{(.*?)^\}", cpp, re.DOTALL | re.MULTILINE)
    assert m, "未找到 updateWebConsoleServer 函数体"
    body = m.group(1)
    assert "Serial2.readStringUntil" not in body, "updateWebConsoleServer 不应用 readStringUntil 读 Serial2"
    assert "Serial2.available" not in body, "updateWebConsoleServer 不应直接读 Serial2.available（由 handleSerial2 统一消费）"


def test_drift_assist_config_is_persisted_and_exposed_via_web_console():
    """DriftAssist 参数可在 Drifter Console 调整并持久化到 NVS。

    - DriftConfig 结构体、默认值、limits 在 WifiConsoleTypes.h 中定义。
    - RuntimeState 持有 driftConfig。
    - WifiManager 提供 load/save/reset 持久化接口。
    - WebConsoleServer 暴露 /api/drift-config GET/POST/reset。
    - WebConsoleAssets 提供 /drift 调参页面及主页面入口。
    - DriftAssist 暴露 apply_drift_throttle。
    - WebDataPoint 与 /api/data latest 携带漂移遥测字段。
    """
    source = firmware_source_text()
    wifi_types = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "WifiConsoleTypes.h").read_text(encoding="utf-8")
    runtime_state = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "RuntimeState.h").read_text(encoding="utf-8")
    wifi_manager_h = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.h").read_text(encoding="utf-8")
    wifi_manager_cpp = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.cpp").read_text(encoding="utf-8")
    server_cpp = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp").read_text(encoding="utf-8")
    assets_h = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")
    drift_h = (PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "DriftAssist.h").read_text(encoding="utf-8")
    sketch = MUS4_SKETCH.read_text(encoding="utf-8")

    # Config structure and defaults
    assert "struct DriftConfig" in wifi_types
    assert "steeringGyroSign" in wifi_types
    assert "maxYawRate" in wifi_types
    assert "defaultDriftConfig()" in source
    assert "isValidDriftConfig(" in source

    # Runtime state
    assert "DriftConfig driftConfig" in runtime_state

    # Persistence
    assert "void loadDriftConfigPreference()" in wifi_manager_h
    assert "bool saveDriftConfigPreference(const DriftConfig& config)" in wifi_manager_h
    assert "bool resetDriftConfigPreference()" in wifi_manager_h
    assert "MUS4_PREF_DRIFT_STEERING_GYRO_SIGN_KEY" in wifi_manager_cpp
    assert "MUS4_PREF_DRIFT_PULSE_DUTY_KEY" in wifi_manager_cpp

    # HTTP API
    assert "static void handleWifiWebDriftConfig()" in server_cpp
    assert "static void handleWifiWebDriftConfigSet()" in server_cpp
    assert "static void handleWifiWebDriftConfigReset()" in server_cpp
    assert 'wifiWebServer.on("/api/drift-config", HTTP_GET, handleWifiWebDriftConfig)' in server_cpp
    assert 'wifiWebServer.on("/api/drift-config", HTTP_POST, handleWifiWebDriftConfigSet)' in server_cpp
    assert 'wifiWebServer.on("/api/drift-config/reset", HTTP_POST, handleWifiWebDriftConfigReset)' in server_cpp

    # Web UI
    assert "WIFI_WEB_DRIFT_HTML" in assets_h
    assert 'href="/drift"' in assets_h
    assert "function saveDriftConfig()" in assets_h
    assert "function resetDriftConfigToDefault()" in assets_h
    assert "fetch('/api/drift-config'" in assets_h
    assert 'id="driftConfigPanel"' not in assets_h  # 使用独立 /drift 页面，避免破坏主页面结构测试

    # DriftAssist throttle control
    assert "int apply_drift_throttle(int driver_throttle)" in drift_h
    assert "int apply_drift_throttle(int driver_throttle)" in source

    # Telemetry fields
    assert "float driftYawError;" in wifi_types
    assert "float driftSteeringCorrection;" in wifi_types
    assert "int8_t driftThrottleMode;" in wifi_types
    assert "point.driftYawError = drift_yaw_error;" in sketch
    assert "point.driftSteeringCorrection = drift_steering_correction;" in sketch
    assert "point.driftThrottleMode = drift_throttle_mode;" in sketch
    assert '\\"dye\\":' in server_cpp
    assert '\\"dsc\\":' in server_cpp
    assert '\\"dtm\\":' in server_cpp

    # Boot load
    assert "loadDriftConfigPreference();" in sketch
    assert "load_drift_config(wifiRuntime.driftConfig);" in sketch



def test_wifi_sta_history_nvs_keys_and_size_constant():
    history_source = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiStaHistory.cpp").read_text(encoding="utf-8")
    wifi_types = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "WifiConsoleTypes.h").read_text(encoding="utf-8")

    # 容量常量与 NVS 命名空间集中定义在 WifiConsoleTypes.h
    assert "static const uint8_t WIFI_STA_HISTORY_SIZE = 5;" in wifi_types
    assert 'static const char* MUS4_PREF_NAMESPACE = "mus4";' in wifi_types

    # 槽位键数组：sta_h{0..4}s 存 SSID、sta_h{0..4}p 存密码（NVS 键长 <= 15 字符）
    assert "static const char* const WIFI_STA_HISTORY_SSID_KEYS[WIFI_STA_HISTORY_SIZE]" in history_source
    assert "static const char* const WIFI_STA_HISTORY_PASS_KEYS[WIFI_STA_HISTORY_SIZE]" in history_source
    for slot in range(5):
        assert f'"sta_h{slot}s"' in history_source
        assert f'"sta_h{slot}p"' in history_source

    # 持久化与加载都走共享 mus4Prefs 的 "mus4" 命名空间
    assert "mus4Prefs.begin(MUS4_PREF_NAMESPACE, false)" in history_source
    assert "mus4Prefs.begin(MUS4_PREF_NAMESPACE, true)" in history_source

    # loadWifiStaHistory 含旧单槽 sta_ssid/sta_pass → 历史槽 0 迁移逻辑
    assert "MUS4_PREF_STA_ENABLED_KEY" in history_source
    assert "MUS4_PREF_STA_SSID_KEY" in history_source
    assert "MUS4_PREF_STA_PASSWORD_KEY" in history_source
    assert "旧单槽配置迁移" in history_source


def test_wifi_sta_history_module_is_split_from_sketch():
    history_header = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiStaHistory.h").read_text(encoding="utf-8")
    history_source = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiStaHistory.cpp").read_text(encoding="utf-8")
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")

    for declaration in [
        "uint8_t wifiStaHistoryCount();",
        "bool copyWifiStaHistorySsid(uint8_t index, String& ssidOut);",
        "bool findWifiStaHistoryEntry(const String& ssid, String& passwordOut);",
        "int8_t wifiStaHistoryRankOf(const String& ssid);",
        "bool recordWifiStaHistory(const String& ssid, const String& password);",
        "bool removeWifiStaHistoryEntry(const String& ssid);",
        "void clearWifiStaHistory();",
        "void loadWifiStaHistory();",
    ]:
        assert declaration in history_header

    for definition in [
        "uint8_t wifiStaHistoryCount()",
        "bool copyWifiStaHistorySsid(uint8_t index, String& ssidOut)",
        "bool findWifiStaHistoryEntry(const String& ssid, String& passwordOut)",
        "int8_t wifiStaHistoryRankOf(const String& ssid)",
        "bool recordWifiStaHistory(const String& ssid, const String& password)",
        "bool removeWifiStaHistoryEntry(const String& ssid)",
        "void clearWifiStaHistory()",
        "void loadWifiStaHistory()",
    ]:
        assert definition in history_source

    # 主 Sketch 只 include 头文件并调用 API，不承载任何实现
    assert '#include "WifiStaHistory.h"' in sketch_source
    for symbol in [
        "uint8_t wifiStaHistoryCount()",
        "bool copyWifiStaHistorySsid(uint8_t index, String& ssidOut)",
        "bool findWifiStaHistoryEntry(const String& ssid, String& passwordOut)",
        "int8_t wifiStaHistoryRankOf(const String& ssid)",
        "bool recordWifiStaHistory(const String& ssid, const String& password)",
        "bool removeWifiStaHistoryEntry(const String& ssid)",
        "void clearWifiStaHistory()",
        "void loadWifiStaHistory()",
        "struct WifiStaHistoryEntry",
        "persistWifiStaHistory",
        "WIFI_STA_HISTORY_SSID_KEYS",
        "WIFI_STA_HISTORY_PASS_KEYS",
    ]:
        assert symbol not in sketch_source


def test_wifi_sta_history_runtime_state_fields():
    runtime_state = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "RuntimeState.h").read_text(encoding="utf-8")

    assert "bool staHistRetryActive = false;" in runtime_state
    assert "unsigned long staHistRetryDeadlineMs = 0;" in runtime_state
    assert "uint8_t staHistTriedMask = 0;" in runtime_state


def test_wifi_sta_history_sketch_hooks_and_clear_cascade():
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")
    sta_source = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiStaConfig.cpp").read_text(encoding="utf-8")
    manager_header = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.h").read_text(encoding="utf-8")
    manager_source = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.cpp").read_text(encoding="utf-8")

    # setup()：loadWifiStaPreference() 之后加载历史；loop()：updateWifiSta() 之后跑历史重试
    load_pref_idx = sketch_source.find("loadWifiStaPreference();")
    load_hist_idx = sketch_source.find("loadWifiStaHistory();")
    assert -1 < load_pref_idx < load_hist_idx
    update_sta_idx = sketch_source.find("updateWifiSta();")
    update_hist_idx = sketch_source.find("updateWifiStaHistoryRetry();")
    assert -1 < update_sta_idx < update_hist_idx

    # 重试状态机经 WifiManager.h 导出
    assert "void updateWifiStaHistoryRetry();" in manager_header

    # WIFI_STA_CLEAR 级联：clearWifiStaPreference() 内同步清空连接历史
    clear_body = re.search(
        r"bool clearWifiStaPreference\(\)\s*\{(?P<body>.*?)\n\}",
        sta_source,
        re.DOTALL,
    ).group("body")
    assert "clearWifiStaRuntimeStateWithoutDisconnect();" in clear_body
    assert "clearWifiStaHistory();" in clear_body

    # updateWifiSta() 连接成功分支把当前凭据记入历史
    update_sta_body = re.search(
        r"(?:static )?void updateWifiSta\(\)\s*\{(?P<body>.*?)\n\}",
        manager_source,
        re.DOTALL,
    ).group("body")
    assert "recordWifiStaHistory(wifiStaSsid, wifiStaPassword);" in update_sta_body


def test_wifi_sta_history_retry_state_machine_preserves_ap():
    manager_source = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.cpp").read_text(encoding="utf-8")

    retry_body = re.search(
        r"(?:static )?void updateWifiStaHistoryRetry\(\)\s*\{(?P<body>.*?)\n\}",
        manager_source,
        re.DOTALL,
    ).group("body")

    # 异步扫描 → 按历史优先级挑未试过的可见条目 → 复用 applyWifiStaCredentials 重连
    assert "WiFi.scanNetworks(true, true)" in retry_body
    assert "WiFi.scanComplete()" in retry_body
    assert "WiFi.scanDelete()" in retry_body
    assert "copyWifiStaHistorySsid" in retry_body
    assert "findWifiStaHistoryEntry(histSsid, histPassword)" in retry_body
    assert "wifiRuntime.staHistTriedMask" in retry_body
    assert "applyWifiStaCredentials();" in retry_body
    assert "WIFI_STA_HISTORY_RETRY_INTERVAL_MS" in retry_body

    # 重试只换 STA 凭据：不得拆 AP、不得关 Wi-Fi（全仓库 softAPdisconnect(true)
    # 计数仍由 test_soft_ap_disconnect_is_limited_to_explicit_ap_restart 守护）
    assert "WiFi.softAPdisconnect(true)" not in retry_body
    assert "WiFi.mode(WIFI_OFF)" not in retry_body


def test_wifi_sta_history_auth_failed_self_heal_unlocks_slot():
    manager_source = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.cpp").read_text(encoding="utf-8")

    retry_body = re.search(
        r"(?:static )?void updateWifiStaHistoryRetry\(\)\s*\{(?P<body>.*?)\n\}",
        manager_source,
        re.DOTALL,
    ).group("body")

    # 连接失败自愈：已配置凭据连接失败（如 NVS sta_pass 过期/写错，WPA2 密码错误
    # 在 ESP32 上多表现为 timeout 而非 auth_failed），而历史中同一 SSID 存有不同
    # 密码时，清除该槽位已试标记，让重试状态机用历史（最近成功）密码再试一次——
    # 否则开机扫描会把该槽位标为已试，历史回退永远被锁死。
    assert "wifiStaLastError[0] != 0" in retry_body
    assert "wifiStaHistoryRankOf(String(wifiStaSsid))" in retry_body
    assert "findWifiStaHistoryEntry(String(wifiStaSsid), histPassword)" in retry_body
    assert "histPassword != String(wifiStaPassword)" in retry_body
    assert "wifiRuntime.staHistTriedMask &= (uint8_t)~(1u << rank);" in retry_body

    # 有界性守卫：自愈分支必须在 connected 上升沿清掩码逻辑之后、重试窗口判定之前
    mask_clear_idx = retry_body.find("wifiRuntime.staHistTriedMask = 0;")
    self_heal_idx = retry_body.find("wifiStaLastError[0] != 0")
    window_idx = retry_body.find("bool inRetryWindow")
    assert -1 < mask_clear_idx < self_heal_idx < window_idx

    # NVS 凭据自愈：连接成功边沿把验证成功的密码同步回 sta_pass（仅当连上的
    # SSID 与 NVS sta_ssid 相同且密码不一致；回退到其它网络时不触碰 NVS）
    assert "healWifiStaPreferenceAfterConnect();" in retry_body
    heal_body = re.search(
        r"static void healWifiStaPreferenceAfterConnect\(\)\s*\{(?P<body>.*?)\n\}",
        manager_source,
        re.DOTALL,
    ).group("body")
    assert "MUS4_PREF_STA_ENABLED_KEY" in heal_body
    assert "MUS4_PREF_STA_SSID_KEY" in heal_body
    assert "MUS4_PREF_STA_PASSWORD_KEY" in heal_body
    assert "nvsSsid != String(wifiStaSsid)" in heal_body
    assert "nvsPass == String(wifiStaPassword)" in heal_body
    assert "saveWifiStaPreference(String(wifiStaSsid), String(wifiStaPassword))" in heal_body


def test_wifi_sta_history_boot_scan_falls_back_to_history():
    manager_source = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.cpp").read_text(encoding="utf-8")

    setup_body = re.search(
        r"(?:static )?void setupWifiConsole\(\)\s*\{(?P<body>.*?)\n\}",
        manager_source,
        re.DOTALL,
    ).group("body")

    # 开机扫描块：已配置 SSID 不可见（或未配置）时，按历史优先级（槽 0 最近）
    # 挑最佳可见条目接管本次开机连接
    assert "if (wifiStaHistoryCount() > 0)" in setup_body
    assert "staHistBootPicked" in setup_body
    assert "findWifiStaHistoryEntry(histSsid, histPassword)" in setup_body
    assert "wifiStaHistoryRankOf(String(wifiStaSsid))" in setup_body
    assert "STA boot: history slot %u" in setup_body


def test_web_console_wifi_sta_history_api():
    server_source = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp").read_text(encoding="utf-8")

    assert "static void handleWifiWebStaHistory()" in server_source
    assert "static void handleWifiWebStaHistoryDelete()" in server_source

    # 路由注册在 /api/wifi-sta/clear 之后
    clear_idx = server_source.find('wifiWebServer.on("/api/wifi-sta/clear", HTTP_POST, handleWifiWebStaClear)')
    history_idx = server_source.find('wifiWebServer.on("/api/wifi-sta/history", HTTP_GET, handleWifiWebStaHistory)')
    delete_idx = server_source.find('wifiWebServer.on("/api/wifi-sta/history/delete", HTTP_POST, handleWifiWebStaHistoryDelete)')
    assert -1 < clear_idx < history_idx < delete_idx

    # 公开 GET：只输出 rank/ssid/password_set 标志，绝不含密码明文
    history_body = re.search(
        r"static void handleWifiWebStaHistory\(\)\s*\{(?P<body>.*?)\n\}",
        server_source,
        re.DOTALL,
    ).group("body")
    assert '{\\"rank\\":' in history_body
    assert '\\"password_set\\":' in history_body
    assert "wifiStaHistoryCount()" in history_body
    assert "copyWifiStaHistorySsid(slot, ssid)" in history_body
    assert "appendJsonString(response, ssid.c_str())" in history_body
    assert "password.c_str()" not in history_body

    # 删除需认证或 devMode（控制台密码为空时免认证）；只移除历史记录，不动当前连接凭据
    delete_body = re.search(
        r"static void handleWifiWebStaHistoryDelete\(\)\s*\{(?P<body>.*?)\n\}",
        server_source,
        re.DOTALL,
    ).group("body")
    assert "if (!ws.consoleAuthenticated && !ws.devModeEnabled && !isWirelessConsoleAuthDisabled())" in delete_body
    assert "403" in delete_body
    assert '\\"error\\":\\"auth_required\\"' in delete_body
    assert 'wifiWebServer.arg("ssid")' in delete_body
    assert "removeWifiStaHistoryEntry(ssid)" in delete_body
    assert "404" in delete_body
    assert '\\"error\\":\\"not_found\\"' in delete_body
    assert '{\\"deleted\\":true' in delete_body


def test_web_console_wifi_sta_history_ui():
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")

    # STA 弹窗双栏布局：左侧表单列、右侧连接历史列
    assert ".staCols{display:grid;grid-template-columns:1.2fr 1fr;gap:14px;align-items:start}" in assets
    assert 'id="wifiHistoryList"' in assets
    assert 'id="wifiHistoryEmpty"' in assets

    # 历史列表拉取走公开 GET，删除走需认证 POST
    assert "async function refreshWifiHistory()" in assets
    assert "async function deleteWifiHistoryEntry(ssid,isCurrent)" in assets
    assert "fetch('/api/wifi-sta/history')" in assets
    assert "fetch('/api/wifi-sta/history/delete'" in assets

    # v1.8.57：点击历史行回填 SSID+密码（删除按钮 stopPropagation 不触发行点击）
    assert "async function selectWifiHistory(ssid,passwordSet)" in assets
    assert "row.onclick=()=>selectWifiHistory(e.ssid||'',!!e.password_set)" in assets
    assert "ev.stopPropagation();deleteWifiHistoryEntry" in assets
    assert "fetch('/api/wifi-sta/password?ssid='+encodeURIComponent(ssid))" in assets
    # v1.10.6：历史行改为语义化 <button>（宽度 100%、样式重置、圆角 6→8）
    assert ".histRow{display:flex;align-items:center;gap:8px;width:100%;text-align:left;margin-top:4px;padding:6px 8px;background:var(--card);border:1px solid var(--line);border-radius:8px;color:var(--ink);font-family:inherit;cursor:pointer}" in assets

    # i18n 补丁式追加：6 个键各有中英文文案
    for key in [
        "wifi.historyTitle",
        "wifi.historyEmpty",
        "wifi.historyDeleteConfirm",
        "wifi.historyKeepCurrentNote",
        "wifi.historyDelete",
        "wifi.historyFill",
    ]:
        assert f"I18N.zh['{key}']" in assets
        assert f"I18N.en['{key}']" in assets


def test_web_console_mute_toggle_button_ui():
    """v1.7.45：Web Console 头部新增静音切换按钮（muteToggle），SVG 双图标
    （icoSound / icoMute）随静音态切换显隐，aria-label 走 i18n（mute.title），
    前端经 /api/mute 拉取/切换静音状态并渲染按钮。"""
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")

    # 头部按钮：全页面仅一处，aria-label 走 i18n
    assert assets.count('id="muteToggle"') == 1
    assert 'data-i18n-aria="mute.title"' in assets

    # 图标显隐 CSS：静音态显示 icoMute、隐藏 icoSound
    assert ".muteButton{" in assets
    assert ".muteButton.muted .icoMute{display:block}" in assets
    assert ".muteButton.muted .icoSound{display:none}" in assets
    # v1.8.16：静音键形态统一为 32×32 圆形图标按钮，深色样式与旁边主题按钮逐值一致
    assert ".muteButton{display:inline-flex;align-items:center;justify-content:center;margin-left:auto;width:32px;height:32px;min-width:0;padding:0;border-radius:9999px;background:var(--card);border:1px solid var(--line2);box-shadow:inset 0 0 0 1px var(--line);color:var(--inkPill);cursor:pointer}" in assets
    assert ".muteButton:hover{color:var(--ink)}" in assets
    assert ".muteButton.muted{background:var(--accentSoft);border-color:var(--accentFill);box-shadow:inset 0 0 0 1px var(--accentFill);color:var(--accentFill)}" in assets

    # i18n 文案：中英文各一条
    assert "'mute.title':'静音'" in assets
    assert "'mute.title':'Mute'" in assets

    # 前端逻辑：静音状态、渲染、初始化与切换
    assert "let uiMuted=false;" in assets
    assert "function renderMuteButton()" in assets
    assert "async function initMute()" in assets
    assert "async function toggleMute()" in assets
    # v1.8.26：内嵌时经 postMessage 即时接收 DD 静音切换，不等 5s 轮询/刷新
    assert "dd-console-mute-changed" in assets
    assert "window.addEventListener('message',function(e)" in assets
    assert "uiMuted=!!d.muted;renderMuteButton()" in assets

    # 启动链：initLanguage()（v1.7.46 起取代直接 applyLanguage）后接 initMute()
    assert "initLanguage();initMute();" in assets


def test_web_console_led_blink_tabs_restored():
    """Issue #256（v1.10.38）：恢复 DC 顶栏 LED 闪烁颜色 RGB 切换按钮（v1.8.11 曾按
    Issue #107 删除）。静音键右、主题切换左恢复 #ledBlinkTabs 红/绿/蓝三选胶囊
    （红 #ff453a、绿 #30d158、蓝 #0a84ff，走 iOS 主题变量 --bad/--ok/--accentFill），
    三个选项可独立勾选；选择经 /api/led-blink 读写并 NVS 持久化（webui/ledblink，
    UChar 0-7，缺省 7 三色全选），重启保持。"""
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")
    server = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp").read_text(encoding="utf-8")
    pref = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "LedBlinkPreference.cpp").read_text(encoding="utf-8")
    pref_h = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "LedBlinkPreference.h").read_text(encoding="utf-8")
    mixer = (PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "ControlMixer.cpp").read_text(encoding="utf-8")
    led = (PROJECT_ROOT / "libraries" / "mus4_ui" / "src" / "LedStatus.cpp").read_text(encoding="utf-8")
    sketch = (PROJECT_ROOT / "MUS4_FW.ino").read_text(encoding="utf-8")

    # 头部多选按钮：全页面仅一处，位于静音键右边、语言单按钮左边
    assert assets.count('id="ledBlinkTabs"') == 1
    assert assets.index('id="muteToggle"') < assets.index('id="ledBlinkTabs"')
    assert assets.index('id="ledBlinkTabs"') < assets.index('data-i18n-aria="language.title"')

    # 三个颜色选项：位掩码 data-color 1/2/4，点击取反勾选，文案走 i18n
    assert 'data-color="1" onclick="toggleLedBlinkColor(1)" data-i18n="led.red"' in assets
    assert 'data-color="2" onclick="toggleLedBlinkColor(2)" data-i18n="led.green"' in assets
    assert 'data-color="4" onclick="toggleLedBlinkColor(4)" data-i18n="led.blue"' in assets
    for text in ["'led.title':'闪烁颜色'", "'led.red':'红'", "'led.green':'绿'", "'led.blue':'蓝'",
                 "'led.title':'Blink colors'", "'led.red':'Red'", "'led.green':'Green'", "'led.blue':'Blue'"]:
        assert text in assets

    # 前端逻辑：状态、渲染、初始化与切换（多选用异或取反位），走 /api/led-blink
    assert "let uiLedBlinkMask=7;" in assets
    assert "function renderLedBlinkTabs()" in assets
    assert "async function initLedBlink()" in assets
    assert "async function toggleLedBlinkColor(bit)" in assets
    assert "uiLedBlinkMask^bit" in assets
    assert "fetch('/api/led-blink'" in assets
    assert "style.borderRadius" in assets
    assert "style.boxShadow" in assets
    # 容器总高与语言/主题切换键一致：box-sizing:border-box 固定 34px，内边距上下各 4px
    # v1.10.39：分段填满外层胶囊——去掉 4px/2px 内边距与内嵌 hairline，overflow:hidden 让颜色顶到胶囊内沿
    assert "#ledBlinkTabs{display:inline-flex;align-items:center;gap:2px;background:var(--card);border:1px solid var(--line2);border-radius:999px;padding:0;height:34px;box-sizing:border-box;overflow:hidden}" in assets
    assert "cursor:pointer;position:relative;z-index:0}" in assets
    # v1.10.38 修正：文字在按钮内垂直/水平居中；v1.10.39 按钮 height:100% 填满 34px 容器；点击/键盘聚焦不再出现蓝色 accent 方框
    assert "display:inline-flex;align-items:center;justify-content:center;padding:0 10px;height:100%" in assets
    assert "#ledBlinkTabs button:focus,#ledBlinkTabs button:focus-visible{outline:none}" in assets
    # 三个选项选中框各着各色（iOS 主题变量红 --bad、绿 --ok、蓝 --accentFill），悬停提亮
    assert '#ledBlinkTabs button[data-color="1"].active{background:var(--bad)}' in assets
    assert '#ledBlinkTabs button[data-color="2"].active{background:var(--ok)}' in assets
    assert '#ledBlinkTabs button[data-color="4"].active{background:var(--accentFill)}' in assets
    assert '#ledBlinkTabs button[data-color="1"].active:hover{background:#ff7069}' in assets
    assert '#ledBlinkTabs button[data-color="2"].active:hover{background:#5eea82}' in assets
    assert '#ledBlinkTabs button[data-color="4"].active:hover{background:#409cff}' in assets
    assert "const LED_BLINK_TAB_COLORS={1:'#ff453a',2:'#30d158',4:'#0a84ff'};" in assets
    assert "const sh=[],c=LED_BLINK_TAB_COLORS[b.dataset.color]||'#0a84ff'" in assets
    # 深浅主题适配：按钮选中色全部走 CSS 变量，不出现元素级浅色覆盖
    assert 'html[data-theme="light"] #ledBlinkTabs' not in assets

    # 启动链：initLanguage() 后接 initMute()、initLedBlink()、initTheme()
    assert "initLanguage();initMute();initLedBlink();initTheme();" in assets

    # 路由注册：GET 查询、POST 设置
    assert 'wifiWebServer.on("/api/led-blink", HTTP_GET, handleWifiWebLedBlinkGet);' in server
    assert 'wifiWebServer.on("/api/led-blink", HTTP_POST, handleWifiWebLedBlinkSet);' in server
    assert '#include "LedBlinkPreference.h"' in server
    assert "getLedBlinkMask()" in server
    assert "saveLedBlinkPreference(" in server
    assert "handleWifiWebLedBlinkGet" in server
    assert "handleWifiWebLedBlinkSet" in server
    # 失败/中止清理必须停止 OTA 故障灯效，避免停在最后一色（用户反馈红色常亮）
    reset_fn = re.search(r"void resetOtaAfterFailedUpload\(\)\s*\{(?P<body>.*?)\n\}", server, re.DOTALL).group("body")
    assert "stopLedOtaGlitch();" in reset_fn

    # 固件启动链：include + setup() 加载
    assert '#include "LedBlinkPreference.h"' in sketch
    assert "loadLedBlinkPreference();" in sketch

    # NVS 持久化：Preferences 命名空间 "webui"、键 "ledblink"（UChar 0-7），缺省 7 全选
    assert "#include <Preferences.h>" in pref
    assert 'prefs.begin("webui", true)' in pref
    assert 'prefs.begin("webui", false)' in pref
    assert 'prefs.getUChar("ledblink", 7)' in pref
    assert "ledBlinkMask = mask;" in pref

    # 头文件 API 与空闲闪烁消费方保持
    assert "void loadLedBlinkPreference();" in pref_h
    assert "bool saveLedBlinkPreference(uint8_t mask);" in pref_h
    assert "uint8_t getLedBlinkMask();" in pref_h
    assert '#include "LedBlinkPreference.h"' in mixer
    assert "getLedBlinkMask()" in mixer
    assert "applyLedBlinkMask(mask)" in mixer
    assert "void applyLedBlinkMask(uint8_t mask)" in led


def test_web_console_launcher_links_follow_host_ip():
    """Issue #262：DC 顶栏 Donkey/DonkeyDrifter 入口默认 tony007.local；
    /api/status 上报合法 host_ip 后同步改为 http://<host_ip>:8090/...，
    避免手机 mDNS 解析失败时入口不可用。"""
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")

    assert 'href="http://tony007.local:8090/"' in assets
    assert 'href="http://tony007.local:8090/launch/drive"' in assets
    assert "function _applyLauncherLinks(ip)" in assets
    assert "_applyLauncherLinks(m[1])" in assets
    assert "_applyLauncherStatus(t)" in assets
    assert "ip==='0.0.0.0'" in assets
    assert "getElementById('enterDonkeyBtn')" in assets
    assert "getElementById('enterDonkeyDrifterBtn')" in assets
    assert "d.href=base+'/'" in assets
    assert "t.href=base+'/launch/drive'" in assets


def test_web_console_mute_api_persists_nvs_preference():
    """v1.7.45：/api/mute GET/POST 端点读写静音状态，静音偏好经 Preferences
    持久化到 NVS 命名空间 "webui"、键 "muted"（UChar 0/1）。
    v1.7.48：状态与持久化上移到 mus4_core 的 MutePreference（全系统唯一静音
    数据源，蜂鸣器等发声方共享同一闸门），WebConsoleServer 只保留调用核心
    API 的薄处理器。"""
    server = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp").read_text(encoding="utf-8")
    pref = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "MutePreference.cpp").read_text(encoding="utf-8")

    # 路由注册：GET 查询、POST 设置
    assert 'wifiWebServer.on("/api/mute", HTTP_GET, handleWifiWebMuteGet);' in server
    assert 'wifiWebServer.on("/api/mute", HTTP_POST, handleWifiWebMuteSet);' in server

    # 薄处理器：读写都委托 mus4_core 的 MutePreference API，本地不再镜像状态
    assert '#include "MutePreference.h"' in server
    assert "isSystemMuted()" in server
    assert "saveMutePreference(" in server
    assert "webUiMuted" not in server
    assert "loadWebUiMutePreference" not in server

    # NVS 持久化：Preferences 命名空间 "webui"、键 "muted"（UChar 0/1），缺省不静音
    assert "#include <Preferences.h>" in pref
    assert "static bool systemMuted = false;" in pref
    assert 'prefs.begin("webui", true)' in pref
    assert 'prefs.begin("webui", false)' in pref
    assert 'prefs.getUChar("muted", 0)' in pref
    assert 'prefs.putUChar("muted", muted ? 1 : 0)' in pref


def test_web_console_language_api_persists_nvs_preference():
    """v1.7.46：/api/language GET/POST 端点读写界面语言，语言偏好经 Preferences
    持久化到 NVS 命名空间 "webui"、键 "lang"（String），非法值 400 invalid_value。
    v1.7.68：取值扩展为三态 "auto"/"zh"/"en"，缺省 "auto"（跟随浏览器语言，
    由页面端 navigator.language 解析），显式 zh/en 覆盖自动检测并跨重启保持。"""
    server = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp").read_text(encoding="utf-8")

    # 路由注册：GET 查询、POST 设置
    assert 'wifiWebServer.on("/api/language", HTTP_GET, handleWifiWebLanguageGet);' in server
    assert 'wifiWebServer.on("/api/language", HTTP_POST, handleWifiWebLanguageSet);' in server

    # NVS 持久化：Preferences 命名空间 "webui"、键 "lang"（String），缺省 auto
    assert 'static String webUiLang = "auto";' in server
    assert "static void loadWebUiLanguagePreference()" in server
    assert "static bool saveWebUiLanguagePreference(const String& lang)" in server
    assert 'prefs.getString("lang", "auto")' in server
    assert 'prefs.putString("lang", lang)' in server
    assert 'loadWebUiLanguagePreference();' in server

    # 非法值与错误路径与 mute 同款：缺参/非法 400 invalid_value、写失败 500
    assert 'return lang == "zh" || lang == "en" || lang == "auto";' in server
    assert server.count('\\"error\\":\\"invalid_value\\"') >= 4


def test_web_console_language_auto_detects_browser_language():
    """v1.7.68：设备语言偏好缺省 "auto" 时，四个页面启动后经 navigator.language
    自动选择界面语言（zh 开头→中文，其余→英文），检测结果写入 localStorage 作
    离线兜底；用户手动切换语言仍 POST 显式 zh/en 持久化，覆盖自动检测。
    v1.8.61：三主切片（CONSOLE/JUDGE/DRIFT）initLanguage 改「同步先应用+后台对齐」——
    auto 语义保留：同步段 localStorage 无缓存时即 detectBrowserLanguage() 兜底，
    后台对齐段服务器 auto 偏好仍映射浏览器检测并在差异时 writeStoredLanguage 持久化；
    UPDATE 页保留旧内联形式。"""
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")

    detect = "function detectBrowserLanguage(){try{return String(navigator.language||'').toLowerCase().indexOf('zh')===0?'zh':'en'}catch(e){return 'zh'}}"
    auto_branch_legacy = "else if(j&&j.lang==='auto'){lang=detectBrowserLanguage();writeStoredLanguage(lang)}"
    auto_branch_align = "else if(j.lang==='auto')srv=detectBrowserLanguage();"
    # 主控制台 + JUDGE/DRIFT/UPDATE 四个页面均为自包含 i18n 核心，逐页断言
    assert assets.count(detect) == 4
    assert assets.count(auto_branch_legacy) == 1  # 仅 UPDATE 页保留旧内联形式
    assert assets.count(auto_branch_align) == 3  # CONSOLE/JUDGE/DRIFT 后台对齐段
    # 三主切片同步段：localStorage 无缓存时不等网络、直接浏览器检测兜底
    assert assets.count("if(!lang)lang=detectBrowserLanguage();") == 3

    # 主控制台：手动切换仍显式持久化 zh/en（覆盖 auto），不受自动检测影响
    console = _page_region(assets, "WIFI_WEB_CONSOLE_HTML")
    assert "fetch('/api/language?lang='+uiLang,{method:'POST'})" in console
    assert "function setLanguage(lang)" in console


def test_firmware_version_bumped_to_v1_7_47_for_help_modal_donkeydrifter_layout():
    """v1.7.47：Web Console 功能说明弹窗完全模仿 DonkeyDrifter（右下角锚定 + 功能分类小标题 + 幽灵关闭按钮）随版本号 v1.7.47 发布。

    发布标记只校验 CHANGELOG 历史条目，不钉死 build_info 当前版本（否则每次发新版都误红）。"""
    changelog = CHANGELOG.read_text(encoding="utf-8")

    assert "## 2026-08-08 v1.7.47" in changelog


def test_buzzer_mute_gate_blocks_all_sounds():
    """v1.7.48：蜂鸣器全局静音闸门——静音时 startMelody() 拒绝启动任何旋律
    （模式切换、Park 锁/解锁、Wi-Fi AP 启动/关闭、STA 连接/断开提示音全覆盖，
    含开机 AP 启动音）；update() 检测到播放中被静音立即停音并复位状态机。"""
    buzzer = (PROJECT_ROOT / "libraries" / "mus4_ui" / "src" / "Buzzer.cpp").read_text(encoding="utf-8")

    assert '#include "MutePreference.h"' in buzzer

    # startMelody 开头：静音即直接返回，一切旋律（含开机音）不得启动
    start = buzzer.index("void Buzzer::startMelody")
    gate = buzzer.index("if (isSystemMuted()) return;", start)
    assert gate - start < 400

    # update()：播放中被静音 → 立即停音并复位播放状态
    update = buzzer.index("void Buzzer::update()")
    update_body = buzzer[update:update + 500]
    assert "if (isSystemMuted())" in update_body
    assert "stopTone();" in update_body
    assert "_playing = false;" in update_body


def test_mute_preference_loaded_before_wifi_setup():
    """v1.7.48：静音偏好必须在 setupWifiConsole() 之前加载——AP 启动提示音
    在 Wi-Fi 初始化期间播放，加载晚了开机音就关不掉。"""
    sketch = (PROJECT_ROOT / "MUS4_FW.ino").read_text(encoding="utf-8")

    assert '#include "MutePreference.h"' in sketch
    assert "loadMutePreference();" in sketch
    assert sketch.index("loadMutePreference();") < sketch.index("setupWifiConsole();")


def test_firmware_version_bumped_to_v1_7_48_for_mute_function():
    """v1.7.48：静音按钮落地实际静音功能（蜂鸣器全局静音闸门 + 开机前加载偏好，
    静音选择 NVS 持久化、关机重启后恢复）随版本号 v1.7.48 发布。

    发布标记只校验 CHANGELOG 历史条目，不钉死 build_info 当前版本（否则每次发新版都误红）。"""
    changelog = CHANGELOG.read_text(encoding="utf-8")

    assert "## 2026-08-08 v1.7.48" in changelog


def _page_region(assets, marker):
    start = assets.index(f"static const char {marker}[] PROGMEM")
    return assets[start:assets.index(')rawliteral";', start)]


def _page_i18n_keys(page, lang):
    keys = set(re.findall(rf"I18N\.{lang}\['([^']+)'\]", page))
    marker = f"{lang}:{{"
    if marker in page:
        block = page.split(marker, 1)[1]
        block = block.split("en:{")[0] if lang == "zh" else block.split("}}")[0]
        keys |= set(re.findall(r"'([a-z]+\.[A-Za-z.]+)':", block))
    return keys


def test_web_console_sub_pages_follow_device_language():
    """JUDGE/DRIFT/UPDATE 三个子页面与主控制台共享语言偏好：各页内嵌自包含
    i18n 核心（localStorage 键 mus4.ui.lang + 启动时 GET /api/language 恢复设备
    语言），zh/en 字典键完全对齐且各页键统一前缀（judge./drift./ota.）。
    各页头部另有语言切换按钮 #langToggle（toggleLanguage→setLanguage 写回设备偏好，
    POST /api/language），主题/语言按钮 aria 用共享键 theme.title/language.title。"""
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")

    for marker, prefix in [
        ("WIFI_WEB_JUDGE_HTML", "judge."),
        ("WIFI_WEB_DRIFT_HTML", "drift."),
        ("WIFI_WEB_UPDATE_HTML", "ota."),
    ]:
        page = _page_region(assets, marker)
        assert "const LANG_STORAGE_KEY='mus4.ui.lang'" in page
        assert "async function initLanguage()" in page
        assert "fetch('/api/language'" in page
        assert "function applyLanguage(lang)" in page
        assert "function detectBrowserLanguage()" in page
        assert "j.lang==='auto'" in page
        assert page.count("initLanguage()") == 2, f"{marker} initLanguage 应恰好 1 定义 + 1 调用"
        assert 'id="langToggle"' in page, f"{marker} 应带语言切换按钮"
        assert "function toggleLanguage()" in page, f"{marker} 缺少 toggleLanguage"
        assert "function setLanguage(" in page, f"{marker} 缺少 setLanguage（写回设备偏好）"

        zh_keys = _page_i18n_keys(page, "zh")
        en_keys = _page_i18n_keys(page, "en")
        assert zh_keys, f"{marker} 缺少 zh 字典"
        assert zh_keys == en_keys, f"{marker} zh/en 键不对齐: {zh_keys ^ en_keys}"
        # 子页头部主题/语言切换按钮的 aria 文案用共享键 theme.title/language.title，放行 theme./language. 前缀；
        # v1.10.0 起 uiStyle.* 切换器词条随座舱象限移除，不再放行
        assert all(
            k.startswith(prefix)
            or k.startswith("theme.") or k.startswith("language.")
            for k in zh_keys
        ), f"{marker} 存在非 {prefix}/theme./language. 前缀键"


def test_web_console_language_switch_rerenders_joystick_cal_status():
    """主控制台切换语言时，手柄校准实时读数（方向/油门）等动态文案必须立即重渲染，
    不能停留在旧语言；静态默认文本为中文快照（默认中文界面）。"""
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")

    apply_body = re.search(
        r"function applyLanguage\(lang\)\{(?P<body>.*?)\}\n",
        assets,
        re.DOTALL,
    ).group("body")
    assert "refreshJoystickCalStatus()" in apply_body
    assert "方向: -- / -- / -- | 油门: -- / -- / --" in assets


def test_web_console_theme_toggle():
    """Issue #93（v1.8.3）：DC 深浅切换改为静音式单图标按钮 #themeToggle
    （形态与位置参照静音按钮 #muteToggle）：单击在深色 ↔ 浅色间来回切换，
    图标反映当前生效主题（深色显月亮，浅色显太阳，由 html[data-theme] 驱动）。
    默认跟随浏览器 prefers-color-scheme：用户从未手动点过 = 'auto'，
    浏览器切换深浅时实时跟随；手动单击只改内存态 uiTheme，不写任何
    localStorage / sessionStorage，刷新即重置为跟随系统。
    原 #themeTabs 三态按钮组（auto/dark/light）已移除，auto 态由
    "未手动切换 = 跟随浏览器"等效替代，renderThemeTabs 等死代码一并清理；
    <head> 内防闪烁内联脚本避免首帧闪深色（不读存储、直接跟随系统）。"""
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")

    # 头部主题单按钮：主控制台页面仅一处（漂移调参页 v1.8.36 曾加同名按钮，v1.8.39 已删除、改为完全跟随控制台主题），位于中英文切换键左边
    console_page = _page_region(assets, "WIFI_WEB_CONSOLE_HTML")
    assert console_page.count('id="themeToggle"') == 1
    assert assets.index('id="themeToggle"') < assets.index('data-i18n-aria="language.title"')

    # 单图标按钮：形态参照 #muteToggle（单图标 + 单击切换），太阳/月亮双图标
    assert '<button type="button" id="themeToggle" class="themeButton" onclick="toggleTheme()"' in assets
    assert 'data-i18n-aria="theme.title"' in assets
    assert 'class="icoMoon"' in assets
    assert 'class="icoSun"' in assets

    # CSS：v1.8.4 起与 DD 主题按钮逐值一致（DD Tailwind 类经 theme-mus4.css /
    # theme-light.css 重映射后的实际渲染值）：32×32 圆形、深色 #111820 背景 +
    # #344154 边框 + #2b3441 内描边、浅色 #f4f6f9/#ccd5df/#d5dce4；
    # 图标色深色 #b9c5d3（hover #e8edf2）、浅色 #3f4f63（hover #1a2330）
    assert ".themeButton{display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;min-width:0;padding:0;border-radius:9999px;background:var(--card);border:1px solid var(--line2);box-shadow:inset 0 0 0 1px var(--line);color:var(--inkPill);cursor:pointer}" in assets
    assert ".themeButton:hover{color:var(--ink)}" in assets
    assert ".themeButton .icoSun{display:none}" in assets
    assert 'html[data-theme="light"] .themeButton .icoSun{display:block}' in assets
    assert 'html[data-theme="light"] .themeButton .icoMoon{display:none}' in assets
    assert 'html[data-theme="light"] .themeButton{background:#f4f6f9;border-color:#ccd5df;box-shadow:inset 0 0 0 1px #d5dce4}' in assets
    assert 'html[data-theme="light"] .themeButton{color:#3f4f63}' in assets
    assert 'html[data-theme="light"] .themeButton:hover{color:#1a2330}' in assets
    # 图标换 lucide Moon/Sun（与 DD/D 启动页相同路径数据）
    assert '<g class="icoMoon"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></g>' in assets
    assert '<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/>' in assets

    # 三态按钮组及其代码彻底移除，无死代码残留
    assert "themeTabs" not in assets
    assert "themeSwitch" not in assets
    assert "renderThemeTabs" not in assets
    assert "theme.auto" not in assets
    assert "theme.light" not in assets
    assert "theme.dark" not in assets

    # i18n 文案：仅保留 aria 标题键，中英文各一条
    for text in ["'theme.title':'主题'", "'theme.title':'Theme'"]:
        assert text in assets

    # 前端逻辑：状态、渲染、初始化与切换，仅内存态、不写任何存储
    assert "const THEME_STORAGE_KEY='mus4.ui.theme'" not in assets
    assert "function readStoredTheme()" not in assets
    assert "function writeStoredTheme(theme)" not in assets
    assert "localStorage.getItem('mus4.ui.theme')" not in assets
    assert "let uiTheme='auto'" in assets
    # 单击切换：在当前生效主题（resolvedTheme）的深/浅反向间来回切换（仅内存、不持久化）
    assert "function toggleTheme(){setTheme(resolvedTheme()==='light'?'dark':'light')}" in assets
    assert "function setTheme(theme){uiTheme=theme;applyTheme()}" in assets
    assert "function readUrlTheme(){try{const m=/[?&]theme=(light|dark)(?:&|$)/.exec(window.location.search);if(m)return m[1]}catch(e){}return null}function initTheme(){uiTheme=readUrlTheme()||'auto';applyTheme();try{const mq=window.matchMedia('(prefers-color-scheme: light)');const onThemeChange=()=>{if(uiTheme==='auto')applyTheme()};if(mq.addEventListener)mq.addEventListener('change',onThemeChange);else if(mq.addListener)mq.addListener(onThemeChange)}catch(e){}}" in assets
    assert "initTheme();" in assets

    # 跟随系统：'auto' 经 matchMedia 解析（matchMedia 不可用/异常时回退 dark），显式 light/dark 原样返回
    assert "function systemTheme(){try{return window.matchMedia&&window.matchMedia('(prefers-color-scheme: light)').matches?'light':'dark'}catch(e){return 'dark'}}" in assets
    assert "function resolvedTheme(){return uiTheme==='auto'?systemTheme():(uiTheme==='light'?'light':'dark')}" in assets

    # 系统主题 change 监听：仅 'auto' 时实时重应用；新内核 addEventListener，老内核回退 addListener
    assert "const mq=window.matchMedia('(prefers-color-scheme: light)')" in assets
    assert "if(uiTheme==='auto')applyTheme()" in assets
    assert "mq.addEventListener('change',onThemeChange)" in assets
    assert "mq.addListener(onThemeChange)" in assets

    # 防闪烁：<head> 内第一个 <style> 之前的内联脚本，直接按 matchMedia 预置 data-theme（不读任何存储，刷新即重新跟随系统）；
    # v1.10.0：data-ui 预置随座舱象限移除——残留 ?ui=cockpit 与 localStorage mus4.ui.style 旧键被静默忽略，渲染恒为 Apple
    assert "<script>try{let t=window.matchMedia('(prefers-color-scheme: light)').matches?'light':'dark';document.documentElement.dataset.theme=t}catch(e){}</script>" in assets
    assert "mus4.ui.style" not in assets and "dataset.ui" not in assets and "data-ui" not in assets
    assert assets.index("<title>Drifter Console</title>") < assets.index("window.matchMedia('(prefers-color-scheme: light)')")
    assert assets.index("window.matchMedia('(prefers-color-scheme: light)')") < assets.index("<style>")


def test_ota_glitch_led_effect():
    """OTA 固件传输期间状态灯随机乱闪（故障灯效）：灭/红/绿/蓝随机颜色 +
    30-120ms 随机间隔。HTTP /update 与 ArduinoOTA 两条通道都挂载——上传期间
    主循环（及 scanLEDToggle）阻塞在传输 handler 里，灯效必须由上传回调直接
    驱动；传输结束（成功/失败/中止）清 toggleActive，ControlMixer 下一循环
    自动恢复正常状态指示。"""
    led_h = (PROJECT_ROOT / "libraries" / "mus4_ui" / "src" / "LedStatus.h").read_text(encoding="utf-8")
    led = (PROJECT_ROOT / "libraries" / "mus4_ui" / "src" / "LedStatus.cpp").read_text(encoding="utf-8")
    server = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp").read_text(encoding="utf-8")
    sketch = (PROJECT_ROOT / "MUS4_FW.ino").read_text(encoding="utf-8")

    # API 声明与实现
    for decl in ["void startLedOtaGlitch();", "void scanLedOtaGlitch();", "void stopLedOtaGlitch();"]:
        assert decl in led_h
    # 随机颜色：灭/红/绿/蓝四态；随机间隔 30-120ms
    assert "{CRGB::Black, CRGB::Red, CRGB::Green, CRGB::Blue}" in led
    assert "random(0, 4)" in led
    assert "random(30, 121)" in led
    # 结束时归还状态灯：清 toggle 状态，ControlMixer 下一 loop 重应用
    stop_fn = led[led.index("void stopLedOtaGlitch()"):]
    assert "toggleActive = false;" in stop_fn

    # HTTP /update 通道：开始传输启动灯效、每写一块推进一步、END/ABORTED 停止
    assert '#include "LedStatus.h"' in server
    upload_fn = server[server.index("static void handleWifiWebUpdateUpload()"):]
    assert upload_fn.index("startLedOtaGlitch();") < upload_fn.index("UPLOAD_FILE_WRITE")
    assert upload_fn.index("scanLedOtaGlitch();") > upload_fn.index("UPLOAD_FILE_WRITE")
    assert upload_fn.count("stopLedOtaGlitch();") == 2  # UPLOAD_FILE_END 与 UPLOAD_FILE_ABORTED

    # ArduinoOTA 通道：onStart/onProgress 驱动，onEnd/onError 停止
    assert sketch.index("ArduinoOTA.onStart") < sketch.index("startLedOtaGlitch();") < sketch.index("ArduinoOTA.onEnd")
    onprogress_fn = sketch[sketch.index("ArduinoOTA.onProgress"):]
    assert "scanLedOtaGlitch();" in onprogress_fn

    # 成功后跨重启延续：HTTP restart 前与 ArduinoOTA onEnd 都写 RTC 标记
    assert "RTC_DATA_ATTR" in led
    assert "void markLedOtaGlitchAfterReboot()" in led
    assert "bool takeLedOtaGlitchAfterReboot()" in led
    post_fn = server[server.index("static void handleWifiWebUpdatePost()"):]
    assert post_fn.index("markLedOtaGlitchAfterReboot();") < post_fn.index("ESP.restart();")
    onend_fn = sketch[sketch.index("ArduinoOTA.onEnd"):sketch.index("ArduinoOTA.onProgress")]
    assert "markLedOtaGlitchAfterReboot();" in onend_fn
    assert sketch.count("stopLedOtaGlitch();") == 3  # ArduinoOTA onEnd/onError + loop() 蜂鸣器播完判停

    # 重启后：setup() 自检后取标记、以"等蜂鸣器"模式重启乱闪；loop() 播完判停（800ms 宽限）
    assert "void startLedOtaGlitchUntilBuzzerIdle()" in led
    assert "bool isLedOtaGlitchActive()" in led
    assert "bool ledOtaGlitchWaitsForBuzzer()" in led
    assert sketch.index("takeLedOtaGlitchAfterReboot()") > sketch.index("runLedPowerOnSelfTest();")
    assert "startLedOtaGlitchUntilBuzzerIdle();" in sketch
    loop_fn = sketch[sketch.index("void loop()"):]
    assert "buzzer.isPlaying()" in loop_fn
    assert ">= 800" in loop_fn
    # 乱闪期间正常状态机静默：setLEDColor/setLEDToggle×2/scanLEDToggle 四处 early-return 屏蔽
    assert led.count("if (isLedOtaGlitchActive())") == 4
    assert "stopLedOtaGlitch();" in sketch[sketch.index("ArduinoOTA.onError"):]
    # 上电自检 3 秒期间保持驱动蜂鸣器，避免开机旋律第一个音符被阻塞拖长
    assert "buzzer.update();" in led
    assert "delaySelfTestHold(3000)" in led
    # v1.7.53：自检改为 RGB 三通道齐亮（白色）常亮 3 秒，不再红绿蓝轮流各 1 秒
    assert "setLEDColor(CRGB::White);" in led
    assert "CRGB::Red);\n    delaySelfTestHold" not in led


def test_web_console_header_entry_buttons():
    """v1.7.54 新增"进入 Donkey" / "进入 DonkeyDrifter"两个入口按钮；
    v1.7.56 为两个按钮接上 onclick 跳转；
    v1.7.57 改为动态获取 host_ip（从 /api/status 解析），不再硬编码 IP；
    v1.7.59 "进入 Donkey"按钮 D 大写；enterDonkeyDrifter 改为 GET /launch/drive 新标签页打开。
    v1.7.60 修复 Safari 弹窗拦截：页面加载时预取 host_ip 缓存到 _launcherIp，
    按钮点击时同步调用 window.open，不再在 async 函数内 await 后开新标签。
    v1.7.61 改用 <a target="_blank"> 原生链接替代 window.open，彻底解决 Safari 弹窗拦截。
    v1.7.70 "进入"改名"打开"（en Enter→Open）；DonkeyDrifter 右侧新增"打开 Kimi Code Web"
    占位按钮（功能预留，无 href/onclick）。
    v1.7.74 "打开 Kimi Code Web"接功能：沿用 _launcherIp，POST :8090/api/launch/kimi-code-web，
    AbortController 120s 超时，同步上下文先开 about:blank 句柄，成功后导航、失败关闭。
    v1.7.76 三个入口按键高度由 24px 提至 34px（与 DD 侧"打开"按键对齐），
    通过专属规则 #enterDonkeyBtn,#enterDonkeyDrifterBtn,#openKimiCodeWebBtn{height:34px}
    覆盖，.otaButton 基础规则保持 24px。
    v1.7.79 该规则扩展选择器追加 .headerRow .otaLink .otaButton（头部 OTA 按钮同高 34px），
    并新增 #devModeToggle scoped 规则把 DEV 开关轨道加高至 34px。
    v1.7.80 OTA 按钮与 DEV 开关按原比例加宽（OTA 字号 16px/内边距 14px；开关 62×34px、位移 28px），
    开关旁 "DEV ON/OFF" 文字删除，"DEV" 写到滑珠上。
    v1.8.24 OTA 改为 .otaLink 文字胶囊、DEV 改为 #devModeToggle 文字胶囊（DD 同款），
    滑珠 / .otaButton / devModeCheck 全部移除。
    v1.7.90 三个入口按键显示文案去掉"打开 "/"Open "前缀（zh/en 同步），
    按钮 id、href/onclick 跳转与其它词条均不变。
    v1.8.7 Kimi Code Web 右侧新增"打开 DeepSeek Harness"按钮（#openDshBtn），
    沿用 _launcherIp，POST :8090/api/launch/dsh，交互与 Kimi Code Web 按钮同款。
    v1.8.7 Kimi Code Web 右侧新增"打开 DeepSeek Harness"按钮（#openDshBtn），
    沿用 _launcherIp，POST :8090/api/launch/dsh，交互与 Kimi Code Web 按钮同款。
    v1.8.42 Kimi Code Web 与 DeepSeek Harness 之间新增"ZCode"按钮（#openZCodeBtn），
    沿用 _launcherIp，POST :8090/api/launch/zcode，返回 launcher 网页终端 URL
    并在新标签页打开（终端内运行 ZCode TUI agent），交互与 DeepSeek Harness 按钮同款、超时 15s。
    v1.8.67 DeepSeek Harness 与 GitHub 链接之间再新增"ZCode Remote"按钮（#openZCodeRemoteBtn）：
    本地书签型入口，单击读 localStorage（键 zcodeRemoteUrl）直接 window.open 新标签打开
    （noopener），无值时 prompt 录入；双击重新 prompt 更新；链接须以 https:// 开头，
    否则 alert 且不保存。真实远程链接是凭证，仅存浏览器 localStorage，代码内仅保留
    占位示例 https://zcode.z.ai/remote/v4；单击经 260ms 定时器延迟以区分双击。
    v1.8.68 #openZCodeRemoteBtn 撤下、远程链接行为原地并入旧「ZCode」按钮
    （#openZCodeBtn，id/标签不变，原 launcher 行为——POST :8090/api/launch/zcode
    拉起 TUI 网页终端——整体下线；有意行为变更，用户不要两个 ZCode 按钮并存）。
    v1.8.69 ZCode 按钮点击即新鲜（fresh-t 现拼链接 + 复制剪贴板 + 唤醒桌面端），
    正常点击零弹框，解决旧链接打开显示"手机连接已失效"。"""
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(
        encoding="utf-8"
    )

    # 位置：主标题 <h1> 之后、GitHub 链接之前，Donkey 在左、DonkeyDrifter 居中、
    # Kimi Code Web 在右、ZCode 紧随其后、DeepSeek Harness 在最右
    h1_pos = assets.index('<h1><a class="titleLink" href="https://www.donkeydrift.com" target="_blank" rel="noopener" data-i18n="app.title">Drifter Console</a></h1>')
    donkey_pos = assets.index('data-i18n="button.enterDonkey"')
    drifter_pos = assets.index('data-i18n="button.enterDonkeyDrifter"')
    kimi_pos = assets.index('data-i18n="button.openKimiCodeWeb"')
    zcode_pos = assets.index('data-i18n="button.openZCode"')
    dsh_pos = assets.index('data-i18n="button.openDsh"')
    gh_pos = assets.index('<a class="ghLink"')
    assert h1_pos < donkey_pos < drifter_pos < kimi_pos < zcode_pos < dsh_pos < gh_pos

    # v1.7.61：改用 <a target="_blank"> 原生链接，不再使用 onclick + window.open
    assert 'id="enterDonkeyBtn"' in assets
    assert 'id="enterDonkeyDrifterBtn"' in assets
    assert 'id="openKimiCodeWebBtn"' in assets
    assert 'id="openZCodeBtn"' in assets
    assert 'id="openDshBtn"' in assets
    assert 'target="_blank"' in assets
    assert 'rel="noopener"' in assets

    # v1.7.60：页面加载时预取 host_ip 缓存到 _launcherIp，动态设置 <a> href
    assert '_launcherIp' in assets
    assert '_fetchLauncherIp' in assets
    assert '/api/status' in assets
    assert 'host_ip=' in assets
    assert '192.168.3.41' in assets  # fallback IP
    assert 'http://tony007.local:8090/launch/drive' in assets
    assert 'rel="noopener noreferrer"' in assets
    assert "enterDonkeyDrifterBtn').href='http://'+_launcherIp" not in assets
    assert ':8090/' in assets  # launcher port

    # i18n 中英词条齐全（v1.7.70 "进入"→"打开" / Enter→Open）
    # v1.7.90：入口按键文案去掉"打开 "/"Open "前缀，zh/en 词条值相同，各出现 2 次
    assert assets.count("'button.enterDonkey':'Donkey'") == 2
    assert assets.count("'button.enterDonkeyDrifter':'DonkeyDrifter'") == 2
    assert assets.count("'button.openKimiCodeWeb':'Kimi Code Web'") == 2

    # v1.7.74："打开 Kimi Code Web"接功能：沿用 _launcherIp（/api/status 的 host_ip），
    # 点击 POST http://<host>:8090/api/launch/kimi-code-web（空体 POST，免 CORS 预检），
    # AbortController 120s 超时；点击同步上下文先开 about:blank 句柄，成功后导航、失败关闭；
    # 等待态禁用按钮并切换启动中文案，失败/超时走 toast 提示
    assert 'onclick="openKimiCodeWeb()"' in assets
    assert 'async function openKimiCodeWeb()' in assets
    assert "window.open('about:blank','_blank')" in assets
    assert ':8090/api/launch/kimi-code-web' in assets
    assert 'AbortController' in assets
    assert '120000' in assets
    assert "'button.openKimiCodeWebLaunching':'正在启动 Kimi Code Web...'" in assets
    assert "'button.openKimiCodeWebLaunching':'Launching Kimi Code Web...'" in assets
    assert "'toast.kimiCodeWebFailed':'Kimi Code Web 启动失败'" in assets
    assert "'toast.kimiCodeWebFailed':'Failed to launch Kimi Code Web'" in assets
    assert "'toast.kimiCodeWebTimeout':'Kimi Code Web 启动超时'" in assets
    assert "'toast.kimiCodeWebTimeout':'Kimi Code Web launch timed out'" in assets

    # v1.8.7："打开 DeepSeek Harness"按钮：交互与 Kimi Code Web 按钮同款，
    # POST http://<host>:8090/api/launch/dsh，about:blank 句柄 + 120s 超时，
    # 等待态禁用并切启动中文案，失败/超时走 toast；i18n 中英词条各出现 2 次
    assert 'onclick="openDsh()"' in assets
    assert 'async function openDsh()' in assets
    assert ':8090/api/launch/dsh' in assets
    assert "let dshLaunching=false" in assets
    assert assets.count("'button.openDsh':'DeepSeek Harness'") == 2
    assert "'button.openDshLaunching':'正在启动 DeepSeek Harness...'" in assets
    assert "'button.openDshLaunching':'Launching DeepSeek Harness...'" in assets
    assert "'toast.dshFailed':'DeepSeek Harness 启动失败'" in assets
    assert "'toast.dshFailed':'Failed to launch DeepSeek Harness'" in assets
    assert "'toast.dshTimeout':'DeepSeek Harness 启动超时'" in assets
    assert "'toast.dshTimeout':'DeepSeek Harness launch timed out'" in assets

    # v1.8.42 引入"ZCode"按钮（原 launcher 行为：POST :8090/api/launch/zcode 拉起 TUI 终端）；
    # v1.8.68 起原地替换为远程控制链接入口（有意行为变更）：单击读 localStorage
    # zcodeRemoteUrl 直接打开，无值 prompt 录入；双击重新录入。
    # v1.8.69 点击即新鲜、不再失效（用户反馈存好的旧链接打开显示"手机连接已失效"——
    # 远控链接带 t 生成时间戳，旧 t 会被 z.ai 拒收）：单击用已存链接里的持久化
    # sid/hash 现拼带全新 t 的 URL（zcodeRemoteFreshUrl）后 window.open 直接
    # 跳转、零弹框，并 best-effort POST :8090/api/launch/zcode-remote 唤醒桌面端
    # （zcodeRemoteWake，失败静默不阻塞）；无存档或存档缺 sid/hash（早期裸链接）时才
    # prompt 录入，校验升级为必须含 sid 与 hash 参数；双击 ondblclick 重新 prompt 更新；
    # 单击经 260ms 定时器延迟以区分双击；title 提示走 data-i18n-title
    # v1.8.70 宽容解析（用户反馈粘贴桌面端复制的链接被误判"链接无效"——桌面端链接
    # 的参数可能在 # fragment 后，v1.8.69 校验只认 query；另一诱因是 prompt 预填了
    # 早期存的无效裸链接诱导直接回车）：zcodeRemoteNormalize 统一归一化——trim+去
    # 首尾引号（含「」“”‘’）→ new URL → 必须 https: → fragment 里有 = 就把参数
    # 归并进 query（query 已有同名参数不覆盖）并清空 hash → 有 remoteControlToken
    # 参数原样返回 → 否则必须含 sid+hash 且把 t 刷成 Date.now()；prompt 预填改为
    # 存档归一化有效才预填（无效存档预填空串），保存归一化后的值
    # v1.8.71 点击实时取活链（用户场景：Mac 浏览器点 DC 的 ZCode，要直接打开
    # 远控 Linux 主机的页面、零弹框零粘贴）：单击先同步开 about:blank 占位标签
    # （防异步 window.open 被拦截），再 POST :8000/api/zcode-remote/link 向 DD
    # 后端实时取链（zcodeRemoteFetchLive，30s 超时——桌面端未开启会代开启、
    # 不在线会拉起）；取到活链即存 localStorage 兜底并导航；取不到才回落
    # localStorage 存档现拼/prompt 录入的旧流程，都无有效链接时关闭占位标签
    assert 'onclick="openZCode()"' in assets
    assert 'ondblclick="editZCodeUrl()"' in assets
    assert 'data-i18n-title="zcode.remoteHint"' in assets
    assert 'function openZCode(){if(zcodeClickTimer)return' in assets
    assert "localStorage.getItem('zcodeRemoteUrl')" in assets
    assert "localStorage.setItem('zcodeRemoteUrl',url)" in assets
    # v1.8.71 实时取活链：占位标签（about:blank，opener 置空）+ DD 后端端点 +
    # 占位导航/被拦兜底直开；活链落 localStorage 兜底
    assert 'function zcodeRemoteFetchLive(' in assets
    assert ":8000/api/zcode-remote/link" in assets
    assert "window.open('about:blank','_blank')" in assets
    assert 'win.opener=null' in assets
    assert 'win.location.href=u' in assets
    assert "window.open(u,'_blank','noopener')" in assets
    assert "localStorage.setItem('zcodeRemoteUrl',live)" in assets
    assert 'win.close()' in assets
    # v1.8.70 宽容解析：query/fragment 两种参数形式都接受，remoteControlToken 链接原样通过
    assert 'function zcodeRemoteNormalize(' in assets
    assert "u.protocol!=='https:'" in assets
    assert 'u.hash.slice(1)' in assets
    assert 'remoteControlToken' in assets
    # prompt 预填归一化后的有效存档（无效存档预填空串，不再诱导回车）
    assert "window.prompt(t('zcode.remotePrompt'),cur)" in assets
    assert 'https://zcode.z.ai/remote/v4?sid=…&hash=…' in assets  # 占位示例，非真实凭证
    assert assets.count("'button.openZCode':'ZCode'") == 2
    # fresh-t 重建：sid/hash 缺一视为无存档；每次点击 set('t',Date.now()) 现拼新链接
    assert 'function zcodeRemoteFreshUrl()' in assets
    assert "u.searchParams.get('sid')" in assets
    assert "u.searchParams.get('hash')" in assets
    assert "u.searchParams.set('t',String(Date.now()))" in assets
    # v1.8.77 不再自动复制到剪贴板（用户反馈覆盖剪贴板内容）：打开 ZCode 时
    # 绝不写剪贴板，zcodeRemoteCopy 与 zcode.remoteCopied 一并移除
    assert 'zcodeRemoteCopy' not in assets
    assert 'zcode.remoteCopied' not in assets
    # 点击时唤醒桌面端（best-effort，_launcherIp 为空跳过，失败静默）
    assert 'function zcodeRemoteWake()' in assets
    assert ':8090/api/launch/zcode-remote' in assets
    assert "'zcode.remoteHint':'单击打开 ZCode 远程控制，双击更新链接'" in assets
    assert "'zcode.remoteHint':'Click to open ZCode Remote Control, double-click to update the link'" in assets
    assert "'zcode.remotePrompt':'请粘贴 ZCode 桌面端「复制链接」给出的完整远控链接（形如 https://zcode.z.ai/remote/v4?sid=…&hash=…）'" in assets
    assert "'zcode.remotePrompt':'Paste the full Remote Control link from the ZCode desktop \"Copy link\" button (e.g. https://zcode.z.ai/remote/v4?sid=…&hash=…)'" in assets
    assert "'zcode.remoteInvalid':'链接无效：必须是桌面端复制的完整链接（含 sid 与 hash 参数），未保存'" in assets
    assert "'zcode.remoteInvalid':'Invalid link: must be the full link copied from the desktop app (with sid and hash params), not saved'" in assets
    # launcher 旧行为与 v1.8.67 并列按钮的残留一律不存在
    # （旧 TUI 端点调用以收尾引号区分于新 /api/launch/zcode-remote 唤醒端点）
    assert ":8090/api/launch/zcode'" not in assets
    assert 'zCodeLaunching' not in assets
    assert 'openZCodeLaunching' not in assets
    assert 'toast.zCodeFailed' not in assets
    assert 'toast.zCodeTimeout' not in assets
    assert 'openZCodeRemote' not in assets
    assert 'button.openZCodeRemote' not in assets

    # v1.8.68：#openZCodeRemoteBtn 撤下（v1.8.67 并列新增一版后即按用户要求改为原地替换），
    # 远程链接行为并入 #openZCodeBtn；此处保留"不存在"断言防回潮
    assert 'id="openZCodeRemoteBtn"' not in assets
    assert '<span data-i18n="button.openZCodeRemote">ZCode Remote</span>' not in assets

    # v1.7.59：enterDonkeyDrifter 指向 /launch/drive
    # v1.7.61：入口按钮改用 <a target="_blank">，不再使用 onclick + window.open
    # v1.7.62：enterDonkeyDrifter 改用 #drive hash（与"打开 Donkey"同路径，避免 Safari 问题）
    # v1.8.8：改回 /launch/drive 直达启动中转页，不再渲染 Donkey 菜单页（Issue #103）；
    # Safari 历史问题经 LAUNCH_DRIVE_HTML 轮询重定向后已消除
    assert assets.count(':8090/launch/drive') == 1  # 静态 mDNS 初值；不再按 host_ip 动态改写
    assert ':8090/#drive' not in assets
    assert 'enterDonkeyLauncher' not in assets
    assert 'enterDonkeyDrifter()' not in assets

    # v1.7.76：三个入口按键 34px 高（对齐 DD 侧"打开"按键），专属规则覆盖；
    # v1.8.7 规则再追加 #openDshBtn；v1.8.24 OTA 改为 .otaLink 文字胶囊（不再有 .otaButton）
    assert '.otaLink{display:inline-flex;align-items:center;justify-content:center;height:32px' in assets
    assert '.otaButton{' not in assets
    # v1.8.16：DC 顶栏标签复刻 DD 两类标签结构——D/DD 为 14px 功能标签(.navTab)，
    # KCW/ZCode/DSH 为 12px 弱化标签(.navTabWeak)并带 lucide 图标；仅 2 个 .navTab
    assert '.navTab{font-family:inherit;color:var(--ink3);font-size:0.875rem;font-weight:500;text-decoration:none;background:transparent;border:none;padding:0;line-height:1.25rem;white-space:nowrap;display:inline-flex;align-items:center;cursor:pointer;margin-right:12px}' in assets
    assert '.navTab:hover{color:var(--navHover);background:transparent}' in assets
    assert '.navTabWeak{font-family:inherit;color:var(--ink4);font-size:0.75rem;font-weight:500;text-decoration:none;background:transparent;border:none;padding:0;line-height:1rem;white-space:nowrap;display:inline-flex;align-items:center;gap:4px;cursor:pointer;margin-right:12px}' in assets
    assert '.navTabWeak:hover{color:var(--inkPill);background:transparent}' in assets
    assert assets.count('class="navTab"') == 2
    assert assets.count('class="navTabWeak"') == 3
    assert '<a class="navTab" data-i18n="button.enterDonkey"' in assets
    assert '<a class="navTab" data-i18n="button.enterDonkeyDrifter"' in assets
    assert '<button type="button" class="navTabWeak" id="openKimiCodeWebBtn"' in assets
    assert '<button type="button" class="navTabWeak" id="openZCodeBtn"' in assets
    assert '<button type="button" class="navTabWeak" id="openDshBtn"' in assets
    assert '<span data-i18n="button.openKimiCodeWeb">Kimi Code Web</span>' in assets
    assert '<span data-i18n="button.openZCode">ZCode</span>' in assets
    assert '<span data-i18n="button.openDsh">DeepSeek Harness</span>' in assets
    # KCW/ZCode/DSH 带 lucide 图标（Sparkles / Code2(code-xml) / FlaskConical，14px，stroke=currentColor）
    assert 'M9.937 15.5A2 2 0 0 0 8.5 14.063' in assets
    assert '<path d="m18 16 4-4-4-4"></path>' in assets
    assert '<path d="m6 8-4 4 4 4"></path>' in assets
    assert '<path d="m14.5 4-5 16"></path>' in assets
    assert 'M14 2v6a2 2 0 0 0 .245.96' in assets
    # v1.8.16 追加：顶栏字体渲染对齐 DD 导航——font-synthesis:none 阻止 500 字重被合成加粗，
    # text-rendering + font-smoothing 让字形更细更清晰（否则 Donkey/DonkeyDrifter 显得更粗更大）
    # v1.8.20：主 DC 页标题行默认显示，仅在 DD 嵌入（?embedded=1）时经 body.embedded 隐藏（Issue #234）
    # v1.10.10：字体栈回最初版（DD 初始 :root 同款）——-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans",...
    assert '.headerRow{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin:0 0 10px;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans",Helvetica,Arial,sans-serif,"Apple Color Emoji","Segoe UI Emoji";font-synthesis:none;text-rendering:optimizeLegibility;-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale}' in assets
    assert 'body.embedded .headerRow{display:none}' in assets

def test_web_console_light_theme_overrides():
    """浅色主题生效：setTheme/initTheme 通过 applyTheme 把解析结果写到
    document.documentElement.dataset.theme（'auto' 经 matchMedia 跟随系统，
    系统为浅色时解析为 light，否则为 dark），并使网格缓存失效重绘。
    Apple UI 改造：浅色样式从逐元素覆盖规则收敛为 html[data-theme="light"]
    CSS 变量块（基础规则全部变量化，浅色只覆盖变量值），深浅渲染值与旧版逐值一致。
    v1.8.3 起 setTheme/initTheme 不再渲染三态按钮组（#themeTabs 已移除，
    见 test_web_console_theme_toggle），仅保留主题解析与应用。
    canvas 图表与 toast 的 JS 颜色改从 CHART_THEMES 双主题色表取。"""
    assets = (PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleAssets.h").read_text(encoding="utf-8")

    # Apple UI 改造：浅色样式收敛为 html[data-theme="light"] 变量块——基础规则全部改用
    # CSS 变量，浅色只覆盖变量值；深浅两态渲染值与旧版逐值一致（级联等价）
    assert 'html[data-theme="light"]{--bg:#f5f5f7;--ink:#1d1d1f;' in assets
    # 变量块关键色：基底 / 日志终端 / 状态卡片 / 画布
    # v1.10.5：console 页回到 Apple 初版取值——浅色 --logInk:#248a3d、--cardShadow:none
    assert '--logBg:#f5f5f7;--logInk:#248a3d' in assets
    assert '--cardGrad:#fff' in assets
    assert '--cardShadow:none' in assets
    assert '--cardShadow:0 1px 3px rgba(0,0,0,.06)' not in assets
    assert '--canvasBg:#fff' in assets
    # 基础规则经变量随主题切换（选择器与结构不动、色值变量化）
    assert '.log{height:calc(5 * 1.35em + 16px);overflow:auto;background:var(--logBg);color:var(--logInk)' in assets
    assert 'canvas{width:100%;height:auto;aspect-ratio:38/13;background:var(--canvasBg)' in assets
    # 脉冲动画深浅合并为单个 pulse（box-shadow 走 --badGlow 变量），旧 pulseLight 已删除
    assert '@keyframes pulse{50%{box-shadow:0 0 18px var(--badGlow);transform:translateY(-1px)}}' in assets
    assert '.parkLocked{border-color:var(--bad);animation:pulse 1.2s infinite}' in assets
    assert 'pulseLight' not in assets
    # v1.10.6：fabToggle 中间态移除，--fabBg/--fabBgHover/--fabGlow 系列死变量已清理
    assert '--fabBg' not in assets
    assert '--fabGlow' not in assets
    # rcNum 浅色透明底并入基础规则（v1.10.8：等宽字体按用户要求回退 v1.10.5 的 Consolas,monospace）
    assert '.rcNum{flex:0 0 auto;min-width:0;max-width:none;width:4.5ch;font:700 14px Consolas,monospace;text-align:center;background:transparent' in assets
    # v1.10.6：.langTabs 分段控件死样式已整体移除（#ledBlinkTabs 元素早已不存在）
    assert '.langTabs' not in assets
    # 旧元素级浅色覆盖规则均已移除（otaLink/devModeToggle/muteButton/rcNum/navTab/langTabs 等）
    assert 'html[data-theme="light"] .otaLink' not in assets
    assert 'html[data-theme="light"] #devModeToggle' not in assets
    assert 'html[data-theme="light"] .muteButton' not in assets
    assert 'html[data-theme="light"] .rcNum' not in assets
    assert 'html[data-theme="light"] .navTab' not in assets
    assert 'html[data-theme="light"] .langTabs' not in assets
    assert 'html[data-theme="light"] .otaButton' not in assets

    # JS：主题解析与应用（auto 经 matchMedia 跟随系统），切换时网格缓存失效并重绘
    assert "function systemTheme(){try{return window.matchMedia&&window.matchMedia('(prefers-color-scheme: light)').matches?'light':'dark'}catch(e){return 'dark'}}" in assets
    assert "function resolvedTheme(){return uiTheme==='auto'?systemTheme():(uiTheme==='light'?'light':'dark')}" in assets
    # v1.10.6：applyTheme 同步 <meta name="theme-color">（深 #000 / 浅 #f5f5f7）
    assert "function applyTheme(){document.documentElement.dataset.theme=resolvedTheme();const mc=document.querySelector('meta[name=\"theme-color\"]');if(mc)mc.content=resolvedTheme()==='light'?'#f5f5f7':'#000';gridReady=false;draw();const dl=document.getElementById('driftTuneLink');if(dl)dl.href='/drift?theme='+resolvedTheme()}" in assets
    assert "function setTheme(theme){uiTheme=theme;applyTheme()}" in assets
    assert "function readUrlTheme(){try{const m=/[?&]theme=(light|dark)(?:&|$)/.exec(window.location.search);if(m)return m[1]}catch(e){}return null}function initTheme(){uiTheme=readUrlTheme()||'auto';applyTheme();try{const mq=window.matchMedia('(prefers-color-scheme: light)');const onThemeChange=()=>{if(uiTheme==='auto')applyTheme()};if(mq.addEventListener)mq.addEventListener('change',onThemeChange);else if(mq.addListener)mq.addListener(onThemeChange)}catch(e){}}" in assets

    # 图表/toast 双主题色表：深浅的 grid 与 str 关键色
    # v1.10.6：曲线色对齐 Apple 系统色（str：dark #0a84ff / light #0071e3）
    assert "grid:'#233041'" in assets
    assert "grid:'#dbe2ea'" in assets
    assert "str:'#0a84ff'" in assets
    assert "str:'#0071e3'" in assets
    # JS 取色走色表而非硬编码
    assert "gridCtx.strokeStyle=CHART_THEMES[resolvedTheme()].grid" in assets
    assert "drawSeries('thr',ct.thr,-1,1,100)" in assets
    assert "toast.style.borderColor=ok?CHART_THEMES[resolvedTheme()].toastOk:CHART_THEMES[resolvedTheme()].toastErr" in assets
    # v1.10.9：draw() 每帧整幅清画布（此前 clearRect(36,0,w-52,h) 漏清 Y 轴标签条 x∈[0,36)，
    # 标签随遥测逐帧原地叠印，抗锯齿边缘累积饱和，长时间运行后数字发粗发虚呈「重叠」观感）
    assert "function draw(){const w=cw,h=ch;ensureGrid();ctx.clearRect(0,0,w,h);" in assets

    # 原有主题骨架不回退（仅内存态，不再有 localStorage 读写）
    assert "const THEME_STORAGE_KEY='mus4.ui.theme'" not in assets
    assert "let uiTheme='auto'" in assets
    assert "localStorage.getItem(THEME_STORAGE_KEY)" not in assets
    assert "initTheme();" in assets
    # v1.10.0 起 Apple 为唯一风格：激活胶囊取 Apple 系统蓝填充 #0a84ff + 白字（:root --accentFill/--onAccent）
    # （v1.10.6：承载该规则的 .langTabs 死样式已移除，系统蓝填充由 .primary 主按钮等承担）
    assert "--accentFill:#0a84ff;--onAccent:#fff" in assets


def test_wifi_sta_history_retry_rescans_after_exhaustion():
    """Issue #88：一轮历史候选试完后不再终局——冷却 WIFI_STA_HISTORY_RESCAN_INTERVAL_MS
    后清掩码重开新一轮，覆盖「小车先开机、历史 Wi-Fi 后出现（或暂时不在覆盖范围）」
    的场景，否则该 Wi-Fi 之后出现时小车永远不会再尝试连接。"""

    manager_source = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.cpp").read_text(encoding="utf-8")
    runtime_state = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "RuntimeState.h").read_text(encoding="utf-8")

    # 冷却常量紧邻既有重试节流常量；运行态字段承载重扫描截止时刻
    assert "static const unsigned long WIFI_STA_HISTORY_RESCAN_INTERVAL_MS = 15000;" in manager_source
    assert "unsigned long staHistRescanDeadlineMs = 0;" in runtime_state

    retry_body = re.search(
        r"(?:static )?void updateWifiStaHistoryRetry\(\)\s*\{(?P<body>.*?)\n\}",
        manager_source,
        re.DOTALL,
    ).group("body")

    # 候选耗尽：记录冷却截止并打 rescan 日志，不再直接终局
    assert "wifiRuntime.staHistRescanDeadlineMs = millis() + WIFI_STA_HISTORY_RESCAN_INTERVAL_MS;" in retry_body
    assert "STA history retry: candidates exhausted, rescan in %lus" in retry_body
    # 冷却期满：未到冷却期直接返回（统一 (long)(millis() - deadline) < 0 回绕比较）
    assert "(long)(millis() - wifiRuntime.staHistRescanDeadlineMs) < 0" in retry_body
    # 冷却期满清掩码重开新一轮，connected 上升沿同步清零冷却截止
    assert "wifiRuntime.staHistTriedMask = 0;" in retry_body
    assert "STA history retry: starting new round" in retry_body
    assert "wifiRuntime.staHistRescanDeadlineMs = 0;" in retry_body


def test_wifi_sta_history_retry_window_accepts_unconfigured_sta():
    """Issue #88：STA 从未配置（NVS sta_en=false 或从未配网）但历史记录非空时
    也要进入重试窗口——否则只能靠开机那一刻的扫描，运行中永不重试。"""

    manager_source = (PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.cpp").read_text(encoding="utf-8")

    retry_body = re.search(
        r"(?:static )?void updateWifiStaHistoryRetry\(\)\s*\{(?P<body>.*?)\n\}",
        manager_source,
        re.DOTALL,
    ).group("body")

    window = re.search(r"bool inRetryWindow.*?\n.*?;", retry_body, re.DOTALL).group(0)
    assert "wifiStaHistoryCount() > 0" in window
    # 历史为空时仍由函数体内既有兜底分支拦截，不会空转扫描
    assert "if (wifiStaHistoryCount() == 0)" in retry_body


def test_serial_role_swap_macro_routes_telemetry():
    """v1.10.1 起 MUS4_SWAP_SERIAL0_SERIAL1 支持 Serial0(USB) 与 Serial1(TTL) 角色对调：

    - 需要从 USB Type-C 口输出主遥测信息时必须启用（当前固件默认启用）。
    - 角色引用 serialTelemetry/serialConsole 声明于 mus4_core/SerialRole.h，
      定义在 sketch；主遥测单次 write、TUI、mus4Log SERIAL 目标均按角色路由。
    - WebLog 源标签按角色归类（serialRoleSourceFor），物理口对调后
      "serial1" 标签仍命中 SERIAL1 专用高吞吐环形缓冲。
    """
    sketch_source = MUS4_SKETCH.read_text(encoding="utf-8")
    config_source = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "FirmwareConfig.h").read_text(encoding="utf-8")
    role_header = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "SerialRole.h").read_text(encoding="utf-8")
    log_source = (PROJECT_ROOT / "libraries" / "mus4_log" / "src" / "Mus4Log.cpp").read_text(encoding="utf-8")
    reader_source = (PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "SerialLineReader.cpp").read_text(encoding="utf-8")

    # 对调宏由"主控板档案"决定：FirmwareConfig.h 只引入 BoardProfile.h，
    # 切换点唯一；默认档案（板 A = 当前主控板）定义该宏 → 遥测走 USB Type-C。
    profile_source = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "BoardProfile.h").read_text(encoding="utf-8")
    assert '#include "BoardProfile.h"' in config_source
    assert "#define MUS4_SWAP_SERIAL0_SERIAL1" not in config_source   # 不允许第二处定义
    assert "#define MUS4_SWAP_SERIAL0_SERIAL1" in profile_source
    # 对调分支：遥测=Serial、控制台=Serial1；默认分支相反。
    assert "#ifdef MUS4_SWAP_SERIAL0_SERIAL1" in role_header
    assert "extern HardwareSerial& serialTelemetry;" in role_header
    assert "extern HardwareSerial& serialConsole;" in role_header
    assert "inline const char* serialRoleSourceFor(HardwareSerial& ser)" in role_header

    assert "#ifdef MUS4_SWAP_SERIAL0_SERIAL1" in sketch_source
    assert "HardwareSerial& serialTelemetry = Serial;" in sketch_source
    assert "HardwareSerial& serialConsole   = Serial1;" in sketch_source
    # TUI 与遥测发送走角色引用，不允许再直绑物理口。
    assert "TUI tui(serialConsole);" in sketch_source
    assert "TUI tui(Serial);" not in sketch_source
    assert "serialTelemetry.write((const uint8_t*)s1Buf" in sketch_source
    # 对调模式下 USB(UART0) 承载高频遥测：TX 缓冲扩容必须先于 begin()（v1.7.34 结论）。
    assert re.search(r"MUS4_SWAP_SERIAL0_SERIAL1\s*\n?\s*Serial\.setTxBufferSize\(1024\)", sketch_source) or \
        re.search(r"#ifdef MUS4_SWAP_SERIAL0_SERIAL1.*?Serial\.setTxBufferSize\(1024\).*?#endif", sketch_source, re.DOTALL)
    # mus4Log 的 SERIAL 目标与 WebLog 源标签均角色化。
    assert "serialConsole.println(\"[\" + String(source) + \"] \" + line);" in log_source
    assert "return serialRoleSourceFor(ser);" in reader_source


def test_board_profile_selects_communication_layout():
    """两块主控板的通信方式由编译期档案 BoardProfile.h 选择（板 A 默认）。

    设计约束（维护两块主控板 + 一条 main 分支的关键）：
    - 选择优先级：命令行 -D > 本地 BoardProfile.local.h（gitignored）> 默认板 A；
    - 必需配置的默认值必须留在入库文件里——v1.8.77 事故：默认值放进 gitignored
      文件，干净 clone 里整块代码被静默编译掉；
    - 切换不修改任何入库文件（零 git diff），两块板因此可共存于同一条 main 分支；
    - arduino-cli.py 负责 -D 透传与产物板型后缀，tools/build_profiles.sh 是编译矩阵；
    - 运行时（NVS）切换已设计未实现：docs/Plan/主控板档案-NVS运行时切换方案.md。
    """
    profile = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "BoardProfile.h").read_text(encoding="utf-8")
    config_source = (PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "FirmwareConfig.h").read_text(encoding="utf-8")
    gitignore = (PROJECT_ROOT / ".gitignore").read_text(encoding="utf-8")
    wrapper = (PROJECT_ROOT / "arduino-cli.py").read_text(encoding="utf-8")
    matrix = (PROJECT_ROOT / "tools" / "build_profiles.sh").read_text(encoding="utf-8")
    plan_doc = PROJECT_ROOT / "docs" / "Plan" / "主控板档案-NVS运行时切换方案.md"
    readme = (PROJECT_ROOT / "README.md").read_text(encoding="utf-8")
    readme_zh = (PROJECT_ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
    topology = (PROJECT_ROOT / "docs" / "Guide" / "esp32-serial-topology.md").read_text(encoding="utf-8")

    # 1) 切换点唯一：FirmwareConfig.h 只引入档案，宏只在档案里定义一次
    assert '#include "BoardProfile.h"' in config_source
    assert "#define MUS4_SWAP_SERIAL0_SERIAL1" not in config_source
    assert profile.count("#define MUS4_SWAP_SERIAL0_SERIAL1") == 1

    # 2) 选择优先级：本地覆盖（只能覆盖）→ 默认板 A，且两块板互斥有守卫
    assert '#include "BoardProfile.local.h"' in profile
    assert "#if !defined(MUS4_BOARD_A) && !defined(MUS4_BOARD_B)" in profile
    assert "#define MUS4_BOARD_A 1" in profile
    assert '#error "MUS4_BOARD_A 与 MUS4_BOARD_B 只能选其一' in profile

    # 3) 板型分支语义：板 A（当前主控板，默认）定义对调宏，板 B 不定义
    branches = re.search(
        r"#ifdef MUS4_BOARD_A\n(?P<a>.*?)#else\n(?P<b>.*?)#endif",
        profile,
        re.DOTALL,
    )
    assert branches, "档案必须用 #ifdef MUS4_BOARD_A / #else 表达两块板"
    assert "#define MUS4_SWAP_SERIAL0_SERIAL1" in branches.group("a")
    assert "#define MUS4_SWAP_SERIAL0_SERIAL1" not in branches.group("b")

    # 4) 选择动作永不入库：本地覆盖文件被 git 忽略
    assert "*.local.h" in gitignore

    # 5) 构建工具：-D 透传 + 产物板型后缀（MUS4_FW_boardA.bin / MUS4_FW_boardB.bin）
    assert "'-D', '--define'" in wrapper
    assert "build.extra_flags=" in wrapper
    # 5b) WSL 封装同样支持切板型（v1.10.15）：别名 -D、追加语义、注入点、产物后缀
    wsl_wrapper = ARDUINO_WSL_SCRIPT.read_text(encoding="utf-8")
    assert '[Alias("D")]' in wsl_wrapper
    assert "[string[]]$Define" in wsl_wrapper
    assert "[string]$BinTag" in wsl_wrapper
    assert "--show-properties" in wsl_wrapper
    assert "compiler.cpp.extra_flags" in wsl_wrapper
    assert "$definePropertyArg" in wsl_wrapper          # 注入到 WSL 编译命令
    assert 'StartsWith("MUS4_BOARD_")' in wsl_wrapper   # 产物后缀自动推断
    # -D 必须是「追加」而非「覆盖」：先读回平台解析后的原值再拼接，
    # 否则会抹掉 -DESP32=ESP32 等平台宏，FastLED 会因认错平台而编译失败。
    assert "--show-properties" in wrapper
    assert "expanded_build_extra_flags" in wrapper
    assert "--bin-tag" in wrapper

    # 6) 编译矩阵脚本覆盖两块板
    assert "-D MUS4_BOARD_B" in matrix
    assert "--bin-tag boardA" in matrix
    assert "--bin-tag boardB" in matrix

    # 7) 第 5 步（NVS 运行时切换）已设计未实现，必须留档
    assert plan_doc.exists(), "运行时切换方案必须记录在 docs/Plan 下"
    assert plan_doc.read_text(encoding="utf-8").count("- [ ]") >= 5

    # 8) 文档同步：双语 README 与串口拓扑指南都要写清两块板
    for doc_text in (readme, readme_zh, topology):
        assert "MUS4_BOARD_B" in doc_text
        assert "BoardProfile" in doc_text


def _pilot_sequence_fresh(seq, last_seq, now_ms, last_frame_ms):
    if seq < 0 or last_seq < 0:
        return True
    if now_ms - last_frame_ms > 500:
        return True
    return 0 < ((seq - last_seq) & 0xFFFF) < 0x8000


def test_pilot_sequence_rejects_replay_and_old_frames():
    assert _pilot_sequence_fresh(100, -1, 100, 0)
    assert _pilot_sequence_fresh(101, 100, 200, 100)
    assert not _pilot_sequence_fresh(100, 100, 200, 100)
    assert not _pilot_sequence_fresh(99, 100, 200, 100)
    assert _pilot_sequence_fresh(0, 65535, 200, 100)
    assert _pilot_sequence_fresh(0, 100, 700, 100)
    assert _pilot_sequence_fresh(-1, 100, 200, 100)


def test_pilot_sequence_guard_precedes_control_commit():
    source = (PROJECT_ROOT / "libraries/mus4_command/src/CommandDispatcher.cpp").read_text(encoding="utf-8")
    assert "static bool isFreshPilotSequence(int seq, unsigned long now)" in source
    assert "(int16_t)(seq - lastSeq) > 0" in source
    ok_branch = re.search(r"if \(ok\) \{(?P<body>.*?)\n    \}", source, re.DOTALL).group("body")
    guard = ok_branch.index("isFreshPilotSequence(seq, millis())")
    throttle = ok_branch.index("pilot_data.throttle = t;")
    timestamp = ok_branch.index("pilot_last_frame_ms = millis();")
    assert guard < throttle < timestamp


def test_pilot_parser_rejects_explicit_negative_sequence():
    source = (PROJECT_ROOT / "libraries/mus4_command/src/CommandParser.cpp").read_text(encoding="utf-8")
    assert source.count("if (parsedSeq < 0) return false;") == 2


def test_pilot_stream_failsafe_stamps_last_frame_ms():
    """v1.10.15（#185）：dispatchCommandLine 每次成功解析 pilot T:S 帧都要刷新
    pilot_last_frame_ms 时间戳并对外导出——这是 FULL_AUTO 失效保护的唯一判据来源，
    之前 pilot 路径完全没有 RC_SIGNAL_TIMEOUT 的对等物。"""
    dispatcher_cpp = (
        PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "CommandDispatcher.cpp"
    ).read_text(encoding="utf-8")
    dispatcher_h = (
        PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "CommandDispatcher.h"
    ).read_text(encoding="utf-8")

    ok_branch = re.search(
        r"if \(ok\) \{(?P<body>.*?)\n    \}",
        dispatcher_cpp,
        re.DOTALL,
    ).group("body")
    # 盖戳必须与写 pilot_data 在同一成功分支内（Serial1/Serial0/WiFi 控制台共用此路径）
    assert "pilot_data.throttle = t;" in ok_branch
    assert "pilot_last_frame_ms = millis();" in ok_branch
    # 全局变量对 ControlMixer 可见
    assert "extern unsigned long pilot_last_frame_ms;" in dispatcher_h
    assert "unsigned long pilot_last_frame_ms = 0;" in dispatcher_cpp


def test_pilot_stream_failsafe_full_auto_timeout_cuts_throttle():
    """v1.10.15（#185）：FULL_AUTO 下 pilot 控制流超时（上位机崩溃/页面关闭/WS
    断连）必须油门清零、转向回中；正常流不误杀（仍直读 pilot_data）；MANUAL 不受影响
    （SEMI_AUTO 转向自 #194 起另行纳入保护）；告警只在状态变化沿打一次。"""
    mixer_cpp = (
        PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "ControlMixer.cpp"
    ).read_text(encoding="utf-8")
    config_h = (
        PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "FirmwareConfig.h"
    ).read_text(encoding="utf-8")

    # 500ms 超时常量与 RC_SIGNAL_TIMEOUT 并列定义
    assert "#define PILOT_SIGNAL_TIMEOUT_MS 500UL" in config_h

    mixer_fn = re.search(
        r"void updateControlOutput\(\)\s*\{(?P<body>.*)\}",
        mixer_cpp,
        re.DOTALL,
    ).group("body")
    full_auto, _, other_modes = mixer_fn.partition("else if (car_output.mode == CAR_MODE_SEMI_AUTO)")

    # 超时判据基于 pilot_last_frame_ms + PILOT_SIGNAL_TIMEOUT_MS
    assert "millis() - pilot_last_frame_ms" in full_auto
    assert "PILOT_SIGNAL_TIMEOUT_MS" in full_auto
    # 超时 → 油门 0；正常流 → 仍直读 pilot_data.throttle（不误杀）
    assert "car_output.throttle = 0;" in full_auto
    assert "car_output.throttle = pilot_data.throttle;" in full_auto
    # 转向：失效时绕过 drift assist 直接回中，并清空辅助状态；正常流才应用辅助
    assert "pilotAlive ? apply_drift_assist(pilot_data.steering) : 0" in full_auto
    assert "reset_drift_assist_state();" in full_auto
    # 告警只在失效/恢复状态变化沿打一次（防 60Hz 刷屏），且有恢复日志
    assert "pilotFailsafeActive" in full_auto
    assert 'mus4Logf("failsafe"' in full_auto
    assert 'mus4LogLine("failsafe"' in full_auto
    # MANUAL 分支不受 pilot 失效保护影响；SEMI_AUTO 自 #194 起仅转向纳入该保护
    # （见 test_pilot_stream_failsafe_semi_auto_timeout_centers_steering），
    # 不再对整段 other_modes 粗粒度断言，改为只圈定 MANUAL 段。
    _, _, manual_and_tail = other_modes.partition("// Controlled by RC Controller")
    assert "pilot_last_frame_ms" not in manual_and_tail


def test_drift_assist_requires_valid_imu():
    """v1.10.14（#186）：apply_drift_assist 必须先检查 mpu6050Data.valid——
    IMU 失效时重置滤波状态并透传驾驶员转向，不得在无陀螺反馈下叠纠正。"""
    src = (PROJECT_ROOT / "libraries/mus4_control/src/DriftAssist.cpp").read_text(encoding="utf-8")

    assert "mpu6050Data.valid" in src, "apply_drift_assist 必须检查 IMU 有效性"
    # valid 检查须在 gyro 滤波之前（先于 gyro_z_filtered 的使用）
    valid_idx = src.index("mpu6050Data.valid")
    filter_idx = src.index("gyro_z_filtered = gyro_z_filtered *")
    assert valid_idx < filter_idx, "IMU valid 检查必须在滤波计算之前"
    # 检查分支必须透传并复位状态
    seg = src[valid_idx - 200:valid_idx + 400]
    assert "return driver_steering" in seg, "IMU 无效分支必须透传驾驶员转向"


def test_drift_assist_valid_check_before_enabled_return():
    """v1.10.14（#186）：valid 检查位于 drift_assist_enabled 检查之后、
    滤波之前（disabled 分支保持原样，valid 分支新增）。"""
    src = (PROJECT_ROOT / "libraries/mus4_control/src/DriftAssist.cpp").read_text(encoding="utf-8")
    fn_start = src.index("int apply_drift_assist")
    fn = src[fn_start:fn_start + 2000]
    enabled_idx = fn.index("if (!drift_assist_enabled)")
    valid_idx = fn.index("mpu6050Data.valid")
    filter_idx = fn.index("gyro_z_filtered = gyro_z_filtered *")
    assert enabled_idx < valid_idx < filter_idx


def test_drift_assist_reset_clears_compensation_without_disabling_feature():
    src = (PROJECT_ROOT / "libraries/mus4_control/src/DriftAssist.cpp").read_text(encoding="utf-8")
    header = (PROJECT_ROOT / "libraries/mus4_control/src/DriftAssist.h").read_text(encoding="utf-8")
    assert "void reset_drift_assist_state();" in header
    match = re.search(r"void reset_drift_assist_state\(\)\s*\{(.*?)^\}", src, re.DOTALL | re.MULTILINE)
    assert match is not None
    body = match.group(1)
    for assignment in (
        "drift_assist_active = false;",
        "drift_compensation = 0.0f;",
        "gyro_z_filtered = 0.0f;",
        "drift_yaw_error = 0.0f;",
        "drift_steering_correction = 0.0f;",
    ):
        assert assignment in body
    assert "drift_assist_enabled = false;" not in body


def test_control_mixer_park_branches_run_emergency_stop_fsm():
    """Issue #193：三个模式（FULL_AUTO/SEMI_AUTO/MANUAL）的 Park 分支都必须调用
    既有急停 FSM（15 → -100 → 0 最终归零），正常行驶分支不得触发。

    模块抽离前的 MUS4_FW.ino 里三处调用已被注释废弃，急停自此从未生效：行驶中
    驻车不再有 500ms 制动准备 + 1500ms 反拖制动，ESC 直接停在旧油门值上。"""
    mixer_cpp = (
        PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "ControlMixer.cpp"
    ).read_text(encoding="utf-8")
    safety_cpp = (
        PROJECT_ROOT / "libraries" / "mus4_safety" / "src" / "SafetyState.cpp"
    ).read_text(encoding="utf-8")

    # 既有急停 FSM：任何非零油门（含倒车）先置 15（EST_READY），500ms 后 -100
    # （EST_BRAKING），再 1500ms 后 EST_DONE 归零；Park 解锁时由 park_change 复位。
    est_fn = re.search(
        r"void emergencyStop\(\)\s*\{(?P<body>.*?)\n\}",
        safety_cpp,
        re.DOTALL,
    ).group("body")
    seq = ["car_output.throttle = 15;", "car_output.throttle = -100;", "car_output.throttle = 0;"]
    assert all(s in est_fn for s in seq)
    idxs = [est_fn.index(s) for s in seq]
    assert idxs == sorted(idxs), "15 → -100 → 0 序列必须按 FSM 状态顺序出现"
    assert "EMERGENCY_STOP_READY_DURATION" in est_fn
    assert "EMERGENCY_STOP_BRAKE_DURATION" in est_fn
    assert "if (car_output.throttle != 0)" in est_fn

    # ControlMixer 引入急停头文件，且恰好三处调用（每模式 Park 分支一次）
    assert '#include "SafetyState.h"' in mixer_cpp
    assert mixer_cpp.count("emergencyStop();") == 3

    mixer_fn = re.search(
        r"void updateControlOutput\(\)\s*\{(?P<body>.*)\}",
        mixer_cpp,
        re.DOTALL,
    ).group("body")
    _, _, tail = mixer_fn.partition("if (car_output.mode == CAR_MODE_FULL_AUTO)")
    semi_idx = tail.index("else if (car_output.mode == CAR_MODE_SEMI_AUTO)")
    full_auto = tail[:semi_idx]
    tail2 = tail[semi_idx:]
    manual_idx = tail2.index("// Controlled by RC Controller")
    semi_auto = tail2[:manual_idx]
    manual = tail2[manual_idx:]

    for name, branch in (("FULL_AUTO", full_auto), ("SEMI_AUTO", semi_auto), ("MANUAL", manual)):
        assert "if (car_output.park == 1)" in branch, f"{name} 分支缺少 Park 守卫"
        park_after = branch.partition("if (car_output.park == 1)")[2]
        park_seg, _, normal_drive = park_after.partition("\n        else")
        assert "emergencyStop();" in park_seg, f"{name} Park 分支必须调用急停 FSM"
        assert "emergencyStop();" not in normal_drive, f"{name} 正常行驶分支不得触发急停"


def test_pilot_stream_failsafe_semi_auto_timeout_centers_steering():
    """Issue #194：SEMI_AUTO 下 pilot 控制流超时（约 500ms）转向必须回中，
    与 FULL_AUTO 的 PILOT_SIGNAL_TIMEOUT_MS 失效保护对齐；RC 油门不受影响
    （仍走摇杆映射，超时不清零油门）；MANUAL 分支仍不引入 pilot 失效保护。"""
    mixer_cpp = (
        PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "ControlMixer.cpp"
    ).read_text(encoding="utf-8")
    config_h = (
        PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "FirmwareConfig.h"
    ).read_text(encoding="utf-8")

    mixer_fn = re.search(
        r"void updateControlOutput\(\)\s*\{(?P<body>.*)\}",
        mixer_cpp,
        re.DOTALL,
    ).group("body")
    _, _, tail = mixer_fn.partition("if (car_output.mode == CAR_MODE_FULL_AUTO)")
    semi_idx = tail.index("else if (car_output.mode == CAR_MODE_SEMI_AUTO)")
    manual_idx = tail.index("// Controlled by RC Controller")
    semi_auto = tail[semi_idx:manual_idx]
    manual = tail[manual_idx:]

    # 超时判据与 FULL_AUTO 对齐：pilot_last_frame_ms + PILOT_SIGNAL_TIMEOUT_MS
    assert "millis() - pilot_last_frame_ms" in semi_auto
    assert "PILOT_SIGNAL_TIMEOUT_MS" in semi_auto
    # 转向：失效时绕过 drift assist 直接回中，并清空辅助状态；正常流才应用辅助
    assert "pilotAlive ? apply_drift_assist(pilot_data.steering) : 0" in semi_auto
    assert "reset_drift_assist_state();" in semi_auto
    # RC 油门不变：仍由 RC 摇杆映射驱动，SEMI_AUTO 分支不做油门清零
    assert "mapJoystickAxis(rc_data.throttle," in semi_auto
    assert "car_output.throttle = 0;" not in semi_auto
    # MANUAL 不受 pilot 失效保护影响
    assert "pilot_last_frame_ms" not in manual

    # 超时注释需覆盖 SEMI_AUTO 转向回中语义（旧注释只写 FULL_AUTO）
    timeout_line = next(l for l in config_h.splitlines() if "PILOT_SIGNAL_TIMEOUT_MS" in l)
    assert "SEMI_AUTO" in timeout_line
