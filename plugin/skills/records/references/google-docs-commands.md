# Google Docs commands, in Antigravity

Taken from the commands' own help on 1 January 2027. Adding a line to a Doc was tried that day; the rest was not. When a command contradicts this sheet, trust the command and report the difference.

In Antigravity, Docs is the command `gdocs`, run in the shell. This sheet replaces the one for the Google Docs connector.

| Need | Command |
| --- | --- |
| Read it, as Markdown | `gdocs readonly read DOC_ID --comments=false` |
| Create one from Markdown | `gdocs mutate import-md FILE --title TITLE --folder FOLDER_ID --render-math=false --render-diagrams=false --json` |
| Add an entry at the end | `gdocs mutate batch DOC_ID --md-file FILE --render-math=false` |
| Add an entry at the end of a section | `gdocs mutate batch DOC_ID --md-file FILE --before '## Facts' --render-math=false` |

- **Write the text in a Markdown file first**, in the temporary folder. Delete the file afterwards.
- **Always give `--render-math=false`.** Otherwise two amounts in dollars may be taken for a formula.
- **`--before` takes the heading that follows the section**, as the Doc writes it.
- **Always give `--folder`**, or the Doc lands at the root of the Drive, outside the private folder.
- **If `import-md` is refused** as the Drive sheet describes, try `gdocs mutate create --title TITLE --folder FOLDER_ID --json`, then add the text with `batch`.
- **Read the Doc just before you write, and just after.** The command does not notice a change made in between.
- **Check the title of the entry.** It must be in bold, alone with its date, and the detail must not be.
- **Nothing is removed.** Never use `--replace-all`, `--clear`, `--update`, `write`, `replace`, or the operation `delete-range`. A mistake gets a dated correction beside it.
