# Wisp · 夜窗 | 小米手环 9 Pro

一只住在窗边的像素小猫。亮屏时，它在纯黑底上呼吸、眨眼，像素粒子从轮廓飘起；息屏后，它趴回原来的托板，头上挂着几个像素 Zzz。创作者：**SST_WRTG**。

![Wisp · 夜窗：纯黑亮屏与静态睡猫息屏对照](Wisp_AOD_Preview.png)

[看新版 80 ms 动图](Wisp_Night_Window_80ms.png) · [兼容性与验收说明](COMPATIBILITY.md)

## 下载与安装

**仅适配小米手环 9 Pro（336 × 480）。** 本项目免费开源，不需要刷机或 Chaos。

| 下载 | 说明 |
| --- | --- |
| **[夜窗正式表盘 · 手动导入](https://github.com/SSTWRTG/Wisp-9Pro/raw/refs/heads/main/Wisp_9Pro_Night_Window.face)** | 直接在 AstroBox 导入原始 `.face` 文件；亮屏与息屏合在一份。 |
| [可编辑源码 ZIP](Wisp_9Pro_Night_Window_Source.zip) | 120 张像素帧、亮屏与息屏布局、原生数据绑定、构建及复核说明。 |
| [AstroBox 创作者工具上传包](downloads/Wisp_9Pro_Night_Window.face) | 供 AstroBox 平台分发使用，保留平台生成的资源 ID。 |
| [兼容性与验收说明](COMPATIBILITY.md) | 实测范围、固件和天气限制。 |

手动导入包与创作者工具上传包的表盘内容一致，但包头及内部 ID 不同。选择一种安装方式即可，不必同时安装两份。创作者工具已上传资源文件，不代表商店审核已通过。

- **亮屏**：120 帧 × 80 ms，一轮 9.6 秒。日期、星期星星、步数爪印和月相电量齐全。
- **窗景**：05:00–06:30 日出，06:30–17:00 白天，17:00–19:00 日落，其余是星夜。时段使用手环本地时间，与 12/24 小时制独立；两种制式均经过用户真机试用。天气取自手环同步数据。
- **息屏**：开启手环息屏显示即可看到静态睡猫，保留时分、日期、星期、步数和电量，不显示秒数或天气。

## 表盘模块

| 模块 | 功能 |
| --- | --- |
| 时间与日历 | 亮屏显示时、分、秒和月日；星期用一排像素星标出。时间显示跟随手环的 12／24 小时设置。 |
| 小猫与粒子 | 纯黑底上的亮屏小猫以每帧 80 ms 呼吸、眨眼并带像素粒子；120 帧循环一轮。 |
| 四时小窗 | 05:00 日出、06:30 白天、17:00 日落、19:00 星夜。使用独立的全天小时读数，不受时钟显示制式影响。 |
| 天气叠层 | 在窗景上叠加阴天、雨或雪，依赖手环同步的天气。没有可用天气时不额外叠加。 |
| 电量与步数 | 月相图标配实际电量百分比；一排像素爪印表示每日步数目标进度。 |
| 息屏显示 | 静态睡猫、托板和像素 Zzz；保留时分、日期、星期、步数和电量，不播放动画或显示天气。 |
| 选盘缩略图 | 手环选表盘时的内置静态预览，与仓库示例统一为 05 月 20 日 13:14、电量 20%；不是固定显示值。 |

## 文件与源码

| 文件 | 用途 |
| --- | --- |
| `Wisp_9Pro_Night_Window.face` | 给 AstroBox 导入的正式文件，包含亮屏、息屏和选盘缩略图。 |
| `Wisp_AOD_Preview.png`、`Wisp_Night_Window_80ms.png` | 分别是亮屏／息屏静态对照和亮屏动图。 |
| `Wisp_9Pro_Night_Window_Source.zip` | 可编辑工程。`trial/bright/` 存亮屏图层与动画，`trial/aod/` 存息屏图层，`trial/wfDef.json` 定义布局与数据来源，`pack.mts` 构建并回读核对。 |
| `Wisp_Font.zip`、`Wisp_Pixel_SC.ttf` | 可单独使用的配套字体；表盘自身数字已内置，不必另外安装。 |
| `Wisp_Icons.zip` | 77 枚配套图标，不属于表盘安装包。 |
| `COMPATIBILITY.md`、`SHA256SUMS.txt` | 分别记录实测范围和发布文件校验值。 |

## 配套素材（可选）

配套字体与图标独立于表盘安装包；只安装表盘不需要它们。

[字体压缩包](Wisp_Font.zip) · [单独 TTF](Wisp_Pixel_SC.ttf) · [77 枚图标](Wisp_Icons.zip) · [配套预览](Wisp_Theme_Preview.png)

### 字体样张

![Wisp Night Window Pixel SC 的数字、爱心爪印冒号与中英文字样](Wisp_Font_Preview.png)

配套 TTF **Wisp Night Window Pixel SC** 沿用 [Z Labs RoundPix 12px SC](https://github.com/Astro-2539/ZLabs-RoundPix-12px) 的中文字库，数字 0–9 和爱心＋爪印冒号与夜窗亮屏字形一致。小号 0 可在支持 OpenType 样式集 01 的软件中启用。[下载 TTF](Wisp_Pixel_SC.ttf) · [字体授权](OFL.txt) · [原作者、原字库与修改详情](FONT-ATTRIBUTION.md)。

### 77 枚配套图标

点开分类看全图，或[下载原始 PNG 及槽位对照表](Wisp_Icons.zip)。

<details open>
<summary>桌面 · 25 枚</summary>

![Wisp 桌面图标预览](Wisp_Icons_Desktop.png)

</details>
<details>
<summary>控制中心 · 10 枚</summary>

![Wisp 控制中心图标预览](Wisp_Icons_Controls.png)

</details>
<details>
<summary>设置 · 14 枚</summary>

![Wisp 设置图标预览](Wisp_Icons_Settings.png)

</details>
<details>
<summary>系统应用 · 28 枚</summary>

![Wisp 系统应用图标预览](Wisp_Icons_System.png)

</details>

## 仓库结构与历史版本

- `manifest_v2.json`、`downloads/`、`media/`：AstroBox 创作者工具管理的发布文件，请勿随意移动或改名。
- 根目录：保留既有直接下载路径、可编辑源码、授权文件和预览。

<details>
<summary>历史版本：S1</summary>

[旧 S1 表盘](Wisp_9Pro_AOD.face) · [S1 源码](Wisp_Watchface_Source.zip) · [旧版过渡动图](Wisp_AOD_Transition.gif)

历史版本仅用于查阅或回退，首次安装建议选择上方夜窗正式版。

</details>

## 文件核验与授权

[SHA256SUMS.txt](SHA256SUMS.txt) 记录发布文件。仓库内可运行 sha256sum -c SHA256SUMS.txt。有关实测边界，见 [兼容性说明](COMPATIBILITY.md)。

Wisp Pixel SC 的中文字形源自 [Z Labs RoundPix 12px SC，Build_20260813](https://github.com/Astro-2539/ZLabs-RoundPix-12px/releases/tag/Build_20260813)，Wisp 版替换了数字和常用标点。字体遵循 [SIL Open Font License 1.1](OFL.txt)。字体许可不延伸至表盘和原创图标。

- **代码及原创说明文档**：[MIT](LICENSE)。
- **原创表盘美术、图标和预览**：[CC BY 4.0](LICENSE-ASSETS.md)，可在注明署名与来源的前提下分享、改作和商用。
- **Wisp Pixel SC 字体软件**：[SIL OFL 1.1](OFL.txt)，保留原字库作者与许可。
