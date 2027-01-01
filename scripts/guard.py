#!/usr/bin/env python3
"""Hook: refuse what the assistant must never do.

Active from the moment one of the plugin's skills loads in the session. Other
sessions of the same account are left alone. The session is in dry run until the
opening script has read the user's settings.

When in doubt the guard refuses. It knows the tools of each connector one by one,
and refuses any other. An unreadable state counts as dry run, and an
internal error blocks the call instead of letting it through.
"""

import json
import re
import sys

import session

PLUGIN = "mademoisellejeanne:"

# Claude's own plumbing. These servers reach nobody but the user.
INTERNAL = {"hearthbot", "claude-code-remote", "memory"}

# What the guard knows about the connectors. A tool is recognised by its own name,
# because the name of its server depends on the account. Any tool missing from
# these three tables is refused, reads included.

READS = {
    # Gmail
    "download_gmail_attachment", "get_draft", "get_message", "get_thread", "list_drafts", "list_labels",
    "search_threads",
    # Google Calendar
    "get_event", "list_calendars", "list_events", "search_events", "suggest_time",
    # Google Drive
    "download_file_content", "get_file_metadata", "get_file_permissions", "get_shared_drive_metadata",
    "list_file_revisions", "list_recent_files", "list_shared_drives", "read_file_content", "search_files",
    # Trello
    "trelloReadBoard", "trelloReadCard", "trelloReadChecklist", "trelloReadInbox", "trelloReadList",
    "trelloReadMember", "trelloReadPlanner", "trelloReadWorkspace", "trelloSearch",
    # Google Docs and Sheets
    "read_doc", "get_spreadsheet", "get_values",
    # YNAB: the names of the plans, and nothing of what they hold
    "list_plans",
}

_DRAFT = {"attachments", "bcc", "body", "cc", "htmlBody", "includeSignature", "subject", "to"}
_EVENT = {
    "allDay", "availability", "calendarId", "colorId", "description", "endTime", "location", "notificationLevel",
    "overrideReminders", "recurrenceData", "startTime", "summary", "timeZone", "useDefaultReminders", "visibility",
}
_CARD = {"desc", "due", "dueReminder", "name"}

# YNAB is only read, and only the plans the user named in the settings.
PLAN_READS = {"list_category_details", "list_current_month", "list_transactions"}

# The changes the skills make, each with the arguments they may use. A Trello
# tool does several things, so its action is part of the key.
CHANGES = {
    "create_draft": _DRAFT | {"replyToMessageId"},
    "update_draft": _DRAFT | {"draftId"},
    "label_message": {"labelIds", "messageId"},
    "label_thread": {"labelIds", "threadId"},
    "unlabel_message": {"labelIds", "messageId"},
    "unlabel_thread": {"labelIds", "threadId"},
    "create_event": _EVENT,
    "update_event": (_EVENT - {"recurrenceData"}) | {"eventId"},
    "create_file": {
        "base64Content", "content", "contentMimeType", "disableConversionToGoogleType", "mimeType", "parentId",
        "textContent", "title",
    },
    "update_file": {"etag", "fileId", "parentId", "title"},
    "trelloWriteCard create": _CARD | {"listId", "pos"},
    "trelloWriteCard update": _CARD | {"cardId"},
    "trelloWriteCard move": {"cardId", "listId", "pos"},
    "trelloWriteCard archive": {"cardId"},
    "trelloWriteCard attach_label": {"cardId", "labelId"},
    "trelloWriteCard detach_label": {"cardId", "labelId"},
    "trelloWriteChecklist create": {"cardId", "name", "pos"},
    "trelloWriteBoard create_label": {"boardId", "color", "name"},
    "trelloWriteList create": {"boardId", "name", "pos"},
    "update_doc": {"documentId", "requests", "writeControl"},
    "update_spreadsheet": {"requests", "spreadsheetId", "writeControl"},
}

# A setup creates, and changes nothing else. These calls are refused once it is over.
SETUP = {
    "create_label": {"autoCreateParentLabels", "colorPreset", "displayName"},
    "create_file": CHANGES["create_file"],
    "trelloWriteBoard create": {"desc", "name", "visibility", "workspaceId"},
    "trelloWriteList create": {"boardId", "name", "pos"},
    "update_spreadsheet": CHANGES["update_spreadsheet"],
}

# The edits the skills make inside a file. None removes a line.
EDITS = {
    "update_doc": {"createParagraphBullets", "insertText", "updateParagraphStyle", "updateTextStyle"},
    "update_spreadsheet": {"addSheet", "appendCells", "updateCells"},
}

_SENDS = "it reaches someone else. Prepare a draft and let the user send it."
_DESTROYS = "it destroys data. Archive, or remove a label, instead."
_UNUSED = "the assistant never needs it. Let the user do it."
_READ_ONLY = "the assistant only reads YNAB. Tell the user what to enter."
_NO_BOARD = "the settings keep the actions in the spreadsheet, not in Trello. Write in the actions tab."
_TYPES = "it reads a text as if it were typed, so one that starts with = runs. Use update_spreadsheet with stringValue."

# Known tools that stay refused in every mode, with the reason to report.
REFUSED = {
    **dict.fromkeys(("forward", "reply", "respond_to_event", "send_message"), _SENDS),
    "trelloWriteCard add_comment": "the other members of the board see it. Tell the user instead.",
    "trelloWriteCard update_comment": "the comments belong to the user.",
    "trelloWriteChecklist add_member": "it gives the task to someone. Let the user do it.",
    "share_file": "it changes who can read a file. Let the user do it in Drive.",
    "request_access": "it mails the owner of the file. Let the user ask.",
    **dict.fromkeys((
        "apply_sensitive_message_label", "apply_sensitive_thread_label", "delete_draft", "delete_event",
        "delete_label", "mark_message_spam", "mark_thread_spam", "trash_file", "trash_message", "trash_thread",
    ), _DESTROYS),
    **dict.fromkeys(("append_values", "update_formulas", "update_values"), _TYPES),
    "batch_clear_values": _DESTROYS,
    **dict.fromkeys((
        "create_category", "create_scheduled_transaction", "create_transaction", "update_categories",
        "update_category_group", "update_month_categories", "update_scheduled_transaction", "update_transactions",
    ), _READ_ONLY),
    **dict.fromkeys((
        "get_ynab_skill", "get_ynab_skill_data", "list_accounts", "list_months", "list_payee_activity",
        "list_scheduled_transactions", "search_payees",
    ), _UNUSED),
    **dict.fromkeys((
        "copy_file", "copy_sheet_to_another_spreadsheet", "insert_dimension", "create_label", "trelloWriteBoard archive",
        "trelloWriteBoard create", "trelloWriteBoard update", "trelloWriteBoard update_label", "trelloWriteInbox",
        "trelloWritePlanner", "unmark_message_spam", "unmark_thread_spam", "untrash_message", "untrash_thread",
        "update_label", "update_message_labels",
    ), _UNUSED),
}

# Why an argument outside the allowed ones is refused, when there is more to say.
ARGUMENTS = {
    **dict.fromkeys(("attendees", "attendeeEmails", "addedAttendees", "addedAttendeeEmails", "removedAttendeeEmails"),
                    "it changes an event's guests, which sends them mail. Show it to the user instead."),
    **dict.fromkeys(("inheritedPermissionsDisabled", "writersCanShare", "downloadRestriction"),
                    "it changes who can read a file. Let the user do it in Drive."),
    "boardId": "it moves the card to another board, which others may read. Let the user do it.",
}


def found(value, key):
    """Every value a key has, anywhere inside a request."""
    if isinstance(value, dict):
        return [v for k, v in value.items() if k == key] + [hit for v in value.values() for hit in found(v, key)]
    return [hit for v in value for hit in found(v, key)] if isinstance(value, list) else []


def refused_budget(requests, cells):
    """Why a change in the user's budget file is refused, or None.

    Only an amount, and only in a cell the user listed. Anything else in the
    request is refused, since a cell left out of a line is emptied.
    """
    for request in requests:
        edit = request.get("updateCells")
        if set(request) != {"updateCells"} or not isinstance(edit, dict) or set(edit) != {"start", "rows", "fields"}:
            return "in the budget file, use updateCells alone, with start, rows and fields."
        if edit["fields"] != "userEnteredValue":
            return "in the budget file, set fields to userEnteredValue: the rest belongs to the user."
        start = edit["start"]
        place = [start.get(key, 0) for key in ("sheetId", "rowIndex", "columnIndex")]
        if not edit["rows"] or edit["rows"] != [{"values": [{"userEnteredValue": {"numberValue": n}}]}
                            for n in found(edit["rows"], "numberValue")[:1] if type(n) in (int, float)]:
            return "in the budget file, write one amount at a time, as a numberValue."
        if place not in cells:
            return "the user did not list this cell of their budget. Give them the amount instead."
    return None


# What a change of cell may touch: its text, and the link on it.
CELL = {"userEnteredValue", "userEnteredFormat.textFormat.link"}


def writes_texts(edit):
    """Whether an updateCells gives a text to every cell it touches. A cell without one would be emptied."""
    if not isinstance(edit, dict) or set(edit) != {"start", "rows", "fields"} or not isinstance(edit["start"], dict):
        return False
    fields = {field.strip() for field in str(edit["fields"]).split(",")}
    if "userEnteredValue" not in fields or fields - CELL or not isinstance(edit["rows"], list):
        return False
    rows = [row.get("values") if isinstance(row, dict) else None for row in edit["rows"]]
    if not rows or not all(isinstance(row, list) and row for row in rows):
        return False
    values = [cell.get("userEnteredValue") if isinstance(cell, dict) else None for row in rows for cell in row]
    return all(isinstance(value, dict) and isinstance(value.get("stringValue"), str) for value in values)


def touches_notes(edit, notes):
    """Whether an updateCells may reach the user's notes, in the actions tab."""
    start = edit["start"]
    if set(start) - {"sheetId", "rowIndex", "columnIndex"}:
        return True  # an unknown key could name the tab another way
    tab, column = notes
    first = int(start.get("columnIndex") or 0)
    return str(start.get("sheetId") or 0) == str(tab) and any(
        first <= column < first + len(row["values"]) for row in edit["rows"])


def refused_edit(name, args, state):
    """Why an edit inside a Google file is refused, or None."""
    sheet = name == "update_spreadsheet"
    requests = args.get("requests")
    readable = isinstance(requests, list) and all(isinstance(r, dict) for r in requests)
    budget = state.get("budget") or {}
    if sheet and readable and budget and args.get("spreadsheetId") == budget["file"]:
        return refused_budget(requests, budget["cells"])
    ours = [state.get("book")] if sheet else state.get("docs") or []
    target = args.get("spreadsheetId" if sheet else "documentId")
    if not target or target not in ours:
        return "this file is not the user's spreadsheet, journal or rules. Open the pass first."
    if not readable:
        return "its requests cannot be read."
    for kind in sorted({key for request in requests for key in request} - EDITS[name]):
        return f"the assistant never makes the edit {kind!r}. Nothing is removed from the file."
    if found(requests, "formulaValue"):
        return "it writes a formula. Write the text with stringValue."
    if sheet and not all(writes_texts(request["updateCells"]) for request in requests if "updateCells" in request):
        return ("updateCells needs start, rows and fields set to userEnteredValue, with a stringValue in every cell. "
                "Leave out the cells that do not change.")
    if sheet and state.get("notes") and any(
            touches_notes(request["updateCells"], state["notes"]) for request in requests if "updateCells" in request):
        return "the notes of an action belong to the user. Write the cells on each side of them apart."
    if sheet and any(str(text).strip() == "live" for text in found(requests, "stringValue")):
        return "only the user writes live. Tell them where, and let them do it."
    if sheet and any(session.cell(text) for text in found(requests, "stringValue")):
        return "it names a cell of the budget. The user lists those cells themselves: show them the text to copy."
    if not sheet and not (args.get("writeControl") or {}).get("requiredRevisionId"):
        return "it may overwrite a newer version. Read the document, then give its revisionId as requiredRevisionId."
    return None


def refused_value(name, args, state):
    """Why an allowed argument holds a refused value, or None."""
    if name in EDITS:
        return refused_edit(name, args, state)
    if name == "trelloWriteBoard create":
        private = str(args.get("visibility") or "PRIVATE").upper() == "PRIVATE"
        return None if private else "it lets others read the board. Create it private."
    if name == "trelloWriteBoard create_label":
        if args.get("boardId") not in (state.get("boards") or []):
            return "this board is not in the settings. Open the pass with its identifier in board_ids."
        return None if str(args.get("name") or "").strip() else "the label has no name. Give it the name of its theme."
    if name == "trelloWriteList create" and state.get("mode") != "setup":
        wanted = (state.get("someday") or {}).get(args.get("boardId"))
        if not wanted or args.get("name") != wanted:
            return "only the someday column of a board of the settings can be created. Let the user create any other."
    if name.endswith(("label_message", "label_thread")) and re.search(
            r"\b(TRASH|SPAM)\b", str(args.get("labelIds")).upper()):
        return _DESTROYS
    if args.get("visibility", "default") not in ("default", "private"):
        return "it lets others read the event. Let the user do it."
    if name == "create_file" and not args.get("parentId"):
        return "it names no folder. Give the parentId of the folder it belongs in."
    if name == "update_event" and args.get("notificationLevel") != "NONE":
        return (
            "updating an event mails its guests by default. Check that it has "
            "no guest, then retry with notificationLevel NONE."
        )
    return None


def writes_a_report(name, args, state):
    """A new file in the user's private folders, which a dry run may create."""
    return name == "create_file" and args.get("parentId") in (state.get("folders") or [])


def writes_a_theme(name, args, state):
    """Lines in the themes tab alone, which a dry run may write: the user decides them, not the pass."""
    tab = state.get("themes_tab")
    if name != "update_spreadsheet" or type(tab) is not int:
        return False
    for request in args["requests"]:
        # Anything but these fields could point at another tab.
        append, update = request.get("appendCells"), request.get("updateCells")
        if len(request) != 1 or not isinstance(edit := append or update, dict):
            return False
        if set(edit) - {"rows", "fields", "sheetId" if append else "start"}:
            return False
        place = edit if append else edit.get("start")
        if not isinstance(place, dict) or type(place.get("sheetId")) is not int or place["sheetId"] != tab:
            return False
    return bool(args["requests"])


def refused_account(server, name, args, state):
    """Why a call is refused for the account it reaches, or None."""
    if name == "search_files" and args == session.CONFIGURATIONS:
        return None
    own = state.get("own") or []
    if server in own:
        return None
    use = (state.get("accounts") or {}).get(server)
    if use == "sort" or (use == "read" and name in READS):
        return None
    if use == "read":
        return "the user only lets you read this account. Put the text in the briefing, or use the main account."
    if session.OTHER_ACCOUNT.fullmatch(server):
        return "the user did not choose this account, or no pass is open. Do not read it."
    # Once a configuration is chosen, the plain names reach the account of another one.
    if own and not name.startswith("trello") and name not in PLAN_READS | {"list_plans"}:
        return "this account is not the one of the configuration you chose. Use the tools you gave to choose.py."
    return None


def refusal(tool, args, state):
    """Why this call is refused, or None."""
    mode = state.get("mode")
    parts = tool.split("__")
    if parts[0] != "mcp" or parts[1] in INTERNAL:
        return None
    name = parts[-1]
    if reason := refused_account(parts[1], name, args, state):
        return reason
    if name in READS:
        return None

    args = args if isinstance(args, dict) else {}
    if name in PLAN_READS:
        if args.get("plan_id") in (state.get("plans") or []):
            return None
        return "it reads a YNAB plan the settings do not name. Give the plan_id of one they name, once the pass is open."
    tool_name = name
    if name.startswith("trelloWrite"):
        name = f"{name} {args.get('action')}"
        args = {key: value for key, value in args.items() if key != "action"}
    allowed = SETUP if mode == "setup" and name in SETUP else CHANGES
    if name == "create_label" and mode == "live" and parts[1] in (state.get("accounts") or {}):
        allowed = SETUP  # a sorted account needs the labels of the main one
        if args.get("displayName") not in state["labels"]:
            return "this label is not one of the settings. Create only those."
    if allowed is CHANGES and (tool_name in REFUSED or name in REFUSED):
        return REFUSED.get(name) or REFUSED[tool_name]
    if name not in allowed:
        return f"the guard does not know {name!r}, so it cannot tell what it does. Tell the user, and do without it."

    # An empty argument changes nothing. False is not empty: it can open an access.
    given = {key for key, value in args.items() if value not in (None, "", [], {})}
    for key in sorted(given - allowed[name]):
        return ARGUMENTS.get(key, f"the assistant never uses its argument {key!r}. Retry without it.")
    if mode == "setup" and allowed is CHANGES:
        return "a setup only creates. Open a pass to work."
    if tool_name.startswith("trelloWrite") and mode == "live" and not state.get("trello"):
        return _NO_BOARD
    reason = refused_value(name, args, state)
    allowed_dry = writes_a_report(name, args, state) or (reason is None and writes_a_theme(name, args, state))
    if reason is None and mode not in ("live", "setup") and not allowed_dry:
        return "this is a dry run. Record what you would have done."
    return reason


def loaded_skill(event):
    """The skill this event loads, whether Claude or the user asked for it."""
    if event.get("hook_event_name") == "UserPromptExpansion":
        return str(event.get("command_name"))
    if event.get("tool_name") == "Skill":
        return str((event.get("tool_input") or {}).get("skill")).removeprefix("/")
    return None


def main():
    event = json.load(sys.stdin)
    state = session.read(event["session_id"])
    skill = loaded_skill(event)
    if skill is not None:
        # A skill loaded later must not undo what the opening script wrote.
        if skill.startswith(PLUGIN) and state is None:
            session.write(event["session_id"], {})
        return
    if state is None:
        return
    tool = event["tool_name"]
    reason = refusal(tool, event.get("tool_input"), state)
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
