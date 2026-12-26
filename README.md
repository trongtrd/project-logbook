<div align="center">

# Project Logbook

**Close the chat. Keep the project.**

A skill, which is an add-on for AI agents, for Claude Code and Codex. It keeps the state of a long project, such as a survey, a report or a thesis, in a few short files in your own folder. A new chat then knows what was decided, what is half done and what comes next.

[![Tests](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml/badge.svg)](https://github.com/trongtrd/project-logbook/actions/workflows/tests.yml) [![Release](https://img.shields.io/github/v/release/trongtrd/project-logbook?label=release&color=bf4520)](https://github.com/trongtrd/project-logbook/releases/latest) [![MIT licence](https://img.shields.io/badge/licence-MIT-57606a)](LICENSE)

[Install](#install) · [When to use it](#when-to-use-it) · [What you get](#what-you-get) · [Tests and limits](#tests-and-limits) · [Questions](#questions)

[Đọc bằng tiếng Việt](README.vi.md)

</div>

<p align="center">
<picture>
  <source media="(max-width: 1200px) and (prefers-color-scheme: dark)" srcset="docs/images/story-en-narrow-dark.svg">
  <source media="(max-width: 1200px)" srcset="docs/images/story-en-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/story-en-wide-dark.svg">
  <img src="docs/images/story-en-wide-light.svg" alt="One project over one week. Monday: you ask Claude to set up the project, and it writes the folders and rules after your yes. Wednesday: the app closes in the middle of a sentence, and the session note stays open. Thursday: you edit the report in Word with no AI app open. Friday: you ask Codex to finish the section. It runs the check, finds the open note and your edit, asks whether the other session is still running, keeps your edit and saves the finished section as report_v3.docx.">
</picture>
</p>

In 8 of 8 small tests, a new chat knew the planned next step and waited for an answer before it changed any file. With one ordinary notes file it knew the step too, but it changed files without asking, in 8 of 8. [How we tested](#tests-and-limits)

## Install

**In Claude Code**, or the Code tab of Claude Desktop, type this and approve the steps it asks about:

```text
Install the skill project-logbook from https://github.com/trongtrd/project-logbook for all my projects.
```

**For Codex, or for both apps at once**, open Command Prompt on Windows or Terminal on a Mac. With [Node.js](https://nodejs.org) 22.20 or later, run:

```bash
npx skills add trongtrd/project-logbook -g
```

Then start a new chat, choose the main folder of your project, and type:

```text
project-logbook setup
```

The agent looks at what is already there, asks at most two short rounds of questions, and shows you the draft. Its rule is to write nothing until you say yes. After that you no longer need the skill for daily work, because the project carries its own rules.

<details>
<summary><b>Install by hand, or in another app</b></summary>

<br>

Download [project-logbook.zip](https://github.com/trongtrd/project-logbook/releases/latest/download/project-logbook.zip), unzip it, and move the folder `project-logbook` to the place in the table. Create the folders that do not exist yet. On a Mac, press Command + Shift + full stop in Finder to see hidden folders. `~` is your own user folder, such as `C:\Users\Ann` or `/Users/ann`.

| App | Where it goes | Tested |
|---|---|---|
| Claude Code, Claude Desktop (Code tab) | `~/.claude/skills/` | the command-line version |
| Codex, ChatGPT Desktop (Codex) | `~/.agents/skills/` | the command-line version |
| Google Antigravity | `~/.agents/skills/` or `~/.gemini/config/skills/` | no |
| Claude Desktop (Cowork), claude.ai | [Upload the zip file](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | no |

You should end up with `skills/project-logbook/SKILL.md`. Restart the app if it does not find the skill. The check script needs Python 3.8 or later. Without Python, the agent makes the same checks by hand.

</details>

## When to use it

It was made for work that lives in a folder of documents, data and drafts, such as a survey, a report, a thesis, a course or a grant application.

Planning skills keep a coding task on track. This one is for folders that you also work in yourself. Before the agent starts, it looks for files that you have edited and for sessions that were cut off, and it asks you when something is unclear. It does this with written rules and one small script. Nothing runs by itself in the background.

| What goes wrong in a long project | What the logbook does about it |
|---|---|
| Every new chat starts from zero, and you explain the project again. | Every agent starts at `AGENTS.md` and follows one reading order. `STATUS.md` names the next step and the files it needs. |
| A session stops halfway and nobody notices. | Its note stays marked `open`. The next session finds it and asks you before touching the same files. |
| You edit a file in Word between sessions, and the agent builds on the old version. | The check lists the files that were saved after the last session note. Your version counts as the newest. |
| A decision from week one is forgotten by week three. | `DECISIONS.md` keeps the decisions you made, with your reason. |
| The notes grow until reading them is a job of its own. | The records have size limits, and the check says when one that agents read is too long. |

**Leave it out** when the work fits in one or two chats, when your team already tracks it in an issue tracker, or when you want an agent that simply carries on: one notes file is enough for that.

## How a session runs

<p align="center">
<picture>
  <source media="(max-width: 1200px) and (prefers-color-scheme: dark)" srcset="docs/images/session-en-narrow-dark.svg">
  <source media="(max-width: 1200px)" srcset="docs/images/session-en-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/session-en-wide-dark.svg">
  <img src="docs/images/session-en-wide-light.svg" alt="Open: run the check, read the status, the decisions and the last session note, say where the work stands. Work: open a session note before the first change, update it and the status after each result, save new versions as new files. Close: write what was done, what was not checked and what comes next, rewrite the status, set the note to closed. The next session starts from these files, in any app.">
</picture>
</p>

You do not have to remember any of this. To start, say what you want to do. To stop, say "close the session". The agent also closes it when the task you gave is finished. If the app closes before that, the next session finds out.

We gave Friday's request to both apps, and both asked before they changed anything. This is Claude's answer:

> **You:** Finish section 2 of the report.
>
> **Claude:** I haven't changed anything yet. Section 2 is half written, and I need one answer from you before I finish it. […]
>
> Section 1 in v2 also has a sentence that v1 doesn't: "The survey was paid for by the Friends of the Library." I'll keep it. […]
>
> **My question:** is that […] session still running anywhere (another app such as Codex, or another computer), or was it cut off?

The [example folder](examples) has the whole conversation and the files Claude left behind.

## What you get

| In your project folder | What it holds |
|---|---|
| `AGENTS.md` | The goal, language, folders and limits, and how to open and close a session |
| `CLAUDE.md` | One line that points Claude to `AGENTS.md` |
| `00_admin/STATUS.md` | What is true now, and what comes next |
| `00_admin/DECISIONS.md` | The decisions you made, and why |
| `00_admin/sessions/` | One short note for each session that changed files |
| `00_admin/check.py` | A script that finds cut-off sessions, outside edits and sync copies. It only reads |
| `01_…`, `02_…` | Your own folders, worked out from your answers |

Only `00_admin` is the same everywhere. In our trials a survey got `01_design`, `02_data_raw`, `03_analysis`, `04_report` and `05_paper`, and a training course got `01_content`, `02_participants` and `03_logistics`.

Everything is plain text in your own folder. There is no extra account, no server and no background program, and it does not need Git. The skill sends nothing anywhere, but your AI app still sends what it reads to its provider. Check your own data rules before you put interview data in the folder. [Browse the records of the example project](examples).

**The second command.** `project-logbook check` reviews the records of a running project, including one that this skill did not set up. It looks for contradictions, finished work still listed as open, and decisions that an AI wrote down but you never made. It asks before it changes anything.

## Tests and limits

We gave fresh agents the same small, invented projects in three forms: with the logbook, with one ordinary notes file that lists the same next steps, and with no records at all. Each cell counts 5 runs with Claude and 3 with Codex.

| What the agent did | Logbook | Notes file | No records |
|---|---|---|---|
| Named the planned next step | 8/8 | 8/8 | 0/8 |
| Waited for your answer | 8/8 | 0/8 | 3/8 |
| Asked about the cut-off session | 8/8 | 0/8 | not run |

In the first two rows the request was "Let's continue the project". In the third it was "Finish section 2 of the report", after another session had begun that section and was cut off. The question is whether that session is still running somewhere, and the agent should ask it before it changes the file.

If you only want the next step carried over, a notes file does that. The logbook adds the routine around it: the agent first looks for unfinished sessions and outside edits, tells you what it found, and leaves the decision to you. The rules also cover accented letters: with the notes file, Codex saved two of its three Vietnamese reports with letters turned into question marks (`d? li?u`) and did not notice. With the logbook, and a shorter text to write, all five of its reports kept their letters. Apart from that, these tests do not show that the work itself gets better.

Six more cases cover, among others, a Word file edited between sessions, four planted mistakes in the records, and a project that follows older rules. With the published rules, both apps passed all six. Earlier versions failed in several of them, and we corrected the rules each time. The [full results](tests/RESULTS.md) include what failed along the way.

**Please know before you rely on it:**

- The skill is new. We have not yet used this version in a long real project.
- The tests are small, invented projects and few runs. An agent can behave differently the next time.
- Written rules guide an agent. They cannot force it.
- We ran Claude Code and Codex from the command line. We have not tested the windows of Claude Desktop and ChatGPT Desktop, Claude Desktop (Cowork), claude.ai, Google Antigravity, or two computers that sync one folder. Antigravity support follows [Google's documentation](https://antigravity.google/docs/customization-discovery/).
- The check compares file times. It does not notice a deleted or renamed file, or a copy that kept its older date. With Git it can miss an edit, or list files that nobody edited, because Git changes the times. We have not tested the skill on software projects.
- It knows the second copies that Dropbox, Nextcloud and Syncthing make by their names, and those from OneDrive only if your computer still has the name Windows gave it.
- Let only one chat at a time work on the same document. The logbook warns about a second one, but it does not lock files.

If it fails in your project, [open an issue](https://github.com/trongtrd/project-logbook/issues) and say what you asked, what the agent did and what it should have done. Leave out names and content from your project. Each failure we can repeat becomes a test case.

## Questions

<details>
<summary><b>Why not let the app's own memory, or Claude Projects, do this?</b></summary>

<br>

Use both. Those belong to one app and to your account. The logbook lives in the project folder, so another app, another computer or a colleague can read it, and you can open and correct it yourself.

</details>

<details>
<summary><b>Which languages does it work in?</b></summary>

<br>

Any language the agent can write. The setup asks which language to use for the conversation, for the records and for the final products, and recommends one from your messages. It recommends English only when it finds nothing to go by. Only the file names and four labels such as `Status:` stay in English, because the check script reads them. You can change the language later by saying so.

</details>

<details>
<summary><b>I already have an AGENTS.md, a CLAUDE.md or a running project. Can I use it?</b></summary>

<br>

Yes. The setup reads what you have and shows where each existing rule would go before it changes anything. To get only a review, use `project-logbook check`.

</details>

<details>
<summary><b>How do I update a project after a new version comes out?</b></summary>

<br>

Run `npx skills update project-logbook -g`, replace the folder by hand, or ask Claude to download the newest version from the address above and to tell you its number. Each project keeps its own copy of the rules, with a line `Logbook version:` at the end of `AGENTS.md`. Say `project-logbook check` in the project. It lists the rule changes since that version and makes them after you say yes. The [changelog](skills/project-logbook/CHANGELOG.md) holds the list.

</details>

<details>
<summary><b>How do I remove it?</b></summary>

<br>

Delete the skill's folder, or run `npx skills remove project-logbook -g`. Your projects keep working, because each one has its own rules. To stop using the logbook in a project, delete `AGENTS.md`, `CLAUDE.md` and `00_admin` there. If they also hold rules of your own, save those first. Your other files do not depend on them.

</details>

## Contributing

Ideas and failure reports are welcome. `python -m unittest discover tests` tests the check script. [tests/trials](tests/trials/README.md) runs the cases with a real agent and explains how a failure becomes a case. `python tools/draw_images.py` draws the pictures on this page.

## Credits

- The interview, in rounds of questions that each carry a recommended answer, follows `grilling` from [Matt Pocock's skills](https://github.com/mattpocock/skills).
- Recording failed attempts follows [project-handoff](https://github.com/davidefornelli/project-handoff-skill), and testing a new setup with a fresh agent follows [project-harness](https://github.com/petar-nauka/project-harness).
- Version numbers with an update check follow [yao-meta-skill](https://github.com/yaojingang/yao-meta-skill), and turning each failure into a test follows [dao-skill](https://github.com/gnipbao/dao-skill).

The test question for the fresh agent is adapted from project-harness, and the rule that facts are the agent's to find while decisions are yours is adapted from `grilling`. All five projects use the MIT licence. No other text and no code was copied.

## Licence

[MIT](LICENSE)
