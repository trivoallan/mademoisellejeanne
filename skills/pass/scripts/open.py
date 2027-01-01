#!/usr/bin/env python3
"""Open a pass: where the file stands, and what moved since the last pass.

Refuses, with exit code 1, whenever the answer could be wrong. A new session
remembers nothing and never suspects stale files, so the doubt must come from
here.
"""

import csv
import json
import os
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

# The hook and this script must agree on the config, so they share its reader.
# It lives at the root of the plugin: this script does not run without it.
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from guard import find_config, is_dry_run  # noqa: E402

COLUMNS = {"triage", "todo", "waiting", "done"}  # "scheduled" is optional
SECTIONS = {"today", "todo", "follow_up", "ideas", "review"}
FILES = {"journal", "index", "wanted", "passes", "closures", "rules", "dry_runs"}
STREAK = 5


class Refusal(Exception):
    """The pass must not start."""


def check(config):
    """Every missing setting, so that the user fixes them in one go."""
    missing = [k for k in ("language", "timezone", "calendar") if not config.get(k)]
    boards = config.get("boards") or []
    if not boards:
        missing.append("boards")
    for i, board in enumerate(boards):
        missing += [f"boards[{i}].{k}" for k in ("name", "url", "scope") if not board.get(k)]
        missing += [f"boards[{i}].columns.{k}" for k in sorted(COLUMNS - set(board.get("columns") or {}))]
    missing += [f"drive.{k}" for k in ("name", "url") if not (config.get("drive") or {}).get(k)]
    mail = config.get("mail") or {}
    missing += [f"mail.labels.{k}" for k in sorted(SECTIONS - set(mail.get("labels") or {}))]
    if not mail.get("draft_label"):
        missing.append("mail.draft_label")
    missing += [f"files.{k}" for k in sorted(FILES - set(config.get("files") or {}))]
    if missing:
        raise Refusal("jeanne.json lacks: " + ", ".join(missing))
    if "since" in mail:
        try:
            date.fromisoformat(mail["since"])
        except (TypeError, ValueError):
            raise Refusal(f"mail.since is not a date: {mail['since']!r}. Write it like 2030-01-07.") from None


def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def window(passes, now):
    """When the previous pass closed."""
    if not passes:
        raise Refusal("no pass is recorded. Add a first line with the date to start from.")
    raw = (passes[-1].get("date") or "").strip()
    try:
        closed = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    except ValueError:
        raise Refusal(f"the last pass has an unreadable date: {raw!r}") from None
    if closed.tzinfo is None:
        raise Refusal(f"the last pass has no time zone: {raw!r}. Comparing it would lose changes "
                      "without an error. Write it in UTC, ending with Z.")
    if closed > now:
        raise Refusal(f"the last pass is in the future: {raw!r}")
    return closed.astimezone(timezone.utc)


def always_accepted(closures):
    """The last five lists of two cards or more were all accepted whole."""
    last = closures[-STREAK:]
    return len(last) == STREAK and all(
        int(r["proposed"]) >= 2 and r["accepted"] == r["proposed"] for r in last)


def git(root, *args):
    done = subprocess.run(("git", "-C", str(root)) + args, capture_output=True, text=True, timeout=120)
    if done.returncode:
        raise Refusal(f"git {args[0]} failed: {done.stderr.strip()}")
    return done.stdout.strip()


def repository(root):
    """Compare with the remote's default branch, where passes are written."""
    head = git(root, "ls-remote", "--symref", "origin", "HEAD")
    if not head.startswith("ref: refs/heads/"):
        raise Refusal("the remote has no default branch")
    branch = head.split()[1].removeprefix("refs/heads/")
    git(root, "fetch", "--quiet", "origin", branch)
    ahead, behind = git(root, "rev-list", "--left-right", "--count", "HEAD...FETCH_HEAD").split()
    if behind != "0":
        raise Refusal(f"this copy is {behind} commit(s) behind origin/{branch}. Its files read "
                      "normally and are out of date. Catch up, then open again.")
    lines = [f"repository  up to date with origin/{branch}"]
    if ahead != "0":
        lines.append(f"  WARNING   {ahead} commit(s) not on origin/{branch}: an earlier push may have failed")
    if git(root, "status", "--porcelain"):
        lines.append("  WARNING   uncommitted changes: an earlier pass may have been interrupted")
    return lines


def report(path, now):
    root = path.parent
    try:
        config = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as error:
        raise Refusal(f"jeanne.json is not valid JSON: {error}") from None
    check(config)
    files = {role: root / name for role, name in config["files"].items()}
    zone = ZoneInfo(config["timezone"])

    lines = [f"file        {root}"] + repository(root)
    since = window(rows(files["passes"]), now)
    lines += [
        "mode        " + ("DRY RUN: change nothing, write a report" if is_dry_run(path) else "live"),
        f"language    {config['language']}",
        f"window      since {since:%Y-%m-%dT%H:%M:%SZ} ({since.astimezone(zone):%Y-%m-%d %H:%M} {zone})",
        f"now         {now:%Y-%m-%dT%H:%M:%SZ} ({now.astimezone(zone):%Y-%m-%d %H:%M} {zone})",
    ]
    lines += [f"board       {b['name']}: {b['scope']}\n            {b['url']}" for b in config["boards"]]
    lines.append(f"drive       {config['drive']['name']}\n            {config['drive']['url']}")
    if since_mail := config["mail"].get("since"):
        lines.append(f"mail        only `after:{since_mail.replace('-', '/')}`: leave older mail where it is")
    rules = sorted(files["rules"].glob("*.md")) if files["rules"].is_dir() else []
    lines += [f"local rule  {rule}" for rule in rules] or ["local rule  none"]
    if files["closures"].exists() and always_accepted(rows(files["closures"])):
        lines.append(f"closures    the last {STREAK} lists were accepted whole: stop proposing, and say so")
    return "\n".join(lines)


def main():
    starts = [Path(p).resolve() for p in (os.getcwd(), os.environ.get("CLAUDE_PROJECT_DIR")) if p]
    try:
        path = find_config(starts)
        if path is None:
            raise Refusal("no jeanne.json found near this folder")
        print(report(path, datetime.now(timezone.utc)))
    except Exception as error:  # whatever went wrong, the state is not known
        reason = error if isinstance(error, Refusal) else repr(error)
        print(f"STOP: {reason}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
