# Example: a library survey

[library-survey](library-survey) is an invented project with the same story as the picture on the front page: a session that was cut off, an edit in Word, and a new session that picks up the work. Here Claude did that last session; the picture shows Codex. The folder is shown as it looked afterwards. Good places to start:

- [AGENTS.md](library-survey/AGENTS.md): the rules every agent reads first
- [STATUS.md](library-survey/00_admin/STATUS.md): what is true now, and what comes next
- [The note of the session that was cut off](library-survey/00_admin/sessions/2026-12-25_0308_report-section-2.md), as the next session repaired it
- The report before, after the interruption and finished: [v1](library-survey/04_report/report_v1.docx), [v2](library-survey/04_report/report_v2.docx), [v3](library-survey/04_report/report_v3.docx)
- [The note of the last session](library-survey/00_admin/sessions/2026-12-27_0310_finish-section-2.md)

## How it was made

A test script (case `story` in [tests/trials/run.py](../tests/trials/run.py)) wrote the starting point: the rules, two session notes, the first report and a second report that breaks off in the middle of a sentence. The script also added one sentence to section 1, in place of a user who edits the file in Word, and it chose the dates.

Claude Code (Sonnet) did the last session on its own. It wrote `report_v3.docx` and the last session note, completed the older note and brought `STATUS.md` up to date. Nobody corrected the records or the report afterwards. Only the rules in `AGENTS.md` and the script `check.py` were later brought up to the published version.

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
