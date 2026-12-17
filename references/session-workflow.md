# Quantum 核心建场与路由流程（DiGiCo Quantum 225 教程 1、3 集）

来源：
- 第 1 集《DiGiCo Quantum 调音台完整搭建流程教程》：https://www.douyin.com/video/7709590444807703834
- 第 3 集《Digico 调音台信号路由教程》：https://www.douyin.com/video/7718377031699795238

说明：视频演示机型为 Quantum 225，菜单名称与操作逻辑同 Quantum7 离线软件；物理按键、屏幕层级和坐标以本机 Quantum7 实际界面为准。本文件只整理 6 个核心主题：**重建会话模板、输入/输出通道名称更改、通道路由、端口配置、输入配线、输出配线**。

## 1. 重建会话模板（Session Structure）

1. 主屏幕 `Files → Session Structure`。
2. 输入 Session Name（视频示例 `Template 2026`），确认采样率（视频用 48 kHz）。
3. 按实际通道表设置数量；视频示例值仅作参考：
   - Input channels：64
   - Aux busses：10 Mono + 6 Stereo
   - Group busses：2 Mono + 8 Stereo
   - Matrix inputs / outputs：12 / 12
   - Control groups：12
   - **实际演出必须按通道单/母线表来，不要照抄视频数字。**
4. 可用屏幕右下角 Touch and Turn 编码器改数值。
5. 点击 `Restructure` 应用结构，保存时使用同一名称。
6. **重建前关键警告**：确认未启用 `Rebuild Banks Horizontally`（视频说明里也写作 `Rebuild Bank Horizontally`），否则重新调整结构时可能打乱已自定义的 Fader 布局/电平。

## 2. 输入/输出通道名称更改

1. 打开 `Channel List`，改名前先点左下角 `Edit`，否则名称不可编辑。
2. **输入通道**：在 `Input Channels` 的 `channel name` 列修改名称。
3. **输出通道**：继续修改 `Aux Outputs`、`Group Outputs`、`Matrix Outputs` 的名称。
   - 名称后缀带 `S` 表示 Stereo；例如 A1 带 `S` 是立体声母线。
   - Matrix 示例：M1 `Main Left`、M2 `Main Right`，其余用于 Fill、Sub、Record Left/Right 等。
   - Group 示例：`Bass`、`Fx`、`Drums`、`Guitars`、`Inst 1–4`、`Vocal`、`Master`。
   - Aux 示例：`Fx1`–`Fx3`、`IEM 1`–`IEM 6` 等。
4. 通道名在 `Channel List` 中改；`Audio I/O` 里的 Port Name / Socket Name 是**端口名**，不是通道名，两者不要混淆。

## 3. 通道路由

### 输入通道

1. 新建模板后，视频里所有输入通道默认都路由到立体声编组 `Drums`。
2. 目标是让所有输入至少先送到 `Master`，这样后面检查系统时能确认信号已到主控。
3. 在右侧推子区点通道底部的 Group/输出状态，打开该通道输出路由窗口，把 `Drums` 改为 `Master`。
4. **不要保留 `Drums` 再叠加 `Master`**：同一信号重复送到多个组容易造成相位/叠加问题，应先取消 `Drums`，再选 `Master`。
5. 快捷键批量处理：按住 `Option/All`，所有屏幕会变蓝，此时对一个通道的操作会同时应用到当前推子组的所有通道（视频为 12 路）。取消 `Drums` 再选 `Master`，12 路会一起改好。
6. 其他两个推子组同样处理；最后 4 路放进 `Vocal` 编组，因为它们本来就要进人声组。

### 输出通道总原则

- 视频模板采用：**Group → Master → Matrix → 物理输出**。
- `Master` 本身不直接送到固定物理输出，而是通过 Matrix 分配给各矩阵输出；具体补线步骤见第 6 节。

## 4. 端口配置（Audio I/O）

1. `Setup → Audio I/O`。
2. 左侧端口列表包括 Local I/O（调音台背面接口）、Rack 1/2、Waves 卡、MADI、Dante 等。
3. 顶部状态区可核对 CPU、Computer、Engine、Local I/O、Surface 是否显示 `OK`；已连接卡件也应显示 `OK`，未上电/未连接设备可能显示红色错误。
4. **最快配置方法**：点 `Conform All Ports`，自动识别当前已连接设备并完成端口配置，视频中约需 1–2 分钟。
5. 需要时点 `Add Port`，可添加调音台背面的 UB MADI / USB 等端口。
6. 可自定义端口编号与名称；不论 Dante 还是 MADI 都按系统需要改。视频先给 Dante 输出命名：如 `Right`（右主输出）、`Left`（左主输出）、录音输出等，方便后面在矩阵输出配线时直接按名称找到目标，不用记 Dante 编号。

## 5. 输入配线

1. 回到第一层推子，进入 Channel 1。
2. 输入选择界面有 `Main Input` 和 `Alternate Input`；视频中这些通道都使用 `Main Input`。
3. 进入 Dante（或 MADI）卡，选择对应的输入端口。例如 Channel 1 选 `Dante In 1`，对应 Dante 舞台接口箱输入 1。
4. 配好后通道会显示信号来源槽位和端口名（如来自 5 号槽，名称 `Mic 1`），增益旋钮会变成粉色；可回 `Audio I/O` 确认从接口到通道的配线已完整打通。
5. 批量配线：在 `Assign` 界面使用 `Ripple` / `Assign` 连续处理多路通道（视频示例批量设置约 30 路），避免逐路点。
6. 编号不同的人声通道（视频为 Channel 33、34、35、36）单独处理；无线人声通常接在 Dante 49–52，同样用 Ripple 批量配。
7. 配完后若输入源不是所需端口，检查通道是否仍停留在 `Alternate Input` 或配到了别的 Dante 编号。

## 6. 输出配线

1. 输出配线原则：**先把 Group 配到 Matrix，再把 Matrix Output 配到物理输出**。
2. 进入 `Groups`，给每个编组指定输出。视频最佳实践是把各 Group 送到 `Master`。
3. 选 `Matrix Input 1`，从 `Internal > Groups`（或对应内部组）选择主输出信号；`Matrix Input 2` 同样从 `Internal > Groups` 取信号。
4. 成对矩阵输入的电平会一起移动；用 Touch/Turn 编码器推到 `unity`，即 0 dB。
5. 设完矩阵后必须按 `Clear` 取消选择，再继续调整其他矩阵输出。
6. 回到 `Assign` 界面，选择 `Matrix Output 1` 和 `2`：
   - 先选 `Left`，进入 `Output`，选择 Dante；视频对应 `Dante 57–64`，把 `Left` 配到名为 `Left` 的 Dante 输出；
   - 用右箭头切到 `Right`，同样选择 `Dante 57–64`，配到 `Right`；
   - 其余矩阵输出依此类推（如 Main、Fill、Sub、Record Left/Right）。
7. 可用 `Ripple Assign` 加快批量配线；Gang 状态下的左右声道可联动。

## 7. 保存前核对

- Session Structure 的通道/母线数量与通道表一致，重建前未启用 `Rebuild Banks Horizontally`。
- Channel List 中输入、Aux、Group、Matrix 名称已完成；带 `S` 的立体声母线正确。
- 所有输入通道已按要求改到 `Master` / 对应编组，没有保留错误的 `Drums` 叠路由。
- Audio I/O 的 `Conform All Ports` 状态正常，端口名与 Socket 名符合系统。
- 输入配线：通道显示正确来源槽位与端口名（如 `Mic 1`），无线人声等异号通道已单独处理。
- 输出配线：Group → Master → Matrix → Dante 物理输出链路完整，矩阵电平为 0 dB。
- 保存并重载会话，确认名称、路由和配线仍在；必要时用 `scripts/verify_ses_strings.py` 核对 `.ses` 字符串。