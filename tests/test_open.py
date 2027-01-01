import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from helpers import OWNER, SKILLS, opening, settings
from open import Refusal, closure_advice, report, window

NOW = datetime(2030, 1, 7, 7, 0, tzinfo=timezone.utc)


class Window(unittest.TestCase):
    def test_reads_the_last_line(self):
        rows = [["2030-01-02T06:00:00Z"], ["2030-01-04T08:00:00+02:00"]]
        self.assertEqual(window(rows, NOW), datetime(2030, 1, 4, 6, 0, tzinfo=timezone.utc))

    def test_refuses_what_it_cannot_compare(self):
        for date in ("2030-01-04T06:00:00", "yesterday", "", "2031-01-01T00:00:00Z"):
            with self.assertRaises(Refusal, msg=date):
                window([[date]], NOW)
        with self.assertRaises(Refusal):
            window([], NOW)


class Closures(unittest.TestCase):
    def test_five_whole_lists_in_a_row(self):
        whole = ["2030-01-01", "3", "3"]
        self.assertIn("stop proposing", closure_advice([whole] * 5))
        self.assertIsNone(closure_advice([whole] * 4))
        for breaks in (["d", "3", "2"], ["d", "3", ""], ["d", "3"], ["d", "0", "0"]):
            self.assertIsNone(closure_advice([whole] * 4 + [breaks]), breaks)

    def test_an_unreadable_line_does_not_block(self):
        self.assertIn("WARNING", closure_advice([["d", "", "3"]] + [["d", "3", "3"]] * 4))


class Report(unittest.TestCase):
    def refused(self, *words, **changes):
        with self.assertRaises(Refusal) as caught:
            report(opening(**changes), NOW)
        for word in words:
            self.assertIn(word, str(caught.exception))

    def test_says_what_a_pass_needs(self):
        text, state = report(opening(), NOW)
        for part in ("DRY RUN", "since 2026-01-02T06:00:00Z", "Close garden cards", "Garden club", "after:2026/01/01",
                     "folders/DOCUMENTS", "todo = To do"):
            self.assertIn(part, text)
        self.assertNotIn("WARNING", text)
        self.assertEqual(state, {"mode": "dry-run", "book": "BOOK", "docs": ["JOURNAL", "RULE"],
                                 "folders": ["PRIVATE", "RULES", "REPORTS"]})

    def test_refuses_with_every_error(self):
        self.refused("language is missing", "done is empty", settings=settings(language=None),
                     boards=[["Name"], ["x", "https://x", "x", "x", "", "x", "x"]])
        self.refused("setup is not finished", settings=settings(mode="setup"))
        self.refused("mail.since is in the future", settings=settings(mail__since="2062-01-01"))

    def test_refuses_a_shared_file(self):
        private = opening()["permissions"]
        friend = {"type": "user", "role": "reader", "emailAddress": "sam@example.com"}
        self.refused("spreadsheet is shared (sam@example.com)", permissions={**private, "BOOK": [OWNER, friend]})
        self.refused("shared (anyone)", permissions={**private, "RULES": [OWNER, {"type": "anyone", "role": "reader"}]})
        self.refused("journal was not read", permissions={**private, "JOURNAL": []})

    def test_warns_about_an_unknown_setting(self):
        self.assertIn("'x'", report(opening(settings=[*settings(), ["x", "y"]]), NOW)[0])


class Script(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name) / ".claude" / "mademoisellejeanne" / "s1.json"
        self.env = {**os.environ, "HOME": tmp.name, "CLAUDE_CODE_SESSION_ID": "s1"}

    def open(self, data):
        return subprocess.run([sys.executable, str(SKILLS / "pass" / "scripts" / "open.py")], input=json.dumps(data),
                              env=self.env, capture_output=True, text=True)

    def wake(self, state):
        self.file.parent.mkdir(parents=True, exist_ok=True)
        self.file.write_text(json.dumps(state))

    def test_refuses_without_the_guard(self):
        done = self.open(opening())
        self.assertEqual(done.returncode, 1)
        self.assertIn("the guard did not see", done.stderr)
        self.assertFalse(self.file.exists())
        del self.env["CLAUDE_CODE_SESSION_ID"]
        self.assertIn("no identifier", self.open(opening()).stderr)

    def test_tells_the_guard_the_mode(self):
        self.wake({})
        done = self.open(opening(settings=settings(mode="live")))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(json.loads(self.file.read_text())["mode"], "live")

    def test_a_refused_opening_ends_the_live_mode(self):
        self.wake({"mode": "live"})
        self.assertEqual(self.open(opening(passes=[])).returncode, 1)
        self.assertEqual(json.loads(self.file.read_text()), {})

    def test_a_refused_opening_lets_a_setup_go_on(self):
        self.wake({"mode": "setup", "book": "BOOK"})
        self.assertEqual(self.open(opening(boards=[])).returncode, 1)
        self.assertEqual(json.loads(self.file.read_text())["mode"], "setup")


if __name__ == "__main__":
    unittest.main()
