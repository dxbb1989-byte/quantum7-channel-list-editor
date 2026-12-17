---
name: quantum7-channel-list-editor
description: "操作本机 Windows 的 Quantum 7 离线软件（SD7Q.exe）按 Excel/PDF 通道表创建或编辑演出工程。当用户提供通道表/通道单并要求用 Quantum7（Quantum 7）离线软件录入输入通道名、主输入路由，或配置 Audio I/O 的机柜端口与输出 Socket 名称时使用；也用于重建会话模板（Session Structure）、修改输入/输出通道名称、设置通道路由、配置端口、完成输入配线和输出配线，以及保存、重载核对并把 .ses 工程交付到项目目录。"
---

# Quantum7 通道表编辑

在 Windows 上用 `omni_device_use`（gcu）操作本机 `SD7Q.exe`，把通道表写入 Quantum 7 离线工程并交付 `.ses` 文件。

## 前置

- 先用 Read 完整阅读 `computer-operator/SKILL.md`，通过 `omni_device_use` 的 `gcu` 操作 GUI。
- 确认软件路径（常见 `C:\Quantum7\SD7Q.exe`）与会话库目录（常见 `C:\Projects`，软件 Load/Save 只浏览该目录）。
- PDF 用 PyMuPDF（`fitz`）解析；Excel 用 openpyxl/pandas。保留原文大小写、空格、斜杠与笔误；空单元格不要自造名称。
- 先看用户当前打开的会话文件名。**不要覆盖用户正在打开的原会话**；用 `Files → Save As new file` 另存为新的 `.ses`。

## 工作流

### 1. 解析通道表

- **Excel**：读取 `Description` 列写通道名；最右 `CH` 列决定主输入路由（如 Ch4 → `1:Mic 13`；`CH == 通道号` 的可保持默认）。
- **PDF**：用 `page.get_text('words')` 取文字，用 `page.get_drawings()` 的填充矩形判断合并单元格（双 CH 合并名称、单 CH 独立名称）；160dpi 渲染页面并裁剪表格仔细核对。输出表常只有 `CH / Name / Device` 三列，没有母线来源。
- 提前列出精确的行映射：`CH → Name`，空行标注 skip。

### 2. 准备软件窗口

- 用 PowerShell 找 PID：`Get-Process SD7Q`；用 `gcu.listWindows('<pid>')` 找 `SD7Q Master screen`，再 `gcu.getApp('C:\\Quantum7\\SD7Q.exe', {windowId})`。
- 若截图尺寸异常（常见于副屏 150% DPI）：把 `SD7Q Channel Surface 1/2`、`Master Faders`、`Overview` 最小化，只留 Master；用 Win32 `SetWindowPos` 把 Master 放回主屏并固定为 `1114×841`，例如 `(380,100,1114,841)`，`GetWindowRect` 核对。
- 坐标输入必须基于当前 `getState({screenshot:true})`。若窗口/布局变了，不要盲用固定坐标，先用桌面截图核对该窗口实际位置。

### 3. 编辑输入通道

- `Layout → Channel List`；输入行的 `channel name` 列编辑名称，`main input` 列编辑主输入路由。
- 单击名称单元格会打开 KeyPad（AX 中会出现 `KeyPadForm` + `edit`）；在 `edit` 中 `ctrl+a` → `typeText(名称)` → `Return` 提交 → `Escape` 关闭。每次操作后等 300–500ms。
- 行号定位：顶部对齐时通道 n 的 y ≈ `168 + 26*(n-1)` 像素（再换算成窗口相对 0–1000 坐标）；滚动后必须重新看截图找首行。
- 56 路名称分批录入，例如每批 8–12 路后看一次截图；每批都要核对通道号，避免丢步后错位。
- 表格为空的通道保持默认名（如 `Ch 51`）与默认路由。
- 可同时设置 Session 标题（Save 表单里的 Session Title 字段），保存后用 `Files → Session Report` 或 Rack 网格核对。

### 4. 配置输出（Audio I/O → Socket Name）

- `Setup → Audio I/O`，左列是 `Local IO` / `1:Rack 1` / `2:Rack 3` / `3:MADI` / `4:MADI` 等端口。
- **改端口名**：点击 `Port Name` 输入框中心（1114×841 布局下约 `[398,189]`；不要点 y≈178 的边框），`ctrl+a` → `typeText(新名)` → `Return`。核对左列端口名变化（列表列宽可能截断显示，但完整字符串会保存）。
- **改输出 Socket 名**：
  1. 左列选中端口，再点目标输出 socket。默认 SD-Rack 的 7 个输出列按 `Line out 1–8 / 9–16 / 17–24 / 25–32`、`AES out`、`Aviom` 等 8 路一组连续编号；网格名会截断显示，但选中后 `Socket Name` 会显示全名。
  2. 选中后点右下 **Socket Name** 字段中心（1114×841 下约 `[764,820]`），`ctrl+a` → `typeText(名称)` → `Return`。
  3. 再点下一个 socket 会提交并切换选中；遇到整批循环停滞时（界面有延迟/超时），重新看截图，从第一个未改对的 socket 继续。每格最多 2–3 个改名，不要一次循环几十次。
- **增加模拟输出**：默认 SD-Rack 是 3 张 `Line out` 卡（24 路）+ 2 张 `AES out`（16）+ 2 张 `Aviom`（16）。若表要求 32 路模拟输出，可选中第一张 AES 卡的任一 socket（col x≈807, row1 y≈253），点 `Card/Slot Type` 下拉（约 `[521,816]`）选 `Line out`（约 `[460,828]`）；原 AES 槽会变成 `Line 1–32` 的第 4 张卡（`Line out 25–32`）。
- 空行保持默认 socket 名；输出表的 `Device` 列是外设去向（如 PSM1000、AVIOM 360、K1/K2/Kara/KS28 等），不是输出通道名，不要并入 Socket Name。原文拼写（如 `TO MOINTIR`）照实记录并在回复说明。
- 需要时另一台机柜如 `2:Rack 3` 可改名为 `PA Stage64`，用其 `Line out 1–16` 命名 16 路输出。

### 5. 保存、重载验证、交付

- 关闭 Audio I/O（CLOSE 约 `[967,127]`）→ `Files → Save Session`（约 `[113,239]`）。不要只看界面 `Status:` 星号；用 PowerShell 看 `.ses` 的 `LastWriteTime` 是否更新。
- **重载验证**：`Files → Load Session`（约 `[113,183]`）→ 点列表里目标文件行 → `Load`（约 `[886,742]`）。若当前有改动会出现独立的 `ConfirmForm` 窗口（`gcu.listWindows(pid)` 可看到），绑定该 windowId 后点 `Yes`（约相对 `[365,720]`）。重载后打开 `Setup → Audio I/O` 检查端口与输出名；再检查输入通道名仍在。
- 可用 `scripts/verify_ses_strings.py` 对保存后的 `.ses` 做字符串存在性核验（UTF-8 编码可搜到中文/英文名）。
- 把最终 `.ses` 用 `Copy-Item -Force` 复制到当前项目目录并按项目习惯命名（如 `日期场馆通道单_Quantum7.ses`），再用 `present_files` 交付；最终回复只说明改了什么、哪些保持默认、Device 列/笔误如何处理，不要同时给 Markdown 链接或本地路径。

### 6. 核心建场与路由流程（视频学习补充）

以下流程来自 DiGiCo Quantum 225 教程第 1、3 集（菜单逻辑与 Quantum7 同源），详细步骤与时间点见 `references/session-workflow.md`。Quantum7 上仍以当前窗口截图和 `references/ui-map.md` 的实测坐标为准。只保留以下核心重点：

- **重建会话模板**：`Files → Session Structure` 设置名称、采样率与通道/母线数量（视频示例：输入 64、Aux 10 Mono + 6 Stereo、Group 2 Mono + 8 Stereo、Matrix 12 进/12 出、Control Groups 12；必须按实际通道表调整）→ `Restructure` → 用同一名称保存。重建前确认未启用 `Rebuild Banks Horizontally`。
- **输入/输出通道名称更改**：`Channel List` 先点 `Edit`，再改 Input Channels 及 Aux/Group/Matrix Outputs 的名称；名称带 `S` 表示 Stereo。通道名与 Audio I/O 的端口名是两层命名，不要混用。
- **通道路由**：新模板输入默认送到 `Drums`；按住 `Option/All` 进入多通道编辑（屏幕变蓝），取消 `Drums` 再选 `Master`，不要保留 `Drums` 叠路由以免重复/相位问题；其余推子组同样处理。输出侧遵循 `Group → Master → Matrix → 物理输出`，矩阵输入选 `Internal > Groups` 并推到 unity/0 dB，设完按 `Clear`。
- **端口配置**：`Setup → Audio I/O`，点 `Conform All Ports` 自动识别已连接设备并配置，必要时用 `Add Port`；可修改端口/Socket 名称（如 Dante 的 Left、Right、录音输出），方便矩阵输出配线时辨认。
- **输入配线**：通道输入选 `Main Input`（不是 `Alternate Input`），进入对应 Dante/MADI 卡选择输入端口；配好后通道显示来源槽位与端口名（如 `Mic 1`），增益旋钮变粉色。批量通道用 Assign/Ripple 连续处理，编号不同的无线人声单独配（如 Dante 49–52）。
- **输出配线**：先在 `Groups` 把编组送到 `Master`，再把 `Matrix Input 1/2` 从 `Internal > Groups` 取信号推到 0 dB；回到 Assign 选 `Matrix Output`，把 Left/Right 分别配到物理输出（视频为 Dante 57–64），其余矩阵依此类推；可用 Ripple Assign 加速。

## 常见坑

- `Channel List` 改名称前必须先点 `Edit`；未进入编辑模式时名称不可改。
- 新模板输入常默认路由到 `Drums`；批量改 `Master` 时先取消 `Drums` 再选 `Master`，不要叠加造成重复路由/相位问题。
- 输出配线顺序不能反：`Group → Master → Matrix → 物理输出`；矩阵电平设到 unity/0 dB 后按 `Clear` 再调其他输出。
- 端口名（Audio I/O 的 Port/Socket Name）和通道名（Channel List）是两层命名，不要混用。
- 重建结构前确认 `Rebuild Banks Horizontally` 未启用，避免自定义 Fader 布局被打乱。
- 视频演示的是 Quantum 225；菜单名称和逻辑可参考，物理按键/屏幕层级与窗口坐标必须按本机 Quantum7 重新确认。
- 大表单的 AX 是成堆重复 `SocketOutChannelForm` / `SocketInChannelForm`，不要用 AX 元素序号操作网格；用截图坐标。
- `Session Structure` 弹窗的 Cancel 在 `1114×841` 窗口下约 `[704,812]`，不是 y≈860；类按钮位置应先用桌面截图裁剪核对。
- 模态确认框（`ConfirmForm`）是独立顶层窗口，主窗口此时 disabled；必须重新 `listWindows` 并绑定该窗口再点击。
- 不要在未聚焦 `Socket Name` 时 `ctrl+a/typeText`：会触发主界面快捷键并修改其他内容；若误改且尚未保存，重新 `Load Session` 丢弃未保存修改即可。
- 数值坐标表见 `references/ui-map.md`；仅当窗口为 `(380,100)`、`1114×841`、同版本布局时直接使用，否则重新量取。
