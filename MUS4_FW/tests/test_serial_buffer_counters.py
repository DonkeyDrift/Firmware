"""SerialBuf 统计计数跨任务同步契约测试。

wifiConsoleBuf 同时由主 loop（TCP 控制台/溢出）与 wifi_web 任务
（Web 命令/OTA 拒绝）更新；普通 uint32_t ++ 会丢计数，STATUS 双字段
直接读取也不是一致快照。所有计数写入/读取必须走 SerialBufferTypes helper。
"""

import pathlib
import re


PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
CORE = PROJECT_ROOT / "libraries" / "mus4_core" / "src"
TYPES_H = CORE / "SerialBufferTypes.h"
TYPES_CPP = CORE / "SerialBufferTypes.cpp"
DISPATCHER = PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "CommandDispatcher.cpp"
WIRELESS = PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "WirelessConsole.cpp"
OTA = PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiOta.cpp"
WIFI_MANAGER = PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.cpp"
WEB_SERVER = PROJECT_ROOT / "libraries" / "mus4_web" / "src" / "WebConsoleServer.cpp"
DIAGNOSTICS = PROJECT_ROOT / "libraries" / "mus4_diag" / "src" / "Diagnostics.cpp"


def _body(source, signature):
    match = re.search(signature + r"\s*\{(?P<body>.*?)\n\}", source, re.DOTALL)
    assert match, f"function not found: {signature}"
    return match.group("body")


def test_serial_buffer_stats_helpers_are_declared_and_defined():
    header = TYPES_H.read_text(encoding="utf-8")
    source = TYPES_CPP.read_text(encoding="utf-8")
    assert "struct SerialBufStats { uint32_t frames; uint32_t errors; };" in header
    assert "void serialBufIncrementFrames(SerialBuf& sb);" in header
    assert "void serialBufIncrementErrors(SerialBuf& sb);" in header
    assert "SerialBufStats serialBufSnapshot(const SerialBuf& sb);" in header
    assert "void serialBufIncrementFrames(SerialBuf& sb)" in source
    assert "void serialBufIncrementErrors(SerialBuf& sb)" in source
    assert "SerialBufStats serialBufSnapshot(const SerialBuf& sb)" in source


def test_counter_updates_use_one_short_critical_section():
    source = TYPES_CPP.read_text(encoding="utf-8")
    assert source.count("portMUX_TYPE s_serialBufStatsMux") == 1
    assert source.count("portENTER_CRITICAL(&s_serialBufStatsMux)") == 3
    assert source.count("portEXIT_CRITICAL(&s_serialBufStatsMux)") == 3
    # 锁内只有计数读写，不能夹带命令解析/网络/控制输出
    for name in ("serialBufIncrementFrames", "serialBufIncrementErrors", "serialBufSnapshot"):
        body = _body(source, rf"(?:void|SerialBufStats) {name}\([^)]*\)")
        assert "processLine" not in body
        assert "WiFi" not in body
        assert "car_output" not in body


def test_all_production_counter_writes_use_helpers():
    for path in (DISPATCHER, WIRELESS, OTA, WIFI_MANAGER):
        source = path.read_text(encoding="utf-8")
        assert not re.search(r"\b(?:sb|wifiConsoleBuf)\.(?:frames|errors)\+\+", source), path
    dispatcher = DISPATCHER.read_text(encoding="utf-8")
    assert "serialBufIncrementFrames(sb);" in dispatcher
    assert "serialBufIncrementErrors(sb);" in dispatcher
    wireless = WIRELESS.read_text(encoding="utf-8")
    assert "serialBufIncrementErrors(wifiConsoleBuf);" in wireless
    ota = OTA.read_text(encoding="utf-8")
    assert ota.count("serialBufIncrementErrors(wifiConsoleBuf);") == 2
    assert "serialBufIncrementErrors(sb);" in ota
    manager = WIFI_MANAGER.read_text(encoding="utf-8")
    assert "serialBufIncrementErrors(wifiConsoleBuf);" in manager


def test_status_uses_consistent_counter_snapshot():
    source = WEB_SERVER.read_text(encoding="utf-8")
    body = _body(source, r"void printWirelessStatus\(Print& out\)")
    assert "SerialBufStats wifiStats = serialBufSnapshot(wifiConsoleBuf);" in body
    assert "wifiStats.frames," in body
    assert "wifiStats.errors," in body
    assert "wifiConsoleBuf.frames" not in body
    assert "wifiConsoleBuf.errors" not in body


def test_stress_diagnostic_reads_counter_via_snapshot():
    source = DIAGNOSTICS.read_text(encoding="utf-8")
    body = _body(source, r"bool runStress\(\)")
    assert "serialBufSnapshot(serial0Buf).errors" in body
    assert "serial0Buf.errors" not in body
