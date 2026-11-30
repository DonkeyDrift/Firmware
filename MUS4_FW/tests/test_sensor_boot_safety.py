import re
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SKETCH = (PROJECT_ROOT / "MUS4_FW.ino").read_text(encoding="utf-8")
ACTUATOR = (PROJECT_ROOT / "libraries/mus4_safety/src/ActuatorOutput.cpp").read_text(encoding="utf-8")
SENSORS = (PROJECT_ROOT / "libraries/mus4_i2c/src/Sensors.cpp").read_text(encoding="utf-8")


def _function_body(source, signature):
    match = re.search(rf"{re.escape(signature)}\s*\{{(.*?)^\}}", source, re.DOTALL | re.MULTILINE)
    assert match is not None, f"未找到 {signature}"
    return match.group(1)


def test_actuator_and_park_are_initialized_before_sensors():
    sensor_pos = SKETCH.index("setup_ina219();")
    assert SKETCH.index("setupActuatorOutput();") < sensor_pos
    assert SKETCH.index("rc_data.park = PARK_LOCKED;") < sensor_pos
    assert SKETCH.index("car_output.park = PARK_LOCKED;") < sensor_pos
    assert SKETCH.index("emergencyStopState = EST_IDLE;") < sensor_pos


def test_actuator_setup_immediately_writes_neutral_pwm():
    body = _function_body(ACTUATOR, "void setupActuatorOutput()")
    assert "ledcWriteChannel(CH_STEERING, servo_mid_v);" in body
    assert "ledcWriteChannel(CH_THROTTLE, motor_mid_v);" in body


def test_sensor_init_failures_return_invalid_instead_of_blocking_boot():
    ina_body = _function_body(SENSORS, "void setup_ina219()")
    mpu_body = _function_body(SENSORS, "void setup_mpu6050()")
    assert "while (1)" not in ina_body
    assert "while (1)" not in mpu_body
    assert "ina219Data.valid = false;" in ina_body
    assert "mpu6050Data.valid = false;" in mpu_body
