"""串口/控制台行溢出整行丢弃与 pilot 校验和/SEQ 严格性契约（Issue #281）。"""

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

def test_command_parser_strict_checksum_hex_length_and_no_fallback():
    source = (COMMAND / "CommandParser.cpp").read_text(encoding="utf-8")
    body = _block_after(source, "bool parsePilotCommandLine(const String& line, int* throttle, int* steering, int* seq)")

    assert "if (cs.length() != 2 || !isHexDigit(cs.charAt(0)) || !isHexDigit(cs.charAt(1)))" in body
    assert "return false;" in body.split("if (cs.length() != 2", 1)[1].split("}", 1)[0]
    assert "if (cs.length()>=2)" not in body

    # 校验和按完整 payload 长度计算，不再截断到 259 字节临时缓冲
    assert "toCharArray" not in body
    assert "calcChecksum(payload.c_str(), plen)" in body
    assert "if (want != got) return false;" in body

    # parseHex2 原签名保留（模块拆分契约）
    assert "uint8_t parseHex2(const char* s)" in source


def test_command_parser_seq_is_unsigned_integer_with_existing_negative_guard():
    source = (COMMAND / "CommandParser.cpp").read_text(encoding="utf-8")
    import re
    pattern = (
        r"if \(!isUnsignedInteger\(seqStr\)\) return false;\s+"
        r"int parsedSeq = seqStr\.toInt\(\);\s+"
        r"if \(parsedSeq < 0\) return false;"
    )
    assert len(re.findall(pattern, source)) == 2
    assert source.count("if (parsedSeq < 0) return false;") == 2

    # throttle/steering 整数与范围校验保持不动
    assert "if (!isSignedInteger(throttleStr) || !isSignedInteger(steeringStr))" in source
    assert "if (t < -100 || t > 100 || s < -100 || s > 100)" in source
