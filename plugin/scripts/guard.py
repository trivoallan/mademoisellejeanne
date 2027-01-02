#!/usr/bin/env python3
"""Hook: refuse what the assistant must never do, and any change while it observes.

It starts when a skill of the plugin loads, and leaves every other session alone.
Until the opening script says that the user lets the assistant act, it observes.

What is refused is declared in rules.json, and what a pass allows in session.py.
It does not see the shell, nor a browser. An internal error blocks the call.
"""

import json
import re
import sys
from pathlib import Path

from session import Session

PLUGIN = "mademoisellejeanne:"
RULES = json.loads(Path(__file__).with_name("rules.json").read_text(encoding="utf-8"))
REASONS, TOOLS = RULES["reasons"], RULES["tools"]
CONNECTORS = {rule["connector"] for rule in TOOLS.values()}

OBSERVES = ("the assistant only observes in this conversation. Say what you would have done. To act, the user writes it "
            "in the settings, then a pass opens.")
# What a change of cell may touch: its value, and the link on it.
CELL = {"userEnteredValue", "userEnteredFormat.textFormat.link"}


def words(name):
    """The words of a tool's name: `trelloReadBoard` and `read_board` both hold `read`."""
    return [word.casefold() for word in re.findall(r"[A-Z]?[a-z]+|[A-Z]+", name)]


def reads(server, name):
    """Whether the name of a tool starts like a read. Its own connector may come first: `slack_read_channel`."""
    found = words(name)
    known = {word for connector in CONNECTORS for word in words(connector)} | set(words(server))
    if len(found) > 1 and found[0] in known:
        found = found[1:]
    return bool(found) and found[0] in RULES["verbs"]["reads"]


def internal(server):
    return any(server == name or server.startswith(name + "_") for name in RULES["internal_servers"])


def used(server, allowed):
    """Whether a server is a connector the assistant works with. Claude may name it by an identifier alone."""
    names = [connector.replace(" ", "_") for connector in CONNECTORS]
    return server in (allowed or {}).get("servers", []) or any(
        re.fullmatch(r"(.+_)?" + name + r"(_[0-9a-f]{8})?", server, re.I) for name in names)


def found(value, key):
    """Every value a key has, anywhere inside a request."""
    if isinstance(value, dict):
        return [v for k, v in value.items() if k == key] + [hit for v in value.values() for hit in found(v, key)]
    return [hit for v in value for hit in found(v, key)] if isinstance(value, list) else []


def fills(edit):
    """Whether an updateCells gives a value to every cell it touches. A cell without one would be emptied."""
    if not isinstance(edit, dict) or set(edit) != {"start", "rows", "fields"} or not isinstance(edit["start"], dict):
        return False
    fields = {field.strip() for field in str(edit["fields"]).split(",")}
    if "userEnteredValue" not in fields or fields - CELL or not isinstance(edit["rows"], list):
        return False
    rows = [row.get("values") if isinstance(row, dict) else None for row in edit["rows"]]
    if not rows or not all(isinstance(row, list) and row for row in rows):
        return False
    values = [cell.get("userEnteredValue") if isinstance(cell, dict) else None for row in rows for cell in row]
    return all(isinstance(value, dict) and set(value) & {"stringValue", "numberValue"} for value in values)


def refused_edit(rule, args):
    """Why an edit inside a Google file is refused, or None."""
    requests = args.get("requests")
    if not isinstance(requests, list) or not all(isinstance(request, dict) for request in requests):
        return "its requests cannot be read."
    for kind in sorted({key for request in requests for key in request} - set(rule["edits"])):
        return f"the assistant never makes the edit {kind!r}. Nothing is removed from a file."
    if found(requests, "formulaValue"):
        return "it writes a formula. Write the text with stringValue."
    if not all(fills(request["updateCells"]) for request in requests if "updateCells" in request):
        return ("updateCells needs start, rows and fields set to userEnteredValue, with a value in every cell. "
                "Leave out the cells that do not change.")
    if any(str(text).strip().casefold() in RULES["never_written"] for text in found(requests, "stringValue")):
        return "only the user lets the assistant act. Show them the cell, and let them write it."
    return None


def refused_argument(rule, args):
    """Why an argument is refused, or None. An empty one changes nothing, but False can open an access."""
    given = {key: value for key, value in args.items() if value not in (None, "", [], {})}
    for key, reason in rule.get("never", {}).items():
        if key in given:
            return f"{REASONS[reason]} Argument: {key}."
    for key, wanted in rule.get("values", {}).items():
        values = given.get(key, [])
        values = [str(value).casefold() for value in (values if isinstance(values, list) else [values])]
        listed = {value.casefold() for value in wanted.get("only", wanted.get("none_of"))}
        wrong = any((value in listed) == ("none_of" in wanted) for value in values)
        if wrong or (wanted.get("required") and not values):
            return REASONS[wanted["reason"]]
    return refused_edit(rule, args) if "edits" in rule else None


def writes_themes(args, allowed):
    """Lines in the themes tab alone: the user decides them, not the pass."""
    tab = allowed.get("themes")
    if type(tab) is not int or args.get("spreadsheetId") != allowed.get("book") or not args["requests"]:
        return False
    for request in args["requests"]:
        # Anything but these fields could point at another tab.
        append, update = request.get("appendCells"), request.get("updateCells")
        if len(request) != 1 or not isinstance(edit := append or update, dict):
            return False
        if set(edit) - {"rows", "fields", "sheetId" if append else "start"}:
            return False
        place = edit if append else edit["start"]
        if type(place.get("sheetId")) is not int or place["sheetId"] != tab:
            return False
    return True


def observing(name, rule, args, session, allowed):
    """Whether a change is one of those made while the assistant observes."""
    if "declutter" in rule.get("allowed_by", []) and session.has("declutter"):
        return True  # the user names each group, whatever the mode
    if allowed is None:
        return "setup" in rule.get("allowed_by", []) and session.has("setup")
    if name == "create_file":
        return args.get("parentId") in allowed["folders"]  # a report, or the answers of the user
    return name == "update_spreadsheet" and writes_themes(args, allowed)


def refusal(tool, args, session):
    """Why this call is refused, or None."""
    server, _, name = tool.removeprefix("mcp__").rpartition("__")
    if internal(server):
        return None
    args = args if isinstance(args, dict) else {}
    action = str(args.get("action") or "") if name in TOOLS else ""
    rule = TOOLS.get(f"{name} {action}") or TOOLS.get(name)
    if rule and "refused" in rule:
        return REASONS[rule["refused"]]
    if rule is None and reads(server, name):
        return None
    if wrong := set(words(action if rule else name)) & set(RULES["verbs"]["refused"]):
        return f"its name says {' and '.join(sorted(wrong))}, which the assistant never does. Let the user do it."
    if reason := refused_argument(rule or {}, args):
        return reason
    allowed = session.allowed()
    if allowed and allowed["acts"]:
        return None
    if rule is None:
        return OBSERVES if used(server, allowed) else None
    return None if observing(name, rule, args, session, allowed) else OBSERVES


def loaded_skill(event):
    """The skill this event loads, whether Claude or the user asked for it."""
    if event.get("hook_event_name") == "UserPromptExpansion":
        return str(event.get("command_name"))
    if event.get("tool_name") == "Skill":
        return str((event.get("tool_input") or {}).get("skill")).removeprefix("/")
    return None


def main():
    event = json.load(sys.stdin)
    session = Session(event["session_id"])
    skill = loaded_skill(event)
    if skill is not None:
        if skill.startswith(PLUGIN):
            session.mark(re.sub(r"[^a-z-]", "_", skill.removeprefix(PLUGIN)))
        return
    if not session.ours():
        return
    session.mark("judged")
    if reason := refusal(event["tool_name"], event.get("tool_input"), session):
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": f"mademoisellejeanne refused {event['tool_name']}: {reason}",
        }}))


if __name__ == "__main__":
    try:
        main()
    except Exception as error:  # an error here must block, not let the call through
        print(f"mademoisellejeanne guard failed, call blocked: {error!r}", file=sys.stderr)
        sys.exit(2)
