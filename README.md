<div align="center">

# Project Logbook

**Close the chat. Keep the project.**

An add-on ("skill") for folder-based AI assistants—built with **Claude**, **ChatGPT Codex**, and **Google Antigravity** in mind, and readable by any AI app that works in your project folder. It keeps your rules, lasting decisions, current progress and session history in plain text files inside the folder, so a fresh chat can pick up a long paper, policy report or legal memo without losing context or overwriting work you did yourself.

[Get started](#get-started) · [How it works](#how-it-works) · [Research examples](#how-it-looks-in-practice) · [Tiếng Việt](README.vi.md)

[![Tests](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml/badge.svg)](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml) [![Release](https://img.shields.io/github/v/release/trongtrd/project-logbook?label=release&color=bf4520)](https://github.com/trongtrd/project-logbook/releases/latest) [![MIT licence](https://img.shields.io/badge/licence-MIT-57606a)](LICENSE)

</div>

<p align="center">
<picture>
  <source media="(max-width: 720px) and (prefers-color-scheme: dark)" srcset="docs/images/story-en-narrow-dark.svg">
  <source media="(max-width: 720px)" srcset="docs/images/story-en-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/story-en-wide-dark.svg">
  <img src="docs/images/story-en-wide-light.svg" alt="Session 1 in Claude pauses or hits a usage limit with its session note still open. Between chats you edit the draft in Word, Excel or Stata. A fresh session in Codex or Antigravity reads the shared project folder, spots both the open note and your manual edit, asks you to confirm, and saves v3 with your edit kept.">
</picture>
</p>

## Why long research projects break across AI chats

Research papers, policy briefs and legal memos unfold over weeks—not a single chat window. Four frustrations come up again and again:

- **Context drift across sessions:** Every new chat remembers some details and forgets others, forcing you to repeat sample rules, legal cutoffs or folder conventions.
- **Hitting a usage limit and switching AI apps:** When one subscription runs out of quota and you move from Claude to Codex or Google Antigravity mid-project, the new agent starts blind—and you waste time re-teaching the whole project from scratch.
- **Editing files yourself between chats:** You revise a Word draft, update an Excel table or tweak a Stata script directly, and the next AI session works from outdated assumptions or overwrites your changes.
- **Interrupted sessions:** A chat disconnects mid-draft and the next session cannot tell whether another chat is still working or stopped halfway.

**Project Logbook puts project memory in your folder, not inside one chat.** One guided setup creates a few small plain-text records and a read-only check script. After that, you work normally—and any fresh agent that opens the folder follows the same reading order, checks for recent edits or cut-off sessions, and asks before acting on anything unclear.

## How it works

<p align="center">
<picture>
  <source media="(max-width: 720px) and (prefers-color-scheme: dark)" srcset="docs/images/session-en-narrow-dark.svg">
  <source media="(max-width: 720px)" srcset="docs/images/session-en-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/session-en-wide-dark.svg">
  <img src="docs/images/session-en-wide-light.svg" alt="Run project-logbook setup once to agree on folders and rules. Every day, chat normally without calling the skill: agents open and check for outside edits or cut-off sessions, log work before editing, and close with updated next steps so the next chat in Claude, Codex or Antigravity resumes cleanly. Run project-logbook check anytime to audit or upgrade rules.">
</picture>
</p>

Everyday work uses your normal prompts. You only need the skill's two commands when setting up or auditing a project:

| When | What you say | What happens |
|---|---|---|
| **Once, at the start** | `project-logbook setup` | Inspects your folder, asks up to two short rounds of questions and proposes folders and rules. Waits for your approval before creating or changing files. |
| **Every day** | Just ask normally (no skill command) | The project's own `AGENTS.md` takes over. Say *"Let's continue"* and the agent suggests the next step and waits. Give a specific task and it proceeds within your limits after resolving any open session or conflict. Say *"close the session"* when stopping; it should also close records when the task finishes. |
| **Anytime later** | `project-logbook check` | Reviews any project (even one started without this skill) for conflicting deadlines, completed tasks still listed as open, unapproved decisions or newer rule versions, then asks before making repairs. |

## How it looks in practice

The three vignettes below are **invented illustrative scenarios**—not live test runs—showing how folder records help in economics, public policy and law. For an actual recorded agent session with downloadable drafts (`v1`–`v3`) and the full transcript, see the [library survey example](examples).

- **Economics — Empirical paper on minimum wages and employment**
  You decided earlier to exclude firms with fewer than 5 employees and never modify raw files in `02_data_raw`. Between sessions, you drop a revised co-author dataset into the analysis folder and tighten two identification paragraphs in Word. After hitting your usage limit in one app, you open a fresh chat in another and ask: *"Update Table 2 and revise the Results section."* The new agent reads your lasting decision (keeping the ≥5-employee sample), flags the newer dataset and Word file via save times, preserves your Word edits in a new draft version and notes what still needs your statistical check. *(Without records, a fresh chat could quietly include all firms or overwrite your edits.)*
- **Public policy — Municipal healthcare subsidy brief**
  Your records lock in the 2025 fiscal baseline and list one unresolved question in `STATUS.md`: whether migrant workers without local registration are covered under Scenario B. After a ministry meeting, you update the Excel cost table yourself. In a new chat, you ask: *"Draft the Executive Summary for tomorrow's briefing."* The agent spots your newly saved cost spreadsheet and the unresolved coverage question, flagging Scenario B for your decision instead of inventing a policy assumption. *(It tracks your changed files and open questions; it does not independently verify budget calculations.)*
- **Law — Cross-border data-localization memo**
  Your decisions restrict scope to financial-sector obligations enacted before 1 January 2026 and forbid citing draft bills as binding law. An earlier chat disconnected mid-way through the Singapore section, and you later corrected two statutory citations in the Vietnam section in Word. In a fresh chat, you ask: *"Finish the Singapore comparison and add a summary table."* The agent spots the still-open session note and your later Word save, asks you to confirm the earlier chat stopped, preserves your corrected Vietnam citations in a new draft and keeps the January 2026 cutoff. *(It preserves your scope rules and manual edits; it does not verify legal citations on its own.)*

## Get started

Use an AI app that can read and edit the **same project folder** across sessions. If you are trying Project Logbook for the first time, test it on a small invented folder first.

### 1. Install the skill

Choose the option that matches how you work:

- **Claude Code (or Claude Desktop Code tab)** — Paste this in a chat and review the permissions it requests:

```text
Install project-logbook for all my projects from
https://github.com/trongtrd/project-logbook
```

- **Codex, Claude Code, or both via terminal** — With [Node.js](https://nodejs.org) 22.20 or later, open Command Prompt on Windows (use Command Prompt if PowerShell blocks `npx`) or Terminal on macOS and run:

```bash
npx skills add trongtrd/project-logbook -g
```

- **Google Antigravity or manual install (no terminal required)** — Download [project-logbook.zip](https://github.com/trongtrd/project-logbook/releases/latest/download/project-logbook.zip) from the latest release, unzip it, and place the `project-logbook` folder (containing `SKILL.md`, without an extra nested folder) in your app's skills folder below. Note that the latest release ZIP can differ from an unreleased branch.

| App | Skills folder or install method | Current evidence |
|---|---|---|
| **Claude Code**, Claude Desktop (Code tab) | `~/.claude/skills/` | CLI tested on Windows with 1.1 |
| **Codex**, ChatGPT Desktop with Codex | `~/.agents/skills/` | CLI tested on Windows with 1.1; manual record review only in ChatGPT |
| **[Google Antigravity](https://antigravity.google/docs/customization-discovery/)** | `~/.agents/skills/` or `~/.gemini/config/skills/` | Isolated 1.2 subagent checks (`cold` and `story`) on Windows; full workspace discovery and setup still untested |
| Cowork, claude.ai | [Upload the ZIP](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Untested; verify persistent folder access first |

<details>
<summary>How to open <code>~</code> (your home folder) on Windows or macOS</summary>

Create any missing folders in the path above. `~` means your user home folder:
- **Windows:** Open File Explorer, type `%USERPROFILE%` into the address bar and press Enter.
- **macOS:** Open Finder, press **Command + Shift + G**, paste the path and press Return.

Confirm that the path ends with `skills/project-logbook/SKILL.md` (not a duplicated folder like `project-logbook/project-logbook/SKILL.md`).

</details>

### 2. Verify and set up a project

1. **Restart your AI app**, open your project's top folder in a new chat, and ask:
   > *"Which project-logbook commands are available? Read the skill and tell me its version without changing files."*
   Expect `setup` and `check`.
2. **Run setup:** Type `project-logbook setup`. Review the proposed languages, folders, protected originals and approval limits before saying yes. If an agent starts writing before you approve, stop it and inspect what changed.

### 3. Test continuity in a fresh chat (or another AI app)

Reopen the same top project folder in a brand-new chat—or in a second AI app—and ask:
> *"What is this project, what must you never do here, what comes next, and which files told you?"*

Compare the answer with the plan you approved.

## What stays in your folder

| File | Purpose |
|---|---|
| `AGENTS.md` | Project goal, languages, folder map, strict limits and the session reading order |
| `CLAUDE.md` | Single-line pointer (`@AGENTS.md`) so Claude follows the exact same rules |
| `00_admin/STATUS.md` | Current drafts, next steps and open questions (rewritten, never bloated) |
| `00_admin/DECISIONS.md` | Your lasting decisions and why you made them |
| `00_admin/sessions/` | One short note per session that edits files |
| `00_admin/check.py` | Read-only Python 3.8+ script checking records, save times, encoding and sync conflict copies |

Only `00_admin` is fixed. A survey might have folders for design, raw data, analysis and reports; a legal matter might organize sources, memos and filings. Other folders are created only when their first file arrives.

Everything is plain text. No extra account, server, background process or Git is required. Because your AI app may send files it reads to its provider, check your institution's data rules before opening confidential material.

## What it can—and cannot—reliably do

**What it helps with:**
- Gives every fresh chat—across Claude, Codex, Antigravity or another folder-based app—one concise starting point (`AGENTS.md` → `STATUS.md` → `DECISIONS.md` → latest note).
- Uses a read-only check script to flag unfinished (`open`) sessions, files saved after the latest note, common cloud-sync conflict copies and damaged accented characters on Windows.
- Keeps records short via character limits so notes do not turn into an unreadable wall of text.

**Hard limits to know before relying on it:**
- **Rules guide agents; they cannot enforce compliance or lock files.** Keep only one active editor or chat per document at a time.
- **No automatic data, statistical or legal verification.** Keeping a manual edit is separate from verifying whether a number, regression or citation is right.
- **Save-time checks have blind spots.** Comparing timestamps can miss deletions, renames or copied files that keep older dates; Git checkouts and cloud sync can trigger false alarms. In 1.2, edits within 60 seconds of a note are flagged as possible outside edits (use `--all` for full path lists).
- **Scoped text and Python checks.** The checker samples text from up to ten recent documents and three notes, skipping hidden folders, configured exclusions and common software library folders; conflict copy names vary by sync service. Without Python 3.8+, the agent can only perform a partial manual review—and if script output lacks `Checked:`, completion is not confirmed.

**Evidence so far:** In earlier Windows CLI trials on version 1.1, both the logbook and a plain notes file conveyed the next step in 8 of 8 runs; with the logbook the agent waited for approval in 8 of 8 runs vs. 0 of 8 with notes alone (though the logbook explicitly instructed waiting while the plain notes did not, so the trial cannot isolate file structure alone). Automated 1.2 checks cover 49 tests across records, fixtures and upgrades, and isolated 1.2 Antigravity subagent checks passed `cold` and `story` on Windows—but full 1.2 live CLI trials, complete desktop installations, long-term real projects, software projects and multi-computer sync are not yet proven.

[Full test results and earlier failures](tests/RESULTS.md) · [How to repeat the trials](tests/trials/README.md)

## Questions

<details>
<summary>Which languages can I use?</summary>

Choose separate languages for conversation, project records and final deliverables. Setup proposes them from your preferences, messages and files, defaulting to English when there are no clues, and you can change them later. Keep technical file names, the four labels `Status:`, `Latest session note:`, `Check skips:`, `Logbook version:` and the values `open`, `closed` and `none` in English so `check.py` can read them reliably.

</details>

<details>
<summary>What if I already have project rules, a running project or app memory?</summary>

You can keep using your app's built-in memory alongside folder records—files in the folder simply travel across apps, computers and colleagues. On an existing folder, `project-logbook setup` reads existing `AGENTS.md`, `CLAUDE.md` or `GEMINI.md` files and shows how it will preserve your instructions before writing. If you only want an audit first, run `project-logbook check`.

</details>

<details>
<summary>How do I update or remove Project Logbook?</summary>

- **Update:** Run `npx skills update project-logbook -g` or replace the skill folder from the latest release ZIP. Then run `project-logbook check` inside each project to review [rule changes](skills/project-logbook/CHANGELOG.md) side by side and approve only what you want.
- **Remove:** Run `npx skills remove project-logbook -g` or delete the skill folder. Existing project folders keep working because each holds its own rules. To retire a logbook from a project, save any decisions or custom rules you want to keep before deleting only the logbook files.

</details>

## Contributing

[Report a problem](https://github.com/trongtrd/project-logbook/issues/new?template=failure.md) in English or Vietnamese. Share what you asked, what happened and what you expected—using invented examples and omitting real names, private paths and project content.

[Contributor guide](CONTRIBUTING.md) · [Trial cases](tests/trials/README.md)

## Credits

- The interview, in rounds of questions that each carry a recommended answer, follows `grilling` from [Matt Pocock's skills](https://github.com/mattpocock/skills).
- Recording failed attempts follows [project-handoff](https://github.com/davidefornelli/project-handoff-skill), and testing a new setup with a fresh agent follows [project-harness](https://github.com/petar-nauka/project-harness).
- Version numbers with an update check follow [yao-meta-skill](https://github.com/yaojingang/yao-meta-skill), and turning each failure into a test follows [dao-skill](https://github.com/gnipbao/dao-skill).

The test question for the fresh agent is adapted from project-harness, and the rule that facts are the agent's to find while decisions are yours is adapted from `grilling`. All five projects use the MIT licence. No other text and no code was copied.

## Licence

[MIT](LICENSE)
