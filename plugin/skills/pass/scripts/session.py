"""What the guard and the opening script tell each other about the current session.

Each session of ours has a folder of its own. The guard leaves a mark there for each
skill of the plugin that loads, and one when it judges a tool. The opening script
writes what a pass allows. One file per mark, because skills load side by side.

Where the plugin's hooks do not run, nothing is ever marked, and the scripts go on alone.
"""

import json
import os
import re
from pathlib import Path


class Session:
    def __init__(self, identifier):
        self.folder = Path.home() / ".claude" / "mademoisellejeanne" / re.sub(r"[^A-Za-z0-9-]", "_", identifier)

    def mark(self, name):
        self.folder.mkdir(parents=True, exist_ok=True)
        (self.folder / name).touch()

    def has(self, name):
        return (self.folder / name).exists()

    def ours(self):
        return self.folder.is_dir()

    def allow(self, allowed):
        """Write what the open pass allows, or nothing when no pass is open."""
        target = self.folder / "pass.json"
        if allowed is None:
            target.unlink(missing_ok=True)
            return
        partial = target.with_suffix(".tmp")
        partial.write_text(json.dumps(allowed), encoding="utf-8")
        partial.replace(target)

    def allowed(self):
        """What the open pass allows, or None."""
        try:
            return json.loads((self.folder / "pass.json").read_text(encoding="utf-8"))
        except FileNotFoundError:
            return None


def guarded():
    """The session a script runs in, if the guard has judged a tool in it. Otherwise None."""
    identifier = os.environ.get("CLAUDE_CODE_SESSION_ID")
    session = Session(identifier) if identifier else None
    return session if session and session.has("judged") else None
