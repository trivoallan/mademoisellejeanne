#!/usr/bin/env python3
"""PreToolUse hook: refuse what the assistant must never do.

Active only when the session works on a personal file, i.e. when a
`jeanne.json` is found near the working directory. Other sessions of the same
account are left alone.

When in doubt the guard refuses. An unreadable config counts as dry run, and an
internal error blocks the call instead of letting it through.
"""

import json
import os
import re
import sys
from pathlib import Path

CONFIG = "jeanne.json"

# Claude's own plumbing. These servers reach nobody but the user.
INTERNAL = {"hearthbot", "claude-code-remote", "memory"}

REACHES_SOMEONE = {"send", "reply", "forward", "respond", "share", "invite", "comment"}
DESTROYS = {"delete", "trash", "spam", "purge", "remove", "clear"}
# Runs something whose effects cannot be seen from the call.
OPAQUE = {"execute"}
# These arguments change who can read a file, even on a harmless-looking update.
ACCESS = {"inheritedPermissionsDisabled", "writersCanShare", "downloadRestriction"}
READS = {"get", "list", "search", "read", "find", "download", "fetch", "query", "suggest"}


def tokens(name):
    """`trelloWriteCard` and `trash_thread` both split into lowercase words."""
    spaced = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name)
    return [t for t in re.split(r"[^a-z0-9]+", spaced.lower()) if t]


def holds_config(folder):
    """Whether this is a personal file. The plugin's own example is not one."""
    example = folder.name == "examples" and (folder.parent / ".claude-plugin" / "plugin.json").is_file()
    return not example and (folder / CONFIG).is_file()


def find_config(starts):
    """Look in each start, its parents, then its direct children.

    Cloud sessions may start one level above the cloned repository, hence the
    children.
    """
    for start in starts:
        for folder in (start, *start.parents):
            if holds_config(folder):
                return folder / CONFIG
        try:
            children = sorted(p for p in start.iterdir() if p.is_dir())
        except OSError:
            children = []
        for folder in children:
            if holds_config(folder):
                return folder / CONFIG
    return None


def is_dry_run(path):
    try:
        mode = json.loads(path.read_text(encoding="utf-8"))["mode"]
    except (OSError, ValueError, KeyError, TypeError):
        return True
    return mode != "live"


def refusal(tool, args, dry_run):
    """Why this call is refused, or None."""
    parts = tool.split("__")
    if len(parts) < 3 or parts[0] != "mcp" or parts[1] in INTERNAL:
        return None

    args = args if isinstance(args, dict) else {}
    action = args.get("action")
    name = tokens(parts[-1])
    words = set(name) | set(tokens(action) if isinstance(action, str) else [])
    reading = bool(READS & set(name[:2]))

    if not reading:
        if words & REACHES_SOMEONE:
            return "it reaches someone else. Prepare a draft and let the user send it."
        if parts[-1] == "request_access" and "fileId" in args:
            return "it mails the owner of the file. Let the user ask."
        if words & DESTROYS:
            return "it destroys data. Archive, or remove a label, instead."
        if words & OPAQUE:
            return "its effects cannot be checked before it runs."
        if ACCESS & args.keys():
            return "it changes who can read a file. Let the user do it in Drive."
        if parts[-1] in {"create_file", "copy_file"} and not args.get("parentId"):
            return "it names no folder. Give the parentId of the folder it belongs in."
        for key, value in args.items():
            if value and "attendee" in key.lower():
                return "it changes an event's guests, which sends them mail. Show it to the user instead."
        if {"update", "event"} <= words and args.get("notificationLevel") != "NONE":
            return (
                "updating an event mails its guests by default. Check that it has "
                "no guest, then retry with notificationLevel NONE."
            )
        if dry_run:
            return "this is a dry run. Record what you would have done."
    return None


def main():
    event = json.load(sys.stdin)
    places = [event.get("cwd"), os.environ.get("CLAUDE_PROJECT_DIR")]
    config = find_config([Path(p).resolve() for p in places if p])
    if config is None:
        return
    tool = event["tool_name"]
    reason = refusal(tool, event.get("tool_input"), is_dry_run(config))
    if reason:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": f"mademoisellejeanne refused {tool}: {reason}",
        }}))


if __name__ == "__main__":
    try:
        main()
    except Exception as error:  # an error here must block, not let the call through
        print(f"mademoisellejeanne guard failed, call blocked: {error!r}", file=sys.stderr)
        sys.exit(2)
