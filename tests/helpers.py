"""An invented file, as the connectors return it."""

import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
PLUGIN = ROOT / "plugin"
SKILLS = PLUGIN / "skills"
sys.path[:0] = [str(PLUGIN / "scripts"), str(SKILLS / "pass" / "scripts"), str(SKILLS / "setup" / "scripts")]

OWNER = {"type": "user", "role": "owner", "emailAddress": "alex@example.com"}


def settings(**changes):
    """The settings tab. A change to None removes the line. `__` stands for a dot."""
    values = {
        "mode": "dry-run", "language": "en", "timezone": "Europe/London", "calendar": "alex@example.com",
        "mail.labels.today": "Sort/Today", "mail.labels.todo": "Sort/To do", "mail.labels.follow_up": "Sort/Follow up",
        "mail.labels.ideas": "Sort/Ideas", "mail.labels.review": "Sort/Review", "mail.draft_label": "paperwork",
        "mail.since": "2026-01-01", "drive.name": "Paperwork",
        "drive.url": "https://drive.google.com/drive/folders/DOCUMENTS",
        "files.journal": "https://docs.google.com/document/d/JOURNAL/edit",
        "files.rules": "https://drive.google.com/drive/folders/RULES",
        "files.dry_runs": "https://drive.google.com/drive/folders/REPORTS",
        "tabs.boards": "Boards", "tabs.index": "Index", "tabs.wanted": "Wanted", "tabs.passes": "Passes",
        "tabs.closures": "Closures",
    }
    values.update({key.replace("__", "."): value for key, value in changes.items()})
    return [["Setting", "Value"], *([k, v] for k, v in values.items() if v is not None)]


STATES = {"triage": "To sort", "scheduled": "Not yet", "todo": "To do", "waiting": "Waiting", "done": "Done",
          "closed": "Closed"}
ACTIONS = ["Action", "State", "Date", "Theme", "Done when", "Context", "Notes", "Created on", "Last seen"]


def tracked(*lines, **changes):
    """An opening whose settings keep the actions in the spreadsheet."""
    names = {f"actions__{state}": name for state, name in STATES.items()}
    return opening(**{
        "settings": settings(tabs__boards=None, tabs__actions="Actions", **names), "boards": None,
        "actions": [ACTIONS, *lines], "book_tabs": [{"title": "Settings"}, {"title": "Actions", "sheetId": 5}], **changes})


def boards(**changes):
    board = {"name": "Garden club", "url": "https://trello.com/b/EXAMPLE2", "scope": "the garden club", "triage": "Received",
             "scheduled": "", "todo": "To do", "waiting": "Waiting", "done": "Done", **changes}
    return [["Name", "Link"], list(board.values())]


def monthly(*flows, months=(), **changes):
    """An opening whose settings hold the two tabs of the monthly step."""
    return opening(**{
        "settings": settings(tabs__flows="Flows", tabs__months="Months"),
        "flows": [["Flow", "Document", "Document due", "Payment due"], *flows],
        "months": [["Month", "Closed on", "Found", "Still missing"], *months], **changes})


def opening(**changes):
    """What the agent gives the opening script."""
    return {
        "book": "BOOK", "folder": "PRIVATE", "tools": ["mcp__Gmail__search_threads"], "scheduled": False,
        "permissions": {i: [OWNER] for i in ("PRIVATE", "BOOK", "JOURNAL", "RULES", "REPORTS")},
        "rules": [{"id": "RULE", "title": "Close garden cards"}],
        "settings": settings(), "boards": boards(), "passes": [["Date"], ["2026-01-02T06:00:00Z"]],
        "closures": [["Date", "Proposed", "Accepted"]], **changes,
    }
