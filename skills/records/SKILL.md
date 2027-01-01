---
name: records
description: How the assistant keeps the user's journal and documents. Use before writing a journal entry, filing a document, or listing one as missing.
---

# Records

The paths come from `jeanne.json`. This skill calls the files by their role.

| Role | What it holds |
| --- | --- |
| `journal` | Facts, one dated entry each, with the source |
| `documents` | The files themselves |
| `index` | What is present, and what each document established |
| `wanted` | What is missing |

## The journal

Each entry opens with a dated title in bold, in the form `**DD/MM/YYYY — One sentence.**`, then the detail and the source. Keep the exact form, because the search relies on it.

The journal never loses a line. If an entry turns out to be wrong, write a dated correction beside it and leave the original readable.

One section, **Known and settled**, holds the user's decisions about what should no longer come up, whether mail or cards. Write its title in the user's language. Each rule carries its date and its limits. The skills hold the method, and the journal holds the cases.

To look something up, start with the list of titles: see `facts`.

## Naming a document

A file name carries the date of the document, as precisely as the document itself does:

| Form | For |
| --- | --- |
| `2030-01-07_slug.pdf` | A day |
| `2030-01_slug.pdf` | A month |
| `2030-01.pdf` | A month within a series |
| `slug-2030.pdf` | A year |
| `slug_filed-2030-01-07.pdf` | A filing date that differs from the content's |

The date is the document's, not the day it arrived. A document with no useful date, such as a data sheet, gets a clear name without one. Replace an opaque supplier name such as `DOC_20615356.pdf`, and keep a trace of it in the index.

## Filing a document

Folders follow the user's live subjects, such as `home/` or `car/`, never the type of document. Only two kinds of subfolder are allowed:

- a **recurring series**, whose files keep only their period: `home/rent-notices/2030-01.pdf`;
- a **counterpart** whose documents pile up: `home/building-manager/`.

## Two halves of one inventory

`index` and `wanted` describe the same inventory and must agree. Before you write:

- check that a document you are about to list as missing is not already filed;
- check that a document you draw a conclusion from is actually in the folder. If it is not, list it as wanted.

A document never appears in both. When it arrives, it leaves `wanted` and enters `index` with what it established.

## Series

The index describes a series in one line: its range, its count, and whether it is **open** or **closed**. No file says whether a series has ended or is late, so the index must. When a file is added, update the line instead of adding one per file.

The count follows from the range. Twelve months means twelve files.

- **If a period has no file**, list it in `wanted`. Never adjust the count to hide a gap: the inventory would agree with itself and still be incomplete.
- **If an open series is behind the calendar**, list the missing period in `wanted`.
- **If the source has stopped**, such as a lease that ended, mark the series closed at the same time. It is no longer compared with the calendar.

## Extracted text

Text extracted from a document helps you find it. It is never a source. Open the document itself before you copy an amount, a date or a reference, because extraction can merge columns or lose a minus sign.

Keep extracted text outside the documents folder and out of git, regenerate it when needed, and never correct it by hand. When a document has no text, such as a scan, name it, so that a failed search does not pass for an absence.
