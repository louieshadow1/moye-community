# 墨页 · 书房　Moye for SimpleUI

**v0.2.0-preview**　·　[下载预设包 / Download ZIP](https://raw.githubusercontent.com/louieshadow1/moye-community/v0.2.0-preview/dist/Moye-Home-Preset-v0.2.0-preview-MITNC-1.0.zip)　·　[安装与还原 / Guide](GUIDE.md)　·　[反馈 / Report a test](https://github.com/louieshadow1/moye-community/issues/new?template=feedback.md)

给使用 KOReader 和原版 SimpleUI 的 Kindle 读者。把首页留给正在读的书和最近加入的四本新书。关书回到首页，下一次打开阅读器时可以接着读。

| 主页布局 · Layout | 预设内容 · Settings |
| --- | --- |
| 上方 · Currently Reading | 封面、书名、作者、进度条 / Cover, title, author and progress |
| 下方 · New Books | 一行四个封面位 / One row of four cover slots |

This single-file preset uses the home screen modules included in SimpleUI. Closing a book returns you to Home. The download contains a readable [Lua table](moye_sui_hs.lua), a bilingual guide and the [license](LICENSE). No installer or plugin replacement is required.

## 先保存，再试用 · Try it safely

1. **另存当前布局**。确认 KOReader 已启用 CoverBrowser 和原版 SimpleUI。应用预设可能清除旧壁纸设置。
2. 下载 ZIP，核对下方摘要，解压并查看 `moye_sui_hs.lua`。退出 KOReader。只把这个文件原名放进 KOReader 目录下的 `settings/simpleui/sui_presets/sui_presets_import/`。
3. 重启 KOReader，进入「主页预设」导入，再选中刚导入的「墨页 · 书房」应用。若不合适，重新应用先前保存的布局。

**Save your layout first.** Enable CoverBrowser and stock SimpleUI. Verify the ZIP and review the Lua file before importing it. KOReader executes Lua files. Follow the [English instructions](GUIDE.md#english) to import and apply the new preset. Applying it can clear your wallpaper. Reapply your saved preset to restore your layout.

## 已验证到哪一步 · Compatibility

| KOReader | SimpleUI | 离线导入、应用与还原 / In-memory replay | 真机和完整模拟器 / Device or full emulator |
| --- | --- | --- | --- |
| v2026.07.1 | 3.2.0 | 通过 / Passed | 待测 / Untested |
| v2026.07.1 | 3.2.1 | 通过 / Passed | 待测 / Untested |

验证使用[对应版本的上游模块](GUIDE.md#文件核对与来源)，文件目录和设置存储由测试模拟。想参与验证，可以用样书试一次横竖屏切换，记录触控位置和恢复结果。[测试步骤与贡献说明](CONTRIBUTING.md)

The replay uses the tagged upstream import code with simulated files and settings. It cannot verify rendering or touch targets. [Share a device result](CONTRIBUTING.md) in English or Chinese using sample books. Leave personal data and backups off GitHub.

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
