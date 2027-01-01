#!/usr/bin/env python3
"""Prepare the user's file, for the agent to upload to Google Drive.

    setup.py start [SPREADSHEET_ID]     let the guard accept what a setup creates
    setup.py book DRAFT OUT             write the spreadsheet, from a filled-in draft
    setup.py move REPOSITORY DRAFT OUT  write it from a file kept in a repository

The agent fills in a copy of assets/draft.json. It uploads the result, so no cell
is typed again on the way.
"""

import csv
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path[:0] = [str(Path(__file__).resolve().parents[3] / "scripts"), str(Path(__file__).resolve().parent)]
import session  # noqa: E402
import settings  # noqa: E402
import workbook  # noqa: E402
from session import Refusal  # noqa: E402

BACKLOG = timedelta(days=30)
TABS = ("actions", "boards", "index", "wanted", "passes", "closures", "flows", "months", "themes", "accounts", "reviews")
LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
RULE = re.compile(r"\s*\|[\s:|-]*-[\s:|-]*")


def start(book=None):
    session_id, before = session.current()
    if "opened" in before:
        raise Refusal("a pass was opened in this conversation. Ask for a new one to set up another configuration")
    own = {"own": before["own"]} if "own" in before else {}  # the account choose.py was given
    session.write(session_id, {**own, "mode": "setup", "book": book})
    return "The guard now accepts what a setup creates. It still refuses to send, to delete and to touch the mail."


def book(draft, out, now, content=None):
    """Write the spreadsheet. Returns what is still to fill in, by cell."""
    values, content = dict(draft["settings"]), content or {}
    trello = bool(draft.get("trello"))
    values = {key: value for key, value in values.items()
              if not (key == "tabs.actions" or key.startswith("actions.") if trello else key == "tabs.boards")}
    values["mode"] = "setup"  # the last thing a setup changes
    if problem := settings.SETTINGS["timezone"][1](values["timezone"]):
        raise Refusal(f"timezone {problem}: {values['timezone']!r}")
    values.setdefault("mail.since", (now.astimezone(ZoneInfo(values["timezone"])).date() - BACKLOG).isoformat())
    accounts = [{"since": "" if account["use"] == "ignore" else values["mail.since"], **account}
                for account in draft.get("accounts", [])]
    listed = [[key, item] for key, value in values.items() for item in (value if isinstance(value, list) else [value])]
    rows = {
        "actions": [],
        "boards": [[board.get(column, "") for column in settings.BOARD] for board in draft["boards"]],
        "index": [], "wanted": [], "closures": [], "flows": [], "months": [], "themes": [], "reviews": [],
        "accounts": [[account.get(column, "") for column in settings.ACCOUNT] for account in accounts],
        "passes": [[f"{now:%Y-%m-%dT%H:%M:%SZ}"]],
        **content,
    }
    first = draft["titles"]["settings"]
    tabs = {first: [draft["headers"]["settings"], *listed]}
    kept = [tab for tab in TABS if f"tabs.{tab}" in values]
    for tab in kept:
        tabs[values[f"tabs.{tab}"]] = [draft["headers"][tab], *rows[tab]]
    if len(tabs) != len(kept) + 1:
        raise Refusal("two tabs have the same name")
    workbook.write(out, tabs)
    lines = [f"{out} written. Cells still to fill in:"]
    lines += [f"  {first}!B{i}  {key}" for i, (key, value) in enumerate(listed, 2) if not value or key == "mode"]
    lines += [f"  {values['tabs.boards']}!B{i}  link of the board {row[0]!r}"
              for i, row in enumerate(rows["boards"], 2) if trello and not row[1]]
    return "\n".join(lines)


def linked(cell):
    """A cell with one Markdown link keeps its text, and carries the link apart."""
    links = LINK.findall(cell)
    return (LINK.sub(r"\1", cell), links[0][1]) if len(links) == 1 else cell


def table(path):
    """The rows of every table in a Markdown file, and the lines left out."""
    found, left, lines = [], [], path.read_text(encoding="utf-8").splitlines()
    for line, after in zip(lines, [*lines[1:], ""]):
        if not line.lstrip().startswith("|"):
            left += [line] if line.strip() and not line.startswith("#") else []
        elif not RULE.fullmatch(line) and not RULE.fullmatch(after):  # neither the rule nor the header above it
            row = [cell.strip().replace("\\|", "|") for cell in re.split(r"(?<!\\)\|", line.strip())[1:]]
            found.append([linked(cell) for cell in (row if row[-1] else row[:-1])])
    return found, left


def flat(value, prefix=""):
    """Nested settings, as dotted names."""
    if not isinstance(value, dict):
        return {prefix: value}
    return {k: v for key, inner in value.items() for k, v in flat(inner, f"{prefix}.{key}" if prefix else key).items()}


def move(repository, draft, out, now):
    """Read a file kept in a repository, and write its spreadsheet."""
    if not (repository / "jeanne.json").is_file():
        raise Refusal(f"no jeanne.json in {repository}")
    config = json.loads((repository / "jeanne.json").read_text(encoding="utf-8"))
    files = {role: repository / name for role, name in config["files"].items()}
    old = flat({key: value for key, value in config.items() if key not in ("boards", "files", "mode")})
    draft = {**draft, "trello": True, "headers": dict(draft["headers"]), "settings": {**draft["settings"], **old}, "boards": [
        {"name": b["name"], "url": b["url"], "scope": b["scope"], **b["columns"]} for b in config["boards"]]}
    content, report = {}, []
    for role in ("index", "wanted"):
        content[role], left = table(files[role])
        report.append(f"{role}: {len(content[role])} lines")
        report += [f"  NOT MOVED  {line}" for line in left]
    for role in ("passes", "closures"):
        with open(files[role], encoding="utf-8", newline="") as f:
            draft["headers"][role], *content[role] = csv.reader(f)
        report.append(f"{role}: {len(content[role])} lines")
    for role, rows in content.items():
        width = len(draft["headers"][role])
        if wide := [row for row in rows if len(row) > width]:
            raise Refusal(f"{role}: {len(wide)} line(s) have more than {width} columns, such as {wide[0]!r}")
    titles = re.findall(r"^\*\*\d{2}/\d{2}/\d{4} — ", files["journal"].read_text(encoding="utf-8"), re.M)
    report.append(f"journal: {len(titles)} dated titles, to upload from {files['journal']}")
    rules = sorted(files["rules"].glob("*.md")) if files["rules"].is_dir() else []
    report += [f"local rule to upload: {rule}" for rule in rules]
    return "\n".join([book(draft, out, now, content), "", *report])


def main(args):
    now = datetime.now(timezone.utc)
    try:
        match args:
            case ["start"] | ["start", _]:
                print(start(*args[1:]))
            case ["book", draft, out]:
                print(book(json.loads(Path(draft).read_text(encoding="utf-8")), out, now))
            case ["move", repository, draft, out]:
                print(move(Path(repository), json.loads(Path(draft).read_text(encoding="utf-8")), out, now))
            case _:
                raise Refusal(__doc__)
    except Exception as error:  # say why, and write nothing more
        print(f"STOP: {error if isinstance(error, Refusal) else repr(error)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
