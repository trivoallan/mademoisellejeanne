# Google Sheets connector

Tried on 1 January 2027, unless stated otherwise. Connectors change: when a call contradicts this sheet, trust the call and report the difference.

- **Write only with `update_spreadsheet`**, with `appendCells` or `updateCells`, and every value as `stringValue`. The text arrives as it is. Never write another way, and never remove a line, a column or a tab.
- **Why.** `update_values` and `append_values` read a text as if it were typed: `007` became `7`, `1,50` became `1,5`, and `=1+1` became a formula.
- **Add a line** at the end of a tab, here with a link on its first cell:

  ```json
  {"appendCells": {"sheetId": 123, "fields": "userEnteredValue,userEnteredFormat.textFormat.link", "rows": [{"values": [
    {"userEnteredValue": {"stringValue": "Quote"}, "userEnteredFormat": {"textFormat": {"link": {"uri": "https://drive.google.com/file/d/EXAMPLE/view"}}}},
    {"userEnteredValue": {"stringValue": "2030-01-07"}}]}]}}
  ```

- **Change a cell** with `updateCells`. Its `start` counts from zero, header included: `B2` is `"rowIndex": 1, "columnIndex": 1`. Set `fields` to `userEnteredValue`, or the link of the cell goes too. Give a `stringValue` to every cell in `rows`, and leave out the cells that do not change: a cell listed without a value is emptied. Read the line again just before, because the user may have sorted the tab.
- **Add a tab** with `addSheet` and its `title`, then its header with `appendCells`. The answer gives the `sheetId`.
- **The user's budget is another file**, with its own rules: see the skill `month`.
- **In French, call a tab a "feuille"**, as Google Sheets does, and never an "onglet".
- **The actions tab** has rules of its own: see the skill `board`.
- **Empty a cell** with an empty `stringValue`.
- **`sheetId` is not the position of the tab.** Ask `get_spreadsheet` for `sheets.properties.title` and `sheets.properties.sheetId`.
- **Link to a cell**, to send the user to the right line: `https://docs.google.com/spreadsheets/d/<spreadsheet id>/edit#gid=<sheetId>&range=B2`. Here the range counts from one, header included. Find the line first, by reading the tab just before: the user may have sorted it. Without the `sheetId`, give the link of the spreadsheet, and name the tab and the line. Not tried yet, on 2 January 2027.
- **Read a tab** with `get_values`, as `Index!A:E`. Put a name with a space between single quotes. Empty lines and cells at the end are left out, so a line may be shorter than the header.
- **Read the links** with `get_spreadsheet`, `includeGridData` and the field `sheets.data.rowData.values.hyperlink`. `get_values` does not show them.
