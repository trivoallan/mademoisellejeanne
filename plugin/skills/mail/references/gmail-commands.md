# Gmail commands, in Antigravity

Taken from the commands' own help on 1 January 2027. Creating a label, labelling, archiving and drafting were tried that day; the rest was not. When a command contradicts this sheet, trust the command and report the difference.

In Antigravity, Gmail is the command `gmail`, run in the shell. Read [gmail.md](gmail.md) too: its traps about searches, stars and noisy senders hold here. Its tool names do not.

| Need | Command |
| --- | --- |
| Search threads | `gmail readonly threads "in:inbox" --max 50 --json` |
| Read a whole thread | `gmail readonly get-thread THREAD_ID --json` |
| List the labels, with their identifiers | `gmail readonly labels --json` |
| Create a label | `gmail mutate create-label "Sort/Ideas" --json` |
| Label or unlabel a message | `gmail mutate add-label MESSAGE_ID LABEL_ID`, `gmail mutate remove-label MESSAGE_ID LABEL_ID` |
| Archive a thread | `gmail mutate archive --thread THREAD_ID` |
| Save an attachment | `gmail readonly download-attachment MESSAGE_ID ATTACHMENT_ID FILE` |
| Draft a reply | `gmail mutate create-draft --message MESSAGE_ID --body-file FILE --json` |
| Draft a new message | `gmail mutate create-draft --to ADDRESS --subject SUBJECT --body-file FILE --json` |
| Change a draft you wrote | `gmail mutate update-draft DRAFT_ID --body-file FILE` |

- **Ten results by default**, and the help names no next page. Always give `--max`. If you receive as many threads as you asked for, there are more: ask again with a larger `--max`, or split the search by date.
- **Labels go message by message.** To label a thread, label each of its messages. To remove a label from a thread, remove it from each.
- **Never add `TRASH` or `SPAM`** as a label: it deletes.
- **Write the text of a draft in a file** in the temporary folder, and give it with `--body-file`. Text typed in the command breaks on a quote or a dollar sign. Delete the file afterwards.
- **Never use any other `mutate` command.** Those that send, delete or change many messages at once are the ones the user blocks: see `guardrails`.
