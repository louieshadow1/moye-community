<h1 align="center">墨页主题馆<br><sub>Moye&nbsp;Gallery</sub></h1>

<p align="center">
  <strong>Louie 为 Kindle 设计的四款阅读主页。</strong><br>
  Four home screens for KOReader and SimpleUI, designed by <a href="https://github.com/louieshadow1">Louie</a>.
</p>

<div align="center">

**[下载 ZIP](https://raw.githubusercontent.com/louieshadow1/moye-community/v0.3.0-preview/dist/Moye-Gallery-v0.3.0-preview-MITNC-1.0.zip)** · [安装与还原](gallery/README.md#中文) · [English](gallery/README.md#english) · [Feedback](https://github.com/louieshadow1/moye-community/issues/new?template=feedback.md)

</div>

[![墨页主题馆 · Moye Gallery · 三款 SimpleUI 主页设计示意 / Three new home screen designs](docs/images/moye-gallery.jpg)](docs/images/moye-gallery.jpg)

**v0.3.0-preview**　为 Kindle 上的 KOReader 和原版 SimpleUI 设计。请启用 CoverBrowser，另存当前主页。应用预设可能清空壁纸。

Four home screens for KOReader with CoverBrowser and stock SimpleUI. Save your layout first. Applying a preset can clear your wallpaper.

[留白 · Stillness](#stillness)　·　[藏书 · Stacks](#stacks)<br>
[日和 · Daybreak](#daybreak)　·　[书房 · Study](#study)

*AI 辅助制作的竖屏示意图，示例书籍与封面不随包提供。仅通过离线测试，真机和完整模拟器待验证。 / AI-assisted portrait mockups. Sample books and covers are excluded. In-memory tests only.*

<a name="stillness"></a>

[![墨页 01 留白。左侧放大在读封面，右侧显示书名、作者及阅读进度。Stillness, one book with author and progress.](docs/images/liubai.jpg)](docs/images/liubai.jpg)

## 01　留白 · Stillness

**专心读完手上这一本。** 放大封面和书名，保留作者与进度条，隐藏栏目标题。<br>
Focus on one book, with its cover, title, author and reading progress.

[下载留白 / Download Lua](https://raw.githubusercontent.com/louieshadow1/moye-community/v0.3.0-preview/gallery/moye_liubai_sui_hs.lua)　·　[查看源码 / Source](gallery/moye_liubai_sui_hs.lua)

<a name="stacks"></a>

[![墨页 02 藏书。四列两行，共八个书封位。Stacks, a four-column library with two rows of covers.](docs/images/cangshu.jpg)](docs/images/cangshu.jpg)

## 02　藏书 · Stacks

**想读哪本，就从封面挑。** 按书名排列 KOReader 主目录里的书，每页四列两行。超过八本时，在封面区域左右滑动翻页。<br>
Browse by title, up to eight covers per page. Swipe across the grid to turn the page.

[下载藏书 / Download Lua](https://raw.githubusercontent.com/louieshadow1/moye-community/v0.3.0-preview/gallery/moye_cangshu_sui_hs.lua)　·　[查看源码 / Source](gallery/moye_cangshu_sui_hs.lua)

<a name="daybreak"></a>

[![墨页 03 日和。数字时钟和日期下方是小封面、书名与进度。Daybreak, a digital clock and date above the current book.](docs/images/rihe.jpg)](docs/images/rihe.jpg)

## 03　日和 · Daybreak

**看一眼时间，接着读。** 竖屏时，时钟和日期在上，小封面、书名和进度在下。横屏时两个模块分列。<br>
In portrait, the clock and date sit above your current read. Landscape uses two columns.

[下载日和 / Download Lua](https://raw.githubusercontent.com/louieshadow1/moye-community/v0.3.0-preview/gallery/moye_rihe_sui_hs.lua)　·　[查看源码 / Source](gallery/moye_rihe_sui_hs.lua)

<a name="study"></a>

## 原作　书房 · Study

在读书籍下方留出四个新书位。沿用 v0.2.0-preview 的原文件，已收入合集。<br>
The original preset pairs your current read with four New Books slots. Its file is unchanged.

[下载书房 / Download Lua](https://raw.githubusercontent.com/louieshadow1/moye-community/v0.3.0-preview/moye_sui_hs.lua)　·　[查看源码 / Source](moye_sui_hs.lua)　·　[旧版下载与说明 / Original release](https://github.com/louieshadow1/moye-community/releases/tag/v0.2.0-preview)

<details>
<summary>书房展示图与竖版海报 · Study artwork</summary>

[![书房原版布局示意 / Original Study layout](docs/images/moye-social.png)](docs/images/moye-social.png)

[打开竖版海报 / View the poster](docs/images/moye-poster.jpg)　·　[原版指南 / Original guide](GUIDE.md)

</details>

## 安装与还原 · Install and restore

单文件链接可能直接显示源码。也可以下载合集，只复制喜欢的 Lua。 / If a Lua link opens as text, use the ZIP and copy only your favorites.

1. **另存当前主页。** 核对[单文件摘要](gallery/README.md#sha-256)或下方的合集摘要。KOReader 会执行 Lua，请先用文本编辑器检查，仅导入可信文件。
2. 退出 KOReader。解压后，把选中的 `*_sui_hs.lua` 文件直接放到 KOReader 目录下的 `settings/simpleui/sui_presets/sui_presets_import/`。保留文件名，不要嵌套文件夹。
3. 安全弹出设备，重启 KOReader。进入「主页预设」→「导入预设」，逐个导入，再选中实际导入的名称应用。重名时看清编号。
4. 要撤回，重新应用另存的旧主页。只删除 Lua 文件无法还原已应用的设置。[排查导入、书库和旧版列宽](gallery/README.md#找不到文件或书封)

**Save your current preset.** Verify your download and inspect the Lua files before importing. Quit KOReader, copy the selected files directly into the folder above, eject and restart. Import each file, then select its name to apply. Reapply your saved preset to restore. [Full instructions](gallery/README.md#english)

### 核对合集 · Verify the ZIP

`Moye-Gallery-v0.3.0-preview-MITNC-1.0.zip` · SHA-256

```text
75143f0f7f52c1510af95ec1f358c267f7f3429303c103e58f5a662ac2649d1d
```

- PowerShell　`Get-FileHash -Algorithm SHA256 ./Moye-Gallery-v0.3.0-preview-MITNC-1.0.zip`
- Linux　`sha256sum Moye-Gallery-v0.3.0-preview-MITNC-1.0.zip`
- macOS　`shasum -a 256 Moye-Gallery-v0.3.0-preview-MITNC-1.0.zip`

[全部摘要 / SHA256SUMS](SHA256SUMS)　·　[版本源码 / Tagged source](https://github.com/louieshadow1/moye-community/tree/v0.3.0-preview)

## 兼容性与参与 · Compatibility and feedback

- [KOReader · 留白的小屏显示与续读 / Long titles and resuming a book in Stillness](https://github.com/koreader/koreader/discussions/16653)
- [SimpleUI · 藏书的翻页与旋转 / Paging and rotation in Stacks](https://github.com/doctorhetfield-cmd/simpleui.koplugin/discussions/727)

使用 KOReader v2026.07.1 与 SimpleUI 3.2.0、3.2.1 的原版模块，四款预设已通过内存中的导入、重复命名、分行、切换和还原测试。**真机和完整模拟器尚未验证。**

想参与测试，可以用九本匿名样书试试「藏书」第二页，再旋转屏幕，核对点开的书是否和封面对应。请在[设备反馈](https://github.com/louieshadow1/moye-community/issues/new?template=feedback.md)里写明主题、机型和版本，隐去个人书目、账号、设备标识和备份。

All four presets passed in-memory checks with those upstream modules and simulated storage. Rendering, touch and persistence still need a device or full emulator. Try an orientation change with sample books and tell us which cover opened. [Test checklist and contribution guide](CONTRIBUTING.md)

## 许可与致谢 · License and credits

© 2026 louieshadow1　·　[MIT + NO CLAUDE 1.0](LICENSE)　·　Source-available　·　`LicenseRef-MITNC-1.0`

感谢 [KOReader](https://github.com/koreader/koreader) 和 [SimpleUI](https://github.com/doctorhetfield-cmd/simpleui.koplugin) 的开发者。墨页是独立的社区预设。再分发请保留许可和文件头，留意第 2 条。

Independent presets created with Codex assistance. Keep the full license and Lua notices when redistributing. Section 2 of [MITNC-1.0](https://github.com/the-shop/mitnc/blob/v1.0/LICENSE) includes exclusions. KOReader and SimpleUI retain their own licenses.
