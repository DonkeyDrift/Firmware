#pragma once
// FirmwareUpdater.h — 一键固件更新（GitHub Releases 自动查新 / 后台下载 / 暂存安装）
//
// 交互模型（对齐 DonkeyDrift/gym-donkeycar 的 simulator_updater 分阶段更新）：
//   1) STA 联网后后台任务查 GitHub Releases（Stable=releases/latest；
//      Beta=最新 prerelease），发现新版本即自动下载平台资产 MUS4_FW.ino.bin，
//      流式写入对面 OTA 槽位（补种语义：Update.end(true) 后把启动标志拨回
//      当前运行槽位，镜像落盘但本次不启动）；
//   2) 下载完成进入 staged 状态并在 NVS 置 upd_pending 标志。安装必须由用户
//      显式点一下（Web Console「重启安装」→ /api/update-install 切槽重启），
//      或者用户直接断电重启：下次开机 consumePendingBootInstall() 发现标志
//      且对面槽镜像有效时自动切槽重启一次完成安装；
//   3) 来源渠道在设置里选择（stable / beta），持久化于 NVS "mus4"/upd_channel。
//
// 安全语义与既有 OTA 完全一致：
//   - 下载写闪存期间 forceWifiOtaParkLocked() 强制 Park Locked + OTA 故障灯效，
//     结束/失败后归还；期间不设 os.inProgress（Web Console 正常可用）。
//   - 与手动 OTA 上传互斥：手动上传开始时 noteManualOverride() 让后台下载
//     干净中止（手动优先），并清除 staged 状态（手动镜像优先）。
//   - TLS/下载走独立 core0 worker（参考 CloudReporter 的低堆门限经验），
//     每次尝试新建并释放 TLS 会话（不跨跳复用 keep-alive）。
//
// 默认关闭：需在 FirmwareConfig.h 打开 ENABLE_FIRMWARE_AUTO_UPDATE；
// 目标仓库取 MUS4_UPDATE_REPO_DEFAULT（当前固定 DonkeyDrift/Firmware）。

#include <Arduino.h>

#include "FirmwareConfig.h"

#if defined(ENABLE_WIFI_CONSOLE) && defined(ENABLE_FIRMWARE_AUTO_UPDATE)

namespace mus4update {

/// 更新状态机的对外状态（/api/update-status 与前端顶栏按钮共用）。
enum UpdState : uint8_t {
    UPD_IDLE = 0,        ///< 无更新（或已是最新）
    UPD_CHECKING,        ///< 正在查询 GitHub Releases
    UPD_AVAILABLE,       ///< 发现新版本（尚未开始/尚未完成下载）
    UPD_DOWNLOADING,     ///< 正在后台下载并写入对面槽位
    UPD_STAGED,          ///< 镜像已暂存，等待用户点「重启安装」（或下次开机自动装）
    UPD_ERROR,           ///< 本轮检查/下载失败（error 带原因；下轮检查自动重试）
};

/// 状态快照（POD，跨任务安全：字段由互斥锁保护）。
struct UpdStatus {
    UpdState state = UPD_IDLE;
    uint8_t percent = 0;                 ///< DOWNLOADING 时的下载百分比
    char latestTag[24] = "";             ///< 来源渠道的最新版本 tag（未知为 ""）
    char stagedTag[24] = "";             ///< 已暂存待装的版本 tag（无则为 ""）
    char error[96] = "";                 ///< 最近一次失败原因（无则为 ""）
};

/// 启动时从 NVS "mus4"/upd_channel 装载渠道偏好（缺省 stable）。
void loadUpdateChannelPreference();

/// 当前渠道名（"stable" 或 "beta"）。
const char* updateChannelName();

/// 切换渠道并持久化；成功后立即强制重新检查。非法渠道名返回 false。
bool saveUpdateChannelPreference(const char* channel);

/// 读取状态快照（可在任意任务调用）。
UpdStatus getFirmwareUpdateStatus();

/// 强制立即检查（POST /api/update-check；绕过 24h 缓存节奏）。
void requestFirmwareUpdateCheck();

/// 是否有已暂存待装的更新（staged 状态或 NVS upd_pending 标志）。
bool hasStagedFirmwareUpdate();

/// 用户点了「重启安装」：校验对面槽镜像后切换启动标志并清除 NVS 待装标志。
/// 返回 true 表示已切槽，调用方应 ACK 后重启设备。
bool applyStagedFirmwareInstall();

/// 主循环每轮调用：STA 就绪后把到期的查新/下载 job 提交给云端 TLS worker；
/// 云端未启用时才回退到独立 worker（未启用本库时为空操作）。
void updateFirmwareUpdater();

/// 交给云端 TLS worker 的一次性查新/下载 job（复用其任务栈，避免额外 8KB
/// worker 把 8BIT 池压到 TLS 握手峰值以下）。
void runFirmwareUpdateJob();

/// 开机调用（setup 早期）：NVS upd_pending 置位且对面槽镜像有效时，切换启动
/// 标志并清除标志。返回 true 表示必须重启以进入暂存镜像（断电重启的自动安装）。
bool consumePendingBootInstall();

/// 手动 OTA 上传开始 / 手动切槽前的让位钩子：通知后台下载干净中止（手动
/// 优先），并清除 staged 状态与 NVS 待装标志。当前正在下载时最多等待 2s；
/// worker 未让出则返回 false（调用方应拒绝手动操作），成功让位返回 true。
bool noteManualOverride();

}  // namespace mus4update

#else  // 未启用：编译期退化为空操作，调用点无需条件编译

namespace mus4update {

struct UpdStatus {};
inline void loadUpdateChannelPreference() {}
inline const char* updateChannelName() { return "stable"; }
inline bool saveUpdateChannelPreference(const char*) { return false; }
inline UpdStatus getFirmwareUpdateStatus() { return UpdStatus(); }
inline void requestFirmwareUpdateCheck() {}
inline bool hasStagedFirmwareUpdate() { return false; }
inline bool applyStagedFirmwareInstall() { return false; }
inline void updateFirmwareUpdater() {}
inline void runFirmwareUpdateJob() {}
inline bool consumePendingBootInstall() { return false; }
inline bool noteManualOverride() { return true; }

}  // namespace mus4update

#endif  // ENABLE_WIFI_CONSOLE && ENABLE_FIRMWARE_AUTO_UPDATE
