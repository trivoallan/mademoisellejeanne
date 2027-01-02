# In Antigravity

You are in Google Antigravity when Gmail, the calendar, Drive, Docs and Sheets are commands of the shell, and not tools. One whole pass has run there, a dry run, on 1 January 2027.

Everything in the skills holds, with these differences:

| Where a skill says | Here |
| --- | --- |
| Claude | Antigravity |
| A tool of Gmail, Google Calendar, Google Drive, Google Docs or Google Sheets | A command: the sheets named `...-commands.md` say which one |
| https://claude.ai/customize/connectors | Plugins > Installed, in Antigravity |
| https://claude.ai/new, https://claude.ai/scheduled-task | No link opens these here: name the place in Antigravity, click by click |
| Block a tool in Claude | Paste the five rules below |

Trello and YNAB keep the same tool names.

## Type a command safely

What you write in a command is read by the shell, and a mail can hold anything.

- **Put long text, and text that came from a mail or a document, in a file**, whenever the command takes one. Write the file with your file tool, in the temporary folder.
- **Put every other value between single quotes.** Replace each `'` inside it with `’`.
- **Run one command at a time**, without `;`, `&&` or a pipe. The user reads what they are asked to allow.
- **Use only the `mutate` commands that the sheets name.** Never reach the same result with another command, a script or a browser. One script is allowed, `inbox.py` of `declutter`. It repeats two of these commands, `add-label` and `archive`, on a group the user has named.

## Block the commands

They open Settings > Permissions > Terminal commands, choose **Add**, then **Deny**, and paste one rule at a time. In French: Paramètres > Autorisations > Commandes de terminal.

```text
regex:gmail mutate (send|send-draft|send-with-attachment|reply|forward|react|trash|delete-draft|delete-label|batch-modify|thread-modify|filter-apply)
regex:gcalendar mutate (delete|rsvp)
regex:gdrive mutate (share|remove-permission|trash|empty-trash|batch)
regex:gdocs mutate (share|delete-doc)
regex:gsheets mutate (share|delete|clear)
```

The five rules were tried on 1 January 2027, and they work. Tell the user that they hold in all their Antigravity conversations. Never ask them to remove one.

**To check them**, run these five commands, one by one. They only print help. A rule that is there refuses its command:

```bash
gmail mutate send --help
gcalendar mutate delete --help
gdrive mutate share --help
gdocs mutate delete-doc --help
gsheets mutate clear --help
```

A refusal here is the good answer: do not try again another way. If a command does not exist, its plugin is missing.
