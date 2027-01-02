# Several configurations

Nobody has tried two real configurations yet, on 1 January 2027. When a call contradicts this sheet, trust the call and report the difference.

A **configuration** is one Google account with its own spreadsheet, journal, documents, mail and calendar. It has its own actions, rules and mode. Configurations are sealed off: never carry a fact, a document or a question from one to another.

## List them

Each Google account connected to Claude has its own Drive tools: see [accounts.md](accounts.md). Run this search in each Drive, with these two arguments and no other. In an account that is not open, it is the only call allowed:

```json
{"query": "title contains 'Mademoiselle Jeanne' and mimeType = 'application/vnd.google-apps.spreadsheet' and owner = 'me' and trashed = false", "excludeContentSnippets": true}
```

Keep the spreadsheets titled `Mademoiselle Jeanne`, or `Mademoiselle Jeanne - <name>`. Ignore the others, such as a copy. The name after the dash is the name of the configuration. Without one, call it "Mademoiselle Jeanne".

One Drive holds one configuration. If a Drive has several of these titles, keep the one that is exactly `Mademoiselle Jeanne`. If that does not settle it, stop, show the links, and ask the user to rename the others so that they no longer begin with "Mademoiselle Jeanne".

If a Drive does not answer, say so. Its configuration may be missing from the list.

## Choose one

- **The user named one**: take it. If it is not in the list, stop and show the list. Never open another one instead.
- **There is only one**: take it.
- **There are several and none was named**: ask which one, on a card. In a scheduled pass, nobody can answer: read nothing more, stop, and say that the text of the task must name its configuration.

If it lives in the **main Google account**, whose tools have plain names, go on. If it lives in another one, note the five servers of that account, and give them to the opening script as `own`:

```json
"own": ["Gmail_0a1b2c3d", "Google_Calendar_0a1b2c3e", "Google_Drive_0a1b2c3f", "Google_Docs_0a1b2c40", "Google_Sheets_0a1b2c41"]
```

These servers carry the same account label. If one is missing, stop, and ask the user to connect that connector for this account, at https://claude.ai/customize/connectors.

From then on, use only these tools. Wherever a skill speaks of the main account, it means this one. The other Google accounts are closed to you, those with plain names included.

## During the pass

- Give the opening script, as `configured`, the label of each account that holds another configuration. Do not mention these accounts to the user.
- The actions tab belongs to one configuration, like the rest of its spreadsheet. Trello and YNAB are shared by all, and nothing tells whose board is whose. Read and change only the boards of the settings. The Trello inbox belongs to the configuration "Mademoiselle Jeanne". In a named one, leave it alone.
- Name the configuration in the title of the briefing and of the dry-run report.
- **One conversation, one configuration.** Once one is chosen, never open another here, even if the user asks: they start a new conversation. Two passes may run at the same time.
