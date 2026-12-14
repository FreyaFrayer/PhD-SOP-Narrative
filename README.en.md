<div align="center">
  <img src="assets/icon.svg" alt="A singing bird with a pencil for a tail on an open book" width="232">
</div>

# PhD SOP Narrative · How did you find your research question?

English · [中文](README.md)

<p align="center">
  <a href="https://github.com/FreyaFrayer/PhD-SOP-Narrative/stargazers"><img src="https://img.shields.io/github/stars/FreyaFrayer/PhD-SOP-Narrative?style=flat-square&amp;logo=github" alt="GitHub stars"></a>
  <a href="https://github.com/FreyaFrayer/PhD-SOP-Narrative/forks"><img src="https://img.shields.io/github/forks/FreyaFrayer/PhD-SOP-Narrative?style=flat-square&amp;logo=github" alt="GitHub forks"></a>
  <a href="skills/phd-sop-narrative/SKILL.md"><img src="https://img.shields.io/badge/Agent_Skill-phd--sop--narrative-117D78?style=flat-square" alt="Agent Skill"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-CC%20BY--NC--ND%204.0-17756F?style=flat-square" alt="CC BY-NC-ND 4.0"></a>
</p>

<p align="center">
  <a href="https://github.com/FreyaFrayer/PhD-SOP-Narrative/releases/latest/download/phd-sop-narrative.zip"><img src="assets/download-claude.svg" width="244" height="44" alt="Download the latest Claude skill (ZIP)"></a>
</p>

**A bilingual writing handbook and an installable AI skill for research PhD applicants.** Start with a line from your CV, explain how your interests developed, and draft a Statement of Purpose (SOP) that answers a specific program’s questions.

[Start reading](handbook-en/01_Evidence/1.1_from-cv-to-sop.md) · [Install the skill](#quick-start) · [Try a prompt](skills/README.en.md) · [Check your final draft](handbook-en/04_Review/4.1_final-review.md)

## 📰 News

- **2026-12-14**　First release. Four chapters follow one course project from the first outline through program fit and final review. [Changelog](CHANGELOG.md)

## Why this project?

Your CV already lists your projects, methods and results. What else can your statement tell a reader?

Imagine that your team built a birdsong classifier. You checked how the team split the data and reran the evaluation. One line on your CV covers both tasks.

> Audited the data split for a team project on birdsong classification and reran the evaluation with entire recordings held out for testing.

The reader still has a question. **What did you notice that made you decide to rerun the evaluation?**

> When I checked how we had split the audio clips, I found that clips from the same recording appeared in both the training and test sets. Two clips could share background sounds even if they contained different calls. To test our classifier on recordings it had never encountered, I grouped clips by recording and reran the evaluation.

You can now measure performance on **new recordings**. But if the recordings came from familiar places, would the classifier still recognize calls at **new sites**? Your decision about how to split the data gives the reader a reason to care about that question.

This example is fictional. [Chapter 3](handbook-en/03_Fit/3.1_future-and-fit.md) takes the question into a future research paragraph and looks at how to tell whether a lab could help answer it.

## Project structure

Read the handbook on its own or use the skill with your draft, CV and research notes. Both help you check that you can explain and support each claim in your statement.

```text
PhD-SOP-Narrative/
├── README.md · README.en.md
├── handbook/                         Chinese handbook
├── handbook-en/                      English handbook
│   ├── 01_Evidence/                  Choosing material from your CV
│   ├── 02_Narrative/                 How your research interests developed
│   ├── 03_Fit/                       Future research and program fit
│   └── 04_Review/                    Review and submission checks
├── skills/
│   ├── README.md · README.en.md      Usage guide and prompts
│   └── phd-sop-narrative/            Install this directory
│       ├── SKILL.md                  Skill instructions
│       ├── agents/openai.yaml        Codex name and description
│       └── references/               Writing guidance and source notes
├── assets/                           Project artwork
└── scripts/                          Documentation and skill checks
```

### 📖 Handbook

| A question you might have | What you will practice | Chapter |
| --- | --- | --- |
| Is a course project worth including? | Identify a decision you made and distinguish your work from the team’s. | [01 Choosing evidence](handbook-en/01_Evidence/1.1_from-cv-to-sop.md) |
| How do I connect projects in different areas? | Compare a chronological outline with one organized around questions. | [02 Building a research story](handbook-en/02_Narrative/2.1_research-story.md) |
| How specific should I be about the future? Why this school? | Start with an untested condition and find relevant research or training. | [03 Future research and fit](handbook-en/03_Fit/3.1_future-and-fit.md) |
| Which claims might go too far? | Examine one overstated sentence and check facts and length. | [04 Final review](handbook-en/04_Review/4.1_final-review.md) |

### 🛠️ Skills · PhD SOP Narrative

Use the same skill at any of these stages.

| Task | What to provide | What to expect |
| --- | --- | --- |
| Outline | CV, project notes or papers | A central question, each paragraph’s purpose and key facts to clarify |
| Draft or revise | Confirmed experience, prompt, limit or current draft | An English statement or the passage you requested, in your voice |
| Review | Chosen draft and supporting evidence | Passage, issue, consequence and suggested fix. Review alone leaves your files untouched |
| Tailor | Current prompt, program and interests | Specific links between your questions and the program, with sources outside the essay |

[Usage guide](skills/README.en.md) · [Skill instructions](skills/phd-sop-narrative/SKILL.md) · [Detailed notes in Chinese](skills/phd-sop-narrative/references/)

<a id="quick-start"></a>

## Quick start

### Claude web and desktop

[Download the latest skill ZIP](https://github.com/FreyaFrayer/PhD-SOP-Narrative/releases/latest/download/phd-sop-narrative.zip) and leave it zipped. In [Claude Plugins](https://claude.ai/plugins), select **Add → Upload plugin** and upload the file. If your sidebar shows Customize, go to [Skills](https://claude.ai/customize/skills) and select **+ → Create skill → Upload a skill**. Enable it and ask Claude to use PhD SOP Narrative in a chat.

### Claude Code

Extract the same ZIP and copy the entire `phd-sop-narrative` folder into `~/.claude/skills/`. Invoke it with `/phd-sop-narrative`. If the skill has synced from your Claude account, skip the manual installation.

### Codex

Paste this request into Codex.

```text
Use $skill-installer to install https://github.com/FreyaFrayer/PhD-SOP-Narrative/tree/main/skills/phd-sop-narrative
```

Restart Codex after installation. Select **PhD SOP Narrative** or type the command below with your materials attached.

```text
$phd-sop-narrative Read my CV and project notes. Reply in English.
Outline my PhD SOP and identify the research decision each paragraph could show.
List any motives I need to confirm. Hold off on drafting the statement.
```

The skill defaults to discussion in Chinese and application prose in English. You can specify either language independently. See the [installation guide](skills/README.en.md) for manual installation and updates. Check each program’s policy on AI assistance before use.

## Sources and acknowledgments

- [MIT EECS Communication Lab](https://mitcommlab.mit.edu/eecs/commkit/graduate-school-statement-of-purpose/) discusses how faculty assess preparation and program fit. [Source notes](skills/phd-sop-narrative/references/mit-eecs-guidance.md)
- [polo’s Xiaohongshu essay](skills/phd-sop-narrative/references/source-notes.md) offers five questions for unpacking an experience and explains how the SOP complements the CV.
- [Enyan Zhang’s Yale SOP](https://enyanz.com/posts/grad-school/yale_sop.pdf) and [retrospective](https://enyanz.com/posts/grad-school/) illustrate how several research themes can serve one goal. [Case study](skills/phd-sop-narrative/references/enyan-zhang-case-study.md)

[HKUSTDial/Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills) inspired the bilingual handbooks, skill directory and README layout. Individual accounts reflect their authors’ experience. Follow the current program prompt.

## Contributing and feedback

Open an [issue](https://github.com/FreyaFrayer/PhD-SOP-Narrative/issues) or see the [contributing guide](CONTRIBUTING.md). Please use fictional or thoroughly anonymized excerpts. Keep full applications, contact information and correspondence private.

## Use and licensing

© 2026 [FreyaFrayer](https://github.com/FreyaFrayer/PhD-SOP-Narrative) · [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) (Attribution-NonCommercial-NoDerivatives 4.0 International)

The license covers this project's original materials. You may install the skill in your own Claude or Codex account, adjust the prompts privately and write your own SOP. Using the skill does not require you to credit it in your statement.

| Use | Terms |
| --- | --- |
| Share the original skill or include it as a separate, unmodified work in a noncommercial collection | Permitted with appropriate credit. Retain copyright and license notices and link to the original work and license |
| Publicly distribute a translation, rewrite or other adaptation | Outside this license, even when free and credited |
| Sell the skill, use it for a paid essay service or otherwise use it commercially | Outside this license |

**Example credit for an unchanged copy**

> [PhD SOP Narrative](https://github.com/FreyaFrayer/PhD-SOP-Narrative) © 2026 FreyaFrayer, licensed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).

[Full license](LICENSE) · [Third-party materials and terms](NOTICE.md)
