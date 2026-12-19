# Wisp · 夜窗 | 小米手环 9 Pro

一只住在窗边的像素小猫。亮屏时，它在纯黑底上呼吸、眨眼，像素粒子从轮廓飘起；息屏后，它趴回原来的托板，头上挂着几个像素 Zzz。创作者：**SST_WRTG**。

![Wisp · 夜窗：纯黑亮屏与静态睡猫息屏对照](Wisp_AOD_Preview.png)

[看新版 80 ms 动图](Wisp_Night_Window_80ms.png) · [兼容性与验收说明](COMPATIBILITY.md)

## 下载

- **[夜窗正式版 .face](https://github.com/SSTWRTG/Wisp-9Pro/raw/refs/heads/main/Wisp_9Pro_Night_Window.face)**：亮屏与息屏合在一份。AstroBox 中显示 **Wisp Night Window**。
- [可编辑源文件](Wisp_9Pro_Night_Window_Source.zip)：120 张像素帧、亮屏与息屏布局、原生数据绑定、构建与复核说明。
- [夜窗配套字体](Wisp_Font.zip) · [单独 TTF](Wisp_Pixel_SC.ttf) · [77 枚图标](Wisp_Icons.zip) · [配套预览](Wisp_Theme_Preview.png)。
- [旧 S1 表盘](Wisp_9Pro_AOD.face) 与 [S1 源码](Wisp_Watchface_Source.zip) 保留在仓库。

面向 **小米手环 9 Pro（336 × 480）**。用 AstroBox 导入原始 .face，在手环选择它并开启息屏显示即可查看睡猫。不需要 Chaos，不涉及刷机或系统文件。

- **亮屏**：120 帧 × 80 ms，一轮 9.6 秒。日期、星期星星、步数爪印和月相电量齐全。
- **窗景**：05:00–06:30 日出，06:30–17:00 白天，17:00–19:00 日落，其余是星夜。时段使用手环本地时间，与 12/24 小时显示制式独立；两种制式均已通过用户真机试用。天气读手环同步的数据。
- **息屏**：保留时分、日期、星期、步数和电量。睡猫、托板和像素 Zzz 保持静态，不显示秒数或天气。

## 字体样张

![Wisp Night Window Pixel SC 的数字、爱心爪印冒号与中英文字样](Wisp_Font_Preview.png)

配套 TTF **Wisp Night Window Pixel SC** 沿用 [Z Labs RoundPix 12px SC](https://github.com/Astro-2539/ZLabs-RoundPix-12px) 的中文字库，数字 0–9 和爱心＋爪印冒号与夜窗亮屏字形一致。小号 0 可在支持 OpenType 样式集 01 的软件中启用。[下载 TTF](Wisp_Pixel_SC.ttf) · [字体授权](OFL.txt) · [原作者、原字库与修改详情](FONT-ATTRIBUTION.md)。

## 77 枚配套图标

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

## 文件核验与授权

[SHA256SUMS.txt](SHA256SUMS.txt) 记录发布文件。仓库内可运行 sha256sum -c SHA256SUMS.txt。有关实测边界，见 [兼容性说明](COMPATIBILITY.md)。

Wisp Pixel SC 的中文字形源自 [Z Labs RoundPix 12px SC，Build_20260813](https://github.com/Astro-2539/ZLabs-RoundPix-12px/releases/tag/Build_20260813)，Wisp 版替换了数字和常用标点。字体遵循 [SIL Open Font License 1.1](OFL.txt)。字体许可不延伸至表盘和原创图标。

- **代码及原创说明文档**：[MIT](LICENSE)。
- **原创表盘美术、图标和预览**：[CC BY 4.0](LICENSE-ASSETS.md)，可在注明署名与来源的前提下分享、改作和商用。
- **Wisp Pixel SC 字体软件**：[SIL OFL 1.1](OFL.txt)，保留原字库作者与许可。
