# Changes to the logbook rules

The newest version comes first. A number with three parts, such as 1.3.1, changes only the skill and leaves the rules of every project as they are. An entry lists what a project set up with the version before must change. The new text is in `assets/AGENTS.md`, `assets/sessions/_template.md` and `scripts/check.py`. In a project with `00_admin/SESSIONS.md`, the session rules stand in that file and the new text is in `assets/SESSIONS.md` and `assets/START_HERE.md`.

## 1.4 (2026-12-30)

- **During a session, decisions:** the agent quotes the sentence in which the user made a decision. Without such a sentence, the point goes under "Questions for the user" in `STATUS.md`. The introduction of `00_admin/DECISIONS.md` names the lines of an entry, and one of them holds the quote. Entries from before the update stay as they are.
- **Check script:** the list of changed files comes last, with one line for each file. More than 30 files are counted by folder, and `--files` lists every path. After Git or a sync program had given every file a new time, `--all` had printed about 98,000 characters for 1,206 files, with other findings hidden behind them.

## 1.3.1 (2026-12-28)

Nothing to change in a project that already has a logbook: its rules and its check script stay at 1.3. Only the conversation during `setup` is new. The agent now says that it uses `project-logbook`, shows the project and its folders before it asks, and asks one complete question in each message. `references/conversation.md` and `references/conversation.vi.md` hold the model.

## 1.3 (2026-12-28)

`setup` now also fits a project that is already under way. A project set up with 1.2 keeps its files and its layout. Only these entries concern it:

- **Check script:** knows the layout for projects that were under way, where `00_admin/SESSIONS.md` holds the session rules. It also says when `AGENTS.md` is longer than Codex loads.
- **Size limits:** the agent shows the user the new text before it shortens a rule of theirs. In a trial, Codex had cut a user's rules from 37 KB to 3 KB because the file was over the limit.
- **Project, style guides and templates:** new optional line that names the guides and templates which the products must follow. Leave it out if there are none.

## 1.2 (2026-12-27)

- **Check script:** report possible edits within a minute, compare against the latest named session by date, validate records and warn about incomplete scans. A folder that `AGENTS.md` lists may be missing until its first file arrives. Use `--all` for all affected paths.
- **Accented letters on Windows:** avoid risky conversions and follow project approval rules for cleanup.
- **Start of a session, step 1:** use `--all` with 1.2, check the origin of unfamiliar scripts and disclose a partial fallback.
- **Start of a session, step 5:** after "continue" the agent gives an opening summary of five fixed lines, ends its turn and waits for approval. A named task is the approval to start it: the agent sends one sentence before the first change and carries on. Project limits and required approvals take precedence. Resolve affected unclear notes and incomplete checks.
- **Start of a session, questions:** a question that changes no file needs no summary.
- **Start of a session, open notes:** open a new note before repairing a confirmed interruption.
- **Start of a session, outside edits:** compare contents because save times alone cannot identify an edit.
- **During a session, first change:** include small corrections, use a unique name in the project time zone, group long lists and preserve unresolved changes.
- **During a session, versions:** keep document versions unless explicit project rules say otherwise for Git-tracked documents.
- **End of a session, first paragraph:** the user gets the closing summary on request, also when the note is already closed.
- **End of a session, step 3:** investigate findings within permissions and report unresolved questions.
- **End of a session, step 4:** the closing summary has two new lines, for the progress of the whole project and for open questions.

## 1.1 (2026-12-27)

First public version.

- **Languages:** the values `open`, `closed` and `none` after the four labels also stay in English. The check takes a translated `closed` for a session that was cut off.
- **Start of a session, step 1:** the check always prints a line that starts with `Checked:`. If that line is missing, the check did not run. Codex had called it with a command that its sandbox does not have, saw no output, and reported that nothing was wrong.
- **Start of a session, last paragraph before "If the check found a problem":** an agent that works on a part of another agent's task leaves the session steps out.
- **During a session:** the note lists the files that the check reported as changed; a small correction needs no new note; program code and files that Git tracks are edited in place.
- **Size limits:** counted in characters, no longer in KB, so that every alphabet has the same room.
- **Check script:** it reports an empty record, text left over from the template and a session note that is gone. It no longer takes correct Spanish, Chinese or links for damaged letters, it recognises damaged Russian, Greek and Chinese, and a damaged Word file does not stop it.

## 1.0 (2026-12-27)

First installed version. Changes since the trial version 0.9:

- **Accented letters on Windows:** new section, placed before "Start of a session". Windows PowerShell had turned Vietnamese letters into `?` in a Word file.
- **Start of a session, step 5:** with a named task the agent goes on, and stops only for an open note or a conflict copy that concerns the files. "Continue" names no task, so the agent suggests a step and waits.
- **Start of a session, "An open note":** ask the user whether that session is still running before changing any file it names.
- **End of a session, first paragraph:** close the records when the task is finished, without waiting to be told.
- **End of a session, step 4:** a closing answer of four fixed lines, one of them for files changed outside a session. `00_admin/sessions/_template.md` has a line for the same files.
- **Check script:** looks for damaged accented letters and compares version numbers.
