# Several Google accounts

Checked with two Gmail accounts on 1 January 2027. Nobody has tried it yet with two calendars, two Drives or a scheduled pass. When a call contradicts this sheet, trust the call and report the difference.

## Recognise them

Claude gives each account its own tools. The **main account** keeps the plain server name, such as `Gmail`. The server of another account ends with eight characters, as in `mcp__Gmail_0a1b2c3d__search_threads`. The description of its tools begins with `Account label:` and the name the user gave it.

Some tools load on demand: search for `gmail`, `calendar` and `drive` before you conclude that there is only one account. Reading these descriptions opens nothing in the account.

Give the opening script one line in `connections` for each of these servers, with its name and its label. Leave the main account out.

If the configuration you opened lives in another account, that one is its main account, and the account with plain names is one of the others: see [configurations.md](configurations.md).

Check the name of the server before each call. Until a pass has opened, and in an account the user did not choose, call nothing, not even to read, except the search that lists the configurations.

## The list

It is in the tab `tabs.accounts`, one line per account other than the main one.

| Column | What it holds |
| --- | --- |
| Account | The label, as Claude shows it |
| Use | `sort`, `read` or `ignore`. These words stay in English |
| Since | The oldest mail to handle, like `mail.since`. Empty for `ignore` |
| Folder | The link of a documents' folder in that account, if the user wants one. Only for `sort` |

| Use | What you may do there |
| --- | --- |
| `sort` | Everything you do in the main account: sort the mail, write drafts and events |
| `read` | Read, and change nothing, not even a label or a draft |
| `ignore` | Nothing. Do not read it, except to list the configurations |

An account that holds another configuration can only be ignored here. If the user says that another configuration already follows an account, ignore it here too: an account belongs to one configuration.

Only the user chooses. Never change a `Use`, except to write down their answer. If Claude shows a new label for an account, the account is closed until the user corrects the line: give the link to it.

## An account the user did not choose

The opening prints "connected, not chosen". Tell the user **once**, in part 4 of the briefing: its name, that you read nothing in it, and the three choices. In `live`, add its line with `ignore`, so that the next pass stays silent. If the setting `tabs.accounts` is missing, add the tab with its header first, then the setting. In a dry run, write nothing and say it in the report.

When they choose `sort` or `read`, write the date of that day minus 30 days as `Since`, unless they give another. The choice counts from the next opening.

## During a pass

Do steps 3 to 5 in the main account, then in each account marked `sort` or `read`, with its own `after:` term.

- **Labels.** In an account marked `sort`, create the labels of the settings that are missing, at the first `live` pass. If one of these names already exists there before your first pass, it belongs to the user: sort nothing in that account, and ask. Labels have other identifiers in each account.
- **A draft or an event** goes in the account that received the mail. For a `read` account, the event goes in the main calendar, and the text of the reply in the briefing.
- **A document** goes in the main documents' folder, or in the `Folder` of its account if the line gives one. Check who can open that folder too. The index stays the only one.
- **The themes.** The look at 12 months covers the accounts marked `sort` and `read`.
- **The briefing.** Name the account of a line when it is not the main one.
- **An account that does not answer**, or that has no tools here: go on with the others. Begin the briefing with it, and give the link to reconnect it: https://claude.ai/customize/connectors. Conclude nothing from its silence. Only the main account stops the pass.

The spreadsheet, the journal, the private folder and the board do not depend on these accounts.
