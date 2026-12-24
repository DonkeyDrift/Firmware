"""JOYSTICK_RETRY 初始化路径契约（Issue #285）。"""

import pathlib


PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
JOYSTICK_CAL_CPP = PROJECT_ROOT / "libraries" / "mus4_control" / "src" / "JoystickCalibration.cpp"
DISPATCHER_CPP = PROJECT_ROOT / "libraries" / "mus4_command" / "src" / "CommandDispatcher.cpp"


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


def test_handle_joystick_retry_delegates_to_start_calibration_with_state_guard():
    source = DISPATCHER_CPP.read_text(encoding="utf-8")
    body = _block_after(source, "static bool handleJoystickRetry(Print& out)")

    assert "joystick_cal_state != JoystickCalState::DONE" in body
    assert "NACK:JOYSTICK_NOT_DONE" in body
    assert "startJoystickCalibration(out)" in body
    assert "joystick_cal_temp_min" not in body
    assert "joystick_cal_temp_max" not in body
    assert "joystick_cal_state = JoystickCalState::CENTERING" not in body
    assert body.index("NACK:JOYSTICK_NOT_DONE") < body.index("startJoystickCalibration(out)")
    assert "out.println(\"ACK:JOYSTICK_RETRY\");" in body
