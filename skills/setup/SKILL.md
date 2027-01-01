---
name: setup
description: Set up the personal assistant for a new user, by interview. Creates their private repository, Trello board, Gmail labels, Google Drive folder and settings, then runs a first dry run. Use when the user asks to install, set up or resume setting up mademoisellejeanne, or when a setup lacks its Drive folder.
---

# Setup

Ask four questions, create everything, run one pass that changes nothing, and stop there. Load `guardrails` first. It applies here too, except that creating the repository, the board, the labels and the Drive folder is what the user asked for.

Write to the user in their own language, in plain words. They know GitHub and Claude Code, not this plugin.

In a Claude chat the guard does not load. Stop before the first question, as `guardrails` says under "Where it works".

## 1. Check the ground

- **Connectors.** Make one read with each of Gmail, Google Calendar, Google Drive and Trello. If one is missing or signed out, name it, say where to connect it, and wait.
- **GitHub.** `gh api user --jq .login` gives the owner of the repository to come.
- **No file yet.** If the session already has a `jeanne.json` nearby, the assistant is set up. Say so and stop: settings are changed by editing that file, not by a second setup. The one exception is a file without `drive`: go to the last section.

## 2. Ask four things

Ask them together, each with the answer you propose:

1. **Language** the assistant speaks. Propose the one the user writes in.
2. **Time zone.** Propose the one their calendar or Trello profile gives, as an IANA name such as `Europe/Paris`.
3. **Calendar** to read and write. List their calendars, and propose the primary one.
4. **Name** of the file, such as "Paperwork". It names the board and the Drive folder, and in lowercase with hyphens the repository.

Ask nothing else. Everything else has a default, and the user changes it later in `jeanne.json`, once they have seen a pass.

## 3. Create the repository

Look for a repository of that name first. On the user's computer, run `gh api repos/OWNER/NAME`. In a cloud session GitHub only answers for the repositories attached to it, so try to attach this one, with push access. A refusal means that it does not exist, or that you may not see it.

| What you find | What to do |
| --- | --- |
| No such repository | Create it |
| It holds `jeanne.setup.json` | An interrupted setup: clone it, and go on from step 4 |
| It holds `jeanne.json` | Already set up. Say so and stop |
| Anything else | Not yours. Ask for another name |

Create it with `gh api user/repos -f name=NAME -F private=true`. Cloud sessions refuse this call, and that refusal is normal: do not look for another way. Give the user this link, already filled in, and wait until they say it is created:

`https://github.com/new?name=NAME&visibility=private`

Then attach it, in a cloud session. If that still fails, the Claude GitHub app has no access to it: the user grants it on GitHub, in the settings of the app.

Clone it into the folder the session started in, so that the guard finds it. **Before every push**, `gh api repos/OWNER/NAME --jq .private` must print `true`. Otherwise push nothing, and say so. Push to the default branch: `main` when the repository is still empty.

## 4. Write the draft, before creating anything else

Start from [assets/jeanne.setup.json](assets/jeanne.setup.json). Copy it to the root of the repository under the same name, and fill in the answers. Translate the names of the columns, of the labels and of the files into the user's language, and leave the keys alone. Leave the `url` of the board and of the Drive folder empty.

Then compare with what exists: the open boards, the Gmail labels from `list_labels`, and the folders at the root of Drive. If the board, the folder or one of the labels is already there, it belongs to the user. Stop, show them, and choose other names together. Never adopt or rename one.

Commit and push the draft. From then on, anything with one of these names is yours. That is what lets an interrupted setup resume: **create what the draft names and you cannot find, and nothing else.**

## 5. Create the board, the labels and the Drive folder

- **Board.** Look for it by name once more, because Trello accepts two boards of the same name. Create it private. If the user has several workspaces, ask which one. Then create the columns with `pos` 1 to 5, in the order of the draft. On 1 January 2027 a new board came without any list. If Trello added some, archive the empty ones. Write its URL in the draft.
- **Labels.** Create the five section labels and the draft label. Gmail creates the parent of `Sort/Today` by itself.
- **Drive folder.** Look for it by name once more, because Drive too accepts two of the same name. Create it at the root of the user's Drive, with `parentId` set to `root`, and share it with nobody. Write its URL in the draft.

Read all three back, and compare with the draft. Then commit and push.

## 6. Write the files

Write these three in the user's language, at the paths in the draft. See `records` for what each one holds.

| Role | Start with |
| --- | --- |
| `journal` | A title, the empty section "Known and settled", and a first entry: the setup, with its date |
| `index` | A title, one line on what the Drive folder holds, and an empty table: document with its link, date, what it established |
| `wanted` | A title, and an empty table: document, why it is needed, who has it |

Then, from the repository:

```bash
python3 "<folder of this skill>/scripts/finish.py"
```

It checks the settings, sets the oldest mail to handle to 30 days ago, starts the window now, and writes `jeanne.json` in dry run. If it stops, fix what it names and run it again. Commit and push.

`jeanne.json` comes last on purpose: once it exists, the guard refuses to create a board, a label or a folder.

## 7. Run the first pass

Follow the `pass` skill. It is a dry run: it reads the board, the calendar, the Drive folder and the last 30 days of mail, and writes a report. Show the user the briefing, and link the report.

## 8. Hand over

Say in a few sentences:

- what was created, with a link to each: repository, board, labels, Drive folder;
- that they can add documents to that folder themselves, and the next pass indexes them;
- that nothing in their mail or calendar has changed;
- **to correct the assistant**, they say so, and it proposes a local rule;
- **to run it regularly**, they schedule a session on this repository that asks for a pass, with the four connectors. Offer to create it if you have a tool for that, and do it only if they accept;
- **to let it act**, they ask you to go live, after reading a few reports: see `guardrails`.

Do not suggest going live yourself on the first day.

## Add the Drive folder to an older setup

Setups made before documents moved to Drive have no `drive` in `jeanne.json`, and the pass refuses to open. Once the user agrees:

1. Check that the Drive connector answers.
2. Get an empty folder, named after the file. In `live`, create it as in step 5. In a dry run the hook refuses: ask the user to create it in Drive and to give you its link. Do not go live for this.
3. Add `drive` to `jeanne.json`, with its `name` and `url`, and remove `files.documents`. Leave the other settings alone, `files.index` included.
4. Commit and push, after the privacy check of step 3.

Do not move the documents already in the repository. They stay readable there, and moving them is a separate decision of the user's.
