#!/usr/bin/env python3
"""Choose the configuration of this conversation, when it lives in its own Google account.

    choose.py GMAIL CALENDAR DRIVE DOCS SHEETS

Give the names of the servers of that account, such as Gmail_0a1b2c3d. From then
on, the guard opens these tools and closes those of the main Google account.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
import session  # noqa: E402
from session import Refusal  # noqa: E402

CONNECTORS = 5


def choose(servers):
    session_id, before = session.current()
    if odd := [server for server in servers if not session.OTHER_ACCOUNT.fullmatch(server)]:
        raise Refusal(f"these servers are not those of another account: {', '.join(odd)}. "
                      "The configuration of the main account needs no choice")
    if len(servers) != CONNECTORS or len({session.connector(server) for server in servers}) != CONNECTORS:
        raise Refusal("give one server for each of Gmail, Google Calendar, Google Drive, Google Docs and Google "
                      "Sheets. If one is missing, the user connects it for this account")
    own = sorted(servers)
    if before and before.get("own") != own:
        raise Refusal("this conversation already has a configuration. Ask for a new conversation")
    session.write(session_id, {**before, "own": own})
    return "The guard now works in this account. It closes the main Google account."


def main(args):
    try:
        print(choose(args))
    except Exception as error:  # the choice was not made, so say why
        print(f"STOP: {error if isinstance(error, Refusal) else repr(error)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
