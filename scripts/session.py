"""What the guard knows about the current session.

The hook marks a session when one of the plugin's skills loads. The scripts then
add what they read in the user's settings. Both sides only share this file: the
hook cannot call a connector, and the settings live behind one.

Without a mark the guard leaves the session alone. A mark without a readable
mode counts as a dry run.
"""

import json
import os
import re
from pathlib import Path


# When the user connects several accounts to one connector, the server of each
# other account ends with an identifier. The main account keeps the plain name.
OTHER_ACCOUNT = re.compile(r".+_[0-9a-f]{8}")

# The one search allowed in an account that is not open: it lists the configurations, by title.
CONFIGURATIONS = {
    "query": "title contains 'Mademoiselle Jeanne' and mimeType = 'application/vnd.google-apps.spreadsheet' "
             "and owner = 'me' and trashed = false",
    "excludeContentSnippets": True,
}


class Refusal(Exception):
    """The assistant must stop here, and say why."""


def path(session_id):
    name = re.sub(r"[^A-Za-z0-9-]", "_", str(session_id or ""))
    if not name:
        raise Refusal("this session has no identifier, so the guard cannot be told what to allow")
    return Path.home() / ".claude" / "mademoisellejeanne" / f"{name}.json"


def read(session_id):
    """The state of a marked session, or None when it is not one of ours."""
    try:
        state = json.loads(path(session_id).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    except ValueError:
        return {}
    return state if isinstance(state, dict) else {}


def write(session_id, state):
    target = path(session_id)
    target.parent.mkdir(parents=True, exist_ok=True)
    partial = target.with_suffix(".tmp")
    partial.write_text(json.dumps(state), encoding="utf-8")
    partial.replace(target)


def current():
    """The identifier and the state of the session a script runs in."""
    session_id = os.environ.get("CLAUDE_CODE_SESSION_ID")
    state = read(session_id)
    if state is None:
        raise Refusal("the guard did not see this skill load, so nothing here would stop a send or a deletion. "
                      "Load the skill through Claude, or work where the plugin's hooks run.")
    return session_id, state


def connector(server):
    """The name of a server without the identifier of its account."""
    return server.rpartition("_")[0] if OTHER_ACCOUNT.fullmatch(server) else server


def drive_id(url):
    """The identifier in the link of a Google file or folder, or None."""
    found = re.search(r"/(?:d|folders)/([A-Za-z0-9_-]+)", str(url or ""))
    return found[1] if found else None


def cell(text):
    """The tab, the row and the column of a place such as `Charges!F5`, or None.

    The row and the column count from zero, as the connector wants them.
    """
    found = re.fullmatch(r"(?:'((?:[^']|'')+)'|([^'!]+))!([A-Z]{1,2})([1-9][0-9]*)", str(text or "").strip())
    if not found:
        return None
    column = 0
    for letter in found[3]:
        column = column * 26 + ord(letter) - ord("A") + 1
    return (found[1] or found[2]).replace("''", "'"), int(found[4]) - 1, column - 1
