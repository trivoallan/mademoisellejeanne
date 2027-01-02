---
name: setup
description: Set up the personal assistant for a new user. Creates their Google Drive folders, journal, settings and list of actions, then runs a first dry run. Use when the user asks to install, set up or resume setting up mademoisellejeanne, to move their actions from Trello to the spreadsheet, or to move records kept in a GitHub repository to Google Drive.
---

# Setup

Announce four choices that the user can correct, create everything, run one pass that changes nothing, and stop there. Load `guardrails` first. It applies here too, except that creating the board if they want one, and the Drive folders, is what the user asked for. When a step names a file of another skill, load that skill to reach it.

Write to the user in their own language, in plain words, and as "Your voice" in `guardrails` says. They know Claude and Google Drive, not this plugin, and may never have seen a command line. Do not mention scripts or files they will not open.

**In Antigravity**, where Google is a set of shell commands, read [references/antigravity.md](references/antigravity.md) before step 1: it says what changes.

## 1. Say what you read, then check the ground

Before you read anything, say this in a few sentences, and wait for the user's "ok":

- **if several Google accounts are connected**, you read only the main one, and those they will choose. Name them as Claude labels them: see `references/accounts.md` in the skill `pass`;
- for the setup itself, you look at the list of their calendars, the folders at the root of their Drive, and the names of their Gmail labels. You open no mail;
- before the first pass, you will say what a pass reads, and ask again;
- what you read passes through Claude, so through Anthropic's servers. What you keep goes into their own Drive;
- you send, share and delete nothing. Claude asks for their agreement before each action, except in Auto mode or for a tool they set to "Always allow". Advise them to stay out of Auto mode, and to read what Claude asks. Do not ask them to block anything yet: see "Going live" in `guardrails`.

**If the user asks for another configuration**, follow [Add a configuration](#add-a-configuration) before you read anything.

Then make one read with each of Gmail, Google Calendar, Google Drive, Google Docs and Google Sheets. Add Trello only if the user asked for it. If one is missing or signed out, name it, give the link to connect it, https://claude.ai/customize/connectors, and wait.

Then look for the spreadsheet of this configuration, as the first step of `pass` does:

| What you find | What to do |
| --- | --- |
| Nothing | Go on. If the user keeps their records in a repository, go to the last section |
| `mode` is `setup` | An interrupted setup: take the answers from it, and go on from step 4 |
| `mode` is anything else, and they ask to leave Trello | Follow [Move the actions out of Trello](#move-the-actions-out-of-trello) |
| `mode` is anything else | Already set up. Say so and stop: settings are changed in the spreadsheet, and you give its link. If they want a second one, for other Google accounts, offer [another configuration](#add-a-configuration) |

Until the first pass opens, create only what this skill lists. Send nothing, delete nothing, and do not touch the mail.

## 2. Announce four choices

Do not ask about them. Say what you chose, in one short list, and that one sentence is enough to correct any of it:

1. **Language** the assistant speaks: the one the user writes in.
2. **Time zone**: the one their calendar gives, as an IANA name such as `Europe/Paris`.
3. **Calendar** to read and write: the primary one. If they have others, name them.
4. **Documents' folder**: a new one, with a name such as "Paperwork". If they already keep their documents in a folder, they can paste its link instead: see "Adopt the user's folder" below. Say that the private folder and the spreadsheet are always called "Mademoiselle Jeanne".

Wait for their answer. One that corrects nothing accepts all four. Ask about one only if your reads do not settle it, such as a calendar without a time zone.

**Only if several Google accounts are connected**, ask one question for each account other than the main one, except those that hold another configuration: what may you do there? Use the `AskUserQuestion` tool, or the one that shows question cards under another name. Search the tools that load on demand before you fall back on a list. Propose "only read it" first, then "sort it like the main one" and "ignore it". Write each answer in the list `accounts` of the draft of step 3, as `{"account": "<its label>", "use": "read"}`, with `sort`, `read` or `ignore`. Read nothing in these accounts before the first pass opens.

**The actions go in a tab of the spreadsheet.** Do not ask about it. If the user says that they want Trello, set `trello` to `true` in the draft of step 3, and give the board the name of the documents' folder. It needs a Trello account and its connector. Say that the setup keeps the actions in one place, and that only Trello lets them follow actions with others.

Ask nothing else. Everything else has a default, and the user changes it later in the spreadsheet, once they have seen a pass.

### Adopt the user's folder

Only one folder can be adopted. If their documents are in several, they pick the main one, or group the others inside it first. Read it with `get_file_metadata`, and who can open it with `get_file_permissions`. Refuse it, say why, and ask for another one or propose a new one, if:

- it is not a folder, or you cannot read it;
- its `owner` is not the user. A folder received from someone else, or in a shared drive, can be shared or closed without them;
- it has no `parentId`: it is the root of their Drive, which holds everything;
- `canAddChildren` is false: nothing could be filed there.

Then tell them, and wait for their agreement:

- you list every file in it by name, subfolders included, and open one when a subject needs it. Nothing inside can be set apart, so they first take out what you must not see, in the folder you link again;
- you file new documents in their subfolders, and never rename, move or delete what is already there;
- who can open the folder will see the documents you add. Name these people. If the folder itself is open by a link or to an organisation, nothing is filed until they close that access.

Write its title as `drive.name` and its link as `drive.url` in the draft of step 3, before you build the spreadsheet. Otherwise a setup that resumes would create another folder.

## 3. Write the spreadsheet first

Copy [assets/draft.json](assets/draft.json) into the folder the session started in, and fill in the choices. Translate the names of the columns, states, labels, tabs and headers into the user's language. In French, the tab `Passes` is called `Topos`, and `Wanted` is `Papiers manquants`. The columns `Subject` and `Document` are `Affaire` and `Papier`. Leave the keys alone, and the links empty, except the one of an adopted folder.

Then compare with what exists: the Gmail labels, the open boards with Trello, and the folders at the root of Drive. If the board, one of the labels, the documents' folder or a folder "Mademoiselle Jeanne" is already there, it belongs to the user. Stop, show them, and choose other names together. Never take over or rename one. The only exception is the documents' folder they gave you the link of.

With Trello, if the user already has other open boards, the new one may cover the same ground. Show their names, and ask what the new board is for. Write the answer as the board's `scope`, instead of "everything".

If something else already sorts this mailbox, such as another assistant or a scheduled task, say that the two would undo each other's work once this one is `live`, and that one of them must stop first.

```bash
python3 "<folder of this skill>/scripts/setup.py" book draft.json book.xlsx
```

It sets the oldest mail to handle to 30 days ago, starts the window now, and prints the cells still to fill in. Then:

1. Create the private folder "Mademoiselle Jeanne" at the root of Drive, with `parentId` set to `root`. Share it with nobody.
2. Upload `book.xlsx` into it under the title `Mademoiselle Jeanne`, which a pass looks for. Let Google turn it into a spreadsheet: see below.

**Uploading a file.** Give `create_file` a reference to the file, as its description explains. Only if the reference is refused, give its content in base64. The type is `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`.

From then on, anything with a name from this spreadsheet is yours. That is what lets an interrupted setup resume: **create what the spreadsheet names and you cannot find, and nothing else.** The Gmail labels are the exception: see step 4.

## 4. Create the rest

Write each link in its cell as soon as you have it, with `updateCells`: see the Sheets sheet of `records`.

- **In the private folder**: a folder for the local rules, a folder for the dry-run reports, and the journal. The journal is a Google Doc made from the template `assets/journal.md` of the skill `records`, translated, with today's date on its first entry.
- **The documents' folder**, at the root of Drive, only if `drive.url` is empty. Look for it by name once more, because Drive accepts two of the same name.
- **The board**, only with Trello. Look for it by name once more, because Trello accepts two as well. Create it private. If the user has several workspaces, ask which one. Then create the columns with `pos` 1 to 6, in the order of the boards tab. On 1 January 2027 a new board came without any list. If Trello added some, ask the user to archive them, with the link of the board.

**Do not create the Gmail labels.** A dry run uses none. The skill `mail` creates them in `live`, under the names of the spreadsheet.

Read everything back, and compare with the spreadsheet. Then write `dry-run` beside `mode`, or `observer` if the user's language is French. It comes last on purpose: it says that the setup is complete.

## 5. Run the first pass

The user agreed to the setup, not yet to this. Say what a pass reads, and wait for a new "ok":

- **at each pass**, you read their mail since 30 days before the setup, the calendar they choose, and the assistant's two folders. Add their board if they asked for Trello;
- **once, during the first pass**, you look more widely to find the themes of their life. You look at 12 months of mail (senders, subjects, previews) and of events (titles). You also look at the names of the files in their whole Drive. You open none of them;
- **once, during that same pass**, you open a few mails they sent in the last 12 months, to look for one matter they may have left without an answer;
- if they refuse the wider look, the rest works without it. Add their refusal to the journal, under "Known and settled", so that no pass asks again.

If they refuse the pass, go to step 6, and say that they can ask for it another day.

Follow the `pass` skill. Its opening checks every setting. If it stops, fix what it names and open again. Once it accepts, the setup is over: create no other board or label.

It is a dry run: it reads the actions, the calendar, the documents' folder and the last 30 days of mail, and writes a report. It looks for one matter they may have forgotten: see `pass`. It also proposes a first list of themes, if the user agreed to the wider look: see `themes`. Show the user the briefing, and link the report. End this first briefing with one sentence on how to correct you. In French: « Si je me trompe, dites-le-moi : [je corrige](https://trivoallan.github.io/mademoisellejeanne/guides/repondre-et-corriger/). » No later pass repeats it.

## 6. Hand over

Say in a few sentences:

- what was created, with a link to each: folders, spreadsheet, journal. An adopted folder was not created: give the number of files found in it;
- that they can add documents to the documents' folder themselves, and share it. If they have an older folder of documents, they can move it inside in Drive: the next pass lists it, and changes nothing in it. The private folder must stay private, or the assistant stops;
- that nothing in their mail or calendar has changed. Your labels will appear in Gmail only once they let you act;
- that they can ask you to watch a matter, or where it stands, in one sentence;
- that their actions are in a tab of the spreadsheet, which they never have to open. To note an idea between two passes, they tell you, send themselves a mail, or add a line;
- **to correct the assistant**, they say so, and it proposes a local rule;
- **to run it regularly**, they first block the tools, as "Block the tools" in `guardrails` says: with one left open, a scheduled pass changes nothing. Skip this if the opening printed "guard on". Then they schedule a task, at https://claude.ai/scheduled-task, that asks for a pass, with the five Google connectors, and Trello if they use it. Its text must name the skill: "Run the `pass` skill of mademoisellejeanne". With several configurations, it names its own too: see [Add a configuration](#add-a-configuration). Offer to create it if you have a tool for that, and do it only if they accept;
- **to remember to come back**, whether or not they schedule a task, they can put a repeating reminder in their own calendar, on the days that suit them. Nothing else calls them back without a scheduled task, which a free account does not have. Give the link that fills this reminder in, see "Messages that stand alone" in `guardrails`, with its text in their language, such as "New conversation with Claude: run a pass". With several configurations, it names theirs. Do not create the reminder, even if they ask: in a dry run you do not touch the calendar;
- **to follow a budget**, which is optional, they add lines to the settings, whose link you give. `budget.plans`, one line per plan, holds the name of a YNAB plan, and `budget.file` the link of a Google Sheets budget. Say what it implies before they do: the assistant then reads the accounts and payments of those plans, which pass through Claude, and may show other people's. It never changes YNAB. In the budget file it writes only the cells they list: see `month`;
- **to let it act**, they write the word for `live` in the spreadsheet themselves, when they choose. Give the link to the cell, and the one documentation link of this message: « Quand vous voudrez, vous pourrez [me laisser agir](https://trivoallan.github.io/mademoisellejeanne/guides/laisser-jeanne-agir/). » Give one sign that the time has come: three reports in a row, on different days, with nothing to correct. Say that it is advice, not a condition: they may go sooner, later or never. Explain the five points of "Going live" in `guardrails`, the way back included.

Do not suggest going live yourself on the first day, and do not repeat this sign in the briefings: give it again only if they ask.

## Add a configuration

A second configuration lives in its own Google account, and shares nothing with the first: see `references/configurations.md` in the skill `pass`. If a pass was opened in this conversation, ask for a new one.

1. List the configurations. If one is unfinished, offer to resume it.
2. Ask for a **name**, such as "Club", and which connected account it uses. Offer only accounts that hold no configuration. If another configuration follows this account, they first set it to `ignore` there: give the link to that cell.
3. That account needs its own connection to Gmail, Google Calendar, Google Drive, Google Docs and Google Sheets. If one is missing, say where to add it: https://claude.ai/customize/connectors, the connector, then "Add another account". Wait.
4. If it is not the account with plain names, note its five servers, as `configurations.md` describes. Use only its tools from now on.
5. Follow this setup from the reads of step 1. Call the spreadsheet `Mademoiselle Jeanne - <name>`, and the private folder too. Propose a documents' folder that carries the name.
6. At the end, give the text of its scheduled task, which names it: "Run the `pass` skill of mademoisellejeanne for the configuration Club". **The tasks that already exist must name theirs too**, or they will stop: show the user which text to change. The first configuration is called "Mademoiselle Jeanne".

Change nothing in the other configurations. To resume an interrupted one, choose its account first, then go on from step 4 of the setup.

## Move the actions out of Trello

An existing setup keeps Trello until the user asks for this. Work in a new conversation, outside a pass, and only when the user is there. It works in `dry-run` and in `live`.

1. Read the settings, the boards tab, and who can open the private folder. If it is not private, stop.
2. Read every open card of every board in the settings, with its comments and checklists, page by page. Show the number of cards per column. Say that the boards will stay as they are, and that their scopes disappear, because one tab holds everything. If others can open a board, say that they will no longer see what follows. Wait for the user's agreement.
3. Add the tab with `addSheet` and its header: the `actions` header of [assets/draft.json](assets/draft.json), translated. If an earlier attempt left the tab there, compare it with the boards and add only what is missing.
4. Write one line per card, in the order of the header. A card of the someday column takes that state. The label gives the theme, today is the creation date, and "Last seen" repeats the state. "Moved on" takes the day of the card's last change. The notes take the comments and every checklist, word for word. It is the only time you write in them. Keep the rest of a description in the context. "With" takes the line of that name, if the card has one. Leave "Last seen" empty for a card without a `Context` line or a `Notes` checklist, because the user wrote it.
5. Read the tab back. Compare the number of lines with the number of cards, in each state, and every date. If something is missing, name it, add it, and do not go on before the two agree.
6. Add one setting per state, from `actions.triage` to `actions.closed`, with the words you used. Change the line `tabs.boards` last, in one call: `tabs.actions`, and the name of the new tab. Until then the next pass still uses Trello.
7. Say that the next pass uses the tab, and that the user may close the boards themselves. Change nothing in Trello.

To use Trello later, the user creates a board with its columns. They fill in a boards tab, with the `boards` header of the draft, then write `tabs.boards` in place of `tabs.actions`. Nothing copies the actions back: say so first.

## Move records kept in a repository

Before version 0.5.0, the journal, the index, the settings and the rules lived in a GitHub repository, with a `jeanne.json` at its root. The user opens a session on that repository, up to date, and asks for the move. The Trello board, the labels and the documents' folder stay as they are.

1. Check the ground as in step 1.
2. Copy `assets/draft.json` outside the repository, and translate its tabs and headers. Then run `setup.py move <repository> draft.json book.xlsx`. It prints the number of lines it took from each file, and the lines it could not place. Show the latter to the user.
3. Create the private folder and upload `book.xlsx`, as in step 3.
4. Upload the journal and each local rule as a Google Doc, from the files themselves, with the type `text/markdown`.
5. Create the folder of the dry-run reports. If the settings have no `drive.url`, create the documents' folder too. Fill in the remaining cells.
6. **Compare before you finish.** Read back each tab, the journal and the rules. The number of lines, of dated titles and of rules must match what the script printed. Otherwise say what is missing, and leave `mode` on `setup`.
7. Write `dry-run` beside `mode`, or `observer` in French, whatever the old settings said, and run a pass.

Change nothing in the repository, and delete nothing: the user decides what becomes of it. Say that the old dry-run reports and the documents filed in it stay there, and that a pass scheduled on it must be replaced.
