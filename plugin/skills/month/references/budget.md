# The user's budget file

Tried on 1 January 2027 on a small invented file. When a call contradicts this sheet, trust the call and report the difference.

This Google Sheets file belongs to the user. Two things decide what you may write in it: the setting `budget.file`, and the column "Budget cell" of the flows. The user writes both. Show them the text to copy, such as `Charges!F5`, with the link to the cell that takes it. Never write it yourself.

For each flow with a budget cell:

1. Read the whole line, with `get_values`. Its first cell must still hold the text of "Budget label". If not, a line was added or moved: write nothing at all in this file, and say which line no longer matches.
2. Read the cell with `get_spreadsheet`, `includeGridData` and the field `sheets.data.rowData.values.userEnteredValue`. If it holds a `formulaValue`, leave it, and tell the user.
3. Take the amount from the last document that states it. For a salary, that is the net amount paid on the last payslip filed. If that document is for an earlier month, the amount is estimated. Keep the sign the cell already uses. If nothing falls due this month, leave the cell and say so.
4. If the value is already right, write nothing.
5. Write one cell per request, as a number:

   ```json
   {"updateCells": {"start": {"sheetId": 123, "rowIndex": 4, "columnIndex": 5}, "fields": "userEnteredValue",
     "rows": [{"values": [{"userEnteredValue": {"numberValue": 84.5}}]}]}}
   ```

6. Read the cell again, and keep both values for the briefing.

Formulas that use the cell follow by themselves. Never write a text, a formula or a format, nor any cell the user did not list. A flow without a line in the budget is proposed in the briefing, and the user adds the line.
