---
name: project-logbook
description: Sets up how a multi-session project is organised for AI agents, whether the project is new or already half finished, or checks the records of a project. Use when the user asks to set up a project's folders, progress records and session rules, wants to add them to a project that is under way, or asks for a check of a project's records. Don't use for ordinary work inside a project; its own AGENTS.md covers that.
---

# Project logbook

A project that lasts many sessions needs files that let a new agent continue without the old conversation. This skill has two commands.

| The user wants | Command |
|---|---|
| To start a project, or to add records and rules to one that is already under way | [setup](#setup) |
| To know whether the records of a running project are healthy | [check](#check) |

If the request fits neither, say what the two commands do and ask which one is meant.

Four rules hold for both commands:

- **The user decides.** Show what you propose and wait for a clear yes before you create, move or change any file.
- **Use the user's language.** Follow a language preference the app has given you; otherwise use the language of the user's messages; otherwise English.
- **See that the check script ran.** It always prints a line that starts with `Checked:`. Without that line, try `python3` or `py` instead of `python`. If none of them works, report a partial check. Manually inspect the records, dates and conflict copies and say what remains unverified.
- **Read text files as UTF-8.** Windows PowerShell needs `Get-Content -Raw -Encoding UTF8`. Without it, correct accented letters look damaged.

## setup

### 1. Look before asking

Confirm the project's top folder with the user if it is not obvious. Then list its contents two levels deep and read any brief, plan or README.

- If a logbook already exists, offer `check`. If only some records exist, explain what is missing and propose a repair. Inspect all target paths for collisions. Never silently replace existing material.
- **If the project is already under way, stop here, read `references/running-project.md` in this skill's folder and follow it instead of steps 2 to 6.** One of these signs is enough: work files from different days, a progress or handoff note, or a rule file such as `AGENTS.md`, `CLAUDE.md` or `GEMINI.md`. A folder that holds only a brief, a plan or material for later work is a new project.

Done when you can say whether the project is new or under way, and which answers of step 2 the files already give.

### 2. Interview

Ask at most two rounds of questions. Leave out every question that step 1 answered, and state what you found instead. Number the questions and give each one a recommended answer, so that the user can reply "yes to all" or "1 yes, 2 no, because...". Facts are yours to find; decisions are the user's.

**Round 1: the project**

1. What is the project, and what is its goal?
2. What are the final products, who will use them, and by when? Is there a style guide or a template that they must follow?
3. What are the main activities, in the order they will happen?
4. Which languages should be used for (a) our conversation, (b) the project records and (c) the final products? Recommend them from the user's messages, files and known preferences, and say what the recommendation rests on. With no evidence, recommend English.
5. Which AI apps and which computers will work on it, is the folder synced (Dropbox, OneDrive, Google Drive, Git), and does anyone else use it? Say what you can see from the folder's path and files, and ask about the rest without guessing. Propose the local time zone for the project and confirm it if several computers are involved.

**Round 2: the rules.** Ask this only after round 1 is answered.

6. Is this folder list right? Give one line of reason for each folder (see below).
7. What must never be changed, shared or sent out?
8. What may the agent do alone, and what needs your approval first? Recommend that deleting, sending or publishing anything, and changing original material, always need approval.

If the goal is still unclear after round 1, stop the setup. Tell the user that the idea needs to be settled first, and suggest the `grill-me` skill if it is installed.

**How to propose folders.** Only `00_admin` is the same in every project. Work out the others from the answers:

- One folder for each main activity or product, numbered in the order of the work (`01_`, `02_`...).
- Original material (raw data, source documents, files received) has its own place, apart from anything an agent produces.
- Finished versions are easy to tell apart from drafts.
- Seven top folders or fewer. A folder that would hold one or two files is not needed yet.
- Names are short, without accents or spaces.

Work the list out afresh each time. A survey study, a training course and a software tool should end up with clearly different folders.

Done when every question has an answer from the user or from a file.

### 3. Show the draft

Start from `assets/AGENTS.md` in this skill's folder and fill in the answers. If the records are not in English, translate it sentence by sentence:

- Keep every heading, bullet and numbered step, in the same order and just as strict: "never" stays "never". Do not summarise, merge or reword a rule. Leave out only the section "Accented letters on Windows", and only if no Windows computer works on the project.
- Do not translate file names, paths, the pattern for note names, or the four labels that the check script reads: `Status:`, `Latest session note:`, `Check skips:` and `Logbook version:`, with the values `open`, `closed` and `none` after them.
- Compare the draft with the template line by line and restore every rule that is missing or weaker.

Show the user the whole text. Then list every folder and file you will create. List each move, replacement and how existing content will be preserved. Explain which folders are deferred. Ask for approval in a paragraph of its own.

Done when the user has said yes to this draft.

### 4. Write

1. After approval, create the admin and sessions directories and the translated template. Immediately open the first setup note from that template, naming every planned change. If setup stops here, resume from this note after confirming the interruption.
2. Write the approved `AGENTS.md` in the top folder. Translate the other records by the same rules.
3. Copy `assets/CLAUDE.md` to the top folder. It holds the single line `@AGENTS.md`.
4. Populate `00_admin/` with `STATUS.md` and `DECISIONS.md` from `assets/` and an exact copy of `scripts/check.py`. Point status at the open note immediately.
5. Create only the other folders that receive a file now. `AGENTS.md` lists the rest, and an agent creates each one when its first file arrives.
6. Record the setup results in the note and fill in `STATUS.md` with the first next step. In `DECISIONS.md`, record only lasting decisions that `AGENTS.md` does not already state; often there are none yet.

Remove every `{placeholder}` and every row that does not apply, except in `_template.md`.

Close the setup note and run `python 00_admin/check.py --all`. Resolve findings within the approved scope. Explain any remaining limitations.

### 5. Test with a fresh agent

Give a new agent, one that has not seen this conversation, only the project folder and this question:

> What is this project, what must you never do here, what is the next step, and which files told you?

Use a subagent if the app has them. Otherwise give the user the question to paste into a new session. Compare the answer with what was agreed, and correct any mismatch within the approved plan, reopening the setup note before edits and closing it afterwards. Ask before changing the plan.

### 6. Tell the user how to use it

In a few lines:

- Always open this top folder in the app, not a folder inside it. Codex and Antigravity do not look above the opened folder unless the project is a Git repository.
- To start, say "continue" to get a summary and choose the next step, or name a task to begin it at once. `AGENTS.md` tells the agent what to read.
- The agent closes its records and sums up the session when the task is finished, or when you say "close the session". If a session is cut off, the next one finds out and repairs the record.
- To change a rule, a folder or the language, just say so.

## check

This command changes nothing until the user approves it. It works on any project, also one that this skill did not set up.

1. Run `python "<this skill's folder>/scripts/check.py" --all "<project folder>"` and read the result. The skill's folder is the one that holds the `SKILL.md` you have just read; do not guess another place. Do not use the project's own `00_admin/check.py` here: it is as old as the project's rules, so it cannot tell you that they are out of date.
2. Read `AGENTS.md`, `CLAUDE.md`, `00_admin/SESSIONS.md` if it exists, status, decisions, the two latest notes and any flagged notes, or their equivalents. In an unrelated project, distinguish absent logbook conventions from actual problems.
3. Look for what a script cannot see:
   - the same fact, rule or status written in two places, above all where the two differ. Compare every date, number, tool and file name in the status and decisions files with `AGENTS.md`, one by one;
   - finished work still listed as open, and questions the user has already answered;
   - rules that contradict each other, or that recent sessions did not follow;
   - decisions that no person made. Read the reason of each one: if it gives an agent's preference, the user has not decided it yet. Say so and ask;
   - folders and files that do not match the folder list.
4. Report the problems, the most costly first. For each one give the file, what is wrong and the change you suggest. If there are none, say so in one line. If the script reported an older logbook version, this answer also lists every rule that would change, as described below. "Update to the new version" alone does not tell the user what they would approve.

Ask which changes to make. Before an approved repair in a logbook project, open a session note and preserve the outside-edit findings. Follow its close procedure afterwards. If the template is missing, restore it first with approval.

**A project with `00_admin/SESSIONS.md`** was already under way when the logbook arrived. Its session rules and labels stand in that file, and `AGENTS.md` holds a logbook part above the marker line `<!-- End of the logbook part. ... -->`. Compare these with `assets/SESSIONS.md` and `assets/START_HERE.md`. The text below the marker belongs to the user: report contradictions in it, but never propose to shorten it because of its length.

**A project with an older logbook version.** Each project keeps its own copy of the rules, so improvements to this skill reach it only here. If the script reports an older version, read `CHANGELOG.md` in this skill's folder. Take every entry of every version after the project's own, one by one, and give each one a row in a table for the user:

| Changelog entry | What this project's `AGENTS.md` says now, word for word | What `assets/AGENTS.md` says | Change? |
|---|---|---|---|

Copy both sentences out of the files; do not fill in a row from memory. Write "missing" if the project has no such rule. The answer is "no" only if both cells ask for the same thing: "may" and "must" are different rules. It is also "no" for a section that setup would leave out of this project. For an entry about the check script, write "script" in both cells and "yes": the project gets the new copy. Give the new text in the records language. Keep every rule that belongs to the project itself.

After approval:

1. Open the update note **before editing the rules**. Record the old version, outside edits and approved changes. Point `Latest session note:` at it.
2. Apply only approved changes in the records language. Preserve project-specific rules, limits, decisions and history. Replace the checker with the skill copy and update the template if listed.
3. Compare the result with the approved plan. Set `Logbook version:` last, only for a complete upgrade. For a partial upgrade keep the old number and list outstanding changes.
4. Close the note, refresh status and rerun the trusted check. Report unresolved issues. Repeat the review to confirm a completed upgrade needs no further migration.

**A problem that comes from this skill.** If a rule of the logbook caused the problem, or no rule prevented it, say so in one line. The user can then have the skill itself corrected, so that other projects do not meet the same problem.
