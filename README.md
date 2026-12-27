<div align="center">

# Project Logbook

**Close the chat. Keep the project.**

An add-on ("skill") for folder-based AI assistants, built with **Claude**, **ChatGPT Codex**, and **Google Antigravity** in mind, and readable by any AI app that works in your project folder. It stores your working rules, lasting decisions, current progress and session history in plain text files inside the folder, so every fresh chat can pick up a long research project, report or memo with the same context and workflow.

[What stays in your folder](#what-stays-in-your-folder) | [How it works](#how-it-works) | [Examples](#how-it-looks-in-practice) | [Install and try](#install-and-try) | [Tiếng Việt](README.vi.md)

[![Tests](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml/badge.svg)](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml) [![Release](https://img.shields.io/github/v/release/trongtrd/project-logbook?label=release&color=bf4520)](https://github.com/trongtrd/project-logbook/releases/latest) [![MIT licence](https://img.shields.io/badge/licence-MIT-57606a)](LICENSE)

</div>

<p align="center">
<picture>
  <source media="(max-width: 720px) and (prefers-color-scheme: dark)" srcset="docs/images/story-en-narrow-dark.svg">
  <source media="(max-width: 720px)" srcset="docs/images/story-en-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/story-en-wide-dark.svg">
  <img src="docs/images/story-en-wide-light.svg" alt="Your local or cloud project folder acts as a stable structural foundation across Session 1, Session 2, and Session 3. Each chat session reads AGENTS.md, STATUS.md, and DECISIONS.md at the start, follows project rules while working, and updates progress and session logs at the end so the next session resumes cleanly in the same or another AI app.">
</picture>
</p>

## What stays in your folder

Project Logbook treats your project folder as the stable home of project memory. While your chat threads come and go, six small plain-text files inside the folder keep every agent aligned:

- **`AGENTS.md` (Project rules and session playbook):** Written once during setup and updated only when you change a rule. It records the project goal, deliverables, languages, folder map, strict limits (what an agent must never change, delete or send out) and the exact step-by-step order every agent follows when opening, working in and closing a session.
- **`CLAUDE.md` (One-line bridge for Claude):** Holds only the single line `@AGENTS.md`, ensuring Claude reads the exact same shared rules as Codex, Antigravity and other folder-based AI apps.
- **`00_admin/STATUS.md` (Live project snapshot):** Rewritten at the end of every session so it always reflects what is true right now rather than piling up old history. It lists current working files and drafts, the exact next steps (with which files to read for each step), open questions waiting for your decision and items waiting on other people.
- **`00_admin/DECISIONS.md` (Lasting decisions you approved):** Records only decisions you made that later sessions must keep following, together with your reason and date (for example sample rules, terminology or cutoff dates). When a decision changes, the old wording moves to `00_admin/archive/` so agents never confuse outdated choices with active ones.
- **`00_admin/sessions/` (Short session logs and template):** Contains `_template.md` plus one brief timestamped note for each session that modifies project files. Each note records whether the session is `open` or `closed`, which task ran, which files changed, what was checked or left unchecked, what failed and whether any files were edited outside an AI chat.
- **`00_admin/check.py` (Read-only safety check script):** A small Python 3.8+ script that reads your folder and never modifies files. At the start and end of a session, the script checks for still-open session notes, files saved after the latest note, common cloud-sync conflict copies, oversized records and damaged accented characters on Windows.

Only the `00_admin` folder is fixed. All other folders depend on your project (for instance design, raw data, analysis and reports for a survey, or sources, style guides, drafts and reviews for an industry report) and are created only when their first file arrives.

Everything is plain text. You do not need an extra account, server, background process or Git. Because your AI app may send files it reads to its provider, review your institution's data rules before opening confidential material.

## Why long research projects lose momentum across AI chats

Research papers, surveys and reports unfold over weeks across dozens of separate chat threads, not inside one conversation. Without shared folder records, four problems keep coming back:

- 🔁 **Repetitive manual handoffs:** Long chats consume more tokens and slow down, so you proactively close them and end up writing the same "summarize our context, key files, progress, and next steps for a fresh chat" prompt over and over.
- 🧭 **Context drift across sessions:** Every fresh chat remembers some details and forgets others, forcing you to repeat scope rules, methodology choices or folder conventions.
- 🔀 **Usage limits forcing an AI switch:** When one subscription hits its quota and you switch to another AI app mid-project, the new agent starts blank and you waste time re-teaching the folder layout, rules and current status from scratch.
- ✍️ **Manual edits and unfinished chats:** You revise a draft or spreadsheet directly between chats (or an earlier chat stops halfway), and the next chat works from stale assumptions or overwrites your changes.

Project Logbook removes that friction by moving project memory out of temporary chat windows and into the folder records listed above. The folder structure stays stable while details evolve session by session.

## How it works

<p align="center">
<picture>
  <source media="(max-width: 720px) and (prefers-color-scheme: dark)" srcset="docs/images/session-en-narrow-dark.svg">
  <source media="(max-width: 720px)" srcset="docs/images/session-en-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/session-en-wide-dark.svg">
  <img src="docs/images/session-en-wide-light.svg" alt="Run project-logbook setup once to agree on folders and rules. Every day, chat normally without calling the skill: agents open and recover context while checking for outside edits or unfinished sessions, log work before editing, and close cleanly with updated next steps so the next chat resumes right away. Run project-logbook check anytime to audit or upgrade rules.">
</picture>
</p>

Project Logbook is **one skill with two commands** (`setup` and `check`). You do not need any skill command to open or close everyday chat sessions:

| Stage | What you say | What happens |
|---|---|---|
| **Once, at the start** | `project-logbook setup` | The agent inspects your folder, asks up to two short rounds of questions and proposes folders and rules. It waits for your approval before creating or changing files. |
| **Opening a new chat** | *"Let's continue."* or your next task (no skill command) | Folder-based AI apps load `AGENTS.md` automatically. That file instructs the agent to run the check and read `STATUS.md`, `DECISIONS.md` and the latest session note before acting. Say *"Let's continue."* to review status and wait, or give a specific task to proceed within your limits. (If an app skips auto-loading, say *"Read AGENTS.md and let's continue."*) |
| **Closing a chat** | Nothing when done, or *"Close the session."* when stopping early | `AGENTS.md` instructs the agent to close its session note and rewrite `STATUS.md` automatically when your task finishes, and also whenever you say *"Close the session."* to wrap up a long chat. Because `STATUS.md` already lists the next step and files to read, you do not need to write a starter prompt for the next chat. |
| **Anytime later** | `project-logbook check` | Reviews any project (even one started without this skill) for conflicting deadlines, completed tasks still listed as open, unapproved decisions or newer rule versions, then asks before making repairs. |

## How it looks in practice

The two walkthroughs below are **invented examples** showing exact prompts across two connected chat sessions so you can see how the skill and folder records work together. For a recorded agent session with downloadable drafts (`v1`-`v3`) and the full transcript, see the [library survey example](examples).

### Example 1: Multi-stage survey and data analysis (collection to publication)

A six-month provincial survey moves from questionnaire design and raw data collection to cleaning, index construction and final publication.

- **Session 1 (Setting up and completing the first analysis stage):**
  - **Opening prompt:** `project-logbook setup`
    The agent inspects the folder, asks two short rounds of questions and waits for your approval before creating `AGENTS.md`, `STATUS.md`, `DECISIONS.md` and `00_admin/`. You approve keeping raw survey files in `02_data_raw` read-only. You then work together to clean the test dataset and settle the sample weighting rule.
  - **Closing prompt (when the chat grows long):** *"We have finalized the weighting rule and finished cleaning the test file. This chat is getting long, so please close the session."*
    The agent records the approved weighting rule in `DECISIONS.md`, updates `STATUS.md` with the current cleaned file and next step (calculating index scores), closes the session note and runs `check.py`.
- **Session 2 (Picking up days later, or in a different AI app after hitting a usage limit):**
  - **Opening prompt:** *"Let's continue."* (Or *"Read AGENTS.md and let's continue."* if the app does not load `AGENTS.md` automatically.)
    The fresh agent reads the folder records, confirms the weighting rule and read-only limit on `02_data_raw`, flags any spreadsheet you edited yourself between sessions and proposes starting the index calculation while waiting for your confirmation.
  - **Closing prompt:** When the index tables finish, the agent closes its note and updates `STATUS.md` automatically to point to drafting the findings chapter (or you say *"Close the session."* whenever you want to pause early).

### Example 2: Multi-chapter industry report (research, drafting and review)

A two-month sector report combines background desk research, interviews, multi-chapter drafting, consistent terminology and multiple review rounds.

- **Session 1 (Drafting Chapter 2 and pausing cleanly mid-chapter):**
  - **Opening prompt:** *"Draft Chapter 2 on market trends using our approved outline, keeping our publication cutoff date and terminology rules."*
    The agent reads `AGENTS.md`, `STATUS.md` and `DECISIONS.md`, opens a new session note before editing, follows the stored cutoff date and terminology choices and saves Chapter 2 as a new draft file without overwriting earlier versions.
  - **Closing prompt (stopping before finishing the whole chapter):** *"Let's stop after section 2.2 and close the session."*
    The agent saves section 2.2, lists unverified figures under `Not checked` in the session note, rewrites `STATUS.md` so section 2.3 is the next step and sets the note to `closed`.
- **Session 2 (Returning after editing section 2.1 yourself in Word):**
  - **Opening prompt:** *"Finish section 2.3 of Chapter 2."*
    The fresh agent runs `check.py`, spots that you saved changes to the Chapter 2 draft after Session 1 closed, keeps your manual edits in a new draft version, writes section 2.3 under the same cutoff and terminology rules and closes its session note automatically once done.

## Install and try

Use an AI app that can read and edit the **same project folder** across sessions. If you are trying Project Logbook for the first time, test it on a small invented folder first.

### 1. Install the skill

Choose the option that matches how you work:

- **Claude Code (or Claude Desktop Code tab):** Paste this in a chat and review the permissions it requests:

```text
Install project-logbook for all my projects from
https://github.com/trongtrd/project-logbook
```

- **Codex, Claude Code, or both via terminal:** With [Node.js](https://nodejs.org) 22.20 or later, open Command Prompt on Windows (use Command Prompt if PowerShell blocks `npx`) or Terminal on macOS and run:

```bash
npx skills add trongtrd/project-logbook -g
```

- **Google Antigravity or manual install (no terminal required):** Download [project-logbook.zip](https://github.com/trongtrd/project-logbook/releases/latest/download/project-logbook.zip) from the latest release, unzip it and place the `project-logbook` folder (containing `SKILL.md`, without an extra nested folder) in your app's skills folder below. Note that the latest release ZIP can differ from an unreleased branch.

| App | Skills folder or install method |
|---|---|
| **Claude Code**, Claude Desktop (Code tab) | `~/.claude/skills/` |
| **Codex**, ChatGPT Desktop with Codex | `~/.agents/skills/` |
| **[Google Antigravity](https://antigravity.google/docs/customization-discovery/)** | `~/.agents/skills/` or `~/.gemini/config/skills/` |
| Cowork, claude.ai | [Upload the ZIP](https://support.claude.com/en/articles/12512180-use-skills-in-claude) (verify persistent folder access first) |

<details>
<summary>How to open <code>~</code> (your home folder) on Windows or macOS</summary>

Create any missing folders in the path above. `~` means your user home folder:
- **Windows:** Open File Explorer, type `%USERPROFILE%` into the address bar and press Enter.
- **macOS:** Open Finder, press **Command + Shift + G**, paste the path and press Return.

Confirm that the path ends with `skills/project-logbook/SKILL.md` (not a duplicated folder like `project-logbook/project-logbook/SKILL.md`).

</details>

### 2. Verify and set up a project

1. **Restart your AI app**, open your project's top folder in a new chat and ask:
   > *"Which project-logbook commands are available? Read the skill and tell me its version without changing files."*
   Expect `setup` and `check`.
2. **Run setup:** Type `project-logbook setup`. Review the proposed languages, folders, protected originals and approval limits before saying yes. If an agent starts writing before you approve, stop it and inspect what changed.

### 3. Test continuity in a fresh chat (or another AI app)

Reopen the same top project folder in a brand-new chat (or in a second AI app) and ask:
> *"What is this project, what must you never do here, what comes next, and which files told you?"*

Compare the answer with the plan you approved.

## What it can and cannot reliably do

**What it helps with:**
- Gives every fresh chat (across Claude, Codex, Antigravity or another folder-based app) one concise starting point (`AGENTS.md` -> `STATUS.md` -> `DECISIONS.md` -> latest note).
- Uses a read-only check script to flag unfinished (`open`) sessions, files saved after the latest note, common cloud-sync conflict copies and damaged accented characters on Windows.
- Keeps records short via character limits so notes do not turn into an unreadable wall of text.

**Limits to know before relying on it:**
- **Rules guide agents; they cannot enforce compliance or lock files.** Keep only one active editor or chat per document at a time.
- **No automatic data, statistical or legal verification.** Preserving a manual edit is separate from verifying whether a number, calculation or citation is right.
- **Save-time checks have blind spots.** Comparing timestamps can miss deletions, renames or copied files that keep older dates; Git checkouts and cloud sync can trigger false alarms. In 1.2, edits within 60 seconds of a note are flagged as possible outside edits (use `--all` for full path lists).
- **Scoped text and Python checks.** The checker samples text from up to ten recent documents and three notes, skipping hidden folders, configured exclusions and common software library folders; conflict copy names vary by sync service. Without Python 3.8+, the agent can only perform a partial manual review, and if script output lacks `Checked:`, completion is not confirmed.

## Questions

<details>
<summary>Which languages can I use?</summary>

Choose separate languages for conversation, project records and final deliverables. Setup proposes them from your preferences, messages and files, defaulting to English when there are no clues, and you can change them later. Keep technical file names, the four labels `Status:`, `Latest session note:`, `Check skips:`, `Logbook version:` and the values `open`, `closed` and `none` in English so `check.py` can read them reliably.

</details>

<details>
<summary>What if I already have project rules, a running project or app memory?</summary>

You can keep using your app's built-in memory alongside folder records; files in the folder simply travel across apps, computers and colleagues. On an existing folder, `project-logbook setup` reads existing `AGENTS.md`, `CLAUDE.md` or `GEMINI.md` files and shows how it will preserve your instructions before writing. If you only want an audit first, run `project-logbook check`.

</details>

<details>
<summary>How do I update or remove Project Logbook?</summary>

- **Update:** Run `npx skills update project-logbook -g` or replace the skill folder from the latest release ZIP. Then run `project-logbook check` inside each project to review [rule changes](skills/project-logbook/CHANGELOG.md) side by side and approve only what you want.
- **Remove:** Run `npx skills remove project-logbook -g` or delete the skill folder. Existing project folders keep working because each holds its own rules. To retire a logbook from a project, save any decisions or custom rules you want to keep before deleting only the logbook files.

</details>

## Contributing

[Report a problem](https://github.com/trongtrd/project-logbook/issues/new?template=failure.md) in English or Vietnamese. Share what you asked, what happened and what you expected, using invented examples and omitting real names, private paths and project content.

[Contributor guide](CONTRIBUTING.md) | [Trial cases](tests/trials/README.md)

## Licence

[MIT](LICENSE)
