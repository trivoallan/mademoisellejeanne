#!/usr/bin/env python3
"""Count and archive conversations with the `gmail` command of Antigravity.

It can do three things, and no other: search, add one label, and archive. It
never deletes or sends anything. It leaves alone a conversation that refuses its
label, and stops after three in a row.

  inbox.py senders QUERY           who fills the inbox, from a sample
  inbox.py list QUERY FILE [SKIP]  save the conversations of a group, minus
                                   those that the query SKIP returns
  inbox.py archive FILE LABEL_ID   label, then archive, what FILE lists
  inbox.py restore FILE            put back in the inbox what was archived

`archive` and `restore` stop after about 90 seconds. Run them again to go on.
"""

import json
import re
import shutil
import subprocess
import sys
import time
from collections import defaultdict
from pathlib import Path

MAX = 500
SAMPLE = 200
SECONDS = 90
ID = re.compile(r"[0-9a-f]{10,20}")
LABEL = re.compile(r"Label_\w+")


class Stop(Exception):
    """Nothing more can be done. The message says why."""


class Skip(Exception):
    """This conversation stays as it is."""


def gmail(*words):
    """Run one `gmail` command, without a shell: a query is never code."""
    done = subprocess.run(["gmail", *words], capture_output=True, text=True, timeout=120)
    if done.returncode:
        raise Stop((done.stderr or done.stdout).strip()[:300] or f"gmail stopped with {done.returncode}")
    return done.stdout


def threads(query, most=MAX):
    """The conversations that a query returns, as the command gives them."""
    text = gmail("readonly", "threads", query, "--max", str(most), "--json")
    try:
        data = json.loads(text.strip() or "[]")
    except ValueError:
        raise Stop("the search did not return JSON") from None
    if isinstance(data, dict):
        data = data.get("threads") or next((v for v in data.values() if isinstance(v, list)), [])
    found = {}
    for item in data:
        ident = item.get("threadId") or item.get("id") if isinstance(item, dict) else item
        if not isinstance(ident, str) or not ID.fullmatch(ident):
            raise Stop(f"no conversation identifier in the search. Fields: {names(item)}")
        found[ident] = item
    return found


def names(item):
    """The names of the fields, without their values: they hold mail."""
    return ", ".join(sorted(item)) if isinstance(item, dict) else type(item).__name__


def field(item, *wanted):
    """The first value with one of these names, at any depth, headers included."""
    if isinstance(item, dict):
        if str(item.get("name", "")).lower() in wanted and isinstance(item.get("value"), str):
            return item["value"]
        for key, value in item.items():
            if key.lower() in wanted and isinstance(value, str):
                return value
    for value in item.values() if isinstance(item, dict) else item if isinstance(item, list) else ():
        if found := field(value, *wanted):
            return found
    return ""


def senders(query):
    """One line per sender, the biggest first, with up to three subjects."""
    found = threads(query, SAMPLE)
    groups = defaultdict(list)
    for item in found.values():
        sender = field(item, "from", "sender")
        address = re.search(r"[^\s<>\"]+@[^\s<>\"]+", sender)
        groups[address[0].lower() if address else ""].append(field(item, "subject"))
    if found and set(groups) == {""}:
        raise Stop(f"the search does not name the senders. Fields: {names(next(iter(found.values())))}")
    print(f"{len(found)} conversations read" + (", and there are more" if len(found) >= SAMPLE else ""))
    for address, subjects in sorted(groups.items(), key=lambda g: -len(g[1]))[:20]:
        print(f"{len(subjects)}\t{address or '(no address)'}\t{' | '.join(list(dict.fromkeys(subjects))[:3])}")


def save(query, path, skip=None):
    """Write the identifiers of a group in a file, one per line."""
    found = threads(query)
    mixed = threads(skip) if skip else {}
    if len(mixed) >= MAX:
        raise Stop("too many conversations to leave out: narrow the group")
    kept = [i for i in found if i not in mixed]
    Path(path).write_text("".join(f"{i}\n" for i in kept), encoding="utf-8")
    print(f"{len(kept)} conversations listed, {len(found) - len(kept)} left out"
          + (", and there are more: list again after archiving" if len(found) >= MAX else ""))


def each(path, done, act):
    """Apply `act` to each line of the file that `done` does not hold yet."""
    wanted = Path(path).read_text(encoding="utf-8").split()
    if bad := [i for i in wanted if not ID.fullmatch(i)]:
        raise Stop(f"not a conversation: {bad[0][:40]}")
    done = Path(done)
    seen = set(done.read_text(encoding="utf-8").split()) if done.exists() else set()
    left = [i for i in wanted if i not in seen]
    start, count, skipped, row = time.monotonic(), 0, 0, 0
    with done.open("a", encoding="utf-8") as log:
        try:
            for ident in left:
                if time.monotonic() - start > SECONDS:
                    break
                try:
                    act(ident)
                except Skip as error:
                    skipped, row = skipped + 1, row + 1
                    if row == 3:
                        raise Stop(f"three conversations in a row were refused. {error}") from None
                    continue
                row = 0
                log.write(ident + "\n")
                log.flush()
                count += 1
        finally:
            print(f"{count} done in {time.monotonic() - start:.0f} s, {len(left) - count - skipped} left"
                  + (f", {skipped} untouched" if skipped else ""))


def archive(path, label):
    """Label first: a conversation without the label could not be put back."""
    if not LABEL.fullmatch(label):
        raise Stop("the label must be one the user's account created, such as Label_12")

    def act(ident):
        # A conversation carries the identifier of its first message.
        try:
            gmail("mutate", "add-label", ident, label)
        except Stop as error:
            raise Skip(error) from None
        gmail("mutate", "archive", "--thread", ident)

    each(path, f"{path}.archived", act)


def restore(path):
    """Put back what `archive` did, and only that."""
    done = f"{path}.archived"
    if not Path(done).exists():
        raise Stop("nothing was archived from this file")
    each(done, f"{path}.restored", lambda ident: gmail("mutate", "add-label", ident, "INBOX"))


ACTIONS = {"senders": (senders, 1, 1), "list": (save, 2, 3), "archive": (archive, 2, 2), "restore": (restore, 1, 1)}


def main(words):
    action, least, most = ACTIONS.get(words[0] if words else "", (None, 0, 0))
    if not action or not least <= len(words) - 1 <= most:
        print(__doc__)
        return 2
    if not shutil.which("gmail"):
        print("stopped: the `gmail` command cannot be reached from a script")
        return 1
    try:
        action(*words[1:])
    except (Stop, OSError, subprocess.TimeoutExpired) as error:
        print(f"stopped: {error}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
