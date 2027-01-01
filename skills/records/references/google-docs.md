# Google Docs connector

Tried on 1 January 2027, unless stated otherwise. Connectors change: when a call contradicts this sheet, trust the call and report the difference.

- **Create a Doc** with the Drive tool `create_file`, `contentMimeType` set to `text/markdown` and the text in Markdown. Headings, bold and links become those of the Doc.
- **Read it** with the Drive tool `read_file_content`, which returns Markdown. Blank paragraphs may appear as lines of spaces.
- **Change it** with `update_doc`. First call `read_doc`, for the `revisionId` and the positions. Give the identifier back as `writeControl.requiredRevisionId`. If the Doc changed in between, the call is refused: read it again. Never write without it: you could overwrite a newer version.
- **Add an entry** with `insertText`, at the `endIndex` of the last paragraph of the section minus one, starting with a line break. In the same call, set `bold` to true on the title and to false on the rest, because new text takes the style of its neighbour. Positions count in UTF-16 units.
- **Nothing is removed.** Never delete or replace text. A mistake gets a dated correction beside it.
- **`read_doc` is long**: many lines for one paragraph. Use it to write, and `read_file_content` to read.
