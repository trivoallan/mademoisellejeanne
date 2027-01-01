#!/usr/bin/env python3
"""Finish a setup: turn `jeanne.setup.json` into `jeanne.json`.

Run it last, from the user's repository. Once `jeanne.json` exists the guard is
active, and in a dry run it refuses to create a board or a label.
"""

import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

# What the setup accepts must be what the pass opens, so they share the check.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pass" / "scripts"))
from open import Refusal, check  # noqa: E402

DRAFT = "jeanne.setup.json"
BACKLOG = timedelta(days=30)


def write_missing(path, text):
    """Never overwrite: an interrupted setup may already have written it."""
    if not path.exists():
        path.write_text(text, encoding="utf-8")


def finish(root, now):
    draft, final = root / DRAFT, root / "jeanne.json"
    if final.exists():
        raise Refusal("jeanne.json already exists: this file is set up")
    if not draft.exists():
        raise Refusal(f"no {DRAFT} in {root}")
    try:
        config = json.loads(draft.read_text(encoding="utf-8"))
    except ValueError as error:
        raise Refusal(f"{DRAFT} is not valid JSON: {error}") from None

    config["mode"] = "dry-run"  # whatever the draft says, nobody starts live
    check(config)
    today = now.astimezone(ZoneInfo(config["timezone"])).date()
    config["mail"].setdefault("since", (today - BACKLOG).isoformat())

    files = config["files"]
    absent = [files[role] for role in ("journal", "index", "wanted") if not (root / files[role]).is_file()]
    if absent:
        raise Refusal("write these files first, in the user's language: " + ", ".join(absent))

    write_missing(root / files["passes"], f"date\n{now:%Y-%m-%dT%H:%M:%SZ}\n")
    write_missing(root / files["closures"], "date,proposed,accepted\n")
    write_missing(root / ".gitignore", ".env\n")
    final.write_text(json.dumps(config, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    draft.unlink()
    return f"jeanne.json written, in dry run. Mail before {config['mail']['since']} stays where it is."


def main():
    try:
        print(finish(Path.cwd(), datetime.now(timezone.utc)))
    except Exception as error:  # say why, and leave the draft in place
        print(f"STOP: {error if isinstance(error, Refusal) else repr(error)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
