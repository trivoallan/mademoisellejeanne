# Google Drive connector

Taken from the tool descriptions on 1 January 2027. Only the reads marked "tried" were tried, and no write was. Connectors change: when a call contradicts this sheet, trust the call and report the difference.

- **The folder's identifier** is the end of its URL, after `/folders/`.
- **List the whole folder**, subfolders included, with `'FOLDER_ID' in ancestors`. A file moved recently may take a moment to appear. Continue while there is a `nextPageToken`.
- **No result is an empty object**, `{}`, without an error. Tried.
- **Upload** with `create_file`. Always give `parentId`, or the hook refuses. Set `disableConversionToGoogleType` to true, or Google turns PDFs and pictures into Google Docs.
- **Send a file without typing its content.** The description of `create_file` says how to reference a file on disk. To save an attachment to disk, use the Gmail tool that downloads attachments. It refuses files over 12 MB.
- **The content of a file cannot be replaced.** `update_file` changes its name, its folder and its description, nothing else.
- **Files the connector did not create** may refuse any change. Check `canEdit` before a new name and `canMoveItemWithinDrive` before a move, both in `get_file_metadata`.
- **Who can open a file** is in `get_file_permissions`, one entry per person, group or link. Tried on a private folder: one entry, of type `user` and role `owner`. The types `anyone` and `domain` are the ones that stop the filing.
- **A file opened on its own**, in a private folder, shows in `'FOLDER_ID' in ancestors and visibility != 'limited'`.
- **Is a file gone?** Ask `get_file_metadata` for its identifier. `trashed` must be true, or the file not found.
- **`read_file_content` stops at 80 pages** of a PDF. Download the file to read the rest.
- **Sharing, asking for access and moving to the trash** are refused by the hook.
