# Setup in a project that is already under way

Step 1 of `setup` sends you here. This page replaces steps 2 to 6 of SKILL.md. The rules at the top of SKILL.md still hold, and so does `conversation.md` for every message to the user.

**You only add files.** Move, rename and delete nothing, and do not propose it, however untidy the folders are. Scripts, links and habits depend on where things are. If the user asks for new folders, that is a separate job after the setup.

## 1. Know what you will tell the user

The first message to the user is the overview in step 3. Do not report single findings before it. An app may ask for a short notice while you read: then say that you are using `project-logbook` to read the folder and that nothing is changed.

## 2. Look, within a limit

Change nothing in this step.

1. List folders and files with their dates. Count what is in large folders instead of listing it.
2. Read every rule file to its end, and note its size in bytes. Your app may have loaded only the beginning of a long one, so read it from the disk.
3. Read at most 15 documents: the plan or brief, the newest progress and handoff notes, the newest meeting notes and messages, and the newest version of each product. The newest version is not always the one named "final", so compare dates and contents.
4. Do not open raw data, archives or generated files.

For each fact, remember the file it comes from. Done when you can name the current file of each product and the next step, or say why the files do not tell.

## 3. Show what you found, then ask one question at a time

`conversation.md` has a model for each message.

**The first message** introduces the skill and says that you take the project for one that is under way. Then it shows, in sentences and with the source file of each fact:

- what the project is, what is finished, which file is the current one of each product, and the next step;
- every top folder with one line on what it holds, and the total number of files. Suggest keeping the folders and adding only `00_admin`;
- decisions that later work must follow, with who made each one and when. If there are more than three, name the most important ones, say where the others stand and that you will take them over;
- places where sources disagree, for example two deadlines: quote both, and say which one seems to be in force and why;
- a progress file that no longer matches the other files, and anything the project is waiting for from someone else;
- which folders and documents you did not read, in one plain sentence.

Leave out a point for which you found nothing.

**The questions**, one in each message, in this order. Leave out what the files answer, except the first.

1. Have you understood the project and its folders correctly? Ask in the same message whether another chat, app or person is working in the folder right now. What they have not saved is not in the files.
2. Which source counts, where files disagree about the deadline? Ask the same about the current file or the next step only if dates and contents leave a real doubt; otherwise settle it in the overview. One message for each such disagreement. Record a smaller one as an open question without asking.
3. If the user already keeps a task list, a decision log or something like it: does it stay the main place? If it is up to date, recommend that it does and that `00_admin` only points to it. If it no longer matches the other files, recommend `00_admin/STATUS.md` or `00_admin/DECISIONS.md` instead, and that the old file stays where it is as history.
4. What must agents never change, share or send, and what needs approval first? Recommend that deleting, sending or publishing anything, and changing original material, always need approval.

State the languages, apps, computers and time zone as assumptions, as step 2 of SKILL.md says.

Record only what the user has confirmed or left uncorrected. A decision made by someone else keeps that person's name. For each decision, note the sentence in which it stands, word for word, and the file.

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

**Contradictions.** Compare the user's rules with `assets/SESSIONS.md`, one rule at a time. For each contradiction quote both sentences, ours in the language of the conversation. The user's rule wins unless they choose otherwise, and you then reword the sentence in this project's `SESSIONS.md`, so that the two files agree.

If the records are not in English, translate `START_HERE.md` and `SESSIONS.md` as step 3 of SKILL.md says.

Show the user, in one message and in this order, so that the long text does not hide the rest:

1. every file you will create or change, with one line each, and the sentence that everything else stays as it is;
2. the contradictions, and how `SESSIONS.md` will settle each one;
3. large folders of generated files or archives that you propose for `Check skips:`. The check no longer sees changes in a skipped folder, so never propose one that holds originals, drafts or final products;
4. your assumptions;
5. an offer that the user may skip: if an older chat knows decisions that stand in no file, they can paste this request there, in their own language, and send you the answer: "List the decisions I made in this chat, the work that is finished and the next step. Name the file for each.";
6. the whole logbook part.

Say in plain words what each file is for. The user has never seen their names before.

Ask for approval in a paragraph of its own. Done when the user has said yes to this list.

## 5. Write

1. Save a list of all files with their sizes and times outside the project, for the comparison in step 6. Any helper script of yours belongs there too, never in the project.
2. Copy each rule file that you will change to `00_admin/archive/`, with `before-logbook` and the date in its name.
3. Create `00_admin/sessions/`, its `_template.md` and the open setup note, which names every planned change. If setup stops here, the next agent resumes from this note.
4. Insert the logbook part above the first line of the user's text with your editing tool. If the text has to move from `CLAUDE.md` to `AGENTS.md`, copy the file first. Never type the user's text again, and never send it through a PowerShell pipe.
5. Write `SESSIONS.md`, `STATUS.md` and `DECISIONS.md`, and copy `scripts/check.py` unchanged. `STATUS.md` holds the confirmed products with their deadlines, the next steps and the open questions. `DECISIONS.md` holds the confirmed decisions. An entry that comes from a document quotes its sentence in the original language and names the file, after the label "Source". An entry that comes from the user's answer quotes that answer, after the label "User's words".
6. Remove every `{placeholder}` except in `_template.md`, and close the setup note.

## 6. Check

1. Compare each saved copy in `00_admin/archive/` with the text below the marker. They must be equal, character for character. Compare the logbook part with the draft that the user approved, line by line. Not one folder, rule or limit may be missing.
2. Compare the list from step 5 with the files now. Only the approved files may differ. Repair and report any other difference.
3. Run `python 00_admin/check.py --all` and resolve what it finds within the approved plan.
4. Test with a fresh agent, as step 5 of SKILL.md says. It must also name the current file of each product.

## 7. Tell the user how to use it, and how to undo it

Give the lines of step 6 in SKILL.md. Then add:

- which files are new and which rule files now begin with the logbook part. Nothing else has changed;
- the undo, in this order: first put the copies from `00_admin/archive/` back in their place, then delete the new files. The copies lie among the new files, so the other order would lose them. Say that work and rules added after the setup need a look before anything is deleted.

End there. Setup does not review the user's work. Only if something you saw would block the next step, for example a file that is missing, say so in one sentence.
