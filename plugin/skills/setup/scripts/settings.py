"""The user's settings: what each one must hold, described once.

The input is what the agent read in the spreadsheet, as rows of text. Nothing
here knows where the rows come from, nor changes them.
"""

import re
from datetime import date
from zoneinfo import ZoneInfo

from shared import cell, drive_id


def _text(value):
    return None


# What a user may write for a mode, and its name in the code. Case does not matter: it is typed by hand.
MODES = {"dry-run": "dry-run", "observer": "dry-run", "live": "live", "agir": "live", "setup": "setup"}


def _mode(value):
    return None if value.casefold() in MODES else "must be observer or agir, or else dry-run or live"


def _zone(value):
    try:
        ZoneInfo(value)
    except (KeyError, OSError, ValueError):  # an unknown zone raises a KeyError
        return "is not a time zone. Write it like Europe/Paris"
    return None


def day(value):
    """Why a text is not a date, or None."""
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


def _sheet(value):
    good = value.startswith("https://") and "/spreadsheets/" in value and drive_id(value)
    return None if good else "is not the link of a Google Sheets file"


def _month(value):
    return None if re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", value) else "is not a month. Write it like 2030-01"


def due(value):
    """The months, from 1 to 12, in which something is due. None when nobody knows."""
    if value in ("monthly", "never", "unknown"):
        return {"monthly": set(range(1, 13)), "never": set(), "unknown": None}[value]
    months = {int(part) for part in re.split(r"[\s,;]+", value)}
    if not months <= set(range(1, 13)):
        raise ValueError(value)
    return months


def _due(value):
    try:
        due(value)
    except ValueError:
        return "must be monthly, never, unknown, or the numbers of the months, like 1 4 7 10"
    return None


def _cell(value):
    return None if cell(value) else "is not a cell. Write it like Charges!F5"


def _state(value):
    return None if value in THEME_STATES else "must be " + ", ".join(THEME_STATES)


def _use(value):
    return None if value in USES else "must be " + ", ".join(USES)


def _weekday(value):
    return None if value in WEEKDAYS else "must be " + ", ".join(WEEKDAYS)


def _web(value):
    return None if value.startswith("https://") else "is not a link"


THEME_STATES = ("open", "closed", "refused")
USES = ("sort", "read", "ignore")
WEEKDAYS = ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")

# The states of an action in the actions tab. All but the last are also the columns of a board.
# `someday` is missing from a file made before the weekly review.
COLUMNS = ("triage", "scheduled", "todo", "waiting", "done", "someday")
STATES = (*COLUMNS, "closed")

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
    "mail.since": (OPTIONAL, day),
    "mail.sent_query": (OPTIONAL, _text),
    "mail.ideas_sources": (LIST, _text),
    "drive.name": (REQUIRED, _text),
    "drive.url": (REQUIRED, _folder),
    "files.journal": (REQUIRED, _doc),
    "files.rules": (REQUIRED, _folder),
    "files.dry_runs": (REQUIRED, _folder),
    # Where the actions live: one of these two, never both.
    "tabs.actions": (OPTIONAL, _text),
    "tabs.boards": (OPTIONAL, _text),
    # What the user calls each state of the actions tab.
    **{f"actions.{state}": (OPTIONAL, _text) for state in STATES},
    "tabs.index": (REQUIRED, _text),
    "tabs.wanted": (REQUIRED, _text),
    "tabs.passes": (REQUIRED, _text),
    "tabs.closures": (REQUIRED, _text),
    # Both are missing from a file made before the monthly step.
    "tabs.flows": (OPTIONAL, _text),
    "tabs.months": (OPTIONAL, _text),
    # Missing from a file made before the themes.
    "tabs.themes": (OPTIONAL, _text),
    # Missing from a file made before several accounts.
    "tabs.accounts": (OPTIONAL, _text),
    # Both are missing from a file made before the weekly review. Without a day, it is friday.
    "tabs.reviews": (OPTIONAL, _text),
    "review.day": (OPTIONAL, _weekday),
    # Missing from a file made before the people.
    "tabs.people": (OPTIONAL, _text),
    "budget.plans": (LIST, _text),
    "budget.file": (OPTIONAL, _sheet),
}

# The columns of the flows tab, in order: what comes back, and when.
FLOW = {
    "name": (REQUIRED, _text),
    "document": (OPTIONAL, _text),
    "document_due": (REQUIRED, _due),
    "payment_due": (REQUIRED, _due),
    "amount": (OPTIONAL, _text),
    "source": (OPTIONAL, _text),
    "cell": (OPTIONAL, _cell),
    "label": (OPTIONAL, _text),
}

# The columns of the months tab, in order. A month that misses nothing is closed for good.
MONTH = {
    "month": (REQUIRED, _month),
    "closed": (REQUIRED, _text),
    "found": (OPTIONAL, _text),
    "missing": (OPTIONAL, _text),
}

# The columns of the themes tab, in order. A line with a subject belongs to the theme of the same name.
THEME = {
    "theme": (REQUIRED, _text),
    "subject": (OPTIONAL, _text),
    "state": (REQUIRED, _state),
    "label": (OPTIONAL, _text),
    "folder": (OPTIONAL, _folder),
}

# The columns of the accounts tab, in order: the other Google accounts, and what the user allows in each.
ACCOUNT = {
    "account": (REQUIRED, _text),
    "use": (REQUIRED, _use),
    "since": (OPTIONAL, day),
    "folder": (OPTIONAL, _folder),
}

# The columns of the reviews tab, in order. The first line only says when the count began, so it shows nothing.
REVIEW = {
    "date": (REQUIRED, day),
    "shown": (OPTIONAL, _text),
    "left": (OPTIONAL, _text),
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
    "someday": (OPTIONAL, _text),
}

# The columns of the actions tab, in order. The user edits it by hand, so nothing
# is refused here: the opening reports what it cannot read.
ACTION = ("action", "state", "date", "theme", "done_when", "context", "notes", "created", "seen", "moved", "with")

# The columns of the people tab, in order. Like the actions, it is edited by hand: the opening only reports.
PERSON = ("name", "role", "addresses", "phone", "contact", "kept")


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
            values[key] = MODES.get(value.casefold(), value) if key == "mode" else value
    if _header(rows, 0) in SETTINGS:
        errors.append("the header line of the settings is gone: put a first line back above them")
    errors += [f"{key} is missing" for key, (need, _) in SETTINGS.items() if need == REQUIRED and key not in values]
    return values, errors, warnings


def _table(rows, columns, what):
    """Returns the lines of a tab, by column, and the errors."""
    lines, errors = [], []
    for row in cells(rows):
        line = dict(zip(columns, row + [""] * len(columns)))
        first = next(iter(columns))
        where = f"{what} {line[first] or len(lines) + 1!r}"
        for column, (need, problem) in columns.items():
            if not line[column]:
                if need == REQUIRED:
                    errors.append(f"{where}: {column} is empty")
            elif found := problem(line[column]):
                errors.append(f"{where}: {column} {found}: {line[column]!r}")
        lines.append(line)
    return lines, errors


def _twice(lines, column):
    values = [line[column] for line in lines if line[column]]
    return sorted({value for value in values if values.count(value) > 1})


def read_flows(rows):
    """Returns what comes back, and the errors."""
    flows, errors = _table(rows, FLOW, "flow")
    errors += [f"flow {flow['name']!r}: it names a cell without the label of its line"
               for flow in flows if flow["cell"] and not flow["label"]]
    errors += [f"the cell {value!r} belongs to several flows" for value in _twice(flows, "cell")]
    if (head := _header(rows, 2)) and not _due(head):
        errors.append("the header line of the flows is gone: put a first line back above them")
    return flows, errors


def read_months(rows):
    """Returns the months already closed, and the errors."""
    months, errors = _table(rows, MONTH, "month")
    errors += [f"the month {value} is there twice" for value in _twice(months, "month")]
    if not _month(_header(rows, 0)):
        errors.append("the header line of the months is gone: put a first line back above them")
    return months, errors


def read_themes(rows):
    """Returns the themes and their subjects, one line each, and the errors."""
    themes, errors = _table(rows, THEME, "theme")
    names = [(line["theme"].casefold(), line["subject"].casefold()) for line in themes]
    errors += [f"the theme {' > '.join(filter(None, name))!r} is there twice"
               for name in sorted({name for name in names if names.count(name) > 1})]
    errors += [f"the subject {line['subject']!r} names a theme that has no line of its own: {line['theme']!r}"
               for line, (theme, subject) in zip(themes, names) if subject and (theme, "") not in names]
    if _header(rows, 2) in THEME_STATES:
        errors.append("the header line of the themes is gone: put a first line back above them")
    return themes, errors


def read_accounts(rows):
    """Returns the Google accounts other than the main one, and the errors."""
    accounts, errors = _table(rows, ACCOUNT, "account")
    names = [account["account"].casefold() for account in accounts]
    errors += [f"the account {name!r} is there twice" for name in sorted({n for n in names if names.count(n) > 1})]
    for account in accounts:
        if account["use"] in ("sort", "read") and not account["since"]:
            errors.append(f"account {account['account']}: since is empty. Older mail stays where it is, so give a date")
        if account["folder"] and account["use"] != "sort":
            errors.append(f"account {account['account']}: only a sorted account can have a folder, "
                          "since documents are filed there")
    if _header(rows, 1) in USES:
        errors.append("the header line of the accounts is gone: put a first line back above them")
    return accounts, errors


def read_reviews(rows):
    """Returns the weekly reviews already made, and the errors."""
    reviews, errors = _table(rows, REVIEW, "review")
    if not day(_header(rows, 0)):
        errors.append("the header line of the reviews is gone: put a first line back above them")
    return reviews, errors


def read_boards(rows):
    """Returns the boards and the errors."""
    boards, errors = _table(rows, BOARD, "board")
    for board in boards:
        names = [board[column].casefold() for column in COLUMNS if board[column]]
        for name in sorted({name for name in names if names.count(name) > 1}):
            errors.append(f"board {board['name']}: {name!r} is the list of several columns. Each one needs its own")
    if _header(rows, 1).startswith("https://"):
        errors.append("the header line of the boards is gone: put a first line back above them")
    return boards, errors or ([] if boards else ["no board is listed"])


def read_people(rows):
    """Returns the people the user's subjects involve, the errors and the warnings."""
    people = [dict(zip(PERSON, row + [""] * len(PERSON))) for row in cells(rows)]
    for person in people:
        person["addresses"] = [part.casefold() for part in re.split(r"[\s,;]+", person["addresses"]) if part]
    addresses = [address for person in people for address in set(person["addresses"])]
    names = [person["name"].casefold() for person in people]
    warnings = ["a line of the people has no name: ask who it is"] if "" in names else []
    warnings += [f"{value!r} is on two lines of the people: ask whether they are the same"
                 for listed in (names, addresses) for value in sorted({v for v in listed if v and listed.count(v) > 1})]
    errors = ["the header line of the people is gone: put a first line back above them"] if "@" in _header(rows, 2) else []
    return people, errors, warnings


def read_actions(rows, names):
    """Returns the actions with their line number in the tab, and the errors.

    `names` gives the word the user chose for each state. `role` and `seen_role`
    hold the state behind the word, or None when it is none of them.
    """
    roles = {name.casefold(): state for state, name in names.items()}
    errors = [f"actions.{state} is missing" for state in STATES if state not in names and state != "someday"]
    if len(roles) != len(names):
        errors.append("two states of the actions have the same name")
    cells(rows)  # refuses what is not a list of rows
    actions = []
    for number, row in enumerate(rows[1:], 2):
        clean = ["" if cell is None else str(cell).strip() for cell in row]
        if any(clean):
            line = dict(zip(ACTION, clean + [""] * len(ACTION)))
            actions.append({**line, "line": number, "role": roles.get(line["state"].casefold()),
                            "seen_role": roles.get(line["seen"].casefold())})
    if _header(rows, 1).casefold() in roles:
        errors.append("the header line of the actions is gone: put a first line back above them")
    return actions, errors
