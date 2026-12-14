# PhD SOP Narrative 使用指南

[English](README.en.md) · [项目首页](../README.md) · [技能指令](phd-sop-narrative/SKILL.md)

原创内容采用 [CC BY-NC-ND 4.0](phd-sop-narrative/LICENSE)。你可以为非商业目的私下修改，或按协议署名后原样分享。该许可不授权商业使用或公开分享改编版。[查看署名示例](../README.md#使用与许可)

## 安装与更新

**Claude**　[下载最新版 ZIP](https://github.com/FreyaFrayer/PhD-SOP-Narrative/releases/latest/download/phd-sop-narrative.zip)，将文件直接上传到 Claude。Claude Code 用户可以解压后将技能文件夹放入 `~/.claude/skills/`。[查看详细步骤](../README.md#quick-start)

**Codex**　发送以下请求。

```text
请用 $skill-installer 安装 https://github.com/FreyaFrayer/PhD-SOP-Narrative/tree/main/skills/phd-sop-narrative
```

也可以下载仓库，把整个 [phd-sop-narrative](phd-sop-narrative/) 文件夹复制到 Codex 的技能目录（通常为 `~/.codex/skills/`）。其他支持 Agent Skills 的工具按各自说明放置同一文件夹。请保留 `agents/` 和 `references/`。无需安装手册或运行仓库检查脚本。

已有同名版本时，先把原文件夹备份到技能目录之外，再安装新版。重启 Codex 后查找 **PhD SOP Narrative**，或直接输入 `$phd-sop-narrative`。

## 选一个起点

只附上当前任务需要的材料。用学校原题和篇幅限制代替印象中的要求，指出采用哪一版草稿。可先删去联系方式、学号、申请编号以及与任务无关的私人内容。

### 还没决定主线

```text
$phd-sop-narrative 读这两份课程报告和我的 CV。比较按时间和按研究问题组织的两种提纲。
只保留材料能支持的联系。列出最值得找我确认的一处动机。
```

适合比较几段经历。你可以只选一种提纲继续写。[手册第 2 章](../handbook/02_Narrative/2.1_research-story.md)

### 已经有了英文初稿

```text
$phd-sop-narrative 只改第二段。保留我选择评估方法的理由和团队分工，
压到 130 个英文词以内。告诉我最终词数和计数方式。
```

适合局部修改。请标明必须保留的事实和措辞。[手册第 1 章](../handbook/01_Evidence/1.1_from-cv-to-sop.md)

### 只要反馈

```text
$phd-sop-narrative 对照 CV 和实验报告审阅这版 SOP，不改文件。
先指出最影响可信度的问题，再逐段说明读者可能误解什么、我该核实或修改哪里。
```

适合检查个人贡献、实验范围、论文状态和段落衔接。[手册第 4 章](../handbook/04_Review/4.1_final-review.md)

### 准备换一所学校

```text
$phd-sop-narrative 按我附上的本轮申请题目重写最后两段。用项目官网和原论文
核对导师与我的问题有哪些联系，把来源放在正文外。无法核实的内容先不写进文书。
```

附上目标项目名称、链接和申请系统里的完整要求。若无法访问网页，可以提供原文摘录。[手册第 3 章](../handbook/03_Fit/3.1_future-and-fit.md)

## 适用范围

技能聚焦研究型 PhD SOP。它可以对照 CV 核实贡献，完整的 CV 排版、Personal History Statement 和独立研究计划需要分别处理。使用他人的公开案例时，学习其论证方式，保留自己的研究事实。
