"""What the scripts share: the refusal, and how to read the names and links of Google."""

import re


# When the user connects several accounts to one connector, the server of each
# other account ends with an identifier. The main account keeps the plain name.
OTHER_ACCOUNT = re.compile(r".+_[0-9a-f]{8}")


class Refusal(Exception):
    """The assistant must stop here, and say why."""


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
