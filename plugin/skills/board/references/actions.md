# The actions tab

Nobody has tried it in a real pass yet, on 1 January 2027. When a call contradicts this sheet, trust the call and report the difference. To read and write a tab, follow the Google Sheets sheet of `records`.

The opening prints the tab, its `sheetId`, the user's word for each state, and the lines that need a look.

## The columns

| Column | What it holds | Whose it is |
| --- | --- | --- |
| Action | One action, in the imperative | Yours |
| State | One of the states of the settings, in the user's words | Both |
| Date | The due date, as `2030-01-07`, or nothing | Yours |
| Theme | The name of its theme, or nothing | Yours |
| Done when | The criterion, in one sentence | Yours |
| Context | What is at stake, and the pointer to the journal | Yours |
| Notes | Whatever they want | The user's. Read it, and never write in it |
| Created on | The day the line was written | Yours |
| Last seen | The state you left the line in | Yours |
| Moved on | The day the line last changed, as `2030-01-07` | Yours |
| With | Who the action depends on, as the people tab spells it, or nothing | Yours |

The user may correct any cell. Their correction stands.

`closed` is the last state: the line has been dealt with. Nothing removes a line.

**Moved on** feeds the weekly review. Write today in it whenever you create a line, or change its action, its state or its date. Do the same for a state the user changed, when you copy it into Last seen. If the column is not there yet, see "Set it up" in `review`.

**With** is column K. If it is not there yet, see "Set it up" in `references/people.md`, in the skill `pass`. Filling it in is not a change that Moved on records.

## Write

- **A new action** is a new line at the end, with `appendCells`. Leave the notes empty. Write the same word in State and in Last seen.
- **Find the line again just before each change.** Read the tab, and look for the action by its text. The user may have sorted it, so a line number from the opening may be wrong by now. If two lines have the same text, compare the other cells. If you still cannot tell, change neither, and ask.
- **When you change a state**, write Last seen with the same word, in the same call. State and Last seen stand on each side of the notes, so they take two `updateCells`. Moved on and With go with the second. Never send a change that covers the notes: it would erase them.

## What the user changed

The tab keeps no history. **Last seen** replaces it: when it differs from State, the user changed the state since.

| What the opening prints | What it means |
| --- | --- |
| `the user moved it from triage`, now `closed` | This is not a task: write the rule that follows |
| `the user moved it from` another state, now `closed` or `done` | They closed it: ask the closing question if its criterion deserves one |
| `the user moved it from waiting`, now `todo` | Ask the closing question |
| `the user moved it from` any other state | Take note, and ask nothing |
| `not closed yet` | Ask the closing question, unless it was already asked. Then set it to `closed` |
| `the user wrote it` | Rewrite it to the standard anatomy, and fill in the empty columns. If it has no state, choose one |
| `wake date` | It has come or has passed: see "The columns" in `board` |
| its date `cannot be read` | Rewrite it as `2030-01-07` if only one day is possible, such as "13/01/2030". Otherwise ask |
| `not one of the settings` | Ask which state they meant, and change nothing |

**Copy State into Last seen at the end**, in step 8 of `pass`, just before the line that closes the window. Do it for the lines the user changed, once their question is in the briefing. Done earlier, a pass that fails would lose the question. Leave a line you could not read as it is.

## Limits

- **A line the user deletes leaves no trace.** You may propose the same action again. Tell them once to write the state `closed` instead, with the link to the tab.
- **Nothing warns them between two passes.** The tab sends no reminder. Name in the briefing every deadline that falls before the next pass.
- **Only the user opens this file.** Someone who follows actions with others needs Trello.
