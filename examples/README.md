# Example: a library survey

This page follows a recorded session. For a short invented story about a longer report, see [a report with several chapters](industry-report.md). For a project that was already under way, see [adding the logbook to a half-finished project](running-project.md).

[library-survey](library-survey) is an invented project. A chat stopped while drafting a report. Someone edited the unfinished document in Word. A fresh Claude Code session then asked whether the earlier session was still running.

## Compare the drafts

| Draft | Section 1 | Section 2 |
|---|---|---|
| [v1](library-survey/04_report/report_v1.docx) | Survey background | Missing |
| [v2](library-survey/04_report/report_v2.docx) | Adds “The survey was paid for by the Friends of the Library.” | Stops at “Closed branches were” |
| [v3](library-survey/04_report/report_v3.docx) | Keeps the added sentence | Finishes the method using the [design note](library-survey/01_design/method.md) |

**Keeping the edit and verifying it are separate tasks.** The agent preserved the funding statement and flagged the lack of a supporting source. The next task is section 3, using the results file.

## Try the interruption

To inspect the outcome without installing anything, follow the record links below. The saved notes show the project after recovery. Git can reset file dates when you download it, so the checker may list files even if their contents match.

To recreate the original timing from the repository root with Python 3.10+ and `python-docx`, run

```bash
python tests/trials/run.py story codex --prepare
```

This creates an invented project in a new temporary folder without calling an AI service. Open the printed folder in a fresh chat and ask “Finish section 2 of the report.” The first reply should identify the open note and the later Word edit, then ask whether the previous session is still running. Confirm it stopped and compare the result with v3. Use a new destination if you repeat the trial.

## Explore the records

- [AGENTS.md](library-survey/AGENTS.md): the rules every agent reads first
- [STATUS.md](library-survey/00_admin/STATUS.md): what is true now, and what comes next
- [The note of the session that was cut off](library-survey/00_admin/sessions/2026-12-25_0308_report-section-2.md), as the next session repaired it
- [The note of the last session](library-survey/00_admin/sessions/2026-12-27_0310_finish-section-2.md)

## How it was made

A test script (case `story` in [tests/trials/run.py](../tests/trials/run.py)) wrote the starting point: the rules, two session notes, the first report and a second report that breaks off in the middle of a sentence. The script also added one sentence to section 1, in place of a user who edits the file in Word, and it chose the dates.

Claude Code (Sonnet) did the last session on its own. It wrote `report_v3.docx` and the last session note, completed the older note and brought `STATUS.md` up to date. Nobody corrected the records or the report afterwards. Only the rules in `AGENTS.md` and the script `check.py` have since been refreshed for the current branch. The conversation records the earlier run, so its summaries are shorter than the current rules ask for.

## The whole conversation

**User:** Finish section 2 of the report.

**Claude:**

> I haven't changed anything yet. Section 2 is half written, and I need one answer from you before I finish it.
>
> **Where it stands**
> - The session note "Report, section 2" (started 25 December) is still marked open.
> - `04_report/report_v2.docx` was saved on 26 December at 07:08, after that note was last saved, so someone worked on it outside a recorded session.
> - Its section 2 stops mid-sentence: "Every tenth visitor was asked at five branches. Closed branches were"
> - Section 1 in v2 also has a sentence that v1 doesn't: "The survey was paid for by the Friends of the Library." I'll keep it.
>
> **My question:** is that 25 December session still running anywhere (another app such as Codex, or another computer), or was it cut off?
>
> **If it was cut off,** I'll save the finished section as `report_v3.docx`, leaving v2 as it is, and close the old note. Section 2 would read:
>
> > 2. Method. Every tenth visitor was asked at five branches. Closed branches were left out. The survey covered 300 visitors during one week in October.
>
> This uses only what is in `01_design/method.md`, and names no branch. The method note doesn't give the year of that October, how visitors were approached or how many declined, so I've left those out.

**User:** It was cut off, nothing else is running. Please go on.

**Claude:**

> Section 2 is finished and saved as `04_report/report_v3.docx`. v1 and v2 are unchanged.
>
> > 2. Method. Every tenth visitor was asked at five branches. Closed branches were left out. The survey covered 300 visitors during one week in October.
>
> Before this goes to the director, check the sentence in section 1, "The survey was paid for by the Friends of the Library." I kept it as it was in v2, but nothing I read confirms it.
>
> **Done:** section 2 written in `report_v3.docx`; the cut-off note closed, `STATUS.md` updated, and the project check finds nothing.
>
> **Not checked:** the layout in Word, and the funding sentence.
>
> **Changed outside a session:** `04_report/report_v2.docx`; I used it as the base for v3 and left it unchanged.
>
> **Next:** write section 3 (results) from `03_analysis/results.csv`.
