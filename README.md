# Wisp · 小米手环 9 Pro

一只住在手环里的像素小猫。亮屏时，Wisp 会呼吸、眨眼，轮廓上的小像素轻轻飘起；打开息屏显示后，它在原来的位置趴下睡觉。亮屏与息屏在同一个表盘文件里。

![Wisp 的亮屏与息屏：左边是有粒子的原亮屏，右边是原比例的小猫睡姿](Wisp_AOD_Preview.png)

[看亮屏、息屏和唤醒的切换动图](Wisp_AOD_Transition.gif) · [看配套字体和图标预览](Wisp_Theme_Preview.png) · [兼容性与验收说明](COMPATIBILITY.md)

## 下载与使用

| 想要什么 | 下载 | 说明 |
| --- | --- | --- |
| 完整动态表盘 | [Wisp_9Pro_AOD.face](Wisp_9Pro_AOD.face) | 亮屏和息屏合在这一份。GitHub 文件页使用 **Download raw file** 下载原始文件。 |
| Wisp 像素字体 | [Wisp_Font.zip](Wisp_Font.zip) · [单独 TTF](Wisp_Pixel_SC.ttf) | ZIP 内有 Wisp Pixel SC 字体、完整授权和作者归属。 |
| 系统图标配套素材 | [Wisp_Icons.zip](Wisp_Icons.zip) | 77 张透明 PNG，按桌面、控制中心、设置、系统应用分类。保留文件原名，不要改名或留下系统自动追加的括号编号。 |

**只想用小猫表盘？只下载第一项。** 以小米手环 **9 Pro（336 × 480）** 为目标。使用你已有且确认为这台手环适配的表盘导入入口选取原始 .face；表盘选中后，在手环的 **设置 → 显示与亮度 → 息屏显示** 开启息屏。要保留此前能正常使用的表盘，方便对比或切换。表盘不需要 Chaos。

- **亮屏**：暖白像素时分和小号秒数，日期、电量，原版小猫呼吸、眨眼和离散像素粒子。
- **息屏**：同布局、同尺度趴睡小猫，低亮时分、日期、电量；不显示秒数，不播放呼吸或粒子。
- **主题**：与表盘使用相同的暖灰和灰紫。字体与图标是素材，不是固件、APK 或可安装的系统主题。手机端预览和离线文件核对不等于真机兼容。

## 版本边界

- **表盘与系统主题是两条独立路线。** 在 9 Pro 固件 **3.1.190** 上，已知原 Wisp 亮屏版可以选用；本项目的亮屏＋息屏包通过离线回读。新版的息屏亮度、字段实际刷新和自动切换仍需在手环上核对，不把合成动图当真机录屏。
- **Chaos 主题素材**：对应的 9 Pro 工具界面列出 **3.1.187 / 手环端 Chaos v2.7**。没有确认对 **3.1.190** 的系统字体和图标适配；现有设备已遇到版本不适配提示。不要把表盘能用当成可以换系统主题，也不要为主题强行安装或降级。

## 文件核对与授权

[SHA256SUMS.txt](SHA256SUMS.txt) 记录本项目的交付文件。Linux/macOS 或 WSL 可运行 sha256sum -c SHA256SUMS.txt（macOS 可用 shasum -a 256 -c SHA256SUMS.txt）。进一步的本地检查：python3 verify_release.py。

Wisp Pixel SC 的中文字形源自 [Z Labs RoundPix 12px SC，Build_20260813](https://github.com/Astro-2539/ZLabs-RoundPix-12px/releases/tag/Build_20260813)，Wisp 版替换了数字和常用标点。字体遵循 [SIL Open Font License 1.1](OFL.txt)。字体许可不延伸至表盘和原创图标。
