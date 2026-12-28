# 参与墨页 · Contributing to Moye

一次可复现的实机结果就能帮助其他读者。请先[查找已有反馈](https://github.com/louieshadow1/moye-community/issues)，可用中文或英文补充一条结果。新问题请用[试用模板](https://github.com/louieshadow1/moye-community/issues/new?template=feedback.md)。

A short test on one device helps other readers. Report successes as well as problems. Search existing issues first and use one thread per problem. Give the model, software versions, theme name and tag, orientation and minimal steps. Distinguish a physical device from a full emulator.

## 十分钟试用 · A short device check

使用已经装好原版 SimpleUI 的测试环境和自己制作的无加密样书。另存当前主页，保留私有备份。任何一步出现意外，请停止、切回旧布局，记录当时的操作。

Use stock SimpleUI with your own dummy books. Save the original home screen and keep a private backup. Stop and restore if anything unexpected happens.

| 操作 / Action | 观察并记录 / What to record |
| --- | --- |
| 导入两次 / Import twice | 原名称保留，新名称带编号。导入后当前布局应保持不变。 / Names stay distinct and the active layout stays put. |
| 应用新布局 / Apply the new preset | 打开再关闭一本样书，记录关书去向及所选主题。 / Close a sample book and record the landing screen and preset name. |
| 旋转 / Rotate | 竖屏 → 横屏 → 竖屏。每次点开可见封面，核对书名。 / Check clipping and the title opened by each visible cover. |
| 重启和还原 / Restart and restore | 重启 KOReader 后重新应用旧预设。核对原模块、壁纸、关书去向与自定义屏幕。 / Compare the original modules, wallpaper, close target and custom screens. |

### 选一款试用 · Pick one layout

- **留白 · Stillness**　试一本长标题的样书，核对作者和进度是否被截断。 / Check author and progress with a long title.
- **藏书 · Stacks**　放入九本可见样书，首屏核对四列两行，翻到下一页再返回。 / With nine visible samples, check both rows of four, the next page and the trip back.
- **日和 · Daybreak**　核对时间、日期和精简在读区。 / Check the clock against device time and confirm the date and compact reading area.
- **书房 · Study**　点开新书栏首尾两本，记录原有的半宽设置是否让两个模块并排。 / Tap the first and last New Books covers. Note whether inherited half widths put both modules side by side.

**公开反馈请隐藏个人信息。** 不上传书籍、封面照片、书名清单、序列号、账户、网络地址、私人路径、备份或完整日志。只使用简短、匿名的错误片段。

**Issues are public.** Omit books, personal titles, screenshots of your library, serial numbers, accounts, addresses, local paths, backups and full logs. Use minimal anonymized excerpts.

## 复核发行包 · Verify the release

从对应标签检出代码，在仓库根目录运行以下命令。仅需 Python 3.10+ 标准库，校验过程不会执行 Lua、解压到磁盘或联网。第二条命令仅在临时副本上模拟文件和链接错误。

From a checkout of the release tag, run the following with Python 3.10+ in the project root. The verifier checks both pinned ZIPs, the four presets, license notices, release hashes, download URLs and local README links. It never executes Lua. The second command tests rejection of altered files and links on a temporary copy.

```sh
python -B verify.py
python -B -m unittest discover -s tests -v
```

若校验失败，请停用该副本，确认版本与换行符。校验只比对发布内容是否一致，仍须确认来源可信。

If verification fails, check the tag and line endings before importing. Matching hashes establish consistency with this checkout. Review the source and obtain it from a trusted origin.

### 可选的模块回放 · Optional module replay

这是单独的集成测试，会执行 Lua。先检查源码，仅使用可信的上游标签和本仓库已核对的发行包。将原始文件置于仓库外的测试目录，保持下面的层级。使用带 LuaJIT 2.1 的 Lupa（本次使用 2.9）。

This separate integration test executes Lua. Review your checkout first. With Lupa 2.9 and LuaJIT 2.1, use a local input directory outside the repository. The runner checks source hashes before execution and makes no network requests.

- [KOReader v2026.07.1](https://github.com/koreader/koreader/blob/v2026.07.1/frontend/luasettings.lua)　把 `frontend/luasettings.lua` 存为测试目录下的 `luasettings-v2026.07.1.lua`。 / Save the linked source under that filename in the input directory.
- [SimpleUI 3.2.0](https://github.com/doctorhetfield-cmd/simpleui.koplugin/tree/3.2.0) 和 [3.2.1](https://github.com/doctorhetfield-cmd/simpleui.koplugin/tree/3.2.1)　分别置于同名版本子目录中。 / For each version, put these four original files in a subdirectory named after the version, preserving the paths.

```text
3.2.0/features/sui_presets.lua
3.2.0/infra/sui_config.lua
3.2.0/infra/sui_bento.lua
3.2.0/infra/sui_layout.lua
3.2.1/features/sui_presets.lua
3.2.1/infra/sui_config.lua
3.2.1/infra/sui_bento.lua
3.2.1/infra/sui_layout.lua
```

```sh
python -B tests/replay.py /path/to/inputs
```

每个版本分别测试默认宽度和旧版半宽设置。每组按顺序切换四款主题的全部 16 种组合，包括同款重选。每对切换后检查原主页、壁纸和自定义屏幕。这里只模拟存储及界面依赖，不能验证实际像素、触控或重启。

For each version, the replay tests default and legacy half widths. It tries all 16 ordered pairs in each setup, including reapplying the same design, then restores the saved layout after each pair. Storage and UI dependencies are simulated. Rendering, touch and restart behavior need a separate device check.

## 改动与上游 · Patches and upstream

- 一个改动解决一个问题。附最小复现或修改前后的例子、测试环境和未测项。 / Keep patches focused and include before/after behavior, tests and gaps.
- 预设只使用原版 SimpleUI 支持的字面量表。保留文件名和完整许可头。 / Keep the preset a literal table. Preserve its filename and license notice. Avoid custom code, device paths, fonts or network calls.
- 已发布标签及 ZIP 保持原样。布局更新请以可审阅的源码提出，说明验证差异，维护者在新版本更新摘要、说明与发行包。 / Propose layout changes as readable source. Flag expected verification differences. Maintainers update the archive, documentation and digests under a new version.
- 仅提交有权按 [MITNC-1.0](LICENSE) 分发的原创内容。说明 AI 辅助范围及人工复核情况。 / Submit only material you can license under MITNC-1.0. Describe any AI assistance and review.
- 涉及原版行为时，先在干净配置下复现。向 [SimpleUI](https://github.com/doctorhetfield-cmd/simpleui.koplugin/blob/main/CONTRIBUTING.md) 或 [KOReader](https://github.com/koreader/koreader) 反馈请遵循对应项目的规则。 / Reproduce upstream issues on a clean setup, search existing reports and follow the respective project's contribution and licensing rules. Keep restricted material out of upstream patches.
