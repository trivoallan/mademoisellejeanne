# mademoisellejeanne

An experimental personal assistant, packaged as a Claude plugin. It keeps a GTD loop (mail, board, calendar, briefing) and a personal file (journal and documents), on Gmail, Google Calendar and Trello.

> **Status: groundwork.** Only the guardrails exist. Nothing here sorts your mail yet.

## How it works

The plugin holds the method and is the same for everyone. Your data, your settings and your own rules live in a private GitHub repository of yours, marked by a `jeanne.json` file at its root:

```json
{ "mode": "dry-run" }
```

| Mode | What the assistant may do through connectors |
| --- | --- |
| `dry-run` | Read only. Any other value than `live` counts as a dry run |
| `live` | Read, draft, label, archive, create and move cards |

In both modes, a hook refuses to send, share, invite or delete. It acts only in sessions where it finds a `jeanne.json`, so your other sessions are unaffected.

## Limits of the guard

The guard sees connector calls and judges them by their name and arguments. It does not see shell commands or browser actions, and it needs `python3`.

## Development

```bash
python3 tests/test_guard.py
claude plugin validate .
```

Scripts stay in `scripts/`: claude.ai refuses a plugin with a top-level `bin/` folder.

## License

[AGPL-3.0-or-later](LICENSE)
