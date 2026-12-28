# 参与墨页 · Contributing to Moye

一次可复现的实机结果就能帮助其他读者。请先[查找已有反馈](https://github.com/louieshadow1/moye-community/issues)，可用中文或英文补充一条结果。新问题请用[试用模板](https://github.com/louieshadow1/moye-community/issues/new?template=feedback.md)。

A short test on one device helps other readers. Report successes as well as problems. Search existing issues first and use one thread per problem. Give the model, software versions, preset tag, orientation and minimal steps. Distinguish a physical device from a full emulator.

## 十分钟试用 · A short device check

使用已经装好原版 SimpleUI 的测试环境和自己制作的无加密样书。另存当前主页，保留私有备份。任何一步出现意外，请停止、切回旧布局，记录当时的操作。

Use stock SimpleUI with your own dummy books. Save the original home screen and keep a private backup. Stop and restore if anything unexpected happens.

| 操作 / Action | 观察并记录 / What to record |
| --- | --- |
| 导入两次 / Import twice | 原名称保留，新名称带编号。导入后当前布局应保持不变。 / Names stay distinct and the active layout stays put. |
| 应用新布局 / Apply the new preset | 打开再关闭一本样书，记录返回位置以及进度是否显示。 / Close a sample book and check the landing screen and progress. |
| 旋转 / Rotate | 竖屏 → 横屏 → 竖屏。每次试点第一和最后一个有书的封面。 / Check clipping, spacing and tap targets at both ends of the row. |
| 重启和还原 / Restart and restore | 重启 KOReader 后重新应用旧预设。核对原模块、壁纸、关书去向与自定义屏幕。 / Compare the original modules, wallpaper, close target and custom screens. |

**公开反馈请隐藏个人信息。** 不上传书籍、封面照片、书名清单、序列号、账户、网络地址、私人路径、备份或完整日志。只使用简短、匿名的错误片段。

**Issues are public.** Omit books, personal titles, screenshots of your library, serial numbers, accounts, addresses, local paths, backups and full logs. Use minimal anonymized excerpts.

## 复核发行包 · Verify the release

从对应标签检出代码，在仓库根目录运行以下命令。仅需 Python 3.10+ 标准库，校验过程不会执行 Lua、解压到磁盘或联网。

From a checkout of the release tag, run the following with Python 3.10+ in the project root. The verifier checks each file, the three ZIP entries, the license notice and the documented hashes. It never executes Lua.

```sh
python -B verify.py
```

若校验失败，请停用该副本，确认版本与换行符。校验只比对发布内容是否一致，仍须确认来源可信。

If verification fails, check the tag and line endings before importing. Matching hashes establish consistency with this checkout. Review the source and obtain it from a trusted origin.

## 改动与上游 · Patches and upstream

- 一个改动解决一个问题。附最小复现或修改前后的例子、测试环境和未测项。 / Keep patches focused and include before/after behavior, tests and gaps.
- 预设只使用原版 SimpleUI 支持的字面量表。保留文件名和完整许可头。 / Keep the preset a literal table. Preserve its filename and license notice. Avoid custom code, device paths, fonts or network calls.
- 已发布标签及 ZIP 保持原样。布局更新请以可审阅的源码提出，说明验证差异，维护者在新版本更新摘要、说明与发行包。 / Propose layout changes as readable source. Flag expected verification differences. Maintainers update the archive, documentation and digests under a new version.
- 仅提交有权按 [MITNC-1.0](LICENSE) 分发的原创内容。说明 AI 辅助范围及人工复核情况。 / Submit only material you can license under MITNC-1.0. Describe any AI assistance and review.
- 涉及原版行为时，先在干净配置下复现。向 [SimpleUI](https://github.com/doctorhetfield-cmd/simpleui.koplugin/blob/main/CONTRIBUTING.md) 或 [KOReader](https://github.com/koreader/koreader) 反馈请遵循对应项目的规则。 / Reproduce upstream issues on a clean setup, search existing reports and follow the respective project's contribution and licensing rules. Keep restricted material out of upstream patches.
