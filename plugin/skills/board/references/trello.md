# Trello connector

Checked on 1 January 2027, unless stated otherwise. Connectors change: when a call contradicts this sheet, trust the call and report the difference.

- **Cards come with their checklists and comments**, up to 25 of each. `checklistsHasMore` and `commentsHasMore` say when there are more. The comments field was there on every card read, but none of them had a comment.
- **Lists are paginated.** `list_by_board` returns a few columns at a time. Continue while `hasNextPage` is true, or whole columns go missing.
- **Archived cards** need `filter: "archived"`. They keep the column they were archived from.
- **Moves and archiving** appear in the board's `list_activity`, with their dates. Use it to find what changed since the window. From the tool's description, not yet tried.
- **Dates are in UTC.** Convert them to the user's time zone before you show them.
- **The Trello inbox** is not a board. Read it with the inbox tool.
- **`mark_done` is not the done column.** It ticks the card where it stands. Use `move`.
- **Make only these changes:** create, update, move, archive and label a card, create a checklist, a label, and the someday column. Leave `boardId` out of a move, or the card may go to a board that others read.
- **`With` on an older card**: add the line the next time you change its description. Do not rewrite the whole board for it.
- **Labels.** Read them with `list_labels`, which wants the board's `id`, not its link. `get` takes the link and returns the `id`. Create one with `create_label`, a name and a color. Do it only in `live`, on a board of the settings, and never change a label. From the tools' descriptions, not yet tried.
- **The someday column.** Create one list per board at most: the one the boards tab names as `someday`, in `live`. Use `trelloWriteList` with `create`, the board's `id` and that name. Look for it with `list_by_board` first, because Trello accepts two of the same name. Not yet tried.
- **Comments reach other members of the board**, so never write one. Tell the user instead.
