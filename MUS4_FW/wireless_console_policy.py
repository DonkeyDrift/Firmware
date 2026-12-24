# 与固件 isWirelessCommandAllowed（WirelessConsole.cpp）逐条对齐的匹配语义：
# - PUBLIC/OTA/校准/显示日志/WIFI_STA_APPLY|CLEAR/TEST 系：固件 equalsIgnoreCase，
#   即 strip 后忽略大小写的精确等值（不允许带参数后缀）；
# - AUTH: / SERVO_MID 系 / WIFI_STA_SSID: / WIFI_STA_PASSWORD: / MODE：固件
#   startsWith，大小写敏感前缀；MOTOR_MID 查询为精确匹配，设置前缀需 Park。
PUBLIC_COMMANDS = {"PING", "STATUS", "WIFI_STA_STATUS"}
AUTH_PREFIX = "AUTH:"
PARK_LOCKED_COMMANDS = {"TEST", "TEST_TUI", "BENCH", "STRESS", "REGRESS", "FILTER_TEST", "STEER_CAL", "CAL_SAVE", "CAL_RETRY", "CAL_ABORT", "CAL_RESET", "CAL_STATUS", "JOYSTICK_CAL", "JOYSTICK_SAVE", "JOYSTICK_RETRY", "JOYSTICK_ABORT", "JOYSTICK_RESET"}
GENERAL_AUTHENTICATED_COMMANDS = {"ANSI", "NOANSI", "FILTER_DEBUG", "LOG_WEB", "LOG_SERIAL", "JOYSTICK_STATUS", "MOTOR_MID"}
GENERAL_AUTHENTICATED_PREFIXES = ("SERVO_MID", "THROTTLE_MIN", "THROTTLE_MAX")
PARK_LOCKED_PREFIXES = ("MOTOR_MID ",)
WIFI_STA_CONFIG_COMMANDS = {"WIFI_STA_APPLY", "WIFI_STA_CLEAR"}
WIFI_STA_CONFIG_PREFIXES = ("WIFI_STA_SSID:", "WIFI_STA_PASSWORD:")
CALIBRATION_COMMANDS = {"STEER_CAL", "CAL_SAVE", "CAL_RETRY", "CAL_ABORT", "CAL_RESET", "CAL_STATUS", "JOYSTICK_CAL", "JOYSTICK_SAVE", "JOYSTICK_RETRY", "JOYSTICK_ABORT", "JOYSTICK_RESET"}
OTA_OPEN_COMMANDS = {"ENABLE_OTA"}
OTA_STATUS_COMMANDS = {"OTA_STATUS"}
OTA_CLOSE_COMMANDS = {"DISABLE_OTA"}


def normalize_wireless_command(line):
    return line.strip().split(":", 1)[0].upper()


def is_control_command(line):
    parts = line.strip().split(":")
    if len(parts) < 2:
        return False
    try:
        int(parts[0])
        int(parts[1].split("*", 1)[0])
    except ValueError:
        return False
    return True


def is_wireless_mode_command(line):
    # 与固件 isWirelessModeCommand 一致：前缀大小写敏感（startsWith），
    # 参数去空白后必须是单个字符 0/1/2。
    if not line.startswith("MODE ") and not line.startswith("MODE:"):
        return False
    arg = line[5:].strip()
    return len(arg) == 1 and arg in "012"


def is_wireless_command_allowed(line, authenticated, park_locked, *, dev_mode=False, origin="tcp", auth_disabled=False):
    stripped = line.strip()
    upper = stripped.upper()
    # DEV ON 仅对 Web 来源放权"OTA + Web 配置 + 显示/日志切换 + WIFI_STA_*"。
    # 控制命令与 Park 锁定诊断命令始终要求 authenticated；见
    # docs/Plan/DEV模式影响面与运行逻辑映射.md §3。
    web_dev_mode = dev_mode and origin == "web"
    # 控制台密码为空时（auth_disabled）视为已认证，镜像固件
    # isWirelessConsoleAuthDisabled()（WifiConsoleTypes.h）。
    authed = authenticated or auth_disabled
    # 固件 equalsIgnoreCase：精确等值（"ping:1" 这类带后缀的形式不放行）。
    if upper in PUBLIC_COMMANDS:
        return True
    # 固件 startsWith("AUTH:")：大小写敏感，小写 "auth:pw" 不放行（固件按
    # 未认证控制命令回 NACK:UNAUTHORIZED）。
    if stripped.startswith(AUTH_PREFIX):
        return True
    if upper in OTA_OPEN_COMMANDS:
        return (web_dev_mode or authed) and park_locked
    if upper in OTA_STATUS_COMMANDS or upper in OTA_CLOSE_COMMANDS:
        return web_dev_mode or authed
    # DEV ON 显式白名单：显示/日志切换、Wi-Fi STA 配置类命令。
    # SERVO_MID/THROTTLE_MIN/THROTTLE_MAX 与 WIFI_STA_SSID:/
    # WIFI_STA_PASSWORD: 为大小写敏感前缀，其余为 equalsIgnoreCase 精确等值。
    if (upper in GENERAL_AUTHENTICATED_COMMANDS
            or stripped.startswith(GENERAL_AUTHENTICATED_PREFIXES)
            or upper in WIFI_STA_CONFIG_COMMANDS
            or stripped.startswith(WIFI_STA_CONFIG_PREFIXES)):
        return authed or web_dev_mode
    # DEV ON 允许校准命令免认证（但仍需 Park 锁定）。
    if web_dev_mode and upper in CALIBRATION_COMMANDS:
        return park_locked
    # 其余命令（控制 / 诊断）不读 webDevMode，严格要求认证。
    if not authed:
        return False
    # 模式命令需认证，Park 锁定下也允许（油门仍钳 0）；前缀大小写敏感。
    if is_wireless_mode_command(stripped):
        return True
    if upper in PARK_LOCKED_COMMANDS or stripped.startswith(PARK_LOCKED_PREFIXES):
        return park_locked
    return is_control_command(line)


def redact_wireless_console_line(line):
    stripped = line.strip()
    # 与固件 redactWirelessConsoleLine 一致：前缀大小写敏感，
    # 小写 "auth:…" 不脱敏（与固件同样按原文记录）。
    if stripped.startswith("AUTH:"):
        return "AUTH:<redacted>"
    if stripped.startswith("WIFI_STA_PASSWORD:"):
        return "WIFI_STA_PASSWORD:<redacted>"
    # WIFI|<ssid>|<password>（Serial2 上位机配网协议）：保留 ssid，脱敏密码段。
    # 与固件 startsWith("WIFI|") 一致，大小写敏感，不经过 normalize 大写化。
    if line.startswith("WIFI|"):
        second_pipe = line.find("|", 5)
        if second_pipe > 5:
            return line[:second_pipe + 1] + "<redacted>"
        return "WIFI|<redacted>"
    return line


def is_web_command_allowed(line, authenticated, park_locked, dev_mode=False, auth_disabled=False):
    return is_wireless_command_allowed(line, authenticated, park_locked, dev_mode=dev_mode, origin="web", auth_disabled=auth_disabled)


def is_local_ota_open_command_allowed(line, password, park_locked):
    prefix = "ENABLE_OTA:"
    return line.startswith(prefix) and line[len(prefix):] == password


def is_local_ota_status_command(line):
    return line.strip().upper() == "OTA_STATUS"


def is_local_ota_close_command(line):
    return line.strip().upper() == "DISABLE_OTA"


def select_log_target(configured, wifi_console_enabled):
    if configured == "serial":
        return "serial"
    if configured == "web" and wifi_console_enabled:
        return "web"
    if configured is None and wifi_console_enabled:
        return "web"
    return "serial"


def describe_wifi_mode(ap_enabled, sta_configured, sta_connected):
    if not ap_enabled:
        return "off"
    if sta_configured and sta_connected:
        return "ap_sta_connected"
    if sta_configured:
        return "ap_sta_pending"
    return "ap"


def format_network_status(
    ap_ip,
    web_port,
    sta_configured,
    sta_connected,
    sta_ip,
    ap_ssid="MUS4-DEBUG",
    sta_ssid="",
    free_heap=0,
    min_free_heap=0,
    ws_queue_full_skip=0,
    ws_max_backlog=0,
    ws_connects=0,
    ws_disconnects=0,
    web_update_dt_max=0,
    web_sample_dt_max=0,
    web_http_dt_max=0,
    web_ws_dt_max=0,
    http_status_count=0,
    http_log_count=0,
    http_data_count=0,
    http_cmd_count=0,
    http_status_dt_max=0,
    http_log_dt_max=0,
    http_data_dt_max=0,
    http_cmd_dt_max=0,
):
    normalized_sta_ip = sta_ip if sta_connected and sta_ip else "0.0.0.0"
    return (
        f"web_port={web_port} free_heap={free_heap} min_free_heap={min_free_heap} "
        f"ws_queue_full_skip={ws_queue_full_skip} ws_max_backlog={ws_max_backlog} "
        f"ws_connects={ws_connects} ws_disconnects={ws_disconnects} "
        f"web_update_dt_max={web_update_dt_max} web_sample_dt_max={web_sample_dt_max} "
        f"web_http_dt_max={web_http_dt_max} web_ws_dt_max={web_ws_dt_max} "
        f"http_status_count={http_status_count} http_log_count={http_log_count} "
        f"http_data_count={http_data_count} http_cmd_count={http_cmd_count} "
        f"http_status_dt_max={http_status_dt_max} http_log_dt_max={http_log_dt_max} "
        f"http_data_dt_max={http_data_dt_max} http_cmd_dt_max={http_cmd_dt_max} "
        f"ap_ssid=\"{ap_ssid}\" ap_ip={ap_ip} "
        f"sta_configured={1 if sta_configured else 0} "
        f"sta_connected={1 if sta_connected else 0} "
        f"sta_ssid=\"{sta_ssid}\" sta_ip={normalized_sta_ip}"
    )


def format_wifi_sta_state(
    configured,
    connected,
    timed_out,
    connecting,
    ssid,
    password_set,
    ap_ip,
    sta_ip,
    last_error="",
    last_error_message="",
):
    normalized_sta_ip = sta_ip if connected and sta_ip else "0.0.0.0"
    normalized_error = "" if connected else last_error
    normalized_message = "" if connected else last_error_message
    return {
        "configured": bool(configured),
        "connected": bool(connected),
        "timed_out": bool(timed_out),
        "connecting": bool(connecting),
        "ssid": ssid,
        "password_set": bool(password_set),
        "ap_ip": ap_ip,
        "sta_ip": normalized_sta_ip,
        "last_error": normalized_error,
        "last_error_message": normalized_message,
    }


def is_ota_window_active(now_ms, deadline_ms, *, dev_mode=False):
    return dev_mode or (deadline_ms > 0 and now_ms < deadline_ms)


def should_emit_serial1_telemetry(ota_window_open, ota_in_progress):
    # v1.7.8 起：仅在 OTA 真正传输期间暂停 Serial1，避免 DEV ON 时 windowOpen
    # 长期为 True 阻塞与上位机通信。窗口仅打开但未传输不影响 Serial1。
    # 详见 docs/Plan/DEV模式影响面与运行逻辑映射.md §2.3。
    _ = ota_window_open  # 保留参数以维持调用方签名稳定
    return not ota_in_progress


# --- Serial1 上行协议格式化（镜像 ESP32 固件 v1.7.9）---
# 上位机 DonkeyCar `donkeycar/parts/actuator.py::Arduino` / `ArdImu` 按下列字面量解析。
# 桌面侧仿真 / Tub 录制回放 / 单元测试可以直接拼出与固件一致的字节流。

def format_serial1_manual_frame(throttle, steering):
    """MANUAL 模式下人工油门转向帧：`T<t>S<s>\\n`，无冒号。

    取值范围与固件 ACK/NACK 范围一致（[-100, 100]）。
    """
    if not isinstance(throttle, int) or not isinstance(steering, int):
        raise TypeError("throttle/steering 必须是整数")
    if throttle < -100 or throttle > 100 or steering < -100 or steering > 100:
        raise ValueError(f"超出范围：throttle={throttle} steering={steering}")
    return f"T{throttle}S{steering}\n"


def format_serial1_mode_park_frame(mode, park):
    """模式+Park 帧：`M<m>:P<p>\\n`，状态变化时立即发 + 1 Hz 心跳。

    m ∈ {0,1,2} 对应 MANUAL/SEMI_AUTO/FULL_AUTO；p ∈ {0,1} 对应 UNLOCKED/LOCKED。
    """
    if mode not in (0, 1, 2):
        raise ValueError(f"mode 必须是 0/1/2：{mode}")
    if park not in (0, 1):
        raise ValueError(f"park 必须是 0/1：{park}")
    return f"M{mode}:P{park}\n"


def format_imu_telemetry_line(*, seq, ts_ms, ax, ay, az, gx, gy, gz):
    """IMU 上行帧：`$IMU,seq,ts_ms,ax,ay,az,gx,gy,gz\\n`。

    - 单位：加速度 m/s²，角速度 rad/s（与 Adafruit_MPU6050 输出一致）。
    - seq 用 uint16_t 自然回绕（0..65535）。
    - 浮点字段保留 4 位小数，与现有 Tub JSON 精度一致。
    - 无校验位：上位机仅靠 seq 单调检测丢帧。
    """
    seq_u16 = int(seq) & 0xFFFF
    return (
        f"$IMU,{seq_u16},{int(ts_ms)},"
        f"{float(ax):.4f},{float(ay):.4f},{float(az):.4f},"
        f"{float(gx):.4f},{float(gy):.4f},{float(gz):.4f}\n"
    )


def should_force_park_for_ota(park_guard_active, ota_in_progress, *, dev_mode=False):
    return park_guard_active or ota_in_progress


def dev_mode_ota_state(dev_mode, ota_window_open):
    return {
        "ota_window_open": bool(dev_mode or ota_window_open),
        "park_guard_active": False,
    }


def authenticate_wireless_command(line, password):
    prefix = "AUTH:"
    return line.startswith(prefix) and line[len(prefix):] == password


class WirelessLineBuffer:
    """镜像 SerialBuf 行读取语义（SerialLineReader.cpp 与 TCP 控制台行缓冲）。

    超长行在溢出后整行丢弃直到 '\\n'，不输出截断前缀也不执行尾巴片段；
    overflowed 对应当前行是否处于溢出状态，dropped_lines 累计丢弃的超长行数。
    """

    def __init__(self, max_length=255):
        self.max_length = max_length
        self._buffer = []
        self.overflowed = False
        self.dropped_lines = 0

    def feed(self, text):
        lines = []
        for char in text:
            if char == "\r":
                continue
            if char == "\n":
                if self.overflowed:
                    self._buffer = []
                    self.overflowed = False
                    continue
                lines.append("".join(self._buffer))
                self._buffer = []
                continue
            if self.overflowed:
                continue
            if len(self._buffer) < self.max_length:
                self._buffer.append(char)
            else:
                self._buffer = []
                self.overflowed = True
                self.dropped_lines += 1
        return lines


class WebLogBuffer:
    def __init__(self, capacity=64):
        self.capacity = capacity
        self._entries = []
        self._next_seq = 1
        self.dropped = 0

    def append(self, now_ms, source, line):
        entry = {"seq": self._next_seq, "t": now_ms, "src": source, "line": line}
        self._next_seq += 1
        if len(self._entries) >= self.capacity:
            self._entries.pop(0)
            self.dropped += 1
        self._entries.append(entry)
        return entry["seq"]

    def since(self, seq):
        return [entry for entry in self._entries if entry["seq"] > seq]


def format_web_data_point(seq, now_ms, control, rc, pilot, sensor, drift=None):
    drift = drift or {}
    return {
        "seq": seq,
        "t": now_ms,
        "thr": control["throttle"],
        "str": control["steering"],
        "mode": control["mode"],
        "park": 1 if control["park"] else 0,
        "rct": rc["throttle"],
        "rcs": rc["steering"],
        "ch1": rc.get("ch1", rc["steering"]),
        "ch2": rc.get("ch2", rc["throttle"]),
        "ch3": rc.get("ch3", 1500),
        "ch4": rc.get("ch4", 1500),
        "ch5": rc.get("ch5", 1000),
        "ch6": rc.get("ch6", 1500),
        "pt": pilot["throttle"],
        "ps": pilot["steering"],
        "cur": sensor["current_mA"],
        "vol": sensor["voltage"],
        "gz": sensor["gyroZ"],
        "de": 1 if drift.get("enabled", False) else 0,
        "da": 1 if drift.get("active", False) else 0,
        "dc": drift.get("compensation", 0.0),
        "gzf": drift.get("gyroZFiltered", 0.0),
    }


def format_tub_package(started_ms, stopped_ms, samples, schema="mus4.web_data_point.tub.v1"):
    return {
        "schema": schema,
        "source": "mus4-web-console",
        "started_ms": started_ms,
        "stopped_ms": stopped_ms,
        "count": len(samples),
        "samples": samples,
    }
