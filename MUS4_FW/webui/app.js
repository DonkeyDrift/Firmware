try{let t=window.matchMedia('(prefers-color-scheme: light)').matches?'light':'dark';document.documentElement.dataset.theme=t}catch(e){}

try{var _q=location.search,_b=document.body;_b.classList.add('preinit');if(_q.indexOf('embedded=1')>=0)_b.classList.add('embedded');if(_q.indexOf('settings=1')>=0)_b.classList.add('settings');if(_q.indexOf('wifi=1')>=0)_b.classList.add('wifi');setTimeout(function(){_b.classList.remove('preinit')},2000)}catch(e){try{document.body.classList.remove('preinit')}catch(_e){}}


var _launcherIp='192.168.3.41',_launcherIpAge=-1;function _applyLauncherStatus(txt){const m=txt.match(/host_ip=(\S+)/);if(m&&m[1]){_launcherIp=m[1];const a=txt.match(/host_ip_age_s=(\d+)/);_launcherIpAge=a?+a[1]:-1;}}async function _fetchLauncherIp(){try{const r=await fetch('/api/status');_applyLauncherStatus(await r.text())}catch(e){}}_fetchLauncherIp();
const log=document.getElementById('log'),cmd=document.getElementById('cmd'),cmdTarget=document.getElementById('cmdTarget'),newTermBtn=document.getElementById('newTermBtn'),statusBox=document.getElementById('status'),devModeModal=document.getElementById('devModeModal'),versionLabel=document.getElementById('versionLabel'),apSsid=document.getElementById('apSsid'),apPreview=document.getElementById('apPreview'),apNotice=document.getElementById('apNotice'),apSaveBtn=document.getElementById('apSaveBtn'),wifiApModal=document.getElementById('wifiApModal'),staSsid=document.getElementById('staSsid'),staPassword=document.getElementById('staPassword'),staPasswordEye=document.getElementById('staPasswordEye'),staNotice=document.getElementById('staNotice'),wifiScanPopover=document.getElementById('wifiScanPopover'),wifiScanStatus=document.getElementById('wifiScanStatus'),wifiScanList=document.getElementById('wifiScanList'),wifiStaModal=document.getElementById('wifiStaModal'),wifiStaFailureModal=document.getElementById('wifiStaFailureModal'),wifiStaFailureText=document.getElementById('wifiStaFailureText'),wifiStaHandoffModal=document.getElementById('wifiStaHandoffModal'),wifiStaHandoffText=document.getElementById('wifiStaHandoffText'),toast=document.getElementById('toast'),networkCard=document.getElementById('networkCard'),networkApTab=document.getElementById('networkApTab'),networkStaTab=document.getElementById('networkStaTab'),networkValue=document.getElementById('networkValue'),networkSsidValue=document.getElementById('networkSsidValue'),voltageCard=document.getElementById('voltageCard'),voltageValue=document.getElementById('voltageValue'),voltageSub=document.getElementById('voltageSub'),chartPanel=document.getElementById('chartPanel'),canvas=document.getElementById('chart'),ctx=canvas.getContext('2d'),thrMeta=document.getElementById('thrMeta'),strMeta=document.getElementById('strMeta'),gzMeta=document.getElementById('gzMeta'),modeCard=document.getElementById('modeCard'),modeValue=document.getElementById('modeValue'),modeSub=document.getElementById('modeSub'),parkCard=document.getElementById('parkCard'),parkValue=document.getElementById('parkValue'),parkSub=document.getElementById('parkSub'),driftCard=document.getElementById('driftCard'),driftValue=document.getElementById('driftValue'),driftSub=document.getElementById('driftSub'),driftNeedle=document.getElementById('driftNeedle'),chValues=[1,2,3,4,5,6].map(n=>document.getElementById('ch'+n+'Value'));
const reconnectOverlay=document.getElementById('reconnectOverlay');
const joystickCalModal=document.getElementById('joystickCalModal'),joystickCalStepText=document.getElementById('joystickCalStepText'),joystickCalLive=document.getElementById('joystickCalLive'),joystickCalActionBtn=document.getElementById('joystickCalActionBtn'),joystickCalRetryBtn=document.getElementById('joystickCalRetryBtn'),joystickCalSaveBtn=document.getElementById('joystickCalSaveBtn'),joystickCalStatus=document.getElementById('joystickCalStatus');
const LANG_STORAGE_KEY='mus4.ui.lang';
let connectionLost=false,reconnectTimer=0;
const ICON_PAUSE='<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="4" width="4" height="16" rx="1"/><rect x="14" y="4" width="4" height="16" rx="1"/></svg>';
const ICON_PLAY='<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>';
const ICON_CLEAR='<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M6 19c0 1.1.9 2 2 2h8c1.1 0 2-.9 2-2V7H6v12zM19 4h-3.5l-1-1h-5l-1 1H5v2h14V4z"/></svg>';
const ICON_FULLSCREEN='<svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor"><path d="M0 0h5L0 5z"/><path d="M16 0h-5L16 5z"/><path d="M0 16h5L0 11z"/><path d="M16 16h-5L16 11z"/></svg>';
const ICON_FULLSCREEN_EXIT='<svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor"><path d="M5 0L0 5h5V0z"/><path d="M11 0l5 5h-5V0z"/><path d="M5 16L0 11h5v5z"/><path d="M11 16l5-5h-5v5z"/></svg>';
const ICON_SEND='<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M2 21l21-9L2 3v7l15 2-15 2v7z"/></svg>';
const ICON_RECORD='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="8"/></svg>';
const ICON_RECORDING='<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><rect x="7" y="7" width="10" height="10" rx="2"/></svg>';
const ICON_DOWNLOAD='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>';
const ICON_EYE='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/></svg>';
const ICON_EYE_OFF='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9.88 9.88a3 3 0 1 0 4.24 4.24"/><path d="M10.73 5.08A10.4 10.4 0 0 1 12 5c6.5 0 10 7 10 7a17.6 17.6 0 0 1-1.67 2.68"/><path d="M6.61 6.61A17.5 17.5 0 0 0 2 12s3.5 7 10 7a10.4 10.4 0 0 0 5.39-1.61"/><line x1="2" y1="2" x2="22" y2="22"/></svg>';
const ICON_TRASH='<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 6h18"/><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6"/><path d="M8 6V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><line x1="10" y1="11" x2="10" y2="17"/><line x1="14" y1="11" x2="14" y2="17"/></svg>';
const I18N={zh:{'app.title':'Drifter Console','language.title':'语言','mute.title':'静音','button.ota':'OTA','button.enterDonkey':'Donkey','button.enterDonkeyDrifter':'DonkeyDrifter','button.pause':'暂停','button.resume':'继续','button.draw':'绘制','button.clear':'清空','button.fullscreen':'全屏','button.split':'分屏','button.send':'发送','button.tubRecord':'开始录制','button.tubStopRecord':'停止录制','button.tubDownload':'下载 Tub JSON','button.cancel':'取消','button.confirmDev':'确认开启','button.connect':'连接','button.ok':'知道了','button.reconfigure':'重新配置','button.copyIp':'复制 IP','button.copyUrl':'复制地址','button.openNewUrl':'打开新地址','wifi.saveRestartAp':'保存并重启 AP','state.mode':'模式','state.park':'驻车','state.drift':'漂移','state.voltage':'电压','state.network':'网络','state.remain':'剩余','state.ssid':'SSID','panel.rcChannels':'RC 通道','panel.statusDetails':'状态详情','dev.title':'开启开发模式？','dev.body':'开发模式会持久化，并允许 Web Console 免认证保持 OTA 监听。不会放宽控制命令；实际 OTA 传输期间固件会默认 Park Locked。','wifi.apTitle':'AP 名称配置','wifi.apPrefixLabel':'前缀','wifi.apPlaceholder':'如 MUS4','wifi.apNotice':'前缀仅限大小写字母和数字，不超过6位；后缀固定为“-ESP”。保存后会重启 AP，当前浏览器连接会短暂断开。','wifi.staTitle':'STA Wi-Fi 配置','wifi.staPlaceholder':'STA SSID','wifi.passwordLabel':'密码','wifi.passwordPlaceholder':'Wi-Fi 密码，留空表示开放网络','wifi.scanning':'扫描中...','wifi.staNotice':'注意只能连接2.4G WiFi','wifi.hidePassword':'隐藏密码','wifi.showPassword':'显示密码','wifi.failureTitle':'STA 连接失败','wifi.handoffTitle':'STA 切换提示','help.title':'功能说明','help.close':'关闭功能说明','help.statusCards':'状态卡片：查看模式、Park、OTA、连接状态','help.network':'Network：查看 AP/STA IP，配置 Wi-Fi','help.diagnostics':'Diagnostics：运行测试、回归、维护命令','help.serialLog':'Serial Log：查看设备日志','help.tubJson':'Tub JSON：记录并下载遥测样本','help.otaDev':'OTA / DEV：固件更新与开发模式开关','help.groupStatus':'状态与日志','help.groupNetwork':'网络与诊断','help.groupData':'数据与维护','mode.manual':'手动输入','mode.assist':'辅助转向','mode.auto':'自动驾驶','mode.unknown':'未知','park.guarded':'输出已保护','park.enabled':'可驾驶','battery':'电池','voltage.disconnected':'未连接','toast.copyFailed':'复制失败，请手动选择 IP','toast.copiedIp':'已复制 IP：','toast.copiedUrl':'已复制地址：','toast.newIpUnavailable':'新 IP 暂不可用，请先连接设备 AP 查看','toast.newUrlUnavailable':'新地址暂不可用，请连接设备 AP 查看','error.parkRequired':'当前操作需要 Park Locked。请将 CH3/Park 切到锁定状态后重试。','error.authRequired':'当前操作需要授权。请先 AUTH，或开启 DEV MODE 后重试。','theme.title':'主题','reconnect.retry':'重试','embed.driftTune':'漂移设置','embed.judgeTune':'Judge 设置'},en:{'app.title':'Drifter Console','language.title':'Language','mute.title':'Mute','button.ota':'OTA','button.enterDonkey':'Donkey','button.enterDonkeyDrifter':'DonkeyDrifter','button.pause':'Pause','button.resume':'Resume','button.draw':'Draw','button.clear':'Clear','button.fullscreen':'Fullscreen','button.split':'Split','button.send':'Send','button.tubRecord':'Start Recording','button.tubStopRecord':'Stop Recording','button.tubDownload':'Download Tub JSON','button.cancel':'Cancel','button.confirmDev':'Enable','button.connect':'Connect','button.ok':'OK','button.reconfigure':'Reconfigure','button.copyIp':'Copy IP','button.copyUrl':'Copy URL','button.openNewUrl':'Open new URL','wifi.saveRestartAp':'Save and restart AP','state.mode':'Mode','state.park':'Park','state.drift':'Drift','state.voltage':'Voltage','state.network':'Network','state.remain':'Remain','state.ssid':'SSID','panel.rcChannels':'RC Channels','panel.statusDetails':'STATUS Details','dev.title':'Enable dev mode?','dev.body':'Dev mode is persistent and lets Web Console keep OTA listening without AUTH. It does not loosen control commands; firmware still defaults to Park Locked during OTA transfer.','wifi.apTitle':'AP Name Configuration','wifi.apPrefixLabel':'Prefix','wifi.apPlaceholder':'e.g. MUS4','wifi.apNotice':'Prefix is limited to letters and digits (max 6 chars). Suffix "-ESP" is fixed. Saving restarts AP and briefly disconnects this browser.','wifi.staTitle':'STA Wi-Fi settings','wifi.staPlaceholder':'STA SSID','wifi.passwordLabel':'Password','wifi.passwordPlaceholder':'Wi-Fi password, leave blank for open network','wifi.scanning':'Scanning...','wifi.staNotice':'Only 2.4 GHz Wi-Fi is supported','wifi.hidePassword':'Hide password','wifi.showPassword':'Show password','wifi.failureTitle':'STA connection failed','wifi.handoffTitle':'STA handoff notice','help.title':'Help','help.close':'Close help','help.statusCards':'Status Cards: view mode, Park, OTA, and connection status','help.network':'Network: view AP/STA IP and configure Wi-Fi','help.diagnostics':'Diagnostics: run tests, regression, and maintenance commands','help.serialLog':'Serial Log: view device logs','help.tubJson':'Tub JSON: record and download telemetry samples','help.otaDev':'OTA / DEV: firmware update and development mode switches','help.groupStatus':'Status & Logs','help.groupNetwork':'Network & Diagnostics','help.groupData':'Data & Maintenance','mode.manual':'Manual input','mode.assist':'Pilot steering','mode.auto':'Pilot control','mode.unknown':'unknown','park.guarded':'output guarded','park.enabled':'drive enabled','battery':'battery','voltage.disconnected':'Not connected','toast.copyFailed':'Copy failed, select the IP manually','toast.copiedIp':'Copied IP: ','toast.copiedUrl':'Copied URL: ','toast.newIpUnavailable':'New IP is not available yet; connect to device AP first','toast.newUrlUnavailable':'New URL is not available yet; connect to device AP first','error.parkRequired':'This action requires Park Locked. Switch CH3/Park to locked and retry.','error.authRequired':'This action requires authorization. Send AUTH first, or enable DEV MODE and retry.','theme.title':'Theme','reconnect.retry':'Retry','embed.driftTune':'Drift settings','embed.judgeTune':'Judge settings'}};
I18N.zh['button.joystickCal']='手柄校准';
I18N.zh['button.driftSettings']='漂移设置';
I18N.zh['settings.title']='车辆设置';
I18N.zh['settings.wifi']='Wi-Fi 配网';
I18N.zh['settings.system']='系统';
I18N.zh['settings.tuning']='调校';
I18N.zh['settings.judge']='Judge 设置';
I18N.zh['settings.dev']='开发模式';
I18N.en['settings.title']='Vehicle Settings';
I18N.en['settings.wifi']='Wi-Fi Network';
I18N.en['settings.system']='System';
I18N.en['settings.tuning']='Tuning';
I18N.en['settings.judge']='Judge Settings';
I18N.en['settings.dev']='Dev Mode';
I18N.zh['cal.title']='手柄校准';
I18N.zh['cal.label.steering']='方向';
I18N.zh['cal.label.throttle']='油门';
I18N.zh['cal.step.center']='第 1 步：请将手柄（方向和油门）完全回中，保持不动，然后点击“开始”。';
I18N.zh['cal.step.minmax']='第 2 步：请在 5 秒内将手柄依次推到最大位置：方向左、方向右、油门前、油门后。';
I18N.zh['cal.step.done']='校准完成。请检查下方数值，确认后点击“保存”。';
I18N.zh['cal.action.start']='开始校准';
I18N.zh['cal.action.save']='保存到设备';
I18N.zh['cal.action.retry']='重试';
I18N.zh['cal.prompt.auth']='手柄校准需要认证。请输入 Web Console AP 密码：';
I18N.zh['error.authRequired']='认证失败或未被授权：请检查 AP 密码，并在 Serial Log 中发送 AUTH:<密码> 后重试。';
I18N.zh['error.parkRequired']='需要 Park 锁定：请确保车辆已切换到 Park Locked 状态。';
I18N.zh['data.seqReset']='检测到设备重启，数据与日志序号已重置，继续接收';
I18N.zh['error.joystickInvalidRange']='校准未完成：摇杆未打满行程。请重新校准，并在时限内把方向与油门都打满到极限位置。';
I18N.zh['error.joystickSaveFailed']='校准保存失败，请重试。';
I18N.zh['tub.clearedWhileRecording']='图表已清空，正在进行的录制已停止';


I18N.en['button.joystickCal']='Calibrate Joystick';
I18N.en['button.driftSettings']='Drift Settings';
I18N.en['cal.title']='Joystick Calibration';
I18N.en['cal.label.steering']='Steering';
I18N.en['cal.label.throttle']='Throttle';
I18N.en['cal.step.center']='Step 1: Center both sticks (steering and throttle), hold steady, then click Start.';
I18N.en['cal.step.minmax']='Step 2: Within 5 seconds, move both sticks to their extremes: left, right, throttle forward, throttle backward.';
I18N.en['cal.step.done']='Calibration complete. Review the values below, then click Save.';
I18N.en['cal.action.start']='Start Calibration';
I18N.en['cal.action.save']='Save to Device';
I18N.en['cal.action.retry']='Retry';
I18N.en['cal.prompt.auth']='Joystick calibration requires authentication. Please enter the Web Console AP password:';
I18N.en['error.authRequired']='Authentication failed or not authorized: please check the AP password and try again after sending AUTH:<password> in Serial Log.';
I18N.en['error.parkRequired']='Park lock required: make sure the vehicle is in Park Locked state.';
I18N.en['data.seqReset']='Device reboot detected; data/log sequence reset, resuming';
I18N.en['error.joystickInvalidRange']='Calibration incomplete: sticks did not reach full travel. Recalibrate and push both sticks to their extremes in time.';
I18N.en['error.joystickSaveFailed']='Failed to save calibration; please try again.';
I18N.en['tub.clearedWhileRecording']='Chart cleared; ongoing recording stopped';


I18N.zh['wifi.historyTitle']='已保存的 WiFi';
I18N.en['wifi.historyTitle']='Saved WiFi';
I18N.zh['wifi.historyEmpty']='暂无记录';
I18N.en['wifi.historyEmpty']='No saved networks';
I18N.zh['wifi.historyDeleteConfirm']='删除这条 WiFi 记录？';
I18N.en['wifi.historyDeleteConfirm']='Delete this saved WiFi?';
I18N.zh['wifi.historyKeepCurrentNote']='仅移除记录，不影响本次连接';
I18N.en['wifi.historyKeepCurrentNote']='Record removed; current connection kept';
I18N.zh['wifi.historyDelete']='删除';
I18N.en['wifi.historyDelete']='Delete';
I18N.zh['wifi.historyFill']='点击填充 SSID 与密码';
I18N.en['wifi.historyFill']='Click to fill SSID and password';
I18N.zh['tub.recorded']='录制量';
I18N.en['tub.recorded']='Recorded';
I18N.zh['mode.value.rc']='遥控';I18N.en['mode.value.rc']='RC';
I18N.zh['mode.value.assist']='辅助';I18N.en['mode.value.assist']='ASSIST';
I18N.zh['mode.value.auto']='自动';I18N.en['mode.value.auto']='AUTO';
I18N.zh['park.locked']='已锁定';I18N.en['park.locked']='LOCKED';
I18N.zh['park.unlocked']='已解锁';I18N.en['park.unlocked']='UNLOCKED';
I18N.zh['drift.off']='关闭';I18N.en['drift.off']='OFF';
I18N.zh['drift.armed']='待命';I18N.en['drift.armed']='ARMED';
I18N.zh['drift.active']='生效中';I18N.en['drift.active']='ACTIVE';
I18N.zh['state.tune']='调参';I18N.en['state.tune']='Tune';
I18N.zh['state.waiting']='等待中';I18N.en['state.waiting']='waiting';
I18N.zh['chart.throttle']='油门';I18N.en['chart.throttle']='Throttle';
I18N.zh['chart.steering']='转向';I18N.en['chart.steering']='Steering';
I18N.zh['chart.gyroz']='GyroZ';I18N.en['chart.gyroz']='GyroZ';
I18N.zh['cmd.serial']='串口';I18N.en['cmd.serial']='Serial';
I18N.zh['cmd.web']='网络';I18N.en['cmd.web']='Web';
I18N.zh['rc.ch1']='CH1 转向';I18N.en['rc.ch1']='CH1 Steering';
I18N.zh['rc.ch2']='CH2 油门';I18N.en['rc.ch2']='CH2 Throttle';
I18N.zh['rc.ch3']='CH3 驻车';I18N.en['rc.ch3']='CH3 Park';
I18N.zh['rc.ch4']='CH4 模式';I18N.en['rc.ch4']='CH4 Mode';
I18N.zh['rc.ch5']='CH5 漂移';I18N.en['rc.ch5']='CH5 Drift';
I18N.zh['rc.ch6']='CH6 比例';I18N.en['rc.ch6']='CH6 Scale';
I18N.zh['rc.outSteering']='输出 转向';I18N.en['rc.outSteering']='OUT Steering';
I18N.zh['rc.outThrottle']='输出 油门';I18N.en['rc.outThrottle']='OUT Throttle';
I18N.zh['rc.midS']='中点 方向';I18N.en['rc.midS']='Mid S';
I18N.zh['rc.midT']='中点 油门';I18N.en['rc.midT']='Mid T';
I18N.zh['rc.minT']='油门下限';I18N.en['rc.minT']='Min T';
I18N.zh['rc.maxT']='油门上限';I18N.en['rc.maxT']='Max T';
I18N.zh['rc.set']='设定';I18N.en['rc.set']='Set';
I18N.zh['button.noMoreStaHint']='不再提示';I18N.en['button.noMoreStaHint']="Don't show again";
I18N.zh['rc.setSteeringMid']='设为转向中点';
I18N.en['rc.setSteeringMid']='Set as steering center';
I18N.zh['rc.setThrottleMid']='设为油门中点';
I18N.en['rc.setThrottleMid']='Set as throttle center';
I18N.zh['rc.numInput']='点击输入数值';
I18N.en['rc.numInput']='Click to type a value';
I18N.zh['fab.quick']='快捷入口';
I18N.en['fab.quick']='Quick actions';
I18N.zh['reconnect.title']='连接已断开';
I18N.en['reconnect.title']='Connection lost';
I18N.zh['reconnect.body']='正在尝试重新连接...';
I18N.en['reconnect.body']='Reconnecting...';
I18N.zh['log.empty']='[当前来源暂无日志]';
I18N.en['log.empty']='[No logs for current source]';
I18N.zh['terminal.loading']='正在连接上位机终端…';
I18N.en['terminal.loading']='Connecting to host terminal…';
I18N.zh['terminal.unreachable']='无法连接上位机终端服务，请确认上位机在线。可尝试直接打开：';
I18N.en['terminal.unreachable']='Host terminal unreachable. Make sure the host is online, or open directly: ';
I18N.zh['terminal.staleIp']='上位机 IP 已 {n} 秒未上报，可能已过期';
I18N.en['terminal.staleIp']='Host IP not reported for {n}s, may be stale';
I18N.zh['terminal.unknownIp']='尚未收到上位机 IP 上报（_launcherIp 仍为默认回退值），请确认上位机已连接设备并通过串口上报 HOSTIP。';
I18N.en['terminal.unknownIp']='Host IP not reported yet (using fallback). Make sure the host is connected and reporting HOSTIP over serial.';
I18N.zh['terminal.new']='新建终端标签页';
I18N.en['terminal.new']='New terminal tab';
I18N.zh['terminal.tab']='终端';
I18N.en['terminal.tab']='Term';
I18N.zh['terminal.closeTab']='关闭该终端';
I18N.en['terminal.closeTab']='Close this terminal';
I18N.zh['terminal.empty']='终端已关闭，点 ➕ 新建';
I18N.en['terminal.empty']='Terminal closed — click ➕ for a new one';
I18N.zh['wifi.apPreview']='完整 SSID: ';
I18N.en['wifi.apPreview']='Full SSID: ';
I18N.zh['wifi.apInvalid']='前缀只能使用大小写字母和数字，长度为 1-6 位。';
I18N.en['wifi.apInvalid']='Prefix must be 1-6 letters or digits.';
I18N.zh['wifi.apSaving']='正在保存...';
I18N.en['wifi.apSaving']='Saving...';
I18N.zh['wifi.apSavingNotice']='正在保存';
I18N.en['wifi.apSavingNotice']='Saving';
I18N.zh['wifi.apSaveFailed']='保存失败';
I18N.en['wifi.apSaveFailed']='Save failed';
I18N.zh['wifi.apSaved']='AP 名称已保存，正在重启 AP';
I18N.en['wifi.apSaved']='AP name saved, restarting AP';
I18N.zh['wifi.scanNone']='未扫描到 2.4G WiFi';
I18N.en['wifi.scanNone']='No 2.4 GHz Wi-Fi found';
I18N.zh['wifi.scanSelect']='选择 2.4G WiFi';
I18N.en['wifi.scanSelect']='Select a 2.4 GHz Wi-Fi';
I18N.zh['wifi.scanFailed']='扫描失败';
I18N.en['wifi.scanFailed']='Scan failed';
I18N.zh['wifi.hostToggle']='上位机配网';
I18N.en['wifi.hostToggle']='Provision via host';
I18N.zh['wifi.hostSendBtn']='发送到上位机';
I18N.en['wifi.hostSendBtn']='Send to host';
I18N.zh['wifi.hostDoneBtn']='完成';
I18N.en['wifi.hostDoneBtn']='Done';
I18N.zh['wifi.hostNotice']='通过串口将 WiFi 凭据发送给 Linux 上位机，由上位机执行 nmcli 连接';
I18N.en['wifi.hostNotice']='Send Wi-Fi credentials over serial to the Linux host, which connects via nmcli';
I18N.zh['wifi.hostStatus.hostOnline']='上位机在线';
I18N.en['wifi.hostStatus.hostOnline']='Host online';
I18N.zh['wifi.hostStatus.waitingHost']='等待上位机上报';
I18N.en['wifi.hostStatus.waitingHost']='Waiting for host report';
I18N.zh['wifi.hostStatus.connecting']='正在连接上位机 WiFi...';
I18N.en['wifi.hostStatus.connecting']='Connecting to host Wi-Fi...';
I18N.zh['wifi.hostStatus.connected']='上位机配网成功!';
I18N.en['wifi.hostStatus.connected']='Host Wi-Fi configured!';
I18N.zh['wifi.hostStatus.failed']='上位机配网失败';
I18N.en['wifi.hostStatus.failed']='Host Wi-Fi provisioning failed';
I18N.zh['wifi.hostOkToast']='上位机配网成功: ';
I18N.en['wifi.hostOkToast']='Host Wi-Fi configured: ';
I18N.zh['wifi.hostFailPrefix']='失败: ';
I18N.en['wifi.hostFailPrefix']='Failed: ';
I18N.zh['wifi.ssidEmpty']='SSID 不能为空';
I18N.en['wifi.ssidEmpty']='SSID cannot be empty';
I18N.zh['wifi.hostSending']='正在发送配网指令...';
I18N.en['wifi.hostSending']='Sending provisioning command...';
I18N.zh['wifi.hostWaitResponse']='等待上位机响应...';
I18N.en['wifi.hostWaitResponse']='Waiting for host response...';
I18N.zh['wifi.hostSendFailed']='发送失败';
I18N.en['wifi.hostSendFailed']='Send failed';
I18N.zh['wifi.networkError']='网络错误';
I18N.en['wifi.networkError']='Network error';
I18N.zh['wifi.staConnecting']='设备正在连接 Wi-Fi。连上后请在电脑/手机的 Wi-Fi 列表中查看名为 MUS4-<设备IP> 的网络（约 60 秒后该 AP 自动关闭）';
I18N.en['wifi.staConnecting']='Device is connecting to Wi-Fi. Once connected, look for a network named MUS4-<device IP> in the Wi-Fi list on your computer/phone (the AP turns off after about 60 seconds)';
I18N.zh['wifi.connectFailed']='连接失败';
I18N.en['wifi.connectFailed']='Connection failed';
I18N.zh['wifi.clearConfirm']='确认清除并禁用 STA 配置？';
I18N.en['wifi.clearConfirm']='Clear and disable the STA configuration?';
I18N.zh['wifi.failureGeneric']='连接失败。';
I18N.en['wifi.failureGeneric']='Connection failed.';
I18N.zh['wifi.handoffGeneric']='设备正在切换 Wi-Fi。';
I18N.en['wifi.handoffGeneric']='Device is switching Wi-Fi.';
I18N.zh['wifi.handoffConnecting']='设备正在连接 Wi-Fi：';
I18N.en['wifi.handoffConnecting']='Connecting to Wi-Fi: ';
I18N.zh['wifi.handoffSwitch']='请将电脑/手机切换到 Wi-Fi：';
I18N.en['wifi.handoffSwitch']='Switch your computer/phone to Wi-Fi: ';
I18N.zh['wifi.handoffLanIp']='局域网 IP：';
I18N.en['wifi.handoffLanIp']='LAN IP: ';
I18N.zh['wifi.handoffWaitingIp']='等待设备获取新 IP';
I18N.en['wifi.handoffWaitingIp']='Waiting for device to obtain new IP';
I18N.zh['wifi.handoffUrl']='访问地址：';
I18N.en['wifi.handoffUrl']='URL: ';
I18N.zh['wifi.handoffHint']='连上后设备会把 Wi-Fi 名临时改成 MUS4-<设备IP> 并广播约 60 秒，请在电脑/手机的 Wi-Fi 列表中找到该网络读出设备 IP；若设备未连上会自动恢复 AP（';
I18N.en['wifi.handoffHint']='Once connected, the device temporarily renames its Wi-Fi to MUS4-<device IP> and broadcasts for about 60 seconds. Find that network in the Wi-Fi list on your computer/phone to read the device IP; if the device does not connect, it restores the AP (';
I18N.zh['wifi.handoffHintTail']='）用于重配。';
I18N.en['wifi.handoffHintTail']=') for reconfiguration.';
I18N.zh['wifi.failureSsidLabel']='SSID：';
I18N.en['wifi.failureSsidLabel']='SSID: ';
I18N.zh['wifi.failureReasonLabel']='原因：';
I18N.en['wifi.failureReasonLabel']='Reason: ';
I18N.zh['wifi.failureAdvice']='建议：检查 SSID、密码、路由器距离后重新保存。';
I18N.en['wifi.failureAdvice']='Advice: check the SSID, password, and router distance, then save again.';
I18N.zh['wifi.failureReasonDefault']='STA 连接失败，请检查 SSID、密码与路由器状态。';
I18N.en['wifi.failureReasonDefault']='STA connection failed; check the SSID, password, and router status.';
I18N.zh['wifi.staConnected']='STA 已连接';
I18N.en['wifi.staConnected']='STA connected';
I18N.zh['wifi.staConnectedIp']='STA 已连接，IP：';
I18N.en['wifi.staConnectedIp']='STA connected, IP: ';
I18N.zh['wifi.staSwitchAndOpen']='，请切换到该 Wi-Fi 后打开 ';
I18N.en['wifi.staSwitchAndOpen']=', switch to that Wi-Fi and open ';
I18N.zh['wifi.staConnectedToast']='STA 已连接：';
I18N.en['wifi.staConnectedToast']='STA connected: ';
I18N.zh['wifi.staGettingIp']='STA 已连接，正在获取 IP...';
I18N.en['wifi.staGettingIp']='STA connected, obtaining IP...';
I18N.zh['wifi.staTimeout']='STA 连接超时，请检查 SSID、密码与路由器信号。';
I18N.en['wifi.staTimeout']='STA connection timed out; check the SSID, password, and router signal.';
let uiLang=readStoredLanguage();
let uiMuted=false;
let uiDevMode=false;
let uiTheme='auto';
const CHART_THEMES={dark:{grid:'#233041',axis:'#8fa1b5',thr:'#30d158',str:'#0a84ff',gz:'#ff453a',saver:'#0a84ff',toastOk:'#30d158',toastErr:'#ff453a'},light:{grid:'#dbe2ea',axis:'#5b6b7d',thr:'#34c759',str:'#0071e3',gz:'#ff3b30',saver:'#0071e3',toastOk:'#34c759',toastErr:'#ff3b30'}};
function systemTheme(){try{return window.matchMedia&&window.matchMedia('(prefers-color-scheme: light)').matches?'light':'dark'}catch(e){return 'dark'}}
function resolvedTheme(){return uiTheme==='auto'?systemTheme():(uiTheme==='light'?'light':'dark')}
function applyTheme(){document.documentElement.dataset.theme=resolvedTheme();const mc=document.querySelector('meta[name="theme-color"]');if(mc)mc.content=resolvedTheme()==='light'?'#f5f5f7':'#000';gridReady=false;draw();const dl=document.getElementById('driftTuneLink');if(dl)dl.href='/drift?theme='+resolvedTheme()}
const LOG_SOURCE_MAX_BYTES=1024*1024;
const sourceBuffers={web:'',serial:'',serial1:''};
let currentLogSource='web';
let lastLogSeq=0,lastDataSeq=0,pointHead=0,pointCount=0,logPaused=false,chartPaused=false,wifiScanTimer=0,wifiScanBusy=false,apSaving=false,staPasswordPlaceholder=false,staPasswordDirty=false,staPasswordVisible=false,staSavedPassword='',staSavedPasswordKnown=false,dataPolling=false,points=new Array(256),scrollOffset=0,lastFrameTime=performance.now(),lastDrawTime=0,smoothedDt=16,dataWs=null,dataWsConnected=false,dataWsReconnectDelay=500,dataWsReconnectTimer=0,dataTransport='poll',screenSaverActive=false,screenSaverStartTime=0,parkLockedAt=0,ch1Samples=[],networkTab='auto',networkTabPinned=false,networkCopyIp='',toastTimer=0,tubRecording=false,tubSamples=[],tubStartedMs=0,tubStoppedMs=0,tubLastSeq=0,tubRecordBtn=document.getElementById('tubRecordBtn'),tubMeta=document.getElementById('tubMeta'),gridCanvas=document.createElement('canvas'),gridCtx=gridCanvas.getContext('2d'),gridReady=false,saverTime=0,dpr=1,cw=760,ch=260;const TUB_MAX_SAMPLES=12000;const TUB_SCHEMA='mus4.web_data_point.tub.v2';
let calPollTimer=0;
function initCanvasDpr(){dpr=window.devicePixelRatio||1;cw=Math.round((canvas.clientWidth||canvas.width||760));ch=Math.round((canvas.clientHeight||canvas.height||260));canvas.width=cw*dpr;canvas.height=ch*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);gridCanvas.width=cw*dpr;gridCanvas.height=ch*dpr;gridCtx.setTransform(dpr,0,0,dpr,0,0);gridReady=false;}function normalizeLanguage(lang){return lang==='en'?'en':'zh'}
function readUrlLanguage(){try{const m=/[?&]lang=(zh|en)(?:&|$)/.exec(window.location.search);if(m)return m[1]}catch(e){}return null}function readStoredLanguage(){try{const v=localStorage.getItem(LANG_STORAGE_KEY);return v==='zh'||v==='en'?v:detectBrowserLanguage()}catch(e){return detectBrowserLanguage()}}
function writeStoredLanguage(lang){try{localStorage.setItem(LANG_STORAGE_KEY,lang)}catch(e){}}
function detectBrowserLanguage(){try{return String(navigator.language||'').toLowerCase().indexOf('zh')===0?'zh':'en'}catch(e){return 'zh'}}
function t(key){return (I18N[uiLang]&&I18N[uiLang][key])||I18N.zh[key]||key}
let hostWifiLabelKey='wifi.hostStatus.waitingHost';function setHostWifiLabel(k){hostWifiLabelKey=k;const l=document.getElementById('hostWifiStatusLabel');if(l)l.textContent=t(k)}
function refreshDynamicLabels(){setHostWifiLabel(hostWifiLabelKey);const p=document.getElementById('pauseBtn'),c=document.getElementById('chartBtn'),f=document.getElementById('chartFullscreenBtn'),tf=document.getElementById('termFullscreenBtn'),s=document.getElementById('sendBtn');if(s)s.title=t('button.send');p.innerHTML=logPaused?ICON_PLAY:ICON_PAUSE;p.title=logPaused?t('button.resume'):t('button.pause');c.innerHTML=chartPaused?ICON_PLAY:ICON_PAUSE;c.title=chartPaused?t('button.draw'):t('button.pause');f.innerHTML=document.fullscreenElement===chartPanel?ICON_FULLSCREEN_EXIT:ICON_FULLSCREEN;f.title=document.fullscreenElement===chartPanel?t('button.split'):t('button.fullscreen');if(tf){tf.innerHTML=document.fullscreenElement===terminalWrap?ICON_FULLSCREEN_EXIT:ICON_FULLSCREEN;tf.title=document.fullscreenElement===terminalWrap?t('button.split'):t('button.fullscreen');}if(tubRecordBtn){tubRecordBtn.innerHTML=tubRecording?ICON_RECORDING:ICON_RECORD;tubRecordBtn.title=tubRecording?t('button.tubStopRecord'):t('button.tubRecord');tubRecordBtn.classList.toggle('recording',tubRecording)}updateStaPasswordEye();fitTermTabLabels()}
function applyLanguage(lang){uiLang=normalizeLanguage(lang);document.documentElement.lang=uiLang;document.querySelectorAll('[data-i18n]').forEach(e=>{const v=t(e.dataset.i18n);if(v)e.textContent=v});document.querySelectorAll('[data-i18n-placeholder]').forEach(e=>{const v=t(e.dataset.i18nPlaceholder);if(v)e.placeholder=v});document.querySelectorAll('[data-i18n-aria]').forEach(e=>{const v=t(e.dataset.i18nAria);if(v)e.setAttribute('aria-label',v)});document.querySelectorAll('[data-i18n-title]').forEach(e=>{const v=t(e.dataset.i18nTitle);if(v)e.title=v});renderLangButton();refreshDynamicLabels();refreshJoystickCalStatus()}
function setLanguage(lang){uiLang=normalizeLanguage(lang);writeStoredLanguage(uiLang);applyLanguage(uiLang);fetch('/api/language?lang='+uiLang,{method:'POST'}).catch(()=>{})}
function toggleLanguage(){setLanguage(uiLang==='zh'?'en':'zh')}
function renderLangButton(){const b=document.getElementById('langToggle');if(b)b.textContent=uiLang==='zh'?'中':'EN'}
async function initLanguage(){const urlLang=readUrlLanguage();let lang=urlLang;if(!lang)lang=readStoredLanguage();if(!lang)lang=detectBrowserLanguage();applyLanguage(lang);if(document.body)document.body.classList.remove('preinit');if(!urlLang){fetch('/api/language',{cache:'no-store'}).then(r=>{if(!r.ok)return null;return r.json()}).then(j=>{if(!j)return;let srv=null;if(j.lang==='zh'||j.lang==='en')srv=normalizeLanguage(j.lang);else if(j.lang==='auto')srv=detectBrowserLanguage();if(srv&&srv!==uiLang){writeStoredLanguage(srv);applyLanguage(srv)}}).catch(()=>{})}}
function renderMuteButton(){const b=document.getElementById('muteToggle');if(b)b.classList.toggle('muted',uiMuted)}
async function initMute(){try{const r=await fetch('/api/mute',{cache:'no-store'});if(!r.ok)return;const j=await r.json();uiMuted=j.muted===1||j.muted===true;renderMuteButton()}catch(e){}}
async function toggleMute(){const next=uiMuted?0:1;try{const r=await fetch('/api/mute',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded;charset=UTF-8'},body:'muted='+next});if(!r.ok)return;const j=await r.json();uiMuted=j.muted===1||j.muted===true;renderMuteButton()}catch(e){}}
window.addEventListener('message',function(e){const d=e.data;if(!d)return;if(d.type==='dd-console-mute-changed'){uiMuted=!!d.muted;renderMuteButton()}else if(d.type==='dd-open-wifi-sta'){openWifiStaModal()}else if(d.type==='dd-open-wifi-ap'){openWifiApModal()}else if(d.type==='dd-open-joystick-cal'){openJoystickCalModal()}});
function toggleTheme(){setTheme(resolvedTheme()==='light'?'dark':'light')}
function setTheme(theme){uiTheme=theme;applyTheme()}
function readUrlTheme(){try{const m=/[?&]theme=(light|dark)(?:&|$)/.exec(window.location.search);if(m)return m[1]}catch(e){}return null}function initTheme(){uiTheme=readUrlTheme()||'auto';applyTheme();try{const mq=window.matchMedia('(prefers-color-scheme: light)');const onThemeChange=()=>{if(uiTheme==='auto')applyTheme()};if(mq.addEventListener)mq.addEventListener('change',onThemeChange);else if(mq.addListener)mq.addListener(onThemeChange)}catch(e){}}

function openHelpModal(){helpOverlay.classList.add('show');helpModal.classList.add('show')}
function closeHelpModal(){helpOverlay.classList.remove('show');helpModal.classList.remove('show')}
function parseJoystickCalStatus(text){const m=text.match(/JOYSTICK_CAL steer_en=(\d+) steer=\{(-?\d+),(-?\d+),(-?\d+)\} throt_en=(\d+) throt=\{(-?\d+),(-?\d+),(-?\d+)\} state=(\d+)/);if(!m)return null;return{steer_en:+m[1],steer_min:+m[2],steer_mid:+m[3],steer_max:+m[4],throt_en:+m[5],throt_min:+m[6],throt_mid:+m[7],throt_max:+m[8],state:+m[9]};}
function formatCalAxis(en,min,mid,max){return en?`${min} / ${mid} / ${max}`:'-- / -- / --';}
// 弹窗内 live 行与弹窗外状态行写同一份数值——此前 joystickCalLive 从未被写入，
// DONE 步骤"请检查下方数值"下方永远空白
async function refreshJoystickCalStatus(){try{const r=await fetch('/api/joystick-cal');const text=await r.text();const s=parseJoystickCalStatus(text);if(s){const txt=`${t('cal.label.steering')}: ${formatCalAxis(s.steer_en,s.steer_min,s.steer_mid,s.steer_max)} | ${t('cal.label.throttle')}: ${formatCalAxis(s.throt_en,s.throt_min,s.throt_mid,s.throt_max)}`;joystickCalStatus.textContent=txt;joystickCalLive.textContent=txt;renderCalStep(s.state);}else{joystickCalStatus.textContent=`${t('cal.label.steering')}: -- / -- / -- | ${t('cal.label.throttle')}: -- / -- / --`;joystickCalLive.textContent='';}}catch(e){joystickCalStatus.textContent=`${t('cal.label.steering')}: -- / -- / -- | ${t('cal.label.throttle')}: -- / -- / --`;joystickCalLive.textContent='';}}
function renderCalStep(state){joystickCalActionBtn.style.display=state===0?'inline-block':'none';joystickCalRetryBtn.style.display=(state===2||state===3)?'inline-block':'none';joystickCalSaveBtn.style.display=state===3?'inline-block':'none';if(state===0){joystickCalStepText.textContent=t('cal.step.center');joystickCalActionBtn.textContent=t('cal.action.start');}else if(state===1){joystickCalStepText.textContent=t('cal.step.center');}else if(state===2){joystickCalStepText.textContent=t('cal.step.minmax');}else if(state===3){joystickCalStepText.textContent=t('cal.step.done');joystickCalRetryBtn.textContent=t('cal.action.retry');joystickCalSaveBtn.textContent=t('cal.action.save');}}
function startCalPoll(){if(calPollTimer)return;calPollTimer=setInterval(refreshJoystickCalStatus,500);}
function stopCalPoll(){if(calPollTimer){clearInterval(calPollTimer);calPollTimer=0;}}
function openJoystickCalModal(){joystickCalModal.classList.add('show');refreshJoystickCalStatus();startCalPoll();joystickCalActionBtn.focus();}
async function closeJoystickCalModal(){const r=await fetch('/api/joystick-cal');const text=await r.text();const s=parseJoystickCalStatus(text);if(s&&s.state!==0&&s.state!==3){await fetch('/api/joystick-cal',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams({action:'abort'})});}stopCalPoll();joystickCalModal.classList.remove('show');refreshJoystickCalStatus();}
async function sendAuthCommand(password){const r=await fetch('/api/cmd?target=web',{method:'POST',headers:{'Content-Type':'text/plain'},body:'AUTH:'+password});return (await r.text()).trim()==='AUTH_OK';}
async function postJoystickCalAction(action,allowRetry=true){const r=await fetch('/api/joystick-cal',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams({action})});const text=await r.text();if(text.startsWith('NACK:UNAUTHORIZED')&&allowRetry){const pwd=await openAuthModal();if(pwd&&await sendAuthCommand(pwd)){return postJoystickCalAction(action,false)}}if(text.startsWith('NACK')){showCommandError(text);return false}return true}
async function joystickCalAction(){if(await postJoystickCalAction('start'))refreshJoystickCalStatus();}
async function joystickCalRetry(){if(await postJoystickCalAction('retry'))refreshJoystickCalStatus();}
async function joystickCalSave(){if(await postJoystickCalAction('save')){stopCalPoll();joystickCalModal.classList.remove('show');refreshJoystickCalStatus();}}
const LOG_DISPLAY_MAX_BYTES=16000;
function canonicalLogSource(src){if(src==='serial'||src==='serial1')return src;return 'web';}
function appendLogLine(t,src){const s=canonicalLogSource(src||'web');let buf=sourceBuffers[s];buf+=t+'\n';while(buf.length>LOG_SOURCE_MAX_BYTES){const idx=buf.indexOf('\n');if(idx<0){buf=buf.slice(-LOG_SOURCE_MAX_BYTES);break;}buf=buf.substring(idx+1);}sourceBuffers[s]=buf;if(s!==currentLogSource||logPaused)return;log.textContent=buf.slice(-LOG_DISPLAY_MAX_BYTES);log.scrollTop=log.scrollHeight;}
function line(t){appendLogLine(t,'web');}
function switchLogSource(src){currentLogSource=canonicalLogSource(src||'web');cmdTarget.value=currentLogSource;const buf=sourceBuffers[currentLogSource];log.textContent=buf.length>0?buf.slice(-LOG_DISPLAY_MAX_BYTES):t('log.empty');log.scrollTop=log.scrollHeight;}
const CMD_TARGET_KEY='donkeydrifter.ui.cmdTarget';
let termInited=false,termSeq=0,termActive=0;const termList=[];
function terminalUrl(){var de=document.documentElement;return 'http://'+_launcherIp+':8090/terminal?theme='+(de.getAttribute('data-theme')||'dark');}
// #89：失败提示拼上 host_ip 上报年龄（>90s 视为过期，上位机正常 30s 上报一次）；
// 从未收到上报（age=-1，_launcherIp 还是默认回退值）时明确提示 IP 未知，不显示误导性的回退地址
function termFailHint(){if(_launcherIpAge===-1)return t('terminal.unknownIp');return t('terminal.unreachable')+terminalUrl()+(_launcherIpAge>90?' ('+t('terminal.staleIp').replace('{n}',_launcherIpAge)+')':'')}
// #89：探测改为可重入；失败后 scheduleTermRetry 每 4s 先刷新 _launcherIp（含年龄）再重探，
// 上位机恢复在线或 IP 更新后自动加载终端并清掉提示
// #101：loading 态加超时兜底——上位机 IP 不可达时 no-cors fetch 可能长时间挂起（TCP 无响应，
// reject 也不来），此前会无限期停在「正在连接上位机终端…」；未落定一律按 fail 处理，
// 复用失败提示与 4s 自动重试；探测序号防止旧探测的迟到结果覆盖新探测的状态。
// 首探前 addTerminalTab 先 await _fetchLauncherIp() 拿到真实上报 IP，避免用默认回退值
// 探测必然失败的窗口；超时由 10s 缩短为 5s，配合重试更快收敛
function probeTerminal(term){term._probe=(term._probe||0)+1;const seq=term._probe,ctrl=new AbortController(),timer=setTimeout(()=>ctrl.abort(),5000);const done=st=>{clearTimeout(timer);if(seq!==term._probe)return;if(st==='ok'){if(!term.f.src)term.f.src=terminalUrl();term.state='ok';if(termActive===term.id)terminalHint.textContent='';}else{term.state='fail';if(termActive===term.id)terminalHint.textContent=termFailHint();scheduleTermRetry();}};fetch('http://'+_launcherIp+':8090/api/status',{mode:'no-cors',cache:'no-store',signal:ctrl.signal}).then(()=>done('ok')).catch(()=>done('fail'));}
var _termRetryTimer=0;function scheduleTermRetry(){if(_termRetryTimer)return;_termRetryTimer=setInterval(async()=>{if(!termList.some(x=>x.state==='fail')){clearInterval(_termRetryTimer);_termRetryTimer=0;return}await _fetchLauncherIp();termList.forEach(x=>{if(x.state==='fail')probeTerminal(x)})},4000)}
// #149: default 'Terminal N' picks smallest free N; rename (num=null) or close frees it
function freeTermNumber(){let n=1;const used=new Set();termList.forEach(x=>{if(x.num)used.add(x.num)});while(used.has(n))n++;return n;}
function addTerminalTab(){termInited=true;const id=++termSeq,f=document.createElement('iframe');f.className='termFrame';f.title='host terminal';f.setAttribute('scrolling','no');terminalWrap.insertBefore(f,terminalHint);const b=document.createElement('button');b.className='termTab';const c=document.createElement('button');c.type='button';c.className='termTabClose';c.textContent='×';c.title=t('terminal.closeTab');c.onclick=e=>{e.stopPropagation();killTerminalTab(id)};b.appendChild(c);const num=freeTermNumber();const l=document.createElement('span');l.className='termTabLabel';l.textContent=t('terminal.tab')+' '+num;b.appendChild(l);b.onclick=()=>selectTerminalTab(id);termTabs.appendChild(b);const term={id:id,f:f,b:b,l:l,c:c,name:null,num:num,state:'loading'};termList.push(term);selectTerminalTab(id);fitTermTabLabels();updateTermTabClose();_fetchLauncherIp().then(()=>probeTerminal(term));}
function selectTerminalTab(id){termActive=id;termList.forEach(x=>{x.f.style.display=x.id===id?'':'none';x.b.classList.toggle('active',x.id===id)});const cur=termList.find(x=>x.id===id);terminalHint.textContent=!cur?t('terminal.empty'):cur.state==='loading'?t('terminal.loading'):cur.state==='fail'?termFailHint():'';}
function updateTermTabClose(){const hide=termList.length<=1;termList.forEach(x=>{x.c.style.display=hide?'none':''});}
function killTerminalTab(id){if(termList.length<=1)return;const i=termList.findIndex(x=>x.id===id);if(i<0)return;const cur=termList[i];cur.f.remove();cur.b.remove();termList.splice(i,1);fitTermTabLabels();updateTermTabClose();if(termList.length===0){termActive=0;terminalHint.textContent=t('terminal.empty')}else if(id===termActive)selectTerminalTab(termList[Math.min(i,termList.length-1)].id);}
// #90：先统一按长名（终端 N）测量一次，放不下才缩写为 N。
// 原实现按改名前的布局判 packed，临界宽度下长名↔短名来回振荡（改名后不复查，
// 用户看到长名+溢出，"功能没生效"）；现在每次触发都从长名状态重新测量，结果确定、可收敛
function fitTermTabLabels(){termList.forEach(x=>{if(!x.name&&x.num)x.l.textContent=t('terminal.tab')+' '+x.num});if(termTabs.scrollWidth>termTabs.clientWidth)termList.forEach(x=>{if(!x.name&&x.num)x.l.textContent=''+x.num});}
window.addEventListener('resize',fitTermTabLabels);
window.addEventListener('message',e=>{const d=e.data;if(!d||d.type!=='donkeydrifter.term.name'||typeof d.name!=='string')return;const cur=termList.find(x=>x.f.contentWindow===e.source);if(!cur||cur.name)return;cur.name=d.name;cur.num=null;cur.l.textContent=d.name;cur.b.title=d.name;});
function applyCmdTarget(src,save){src=src==='serial'?'serial':'web';cmdTarget.value=src;if(save!==false){try{localStorage.setItem(CMD_TARGET_KEY,src)}catch(e){}}const term=src==='serial';terminalWrap.style.display=term?'flex':'none';log.style.display=term?'none':'';newTermBtn.style.display=term?'':'none';termTabs.style.display=term?'flex':'none';pauseBtn.style.display=term?'none':'';sendBtn.style.display=term?'none':'';cmd.style.display=term?'none':'';if(term){if(!termInited)addTerminalTab();fitTermTabLabels()}else switchLogSource('web');}
function restoreCmdTarget(){let saved=null;try{saved=localStorage.getItem(CMD_TARGET_KEY)}catch(e){}applyCmdTarget(saved||'serial',false);}
function clearLog(){sourceBuffers[currentLogSource]='';log.textContent=t('log.empty')}
function togglePause(){logPaused=!logPaused;refreshDynamicLabels()}
function toggleChart(){chartPaused=!chartPaused;refreshDynamicLabels()}
function toggleChartFullscreen(){if(document.fullscreenElement===chartPanel)document.exitFullscreen();else chartPanel.requestFullscreen()}
function toggleTerminalFullscreen(){if(document.fullscreenElement===terminalWrap)document.exitFullscreen();else terminalWrap.requestFullscreen()}
document.addEventListener('fullscreenchange',()=>{refreshDynamicLabels();gridReady=false;draw()});
document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;const open=id=>{const m=document.getElementById(id);return m&&m.classList.contains('show')};if(open('authModal'))closeAuthModal(false);else if(open('confirmModal'))closeConfirmModal(false);else if(open('wifiStaHandoffModal'))closeWifiStaHandoffModal();else if(open('wifiStaFailureModal'))closeWifiStaFailureModal();else if(open('joystickCalModal'))closeJoystickCalModal();else if(open('wifiStaModal'))closeWifiStaModal();else if(open('wifiApModal'))closeWifiApModal();else if(open('devModeModal'))closeDevModeModal(false);else if(open('helpModal'))closeHelpModal()});
// 清空会把 tubSamples 一并清掉并停录：补 refreshDynamicLabels 让录制按钮从"停止录制"回弹，
// 正在录制时被清空额外提示一行，避免用户以为还在录
function clearChart(){const wasRecording=tubRecording;pointHead=0;pointCount=0;points.fill(null);scrollOffset=0;smoothedDt=16;gridReady=false;tubSamples=[];tubStartedMs=0;tubStoppedMs=0;tubLastSeq=0;tubRecording=false;updateTubMeta();refreshDynamicLabels();if(wasRecording)line(t('tub.clearedWhileRecording'));draw()}function enterScreenSaver(){screenSaverActive=true;screenSaverStartTime=performance.now();saverTime=0}function exitScreenSaver(){screenSaverActive=false;screenSaverStartTime=0;parkLockedAt=0;ch1Samples=[];clearChart()}
function toggleFold(id){const f=document.getElementById(id);if(!f)return;const open=!f.classList.contains('open');f.classList.toggle('open',open);const b=f.querySelector('.foldHead');if(b)b.setAttribute('aria-expanded',open?'true':'false')}
function parseStatusPairs(t){const pairs=[],n=t.length;let i=0;while(i<n){while(i<n&&/\s/.test(t[i]))i++;let k='';while(i<n&&!/\s|=/.test(t[i]))k+=t[i++];if(!k||t[i]!=='='){while(i<n&&!/\s/.test(t[i]))i++;continue}i++;let v='';if(t[i]==='\"'){const q=t[i++];while(i<n&&t[i]!==q)v+=t[i++];if(i<n&&t[i]===q)i++}else{while(i<n&&!/\s/.test(t[i]))v+=t[i++]}pairs.push([k,v])}return pairs}
function parseStatusText(t){const m={};parseStatusPairs(t).forEach(p=>m[p[0]]=p[1]);return m}
function renderStatus(t){const pairs=parseStatusPairs(t);statusBox.textContent='';if(!pairs.length){statusBox.textContent=t;return}const table=document.createElement('div');table.className='statusTable';pairs.forEach(p=>{const r=document.createElement('div'),k=document.createElement('b'),v=document.createElement('span');r.className='statusRow';k.textContent=p[0];v.textContent=p[1];r.appendChild(k);r.appendChild(v);table.appendChild(r)});statusBox.appendChild(table)}
function toggleTub(){if(tubRecording)te();else ts()}
function updateTubMeta(){if(tubMeta)tubMeta.textContent=tubSamples.length}
function ts(){tubSamples=[];tubStartedMs=0;tubStoppedMs=0;tubLastSeq=0;tubRecording=true;updateTubMeta();refreshDynamicLabels()}
function te(){if(!tubRecording)return;tubRecording=false;tubStoppedMs=tubSamples.length?tubSamples[tubSamples.length-1].t:tubStartedMs;updateTubMeta();refreshDynamicLabels()}
// 录制只要求点本身存在：帧内历史点是紧凑形（seq/t/dt/thr/str/gz，无 ch1~ch6），
// 若仍以 ch6 存在为门槛则批量帧录不进；下游转换脚本对样本缺失字段填 0 容错
function tp(p){if(!tubRecording||!p)return;const s=Number(p.seq||0);if(s&&s===tubLastSeq)return;if(!tubSamples.length)tubStartedMs=Number(p.t||0);tubSamples.push(p);tubLastSeq=s;tubStoppedMs=Number(p.t||tubStoppedMs);updateTubMeta();if(tubSamples.length>=TUB_MAX_SAMPLES)te()}
function td(){if(!tubSamples.length)return;const x=tubRecording?(tubSamples[tubSamples.length-1].t||tubStartedMs):tubStoppedMs,p={schema:TUB_SCHEMA,source:'mus4-web-console',started_ms:tubStartedMs,stopped_ms:x,count:tubSamples.length,samples:tubSamples},b=new Blob([JSON.stringify(p)],{type:'application/json'}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='mus4-tub.json';document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},0)}
function showToast(t,ok=true){toast.textContent=t;toast.style.borderColor=ok?CHART_THEMES[resolvedTheme()].toastOk:CHART_THEMES[resolvedTheme()].toastErr;toast.classList.add('show');clearTimeout(toastTimer);toastTimer=setTimeout(()=>toast.classList.remove('show'),1600)}
function fallbackCopyText(t){const a=document.createElement('textarea');a.value=t;a.style.position='fixed';a.style.left='-9999px';document.body.appendChild(a);a.focus();a.select();let ok=false;try{ok=document.execCommand('copy')}catch(e){ok=false}a.remove();return ok}
async function copyNetworkIp(){const ip=networkCopyIp;if(!ip||ip==='--'||ip==='0.0.0.0'||ip==='disabled'){showToast(t('toast.copyFailed'),false);return}try{if(navigator.clipboard&&navigator.clipboard.writeText)await navigator.clipboard.writeText(ip);else if(!fallbackCopyText(ip))throw new Error('copy failed');showToast(t('toast.copiedIp')+ip,true)}catch(e){if(fallbackCopyText(ip))showToast(t('toast.copiedIp')+ip,true);else showToast(t('toast.copyFailed'),false)}}
function setNetworkTab(t){networkTab=t;networkTabPinned=true;updateNetworkCard.last&&updateNetworkCard(updateNetworkCard.last)}
function selectedNetworkTab(){const s=updateNetworkCard.last||{};return networkTabPinned?networkTab:(s.sta_connected==='1'?'sta':'ap')}
function wifiStaSaveSource(){const s=updateNetworkCard.last||{},h=location.hostname,ap=s.ap_ip||'192.168.4.1';return h===ap||h==='192.168.4.1'?'ap':'sta'}
function openNetworkSettings(){const selected=selectedNetworkTab();selected==='ap'?openWifiApModal():openWifiStaModal()}
function netIpValid(v){return !!v&&v!=='--'&&v!=='0.0.0.0'&&v.toLowerCase()!=='disabled'}function updateNetworkCard(s){updateNetworkCard.last=s;const ap=s.ap_ip||'--',sta=s.sta_ip||'0.0.0.0',apSsid=s.ap_ssid||'MUS4-ESP',staSsid=s.sta_ssid||'--',hostIp=s.host_ip||'',configured=s.sta_configured==='1',staConnected=s.sta_connected==='1',selected=networkTabPinned?networkTab:(staConnected?'sta':'ap');networkApTab.classList.toggle('active',selected==='ap');networkStaTab.classList.toggle('active',selected==='sta');networkHostTab.classList.toggle('active',selected==='host');networkGear.style.display=selected==='host'?'none':'';if(selected==='host'){networkCopyIp=hostIp;networkValue.textContent=hostIp||'--';networkSsidValue.textContent='Serial2';networkCard.className='stateCard '+(hostIp?'mode0':'netDown')}else if(selected==='ap'){networkCopyIp=ap;networkValue.textContent=ap;networkSsidValue.textContent=apSsid;networkCard.className='stateCard '+(netIpValid(ap)?'mode0':'netDown')}else{networkCopyIp=configured?sta:'';networkValue.textContent=configured?sta:'disabled';networkSsidValue.textContent=configured?staSsid:'--';networkCard.className='stateCard '+(staConnected?'mode0':'driftOff')}networkValue.classList.toggle('copyValue',netIpValid(networkCopyIp));if(staConnected&&sta&&sta!=='0.0.0.0'&&sta!=='--'&&configured&&window.handoffShownForStaIp!==sta){line('[sta-debug] updateNetworkCard sees STA IP, mark handoff shown only');/* 只标记不弹窗：页面加载/5s 状态刷新时 STA 已连接是常态（用户多半已在新地址浏览），弹窗只出现在配网等待流程（refreshWifiSta / waitWifiStaConnectionResult 路径） */window.handoffShownForStaIp=sta}if(s.version){versionLabel.textContent=s.version.replace(/^V/,'v')}}
function showReconnectOverlay(){if(reconnectOverlay)reconnectOverlay.classList.add('show')}
function hideReconnectOverlay(){if(reconnectOverlay)reconnectOverlay.classList.remove('show')}
function manualReconnect(){if(reconnectOverlay)reconnectOverlay.classList.add('show');tryReconnect()}
function semText(n,f){try{const v=getComputedStyle(document.documentElement).getPropertyValue(n);return (v&&v.trim())||f}catch(e){return f}}
async function tryReconnect(){try{const r=await fetch('/api/status',{cache:'no-store'});if(!r.ok)throw new Error('status not ok');const t=await r.text();renderStatus(t);updateNetworkCard(parseStatusText(t));connectionLost=false;hideReconnectOverlay();line('[sta-debug] reconnected');return true}catch(e){return false}}
async function refreshStatus(){try{const r=await fetch('/api/status');const t=await r.text();renderStatus(t);updateNetworkCard(parseStatusText(t));if(connectionLost){connectionLost=false;hideReconnectOverlay();line('[sta-debug] connection restored')}}catch(e){if(!connectionLost){connectionLost=true;showReconnectOverlay();line('[sta-debug] connection lost, start reconnect')}if(!reconnectTimer){reconnectTimer=setInterval(async ()=>{if(await tryReconnect()){clearInterval(reconnectTimer);reconnectTimer=0}},3000)}}}
async function pollLog(){try{const r=await fetch('/api/log?since='+lastLogSeq);const j=await r.json();for(const e of j.entries){lastLogSeq=Math.max(lastLogSeq,e.seq);appendLogLine('['+e.t+']['+e.src+'] '+e.line,e.src)}}catch(e){line('log error: '+e)}}
let lastRcDomUpdate=0;function updateState(p){const modes={0:[t('mode.value.rc'),t('mode.manual')],1:[t('mode.value.assist'),t('mode.assist')],2:[t('mode.value.auto'),t('mode.auto')]},m=modes[p.mode]||['MODE '+p.mode,t('mode.unknown')];modeCard.className='stateCard mode'+p.mode;modeValue.textContent=m[0];modeSub.textContent=m[1];parkCard.className='stateCard '+(p.park?'parkLocked':'parkUnlocked');parkValue.textContent=p.park?t('park.locked'):t('park.unlocked');parkSub.textContent=p.park?t('park.guarded'):t('park.enabled');const de=!!p.de,da=!!p.da,dc=Number(p.dc||0),gzf=Number(p.gzf||0);driftCard.className='stateCard '+(!de?'driftOff':da?'driftActive':'driftArmed');driftValue.textContent=!de?t('drift.off'):da?t('drift.active'):t('drift.armed');driftSub.textContent='comp='+dc.toFixed(1)+' gzf='+gzf.toFixed(2);{const _np=Math.max(0,Math.min(100,(Math.max(-70,Math.min(70,dc))+70)*100/140));driftNeedle.style.left='0';driftNeedle.style.transform='translateX('+(_np/100*(driftNeedle.parentElement?driftNeedle.parentElement.clientWidth:0))+'px)'}if(performance.now()-lastRcDomUpdate>200){[p.ch1,p.ch2,p.ch3,p.ch4,p.ch5,p.ch6].forEach((v,i)=>chValues[i].textContent=v??'----');lastRcDomUpdate=performance.now()}const sd=Number(p.sd),ed=Number(p.ed),sdEl=document.getElementById('servoDutyValue'),edEl=document.getElementById('escDutyValue');if(sdEl)sdEl.textContent=!isNaN(sd)?sd:'----';if(edEl)edEl.textContent=!isNaN(ed)?ed:'----';const sm=Number(p.sm),mm=Number(p.mm),smEl=document.getElementById('servoMidValue'),mmEl=document.getElementById('motorMidValue');if(smEl)smEl.textContent=!isNaN(sm)?sm:'----';if(mmEl)mmEl.textContent=!isNaN(mm)?mm:'----';const tl=Number(p.tl),tu=Number(p.tu),mmv=Number(p.mm),tlEl=document.getElementById('throttleMinValue'),tuEl=document.getElementById('throttleMaxValue'),tls=document.getElementById('throttleMinSlider'),tus=document.getElementById('throttleMaxSlider');if(tlEl&&document.activeElement!==tlEl)tlEl.value=!isNaN(tl)?tl:'';if(tuEl&&document.activeElement!==tuEl)tuEl.value=!isNaN(tu)?tu:'';if(tls&&!rcThrottleRangeLocked('min',tls)&&!isNaN(mmv)){tls.max=mmv;if(tlEl)tlEl.max=mmv;if(!isNaN(tl))tls.value=tl;}if(tus&&!rcThrottleRangeLocked('max',tus)&&!isNaN(mmv)){tus.min=mmv;if(tuEl)tuEl.min=mmv;if(!isNaN(tu))tus.value=tu;}const v=Number(p.vol);if(!isNaN(v)&&v>=5){voltageValue.textContent=v.toFixed(1)+'V';const pct=Math.max(0,Math.min(100,Math.round((v-10.5)/(12.6-10.5)*100)));voltageSub.textContent=pct+'%';voltageCard.className='stateCard '+(pct>30?'mode0':pct>15?'driftArmed':'driftOff')}else{voltageValue.textContent='--';voltageSub.textContent='--';voltageCard.className='stateCard driftOff'}const parkLocked=!!p.park;if(parkLocked){if(parkLockedAt===0)parkLockedAt=performance.now()}else{parkLockedAt=0;if(screenSaverActive)exitScreenSaver()}const now=performance.now();const ch1Val=Number(p.ch1);if(!isNaN(ch1Val)){ch1Samples.push({t:now,v:ch1Val});while(ch1Samples.length>0&&now-ch1Samples[0].t>60000)ch1Samples.shift();if(ch1Samples.length>=2){let minCh1=Infinity,maxCh1=-Infinity;for(const s of ch1Samples){if(s.v<minCh1)minCh1=s.v;if(s.v>maxCh1)maxCh1=s.v}const range=maxCh1-minCh1;if(!screenSaverActive&&parkLockedAt>0&&now-parkLockedAt>=60000&&range<10){enterScreenSaver()}else if(screenSaverActive&&range>=10){exitScreenSaver()}}else if(screenSaverActive&&ch1Samples.length===1){const last=ch1Samples[0].v;if(Math.abs(ch1Val-last)>=10){exitScreenSaver()}}}}
let drawPending=false;function scheduleDraw(){if(drawPending)return;drawPending=true;requestAnimationFrame(()=>{drawPending=false;draw()})}// 服务端遥测/日志 seq 是 RAM 计数器，设备重启归零；lastDataSeq/lastLogSeq 只增不减会把重启后的
// 新数据判成"已读"永久静默——/api/data 的 latest 不受 since 过滤，seq 回退即可靠检出并重置续收
function resetDataSeqOnRollback(seq){if(typeof seq!=='number'||seq>=lastDataSeq)return false;lastDataSeq=0;lastLogSeq=0;line(t('data.seqReset'));return true}
// 帧内历史点也逐个进 tub 录制（此前只录 latest，一帧多点全丢）；points 末点与 latest 同 seq 时
// 由 tp 内的 tubLastSeq 去重吸收，TUB_MAX_SAMPLES 自动停语义不变
function handleDataPayload(j,transport,elapsed){if(j.latest)resetDataSeqOnRollback(j.latest.seq);const arr=j.points||[];let latest=j.latest||null;let added=0;for(const p of arr){p.req=transport==='ws'?0:elapsed;lastDataSeq=Math.max(lastDataSeq,p.seq||0);tp(p);if(!chartPaused&&!screenSaverActive){addPoint(p);added++}}if(latest){lastDataSeq=Math.max(lastDataSeq,latest.seq||0);updateState(latest);tp(latest)}const p=latest||latestPoint();dataTransport=transport;if(p){thrMeta.textContent=p.thr;strMeta.textContent=p.str;gzMeta.textContent=Number(p.gz||0).toFixed(3)}if(added>0)scheduleDraw()}
function decodeBinaryDataPayload(buffer){const v=new DataView(buffer);let o=0;const u8=()=>v.getUint8(o++),u16=()=>{const x=v.getUint16(o,true);o+=2;return x},u32=()=>{const x=v.getUint32(o,true);o+=4;return x},i16=()=>{const x=v.getInt16(o,true);o+=2;return x},f32=()=>{const x=v.getFloat32(o,true);o+=4;return x};if(u8()!==77||u8()!==52)throw new Error('bad magic');const version=u8();u8();if(version!==2)throw new Error('bad version');const dropped=u32(),seq=u32(),t=u32(),dt=u16(),thr=i16(),str=i16(),gz=f32(),gx=f32(),gy=f32(),ax=f32(),ay=f32(),az=f32(),mode=u8(),park=u8();const ch=[u16(),u16(),u16(),u16(),u16(),u16()];const latest={seq,t,dt,thr,str,gz,gx,gy,ax,ay,az,mode,park,ch1:ch[0],ch2:ch[1],ch3:ch[2],ch4:ch[3],ch5:ch[4],ch6:ch[5],rct:i16(),rcs:i16(),pt:i16(),ps:i16(),gzf:f32(),dc:f32(),de:u8(),da:u8(),vol:f32(),pseudoSpeed:f32(),sd:u16(),ed:u16(),sm:u16(),mm:u16(),tl:i16(),tu:i16()};const count=u8(),points=[];for(let i=0;i<count;i++)points.push({seq:u32(),t:u32(),dt:u16(),thr:i16(),str:i16(),gz:f32()});return{type:'data',dropped,latest,points}}
function dataWsUrl(){return (location.protocol==='https:'?'wss:':'ws:')+'//'+location.hostname+':81/'}
function scheduleDataWsReconnect(){if(dataWsReconnectTimer)return;dataWsReconnectTimer=setTimeout(()=>{dataWsReconnectTimer=0;connectDataSocket();dataWsReconnectDelay=Math.min(8000,dataWsReconnectDelay*2)},dataWsReconnectDelay)}
function connectDataSocket(){try{if(dataWs&&dataWs.readyState!==WebSocket.CLOSED)return;if(dataWs){dataWs.onclose=null;dataWs.onerror=null;try{dataWs.close()}catch(e){}}const ws=new WebSocket(dataWsUrl());dataWs=ws;ws.binaryType='arraybuffer';ws.onopen=()=>{if(dataWs!==ws){ws.close();return}dataWsConnected=true;dataWsReconnectDelay=1000;dataTransport='ws';ws.send('since:'+lastDataSeq)};ws.onmessage=e=>{if(dataWs!==ws)return;try{if(typeof e.data==='string'){const j=JSON.parse(e.data);if(j&&j.type==='log'&&j.line!==undefined){lastLogSeq=Math.max(lastLogSeq,j.seq||0);appendLogLine('['+j.t+']['+j.src+'] '+j.line,j.src);return}if(j&&j.type==='hello'){resetDataSeqOnRollback(j.seq);return}return}if(e.data instanceof ArrayBuffer){handleDataPayload(decodeBinaryDataPayload(e.data),'ws',0);return}if(e.data instanceof Blob){e.data.arrayBuffer().then(b=>{if(dataWs===ws)handleDataPayload(decodeBinaryDataPayload(b),'ws',0)}).catch(err=>line('ws parse error: '+err));return}}catch(err){line('ws parse error: '+err)}};ws.onclose=()=>{if(dataWs!==ws)return;dataWsConnected=false;dataWs=null;scheduleDataWsReconnect();if(!dataPolling)setTimeout(pollData,2000)};ws.onerror=()=>{if(dataWs!==ws)return;dataWsConnected=false;try{ws.close()}catch(e){}}}catch(e){dataWsConnected=false;dataWs=null;line('ws error: '+e);scheduleDataWsReconnect();if(!dataPolling)setTimeout(pollData,2000)}}
async function pollData(){if(dataWsConnected)return;if(dataPolling)return;dataPolling=true;let delay=60;const start=performance.now();try{const r=await fetch('/api/data?since='+lastDataSeq);const j=await r.json();const elapsed=performance.now()-start;handleDataPayload(j,'poll',elapsed);delay=(j.points||[]).length?Math.max(30,Math.min(80,Math.round(elapsed*1.2))):100}catch(e){delay=160;line('data error: '+e)}finally{dataPolling=false;if(!dataWsConnected)setTimeout(pollData,delay)}}
// 新契约：受保护端点鉴权失败统一 403 JSON {"error":"auth_required"}，与大写 NACK 同路；
// JOYSTICK_* 两个 NACK 给具体指引；其余 NACK/JSON error 串兜底原文展示，不再静默吞掉
function explainCommandError(text){if(!text)return '';const s=String(text).trim();if(!s)return '';if(s.includes('PARK_REQUIRED'))return t('error.parkRequired');if(s.includes('AUTH_REQUIRED')||s.includes('UNAUTHORIZED')||s.includes('auth_required'))return t('error.authRequired');if(s.includes('JOYSTICK_INVALID_RANGE'))return t('error.joystickInvalidRange');if(s.includes('JOYSTICK_SAVE_FAILED'))return t('error.joystickSaveFailed');if(s.startsWith('NACK')||s.includes('"error"'))return s;return ''}
function showCommandError(text){const msg=explainCommandError(text);if(msg)showToast(msg,false)}
async function sendWebCmd(v){const r=await fetch('/api/cmd?target=web',{method:'POST',headers:{'Content-Type':'text/plain'},body:v});const t=await r.text();showCommandError(t);refreshStatus();setTimeout(pollLog,200)}async function setServoMid(){const sd=document.getElementById('servoDutyValue').textContent;if(sd&&sd!=='----')await sendWebCmd('SERVO_MID '+sd)}
async function setMotorMid(){const ed=document.getElementById('escDutyValue').textContent;if(ed&&ed!=='----')await sendWebCmd('MOTOR_MID '+ed)}
const rcRangeEditing={min:false,max:false};
function rcThrottleRangeInput(which,el){rcRangeEditing[which]=true;const num=document.getElementById(which==='min'?'throttleMinValue':'throttleMaxValue');if(num)num.value=el.value;}
function rcThrottleRangeCommit(which,el){if(which==='min')setThrottleMin(el.value);else setThrottleMax(el.value);setTimeout(()=>{rcRangeEditing[which]=false;},1200)}
function rcThrottleRangeLocked(which,el){return rcRangeEditing[which]||document.activeElement===el}
function setThrottleMin(v){sendWebCmd('THROTTLE_MIN '+v)}
function setThrottleMax(v){sendWebCmd('THROTTLE_MAX '+v)}
function commitThrottleLimit(el,slider,setter){const s=document.getElementById(slider);const v=parseInt(el.value,10);if(isNaN(v)){el.value=s.value;return}const c=Math.max(Number(s.min),Math.min(Number(s.max),v));el.value=c;s.value=c;window[setter](c)}
function commitThrottleMin(el){commitThrottleLimit(el,'throttleMinSlider','setThrottleMin')}
function commitThrottleMax(el){commitThrottleLimit(el,'throttleMaxSlider','setThrottleMax')}
async function sendCmd(){const v=cmd.value.trim();if(!v)return;const target=(cmdTarget?cmdTarget.value:'web')||'web';const r=await fetch('/api/cmd?target='+encodeURIComponent(target),{method:'POST',headers:{'Content-Type':'text/plain'},body:v});const t=await r.text();showCommandError(t);cmd.value='';refreshStatus();setTimeout(pollLog,200)}
function renderDevMode(v){uiDevMode=!!v;const b=document.getElementById('devModeToggle');if(b){b.classList.toggle('devOn',uiDevMode);b.setAttribute('aria-checked',uiDevMode?'true':'false')}}function toggleDevModeFromSwitch(){if(uiDevMode){setDevMode(false)}else{devModeModal.classList.add('show');document.getElementById('devModeConfirmBtn').focus()}}
async function refreshDevMode(){try{const r=await fetch('/api/devmode');const j=await r.json();renderDevMode(!!j.enabled)}catch(e){}}
function closeDevModeModal(ok){devModeModal.classList.remove('show');if(ok)setDevMode(true)}
let confirmModalAction=null;
function openConfirmModal(titleKey,okKey,warn,onOk){document.getElementById('confirmTitle').textContent=t(titleKey);const okBtn=document.getElementById('confirmOkBtn');okBtn.textContent=t(okKey);document.getElementById('confirmDialog').classList.toggle('warn',!!warn);confirmModalAction=onOk;document.getElementById('confirmModal').classList.add('show');okBtn.focus()}
function closeConfirmModal(ok){document.getElementById('confirmModal').classList.remove('show');const fn=confirmModalAction;confirmModalAction=null;if(ok&&fn)fn()}
let authModalResolve=null;
function openAuthModal(){const p=document.getElementById('authPassword');p.value='';document.getElementById('authModal').classList.add('show');setTimeout(()=>p.focus(),50);return new Promise(r=>{authModalResolve=r})}
function closeAuthModal(ok){const p=document.getElementById('authPassword');document.getElementById('authModal').classList.remove('show');const r=authModalResolve;authModalResolve=null;if(r)r(ok?p.value:null)}
async function setDevMode(v){try{const r=await fetch('/api/devmode',{method:'POST',headers:{'Content-Type':'text/plain'},body:v?'1':'0'});if(!r.ok)throw new Error(await r.text());const j=await r.json();renderDevMode(!!j.enabled);refreshStatus()}catch(e){line('dev mode error: '+e);refreshDevMode()}}





async function refreshWifiAp(){try{const r=await fetch('/api/wifi-ap');const j=await r.json();apSsid.value=j.ssid||'';return j}catch(e){line('ap config error: '+e);return null}}
function updateApPreview(){const raw=apSsid.value;const clean=raw.replace(/[^A-Za-z0-9]/g,'');apSsid.value=clean;const p=clean.trim();apPreview.textContent=p?t('wifi.apPreview')+p+'-ESP':'';if(!apSaving){if(raw!==clean){apNotice.textContent=t('wifi.apNotice');apNotice.style.display=''}else apNotice.style.display='none'}}async function openWifiApModal(){apNotice.textContent=t('wifi.apNotice');apNotice.style.display='none';apSaveBtn.disabled=false;apSaveBtn.textContent=t('wifi.saveRestartAp');await refreshWifiAp();const s=apSsid.value;if(s&&s.endsWith('-ESP'))apSsid.value=s.slice(0,-4);updateApPreview();wifiApModal.classList.add('show');if(!document.body.classList.contains('wifi'))apSsid.focus()}
function closeWifiApModal(){if(apSaving)return;wifiApModal.classList.remove('show')}
async function saveWifiAp(){if(apSaving)return;const v=apSsid.value.trim();if(!v||!/^([A-Za-z0-9]{1,6})$/.test(v)){apNotice.textContent=t('wifi.apInvalid');apNotice.style.display='';return}try{apSaving=true;apSaveBtn.disabled=true;apSaveBtn.textContent=t('wifi.apSaving');apNotice.textContent=t('wifi.apSavingNotice');apNotice.style.display='';const body=new URLSearchParams();body.set('ssid',v);const r=await fetch('/api/wifi-ap',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body});if(!r.ok){const txt=await r.text();showCommandError(txt);apNotice.style.display='';if(txt.includes('invalid_ssid'))apNotice.textContent=t('wifi.apInvalid');else apNotice.textContent=t('wifi.apSaveFailed');throw new Error(txt)}showToast(t('wifi.apSaved'),true);wifiApModal.classList.remove('show');refreshStatus()}catch(e){line('wifi ap save error: '+e)}finally{apSaving=false;apSaveBtn.disabled=false;apSaveBtn.textContent=t('wifi.saveRestartAp')}}
function isWifiStaModalOpen(){return wifiStaModal.classList.contains('show')}
function updateStaPasswordEye(){staPasswordEye.innerHTML=staPasswordVisible?ICON_EYE_OFF:ICON_EYE;staPasswordEye.title=staPasswordVisible?t('wifi.hidePassword'):t('wifi.showPassword')}
// SSID 输入框已被改动（≠ 服务端当前配置）时跳过密码掩码回填：否则 5s 轮询会把旧配置的
// 掩码填回来，staSsid 监听刚清掉的占位被复活，saveWifiSta 又会走 keep_password=1 拿旧密码连新网
function renderStaPasswordState(j,force=false){if(!j)return;if(!force&&(document.activeElement===staPassword||staPasswordDirty||staSsid.value.trim()!==(j.ssid||'')))return;staPasswordVisible=false;staSavedPassword='';staSavedPasswordKnown=false;if(j.password_set&&Number(j.password_len||0)>0){staPassword.value='*'.repeat(Number(j.password_len||0));staPassword.type='password';staPasswordPlaceholder=true}else{staPassword.value='';staPassword.type='password';staPasswordPlaceholder=false}staPasswordDirty=false;updateStaPasswordEye()}
async function refreshWifiSta(forceFill=false){try{const r=await fetch('/api/wifi-sta');const j=await r.json();if(forceFill||(!isWifiStaModalOpen()&&document.activeElement!==staSsid))staSsid.value=j.ssid||'';renderStaPasswordState(j,forceFill);if(!j.connected){window.handoffShownForStaIp=''}return j}catch(e){line('sta config error: '+e);return null}}
function openWifiScanPopover(e){if(e)e.stopPropagation();wifiScanPopover.classList.add('show');refreshWifiScan();if(!wifiScanTimer)wifiScanTimer=setInterval(refreshWifiScan,1000)}
function closeWifiScanPopover(){wifiScanPopover.classList.remove('show');if(wifiScanTimer){clearInterval(wifiScanTimer);wifiScanTimer=0}wifiScanBusy=false}
async function refreshWifiScan(){if(wifiScanBusy)return;wifiScanBusy=true;try{const r=await fetch('/api/wifi-sta/scan');const j=await r.json();const nets=(j.networks||[]).sort((a,b)=>(b.rssi||-999)-(a.rssi||-999));wifiScanList.textContent='';if(!nets.length){wifiScanStatus.textContent=j.scanning?t('wifi.scanning'):t('wifi.scanNone')}else{wifiScanStatus.textContent=j.scanning?t('wifi.scanning'):t('wifi.scanSelect');nets.forEach(n=>{const b=document.createElement('button'),m=document.createElement('span');b.className='scanRow';b.type='button';b.onclick=()=>selectWifiSsid(n.ssid,n.channel);b.textContent=n.ssid;m.className='scanMeta';m.textContent=(n.rssi||0)+' dBm CH'+(n.channel||'?')+(n.secure?' 🔒':' OPEN');b.appendChild(m);wifiScanList.appendChild(b)})}}catch(e){wifiScanStatus.textContent=t('wifi.scanFailed');line('wifi scan error: '+e)}finally{wifiScanBusy=false}}
function selectWifiSsid(ssid,channel){staSelectedChannel=Number(channel)||0;staSsid.value=ssid;staPassword.value='';staPasswordPlaceholder=false;staPasswordDirty=false;staPasswordVisible=false;staSavedPassword='';staSavedPasswordKnown=false;updateStaPasswordEye();closeWifiScanPopover();resetStaConnectBtn();staPassword.focus()}
async function fetchSavedStaPassword(){const r=await fetch('/api/wifi-sta/password');if(!r.ok){showCommandError(await r.text());return null}const j=await r.json();staSavedPassword=j.password||'';staSavedPasswordKnown=true;return staSavedPassword}
function resetStaConnectBtn(){const b=document.getElementById('staConnectBtn');if(b&&document.getElementById('hostWifiToggle').checked){b.textContent=t('wifi.hostSendBtn');b.onclick=saveHostWifi}}
function maskStaPassword(){if(staSavedPasswordKnown&&!staPasswordDirty){staPassword.value='*'.repeat(staSavedPassword.length);staPasswordPlaceholder=staSavedPassword.length>0}else if(staPasswordPlaceholder){staPassword.value='*'.repeat(staPassword.value.length)}staPassword.type='password';staPasswordVisible=false;updateStaPasswordEye()}
async function toggleStaPasswordVisibility(){if(staPasswordVisible){maskStaPassword();return}if(staPasswordPlaceholder&&!staPasswordDirty){const p=await fetchSavedStaPassword();if(p===null)return;staPassword.value=p;staPasswordPlaceholder=false}else{staSavedPassword='';staSavedPasswordKnown=false}staPassword.type='text';staPasswordVisible=true;updateStaPasswordEye()}
async function openWifiStaModal(){closeWifiScanPopover();staNotice.textContent=t('wifi.staNotice');document.getElementById('hostWifiToggle').checked=true;onHostWifiToggle();await refreshWifiSta(true);wifiStaModal.classList.add('show');refreshWifiHistory();if(!document.body.classList.contains('wifi'))staSsid.focus()}
function closeWifiStaModal(){closeWifiScanPopover();maskStaPassword();stopHostWifiPoll();wifiStaModal.classList.remove('show')}
function closeWifiStaFailureModal(){wifiStaFailureModal.classList.remove('show')}
async function refreshWifiHistory(){if(!isWifiStaModalOpen())return;const list=document.getElementById('wifiHistoryList'),empty=document.getElementById('wifiHistoryEmpty');if(!list||!empty)return;try{const hr=await fetch('/api/wifi-sta/history');const hj=await hr.json();const sr=await fetch('/api/wifi-sta');const sj=await sr.json().catch(()=>({}));const currentSsid=sj&&sj.connected?(sj.ssid||''):'';const entries=hj.entries||[];list.textContent='';if(!entries.length){empty.style.display='block';return}empty.style.display='none';entries.forEach(e=>{const row=document.createElement('button'),rank=document.createElement('span'),name=document.createElement('span'),del=document.createElement('button');row.type='button';row.className='histRow';row.title=t('wifi.historyFill');row.onclick=()=>selectWifiHistory(e.ssid||'',!!e.password_set);rank.className='histRank';rank.textContent='#'+(e.rank||0);name.className='histSsid';name.textContent=e.ssid||'';del.className='histDel';del.type='button';del.title=t('wifi.historyDelete');del.setAttribute('aria-label',t('wifi.historyDelete'));del.innerHTML=ICON_TRASH;del.onclick=ev=>{ev.stopPropagation();deleteWifiHistoryEntry(e.ssid,currentSsid!==''&&e.ssid===currentSsid)};row.appendChild(rank);row.appendChild(name);row.appendChild(del);list.appendChild(row)})}catch(e){line('wifi history error: '+e)}}
async function deleteWifiHistoryEntry(ssid,isCurrent){openConfirmModal('wifi.historyDeleteConfirm','wifi.historyDelete',true,()=>doDeleteWifiHistoryEntry(ssid,isCurrent))}
async function doDeleteWifiHistoryEntry(ssid,isCurrent){try{const body=new URLSearchParams();body.set('ssid',ssid);const r=await fetch('/api/wifi-sta/history/delete',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body});if(!r.ok){const msg=await r.text();showCommandError(msg);throw new Error(msg)}if(isCurrent)showToast(t('wifi.historyKeepCurrentNote'),true);await refreshWifiHistory()}catch(e){line('wifi history delete error: '+e)}}
async function selectWifiHistory(ssid,passwordSet){if(!ssid)return;staSelectedChannel=0;staSsid.value=ssid;staPasswordVisible=false;staPasswordPlaceholder=false;staSavedPassword='';staSavedPasswordKnown=false;staPassword.type='password';if(passwordSet){try{const r=await fetch('/api/wifi-sta/password?ssid='+encodeURIComponent(ssid));if(!r.ok){showCommandError(await r.text());return}const j=await r.json();staPassword.value=j.password||''}catch(e){line('wifi history password error: '+e);return}}else{staPassword.value=''}staPasswordDirty=true;updateStaPasswordEye();resetStaConnectBtn();staConnectBtn.focus()}
function closeWifiStaHandoffModal(skip){wifiStaHandoffModal.classList.remove('show');wifiStaModal.classList.remove('show');if(skip)try{localStorage.setItem('mus4.wifi.staHintSkip',window.handoffShownForStaIp||'')}catch(e){}}
function handoffStaUrl(j){const ip=(j&&j.sta_ip)||(j&&j.handoff_sta_ip)||'';return ip&&ip!=='0.0.0.0'?'http://'+ip+'/':''}
function showWifiStaHandoffModal(j){const target=(j&&j.ssid)||(j&&j.handoff_target_ssid)||staSsid.value.trim()||'--',ap=(j&&j.handoff_ap_ssid)||'--',url=handoffStaUrl(j),ip=url.replace(/^http:\/\//,'').replace(/\/$/,''),connecting=!!(j&&j.connecting);if(!connecting&&ip){if(window.handoffShownForStaIp===ip)return;try{if(localStorage.getItem('mus4.wifi.staHintSkip')===ip)return}catch(e){}}wifiStaHandoffText.textContent=(connecting?t('wifi.handoffConnecting'):t('wifi.handoffSwitch'))+target+'\n'+t('wifi.handoffLanIp')+(ip||t('wifi.handoffWaitingIp'))+'\n'+t('wifi.handoffUrl')+(url||t('wifi.handoffWaitingIp'))+'\n'+t('wifi.handoffHint')+ap+t('wifi.handoffHintTail');wifiStaHandoffModal.classList.add('show');if(!connecting&&ip)window.handoffShownForStaIp=ip}
async function copyHandoffIp(){const j=await refreshWifiSta(false),url=handoffStaUrl(j);if(!url){showToast(t('toast.newUrlUnavailable'),false);return}try{if(navigator.clipboard&&navigator.clipboard.writeText)await navigator.clipboard.writeText(url);else if(!fallbackCopyText(url))throw new Error('copy failed');showToast(t('toast.copiedUrl')+url,true)}catch(e){if(fallbackCopyText(url))showToast(t('toast.copiedUrl')+url,true);else showToast(t('toast.copyFailed'),false)}}
async function openHandoffUrl(){const j=await refreshWifiSta(false),url=handoffStaUrl(j);if(!url){showToast(t('toast.newUrlUnavailable'),false);return}location.href=url}
function showWifiStaFailureModal(j){const ssid=(j&&j.ssid)||staSsid.value.trim()||'--',reason=(j&&j.last_error_message)||t('wifi.failureReasonDefault');wifiStaFailureText.textContent=t('wifi.failureSsidLabel')+ssid+'\n'+t('wifi.failureReasonLabel')+reason+'\n'+t('wifi.failureAdvice');wifiStaFailureModal.classList.add('show');wifiStaFailureModal.querySelector('.dialogActions button').focus()}
async function probeStaConsoleUrl(url){try{await fetch(url,{mode:'no-cors',cache:'no-store'});return true}catch(e){return false}}
async function redirectToStaConsole(ip){const url='http://'+ip+'/';staNotice.textContent=t('wifi.staConnectedIp')+ip+t('wifi.staSwitchAndOpen')+url;showToast(t('wifi.staConnectedToast')+url,true);return true}
async function waitWifiStaConnectionResult(){const deadline=Date.now()+60000;let ipDeadline=0;line('[sta-debug] waitWifiStaConnectionResult start');while(Date.now()<deadline){let j=null;try{j=await refreshWifiSta(false)}catch(e){j=null;line('[sta-debug] refreshWifiSta exception: '+e)}if(!j){line('[sta-debug] poll null, retry');await new Promise(resolve=>setTimeout(resolve,800));continue}/* apply_pending=true 期间 connected/last_error 是 deferred apply 前的陈旧状态，一律继续等，false 后才评估，消除 800ms 轮询窗口内的假失败/假成功（旧固件无此字段恒走原逻辑） */if(j.apply_pending===true){line('[sta-debug] apply pending, keep waiting');showWifiStaHandoffModal({...j,connecting:true});await new Promise(resolve=>setTimeout(resolve,800));continue}line('[sta-debug] poll connected='+j.connected+' ip='+j.sta_ip+' handoff='+j.handoff_active+' error='+j.last_error+' timed_out='+j.timed_out);if(j&&j.connected){if(!j.sta_ip||j.sta_ip==='0.0.0.0'){if(ipDeadline===0)ipDeadline=Date.now()+5000;if(Date.now()<ipDeadline){staNotice.textContent=t('wifi.staGettingIp');showWifiStaHandoffModal({...j,connecting:true});await new Promise(resolve=>setTimeout(resolve,800));continue}}staNotice.textContent=t('wifi.staConnected')+'\n'+t('wifi.handoffLanIp')+j.sta_ip+'\n'+t('wifi.handoffUrl')+'http://'+j.sta_ip+'/';await refreshStatus();cmd.value='';if(j.sta_ip&&j.sta_ip!=='0.0.0.0'){line('[sta-debug] showing handoff modal');showWifiStaHandoffModal(j);showToast(t('wifi.staConnectedToast')+handoffStaUrl(j),true)}else if(j.handoff_active){line('[sta-debug] showing handoff modal (handoff_active)');showWifiStaHandoffModal(j)}else{line('[sta-debug] connected but no handoff condition met')}return true}if(j&&(j.last_error||j.timed_out)){window.handoffShownForStaIp='';staNotice.textContent=t('wifi.connectFailed');line('[sta-debug] failure: '+j.last_error+' / '+j.last_error_message);showWifiStaFailureModal(j);return false}showWifiStaHandoffModal({...j,connecting:true});await new Promise(resolve=>setTimeout(resolve,800))}window.handoffShownForStaIp='';staNotice.textContent=t('wifi.connectFailed');line('[sta-debug] timeout');showWifiStaFailureModal({ssid:staSsid.value.trim(),last_error_message:t('wifi.staTimeout')});return false}
function onHostWifiToggle(){const hw=document.getElementById('hostWifiToggle').checked,bar=document.getElementById('hostWifiStatusBar'),clearBtn=document.getElementById('staClearBtn'),connectBtn=document.getElementById('staConnectBtn'),notice=document.getElementById('staNotice');if(hw){clearBtn.style.display='none';connectBtn.textContent=t('wifi.hostSendBtn');connectBtn.onclick=saveHostWifi;notice.textContent=t('wifi.hostNotice');bar.style.display='block';pollHostWifiStatus();stopHostWifiPoll();hostWifiPollTimer=setInterval(pollHostWifiStatus,5000)}else{clearBtn.style.display='';connectBtn.textContent=t('button.connect');connectBtn.onclick=saveWifiSta;notice.textContent=t('wifi.staNotice');bar.style.display='none';stopHostWifiPoll()}}
let hostWifiPollTimer=0;function stopHostWifiPoll(){if(hostWifiPollTimer){clearInterval(hostWifiPollTimer);hostWifiPollTimer=0}}
async function pollHostWifiStatus(){try{const r=await fetch('/api/host-wifi-status');const j=await r.json();const lbl=document.getElementById('hostWifiStatusLabel'),ipEl=document.getElementById('hostWifiStatusIp'),errEl=document.getElementById('hostWifiStatusError');if(j.status==='IDLE'){if(j.host_ip&&j.host_ip_age_s<=60){setHostWifiLabel('wifi.hostStatus.hostOnline');ipEl.style.display='';ipEl.textContent='IP: '+j.host_ip}else{setHostWifiLabel('wifi.hostStatus.waitingHost');ipEl.style.display='none'}errEl.style.display='none'}else{setHostWifiLabel({connecting:'wifi.hostStatus.connecting',connected:'wifi.hostStatus.connected',failed:'wifi.hostStatus.failed'}[j.status]||'wifi.hostStatus.connecting');if(j.status==='connected'){ipEl.style.display='';ipEl.textContent='IP: '+j.ip;errEl.style.display='none';stopHostWifiPoll();const doneBtn=document.getElementById('staConnectBtn');if(doneBtn&&document.getElementById('hostWifiToggle').checked){doneBtn.textContent=t('wifi.hostDoneBtn');doneBtn.onclick=closeWifiStaModal}showToast(t('wifi.hostOkToast')+j.ip,true)}else if(j.status==='failed'){errEl.style.display='';errEl.textContent=t('wifi.hostFailPrefix')+j.error;ipEl.style.display='none';stopHostWifiPoll()}else{ipEl.style.display='none';errEl.style.display='none'}}}catch(e){}};
async function saveHostWifi(){const ssid=staSsid.value.trim();let pwd=staPassword.value;if(!ssid){alert(t('wifi.ssidEmpty'));return}closeWifiScanPopover();if(!staPasswordDirty&&staPasswordPlaceholder){let p=null;try{const pr=await fetch('/api/wifi-sta/password?ssid='+encodeURIComponent(ssid));if(pr.ok){const pj=await pr.json();p=pj.password||''}}catch(e){}if(p===null){p=await fetchSavedStaPassword();if(p===null)return}pwd=p}document.getElementById('hostWifiStatusBar').style.display='block';document.getElementById('hostWifiStatusLabel').textContent=t('wifi.hostSending');const cmd='WIFI|'+ssid+'|'+pwd;try{const r=await fetch('/api/cmd?target=serial',{method:'POST',headers:{'Content-Type':'text/plain'},body:cmd});if(r.ok){document.getElementById('hostWifiStatusLabel').textContent=t('wifi.hostWaitResponse');stopHostWifiPoll();hostWifiPollTimer=setInterval(pollHostWifiStatus,2000)}else{const txt=await r.text();document.getElementById('hostWifiStatusLabel').textContent=t('wifi.hostSendFailed');document.getElementById('hostWifiStatusError').textContent=txt;document.getElementById('hostWifiStatusError').style.display=''}}catch(e){document.getElementById('hostWifiStatusLabel').textContent=t('wifi.hostSendFailed');document.getElementById('hostWifiStatusError').textContent=e.message||t('wifi.networkError');document.getElementById('hostWifiStatusError').style.display=''}}
async function saveWifiSta(){try{closeWifiScanPopover();staNotice.textContent=t('wifi.staConnecting');line('[sta-debug] saveWifiSta start ssid='+staSsid.value.trim());const body=new URLSearchParams();body.set('ssid',staSsid.value.trim());body.set('source',wifiStaSaveSource());if(staSelectedChannel>=1&&staSelectedChannel<=14)body.set('channel',String(staSelectedChannel));if(!staPasswordDirty&&(staPasswordPlaceholder||staSavedPasswordKnown))body.set('keep_password','1');else body.set('password',staPassword.value);const r=await fetch('/api/wifi-sta',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body});if(!r.ok){const txt=await r.text();staNotice.textContent=t('wifi.connectFailed');showWifiStaFailureModal({ssid:staSsid.value.trim(),last_error_message:txt});throw new Error(txt)}const saved=await r.json().catch(()=>null);line('[sta-debug] saved response handoff_active='+(saved&&saved.state&&saved.state.handoff_active));showWifiStaHandoffModal({...(saved&&saved.state||{}),connecting:true});staPassword.value='';staPasswordPlaceholder=false;staPasswordDirty=false;staPasswordVisible=false;staSavedPassword='';staSavedPasswordKnown=false;updateStaPasswordEye();await refreshWifiSta(true);refreshStatus();await waitWifiStaConnectionResult()}catch(e){line('wifi sta save error: '+e)}}
async function clearWifiSta(){openConfirmModal('wifi.clearConfirm','button.clear',true,doClearWifiSta)}
async function doClearWifiSta(){try{closeWifiScanPopover();const r=await fetch('/api/wifi-sta/clear',{method:'POST'});if(!r.ok){const t=await r.text();showCommandError(t);throw new Error(t)}staPassword.value='';staPasswordPlaceholder=false;staPasswordDirty=false;staPasswordVisible=false;staSavedPassword='';staSavedPasswordKnown=false;updateStaPasswordEye();await refreshWifiSta(true);refreshStatus();closeWifiStaModal()}catch(e){line('wifi sta clear error: '+e)}}
async function quick(v){cmd.value=v;await sendCmd()}
staPassword.addEventListener('input',()=>{if(staPasswordPlaceholder){staPassword.value=staPassword.value.replace(/^\*+/,'');staPasswordPlaceholder=false}staPasswordDirty=true;staSavedPasswordKnown=false;resetStaConnectBtn()});
let staSelectedChannel=0;
// 改 SSID 时同步清掉旧密码的掩码占位与 keep_password 依据，
// 否则 saveWifiSta 会带 keep_password=1 拿旧密码去连新网络
staSsid.addEventListener('input',()=>{staSelectedChannel=0;staPassword.value='';staPassword.type='password';staPasswordPlaceholder=false;staPasswordDirty=false;staPasswordVisible=false;staSavedPassword='';staSavedPasswordKnown=false;updateStaPasswordEye()});
cmd.addEventListener('keydown',e=>{if(e.key==='Enter')sendCmd()});
document.getElementById('authPassword').addEventListener('keydown',e=>{if(e.key==='Enter')closeAuthModal(true)});
cmdTarget.addEventListener('change',e=>{applyCmdTarget(e.target.value)});
function addPoint(p){const dt=Number(p.dt||16);smoothedDt=smoothedDt*0.85+Math.max(0,Math.min(80,dt))*0.15;p.dts=smoothedDt;points[pointHead]=p;pointHead=(pointHead+1)%points.length;if(pointCount<points.length)pointCount++}
function latestPoint(){return pointCount?points[(pointHead+points.length-1)%points.length]:null}
function pointAt(i){return points[(pointHead-pointCount+i+points.length)%points.length]}
function map(v,min,max,h){if(max===min)return h/2;return h-(v-min)*(h/(max-min))}
function ensureGrid(){const w=cw,h=ch;if(gridReady&&gridCanvas.width===w*dpr&&gridCanvas.height===h*dpr)return;gridCanvas.width=w*dpr;gridCanvas.height=h*dpr;gridCtx.setTransform(dpr,0,0,dpr,0,0);gridCtx.clearRect(0,0,w,h);gridCtx.strokeStyle=CHART_THEMES[resolvedTheme()].grid;gridCtx.lineWidth=1;for(let i=0;i<9;i++){const y=Math.round(20+i*(h-40)/8);gridCtx.beginPath();gridCtx.moveTo(36,y);gridCtx.lineTo(w-16,y);gridCtx.stroke()}gridReady=true}
function drawSeries(key,color,min,max,divisor=1){const w=cw,h=ch,plotX=36,plotW=w-52,plotH=h-40;if(pointCount<2)return;const stepX=plotW/255,rightX=plotX+plotW,buckets=[];for(let i=0;i<pointCount;i++){const p=pointAt(i);if(!p)continue;const x=rightX-(pointCount-1-i)*stepX;const xi=Math.round(x);if(xi<plotX-5||xi>w-16+5)continue;const y=20+map((p[key]||0)/divisor,min,max,plotH);let b=buckets[xi];if(!b)buckets[xi]={min:y,max:y,xSum:x,count:1,gap:(p.dt||16)>80};else{if(y<b.min)b.min=y;if(y>b.max)b.max=y;b.xSum+=x;b.count++;if((p.dt||16)>80)b.gap=true}}ctx.strokeStyle=color;ctx.beginPath();let drawn=false;for(let xi=0;xi<=w;xi++){const b=buckets[xi];if(!b)continue;const x=b.xSum/b.count;const mid=(b.min+b.max)/2;if(!drawn||b.gap){ctx.moveTo(x,mid);drawn=true}else{ctx.lineTo(x,mid)}if(b.max-b.min>1){ctx.moveTo(x,b.min);ctx.lineTo(x,b.max);ctx.moveTo(x,mid)}}if(drawn)ctx.stroke()}
function draw(){const w=cw,h=ch;ensureGrid();ctx.clearRect(0,0,w,h);ctx.drawImage(gridCanvas,36*dpr,0,(w-52)*dpr,h*dpr,36,0,w-52,h);const ct=CHART_THEMES[resolvedTheme()];ctx.fillStyle=ct.axis;ctx.font='12px sans-serif';ctx.textAlign='right';ctx.textBaseline='middle';const yLabels=h<150?[1,0,-1]:[1,0.75,0.5,0.25,0,-0.25,-0.5,-0.75,-1];for(let i=0;i<yLabels.length;i++){ctx.fillText(String(yLabels[i]),32,Math.round(20+i*(h-40)/(yLabels.length-1)))}ctx.save();ctx.beginPath();ctx.rect(36,0,w-52,h);ctx.clip();ctx.lineWidth=2;drawSeries('thr',ct.thr,-1,1,100);drawSeries('str',ct.str,-1,1,100);drawSeries('gz',ct.gz,-1,1,5);if(screenSaverActive){ctx.fillStyle=ct.saver;ctx.font='20px sans-serif';ctx.textAlign='center';ctx.fillText('Drifting for Fun~',w/2,h/2)}ctx.restore()}
function renderLoop(now){requestAnimationFrame(renderLoop);let dt=Math.min(100,now-lastFrameTime);lastFrameTime=now;if(document.hidden||chartPaused)return;if(screenSaverActive){const stepX=(cw-52)/255;scrollOffset+=dt/18*stepX;scrollOffset=Math.min(scrollOffset,stepX*1.5);while(scrollOffset>=stepX){addPoint({seq:0,t:saverTime,dt:16,thr:90*Math.sin(saverTime/400),str:90*Math.sin(saverTime/550+1),gz:5*Math.sin(saverTime/300+2)});saverTime+=16;scrollOffset-=stepX}if(now-lastDrawTime>=16){lastDrawTime=now;draw()}}}
// CC 内嵌设置视图（embedded+settings）：向 DD 父页面 postMessage 上报文档完整高度，父页面据此
// 把 iframe 拉到与内容等高，实现整页一滑到底（iframe 内部不再单独滚动）。跨域父页面无法直接
// 量这里，只能走 postMessage；两个懒加载子 iframe（/drift、/judge）加载后会撑高页面，靠
// ResizeObserver 持续捕获高度变化。独立打开（无 embedded）时不调用本函数，行为完全不变。
function initEmbedHeightReporter(){var post=function(){try{var h=Math.max(document.documentElement?document.documentElement.scrollHeight:0,document.body?document.body.scrollHeight:0);if(h>0&&window.parent&&window.parent!==window)window.parent.postMessage({type:'dd-embed-height',height:h},'*')}catch(e){}};post();window.addEventListener('load',post);window.addEventListener('resize',post);if(window.ResizeObserver){if(document.body)new ResizeObserver(post).observe(document.body);if(document.documentElement)new ResizeObserver(post).observe(document.documentElement)}}
function initEmbedTuneFrames(){document.querySelectorAll('.embedTuneFrame').forEach(function(f){var src=f.getAttribute('data-src');if(!src)return;f.addEventListener('load',function(){try{var doc=f.contentDocument;if(!doc)return;var fit=function(){try{var b=doc.body;if(!b)return;var cs=doc.defaultView?doc.defaultView.getComputedStyle(b):null;var mt=cs?parseFloat(cs.marginTop)||0:0;var mb=cs?parseFloat(cs.marginBottom)||0:0;var h=Math.max(b.scrollHeight,b.offsetHeight)+mt+mb;if(h>0&&f.style.height!==h+'px')f.style.height=(h+2)+'px'}catch(e){}};fit();setTimeout(fit,400);setTimeout(fit,1600);if(window.ResizeObserver&&doc.body)new ResizeObserver(fit).observe(doc.body)}catch(e){}});var q='';if(src.indexOf('theme=')<0)q+='theme='+(document.documentElement.getAttribute('data-theme')||'dark');f.src=src+(q?(src.indexOf('?')<0?'?':'&')+q:'');});}
if(location.search.indexOf('embedded=1')>=0)document.body.classList.add('embedded');if(location.search.indexOf('settings=1')>=0)document.body.classList.add('settings');if(location.search.indexOf('wifi=1')>=0){document.body.classList.add('wifi');openWifiApModal();openWifiStaModal();const settingsView=document.getElementById('settingsView');const wifiAp=document.getElementById('wifiApModal');const wifiSta=document.getElementById('wifiStaModal');if(settingsView&&wifiAp&&wifiSta){settingsView.parentNode.insertBefore(wifiAp,settingsView);settingsView.parentNode.insertBefore(wifiSta,settingsView);}}if(location.search.indexOf('settings=1')>=0){const settingsView=document.getElementById('settingsView');const diagPanel=document.getElementById('diagnosticsPanel');if(settingsView&&diagPanel&&settingsView.parentNode){settingsView.parentNode.insertBefore(diagPanel,settingsView);}}if(location.search.indexOf('settings=1')>=0||location.search.indexOf('wifi=1')>=0){const rcFold=document.getElementById('rcFold');if(rcFold){rcFold.classList.add('open');const rcHead=rcFold.querySelector('.foldHead');if(rcHead){rcHead.removeAttribute('onclick');rcHead.setAttribute('aria-expanded','true');}}}initCanvasDpr();initLanguage();initMute();initTheme();if(document.body.classList.contains('embedded')&&document.body.classList.contains('settings')){initEmbedTuneFrames();initEmbedHeightReporter();}refreshStatus();refreshDevMode();refreshWifiSta();setInterval(refreshStatus,5000);setInterval(refreshWifiSta,5000);setInterval(initMute,5000);setInterval(refreshDevMode,5000);setInterval(pollLog,1000);connectDataSocket();setTimeout(()=>{if(!dataWsConnected)pollData()},1200);updateTubMeta();draw();requestAnimationFrame(renderLoop);refreshJoystickCalStatus();restoreCmdTarget();
