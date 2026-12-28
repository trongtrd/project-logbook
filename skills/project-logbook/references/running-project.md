# Setup in a project that is already under way

Step 1 of `setup` sends you here. This page replaces steps 2 to 6 of SKILL.md. The four rules at the top of SKILL.md still hold.

**You only add files.** Move, rename and delete nothing, and do not propose it, however untidy the folders are. Scripts, links and habits depend on where things are. If the user asks for new folders, that is a separate job after the setup.

## 1. Say what you recognised

In one sentence, tell the user that you take the project for one that is under way, and what shows it. They can correct you.

## 2. Look, within a limit

Change nothing in this step.

1. List folders and files with their dates. Count what is in large folders instead of listing it.
2. Read every rule file to its end, and note its size in bytes. Your app may have loaded only the beginning of a long one, so read it from the disk.
3. Read at most 15 documents: the plan or brief, the newest progress and handoff notes, the newest meeting notes and messages, and the newest version of each product. The newest version is not always the one named "final", so compare dates and contents.
4. Do not open raw data, archives or generated files.

For each fact, remember the file it comes from. Done when you can name the current file of each product and the next step, or say why the files do not tell.

## 3. Show what you found, and ask

Send one message with two parts.

**Findings**, each with its source file:

- **Finished**
- **Current file** of each product
- **Decisions** that later work must follow, with who made each one and when
- **Sources that disagree**, for example two deadlines: quote both, and say which one seems to be in force and why
- **Waiting for others**
- **Next step**
- **Out of date:** a progress file that no longer matches the other files
- **Not read:** the folders and documents you left out

**Questions**, numbered, each with a recommended answer. Leave out what the files answer. Always ask the first two:

1. Is another chat, app or person still working in this folder? What they have not saved is not in the files.
2. Do you want to add what an older chat knows? Give the user this request to paste there: "List the decisions I made in this chat, the work that is finished and the next step. Name the file for each." They may skip this.
3. Is each folder described correctly? Show the folders as they are, with one line each.
4. What must agents never change, share or send, and what needs approval first? Recommend that deleting, sending or publishing anything, and changing original material, always need approval.
5. The languages, apps, computers and time zone, as in step 2 of SKILL.md.

Ask a second round only if an answer opens a new question. Record only what the user has confirmed or left uncorrected. A decision made by someone else keeps that person's name.

## 4. Show the changes

**Rule files.** The user's text stays word for word. Fill in `assets/START_HERE.md`; this is the logbook part. Give only facts that the user's own text does not already give, and leave out a section that would be empty. Put it like this:

| The project has | What you do |
|---|---|
| No rule file | `AGENTS.md` is the logbook part. `CLAUDE.md` is a copy of `assets/CLAUDE.md`. |
| Only `AGENTS.md` | The logbook part goes on top of it. `CLAUDE.md` is a copy of `assets/CLAUDE.md`. |
| Only `CLAUDE.md`, with rules | Its text moves word for word into `AGENTS.md`, below the logbook part. `CLAUDE.md` becomes a copy of `assets/CLAUDE.md`. |
| `CLAUDE.md` with the line `@AGENTS.md` and more | The logbook part goes on top of `AGENTS.md`. `CLAUDE.md` stays as it is. |
| Rules of the user in both files | The same logbook part goes on top of both. List the lines that stand in only one file and ask which are right. Recommend keeping both files, and merge them only if the user asks. |

Keep the marker line `<!-- End of the logbook part. ... -->` in English and unchanged, because the check script looks for it.

**A rule file of more than 32,768 bytes**, counted with the logbook part: Codex loads only that much. Add the line `project_doc_max_bytes = 262144` to `.codex/config.toml` in the top folder. Create the file if it does not exist. In an existing file, put the line at the top and keep the rest. Tell the user that Codex reads this file only in a folder that they have marked as trusted. If your app does not let you write in `.codex`, ask for that permission, or give the user the path and the line.

**`00_admin`.** Create it, or add to the one that exists. The logbook's names in it are `STATUS.md`, `DECISIONS.md`, `SESSIONS.md`, `check.py`, `sessions` and `archive`. If one of them is already taken by something else, stop and ask. Touch nothing else in that folder.

**Contradictions.** Compare the user's rules with `assets/SESSIONS.md`, one rule at a time. For each contradiction quote both sentences. The user's rule wins unless they choose otherwise, and you then reword the sentence in this project's `SESSIONS.md`, so that the two files agree.

If the records are not in English, translate `START_HERE.md` and `SESSIONS.md` as step 3 of SKILL.md says.

Show the user, in one message:

1. the whole logbook part;
2. every file you will create or change, with one line each, and the sentence that everything else stays as it is;
3. the contradictions, and how `SESSIONS.md` will settle each one;
4. large folders of generated files or archives that you propose for `Check skips:`. The check no longer sees changes in a skipped folder, so never propose one that holds originals, drafts or final products.

Ask for approval in a paragraph of its own. Done when the user has said yes to this list.

## 5. Write

1. Save a list of all files with their sizes and times outside the project, for the comparison in step 6.
2. Copy each rule file that you will change to `00_admin/archive/`, with `before-logbook` and the date in its name.
3. Create `00_admin/sessions/`, its `_template.md` and the open setup note, which names every planned change. If setup stops here, the next agent resumes from this note.
4. Insert the logbook part above the first line of the user's text with your editing tool. If the text has to move from `CLAUDE.md` to `AGENTS.md`, copy the file first. Never type the user's text again, and never send it through a PowerShell pipe.
5. Write `SESSIONS.md`, `STATUS.md` and `DECISIONS.md`, and copy `scripts/check.py` unchanged. `STATUS.md` holds the confirmed products with their deadlines, the next steps and the open questions. `DECISIONS.md` holds the confirmed decisions with their source.
6. Remove every `{placeholder}` except in `_template.md`, and close the setup note.

## 6. Check

1. Compare each saved copy in `00_admin/archive/` with the text below the marker. They must be equal, character for character.
2. Compare the list from step 5 with the files now. Only the approved files may differ. Repair and report any other difference.
3. Run `python 00_admin/check.py --all` and resolve what it finds within the approved plan.
4. Test with a fresh agent, as step 5 of SKILL.md says. It must also name the current file of each product.

## 7. Tell the user how to use it, and how to undo it

Give the lines of step 6 in SKILL.md. Then add:

- which files are new and which rule files now begin with the logbook part. Nothing else has changed;
- the undo, in this order: first put the copies from `00_admin/archive/` back in their place, then delete the new files. The copies lie among the new files, so the other order would lose them. Say that work and rules added after the setup need a look before anything is deleted.
