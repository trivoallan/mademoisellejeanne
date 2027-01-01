#!/usr/bin/env python3
"""PreToolUse hook: refuse what the assistant must never do.

Active only when the session works on a personal file, i.e. when a
`jeanne.json` is found near the working directory. Other sessions of the same
account are left alone.

When in doubt the guard refuses. It knows the tools of each connector one by one,
and refuses any other. An unreadable config counts as dry run, and an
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
}

_DRAFT = {"attachments", "bcc", "body", "cc", "htmlBody", "includeSignature", "subject", "to"}
_EVENT = {
    "allDay", "availability", "calendarId", "colorId", "description", "endTime", "location", "notificationLevel",
    "overrideReminders", "recurrenceData", "startTime", "summary", "timeZone", "useDefaultReminders", "visibility",
}
_CARD = {"desc", "due", "dueReminder", "name"}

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
}

_SENDS = "it reaches someone else. Prepare a draft and let the user send it."
_DESTROYS = "it destroys data. Archive, or remove a label, instead."
_UNUSED = "the assistant never needs it. Let the user do it."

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
    **dict.fromkeys((
        "copy_file", "create_label", "trelloWriteBoard", "trelloWriteInbox", "trelloWriteList",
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


def refused_value(name, args):
    """Why an allowed argument holds a refused value, or None."""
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


def refusal(tool, args, dry_run):
    """Why this call is refused, or None."""
    parts = tool.split("__")
    if parts[0] != "mcp" or parts[1] in INTERNAL:
        return None
    name = parts[-1]
    if name in READS:
        return None

    args = args if isinstance(args, dict) else {}
    if name in REFUSED:
        return REFUSED[name]
    if name.startswith("trelloWrite"):
        name = f"{name} {args.get('action')}"
        args = {key: value for key, value in args.items() if key != "action"}
        if name in REFUSED:
            return REFUSED[name]
    if name not in CHANGES:
        return f"the guard does not know {name!r}, so it cannot tell what it does. Tell the user, and do without it."

    # An empty argument changes nothing. False is not empty: it can open an access.
    given = {key for key, value in args.items() if value not in (None, "", [], {})}
    for key in sorted(given - CHANGES[name]):
        return ARGUMENTS.get(key, f"the assistant never uses its argument {key!r}. Retry without it.")
    reason = refused_value(name, args)
    if reason is None and dry_run:
        return "this is a dry run. Record what you would have done."
    return reason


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
