# 墨页主题馆 · Moye Gallery

**v0.3.0-preview**　·　[中文](#中文)　·　[English](#english)　·　[预览图 / Previews](https://github.com/louieshadow1/moye-community#readme)

## 中文

为使用 KOReader、CoverBrowser 和原版 SimpleUI 的读者提供四份独立的主页预设。只需拷贝喜欢的 Lua 文件。无需替换插件、安装字体或导入整机配置。

| 名称 | 文件 | 主页 |
| --- | --- | --- |
| 墨页 · 留白 | `moye_liubai_sui_hs.lua` | 放大在读封面和书名，保留作者和进度。 |
| 墨页 · 藏书 | `moye_cangshu_sui_hs.lua` | 按书名升序显示书库，四列两行，可翻页。 |
| 墨页 · 日和 | `moye_rihe_sui_hs.lua` | 数字时钟、日期和精简的在读信息，隐藏作者。 |
| 墨页 · 书房 | `moye_sui_hs.lua` | 沿用 v0.2.0-preview 的在读布局和四个新书位。 |

### 安装与撤回

1. **先另存当前主页。** 在 SimpleUI 的「主页预设」中用新名称保存。应用布局会替换主页设置，可能清空壁纸。若要保留图标和快捷操作等，请在「关于」中另做完整备份并留在本地。
2. 确认已启用 CoverBrowser 与原版 SimpleUI。解压合集，核对下方文件摘要，用文本编辑器检查要导入的 Lua。KOReader 会执行文件，只导入可信的副本。
3. 退出 KOReader。把选中的一个或多个 Lua 文件直接放在 KOReader 目录下的 `settings/simpleui/sui_presets/sui_presets_import/`。缺少目录时可以新建。
4. 安全弹出设备，重启 KOReader。进入「主页预设」→「导入预设」，逐个导入。按提示记下实际名称，重名时会增加 ` (1)` 等后缀。在预设列表中选择该名称并应用。
5. **想换回来时**，重新应用第一步另存的旧主页，确认原模块、壁纸和关书去向。移走文件或删除导入项无法撤销应用过的设置。

### 找不到文件或书封

- **导入列表为空**　只放解压后的 Lua，保留原文件名。子目录、ZIP、`.lua.txt` 和以 `_sui_hs (1).lua` 结尾的下载副本都不会被识别。
- **留白或日和没有书**　先在 KOReader 中打开一本样书，读几页再正常关书。时钟使用设备时间，展示图中的书籍和时间只是示例。
- **藏书不足八本**　检查 KOReader 主目录和已读书籍的隐藏设置。主目录中有九本可见样书时，可以测试翻页。
- **书房排序不符预期**　原版新书栏按文件修改时间选书，可能重复显示在读书。若旧版半宽设置让两个模块并排，可在布局编辑器中将两者各设为整行。另三套预设已声明整行宽度。

## English

Use KOReader with CoverBrowser and stock SimpleUI. Each file is a separate home screen preset. No plugin replacement, custom fonts or device backup is required to install it.

| Preset | Filename | Layout |
| --- | --- | --- |
| 墨页 · 留白 · Stillness | `moye_liubai_sui_hs.lua` | One enlarged cover, title, author and progress bar. |
| 墨页 · 藏书 · Stacks | `moye_cangshu_sui_hs.lua` | Flat Library sorted by title, four columns and two rows per page. |
| 墨页 · 日和 · Daybreak | `moye_rihe_sui_hs.lua` | Digital clock, date and compact reading progress. |
| 墨页 · 书房 · Study | `moye_sui_hs.lua` | Original v0.2.0-preview preset with your current read and four New Books slots. |

### Install and restore

1. **Save your current home screen under a new preset name first.** Applying a preset replaces home screen settings and can clear your wallpaper. Keep a private backup via About → Backup & Restore if you need icons, shortcuts or other settings.
2. Enable CoverBrowser and stock SimpleUI. Unzip the pack, check the file hashes below and inspect each file in a text editor. KOReader executes Lua. Only import trusted files.
3. Quit KOReader. Copy the selected Lua files directly into `settings/simpleui/sui_presets/sui_presets_import/` under the KOReader directory. Create the folder if needed.
4. Safely eject and restart KOReader. Choose **Home Screen Presets → Import preset** for each file. Note any suffix such as ` (1)` in the confirmation. Select the imported name in the preset list to apply it.
5. To undo the change, **reapply your saved home screen**. Check your modules, wallpaper and close target. Removing the file or deleting the entry alone will leave the applied settings in place.

### Troubleshooting

- **Missing import**　Keep the original filename. Nested folders, ZIP files, `.lua.txt` and renamed downloads ending in `_sui_hs (1).lua` will be skipped.
- **Stillness or Daybreak looks empty**　Open a sample book, read a few pages and close it normally. The clock uses your device time.
- **Fewer than eight covers in Stacks**　Check your KOReader home directory and finished-book filter. Use nine visible sample books to test pagination.
- **Study shows an unexpected order**　New Books uses file modification times. Your current read may also appear there. If old half-width settings place both modules side by side, set each to full width in the layout editor. The three new designs specify full rows.

## SHA-256

在解压目录中核对要导入的文件。建议从[公开仓库](https://github.com/louieshadow1/moye-community)另取校验清单。 / Compare your chosen files with the published hashes before importing.

- PowerShell　`Get-FileHash -Algorithm SHA256 -Path ./*_sui_hs.lua`
- Linux　`sha256sum *_sui_hs.lua`
- macOS　`shasum -a 256 *_sui_hs.lua`

```text
e2b6afcbb7b968112f8e6eee78f1fd5e2909e75280d838ed1043c7d1aecd76ff  moye_liubai_sui_hs.lua
5dd1030537199a7b344aa6b4e7c038de404364759c3bff5dba1d8b1a0daf9f1a  moye_cangshu_sui_hs.lua
1a1f8789978ea71e5c3854be0908eef58d5a3a5a576299d20bd62819eb633a20  moye_rihe_sui_hs.lua
105754c329b16b8b93cef666b9e76a84d7c298f81ea7cca305ee466bacec816c  moye_sui_hs.lua
```

## 验证与许可 · Testing and license

KOReader v2026.07.1 和 SimpleUI 3.2.0 / 3.2.1 的原版模块通过内存回放。文件系统和设置由测试替身提供。真机、完整模拟器、触控和重启仍待验证。请用样书[反馈](https://github.com/louieshadow1/moye-community/issues/new?template=feedback.md)，隐去个人信息。

Tested in memory with upstream KOReader v2026.07.1 and SimpleUI 3.2.0 / 3.2.1 modules. Files and settings were simulated. Device rendering, full emulators, touch and restart persistence remain untested. Report results with sample books only.

© 2026 louieshadow1 · [MIT + NO CLAUDE 1.0](https://github.com/louieshadow1/moye-community/blob/main/LICENSE) · LicenseRef-MITNC-1.0 · Created with Codex assistance.

再分发请保留完整许可和 Lua 文件头，请参阅第 2 条。 / Keep the bundled LICENSE and full Lua notices when redistributing. See section 2 for exclusions.
