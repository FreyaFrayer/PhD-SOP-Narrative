# Using PhD SOP Narrative

[中文](README.md) · [Home](../README.en.md) · [Skill instructions](phd-sop-narrative/SKILL.md)

[CC BY-NC-ND 4.0](phd-sop-narrative/LICENSE) allows private adaptation and sharing unchanged copies with appropriate credit for noncommercial purposes. It does not authorize commercial use or public sharing of adaptations. [See the example credit](../README.en.md#use-and-licensing).

## Installation and updates

**Claude** · [Download the latest ZIP](https://github.com/FreyaFrayer/PhD-SOP-Narrative/releases/latest/download/phd-sop-narrative.zip) and upload it directly to Claude. For Claude Code, extract the skill folder into `~/.claude/skills/`. [Installation steps](../README.en.md#quick-start)

**Codex** · Send this request in Codex.

```text
Use $skill-installer to install https://github.com/FreyaFrayer/PhD-SOP-Narrative/tree/main/skills/phd-sop-narrative
```

For manual installation, download the repository and copy the entire [phd-sop-narrative](phd-sop-narrative/) directory into your Codex skills folder, usually `~/.codex/skills/`. For other Agent Skills clients, follow the client’s folder conventions. Keep `agents/` and `references/` together with the entry file. The handbook and repository checks are optional for users.

If you already have a copy, move it to a backup location outside the skills directory before installing the update. Restart Codex and look for **PhD SOP Narrative** or type `$phd-sop-narrative`.

## Choose a starting point

Attach only what the task needs. Give the exact prompt and length limit, and identify the current draft. Remove contact details, student IDs, application numbers and unrelated private material. Ask for feedback in English if you prefer it to the default Chinese.

### Finding the research question

```text
$phd-sop-narrative Read these two course reports and my CV. Compare a chronological
outline with one organized by research question. Use only connections supported
by the materials. Identify one motivation I should clarify. Reply in English.
```

Choose the outline that best explains your decisions. [Chapter 2](../handbook-en/02_Narrative/2.1_research-story.md)

### Revising one paragraph

```text
$phd-sop-narrative Revise only paragraph two. Preserve why I chose this evaluation
and how our team divided the work. Keep it within 130 English words.
Give the final word count and explain how you counted.
```

Flag any facts or wording you want to keep. [Chapter 1](../handbook-en/01_Evidence/1.1_from-cv-to-sop.md)

### Getting feedback without edits

```text
$phd-sop-narrative Review my SOP against the CV and experiment report.
Leave the files untouched. Start with the most serious credibility issue.
Explain in English what a reader might misunderstand and what I should verify or revise.
```

Check attribution, experimental scope, publication status and transitions. [Chapter 4](../handbook-en/04_Review/4.1_final-review.md)

### Applying to another program

```text
$phd-sop-narrative Adapt the final two paragraphs to the attached prompt.
Verify faculty connections using the program website and original papers.
Keep sources outside the essay and omit unverified claims.
```

Include the program, links and complete portal instructions. Provide relevant excerpts when online access is limited. [Chapter 3](../handbook-en/03_Fit/3.1_future-and-fit.md)

## Scope

The skill focuses on research PhD statements. It checks the CV for consistency. CV formatting, personal history statements and full research proposals are separate tasks. Study how public examples develop an argument while keeping the experiences and voice your own.
