<div align="center">
  <img src="assets/icon.svg" alt="一本摊开的书上，尾巴像铅笔的小鸟正在鸣唱" width="232">
</div>

# PhD SOP Narrative · 写清你为什么想研究这个问题

[English](README.en.md) · 中文

<p align="center">
  <a href="https://github.com/FreyaFrayer/PhD-SOP-Narrative/stargazers"><img src="https://img.shields.io/github/stars/FreyaFrayer/PhD-SOP-Narrative?style=flat-square&amp;logo=github" alt="GitHub stars"></a>
  <a href="https://github.com/FreyaFrayer/PhD-SOP-Narrative/forks"><img src="https://img.shields.io/github/forks/FreyaFrayer/PhD-SOP-Narrative?style=flat-square&amp;logo=github" alt="GitHub forks"></a>
  <a href="skills/phd-sop-narrative/SKILL.md"><img src="https://img.shields.io/badge/Agent_Skill-phd--sop--narrative-117D78?style=flat-square" alt="Agent Skill"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-CC%20BY--NC--ND%204.0-17756F?style=flat-square" alt="CC BY-NC-ND 4.0"></a>
</p>

<p align="center">
  <a href="https://github.com/FreyaFrayer/PhD-SOP-Narrative/releases/latest/download/phd-sop-narrative.zip"><img src="assets/download-claude.svg" width="244" height="44" alt="下载最新版 Claude 安装包（ZIP）"></a>
</p>

**一份中英文写作手册，一个可以单独安装的 AI 技能。** 面向申请研究型博士的同学，从一条 CV 经历出发，梳理研究兴趣的来由，写出英文 Statement of Purpose（SOP），再按学校题目逐段审阅和定制。

[从第一章读起](handbook/01_Evidence/1.1_from-cv-to-sop.md) · [安装技能](#quick-start) · [查看调用示例](skills/README.md) · [提交前自查](handbook/04_Review/4.1_final-review.md)

## 📰 News

- **2026-12-14**　首版发布。四章手册用同一个课程项目演示选材、写作、院校匹配与审阅。[更新记录](CHANGELOG.md)

## 为什么做这个项目？

CV 上已经写了项目、方法和结果。到了 SOP 里，还有什么值得说？

假设你和同学开发了一个识别鸟鸣的分类器。你负责检查数据划分，并重新评估模型。简历里，一行就能写清这些工作。

> Audited the data split for a team project on birdsong classification and reran the evaluation with entire recordings held out for testing.

读者还不知道你为什么要换一种划分方式。**你发现了什么，才决定重做评估？**

> When I checked how we had split the audio clips, I found that clips from the same recording appeared in both the training and test sets. Two clips could share background sounds even if they contained different calls. To test our classifier on recordings it had never encountered, I grouped clips by recording and reran the evaluation.

这次评估能回答模型在**新录音**上的表现。可如果录音来自同一个地点，模型到了**新地点**还能识别鸟鸣吗？一个具体的研究选择，就这样带出了一个值得追问的问题。

这个例子是虚构的。[第三章](handbook/03_Fit/3.1_future-and-fit.md)接着讨论如何把问题写进 Future Research，以及怎样判断目标团队的工作能否帮你回答它。

## 教程结构

手册可以独立阅读。技能把相同的判断用在你提供的草稿、CV 和研究材料上。两者共用一条原则，写进文书的每个研究判断都应当经得起追问。

```text
PhD-SOP-Narrative/
├── README.md · README.en.md
├── handbook/                         中文写作手册
│   ├── 01_Evidence/                  从 CV 中选材
│   ├── 02_Narrative/                 研究兴趣如何发展
│   ├── 03_Fit/                       未来研究与项目匹配
│   └── 04_Review/                    逐段审阅与提交检查
├── handbook-en/                      英文手册，章节一一对应
├── skills/
│   ├── README.md · README.en.md      使用场景和示例
│   └── phd-sop-narrative/            安装这个目录
│       ├── SKILL.md                  技能入口
│       ├── agents/openai.yaml        Codex 显示名称和简介
│       └── references/               写作细则与来源分析
├── assets/                           项目插图
└── scripts/                          文档与技能检查
```

### 📖 Handbook · 写作手册

| 你可能遇到的问题 | 这一章练习什么 | 章节 |
| --- | --- | --- |
| 没有一作论文，课程项目值得写吗？ | 找出自己做过的判断，分清个人工作和团队成果 | [01 从 CV 中选材](handbook/01_Evidence/1.1_from-cv-to-sop.md) |
| 几段经历方向不同，怎么放在一起？ | 比较按时间和按问题组织的两种提纲 | [02 组织研究主线](handbook/02_Narrative/2.1_research-story.md) |
| 未来方向要写多具体？为什么选这所学校？ | 从一个未验证的条件，找到值得了解的论文和训练机会 | [03 未来研究与项目匹配](handbook/03_Fit/3.1_future-and-fit.md) |
| 哪些看似更有力的句子其实说过了头？ | 拆解一句夸大的英文草稿，逐项检查事实和篇幅 | [04 提交前审阅](handbook/04_Review/4.1_final-review.md) |

### 🛠️ Skills · PhD SOP Narrative

一个调用名覆盖四类任务。按你当前的写作进度选择即可。

| 任务 | 准备什么 | 得到什么 |
| --- | --- | --- |
| 梳理与提纲 | CV、项目笔记或论文 | 研究主线、每段的作用、最需要补充的事实 |
| 起草与修改 | 已确认的经历、题目、篇幅或现有草稿 | 英文正文或指定段落，保留个人语气和技术细节 |
| 逐段审阅 | 指定版本的 SOP 与核对材料 | 标出位置、问题、影响和具体改法。只要求审阅时保留原文件 |
| 院校定制 | 本轮题目、目标项目和研究兴趣 | 与具体研究或培养条件相连的 Why Program，核对来源列在正文外 |

[查看完整用法](skills/README.md) · [阅读技能指令](skills/phd-sop-narrative/SKILL.md) · [查看参考资料](skills/phd-sop-narrative/references/)

<a id="quick-start"></a>

## 快速开始

### Claude 网页版与桌面版

[下载最新版安装包](https://github.com/FreyaFrayer/PhD-SOP-Narrative/releases/latest/download/phd-sop-narrative.zip)，保留 ZIP 格式。在 [Claude Plugins](https://claude.ai/plugins) 中选择 **Add → Upload plugin** 并上传。如果侧栏显示 Customize，进入 [Skills](https://claude.ai/customize/skills)，选择 **+ → Create skill → Upload a skill**。启用后即可在对话里请 Claude 使用 PhD SOP Narrative。

### Claude Code

解压同一个 ZIP，将整个 `phd-sop-narrative` 文件夹放入 `~/.claude/skills/`，在 Claude Code 中输入 `/phd-sop-narrative`。如果已从 Claude 账号同步，可以直接调用。

### Codex

把下面这句话发给 Codex。

```text
请用 $skill-installer 安装 https://github.com/FreyaFrayer/PhD-SOP-Narrative/tree/main/skills/phd-sop-narrative
```

安装完成后重启 Codex。在技能菜单中查找 **PhD SOP Narrative**，或直接输入英文调用名。附上准备好的材料后，可以这样开始。

```text
$phd-sop-narrative 请读我的 CV 和项目笔记。先用中文给我一个研究型 PhD SOP 提纲，
说明每段能体现什么研究判断，把需要我确认的动机单独列出来。暂时不用写正文。
```

默认用中文讨论、英文写正文，也可以指定其他语言。手动安装或已装过旧版时，请看[安装说明](skills/README.md)。使用前请核对目标项目对 AI 辅助写作的规定。

## 来源与致谢

- [MIT EECS Communication Lab](https://mitcommlab.mit.edu/eecs/commkit/graduate-school-statement-of-purpose/) 讨论招生读者如何理解经历与项目匹配。[中文导读](skills/phd-sop-narrative/references/mit-eecs-guidance.md)
- [polo 的小红书笔记](skills/phd-sop-narrative/references/source-notes.md)展示了科研经历五问，以及 SOP 和 CV 如何分工。
- [Enyan Zhang 的 Yale SOP](https://enyanz.com/posts/grad-school/yale_sop.pdf) 和[申请回顾](https://enyanz.com/posts/grad-school/)提供了按主题组织经历的例子。[逐段分析](skills/phd-sop-narrative/references/enyan-zhang-case-study.md)

项目的双语手册、技能目录和 README 编排参考了 [HKUSTDial/Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)。申请案例反映个人经历，具体要求以目标项目当前的题目为准。

## 贡献与反馈

欢迎通过 [Issues](https://github.com/FreyaFrayer/PhD-SOP-Narrative/issues) 提出问题，或按[贡献指南](CONTRIBUTING.md)完善例子和译文。请使用虚构或充分匿名的片段，避免公开完整文书、联系方式或私信。

## 使用与许可

© 2026 [FreyaFrayer](https://github.com/FreyaFrayer/PhD-SOP-Narrative) · [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.zh-hans)（署名—非商业性使用—禁止演绎）

本项目的原创内容可以用于个人申请。你可以用自己的 Claude 或 Codex 账号安装技能、私下调整提示词、撰写自己的 SOP。你的申请文书无需为使用本技能而署名。

| 使用场景 | 许可条件 |
| --- | --- |
| 原样分享技能，或将其作为独立作品收录在非商业工具包中 | 允许。请按协议署名，保留版权及许可声明，并提供原作和许可链接 |
| 公开分发翻译、改写或其他改编版 | 本许可不允许，即使免费并署名 |
| 将技能打包销售、用于收费文书服务或其他商业目的 | 本许可不允许 |

**原样分享时的署名示例**

> [PhD SOP Narrative](https://github.com/FreyaFrayer/PhD-SOP-Narrative) © 2026 FreyaFrayer，依 [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) 授权。

[许可全文](LICENSE) · [中文法律文本](https://creativecommons.org/licenses/by-nc-nd/4.0/legalcode.zh-hans) · [第三方资料及许可](NOTICE.md)
