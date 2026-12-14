# 参与贡献 · Contributing

欢迎反馈一个具体的写作问题、指出过时的来源，或改进中英文示例。请用虚构或充分匿名的材料，说明希望改进的段落和原因。涉及项目规定时，附上官方出处与适用年份。

- 请通过 Issues 提交勘误、建议或自己编写的示例。按 [CC BY-NC-ND 4.0](LICENSE) 分享原版时，请保留署名和许可信息。该许可不授权公开分发改编版或商业使用。
- 修改手册时，同步检查 `handbook/` 和 `handbook-en/` 中的对应章节。
- 技能可以单独安装。执行时需要的材料放在 `skills/phd-sop-narrative/` 内，在 `SKILL.md` 里说明什么时候需要读它。
- 请区分机构要求、个人经验和写作建议。不要提交申请原件、私人邮件、账号、分享短链或未授权的文档。

We welcome corrections, better examples and translation improvements. Show the passage and explain the issue with a fictional or thoroughly anonymized example. Cite official sources and the relevant application year for program rules.

Use issues to suggest corrections or contribute your own examples. When sharing unchanged copies for noncommercial purposes, retain the attribution and license information under [CC BY-NC-ND 4.0](LICENSE). The license does not permit commercial use or public distribution of adaptations.

Keep the two handbook editions aligned. Make the installed skill self-contained and link any new guidance from its entry file. Distinguish advice from admissions requirements. Keep private documents, messages and identifying details out of issues and pull requests.

## 本地检查 · Local checks

Use Python 3.9+ in a virtual environment, from the repository root.

```sh
python3 -m pip install -r requirements-lint.txt
python3 scripts/package.py
```

验证脚本检查文档链接和技能结构。写作效果还需通过具体任务检查。例如，给出一段把仿真写成硬件实测的虚构材料，请技能只做审阅，查看它能否指出问题并保留文件原样。

The script checks links and package structure. For a behavior check, ask for a review of a fictional draft that presents a simulation as a hardware trial. Check whether the feedback flags the discrepancy and leaves the draft untouched.

## 发布版本 · Publishing a release

只需维护 `skills/phd-sop-narrative/` 中的源文件。`SKILL.md` 的英文简介最多 200 个字符。上述命令会检查文档和技能，再在 `dist/` 生成可直接上传到 Claude 的 `phd-sop-narrative.zip`。压缩包只包含同名顶层目录下的技能正文、许可和参考笔记。

在 GitHub Releases 中选择包含发布工作流的提交，创建版本标签并点击 **Publish release**。工作流按发布的提交打包并上传附件，然后下载校验。发布预览版也会生成附件，首页按钮始终指向 GitHub 标为 Latest 的正式版。仅推送标签或保存草稿不会触发打包。

Maintain the source in `skills/phd-sop-narrative/`. Keep its description within 200 characters. The command above runs the checks and builds `dist/phd-sop-narrative.zip` with the entry file, license and reference notes under one top-level skill folder.

In GitHub Releases, select a commit containing the release workflow, create a version tag and click **Publish release**. The workflow packages the released commit, uploads the asset and downloads it for verification. Prereleases get their own ZIP. The README buttons track the stable release marked Latest. A tag push or draft alone does not trigger packaging.
