<div align="center">

# Project Logbook

**Close the chat. Keep the project.**

A skill for Claude Code and Codex that helps you pick up a report, survey or thesis in a new chat. It keeps decisions and next steps in your folder and checks for unfinished sessions and files you edited yourself.

[Get started](#get-started) · [See the example](examples) · [Tiếng Việt](README.vi.md)

[![Tests](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml/badge.svg)](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml) [![Release](https://img.shields.io/github/v/release/trongtrd/project-logbook?label=release&color=bf4520)](https://github.com/trongtrd/project-logbook/releases/latest) [![MIT licence](https://img.shields.io/badge/licence-MIT-57606a)](LICENSE)

</div>

| Tell your agent | What to expect |
|---|---|
| `project-logbook setup` | It looks at your folder, asks up to two rounds of questions and proposes a plan. It waits for your approval before writing. |
| `project-logbook check` | It reviews an existing project for gaps and contradictions, then asks before making repairs. |

## You edited the report between chats

A chat stopped halfway through section 2. You opened the unfinished report in Word and corrected section 1. What happens when you ask a new chat to finish section 2?

<p align="center">
<picture>
  <source media="(max-width: 1200px) and (prefers-color-scheme: dark)" srcset="docs/images/story-en-narrow-dark.svg">
  <source media="(max-width: 1200px)" srcset="docs/images/story-en-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/story-en-wide-dark.svg">
  <img src="docs/images/story-en-wide-light.svg" alt="An interrupted draft, a later Word edit and a new chat that confirms the interruption and preserves the edit in v3.">
</picture>
</p>

In the [library survey example](examples), the agent kept the added funding statement and flagged that it could not verify it. You can [compare all three drafts](examples#compare-the-drafts) and read the full conversation.

## Get started

Use an AI app that can read and edit the **same project folder** across sessions. Start with an invented project if you are trying it for the first time.

**Claude Code** — Ask in a chat, then review the requested permissions.

```text
Install project-logbook for all my projects from
https://github.com/trongtrd/project-logbook
```

**Codex or both tools** — With [Node.js](https://nodejs.org) 22.20 or later, run this in Command Prompt on Windows or Terminal on macOS.

```bash
npx skills add trongtrd/project-logbook -g
```

**Prefer to install without a terminal?** Download [project-logbook.zip](https://github.com/trongtrd/project-logbook/releases/latest/download/project-logbook.zip) from the latest release. Unzip it and put the folder containing `SKILL.md` in the location for your app below. The released version can differ from this branch.

<details>
<summary>Where to put the folder and which apps have been tested</summary>

Create missing folders. `~` means your home folder. On Windows, type `%USERPROFILE%` into File Explorer. On a Mac, use Command + Shift + G in Finder and paste the path.

| App | Location or action | Evidence |
|---|---|---|
| Claude Code, Claude Desktop Code tab | `~/.claude/skills/` | Command line tested on Windows with 1.1 |
| Codex, ChatGPT Desktop with Codex | `~/.agents/skills/` | Command line tested with 1.1. Manual record review in ChatGPT only |
| [Google Antigravity](https://antigravity.google/docs/customization-discovery/) | `~/.agents/skills/` or `~/.gemini/config/skills/` | Documentation only |
| Cowork, claude.ai | [Upload the ZIP](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Untested. Verify persistent folder access first |

</details>

**Verify the installation.** Restart the app. Open your main project folder in a new chat and ask “Which project-logbook commands are available? Read the skill and tell me its version without changing files.” Expect `setup` and `check`. If the skill is missing, check that `skills/project-logbook/SKILL.md` exists without a second nested folder. If PowerShell blocks `npx`, use Command Prompt.

**Set up the project.** Say `project-logbook setup`. Review the languages, folders, original files and permission limits before agreeing. If the agent starts writing before approval, stop it and review what changed.

**Try a fresh chat.** Reopen the project folder and ask “What is this project, what must you never do here, what comes next, and which files told you?” Compare the answer with the plan.

## When it helps

Use it when work lasts many sessions, you switch apps or you edit files yourself. A single note may be enough for a short task or a team with an effective tracking system.

- “Let's continue” asks the agent to suggest a step and wait.
- A specific request lets it proceed within your limits. It should resolve any relevant open session or conflict first.
- Say “close the session” when you stop. The agent should also close the records when it finishes the task.

## What stays in your folder

<p align="center">
<picture>
  <source media="(max-width: 1200px) and (prefers-color-scheme: dark)" srcset="docs/images/session-en-narrow-dark.svg">
  <source media="(max-width: 1200px)" srcset="docs/images/session-en-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/session-en-wide-dark.svg">
  <img src="docs/images/session-en-wide-light.svg" alt="Check the folder, open a note before editing, then close it and update the next step.">
</picture>
</p>

| File | Purpose |
|---|---|
| `AGENTS.md` | Goal, language, folders, limits and reading order |
| `CLAUDE.md` | One line pointing to `AGENTS.md` |
| `00_admin/STATUS.md` | Current products, next steps and open questions |
| `00_admin/DECISIONS.md` | Your lasting decisions and reasons |
| `00_admin/sessions/` | One short note per session that changes files |
| `00_admin/check.py` | Read-only checks of records, file times and possible sync copies |

Only `00_admin` is fixed. A survey might need separate folders for design, raw data, analysis and reports. A course might need materials, participants and logistics. The other folders are created when their first file arrives.

The records are plain text. No extra account, server, background process or Git is required. Your AI app may send what it reads to its provider. Check your data rules before opening confidential material.

## Check an existing project

Say `project-logbook check` even if you started without the skill. The agent compares the rules, status, decisions and recent work. It looks for conflicting deadlines, completed tasks still listed as open and decisions you never made. Review suggested repairs before approving them.

The Python script alone checks technical details. It needs Python 3.8+. Without Python, the agent can make a partial manual review. If the output lacks `Checked:`, the script did not confirm completion.

## Evidence and limits

In an earlier comparison on Windows, both the logbook and an ordinary notes file conveyed the next step in all eight runs. With the logbook the agent waited for an answer in eight runs. With notes alone it waited in none. The logbook explicitly instructed the agent to wait. The notes did not. These small trials compared the whole routines and cannot isolate the effect of the file structure.

[Results and earlier failures](tests/RESULTS.md) · [How to repeat the trials](tests/trials/README.md)

- The published 1.1 trials used invented projects and command-line agents. They do not establish 1.2 performance, complete desktop installation, long-term reliability, software-project use or two-computer sync.
- Rules guide agents. They cannot lock files or enforce approval. Keep one active editor per document.
- File times can miss deletions, renames and older or equal timestamps. Git and sync can create false alarms. In 1.2 edits within a minute are flagged as possible changes. Use `--all` for full path lists.
- The checker samples text from up to ten recent documents and three notes. It skips hidden folders, configured exclusions and common dependency folders. Conflict names vary by service. A clean check cannot certify every document.

## Questions

<details>
<summary>Which languages can I use?</summary>

Choose separate languages for chat, records and deliverables. Setup proposes them from your preferences, messages and files, with English as the fallback. You can change them later. Keep technical names and the labels `Status:`, `Latest session note:`, `Check skips:`, `Logbook version:` and values `open`, `closed` and `none` in English.

</details>

<details>
<summary>What if I already have project rules or app memory?</summary>

You can keep app memory. Files also let a colleague or another app read the plan. Setup should show how it will preserve existing instructions and handle file collisions. Check the proposed changes before approving.

</details>

<details>
<summary>How do I update or remove it?</summary>

Update the installed skill with `npx skills update project-logbook -g` or replace its folder using the release ZIP. Run `project-logbook check` in each project to review the [rule changes](skills/project-logbook/CHANGELOG.md). Approve the changes you want.

Remove the installed skill with `npx skills remove project-logbook -g` or remove its folder. Project records remain. To retire a logbook, save your decisions and restore any prior instructions before removing only the files created for it.

</details>

## Contributing

[Report a problem](https://github.com/trongtrd/project-logbook/issues/new?template=failure.md) in English or Vietnamese. Tell us what you asked, what happened and what you expected. Use invented examples and omit names, private paths and project content.

[Contributor guide](CONTRIBUTING.md) · [Trial cases](tests/trials/README.md)

## Credits

- The interview, in rounds of questions that each carry a recommended answer, follows `grilling` from [Matt Pocock's skills](https://github.com/mattpocock/skills).
- Recording failed attempts follows [project-handoff](https://github.com/davidefornelli/project-handoff-skill), and testing a new setup with a fresh agent follows [project-harness](https://github.com/petar-nauka/project-harness).
- Version numbers with an update check follow [yao-meta-skill](https://github.com/yaojingang/yao-meta-skill), and turning each failure into a test follows [dao-skill](https://github.com/gnipbao/dao-skill).

The test question for the fresh agent is adapted from project-harness, and the rule that facts are the agent's to find while decisions are yours is adapted from `grilling`. All five projects use the MIT licence. No other text and no code was copied.

## Licence

[MIT](LICENSE)
