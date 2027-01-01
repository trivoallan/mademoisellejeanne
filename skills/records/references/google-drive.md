# Google Drive connector

Tried on 1 January 2027, unless stated otherwise. Connectors change: when a call contradicts this sheet, trust the call and report the difference.

- **The folder's identifier** is the end of its URL, after `/folders/`.
- **List the whole folder**, subfolders included, with `'FOLDER_ID' in ancestors and trashed = false`. Without the second term, files in the trash came back too. Continue while there is a `nextPageToken`: one page of two files had another after it.
- **No result is an empty object**, `{}`, without an error.
- **Upload** with `create_file`. Always give `parentId`, or the file lands at the root of the Drive. Set `disableConversionToGoogleType` to true, or Google turns PDFs and pictures into Google Docs.
- **Send a file without typing its content.** The description of `create_file` says how to reference a file on disk. A file under `/tmp` was refused, and one under the home folder accepted. To save an attachment to disk, use the Gmail tool that downloads attachments. From its description, not yet tried, it refuses files over 12 MB.
- **Two files can have the same name** in one folder. A second upload makes a second file, without an error.
- **The content of a file cannot be replaced.** `update_file` changes its name, its folder and its description, nothing else. Change the name and the folder only. The link stays the same after a new name and a move.
- **Files the connector did not create** may refuse any change. Check `canEdit` before a new name and `canMoveItemWithinDrive` before a move, both in `get_file_metadata`. Folders the user had made showed false for both, and true for `canAddChildren`: a file can be added to them, which was not tried.
- **Whose folder is it?** `get_file_metadata` gives `owner`, an address. The root of Drive, which answers to the identifier `root`, was the only folder without a `parentId`. No shared drive was tried.
- **Who can open a file** is in `get_file_permissions`, one entry per person, group or link. A private folder gave one entry, of type `user` and role `owner`. The types `anyone` and `domain` are the ones that stop the filing. No shared folder was tried.
- **A file opened on its own**, in a private folder, shows in `'FOLDER_ID' in ancestors and visibility != 'limited'`. It returned nothing on a private folder. No shared file was tried. It also returns the subfolders.
- **List names without opening anything**: set `excludeContentSnippets` to true. `mimeType` tells a folder, `application/vnd.google-apps.folder`, and a shortcut, `application/vnd.google-apps.shortcut`.
- **Is a file gone?** Ask `get_file_metadata` for its identifier. `trashed` must be true, or the file not found. When a whole folder went to the trash, its files took a few seconds to say so.
- **Search inside the documents** with `fullText contains 'word'`. It found a word of a PDF ten seconds after the upload.
- **`read_file_content` stops at 80 pages** of a PDF, from its description. Download the file to read the rest.
- **Never share, ask for access or move to the trash.** Leave out the arguments of `create_file` and `update_file` that change who can read a file.
