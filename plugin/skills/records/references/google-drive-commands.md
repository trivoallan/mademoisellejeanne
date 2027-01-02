# Google Drive commands, in Antigravity

Taken from the commands' own help and a few trials on 1 January 2027. When a command contradicts this sheet, trust the command and report the difference.

In Antigravity, Drive is the command `gdrive`, run in the shell. This sheet replaces the one for the Google Drive connector.

| Need | Command |
| --- | --- |
| List one folder | `gdrive readonly ls FOLDER_ID --json` |
| Find by name | `gdrive readonly search --name-exact NAME --parent-id FOLDER_ID --json` |
| Search inside the documents | `gdrive readonly search --content-contains WORD --max 100 --json` |
| Read what Drive knows of a file | `gdrive readonly info FILE_ID --json` |
| Who can open it | `gdrive readonly permissions FILE_ID --json` |
| Download it | `gdrive readonly download FILE_ID --out FILE` |
| Create a folder | `gdrive mutate mkdir NAME --parent FOLDER_ID --json` |
| File a document | `gdrive mutate upload FILE --parent FOLDER_ID --json` |
| Move, rename | `gdrive mutate mv FILE_ID FOLDER_ID`, `gdrive mutate rename FILE_ID NAME` |

- **The folder's identifier** is the end of its URL, after `/folders/`.
- **`ls` shows one folder.** To list the documents' folder whole, run it again in each subfolder.
- **Searches stop at 25 results** by default. Give `--max`. If you receive as many as you asked for, there are more.
- **Always give `--parent`**, or the file lands at the root of the Drive.
- **Two files can have the same name** in one folder: look before you upload.
- **Use no other `mutate` command.** Those that share or delete are the ones the user blocks: see `guardrails`.

## When Drive refuses to write

On 1 January 2027, `mkdir` and `mv` failed each time with a 403, `rateLimitExceeded`, and `upload` worked once in two. It is not the user's fault: Google's plugin seems to have one quota for all its users. Reading still worked, and so did the commands for Docs and Sheets.

1. Wait one minute, then try the same command again. Try three times at most.
2. Before each new try, look whether the file or the folder is there: a command that failed may have worked.
3. If it still fails, go on with the pass. The thread that brought the document stays in the inbox, as `mail` says for a document not filed yet.
4. Name in part 1 of the briefing what is left to file. Say that Google refused, and that the next pass will try again.

Any other error is not this one: do not try again, and say what it was.
