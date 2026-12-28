# 墨页 · 书房　Moye for SimpleUI

[中文](#中文) · [English](#english) · [moye_sui_hs.lua](moye_sui_hs.lua)

## 中文

**先把现有主页另存为一个新预设。** 想同时保留图标、壁纸和快捷操作，可从 SimpleUI 的「关于」菜单另做完整备份，留在自己的电脑上。

这份单页布局使用原版 SimpleUI 的「正在阅读」和「新书」两个模块。上半页看当前进度，下方排一行四个新书封面。关书后回到主页。没有墨页专用按钮、书架去重、书衣或联网入口。标题语言和字体跟随阅读器环境。

1. 确认 KOReader 已启用 CoverBrowser 和原版 SimpleUI。只取上面的 Lua 文件，保留文件名。用文本编辑器查看内容，并核对本页末尾的 SHA-256。KOReader 会执行 Lua 文件，只导入来源可信的副本。
2. 退出 KOReader。将文件放入 **KOReader 目录下**的 `settings/simpleui/sui_presets/sui_presets_import/`。缺少目录时可以新建。无需运行安装器、复制插件或替换设置文件。
3. 安全弹出并重启 KOReader。在 SimpleUI 的「主页预设」中选择「导入预设」。重名时会自动加上 ` (1)` 等后缀。**导入和应用是两步**，确认选中了新名称再应用。
4. 应用会替换主页范围内的设置，旧壁纸选项等可能被清空。要撤回，重新应用第一步保存的旧布局，再按需删除导入的预设。仅移走 Lua 文件无法撤回已经应用的设置。

**验证范围**　已用下列上游版本的导入代码在内存中测试。实际排版、触控、旋转和不同机型仍需在真机或完整模拟器上确认。反馈时请说明机型、版本、屏幕方向和可复现步骤，使用示例书目。

## English

**Save your current home screen under a fresh preset name first.** For a wider backup, use SimpleUI’s About → Backup & Restore and keep that file private.

This one-page layout uses stock Currently Reading and New Books. It requests a row of four recent additions and returns to Home after closing a book. It needs no custom font, Moye plugin, installer or network service. The custom shelf, web shortcuts and artwork shown in the full theme are separate.

1. Enable CoverBrowser and stock SimpleUI. Download only `moye_sui_hs.lua`. Keep its name, read it as text and check the digest below. KOReader executes Lua files. Import only from a trusted source.
2. Quit KOReader. Copy the file into `settings/simpleui/sui_presets/sui_presets_import/` under your KOReader directory. Create the directory if needed.
3. Safely eject, restart KOReader and choose **Home Screen Presets → Import preset**. Duplicate names get a suffix such as ` (1)`. Import adds the preset to the list. Apply the newly imported name to switch layouts.
4. Applying a preset replaces home screen settings and can clear existing options such as wallpaper. Reapply your saved preset to undo the change. You can then delete the imported entry. Removing the file alone will not undo the change.

Tested with the original import logic in memory. Rendering, gestures, rotation and device compatibility still need a full emulator or device. Please report versions, device, orientation and steps with dummy book titles.

## 文件核对与来源

`moye_sui_hs.lua` · SHA-256 · UTF-8 / LF

```text
105754c329b16b8b93cef666b9e76a84d7c298f81ea7cca305ee466bacec816c
```

- Windows PowerShell　`Get-FileHash -Algorithm SHA256 ./moye_sui_hs.lua`
- Linux　`sha256sum moye_sui_hs.lua`　·　macOS　`shasum -a 256 moye_sui_hs.lua`

[SimpleUI 3.2.0](https://github.com/doctorhetfield-cmd/simpleui.koplugin/blob/3.2.0/features/sui_presets.lua) · [SimpleUI 3.2.1](https://github.com/doctorhetfield-cmd/simpleui.koplugin/blob/3.2.1/features/sui_presets.lua) · [KOReader v2026.07.1](https://github.com/koreader/koreader/blob/v2026.07.1/frontend/luasettings.lua)

## 许可与再分发

Copyright (c) 2026 louieshadow1 · AI-assisted with Codex

独立主页预设和本指南采用 [MIT + NO CLAUDE（MITNC-1.0）](https://github.com/the-shop/mitnc/blob/v1.0/LICENSE)。再分发时请保留随包的 `LICENSE`，以及预设文件开头的完整许可注释。第 2 条规定了排除对象和独立用户的使用范围。SimpleUI 和 KOReader 各自沿用其原许可。

This preset and guide are source-available under MIT + NO CLAUDE (LicenseRef-MITNC-1.0). Keep the bundled LICENSE and the full notice in the Lua file when redistributing them. Section 2 defines the excluded parties and the terms for independent users. This grant does not cover SimpleUI or KOReader.
