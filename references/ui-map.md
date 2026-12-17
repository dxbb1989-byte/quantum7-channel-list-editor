# Quantum7 离线版 UI 坐标速查

适用条件：Windows 主屏 100% DPI，`SD7Q Master screen` 窗口矩形为 `(380,100)–(1494,941)`（`1114×841`），截图相对坐标 0–1000。窗口或布局变化后须重新用桌面截图量取。

> 建场、Channel List 命名、Gang、Fader 排序、Graphic EQ Insert 等通用流程见 `session-workflow.md`；该文件不含本机固定坐标。

## 菜单与表单

| 操作 | 相对坐标 |
|---|---|
| Files 菜单 | `[110,54]` |
| Setup 菜单 | `[884,54]` |
| Layout 菜单 | `[210,54]` |
| Files → Load Session | `[113,183]` |
| Files → Save As new file | `[113,213]` |
| Files → Save Session | `[113,239]` |
| Files → Session Notes | `[113,409]` |
| Files → Session Report | `[113,444]` |
| Setup → Audio I/O | `[891,93]` |
| Audio I/O CLOSE | `[967,127]` |

## Audio I/O 端口与 Socket

| 操作 | 相对坐标 / 说明 |
|---|---|
| 左侧端口列表 | `Local IO ≈ [127,158]`，`1:Rack 1 ≈ [127,231]`，`2:Rack 3 ≈ [127,257]` |
| Port Name 输入框 | 中心 `[398,189]` |
| Socket Name 输入框 | 中心 `[764,820]` |
| Card/Slot Type 下拉箭头 | `[521,816]` |
| 下拉里的 Line out | `[460,828]` |
| SD-Rack 网格列中心 | 输入 Mic 列 x ≈ 419/457/496/535/573/612/650；输出列 x ≈ 690（Line 1–8）、730（Line 9–16）、769（Line 17–24）、807（Line 25–32）、846（AES 1–8/后续卡）、885（Aviom） |
| SD-Rack 行中心 y | 253, 307, 361, 414, 468, 521, 575, 630（对应当前卡 1–8 路） |

说明：Rack 1 改为 32 路模拟输出时，选中 x≈807, y≈253（原第一张 AES 卡）→ 改 Card/Slot Type 为 Line out；操作即时生效，`Socket Name` 变为 `1:Line out 25`。

## 保存/加载弹窗

- Load Session 列表第一行文件中心约 `[273,226]`；Load 按钮约 `[886,742]`。
- `ConfirmForm`（Session not saved. Continue without saving?）相对 Yes ≈ `[365,720]`（窗口约 323×121）。
- Save 表单（若从空会话 Save As）：filename 字段约 `[232,189]`、Session Title 约 `[564,189]`、Save 约 `[879,750]`。

## 文件核验

```powershell
Get-Item 'C:\Projects\<name>.ses' | Select-Object Length,LastWriteTime
python scripts/verify_ses_strings.py 'C:\Projects\<name>.ses' 'IEM 1' 'PA Stage64' 'Mon'
```
