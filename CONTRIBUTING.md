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
python3 scripts/check.py
```

验证脚本检查文档链接和技能结构。写作效果还需通过具体任务检查。例如，给出一段把仿真写成硬件实测的虚构材料，请技能只做审阅，查看它能否指出问题并保留文件原样。

The script checks links and package structure. For a behavior check, ask for a review of a fictional draft that presents a simulation as a hardware trial. Check whether the feedback flags the discrepancy and leaves the draft untouched.
