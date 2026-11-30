#pragma once

// ── 主控板通信档案入口 ────────────────────────────────────────────────────────
// 串口角色对调开关 MUS4_SWAP_SERIAL0_SERIAL1 不再直接写在这里，而是由
// BoardProfile.h 按"主控板型号"决定（两块主控板的串口接线不同）：
//   python3 arduino-cli.py -c                 ← 板 A（当前主控板，默认）
//   python3 arduino-cli.py -c -D MUS4_BOARD_B ← 板 B（另一块主控板）
// 切换走构建参数（-D）或本机 gitignored 的 BoardProfile.local.h：不改本文件、
// 不产生 git diff、两块板的配置可同时存在于同一份代码里。
// 档案定义与选择优先级、以及"必需配置默认值必须 tracked"的纪律（v1.8.77 事故）
// 见 BoardProfile.h；角色映射的唯一实现点见 SerialRole.h。
#include "BoardProfile.h"

#define ENABLE_WIFI_CONSOLE
#ifdef ENABLE_WIFI_CONSOLE
#define ENABLE_WIFI_WEBSOCKET_TELEMETRY
#endif
// #define ENABLE_DIAGNOSTIC_COMMANDS
// #define ENABLE_SERIAL2_ECHO_TO_SERIAL0  // 调试：Serial2 收到的所有数据透传到 Serial0（hex dump 格式）
// #define ENABLE_BOOT_STEERING_SELF_TEST
#define ENABLE_AUTH_SERVICE  // 启用基于 eFuse 芯片 ID 的身份识别服务（CMD:READ_HW_ID 等）
// 云端上报开关（2026-11-30 停用）：默认上报地址 find-dkc.pages.dev 的域名
// 在 Cloudflare 权威 DNS 上仅剩 SOA、无 A/AAAA 记录，全网不可解析，设备持续
// POST /report -> -1 重试。用户确认「找 Donkey Car」功能不再需要，关闭开关后
// CloudReporter.cpp 走 #else 空操作分支，不再发起 HTTPS。保留 mus4_cloud 库与
// 默认地址 dormant，日后服务恢复直接取消注释即可。
// #define ENABLE_CLOUD_REPORT
#define ENABLE_FIRMWARE_AUTO_UPDATE  // 一键固件更新：后台查 GitHub Releases 新版本、自动下载暂存（补种到对面 OTA 槽位），Web Console 顶栏一键重启安装；发布约定见 scripts/publish_release.py（Tony=prerelease/Beta，main=stable）

// 固件更新的 GitHub 仓库（owner/name）。Release 约定：tag vX.Y.Z 与 BuildInfo.h
// 的版本号一致，资产名固定 MUS4_FW.ino.bin；Tony 分支发布为 prerelease（Beta
// 渠道），main 分支发布为 stable（GitHub latest）。
#define MUS4_UPDATE_REPO_DEFAULT "DonkeyDrift/Firmware"

// 云端上报地址默认值（公开端点、不含任何机密）：官方 find-dkc 站点。
// 本地 WirelessSecrets.h 里的 CLOUD_REPORT_URL 可覆盖它。
// 放在配置头里而不是只放 gitignore 的本地密钥文件：干净 worktree / 新 clone 里
// 没有 WirelessSecrets.h，曾因此让整块上报代码被静默编译掉（v1.8.77 车上固件即如此：
// 车在线却在网页上查不到）。
#define CLOUD_REPORT_URL_DEFAULT "https://find-dkc.pages.dev/report"

#ifndef ENABLE_WIFI_CONSOLE
#define ENABLE_GAMEPAD_MODE
#endif

#ifdef ENABLE_WIFI_CONSOLE
// v1.7.14 起默认禁用三种主机名发现（mDNS / NetBIOS / LLMNR）：在弱 Wi-Fi 下它们
// 的多播查询风暴 + mDNS 周期重启会和 AsyncWebSocket 的曲线/日志通道争资源，
// 实测会引发 ws disconnect 与曲线卡顿。注释掉本行即可恢复 .local 主机名发现。
#define DISABLE_WIFI_NAME_DISCOVERY
#ifndef DISABLE_WIFI_NAME_DISCOVERY
#define ENABLE_WIFI_NETBIOS_DISCOVERY
#define ENABLE_WIFI_LLMNR_DISCOVERY
#endif
#endif

#define MUS4_LOG_TARGET_SERIAL 0
#define MUS4_LOG_TARGET_WEB 1
#ifndef MUS4_LOG_TARGET
#ifdef ENABLE_WIFI_CONSOLE
#define MUS4_LOG_TARGET MUS4_LOG_TARGET_WEB
#else
#define MUS4_LOG_TARGET MUS4_LOG_TARGET_SERIAL
#endif
#endif

// RC Receiver Calibration Defaults (PWM pulse width in microseconds)
#define RC_THROTTLE_MIN 888
#define RC_THROTTLE_MID 1493
#define RC_THROTTLE_MAX 2149
#define RC_STEERING_MIN 872
#define RC_STEERING_MID 1488
#define RC_STEERING_MAX 2113

#define BUZZER_PIN 2

#define CH1_PIN 36 // Receiver PWM input CH1
#define CH2_PIN 39 // Receiver PWM input CH2
#define CH3_PIN 34 // Receiver PWM input CH3
#define CH4_PIN 26 // Receiver PWM input CH4
#define CH5_PIN 27 // Receiver PWM input CH5
#define CH6_PIN 35 // Receiver PWM input CH6

#define STEERING_PIN 23 // CH1 steering servo
#define THROTTLE_PIN 25 // CH2 throttle ESC

#define PWM_1 32 // PWM output channel 1
#define PWM_2 33 // PWM output channel 2

#define LED_PIN 5
#define NUM_LEDS 1
#define BRIGHTNESS 64
#define LED_TYPE WS2812B
#define COLOR_ORDER GRB

#define BAUD_RATE_0 115200
#define RX_1_PIN 16
#define TX_1_PIN 17
#define RX_2_PIN 19     // UART_SEL should be LOW to connect CPU
#define TX_2_PIN 18     // UART_SEL should be LOW to connect CPU
#define BAUD_RATE_1 115200
#define UART_SEL 12

#define SDA_PIN 21
#define SCL_PIN 22
#define I2C_SPEED 400000L

#define RC_CHANNEL_COUNT 6
#define CH_STEERING 0    // index of pwm_value[]
#define CH_THROTTLE 1    // index of pwm_value[]
#define CH_PARK 2        // index of pwm_value[]
#define CH_MODE 3        // index of pwm_value[]
#define CH_DRIFT 4       // index of pwm_value[]
#define CH_DRIFT_SCALE 5 // index of pwm_value[]

#define CAR_MODE_MANUAL 0    // 0: RC manual mode
#define CAR_MODE_SEMI_AUTO 1 // 1: Pilot steering with manual throttle
#define CAR_MODE_FULL_AUTO 2 // 2: autonomous driving mode
#define MODE_PWM_MANUAL_MAX 1250
#define MODE_PWM_FULL_AUTO_MIN 1750

#define PARK_LOCKED true     // Locked state
#define PARK_UNLOCKED false  // Unlocked state

// Park channel (CH3) hysteresis thresholds to avoid accidental park/unpark
// caused by PWM noise around the midpoint.
#define PARK_PWM_PRESS_THRESHOLD   1700  // µs: above this is considered pressed
#define PARK_PWM_RELEASE_THRESHOLD 1300  // µs: below this is considered released

#define RC_SIGNAL_TIMEOUT 1000000UL  // RC signal timeout (µs)
#define PILOT_SIGNAL_TIMEOUT_MS 500UL // Pilot(Serial1/上位机) 控制流失效保护超时(ms)：FULL_AUTO 下超时即油门清零、转向回中；SEMI_AUTO 下超时仅转向回中、油门仍由 RC 控制（DD 端 60Hz 发送，余量充足）
#define RC_PWM_MIN 800   // Minimum valid PWM (µs)
#define RC_PWM_MAX 2200  // Maximum valid PWM (µs)
#define ENABLE_RC_MCPWM_CAPTURE 0
#define RC_MCPWM_CAPTURE_RESOLUTION_HZ 1000000
#define RC_MCPWM_CAPTURE_GROUP_ID 0

#define PWM_FILTER_SIZE 5  // Sliding-window median filter size (5-7)

// Terminal control macros
#define CLEAR_SCREEN "\033[2J"         // Clear screen
#define CURSOR_HOME "\033[H"           // Move cursor to home position
#define CURSOR_UP(n) "\033[" #n "A"    // Move cursor up n rows
#define CURSOR_DOWN(n) "\033[" #n "B"  // Move cursor down n rows
#define CURSOR_RIGHT(n) "\033[" #n "C" // Move cursor right n columns
#define CURSOR_LEFT(n) "\033[" #n "D"  // Move cursor left n columns
#define SAVE_CURSOR "\033[s"           // Save cursor position
#define RESTORE_CURSOR "\033[u"        // Restore cursor position
#define HIDE_CURSOR "\033[?25l"        // Hide cursor
#define SHOW_CURSOR "\033[?25h"        // Show cursor

// Color macros
#define COLOR_RESET "\033[0m"
#define COLOR_RED "\033[31m"
#define COLOR_GREEN "\033[32m"
#define COLOR_YELLOW "\033[33m"
#define COLOR_BLUE "\033[34m"
#define COLOR_MAGENTA "\033[35m"
#define COLOR_CYAN "\033[36m"
#define COLOR_WHITE "\033[37m"

// Output control parameters
#define SENSOR_UPDATE_INTERVAL 2     // Sensor data update interval (ms) - ~500Hz
#define RC_DATA_UPDATE_INTERVAL 16   // MANUAL 模式下 T<t>S<s> 帧节奏 (ms) - ~60Hz
#define IMU_TELEMETRY_INTERVAL_MS 10 // Serial1 $IMU 帧节奏 (ms) - ~100Hz，对齐上位机 GRU W=16 ring buffer
#define MODE_PARK_HEARTBEAT_MS 1000  // Serial1 M<m>:P<p> 心跳 (ms) - 1Hz，状态变化时立即发
#define TELEM_WEB_LOG_INTERVAL_MS 100 // T..S.. 写 Web 日志的节流 (ms) - 10Hz，避免和曲线 WS 帧抢队列
#define RC_FILTER_UPDATE_INTERVAL 2   // RC filter update interval (ms) - ~500Hz, balances response and stability
#define UI_UPDATE_INTERVAL 2         // UI update interval (ms) - smooth 500Hz experience

// Waveform parameters
#ifndef WAVE_WIDTH
#define WAVE_WIDTH 20                 // Waveform width (reduced for performance)
#endif
#ifndef WAVE_HEIGHT
#define WAVE_HEIGHT 6                 // Waveform height (reduced for performance)
#endif

// ── v1.10.17 loop-hang fix：主 loop 解阻塞 + 看门狗 + 诊断 ─────────────────
// 病灶：同步 WebServer 的 handleClient() 在主 loopTask 内驱动，core 3.3.10 的
// NetworkClient::write() = select(1s)×10 次重试，客户端 TCP 停滞时单次 HTTP 应答
// 最长阻塞 ~20s，主 loop 的 RC 滤波/控制输出/Serial1 遥测全部冻结
//（实测 web_http_dt_max=18997ms）。且 Arduino core 的 app_main() 写死
// loopTaskWDTEnabled=false，loop 卡死不会自动复位。
// 修复三件套：
//   1) handleClient 移至独立 FreeRTOS 任务（WIFI_WEB_TASK_* 常量）；
//   2) loopTask 订阅 esp_task_wdt（LOOP_TASK_WDT_* 常量），真死机 ~5s 内 panic 复位；
//   3) 网络任务不订阅 TWDT——一次 HTTP OTA 上传会在 handleClient 内合法运行
//      数分钟，任何小于它的超时都会把正常 OTA 误判成死机；改用软看护
//     （WIFI_WEB_TASK_STALL_WARN_MS 告警日志 + STATUS 的 web_http_dt_max 指标），
//      控制安全由 loopTask TWDT 兜底。
// 网络任务创建失败（低堆下 8KB 栈分配可能失败）时回退主 loop 直驱，保留
// v1.10.16 行为：Web 仍可用但阻塞风险回归，可经 STATUS 的 web_http_dt_max 识别。

// 1=handleClient 由独立 FreeRTOS 任务驱动（默认）；0=回退主 loop 直驱（排查用）
#define WIFI_WEB_TASK_ENABLED 1
#define WIFI_WEB_TASK_NAME "wifi_web"        // FreeRTOS 任务名（ps/top 排查用）
#define WIFI_WEB_TASK_STACK_SIZE 8192        // 任务栈（bytes）：handler 链曾在 8KB loopTask 栈内运行，取同级
#define WIFI_WEB_TASK_PRIORITY 2             // 高于同核 cloud-report(1)，避免 TLS 握手饿死 Web 响应
#define WIFI_WEB_TASK_CORE 0                 // 绑核 0（PRO_CPU，Wi-Fi/LWIP 所在核）；控制回路 loopTask 固定核 1，物理隔离
#define WIFI_WEB_TASK_POLL_INTERVAL_MS 2     // 任务空闲轮询节奏（ms），HTTP 响应延迟仍远小于原阻塞量级
#define WIFI_WEB_TASK_STALL_WARN_MS 2000     // 单次 handleClient 超过该时长（且非 OTA 上传）打告警日志

// 1=loopTask 订阅 esp_task_wdt（默认）；0=仅保留帧耗时诊断不订阅
#define LOOP_TASK_WDT_ENABLED 1
#define LOOP_TASK_WDT_TIMEOUT_S 5            // 看门狗超时（秒）：正常帧 ~5-15ms，5s 可容忍偶发长帧又能及时拉起真死机
