# Google Sheets commands, in Antigravity

Taken from the commands' own help on 1 January 2027. Reading a tab was tried that day, and so were creating a spreadsheet and adding a tab. `raw-batch` was not. When a command contradicts this sheet, trust the command and report the difference.

In Antigravity, Sheets is the command `gsheets`, run in the shell. Read [google-sheets.md](google-sheets.md) too: its requests and its rules hold here. Its tool names do not.

| Need | Command |
| --- | --- |
| List the tabs, with their `sheetId` | `gsheets readonly info ID --json`. A tab without a `sheetId` has the number 0 |
| Read a tab | `gsheets readonly read ID 'Index!A:E' --json` |
| Read the links of the cells | `gsheets readonly read-links ID 'Index!A:E' --json` |
| Write | `gsheets mutate raw-batch ID --file FILE --json` |
| Create a spreadsheet | `gsheets mutate create --title TITLE --json` |

**Write only with `raw-batch`.** It takes the same requests as `update_spreadsheet`, in a JSON file:

```json
{"requests": [{"appendCells": {"sheetId": 123, "fields": "userEnteredValue", "rows": [{"values": [
  {"userEnteredValue": {"stringValue": "Quote"}}, {"userEnteredValue": {"stringValue": "2030-01-07"}}]}]}}]}
```

- **Use three requests only**: `appendCells`, `updateCells` and `addSheet`. Never send another one. The requests that `setup` prepares are the one exception.
- **Never use `append`, `write` or `batch`.** They split the text at each comma, or read it as if it were typed.
- **A tab whose name has a space** goes between single quotes, inside double quotes: `"'To do'!A:E"`.
- **Read back what you wrote.** Put the file in the temporary folder, and delete it afterwards.
