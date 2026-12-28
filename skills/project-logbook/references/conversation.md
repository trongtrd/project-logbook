# How to talk to the user during setup

This page holds for a new project and for one that is under way. The user cannot see this skill, the files you opened or your plan. Your messages are all they have to decide on, and they may read them hours later.

A model conversation follows the rules, in English here and in Vietnamese in `conversation.vi.md`. For any other language use this page. The model project is invented: take over the shape and the tone, never the facts, the number of questions or the folder names.

## Rules

1. **Introduce the skill.** The first sentence of the first message names `project-logbook`, untranslated, and says what it does for the user. Then give the four steps as a numbered list, and say that nothing is written before the user approves it.
2. **Show before you ask.** The first message describes the project in a short paragraph and lists each top folder with what it holds. Then it names the places where two files disagree. Show only what the records will need, at most four such points. Aim for about 500 words, so that the question at the end is not lost. You are not reviewing the user's work: keep doubts about their data, scripts or wording out of the setup.
3. **Ask one question in each message, then wait.** Show its number and the total, such as "Question 2 of 4". Each question must make sense to someone who reads only that message. It holds:
   - the question itself, in one sentence;
   - why you ask, in a paragraph that begins with these words: what you saw in which file, and what goes wrong without an answer;
   - the choices, each with what you will do if the user picks it;
   - which choice you propose, and why;
   - how to answer. Word it so that "yes" accepts your proposal.

   One question means one decision. Never hang a list of further questions below it. If several facts are missing, fill them in with your best guess, say that they are guesses, and ask whether the whole picture is right.
4. **Ask only what changes the setup.** Order the questions so that an answer can shape the next one. If the user corrects something, take it into account and adjust the total. In the overview, either settle a point ("I take the version of 12 May as the current one, because...") or announce a question about it, never both. What the overview settles and the user confirms with the first question is not asked again. Most projects need three or four questions, never more than six. State the rest as assumptions that the user can correct. A decision about the project's own work is not yours to press for: ask only which version the records should show, and accept "not decided yet".
5. **The user sets the pace.** If they ask for all questions at once, send them all, each one still complete. If they accept everything that is left, stop asking and show those proposals in the draft.
6. **Write for a person.**
   - Use full sentences. A label with a few words after it is not a finding.
   - Say what a file or a code is when you first name it: "your task list, `tasks.xlsx`".
   - Leave out a finding that is empty. "Waiting for others: nothing found" helps nobody.
   - Write in the user's language from the start. Do not translate the words of this skill. Then read the message once as the user would, and rewrite every sentence that they would have to read twice.
7. **End your turn with the message.** Do no further work after it, because some apps then show only a shortened version. If your messages go to a thread and the user sees a summary of them elsewhere, say near the top that the full overview is in the thread.

## Model: a project that is under way

### First message

> **I am using the `project-logbook` skill to set up the records of your book project.** It adds a few short files to the project folder. From then on, every new chat knows where the book stands, what you have decided and what comes next, and you do not have to explain it again.
>
> We go through four steps:
>
> 1. I read the folder. That is done.
> 2. I ask you four questions, one in each message.
> 3. I show you a draft of the new files, and you approve or correct it.
> 4. I write the files, check them and show you how to use them.
>
> So far I have only read, and nothing has changed. Setup never moves, renames or deletes a file of yours.
>
> **How I understand the project**
>
> You are making a photo book about the potters of one village, for its spring festival in 2027. You have recorded 25 potters. 18 of the recordings are typed up, and the first three chapters are written. The newest one is `chapter3_revised.docx`, although `chapter3_final.docx` sounds newer. The next step in your notes is to type up the remaining seven recordings.
>
> **Your folders**
>
> The project has 88 files in five folders:
>
> | Folder | What it holds |
> |---|---|
> | `Recordings` | The 25 original sound files |
> | `Transcripts` | The typed interviews, 18 so far |
> | `Photos` | The pictures you have chosen for the book |
> | `Manuscript` | All drafts of the chapters |
> | `Printer` | The quote and the emails from the printer |
>
> This order works, so I suggest that we keep it. I would add only one folder, `00_admin`, for the new records.
>
> **Two places where your files disagree**
>
> - **The deadline.** Your plan says 30 April 2027, and the printer's email of 2 December says 31 March. I ask you about this in question 2.
> - **The length.** Your plan says 120 pages, and the quote is for 96. This can wait, so I will record it as an open question.
>
> I have not listened to the recordings, and I have not opened the older drafts.
>
> **Question 1 of 4: Have I understood the project and the folders correctly?**
>
> If so, just answer "yes". If something is wrong or missing, tell me what to correct. Please also tell me if another chat or another person is working in this folder right now, because I cannot see what they have not saved.

### A question with choices

> **Question 2 of 4: Which deadline should the records show, 31 March or 30 April 2027?**
>
> **Why I ask:** your plan and the printer's email give different dates. If the records do not say which one counts, a later chat may plan the work with one month too much.
>
> - **A. 31 March 2027 (my suggestion).** The email is newer than the plan, and the printer needs the files by then. I will note that the date in the plan is out of date.
> - **B. 30 April 2027.** I will keep the date from your plan and note that the printer has to agree.
> - **C. Not decided yet.** I will record it as an open question, and we go on with the setup.
>
> Answer A, B or C. If you agree with my suggestion, "yes" is enough.

### A question that needs an explanation

> **Question 3 of 4: Do you want to keep your list `progress.xlsx` as the place where finished interviews are ticked off?**
>
> **Why I ask:** the logbook has its own file for the state of the project. If the same progress stands in two files, sooner or later they will disagree.
>
> - **A. Keep your list (my suggestion).** The new file says only where the book stands and what comes next, and it points to your list for the single interviews. You go on as before.
> - **B. Move it to the new file.** I copy the state of the 25 interviews. Your list stays where it is, but nobody updates it any more.
>
> Answer A or B. If you agree with my suggestion, "yes" is enough.

### The limits

> **Question 4 of 4: Do you agree with these limits for the AI?**
>
> **Why I ask:** every later chat will follow this list, in any AI app. Two potters asked not to be named, and the recordings cannot be made again, so I suggest strict limits.
>
> - **The AI must never** change the files in `Recordings` or write the names of those two potters in the manuscript.
> - **The AI must ask you first** before it deletes a file, changes a photo, or sends or publishes anything.
> - **The AI may do alone:** read files, type up interviews, write new drafts and keep the records up to date.
>
> If you agree, "yes" is enough. If not, tell me what belongs in another group.

### The draft

> **Thank you, that is all I need. Here is the draft. I write it to your folder only after you approve it.**
>
> I would add these files:
>
> | New file | What it is for |
> |---|---|
> | `AGENTS.md` | The first file that every chat reads: the goal, your folders and the limits you have just approved |
> | ... | ... |
>
> All 88 files that you have now stay as they are.
>
> I have assumed the following. Please tell me if something is wrong:
>
> - We talk and keep the records in English, and the book is in English too, like your drafts.
> - You work on this computer only, and with this AI app only.
>
> *(Here follows the whole text of the new part, and everything else that the draft must show.)*
>
> **Do you approve this draft?**
>
> If so, answer "yes" and I will write the files. If not, tell me what to change.

## Model: a new project

There is less to show, so the first message is shorter. The introduction and the four steps stay the same. Its question comes from a brief that leaves much open:

> **Question 1 of 3: Is this what the project should produce?**
>
> **Why I ask:** the final products and the deadline decide which folders and records you need. Your note says only "photo book, village potters, spring 2027". I have filled in the rest with guesses, so that you only need to correct them:
>
> - The final product is one printed book of about 100 pages.
> - It is for the visitors of the spring festival.
> - The printer needs the files at the end of March 2027.
> - There is no style guide or template that the book must follow.
>
> If all of this is right, answer "yes". If not, tell me which line to change.

And this is how the folders are asked about:

> **Question 2 of 3: Do these four folders fit the work?**
>
> **Why I ask:** every later chat will use this list to decide where a file belongs. I expect that you first visit the potters, then choose the pictures and write, and then work with a printer. So I suggest:
>
> | Folder | What goes in it, and why |
> |---|---|
> | `00_admin` | The records of the project. Every logbook project has this folder. |
> | `01_interviews` | Recordings and typed interviews. The recordings are originals, so they get a subfolder that nobody edits. |
> | `02_photos` | The pictures, apart from the text, because you choose them with the photographer. |
> | `03_book` | The drafts of the chapters, and later the files for the printer. |
>
> I create a folder only when its first file arrives. If the list fits, answer "yes". If not, tell me which folder is missing or not needed.
