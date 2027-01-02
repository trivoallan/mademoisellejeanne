# Open a pass in Antigravity

One whole pass has run there, a dry run, on 1 January 2027. When a command contradicts this sheet, trust the command and report the difference.

Read `references/antigravity.md` in the skill `guardrails` first. Then follow step 1 of `pass`, with what changes here. From `mail`, `calendar` and `records`, read the sheets named `...-commands.md`.

## Find the spreadsheet

```bash
gdrive readonly search --name-contains 'Mademoiselle Jeanne' --type spreadsheet --max 100 --json
```

Run `gdrive readonly info ID --json` on each result. Keep the files whose owner has `"me": true`, then choose as [configurations.md](configurations.md) says. Its parent, in `parents`, is the private folder.

The user may use the same spreadsheet with Claude. Go on from it: the window starts at the last pass, whoever made it. **Two passes never run at the same time.** If the user says that one is running in Claude, wait until it has ended.

## Read what the opening needs

| What | Command |
| --- | --- |
| The title and `sheetId` of each tab | `gsheets readonly info ID --json`. A tab without a `sheetId` has the number 0 |
| A tab | `gsheets readonly read ID 'Actions!A:Z' --json` |
| Who can open a file or a folder | `gdrive readonly permissions ID --json` |
| The local rules, the dry-run reports | `gdrive readonly ls FOLDER_ID --json` |

## What to give the script

- **`commands` replaces `tools`.** Check the five rules as `guardrails` describes, and write `refused` or `open` for each command:

  ```json
  "commands": {"gmail": "refused", "gcalendar": "refused", "gdrive": "refused", "gdocs": "refused", "gsheets": "open"}
  ```

- **Leave out `connections`, `own` and `configured`.** Only one Google account was tried here. If the settings name others, the opening says that they have no Gmail tools. Go on without them, and say so in the briefing.
- **Write the JSON in a file**, in the temporary folder, and give it on the standard input: `python3 "<folder of this skill>/scripts/open.py" < FILE`. Delete it afterwards: it holds private data.

If the script prints "this rule is missing", show the rule to the user, ready to paste.

## During the pass

- **Questions.** Use the tool that shows question cards, whatever its name. Without one, write a numbered list.
- **A report or a file that Drive refuses**: see "When Drive refuses to write" in the Drive sheet of `records`. If the report of a dry run cannot be saved, show it whole in the conversation, and say that it was not saved.
- **A scheduled pass** has not been tried here. Do not offer one.
