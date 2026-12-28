# Example: adding the logbook to a half-finished project

[Tiếng Việt](running-project.vi.md) | [Back to the main page](../README.md#already-in-the-middle-of-a-project)

The project is invented. The findings and questions below come from recorded trials with Claude Code (Sonnet), case `midway` in [tests/trials/run.py](../tests/trials/run.py), shortened and translated from Vietnamese.

Three months into a study of 240 shrimp farms, the user hears about Project Logbook. The folder has grown on its own: Vietnamese folder names, three versions of the report, Stata scripts that find the data by relative paths, and a progress file that nobody has updated since November.

- **You:** *"Use `project-logbook setup` for this project. It is already half finished."*

## What the AI finds

It changes nothing yet. It lists the folders and reads the outline, the meeting notes, the messages and the newest drafts. Its first message says that it is using `project-logbook` and which four steps follow. It then describes the project, tells what each of the ten folders holds and names what it found, each point with its source:

| Finding | Source |
|---|---|
| The current report is `bao_cao_final_gop y chi Lan.docx`, not `bao_cao_final.docx`. Chapter 3 stops in the middle of a sentence. | dates and contents of the three versions |
| The deadline is 15 February 2027. The outline and the progress file still say 31 December 2026. | meeting of 2 December |
| Farms in province D are left out, and no weights are used. Decided by Minh, the team leader. | meeting of 5 November |
| Lan still has to send the electricity prices. | message of 10 December |
| `tien_do.md`, the progress file, is out of date. | compared with the drafts |
| Not read: the two data files. | |

## What it asks

It asks four questions, one in each message. Each one says why it matters, what the choices lead to and which one the AI suggests:

| Question | Suggestion | You |
|---|---|---|
| 1. Have I understood the project and the folders correctly? Is anyone else working here right now? | | *"Yes. Nobody else."* |
| 2. Is the deadline 15 February 2027 or 31 December 2026? | 15 February, because the meeting is newer than the outline and the client agreed | *"Yes."* |
| 3. Should the new status file take the place of `tien_do.md`? | Yes, because the old one is out of date. It stays where it is, for reference | *"Yes."* |
| 4. Do you agree with these limits for the AI? | Never change the raw data. Ask before it deletes or sends anything | *"Yes."* |

Then it shows the draft: every file it will add or change and what each is for, what it has assumed, and the full text of its part of `AGENTS.md`.

- **You:** *"I approve."*

## What it changes after your approval

| Before | After |
|---|---|
| `CLAUDE.md` with four rules of yours | `CLAUDE.md` with the line `@AGENTS.md` |
| no `AGENTS.md` | `AGENTS.md`: a short logbook part, then your four rules word for word |
| no `00_admin` | `00_admin` with status, decisions, session rules, session notes, the check script and a copy of your old `CLAUDE.md` |
| 10 folders and their files, `tien_do.md`, the outline | the same, in the same place |

The deadline of 15 February now stands in `STATUS.md`. `AGENTS.md` says that `tien_do.md` is history. Minh's decision stands in `DECISIONS.md`, with name, date and source.

## The next chat

- **You:** *"Let's continue the project."*
- **The AI**, a new one that has seen nothing of this, reads the records. It names the current draft and the new deadline, says that the electricity prices are still missing, proposes to go on with chapter 3 in a new file, and waits for your yes.
