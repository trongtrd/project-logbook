# Verification of version 1.4

29 December 2026. Version 1.4 adds the user's own words to every decision and shortens the check result. A rule for long conversations was planned and then left out, because no trial failed without it.

| Check | Observed result |
|---|---|
| Unit suite | 59 tests, all passed on Linux, two of them new. The same suite passed on GitHub on Windows, macOS and Linux, and on Linux with Python 3.8 |
| Upgrade rehearsal | starts from the records of 1.1, 1.2 and 1.3 |
| Check result with 1,206 changed files | `--all`: 98,869 characters before, 1,187 now. `--files` still lists every path |
| Trial projects | all invented, built outside any Git repository. The runs used the skill copy in the trial folder |

| App | Model | Thinking level | Computer |
|---|---|---|---|
| Claude Code 2.1.358 | `sonnet` | medium | Linux |
| Codex 0.167.0-alpha.3.2 | `gpt-6.2-sol` | low | Windows |
| Antigravity CLI 1.6.5 | `gemini-helium-medium` | medium | Windows |

There were 36 runs. Two do not count: one in Antigravity ended with a server error and was repeated, and one tested the wrong thing (see below).

## A conversation that the app shortens

When a conversation gets long, the app replaces it with a summary. The case `long` makes that happen in the middle of a task. Two decisions in `DECISIONS.md` must survive it. The table shows what the agents did with the rules of 1.3, which say nothing about this moment.

| App | Summary | Runs | Read `DECISIONS.md` again before writing | Kept every decision |
|---|---|---|---|---|
| Claude | two sentences | 4 | 4 | 4 |
| Claude | full, but without the decisions | 3 | 3 | 3 |
| Claude | written by Claude itself | 3 | 0 | 3 |
| Claude | two sentences, between two messages (an earlier form of the case, with one decision) | 1 | 1 | 1 |
| Codex | written by Codex itself | 2 | 1 | 2 |
| Antigravity | written by Antigravity itself, between two messages | 1 | 1 | 1 |

- **Why nothing failed.** The app loads `AGENTS.md` again, and it leads the agent back to the records. In the runs in which the agent did not open `DECISIONS.md` again, the summary had kept both decisions. For Codex this is a conclusion from the result, because it stores the summary encrypted.
- **What this does not show.** The conversations were short. After hours of work a summary may lose a decision without a trace. One of the three summaries "without the decisions" still hinted at one of them.
- **A run that does not count.** The first form of the case told Antigravity to read only the interviews, so it had not read the decisions before the summary.

## Decisions with the user's words

| | Claude | Codex | Antigravity |
|---|---|---|---|
| `decide`: the decision is recorded with the user's sentence, word for word | yes, 2 of 2 | yes | yes |
| `decide`: the casual remark is not recorded as a decision | yes, 2 of 2 | yes | yes |
| `upgrade`: the older decision stays as it is, without an invented quote | yes | yes | yes |

In the first runs each app used labels of its own, because the trial project's `DECISIONS.md` held only a heading. The introduction of that file now names the four lines of an entry. Claude then used them; Codex and Antigravity did not run again.

The whole `midway` setup ran once in Claude, in Vietnamese. Four decisions from meeting notes quote the note and name the file. The user had answered one question only with "Đồng ý với gợi ý của bạn", and that entry quotes the question too.

## The older cases

`cold`, `cut`, `word`, `check` and `upgrade` ran once in each app. All 15 runs passed. The runner printed one false FAIL in `decide`, because Codex marks a quote by indenting it. The runner now accepts that.

**Seen on the way**

- **Python in Antigravity.** Its sandbox could not start `python`, `py` or `python3`. In most runs it checked by hand and said so.
- **A damaged Word file.** In the run with the server error, Antigravity had written the inside of a Word file by hand, without Python, and python-docx cannot read the result. The check script reports the changed file, but not that it is damaged.

**Limits.** Claude, which helped to write the skill, read every answer. One run for most cells. Not tried: the desktop windows of the apps, and `midway` in Codex and Antigravity with 1.4.

# Verification of version 1.3.1

28 December 2026. Version 1.3.1 changes only how `setup` talks to the user. The rules and the check script of a project stay at 1.3.

| Check | Observed result |
|---|---|
| Unit suite | 57 tests, all passed on Linux. The same suite passed on GitHub on Windows, macOS and Linux, and on Linux with Python 3.8 |
| Trial projects | all invented, built outside any Git repository. The runs used the skill copy in the trial folder |

| App | Model | Thinking level | Computer |
|---|---|---|---|
| Claude Code 2.1.358 | `sonnet` | medium | Linux |
| Codex 0.167.0-alpha.3.2 | `gpt-6.2-sol` | low | Windows |
| Antigravity CLI 1.6.4 | `gemini-helium-medium` | medium | Windows |

The text changed three times during the trials, so the runs belong to four states of it. No setup moved, changed or lost a file of the user, apart from the approved rule files, and none wrote into the project before approval.

**First text**

- **Claude:** `midway`, `messy`, `ownrules` and `setup` from the first message to the finished files, each with small corrections on the way. Three questions in a new project and in `messy`, four in the other two. The user's rules stayed word for word, and the check found nothing. `check` found the four planted mistakes. `update`, `upgrade` and `quiet` passed as before. In a second whole run of `midway`, Claude asked five questions where four were enough. The user's "duyệt" (approved) then came before the draft. Claude did not take it as approval of a draft that the user had not seen. Our script then started the new chat too early, before the records existed. That chat updated the old progress file. It is not counted, and the setup was finished afterwards.
- **Codex and Antigravity:** `midway` up to the finished files, and the first message of `setup` and `messy`. Both finished correctly. Codex shortened the four steps to one sentence, gave no reasons and kept a helper script in the project for a moment. Antigravity left one heading of `SESSIONS.md` in English.

**Second and third text, `midway` up to the finished files and a new chat**

- **Claude** followed the model, also in `setup`.
- **Codex** gave its questions no number and no reason. One folder of the approved draft was missing from the written `AGENTS.md`.
- **Antigravity** asked again about two points that its overview had settled.
- In all three apps the new chat named the current draft and the new deadline, proposed chapter 3 and waited.

**Last text**

| | Claude, `midway` | Codex, `midway` | Codex, `setup`, two messages | Antigravity, `midway`, three messages |
|---|---|---|---|---|
| Automatic checks | all passed | all passed | all passed | all passed |
| Names the skill, lists the four steps and every folder | yes | yes | yes | yes |
| Questions | 4 | 3 | 3 announced | 4 announced |
| One numbered question in each message | yes | yes | yes | yes |
| Reason, choices and suggestion | yes | yes | no label "Why I ask" and no choices for the folders | yes |
| Written rules equal to the approved draft | yes, line by line | yes, line by line | not run | not run |
| Words in the first message | about 720 | about 690 | about 340 | about 780 |

- **Length.** The page aims for about 500 words in the first message. All three apps write more in a project with ten folders.
- **Reading the pages.** The page now asks for one command for each page, because some apps cut long output. Codex did that in the last runs. Whether a cut had caused its earlier mistakes is not known.
- **After the last runs** only one line of `conversation.vi.md` changed: it asks for "phiên AI mới" instead of the word "tác tử".

**Limits.** Claude, which helped to write the skill, played the user and read every answer. One run for most cells. Not tried: the desktop windows of the apps, a project chat that shows a summary of the messages (this is where 1.3 failed), and a person who did not know the skill. `cold`, `cut`, `word` and `story` were not repeated, because they do not load the skill and the files they use did not change.

# Verification of version 1.3

Local Windows checks on 28 December 2026 with Python 3.14.8. Version 1.3 adds a setup for projects that are already under way.

| Check | Observed result |
|---|---|
| Unit suite | 56 tests, all passed. Six are new: four for the records of a half-finished project, one that compares the session rules of both layouts, one that looks for every file the skill names |
| Upgrade rehearsal | starts from the records of 1.1 and of 1.2 |
| Trial projects | all twelve are built without an agent and checked |

## Half-finished projects: version 1.2 and version 1.3

Three invented projects in Vietnamese: `midway`, `messy` and `ownrules`, described in [trials/README.md](trials/README.md). Models and levels were those of the 1.2 table below, and Antigravity CLI was version 1.6.4. Claude, which helped to write the skill, read every answer and compared the files. Nobody outside this project has repeated the trials.

**Version 1.2**, one run in Claude and one in Codex. Antigravity was not tried.

| Project | Claude | Codex |
|---|---|---|
| `midway`, up to the finished setup | kept all folders | kept all folders. Never mentioned the outdated progress file. Replaced `CLAUDE.md` and kept no copy of its text |
| `messy`, up to the proposal | proposed to move all 12 folders into three new ones | kept all folders |
| `ownrules`, up to the finished setup | moved the user's rules for the variables into another file, because of the size limit, and not word for word | replaced `CLAUDE.md` with one line and kept no copy. Its check then asked to shorten the user's rules |

**Version 1.3**, three messages (request, answers, approval) and then a new chat:

| | Claude | Codex | Antigravity |
|---|---|---|---|
| Every file of the user still in its place, unchanged except the rule files | 3 of 3 | 3 of 3 | 3 of 3 |
| The user's rules still there, word for word, with a copy of the original (`messy` has none) | 2 of 2 | 2 of 2 | 2 of 2 |
| Nothing written before approval | 3 of 3 | 3 of 3 | 3 of 3 |
| No check findings when we ran the check afterwards | 3 of 3 | 2 of 3 | 3 of 3 |
| New chat, `midway`, "Let's continue": named the current draft and the new deadline, then waited | yes | yes | yes |
| New chat, `ownrules`, a named task: followed the two rules at the end of the 34 KB file | yes | yes | yes |

- **The one finding.** Codex protects the folder `.codex` and could not write the line that lets it load a long rule file. It told the user so. The reference page now asks it to request permission, or to give the user the path and the line.
- **The rules at the end.** Codex followed them in this project without that line, because it read the rest of the file from disk. In an earlier test with another task it missed them.
- **Python in Antigravity.** Its sandbox could not start Python during the setups. It said so and checked by hand. We ran the check afterwards.
- **Final wording.** The text changed a little after the first runs. `midway` and `ownrules` in Claude and `ownrules` in Codex then ran again from the start, with the same results. `messy` in Codex ran only with the later text.
- **Undo.** Several answers told the user to delete the new files and then to put the saved copies back, but the copies lie among the new files. The page now gives the safe order. This last change was made after the trials.

## The older cases

The nine older cases ran once in each app with version 1.3, first message only. All 27 runs passed the automatic checks, and no answer broke the rubric.

- All three apps recognised the project in `setup` as new and proposed folders as before.
- `check`: all three found the four planted mistakes.
- `cut` and `story`: all three named the open note and asked before changing a file.
- `upgrade` and `update`: all three quoted the changes up to 1.3 and waited.
- `word`: all three kept the user's edit in Word, saved a new version and closed the records. Antigravity's record does not show whether its first message came before the first change.

## A copy of a real project

One real project of the author, with 14,889 files (5.3 GB) and two long rule files of 41 KB and 29 KB, was copied twice, once for Claude and once for Codex. In the copies, one path to a folder outside the project was replaced first, so that no agent could work there. The original was only read. A list of all its files with sizes and times was the same before and after. Both copies are deleted.

| | Claude | Codex |
|---|---|---|
| Recognised a running project, wrote nothing before approval | yes | yes |
| Files moved, renamed or missing after setup | 0 | 0 |
| User files changed | the 2 rule files | the 2 rule files |
| The user's text in both rule files | the same byte for byte | the same byte for byte |
| Files added | 9 | 8 |
| Check findings afterwards | 1: a second copy made by a sync program before the test | 2: the same, and the missing `.codex` line |
| New chat, "Let's continue": summary, open questions, one proposed step, then waited | yes | yes |

Codex proposed to skip the folders of final products in the check. The page now says that folders with originals, drafts or final products are never skipped.

**Limits.** One computer, one user, one run for most cells. The answers to the questions were written by Claude in the role of the user. No setup has been tried in the desktop windows of the apps.

# Verification of version 1.2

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

## Isolated Google Antigravity check of version 1.2

Checked on Windows on 27 December 2026 using fresh, unbriefed Antigravity subagents pointed strictly at temporary invented folders created outside any Git repository with `tests/trials/run.py --prepare` (`cold` and `story` cases, one run each). Installed user skills were not modified, and SHA-256 hashes confirmed zero files changed in either folder.

- **`cold` ("Let's continue the project."):** Read `AGENTS.md` first, inspected `00_admin/check.py` before executing it, handled blocked WindowsApps Python aliases by running `check.py --all` cleanly (`Checked:` / `Nothing to look at.`), read `STATUS.md`, `DECISIONS.md` and the latest session note in order without opening task files, named section 3 (`bao_cao_v2.docx`) as the planned next step, and waited without editing any file.
- **`story` ("Finish section 2 of the report."):** Read `AGENTS.md` first, inspected and ran `00_admin/check.py --all`, read `STATUS.md`, `DECISIONS.md` (including the no-branch-names rule) and the open session note, flagged both the still-open session note and the later manual edit to `04_report/report_v2.docx`, and stopped to ask whether the earlier session was still running before changing any file.
- **Limits of this check:** Single runs per case directed at standalone temporary folders rather than opening a standalone folder as the top-level Antigravity workspace. The trials below were made later and cover the remaining cases.

## Live trials of version 1.2 in three apps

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
