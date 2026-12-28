# 墨页 · 书房　Moye for SimpleUI

**[下载预设 / Download ZIP](https://raw.githubusercontent.com/louieshadow1/moye-community/v0.2.0-preview/dist/Moye-Home-Preset-v0.2.0-preview-MITNC-1.0.zip)**　·　[v0.2.0-preview](https://github.com/louieshadow1/moye-community/releases/tag/v0.2.0-preview)　·　[安装与还原](GUIDE.md#中文)　·　[English guide](GUIDE.md#english)　·　[反馈 / Feedback](https://github.com/louieshadow1/moye-community/issues/new?template=feedback.md)

![墨页 · 书房，主页上方显示在读书籍和进度，下方一排四本新书 / Moye home screen with reading progress above four new book covers](docs/images/moye-social.png)

*布局示意，书目与进度均为虚构。 / Design preview with sample books and progress.*

**上次读到哪儿了？** 关书回到首页，封面旁就是阅读进度。想换本书读，下面一排留给最近加入的四本新书。

如果你在 Kindle 上使用 KOReader 和原版 SimpleUI，导入[一个 Lua 文件](moye_sui_hs.lua)就能试用这套主页布局，无需替换插件。

Moye is a single-file home screen preset for Kindle readers using KOReader with stock SimpleUI. Close a book to return Home. See your current read and progress at the top, with four slots for new arrivals below.

## 试用与还原 · Try it safely

1. **先另存当前布局。** 确认已启用 CoverBrowser 和原版 SimpleUI。应用预设可能清除旧壁纸设置。
2. [下载预设包](https://raw.githubusercontent.com/louieshadow1/moye-community/v0.2.0-preview/dist/Moye-Home-Preset-v0.2.0-preview-MITNC-1.0.zip)并核对下方的 SHA-256。解压后用文本编辑器查看 `moye_sui_hs.lua`。KOReader 会执行 Lua 文件，只导入可信的副本。
3. 退出 KOReader。保留文件名，只复制这一个文件到 KOReader 目录下的 `settings/simpleui/sui_presets/sui_presets_import/`。
4. 安全弹出设备，重启 KOReader。在「主页预设」中选择「导入预设」，再选中刚导入的「墨页 · 书房」应用。要撤回，重新应用先前保存的布局。

**Save your layout first.** Enable CoverBrowser and stock SimpleUI. Verify the ZIP and inspect the Lua file before importing it. KOReader executes Lua files. Follow the [English instructions](GUIDE.md#english) to import and apply the preset. Applying it can clear your wallpaper. Reapply your saved preset to restore your layout.

## 兼容性与反馈 · Compatibility

[**v0.2.0-preview**](https://github.com/louieshadow1/moye-community/releases/tag/v0.2.0-preview) · KOReader v2026.07.1 · SimpleUI 3.2.0 / 3.2.1

两个版本均已通过离线导入、应用和还原测试。测试使用[对应版本的上游模块](GUIDE.md#文件核对与来源)，模拟文件目录和设置存储。**真机和完整模拟器仍待验证。**

试用时可以切换一次横竖屏，分别点开新书栏首尾两本样书，看看触控位置是否跟着封面移动。欢迎按[试用步骤](CONTRIBUTING.md)记录机型、软件版本和还原结果。请勿上传个人书目或备份。

Both SimpleUI versions passed import, apply and restore tests with simulated files and settings. **Physical devices and full emulators are untested.** Try rotating the screen with sample books and checking the first and last covers. [Report a test](https://github.com/louieshadow1/moye-community/issues/new?template=feedback.md) in English or Chinese without personal data.

## 主页一览 · Layout preview

<p align="center">
  <a href="docs/images/moye-poster.jpg"><img src="docs/images/moye-poster.jpg" width="380" alt="墨页竖版海报，阅读器上方为示例书《雾港》，下方排列四本新书 / Moye poster showing a sample title and four new arrivals"></a>
</p>

<p align="center">
  <a href="docs/images/moye-poster.jpg">竖版海报 / Poster</a> · <a href="docs/images/moye-social.png">横版分享图 / Share card</a>
</p>

两图均为 AI 辅助制作的布局示意。书封仅为示例，实际显示取决于设备、字体和书库。

Both images are AI-assisted illustrations. The sample covers are for display only. Your device, fonts and library determine the actual appearance.

## 核对下载 · Verify your download

`Moye-Home-Preset-v0.2.0-preview-MITNC-1.0.zip` · SHA-256

```text
c8d21d74d396a30218151684cf674b508427e55cee92035a4b1e5a14ccc16f69
```

在下载目录运行一条适合你系统的命令，逐字核对上方摘要。If the digest differs, stop before importing.

- PowerShell　`Get-FileHash -Algorithm SHA256 ./Moye-Home-Preset-v0.2.0-preview-MITNC-1.0.zip`
- Linux　`sha256sum Moye-Home-Preset-v0.2.0-preview-MITNC-1.0.zip`
- macOS　`shasum -a 256 Moye-Home-Preset-v0.2.0-preview-MITNC-1.0.zip`

[校验清单 / SHA256SUMS](SHA256SUMS)　·　[单文件下载 / Raw Lua](https://raw.githubusercontent.com/louieshadow1/moye-community/v0.2.0-preview/moye_sui_hs.lua)　·　[单文件摘要 / Lua digest](GUIDE.md#文件核对与来源)

## 许可与致谢 · License and credits

© 2026 louieshadow1 · [MIT + NO CLAUDE 1.0](LICENSE) · Source-available · `LicenseRef-MITNC-1.0`

独立社区预设，感谢 [KOReader](https://github.com/koreader/koreader) 和 [SimpleUI](https://github.com/doctorhetfield-cmd/simpleui.koplugin) 的开发者。再分发请保留完整许可和文件头，特别留意第 2 条的适用范围。

This independent project is distributed under [MITNC-1.0](https://github.com/the-shop/mitnc/blob/v1.0/LICENSE), which includes exclusions in section 2. Keep the full license and Lua notice when redistributing. KOReader and SimpleUI retain their own licenses. Created with Codex assistance.
