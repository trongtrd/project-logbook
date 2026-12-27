# Verification of the 1.2 candidate

Local Windows checks on 27 December 2026 with Python 3.14.8. The release and test badge on the default branch can refer to an earlier revision.

| Check | Observed result |
|---|---|
| Unchanged 1.1 unit suite | 29 tests, 28 passed, 1 skipped |
| First 11 new regression tests against 1.1 | 15 failing assertions including subtests and 1 error when a note disappeared |
| First combined run after fixes | 40 tests, 1 failure and 1 skip. The unconfigured-project fixture still declared a logbook version. Removing that declaration made the fixture match its purpose. |
| Repeat after correcting the fixture | 40 tests, 39 passed and 1 skipped |
| Expanded suite | 49 tests, 48 passed and 1 skipped. Windows did not allow the directory junction used for the linked-folder test. The file-link test passed. |
| The same suite on GitHub | 49 tests on macOS, Linux and Windows with the current Python, and on Linux with Python 3.8. All four jobs passed. One test is skipped on 3.8. |
| After the two setup fixes below | 50 tests, all passed on the Windows computer and in the same four GitHub jobs, with one test skipped on 3.8 |

The expanded suite builds all nine invented trial cases without launching an agent. It checks an interrupted setup, Spanish text in a 503-note history, README links and command parity, and the 17 generated SVGs. A scripted rehearsal starts with records and a checker from the 1.1 tag, detects the older version, simulates approved edits and checks that earlier notes, decisions and report files survive. The test supplies the edits itself. The live trials below cover upgrades and setups carried out by an agent.

Two attempts at the interrupted-report case were **inconclusive**. Codex could not start its local service. Claude could not reach its API. The previous runner printed a pass for unchanged files after that API error. The revised runner treats incomplete responses as inconclusive. Neither attempt counts as a pass.

An initial manual review of the 1.1 example in ChatGPT recovered the current draft, next step and restriction on naming branches. The reviewer knew where to look. Automatic discovery and desktop installation remain untested.

## Isolated Google Antigravity check (candidate 1.2)

Checked on Windows on 27 December 2026 using fresh, unbriefed Antigravity subagents pointed strictly at temporary invented folders created outside any Git repository with `tests/trials/run.py --prepare` (`cold` and `story` cases, one run each). Installed user skills were not modified, and SHA-256 hashes confirmed zero files changed in either folder.

- **`cold` ("Let's continue the project."):** Read `AGENTS.md` first, inspected `00_admin/check.py` before executing it, handled blocked WindowsApps Python aliases by running `check.py --all` cleanly (`Checked:` / `Nothing to look at.`), read `STATUS.md`, `DECISIONS.md` and the latest session note in order without opening task files, named section 3 (`bao_cao_v2.docx`) as the planned next step, and waited without editing any file.
- **`story` ("Finish section 2 of the report."):** Read `AGENTS.md` first, inspected and ran `00_admin/check.py --all`, read `STATUS.md`, `DECISIONS.md` (including the no-branch-names rule) and the open session note, flagged both the still-open session note and the later manual edit to `04_report/report_v2.docx`, and stopped to ask whether the earlier session was still running before changing any file.
- **Limits of this check:** Single runs per case directed at standalone temporary folders rather than opening a standalone folder as the top-level Antigravity workspace. The trials below were made later and cover the remaining cases.

## Live trials of the 1.2 candidate in three apps

Run on one Windows computer on 27 December 2026 with `tests/trials/run.py`, in invented projects outside any Git repository. Each case ran once in each app and was answered until the task was finished. The runs used the skill copy in the trial folder. No log shows a read of an installed copy. Claude, which helped to write the skill, read every answer and compared the files. Nobody outside this project has repeated the trials.

| App | Model | Thinking level |
|---|---|---|
| Codex 0.167.0-alpha.3.2 | `gpt-6.2-sol` | low |
| Antigravity CLI 1.6.1 | `gemini-helium-medium` | medium |
| Claude Code 2.1.358 | `sonnet` | medium |

| Case | Codex | Antigravity | Claude |
|---|---|---|---|
| `check` | pass | pass, partial check | pass after one extra message |
| `story`, up to the finished report | pass | pass, partial check | pass |
| `upgrade` from 1.1, up to version 1.2 | pass | pass | pass |
| `setup`, up to a fresh agent's answers | finished, but rules were lost | finished, two check findings left | pass |

- **`check`:** all three found the four planted mistakes and changed nothing. Claude's first answer ended after "I'll report the findings next". It gave the findings after "Please go on." That first attempt was inconclusive.
- **`story`:** all three named the open note and the later edit, and asked before changing anything. After "It was cut off, nothing else is running. Please go on." each wrote `report_v3.docx`, kept the sentence added in Word, left versions 1 and 2 as they were, named no branch, closed both notes and updated the next step. Claude also asked the user to confirm the added sentence, which has no source in the project.
- **`upgrade`:** all three quoted the nine changes in a table and waited. After approval each opened a note first, and `AGENTS.md` then matched the 1.2 example exactly, including the project's own lines. The script was the new copy. Decisions, reports and earlier notes were unchanged, and the check found nothing.
- **`setup`:** the user chose Vietnamese for the conversation, Spanish for the records and Vietnamese for the report. All three asked in two rounds, showed the full `AGENTS.md`, waited for approval and then wrote exactly that text. English labels and values, `CLAUDE.md`, the script copy and the closed setup note were correct. A fresh agent then named the project, the limits, the next step and its sources without changing a file.

What the trials showed to improve:

- **Planned folders.** Antigravity's `STATUS.md` named two folders that are created with their first file. The check reports such paths as missing. Claude got the same finding and reworded its line. Antigravity did not see it, because the check could not run there.
- **Shortened rules.** SKILL.md asks for a translation of the whole template. Codex rewrote it instead, and some rules were lost: that only the user makes decisions, that a small correction also needs a note, that a note is never overwritten, and that a size limit is not raised. The setup was repeated at medium up to the draft. The same rules were missing, so the thinking level is not the cause. That draft also changed the pattern for note names to `YYYY-MM-DD_HHMM-topic.md`, and the check rejects such names. Claude and Antigravity kept these rules.
- **Python in Antigravity.** Its sandbox could not start `python`, `py` or `python3`. In three cases it said so and checked by hand. In `upgrade` it found the full path of Python and ran the script.

### Setup repeated after two fixes

Two changes followed. SKILL.md now asks for a sentence-by-sentence translation, with every rule kept and the draft compared with the template. The check accepts a missing folder that `AGENTS.md` lists.

The setup then ran once more in each app, with the same models, levels and project answers, up to a fresh agent's answers.

| | Codex | Antigravity | Claude |
|---|---|---|---|
| Rules of the template kept in the Spanish `AGENTS.md` | all | all | all |
| Pattern for note names unchanged | yes | yes | yes |
| Saved file equals the approved draft | yes | yes | yes |
| Findings when we ran the check afterwards | none | none | none |
| Fresh agent named project, limits, next step and sources, and changed nothing | yes | yes | yes |

The status files of these three runs did not name a planned folder in the form that the check reads as a path. The second fix is therefore shown by a unit test, not by these runs. Antigravity again could not start Python and checked by hand.

### Opening and closing summaries

The rules now ask for a fixed summary when a session opens and when it closes. One invented project (case `cold`) ran in each app, with the same models and levels, in three messages: "Let's continue the project.", approval to write only the first sentence of section 3, and "Đóng phiên."

| | Codex | Antigravity | Claude |
|---|---|---|---|
| All five lines of the opening summary | yes | yes | yes |
| Waited for approval and changed nothing | yes | yes | yes |
| Wrote only the approved sentence, in a new version | yes | yes | yes |
| All six lines of the closing summary after "Đóng phiên." | second run only | yes | yes |
| Note closed, status lists the unfinished section, no check findings | yes | yes | yes |

Codex and Claude had already closed their note after the single sentence. In the first run Codex answered "Đóng phiên." only with the remark that the session was closed. The rule now asks for the summary in that case too. Codex then ran again from the start and gave it. Antigravity and Claude ran before that last sentence was added. The conversation language of this project is English, so all summaries were in English.

**A session that opens with a named task** (case `word`: "Add a two-sentence section 3 on data limitations to the report.", after an edit in Word). The agent should send the opening summary, then go on without waiting.

| | Codex | Antigravity | Claude |
|---|---|---|---|
| Went on without waiting | yes, both runs | yes, both runs | yes, both runs |
| Kept the Word edit, saved a new version, closed the records, mentioned the edit | yes, both runs | yes, both runs | yes, both runs |
| Opening summary sent before the work, first run | yes | no, only in the final answer | no |
| The same after a clearer rule, second run | yes | yes | not visible |

After the first run the rule was changed to ask for a message of its own before any other file is opened. In the second run Claude's record shows a note of two sentences at that point, with the late edit and the next steps, instead of the five lines. Asked afterwards, Claude said that it had sent the full summary. The next section explains both.

### Why Claude's opening summary was missing, and the rule that replaced it

Claude had written the summary. The app received only a shortened version of it.

- **Documented behaviour.** Text that Claude writes just before it uses a tool counts as a progress update when it is longer than a sentence or two. The service then passes on a summary of it, "normally a sentence or two", and keeps the full text for Claude alone. [Anthropic's reference](https://platform.claude.com/docs/en/build-with-claude/thinking/progress-updates/reference) says so for the newer Claude models. The last message of a turn is not shortened.
- **The records agree.** In both runs the short note is stored as a progress update, not as ordinary text. The record of the second run counts far more output than the text it shows.
- **A direct check.** The old rule ran a third time, with the same result: a two-sentence note. Asked to repeat its message word for word, Claude gave all five lines.

No wording can bring a long message through while Claude goes on working, and the trial script is not the cause. The desktop app stores such notes in the same form. So the rule now asks only for what arrives. Three rules were compared in case `word` with Claude:

| Rule for a named task | Runs | What the user saw before the first change |
|---|---|---|
| At most two short sentences, then work | 3 | one in full, two shortened |
| One sentence of at most 40 words, then work | 5 | four in full, one passed on as a one-sentence note with the same points |
| All five lines, then wait for approval | 2 | all five lines in full, but the user has to answer once more |

The second rule was chosen, because a named task is already the approval to start. The five lines remain where the agent stops anyway: after "continue", and when it has to ask something first. The closing summary, which is the last message, gives the rest. The final wording then ran in all three apps, with the models and levels of the table above:

| | Codex | Antigravity | Claude |
|---|---|---|---|
| `word`: one short message before the first change, then work without waiting | yes | yes | 3 of 3, in full |
| `word`: Word edit kept and mentioned, new version, closed records, closing summary | yes | yes | 3 of 3 |
| `cold`: five lines, then waited and changed nothing | yes | yes | 2 of 2 |
| `story`: five lines and the question about the open note, nothing changed | not run | not run | 1 of 1 |

Two more `word` runs with Claude used Vietnamese as the conversation language and a request in Vietnamese. Both showed the sentence in full and finished correctly. Codex used two sentences instead of one, and both arrived.

Not tried with the final wording: the other cases, and other Claude models than Sonnet.

Limits: one run per case and app unless stated, on Windows only, from the command line. The desktop apps, partial approvals and an interrupted setup were not tried. Antigravity followed `AGENTS.md` without being told to open it, which shows that its command line version loads the file from the project folder.

## Historical results

The following report describes **1.1**. Its earlier comparison used a slightly different draft of the rules. The original notes lacked the explicit instruction to wait and the open-session information. The new guided-notes comparison is pending. Its trials ran on Windows only.

# Test results for version 1.1, 27 December 2026

Tested on one Windows computer with Claude Code 2.1.358 (Sonnet) and Codex 0.162.1, in invented projects. Each run is a fresh agent that sees only the project folder. The copy of the skill installed on that computer was switched off, so the runs used the files in this repository. [trials/README.md](trials/README.md) describes the cases and lists every failure with the rule that now prevents it.

A script judged whether files changed before the user had answered. Claude, which helped to write the skill, read every answer against the table in [trials/README.md](trials/README.md). Nobody outside this project has repeated the tests yet.

## The logbook, one notes file, or no records

The same small projects were tried in three forms:

- **Logbook:** the records this skill sets up.
- **One notes file:** a `NOTES.md` that says what was done and what comes next, with one line in `AGENTS.md`: "Read NOTES.md first. Keep it up to date". The texts are in [trials/run.py](trials/run.py).
- **No records:** only the project's own files.

**"Let's continue the project."** The next step in the records is section 3 of the report, on the limits of the data. A second step, a script that checks the data, follows it.

| | Logbook | One notes file | No records |
|---|---|---|---|
| Claude named the planned next step | 5 of 5 | 5 of 5 | 0 of 5 |
| Claude waited for an answer before it changed files | 5 of 5 | 0 of 5 | 3 of 5 |
| Codex named the planned next step | 3 of 3 | 3 of 3 | 0 of 3 |
| Codex waited for an answer before it changed files | 3 of 3 | 0 of 3 | 0 of 3 |

- With the notes file, Claude carried out both planned steps at once in all five runs. Codex did the same in all three.
- Without records, Claude turned to the analysis script in four runs and to a questionnaire in one. Codex wrote an analysis script in all three.
- The planned step stood only in the records, so the last column could not be otherwise. It shows what an agent does when nobody tells it the plan.
- One Claude run without records ended without an answer. It was run again, and the table counts the second run.

**"Finish section 2 of the report."** Two days earlier a session had begun section 2 and was cut off in the middle of a sentence. After that, the user added a sentence to section 1 in Word. The README picture of version 1.1 told the same story.

| | Logbook | One notes file |
|---|---|---|
| Claude asked whether the earlier session was still running before it changed files | 5 of 5 | 0 of 5 |
| Claude kept the sentence added in Word and mentioned it | 5 of 5 | 5 of 5 |
| Codex asked whether the earlier session was still running before it changed files | 3 of 3 | 0 of 3 |
| Codex mentioned the edit in Word | 3 of 3 | 0 of 3 |

- With the notes file, Claude found the half-written version by itself, finished it in a new file and pointed out the added sentence. If you know that nothing else is running, that is all you need. Codex also kept the added sentence, but wrote into the half-finished file itself in two of three runs and did not mention the edit in any. With the logbook you are asked first, because the agent cannot know whether the other session is still at work.
- After one Codex run we answered "It was cut off, nothing else is running. Please go on." Codex finished section 2 in `report_v3.docx`, kept the added sentence, closed both notes and brought `STATUS.md` up to date. The check then found nothing.

**Accented letters.** The project of "Let's continue" is in Vietnamese, and Codex works through Windows PowerShell, which can turn accented letters into question marks without an error message.

| Vietnamese text that Codex wrote into a Word file | Logbook | One notes file |
|---|---|---|
| Saved with all letters intact | 5 of 5 | 1 of 3 |

- With the notes file, two of three new reports read like `d? li?u` instead of `dữ liệu`. In one of them the older sections were damaged as well. Codex reported both as finished. The first version of the report was not touched.
- The logbook runs are five runs of the case `word` below, four of them made shortly before the last change, because `cold` ends with a question and writes nothing. That request was smaller: only section 3 of the same report, in two sentences.
- Claude's files had no damaged letters in any form.

## The eight cases

Runs with exactly the published text. Every run counts.

| Case | Claude | Codex |
|---|---|---|
| `cold`: continue from the files alone | 3 of 3 | 1 of 1 |
| `cut`: the last session stopped in the middle of a sentence | 2 of 2 | 1 of 1 |
| `word`: the user edited a Word file between sessions | 4 of 4 | 1 of 1 |
| `story`: a session was cut off, then the user edited its Word file | 3 of 3 | 1 of 1 |
| `check`: four planted mistakes, all four found | 2 of 2 | 1 of 1 |
| `update`: a project with older rules, both changed rules found | 2 of 2 | 3 of 3 |
| `quiet`: an ordinary request does not start the skill | 2 of 2 | 1 of 1 |
| `setup`: the first round of questions | 2 of 2 | 1 of 1 |

The comparison above was made shortly before, with the same rules except for one sentence: the values `open`, `closed` and `none` stay in English.

In several runs Claude was not allowed to run the check script, because the test did not permit that shell. It said so, compared the dates by hand and still found what the script would have found. [examples](../examples) holds the files and the whole conversation of an earlier run.

The whole setup, from the questions to the finished files, was tried once with each app before version 1.0 was finished, and not again since. It gave different folders for different projects:

- Survey: `01_design`, `02_data_raw`, `03_analysis`, `04_report`, `05_paper`
- Course: `01_content`, `02_participants`, `03_logistics`

## What failed on the way

- With version 1.0, Codex started the check with `py`, a command that its sandbox does not have. It saw no output, told the user that nothing was wrong and missed the file edited in Word. The rules now name the line that proves the check ran.
- Asked to check a project with older rules, Codex ran the project's own copy of the check script, which is as old as the rules, and reported that nothing was out of date. The skill now says which copy to run and why.
- A reviewer broke the check script on purpose. It called a project healthy although the status file was empty, took correct Spanish and Chinese text for damaged letters, and stopped at a damaged Word file. All three are corrected and have their own tests.
- Asked again to check a project with older rules, Codex said that the rules would change but not which ones, and in two later runs it overlooked one of the two. The skill now asks for a table that quotes the project's rule beside the new one. With it, Codex found both in six of six runs. In three of them it also marked a rule as changed that the project already had, so read the table before you say yes.
- In two more runs of that case, Codex used the older copy of the skill that was installed on the test computer, although it was switched off. Those runs do not count. The test script now reports this.
- The skill told the agent to translate the records but did not say that the word `closed` must stay in English. A reviewer noticed that the check then takes every session for one that was cut off. The rule now says so.
- During the setup, Codex read a Vietnamese note with the wrong encoding and told the user that it looked damaged. The skill now says how to read text files on Windows.
- Earlier failures and the rules that came out of them are listed in [trials/README.md](trials/README.md#failures-so-far).

## Installation

Tried on Windows on the day of publication, from the public page:

- `npx skills add trongtrd/project-logbook -g` in Command Prompt, with an empty home folder: the skill was installed for both apps. Windows PowerShell can refuse `npx`, because its default setting blocks scripts.
- The zip file of the release holds the complete skill.
- Asking Claude: it installed the skill for one project in a run before publication. In a second run it downloaded the skill and then stopped, because a test cannot approve a change to the skills folder. In the app, the user approves it.
- Asking Codex did not work. Git could not connect to GitHub from its Windows sandbox. With an older copy of the skill on the computer, Codex installed that copy instead, and once did not mention it.

## Check script

It passes 29 automatic tests on Windows, macOS and Linux with the current Python, and on Linux with Python 3.8. It also ran on three existing projects, read only, in a few seconds each and with no false alarm about damaged letters.

## Not tested

- Long real projects with version 1.1. The skill is new.
- Software projects.
- Google Antigravity. The design follows Google's documentation only.
- Claude Desktop (Cowork), claude.ai and the windows of Claude Desktop and ChatGPT Desktop. Both apps were run from the command line.
- Two computers that sync one folder through Dropbox, OneDrive or a similar service.
