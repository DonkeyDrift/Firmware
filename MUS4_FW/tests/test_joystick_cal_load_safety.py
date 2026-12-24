"""摇杆校准加载与 map 除零守卫契约（Issue #284）。"""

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


def test_load_joystick_calibration_validates_both_axes_and_legacy_path():
    source = JOYSTICK_CAL_CPP.read_text(encoding="utf-8")
    body = _block_after(source, "void loadJoystickCalibration()")
    legacy_block = _block_after(source, "else if (prefs().isKey(MUS4_PREF_STEER_MIN_KEY))")

    # 新键路径：steering/throttle 在 prefs().end() 前都做 sanitizeLoadedAxis
    sanitize_pos = body.index("sanitizeLoadedAxis(joystick_cal.steering")
    end_pos = body.rindex("prefs().end();")
    assert sanitize_pos < end_pos
    assert "sanitizeLoadedAxis(joystick_cal.throttle" in body

    # legacy 迁移路径：保存/提前 return 前先清理非法值，并保留限幅加载在 return 前（#196）
    assert "sanitizeLoadedAxis(joystick_cal.steering" in legacy_block
    assert legacy_block.index("sanitizeLoadedAxis") < legacy_block.index("saveJoystickCalibration()")
    assert legacy_block.index("loadThrottleOutputLimits()") < legacy_block.rindex("return;")


def test_sanitize_loaded_axis_disables_invalid_calibration_and_restores_defaults():
    source = JOYSTICK_CAL_CPP.read_text(encoding="utf-8")
    body = _block_after(source, "static void sanitizeLoadedAxis(")

    assert "validateJoystickCalibration(axis)" in body
    assert "enabledFlag = false;" in body
    assert "axis.min_pwm = default_min;" in body
    assert "axis.mid_pwm = default_mid;" in body
    assert "axis.max_pwm = default_max;" in body


def test_map_joystick_axis_never_divides_by_invalid_span():
    source = JOYSTICK_CAL_CPP.read_text(encoding="utf-8")
    body = _block_after(source, "int mapJoystickAxis(")

    assert "default_min == default_mid || default_mid == default_max" in body
    assert "if (!enabled || !validateJoystickCalibration(cal))" in body
    assert body.index("if (!enabled || !validateJoystickCalibration(cal))") < body.index("map(pwm,")
    assert "map(pwm, cal.min_pwm, cal.mid_pwm, -100, 0)" in body
    assert "map(pwm, cal.mid_pwm, cal.max_pwm, 0, 100)" in body
