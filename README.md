<div align="center">

# Project Logbook

**Close the chat. Keep the project.**

An add-on ("skill") for AI apps that work inside your project folder, built with **Claude**, **ChatGPT Codex** and **Google Antigravity** in mind. It keeps your working rules, decisions, current progress and session notes in plain text files in that folder, so every new chat can pick up a long research project, report or memo with the same context and workflow.

[The problem](#why-long-research-projects-lose-momentum-across-ai-chats) | [Running projects](#already-in-the-middle-of-a-project) | [How it works](#how-it-works) | [Example](#a-short-example) | [Install and try](#install-and-try) | [Limits](#limits-to-know-first) | [Tiếng Việt](README.vi.md)

[![Tests](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml/badge.svg)](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml) [![Release](https://img.shields.io/github/v/release/trongtrd/project-logbook?label=release&color=bf4520)](https://github.com/trongtrd/project-logbook/releases/latest) [![MIT licence](https://img.shields.io/badge/licence-MIT-57606a)](LICENSE)

</div>

<p align="center">
<picture>
  <source media="(max-width: 720px) and (prefers-color-scheme: dark)" srcset="docs/images/story-en-narrow-dark.svg">
  <source media="(max-width: 720px)" srcset="docs/images/story-en-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/story-en-wide-dark.svg">
  <img src="docs/images/story-en-wide-light.svg" alt="The project folder on your computer or in the cloud stays the same across Session 1, Session 2 and Session 3. Each chat session reads AGENTS.md, STATUS.md, and DECISIONS.md at the start, follows project rules while working, and updates progress and session logs at the end so the next session resumes cleanly in the same or another AI app.">
</picture>
</p>

## Why long research projects lose momentum across AI chats

A paper, survey or report takes weeks and dozens of separate chats. If nothing is written down in the project folder, four problems keep coming back:

- 🔁 **Repeated handoffs:** Long chats use more tokens and slow down, so you close them. Each time you ask for the same summary of context, key files, progress and next steps to paste into the next chat.
- 🧭 **Context drift:** Every new chat remembers some details and forgets others. You explain the scope, the method and the folder conventions again.
- 🔀 **Switching AI apps at a usage limit:** The second app knows nothing about the project, and you teach it the folders, rules and progress from the beginning.
- ✍️ **Edits and unfinished work between chats:** You revise a draft yourself, or a chat stops halfway. The next chat works from old assumptions or overwrites your changes.

Project Logbook moves the project's memory out of the chat window and into a few short files in the project folder. Any AI app that can read the folder can carry on from there.

## Already in the middle of a project?

You can add the logbook at any point. Type `project-logbook setup` in the project folder as it is.

- **What it adds:** a few record files in `00_admin` and a short part at the top of `AGENTS.md`, which leads every new chat to them. Rules you wrote yourself stay below it, word for word.
- **What it leaves alone:** your folders, file names, drafts, data and scripts. Setup moves, renames and deletes nothing.
- **What you do:** The AI reads your plan, notes and newest drafts. It describes your project and folders as it understands them: what is finished, which files are current, what was decided, what comes next and where two files disagree, for example about a deadline. You correct that picture and answer about four questions, one at a time. Then you approve every new or changed file before anything is written.
- **How to undo it:** First put back the saved copies of your rule files, then delete the new files.

The AI reads at most 15 documents at setup, so it can miss an earlier decision. It tells you what it did not read. [See an example, before and after](examples/running-project.md).

## How it works

<p align="center">
<picture>
  <source media="(max-width: 720px) and (prefers-color-scheme: dark)" srcset="docs/images/session-en-narrow-dark.svg">
  <source media="(max-width: 720px)" srcset="docs/images/session-en-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/session-en-wide-dark.svg">
  <img src="docs/images/session-en-wide-light.svg" alt="Run project-logbook setup once to agree on folders and rules. Every day, chat normally without calling the skill: agents open and recover context while checking for outside edits or unfinished sessions, log work before editing, and close cleanly with updated next steps so the next chat resumes right away. Run project-logbook check anytime to audit or upgrade rules.">
</picture>
</p>

There are two commands, `setup` and `check`. In everyday work you need neither of them: you chat as usual, and the rules in the folder tell the AI how to open and close each session.

| When | What you say | What the AI does |
|---|---|---|
| **Once, at the start or midway** | `project-logbook setup` | Looks through your folder and tells you what it found. Then it asks a few questions, one in each message, always with a suggestion that you can accept with "yes". It shows you a draft and waits for your approval before it creates or changes files. |
| **Opening a chat** | *"Let's continue the project."* or your next task | Reads the project records and looks for unfinished sessions and files changed since the last one. If you only say "continue", it sums up the project, its progress, what is still open and the next step it suggests, then waits for your approval. If you give a task, it tells you in one sentence where the work stands and goes ahead within your limits. |
| **Closing a chat** | Nothing when the task is done, or *"Close the session."* to stop early | Completes its session note and saves the current state. Then it sums up what was done, where the project stands, what is unchecked or still open, and what a new chat can start with. You no longer write a prompt for the next chat. |
| **Anytime** | `project-logbook check` | Reviews the records for conflicting deadlines, finished tasks still listed as open, decisions you never approved and outdated rules. It asks before it repairs anything. It also works on projects started without this skill. |

If your app does not load the rules by itself, open the chat with *"Read AGENTS.md and let's continue the project."*

## A short example

This example is invented. A provincial survey runs for six months, from questionnaire to published report.

**First session: set up the project and clean the data**

- **You:** *"Use `project-logbook setup` to set up the folders and working rules for this project."*
- **The AI** asks its questions, proposes a plan and waits. You approve it, including one firm limit: nobody edits the raw survey files in `02_data_raw`. Together you then clean the test dataset and agree on a rule for the sample weights.
- **You:** *"Close the session."*
- **The AI** records the weighting rule as your decision, notes which cleaned file is current and closes its session note. It ends with a short summary: what was done, where the survey stands and what comes next, the index calculation.

**A few days later, in another AI app because the first one reached its usage limit**

- **You:** *"Let's continue the project."*
- **The AI** sums up the goal and progress of the survey, including the limit on raw data. It points out a spreadsheet you edited yourself in the meantime, suggests starting the index calculation with the agreed weighting rule, and waits for your yes.
- When the index tables are finished, it closes its note without being asked. The next step is now the findings chapter.

Two more examples: [a report with several chapters](examples/industry-report.md), also invented, and [a recorded session](examples) with all three drafts and the full conversation.

## Install and try

You need an AI app that can read and edit the **same project folder** in every session. For a first try, use a small invented folder. Your AI app may send the files it reads to its provider, so check your institution's data rules before you open confidential material.

### 1. Install the skill

Choose one way:

- **Claude Code, or the Code tab of Claude Desktop:** Paste this into a chat and review the permissions it asks for:

```text
Install project-logbook for all my projects from
https://github.com/trongtrd/project-logbook
```

- **claude.ai or Cowork, as a plugin:** Open **Customize > Plugins > Add > Add marketplace**, enter `trongtrd/project-logbook`, select **Sync**, then add the `project-logbook` plugin. First make sure the app can open the same folder in every session.
- **Codex, Claude Code or both, from a terminal:** With [Node.js](https://nodejs.org) 22.20 or later, open Terminal on macOS or Command Prompt on Windows (PowerShell may block `npx`) and run:

```bash
npx skills add trongtrd/project-logbook -g
```

- **Google Antigravity, or by hand without a terminal:** Download [project-logbook.zip](https://github.com/trongtrd/project-logbook/releases/latest/download/project-logbook.zip), unzip it and put the `project-logbook` folder into the skills folder of your app:

| App | Skills folder |
|---|---|
| **Claude Code**, Claude Desktop (Code tab) | `~/.claude/skills/` |
| **Codex**, ChatGPT Desktop with Codex | `~/.agents/skills/` |
| **[Google Antigravity](https://antigravity.google/docs/customization-discovery/)** | `~/.agents/skills/` or `~/.gemini/config/skills/` |
| Cowork, claude.ai | Add the plugin as above, or [upload the ZIP](https://support.claude.com/en/articles/12512180-use-skills-in-claude). First make sure the app can open the same folder in every session. |

<details>
<summary>Where is <code>~</code> on Windows and macOS?</summary>

`~` is your home folder. Create any folder in the path that does not exist yet.

- **Windows:** Open File Explorer, type `%USERPROFILE%` into the address bar and press Enter.
- **macOS:** Open Finder, press **Command + Shift + G**, paste the path and press Return.

The path must end with `skills/project-logbook/SKILL.md`, not with a doubled folder such as `project-logbook/project-logbook/SKILL.md`.

</details>

### 2. Set up a project

1. **Restart your AI app**, open the top folder of your project in a new chat and ask:
   > *"Which project-logbook commands are available? Read the skill and tell me its version without changing files."*

   The answer should name `setup` and `check`.
2. **Type `project-logbook setup`.** Review the languages, folders, protected originals and approval limits it proposes before you say yes. If the AI starts writing before you approve, stop it and look at what changed.

### 3. Test it in a new chat

Open the same folder in a new chat, or in a second AI app, and ask:
> *"What is this project, what must you never do here, what comes next, and which files told you?"*

Compare the answer with the plan you approved.

## What stays in your folder

| File or folder | What it holds |
|---|---|
| `AGENTS.md` | The goal, folders, limits and working steps that every AI follows. It changes only when you change a rule. |
| `CLAUDE.md` | One line, `@AGENTS.md`, so that Claude reads the same rules. |
| `00_admin/STATUS.md` | Where the project stands now: current files, next steps, open questions. Rewritten, not extended. |
| `00_admin/DECISIONS.md` | Decisions you made that still apply, with the reason and date. |
| `00_admin/sessions/` | One short note for each session that changed files: what was done, checked and left open. |
| `00_admin/check.py` | A small script that looks for unfinished sessions and files changed since the last note. It only reads. |
| `00_admin/SESSIONS.md` | Only in projects that were already under way: the working steps for each session. `AGENTS.md` then holds your own rules and leads to this file. |
| `.codex/config.toml` | Only if your rule file is longer than 32 KB: one line that lets Codex load all of it. |

Only `00_admin` is fixed. In a new project, the other folders depend on your work and appear when their first file arrives. In a running project, your folders stay as they are. You need no extra account, server or Git.

## Limits to know first

- **Rules guide an AI, but they cannot force it or lock a file.** Let only one person or chat edit a document at a time.
- **It does not check your facts.** Keeping an edit you made is one thing. Whether a number, calculation or citation is right is still for you to verify.
- **The check can miss a change or raise a false alarm,** because it mainly compares the times at which files were saved.

<details>
<summary>Technical details of the check</summary>

- **Python:** The script needs Python 3.8 or later. Without it, the AI can only do part of the check by hand. If the output has no line that starts with `Checked:`, the check did not run to the end.
- **Save times:** The script can miss deleted or renamed files and copies that keep an older date. Git and cloud sync can cause false alarms. Since version 1.2, files saved within 60 seconds of the latest note are listed as possible outside edits. Add `--all` to see every path.
- **What else it looks for:** common conflict copies made by cloud sync, records that have grown too long, and accented letters damaged on Windows. Sync services name their conflict copies differently, so some can be missed.
- **What it skips:** It samples text from up to ten recent documents and three session notes. It leaves out hidden folders, folders you excluded and common software library folders.

</details>

## Questions

<details>
<summary>Which languages can I use?</summary>

You can choose different languages for the conversation, the project records and the final products, and change them later. Setup suggests them from your preferences, messages and files, and uses English when there are no clues. File names, the four labels `Status:`, `Latest session note:`, `Check skips:`, `Logbook version:` and the values `open`, `closed` and `none` stay in English so that `check.py` can read them.

</details>

<details>
<summary>What if I already have project rules, a running project or app memory?</summary>

You can keep using your app's own memory. The files in the folder add something it lacks: they travel to other apps, computers and colleagues. In a [running project](#already-in-the-middle-of-a-project), `project-logbook setup` keeps the rules in your `AGENTS.md` and `CLAUDE.md` word for word. If one of them contradicts a logbook rule, it shows you both, and yours wins unless you decide otherwise. If you only want a review, run `project-logbook check`.

</details>

<details>
<summary>How do I update or remove Project Logbook?</summary>

- **Update:** Run `npx skills update project-logbook -g`, or replace the skill folder with the one from the latest ZIP. Then run `project-logbook check` in each project. It shows the [rule changes](skills/project-logbook/CHANGELOG.md) side by side, and you approve only those you want.
- **Remove:** Run `npx skills remove project-logbook -g`, or delete the skill folder. Your projects keep working, because each one holds its own rules. To remove the logbook from a project as well, first save the decisions and rules you want to keep, then delete only the logbook files.

</details>

## Contributing

[Report a problem](https://github.com/trongtrd/project-logbook/issues/new?template=failure.md) in English or Vietnamese. Tell us what you asked, what happened and what you expected. Use invented examples and leave out real names, private paths and project content.

[Contributor guide](CONTRIBUTING.md) | [Trial cases](tests/trials/README.md)

## Licence

[MIT](LICENSE)
