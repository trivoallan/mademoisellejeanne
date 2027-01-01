"""The user's settings: what each one must hold, described once.

The input is what the agent read in the spreadsheet, as rows of text. Nothing
here knows where the rows come from, nor changes them.
"""

from datetime import date
from zoneinfo import ZoneInfo

from session import drive_id


def _text(value):
    return None


def _mode(value):
    return None if value in ("dry-run", "live", "setup") else "must be dry-run or live"


def _zone(value):
    try:
        ZoneInfo(value)
    except (KeyError, OSError, ValueError):  # an unknown zone raises a KeyError
        return "is not a time zone. Write it like Europe/Paris"
    return None


def _day(value):
    try:
        if date.fromisoformat(value).isoformat() == value:
            return None
    except ValueError:
        pass
    return "is not a date. Write it like 2030-01-07"


def _folder(value):
    good = value.startswith("https://") and "/folders/" in value and drive_id(value)
    return None if good else "is not the link of a Drive folder"


def _doc(value):
    good = value.startswith("https://") and "/document/" in value and drive_id(value)
    return None if good else "is not the link of a Google Doc"


def _web(value):
    return None if value.startswith("https://") else "is not a link"


REQUIRED, OPTIONAL, LIST = "required", "optional", "list"

SETTINGS = {
    "mode": (REQUIRED, _mode),
    "language": (REQUIRED, _text),
    "timezone": (REQUIRED, _zone),
    "calendar": (REQUIRED, _text),
    "mail.labels.today": (REQUIRED, _text),
    "mail.labels.todo": (REQUIRED, _text),
    "mail.labels.follow_up": (REQUIRED, _text),
    "mail.labels.ideas": (REQUIRED, _text),
    "mail.labels.review": (REQUIRED, _text),
    "mail.draft_label": (REQUIRED, _text),
    "mail.since": (OPTIONAL, _day),
    "mail.sent_query": (OPTIONAL, _text),
    "mail.ideas_sources": (LIST, _text),
    "drive.name": (REQUIRED, _text),
    "drive.url": (REQUIRED, _folder),
    "files.journal": (REQUIRED, _doc),
    "files.rules": (REQUIRED, _folder),
    "files.dry_runs": (REQUIRED, _folder),
    "tabs.boards": (REQUIRED, _text),
    "tabs.index": (REQUIRED, _text),
    "tabs.wanted": (REQUIRED, _text),
    "tabs.passes": (REQUIRED, _text),
    "tabs.closures": (REQUIRED, _text),
}

# The columns of the boards tab, in order.
BOARD = {
    "name": (REQUIRED, _text),
    "url": (REQUIRED, _web),
    "scope": (REQUIRED, _text),
    "triage": (REQUIRED, _text),
    "scheduled": (OPTIONAL, _text),
    "todo": (REQUIRED, _text),
    "waiting": (REQUIRED, _text),
    "done": (REQUIRED, _text),
}
COLUMNS = ("triage", "scheduled", "todo", "waiting", "done")


def cells(rows):
    """The rows under the header, as stripped text, without the empty ones."""
    if not isinstance(rows, list) or not all(isinstance(row, list) for row in rows):
        raise ValueError("expected a list of rows, each a list of cells")
    clean = [["" if cell is None else str(cell).strip() for cell in row] for row in rows[1:]]
    return [row for row in clean if any(row)]


def _header(rows, column):
    """The cell of the first line, which `cells` skips: the user may have erased the header."""
    return str(rows[0][column] or "").strip() if rows and len(rows[0]) > column else ""


def read_settings(rows):
    """Returns the settings, the errors and the warnings. Every error is listed."""
    values, errors, warnings = {}, [], []
    for key, value in ((row + ["", ""])[:2] for row in cells(rows)):
        if not key:
            errors.append(f"a line holds {value!r} without a name")
            continue
        if key not in SETTINGS:
            warnings.append(f"unknown setting {key!r}: it changes nothing. Is it misspelt?")
            continue
        need, problem = SETTINGS[key]
        if not value:
            errors.append(f"{key} is empty")
        elif found := problem(value):
            errors.append(f"{key} {found}: {value!r}")
        if need == LIST:
            values.setdefault(key, []).append(value)
        elif key in values:
            errors.append(f"{key} is there twice")
        else:
            values[key] = value
    if _header(rows, 0) in SETTINGS:
        errors.append("the header line of the settings is gone: put a first line back above them")
    errors += [f"{key} is missing" for key, (need, _) in SETTINGS.items() if need == REQUIRED and key not in values]
    return values, errors, warnings


def read_boards(rows):
    """Returns the boards and the errors."""
    boards, errors = [], []
    for row in cells(rows):
        board = dict(zip(BOARD, row + [""] * len(BOARD)))
        where = f"board {board['name'] or len(boards) + 1!r}"
        for column, (need, problem) in BOARD.items():
            if not board[column]:
                if need == REQUIRED:
                    errors.append(f"{where}: {column} is empty")
            elif found := problem(board[column]):
                errors.append(f"{where}: {column} {found}: {board[column]!r}")
        names = [board[column].casefold() for column in COLUMNS if board[column]]
        for name in sorted({name for name in names if names.count(name) > 1}):
            errors.append(f"{where}: {name!r} is the list of several columns. Each one needs its own")
        boards.append(board)
    if _header(rows, 1).startswith("https://"):
        errors.append("the header line of the boards is gone: put a first line back above them")
    return boards, errors or ([] if boards else ["no board is listed"])
