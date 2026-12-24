"""串口/控制台行溢出整行丢弃与 pilot 校验和/SEQ 严格性契约（Issue #280）。"""

import pathlib


PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
CORE = PROJECT_ROOT / "libraries" / "mus4_core" / "src"
COMMAND = PROJECT_ROOT / "libraries" / "mus4_command" / "src"
WIFI_MANAGER = PROJECT_ROOT / "libraries" / "mus4_wifi" / "src" / "WifiManager.cpp"


def _block_after(source, marker):
    idx = source.index(marker)
    brace_start = source.index("{", idx)
    depth = 0
    for i in range(brace_start, len(source)):
        if source[i] == "{":
            depth += 1
        elif source[i] == "}":
            depth -= 1
            if depth == 0:
                return source[brace_start + 1:i]
    raise AssertionError(f"unbalanced braces after marker: {marker}")

def test_serial_line_reader_drops_overlong_line_before_dispatch():
    source = (COMMAND / "SerialLineReader.cpp").read_text(encoding="utf-8")
    body = _block_after(source, "void readSerialBuf(HardwareSerial& ser, SerialBuf& sb)")

    assert "if (sb.overflow)" in body
    dispatch_pos = body.index("dispatchCommandLine(line, out, sb, /*pilotSilent=*/true);")
    assert body.index("if (sb.overflow)") < dispatch_pos

    # 溢出分支只做丢弃/复位，绝不调用 dispatchCommandLine
    import re
    overflow_blocks = [
        m.group("blk") for m in re.finditer(r"if \(sb\.overflow\)\s*\{(?P<blk>.*?)\}", body, re.DOTALL)
    ]
    assert len(overflow_blocks) == 2  # '\n' 复位丢弃 + 普通字符丢弃
    for blk in overflow_blocks:
        assert "continue;" in blk
        assert "dispatchCommandLine" not in blk

    # 每条溢出行的错误计数只在首次溢出时加一次
    assert body.count("serialBufIncrementErrors(sb);") == 1
    assert "sb.buf[sb.len++] = (char)c;" in body


def test_wifi_tcp_console_drops_overlong_line_and_sends_one_nack_per_line():
    source = WIFI_MANAGER.read_text(encoding="utf-8")
    loop_body = _block_after(source, "while (wifiConsoleClient.available())")

    assert loop_body.count("processWirelessConsoleLine(line, out, WIRELESS_ORIGIN_TCP);") == 1
    assert loop_body.count("NACK:OVERFLOW") == 1  # 不再逐字节刷屏 NACK
    assert loop_body.count("serialBufIncrementErrors(wifiConsoleBuf);") == 1  # 每行只计一次

    import re
    overflow_blocks = [
        m.group("blk") for m in re.finditer(r"if \(wifiConsoleBuf\.overflow\)\s*\{(?P<blk>.*?)\}", loop_body, re.DOTALL)
    ]
    assert len(overflow_blocks) == 2
    for blk in overflow_blocks:
        assert "continue;" in blk
        assert "processWirelessConsoleLine" not in blk
    # 只有 '\n' 分支的溢出处理发 NACK:OVERFLOW（恰好 1 次且位于复位 overflow 的分支内）
    nack_blocks = [blk for blk in overflow_blocks if "NACK:OVERFLOW" in blk]
    assert len(nack_blocks) == 1
    assert "wifiConsoleBuf.overflow = false;" in nack_blocks[0]


