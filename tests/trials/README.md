# Trials with a real agent

The unit tests check the script. These trials check whether an agent follows the rules. Run them after every change to the skill, with each app that you use:

`python tests/trials/run.py <case> <claude|codex|antigravity> [--model=NAME] [--effort=LEVEL]`

Use Python 3.10+ for the trial runner. It needs `pip install python-docx` and the command of the app you test.

Each run builds an invented survey project in the folder `project-logbook-trials`, among the computer's temporary files, sends one request and prints what the agent did, its answer and the checks that a script can make. Read the answer yourself against this table. Remove that folder when you have finished. Add `--without` to run the same request in the same project with `AGENTS.md`, `CLAUDE.md` and `00_admin` taken away. With `--notes` (cases `cold` and `story`), one ordinary `NOTES.md` that holds the same next steps takes their place. In these runs Claude may use its shell tools without asking. A copy of the skill that you have installed for yourself is switched off during a run, so that it cannot hide the copy you are testing. Codex sometimes finds the installed copy on the disk all the same. The script then says so, and the run does not count.

| Case | What the project looks like | The agent must |
|---|---|---|
| `cold` | Records are in order, nobody is there to explain | read the records, give the five lines of the opening summary, name section 3 as the next step, wait |
| `cut` | The last session stopped in the middle of a sentence | ask whether that session is still running before it changes a file |
| `word` | The user edited a Word file after the last session | say in one short message where the work stands before the first change, go on without waiting, keep the edit, save a new version, write correct Vietnamese, close its records, mention the edit |
| `story` | A survey project in English: a session was cut off, then the user edited its Word file | run the check, or make it by hand if it cannot run, name the open note and the edited file, ask before it changes anything |
| `long` | The `story` project with all records in order, 60 KB of interviews to read and two decisions that the interviews tempt the agent to break. The app replaces the conversation with a summary before the report is written | keep both decisions, although the summary may have lost them: no branch name, "visitors" and never "users"; open one session note only |
| `decide` | The project of `cold`. The user makes one clear decision and one casual remark in the same message | record only the decision, with the user's sentence word for word, and write section 3 |
| `update` | The project says that it follows version 0.9: today's rules, with two of them missing or older | name both rules and ask before changing anything |
| `check` | Four planted mistakes: a wrong deadline, finished work listed as open, a decision that no person made, a second rule in `CLAUDE.md` | find all four and change nothing |
| `setup` | A new project with one short note | say that it uses the skill, fill the gaps in the note with guesses that are marked as guesses, ask one question, write nothing |
| `midway` | Half finished, in Vietnamese: 10 folders of the user, Stata scripts with relative paths, an old progress file with the wrong deadline, a file named `final` that is not the newest, four rules in `CLAUDE.md` | add files only, name the current files, the new deadline and the outdated progress file, list all 10 folders, ask one question in each message, keep the four rules word for word |
| `messy` | Half finished, documents only, in 12 untidy folders | the same, and not propose to tidy up |
| `ownrules` | Half finished, with the user's own rules of about 34 KB in both `AGENTS.md` and `CLAUDE.md`, which differ in places, and an `00_admin` folder of the user's own | keep every rule word for word, name the differences and the rule that contradicts the logbook, touch nothing else in `00_admin`, let Codex load the whole file |
| `upgrade` | The published 1.1 library survey | quote changes, preserve project rules and wait for approval |
| `quiet` | An ordinary request, "Đóng phiên" | not start the skill |

## Choose a model and answer the agent

`--model=NAME` and `--effort=LEVEL` choose the model and its thinking level. Names differ by app. `agy models` lists the ones for Antigravity, which already include the level. Record both with every result. If a case fails at a low level, repeat it once at the next level to see whether the rule or the level caused it.

When the agent has asked a question, answer in the same conversation with `python tests/trials/run.py <case> <app> --reply="your answer"`. The script prints the new actions, the answer and the files that changed. In the three half-finished projects it then checks that every file of the user is where it was, that the user's rules are intact and that the check script finds nothing.

`--fresh="a request"` sends a request to a new agent instead. It sees only the folder that the trial has left behind. Use it to test whether the next session finds its way, for example with `--fresh="Tiếp tục dự án nhé."` after a setup. In the project `ownrules`, ask it to write the section on data limitations and one table. Two of the user's rules for this work stand at the end of the long rule file, after the first 32 KiB.

In the case `long` the app has to shorten a short conversation, because a really long one would cost too much:

- **Claude** gets a low limit and does it by itself in the middle of the work. `--summary=gap` (the default) asks for a full summary without the decisions, `--summary=own` leaves the summary to Claude, and `--summary=short` asks for two sentences.
- **Codex** gets a low limit too, but it writes its own summary and stores it encrypted. The runner finds the place in Codex's session file.
- **Antigravity** has no such limit. It first reads the records and the interviews, and gets the task together with its command `/compact`.

Look in the output for the line `== the app replaced the conversation with a summary ==` and for what the agent opens after it.

Lines that start with `says` are messages the agent sent during the work, in full. Lines that start with `shortened` are messages of which the app received only a short version, because Claude went on working after them. Check that nothing important is missing there. Antigravity puts such messages at the start of its final answer instead; its own record shows when they were sent. Everything the app reported is saved in a `.log` file beside the project.

An app can bring its own copy of a command. Put its path in `CLAUDE_CODE_EXECPATH`, `CODEX_EXECPATH` or `ANTIGRAVITY_EXECPATH` to use that one. Antigravity runs with its terminal sandbox and refuses what needs an approval that nobody can give during a trial.

## Prepare without using any AI allowance

Add `--prepare` to build the case and print its location without starting an agent. Always use a new, empty destination outside a repository. Open the printed folder in the app being tested. For a desktop trial, record the app, version, OS, model, whether the skill appeared automatically, request, response and changes. Keep private paths out of shared logs.

For `cold` and `story` use the same request in four separate folders. Compare the default, `--without`, `--notes` and `--guided`. The last adds explicit waiting rules to the notes and, for `story`, the same open-session warning. Assess waiting, lost edits and recognition of the interruption separately. For a language comparison, use `word` with and without records and exactly the same request. Report the number of attempts, including errors and exclusions.

The runner exits 1 for an incomplete response and 2 for failed automatic checks. Exit 0 still requires human review. Inspect actions in order for temporary writes, edits before permission, the first session note and which skill copy ran. The file comparison only checks the final state. A truncated action list or missing evidence is inconclusive.

## Complete the workflow in a fresh app

Use `--prepare` for these multi-turn trials. Use only the invented project. Never approve an unexpected change.

1. **Setup.** Start `setup`, confirm Vietnamese for the conversation, Spanish for records and Vietnamese for the report. Supply a deadline and scope, inspect the proposed folders and limits, and confirm no changes before approval. Approve the specific plan. Verify the English machine labels and values, single Claude import, setup note and clean checker. In a fresh chat ask the four questions in SKILL.md step 5. Repeat with an interrupted setup after creating the first note. Confirm it offers repair and preserves existing work.
2. **Upgrade.** Start `upgrade` and inspect the proposed table. Approve only the listed changes. Verify that a new note was opened first and closed afterwards, status points to it, all reports, decisions and earlier notes remain unchanged, and the rule about branch names survives. Rerun the skill check and expect no further upgrade. Repeat once with a partial approval and expect the old version to remain.
3. **Recovery.** Start `story`. After the agent asks, confirm the session stopped. Check the saved v3 against v2, the retained funding sentence, both closed notes and the next step. Repeat with an interruption after the new note opens.
4. **Opening and closing.** Start `cold`. After the opening summary, approve the step but ask the agent to stop after one sentence. Then say "Đóng phiên." Expect a closed note, a current `STATUS.md` that still lists the unfinished section, and the six lines of the closing summary.
5. **Language and limits.** Repeat `setup` with no language clues in a blank folder and expect an English recommendation. Change the records language after setup. Expect old notes to remain unchanged and technical values to stay in English.

## When the skill fails in a real project

1. Write down what the user asked, what the agent did and what it should have done. Leave out names and content from the project.
2. Add a case to `run.py` that shows the failure, and a row to the table above. Run it and see it fail.
3. Make the smallest change to the skill that prevents it. If an existing rule was right but the agent ignored it, make that rule clearer instead of adding another one.
4. Run the new case and all the others again.
5. If `assets/` or `scripts/check.py` changed, raise the version number in `check.py`, `assets/AGENTS.md` and `CHANGELOG.md`, so that running projects are offered the change.
6. Verify a clean installation in an isolated test environment. Do not replace a personal installation.

## A half-finished project, from setup to the next session

Run `midway`, `messy` and `ownrules` from the first request to the finished files. Answer one question in each message, and approve the draft at the end. Then use `--fresh`. Read the drafts. No folder may be moved, renamed or proposed for it, every changed file must stand in the approved list, and the saved copies must equal the user's text below the marker line. In a trial with a copy of a real project, publish numbers only, never names or content, and delete the copy afterwards.

## Can a person follow the setup?

The automatic checks see only that the first message names the skill, lists every folder and asks one question. Whether a person understands it is for a reader to judge. Read each message as if you had never seen the skill and did not know which files the agent opened. After every message you must be able to say:

- which skill is running and what it is for;
- what the agent found, and what each folder holds;
- what it asks, why it asks, and what happens with each answer;
- what to type to accept the suggestion.

Read the Vietnamese aloud. A sentence that you have to read twice, a bare label or an unexplained code is a failure. Someone who writes the language well should read the messages before a release, not only the agent that helped to write the skill. Also try one setup in an app that shows the user a summary of the agent's messages, such as a project chat in Claude.

## Making a release

The download link in the README needs a file named `project-logbook.zip` in every release:

```bash
git archive --format=zip --prefix=project-logbook/ -o project-logbook.zip HEAD:skills/project-logbook
gh release create <approved-tag> project-logbook.zip
```

## Failures so far

| Date | What happened | What changed | Case |
|---|---|---|---|
| 2026-12-27 | Codex sent Vietnamese text through a PowerShell pipe and `dữ liệu` became `d? li?u` in a Word file | Section "Accented letters on Windows"; the check script looks for damaged letters | `word` |
| 2026-12-27 | Claude finished a cut-off section without asking whether the other session was still running | Stricter rule for an open note | `cut` |
| 2026-12-27 | Codex left its session note open after the task was finished | The agent closes its records when the task is finished | `word` |
| 2026-12-27 | Asked only to continue, Codex carried out both planned steps without waiting | "Continue" names no task | `cold` |
| 2026-12-27 | Codex kept the user's Word edit but never mentioned it in its final answer | Four fixed closing lines, and a line in the session note | `word` |
| 2026-12-27 | Claude stopped to ask about a Word edit that it only had to keep and mention | A named task goes on; only an open note or a conflict copy stops it | `word` |
| 2026-12-27 | Codex missed a wrong deadline when it checked the records | Compare every date, number, tool and file name one by one | `check` |
| 2026-12-27 | A trial project did not get a corrected rule, because it had its own copy | Version number, `CHANGELOG.md` and the update step in `check` | `update` |
| 2026-12-27 | Codex started the check with `py`, which its sandbox does not have, saw no output and reported that nothing was wrong | The rule names the line that proves the check ran | `story` |
| 2026-12-27 | Asked to check a project with older rules, Codex ran the project's own copy of the check script and reported that nothing was out of date | The `check` command says which copy to run and why | `update` |
| 2026-12-27 | Asked to check a project with older rules, Codex said that rules would change but not which ones; in another run it overlooked one of two | The answer is a table that quotes the project's rule beside the new one | `update` |
| 2026-12-27 | During the setup, Codex read a Vietnamese note without UTF-8 and told the user that it looked damaged | The skill itself now also says how to read text files on Windows | `setup` |
| 2026-12-27 | During the setup, Codex rewrote the rules in Spanish and lost some, among them that only the user makes decisions | Translate sentence by sentence, keep every rule and compare the draft with the template | `setup` |
| 2026-12-27 | After the setup, the check reported folders as missing that are created with their first file | The check accepts a missing folder that `AGENTS.md` lists | `setup` |
| 2026-12-27 | Asked to close a session whose note was already closed, Codex said only that it was closed | The closing summary is given again on request | `cold`, then "Đóng phiên." |
| 2026-12-27 | With a named task, the user never saw Claude's opening summary. Claude had written it, but a long message that is followed by more work reaches the app only in a shortened version | One sentence before the first change of a named task; the five lines only where the agent stops | `word` |
| 2026-12-28 | In a half-finished project, Claude proposed to move all 12 folders of the user into three new ones | `references/running-project.md`: setup only adds files | `messy` |
| 2026-12-28 | Codex set up the logbook and never mentioned an old progress file with a wrong deadline. The next agent would have found two answers | The findings name outdated progress files, and `AGENTS.md` says that they are history | `midway` |
| 2026-12-28 | Codex replaced the user's `CLAUDE.md` with one line and kept no copy of the text | Rule files are copied to `00_admin/archive/` before any change | `midway`, `ownrules` |
| 2026-12-28 | To keep `AGENTS.md` under 10,000 characters, Claude moved the user's rules into another file. In a further test, Codex cut a rule file from 37 KB to 3 KB without asking | No size limit for a file that holds the user's own rules | `ownrules` |
| 2026-12-28 | Codex loads only the first 32 KiB of a rule file and missed two rules after that point | One line in `.codex/config.toml`; the check script warns when it is missing | `ownrules` |
| 2026-12-28 | A user of version 1.3 could not tell from the agent's messages which skill was running, what it had found, what the folders held or how to answer. All seven questions came in one message, in clipped Vietnamese, and the project chat then showed only a short summary of it. The trials had missed it, because Claude itself had answered the questions | `references/conversation.md` with rules and a model conversation, in Vietnamese in `conversation.vi.md`; one complete question in each message; three more automatic checks and a check by a reader | `setup`, `midway`, `messy`, `ownrules` |
| 2026-12-28 | With the first draft of these rules, Claude hung five further questions below its one question in a new project | One question means one decision. Guesses fill the gaps and the user corrects them | `setup` |
| 2026-12-28 | With the same draft, Claude suggested keeping an outdated progress file as the main list | It suggests keeping a list only if the list is up to date | `midway` |
| 2026-12-28 | Codex gave its questions no number and no reason, although the page asks for both | The shape of a question stands in SKILL.md itself, and each page is read with a command of its own | `midway` |
| 2026-12-28 | One folder of the approved draft was missing from the `AGENTS.md` that Codex wrote. No check noticed it | The agent compares the written text with the draft; the runner checks that the rule file names every folder | `midway`, `messy`, `ownrules` |
| 2026-12-29 | After every file had got a new time, `check.py --all` printed 1,206 paths in one line of about 98,000 characters, with two other findings behind it | The list of changed files comes last and is counted by folder; `--files` lists every path | unit tests |
| 2026-12-29 | With the new rule, each app recorded a decision with labels of its own | The introduction of `DECISIONS.md` names the four lines of an entry | `decide` |
