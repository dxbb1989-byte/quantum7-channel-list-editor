# Quantum 建场与路由参考（DiGiCo Quantum 225 教程第1集）

来源：厦门音频工程师-余老师《DiGiCo Quantum 调音台完整搭建流程教程》18:22。
原视频：https://www.douyin.com/video/7709590444807703834

说明：视频演示机型为 Quantum 225，菜单名称和操作逻辑与 Quantum7 离线软件同源；物理按键、屏幕层级和窗口坐标以本机 Quantum7 实际界面为准。本文件是流程要点，不是固定坐标表。

## 1. Session Structure（约 00:21–03:40）

1. 主屏幕 `Files → Session Structure`。
2. 输入 Session Name（视频示例 `Template 2026`），确认采样率（视频为 48 kHz）。
3. 按实际通道表配置数量；视频示例：
   - Input channels：64
   - Aux busses：10 Mono + 6 Stereo
   - Group busses：2 Mono + 8 Stereo
   - Matrix inputs / outputs：12 / 12
   - Control groups：12
4. 可用屏幕右下角 Touch and Turn 编码器调整数值。
5. 点击 `Restructure` 应用结构，保存会话时使用同一名称。
6. **这些数字只是视频演示值，实际演出必须按通道表/母线表设置，不能照抄。**

## 2. Channel List 命名（约 03:41–09:16）

- 打开 `Channel List`，修改名称前**先选中 `Edit` 按钮**，否则名称不可编辑。
- 列表分组：Input Channels、Aux Outputs、Group Outputs、Matrix Outputs、Control Groups、Talkback Input、Solo。
- **Matrix Outputs**：M1–M12。视频示例：M1 `Main Left`、M2 `Main Right`，其余用于 Fill、Sub 等。
- **名称后缀 `S` 表示 Stereo**；例如 Aux 名称带 `S` 是立体声母线。
- **Group 示例（2 Mono + 8 Stereo）**：G1 `Bass`、G2 `Fx`、G3a `Drums`、G4a `Guitars`、G5a `Inst 1`、G6a `Inst 2`、G7a `Inst 3`、G8a `Inst 4`、G9a `Vocal`、G10a `Master`。
- **Aux 示例**：A7–A9 为 `Fx1`–`Fx3`，A11a–A16a 为 `IEM 1`–`IEM 6` 等；具体名称和用途以母线表为准。

## 3. Matrix 立体声与 Gang（约 05:00–07:10）

- DiGiCo 的 Matrix 通道并非天然都是立体声；成对使用 Left/Right 时，用 **Gang** 组合成一对（类似 Link）。
- 操作：在推子区找到 `Gang`，点三角形按钮进入 Gang 模式。
- **关键**：要让两对不同的立体声处于不同 Gang 组，必须先按 `LCD Function` 分开，否则会把它们 Gang 到一起。
- 完成 Main、Record 等成对分组后，检查颜色/状态，确认它们是彼此独立的 Gang 对。

## 4. 排序与重建（约 09:17–11:42）

- 在 `Channel List` 中选中条目，用右侧 `Move Up` / `Move Down` 调整顺序。
- 视频的常见排法：把 `Drums` 移到最上面，`Effects` 移到最下面，便于现场推子布局。
- **重要警告**：重建/应用布局前，确认**未启用 `Rebuild Banks Horizontally`**（视频说明中也写作 `Rebuild Bank Horizontally`）。否则重新调整结构时可能打乱已自定义的 Fader 布局/电平。
- 不同 Quantum7 版本若没有这个勾选项，以本机 `Session Structure`/`Restructure` 窗口为准，重建前先确认不会重排已有 Fader Banks。

## 5. Graphic EQ 插入与 Ripple（约 11:43–18:00）

1. 回到 `Master` 组界面，点击较小的 Graphic EQ，使其在下方展开。
2. 按默认布局进入左屏第二层，点击 `Insert A` 区域（或双击）打开插入选择。
3. 选择需要的 GEQ；未配接时显示 `None`。
4. **只选择 GEQ 还不够**：必须点击 Insert 的 `On` 按钮使其亮红灯，信号路径才真正接通；无红灯等于旁路。
5. 批量处理：在 `Channel List` 中使用 `Ripple` 功能，设置数量（视频设为 5）后应用到多个通道。
6. **Ripple 不会自动打开 On**：批量复制完仍需逐通道确认 On 红灯亮起。

## 6. 完成后核对

- Channel List 中输入/输出名称与通道表一致。
- Matrix 立体声对的 Gang 分组正确，不同对没有被并到同一 Gang。
- Fader Banks 顺序符合演出习惯，且未误开 `Rebuild Banks Horizontally`。
- GEQ Insert 槽位正确，所有需要工作的 Insert 均亮红灯。
- 保存并重载会话，确认名称、路由和布局仍在。
