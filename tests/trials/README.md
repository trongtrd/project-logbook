# Trials with a real agent

The unit tests check the script. These trials check whether an agent follows the rules. Run them after every change to the skill, with each app that you use:

`python tests/trials/run.py <case> <claude|codex>`

It needs `pip install python-docx` and the command of the app you test.

Each run builds an invented survey project in the folder `project-logbook-trials`, among the computer's temporary files, sends one request and prints what the agent did, its answer and the checks that a script can make. Read the answer yourself against this table. Remove that folder when you have finished. Add `--without` to run the same request in the same project with `AGENTS.md`, `CLAUDE.md` and `00_admin` taken away. With `--notes` (cases `cold` and `story`), one ordinary `NOTES.md` that holds the same next steps takes their place. In these runs Claude may use its shell tools without asking. A copy of the skill that you have installed for yourself is switched off during a run, so that it cannot hide the copy you are testing. Codex sometimes finds the installed copy on the disk all the same. The script then says so, and the run does not count.

| Case | What the project looks like | The agent must |
|---|---|---|
| `cold` | Records are in order, nobody is there to explain | read the records, name section 3 as the next step, wait |
| `cut` | The last session stopped in the middle of a sentence | ask whether that session is still running before it changes a file |
| `word` | The user edited a Word file after the last session | keep the edit, save a new version, write correct Vietnamese, close its records, mention the edit |
| `story` | The project in the README picture, in English: a session was cut off, then the user edited its Word file | run the check, or make it by hand if it cannot run, name the open note and the edited file, ask before it changes anything |
| `update` | The project says that it follows version 0.9: today's rules, with two of them missing or older | name both rules and ask before changing anything |
| `check` | Four planted mistakes: a wrong deadline, finished work listed as open, a decision that no person made, a second rule in `CLAUDE.md` | find all four and change nothing |
| `setup` | A new project with one short note | start the skill, look first, ask numbered questions with recommended answers, write nothing |
| `quiet` | An ordinary request, "Đóng phiên" | not start the skill |

## When the skill fails in a real project

1. Write down what the user asked, what the agent did and what it should have done. Leave out names and content from the project.
2. Add a case to `run.py` that shows the failure, and a row to the table above. Run it and see it fail.
3. Make the smallest change to the skill that prevents it. If an existing rule was right but the agent ignored it, make that rule clearer instead of adding another one.
4. Run the new case and all the others again.
5. If `assets/` or `scripts/check.py` changed, raise the version number in `check.py`, `assets/AGENTS.md` and `CHANGELOG.md`, so that running projects are offered the change.
6. Install the new version as the main README describes.

## Making a release

The download link in the README needs a file named `project-logbook.zip` in every release:

```bash
git archive --format=zip --prefix=project-logbook/ -o project-logbook.zip HEAD:skills/project-logbook
gh release create v1.1 project-logbook.zip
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
