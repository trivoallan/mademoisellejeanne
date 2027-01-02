---
name: records
description: How the assistant keeps the user's journal and documents. Use before writing a journal entry, filing a document, or listing one as missing.
---

# Records

Everything is in the user's Google Drive, in two places:

- **the documents' folder**, `drive.url` in the settings. The user opens it from a phone, adds files to it, and may share it with someone;
- **the private folder**, which holds the rest. Only the user may open it.

| Role | Where | What it holds |
| --- | --- | --- |
| `journal` | A Google Doc, `files.journal` | Facts, one dated entry each, with the source |
| `index` | The tab `tabs.index` of the spreadsheet | The documents filed, with what each one established |
| `wanted` | The tab `tabs.wanted` | The documents still to get: what, why it is needed, who has it |

Headings and columns are in the user's language. Recognise a tab by its name in the settings, and a column by its position. In French, a document is « un papier », never « une pièce », and filing it is « classer ». A tab, a folder or a column that already exists keeps its name.

Read these sheets before your first call to each connector:

- [references/google-drive.md](references/google-drive.md)
- [references/google-docs.md](references/google-docs.md), for the journal, the rules and the reports
- [references/google-sheets.md](references/google-sheets.md), for the settings and the lists

In Antigravity, Google is a set of shell commands. Read these instead: [google-drive-commands.md](references/google-drive-commands.md), [google-docs-commands.md](references/google-docs-commands.md) and [google-sheets-commands.md](references/google-sheets-commands.md).

## The private folder stays private

The journal holds income, debts and other people's data, and the local rules command the assistant. **Check who can open the private folder when a pass opens, and again just before you write in it**, dry-run reports and late answers included. Its only entry must be the user, as owner. Check the file you are about to change in the same way.

If anyone else can open it, write nothing, say who, and stop the pass. Give the link to what is open: the user closes the access in Drive.

## The journal

Each entry opens with a dated title in bold, in the form `**DD/MM/YYYY — One sentence.**`, then the detail and the source. Keep the exact form: it is how a reader, and you, pick out the titles.

**To list every title**, read the whole journal with `read_file_content`, which returns it as Markdown, and take each line that starts with `**` and a date. If the tool saves a long journal to a file, this lists them:

```bash
grep -nE '^\*\*[0-9]{2}/[0-9]{2}/[0-9]{4} — ' JOURNAL
```

A new fact goes at the end of the document, and a decision at the end of its section.

The journal never loses a line. If an entry turns out to be wrong, write a dated correction beside it and leave the original readable.

One section, **Known and settled**, holds the user's decisions about what should no longer come up, whether mail or cards. Each rule is an entry like the others, with a dated title, and it states its limits. The skills hold the method, and the journal holds the cases.

To look something up, follow "Searching the file" in `facts`.

## The index

One table, with one line per document or series:

| Column | What it holds |
| --- | --- |
| Document | The name, linked to the file in Drive, or to the folder for a series. The link is on the cell |
| Date | The document's date, or the range of a series |
| What it established | The facts drawn from it |
| State | One of the five states below |
| Note | The supplier's file name if you replaced it, the count of a series, the date a file was found gone |

| State | Meaning |
| --- | --- |
| filed | The document is in Drive, or still in an old repository |
| unread | The file is in Drive, listed by its name only. Nobody has opened it for the index |
| absent | The file is gone from Drive |
| open | A series that still receives files |
| closed | A series that has ended |

Write the state in the user's language, with the same word every time.

**A line without a state** comes from an older file. At the next pass in `live`, fill it in, keep the rest of the line as it is, and say in the briefing that you did it. In a dry run, only announce it in the report.

## Naming a document

A file name carries the date of the document, as precisely as the document itself does:

| Form | For |
| --- | --- |
| `2030-01-07_slug.pdf` | A day |
| `2030-01_slug.pdf` | A month |
| `2030-01.pdf` | A month within a series |
| `slug-2030.pdf` | A year |
| `slug_filed-2030-01-07.pdf` | A filing date that differs from the content's |

The date is the document's, not the day it arrived. A document with no useful date, such as a data sheet, gets a clear name without one. Replace an opaque supplier name such as `DOC_20615356.pdf`, and keep it in the note of its index line.

## Filing a document

Folders follow the user's themes, such as `home/` or `car/`, never the type of document. `themes` says how a theme is born, and when to create its folder. A document that fits no theme goes at the root of the documents' folder. Only three kinds of subfolder are allowed:

- a **subject** the user accepted, such as `home/works/`;
- a **recurring series**, whose files keep only their period: `home/rent-notices/2030-01.pdf`;
- a **counterpart** whose documents pile up: `home/building-manager/`.

**The user's own folders come first.** In a folder they arranged, file a document where they would look for it, even if they sort by year or by type. Create a folder only when none of theirs fits, and say so in the briefing. The name of the file still follows the section above.

To file one:

1. Check who can open the folder: see below.
2. Look in the folder for a file of the same name. Drive accepts two of them.
3. Upload the file as it is, without turning it into a Google Doc.
4. Write its line in `index`, with the link Drive returns. The link survives a new name or a new folder.

If an account has a folder of its own in the tab `tabs.accounts`, its documents go there. All the others go in the documents' folder.

Never put a document in the private folder. An index line without a link is a document that stayed in an old repository: leave its line as it is, and do not call it missing.

## Who can open the documents' folder

Check the folder at every pass, before you file anything. Check a subfolder too, just before you file in it: it can be more open than the folder.

- **Anyone with the link, or a whole organisation**, can open the folder: file nothing. If it is only a subfolder, file nothing in that one. Say so first in the briefing. Give the link to what is open: the user closes the access in Drive.
- **Named people** can open it: go on, and name them in the briefing.
- **A file already there is open** by a link or to an organisation, and its folder is not: go on filing. Name the file in the briefing, with its link, and write the date you did so in the note of its index line. Do not repeat it at every pass.

If you cannot tell for a folder, file nothing in it.

## What the user changed in Drive

At every pass, compare the folder and its subfolders with the index, by the identifier in the link.

| What you find | What to do |
| --- | --- |
| A file the index lacks | Open it, and add its line where it stands. Propose a name and a folder in the briefing |
| A file renamed or moved | Correct its line. Ask nothing |
| A line whose file is gone | Set its state to absent, with the date in the note, and ask once in the briefing whether it was meant |

If the user did not mean to lose the file, list it in `wanted` too, and leave its index line absent. When it comes back, file it, update that line, and remove it from `wanted`.

### Many files at once

A folder the user already had, adopted at setup or moved inside later, brings its files all at once. When **more than 20 files** are missing from the index, do not open them:

1. Add one line per file, with its name and link, and the state **unread**. Leave the date and what it established empty, even if the name suggests them. Do not group them into a series.
2. Skip the shortcuts: they point to files outside the folder.
3. Propose no new name or folder for them, now or later. Draw no missing document from them, and no gap in a series.
4. Give their number in the briefing, by subfolder, and not one line each. In a dry run, give it in the report, and list them again at the next pass.

If the pass cannot list them all, say how many are left. The next pass goes on.

**Open an unread file when a subject needs it**: a card, a mail, a question or a flow that it may settle. Then fill in its date and what it established, and set it to filed. Until then, its name is a hint and never a source.

### The user's own files

Rename or move the user's file only after they agree. Drive may refuse, because you did not create it: then they do it themselves.

A file is gone when Drive says so for that very file. An empty list proves nothing.

## When Drive does not answer

Go on with the pass. The threads whose document you could not file stay in the inbox, as `mail` says. Name them in the briefing. Do the same when the folder is open to anyone, or when a file is too large to upload. In that last case, ask the user to add it to the folder, with the link of both.

## Two halves of one inventory

`index` and `wanted` describe the same inventory and must agree. Before you write:

- check that a document you are about to list as missing is not already filed, in the index and in Drive;
- open an unread file whose name may be that document, before you list it as missing;
- check that a document you draw a conclusion from is actually in Drive. If it is not, list it as wanted.

When a document arrives, it enters `index` and leaves `wanted`: empty the cells of its line, because nothing removes a line. Ignore empty lines when you read. The document enters with what it established. Only an absent document the user wants back is in both.

## Series

The index describes a series in one line: its range, its count, and its state, **open** or **closed**. No file says whether a series has ended or is late, so the index must. When a file is added, update the line instead of adding one per file.

The count follows from the range. Twelve months means twelve files.

- **If a period has no file**, list it in `wanted`. Never adjust the count to hide a gap: the inventory would agree with itself and still be incomplete.
- **If an open series is behind the calendar**, list the missing period in `wanted`.
- **If the source has stopped**, such as a lease that ended, mark the series closed at the same time. It is no longer compared with the calendar.

## Searching the documents

Drive searches inside the documents. The text it shows helps you find one, and is never a source. Open the document itself before you copy an amount, a date or a reference, because extraction can merge columns or lose a minus sign.

Drive may find no text in a document, such as a scan. Name those you know of, so that a failed search does not pass for an absence.
