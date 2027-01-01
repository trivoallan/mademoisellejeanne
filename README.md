# mademoisellejeanne

An experimental personal assistant, packaged as a Claude plugin. It keeps a GTD loop (mail, board, calendar, briefing) and a personal file (journal and documents), on Gmail, Google Calendar and Trello.

> **Status: untried.** The daily pass is written and has not run on a real mailbox yet. Keep it in `dry-run`.

## How it works

The plugin holds the method and is the same for everyone. Your data, your settings and your own rules live in a private GitHub repository of yours, marked by a `jeanne.json` file at its root. Start from [the example](examples/jeanne.json), which shows every setting.

| Mode | What the assistant may do through connectors |
| --- | --- |
| `dry-run` | Read only. Any other value than `live` counts as a dry run |
| `live` | Read, draft, label, archive, create and move cards |

In both modes, a hook refuses to send, share, invite or delete. It acts only in sessions where it finds a `jeanne.json`, so your other sessions are unaffected.

## The skills

| Skill | What it covers |
| --- | --- |
| `pass` | The daily pass, from opening to briefing |
| `board` | Cards, columns and closing |
| `mail` | Sorting the mailbox |
| `calendar` | Appointments |
| `records` | The journal and the documents |
| `facts` | How a fact is checked before it is written |
| `guardrails` | What never happens, and how your own rules are added |

What is specific to a connector lives in a sheet of its skill, such as `skills/mail/references/gmail.md`, with the date it was last checked.

## Setting up by hand

There is no installer yet. In a private GitHub repository:

1. Copy `examples/jeanne.json` to the root and adapt it. The boards, columns and labels it names must exist.
2. Create `passes.csv` with a `date` header and one line: the UTC time to start from, such as `2030-01-07T06:00:00Z`.
3. Create `closures.csv` with the header `date,proposed,accepted`.
4. Create the journal, the two lists of documents and the folders it names.
5. Turn the plugin on for your Claude account, open a session on the repository, and ask for a pass.

`skills/pass/scripts/open.py` starts every pass. It refuses to go on when the repository is out of date, a setting is missing, or the last pass has no usable date.

## Limits of the guard

The guard sees connector calls and judges them by their name and arguments. It does not see shell commands or browser actions, and it needs `python3`.

## Development

The plugin itself needs nothing but `python3`. To work on it, install [mise](https://mise.jdx.dev), which brings the other tools at the versions of `mise.toml`:

```bash
mise trust && mise run setup   # once per clone, also turns on the hook that refuses secrets
mise run check                 # before pushing: tests, writing rules, conventions
claude plugin validate .
```

`mise tasks` lists the other commands. Work is tracked in the [issues](https://github.com/trivoallan/mademoisellejeanne/issues).

The repository follows conventions imported with [ontrack](https://trivoallan.github.io/ontrack/). The decided ones are in `AGENTS.md`, their reasons in `docs/adr/`, and the terms in the [glossary](docs/glossary.md).

Skills follow the [Agent Skills format](https://agentskills.io/specification), and `python3 scripts/check_skills.py` checks them. A script that one skill runs lives in that skill. The others stay in `scripts/`: claude.ai refuses a plugin with a top-level `bin/` folder.

### Releases

[release-please](https://github.com/googleapis/release-please) keeps a pull request titled `chore: release X.Y.Z` open once `main` holds a `feat` or a `fix`. To release:

1. Commit `docs/releases/vX.Y.Z/highlights.md` to `main`: what the version brings and what its user must do. No title, the workflow adds one.
2. Merge the release pull request. The GitHub release then holds the changelog, the highlights and the zip to import on claude.ai.

The version in `.claude-plugin/plugin.json` is never edited by hand.

## License

[AGPL-3.0-or-later](LICENSE)
