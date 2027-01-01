import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "skills" / "pass" / "scripts"))
from open import Refusal, always_accepted, check, window  # noqa: E402

EXAMPLE = json.loads((ROOT / "examples" / "jeanne.json").read_text())
NOW = datetime(2030, 1, 7, 7, 0, tzinfo=timezone.utc)
ENV = {**os.environ, "GIT_AUTHOR_NAME": "a", "GIT_AUTHOR_EMAIL": "a@example.com",
       "GIT_COMMITTER_NAME": "a", "GIT_COMMITTER_EMAIL": "a@example.com"}
ENV.pop("CLAUDE_PROJECT_DIR", None)


class Window(unittest.TestCase):
    def test_reads_the_last_line(self):
        rows = [{"date": "2030-01-02T06:00:00Z"}, {"date": "2030-01-04T08:00:00+02:00"}]
        self.assertEqual(window(rows, NOW), datetime(2030, 1, 4, 6, 0, tzinfo=timezone.utc))

    def test_refuses_what_it_cannot_compare(self):
        for date in ("2030-01-04T06:00:00", "yesterday", "", None, "2031-01-01T00:00:00Z"):
            with self.assertRaises(Refusal, msg=date):
                window([{"date": date}], NOW)
        with self.assertRaises(Refusal):
            window([], NOW)


class Config(unittest.TestCase):
    def test_the_example_is_complete(self):
        check(EXAMPLE)

    def test_names_everything_missing(self):
        broken = json.loads(json.dumps(EXAMPLE))
        del broken["boards"][1]["columns"]["done"], broken["mail"]["labels"]["review"], broken["files"]["journal"], broken["drive"]
        with self.assertRaises(Refusal) as caught:
            check(broken)
        for name in ("boards[1].columns.done", "mail.labels.review", "files.journal", "drive.name", "drive.url"):
            self.assertIn(name, str(caught.exception))

    def test_refuses_an_unreadable_mail_date(self):
        for since in ("last month", "", None, 2030):
            with self.assertRaises(Refusal, msg=since):
                check({**EXAMPLE, "mail": {**EXAMPLE["mail"], "since": since}})


class Closures(unittest.TestCase):
    def test_five_whole_lists_in_a_row(self):
        whole = {"proposed": "3", "accepted": "3"}
        self.assertTrue(always_accepted([whole] * 5))
        self.assertFalse(always_accepted([whole] * 4))
        for breaks in ({"proposed": "3", "accepted": "2"}, {"proposed": "3", "accepted": ""},
                       {"proposed": "0", "accepted": "0"}):
            self.assertFalse(always_accepted([whole] * 4 + [breaks]))


class Opening(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.git(self.tmp, "init", "-q", "--bare", "-b", "main", "remote")
        self.home = self.clone("home")
        (self.home / "jeanne.json").write_text(json.dumps(EXAMPLE))
        (self.home / "passes.csv").write_text("date\n2026-01-02T06:00:00Z\n")
        (self.home / "rules").mkdir()
        (self.home / "rules" / "garden.md").write_text("# A rule\n")
        self.push(self.home)

    def git(self, where, *args):
        subprocess.run(("git", "-C", str(where)) + args, check=True, capture_output=True, env=ENV)

    def clone(self, name):
        self.git(self.tmp, "clone", "-q", "remote", name)
        return self.tmp / name

    def push(self, where):
        self.git(where, "add", "-A")
        self.git(where, "commit", "-qm", "x")
        self.git(where, "push", "-q", "origin", "HEAD:main")

    def open(self):
        return subprocess.run([sys.executable, str(ROOT / "skills" / "pass" / "scripts" / "open.py")],
                              cwd=self.home, env=ENV, capture_output=True, text=True)

    def test_opens(self):
        done = self.open()
        self.assertEqual(done.returncode, 0, done.stderr)
        for text in ("DRY RUN", "since 2026-01-02T06:00:00Z", "garden.md", "Garden club", "after:2030/01/01", "folders/EXAMPLE3"):
            self.assertIn(text, done.stdout)
        self.assertNotIn("WARNING", done.stdout)

    def test_refuses_a_stale_copy(self):
        other = self.clone("other")
        (other / "new.md").write_text("x")
        self.push(other)
        done = self.open()
        self.assertEqual(done.returncode, 1)
        self.assertIn("1 commit(s) behind", done.stderr)
        self.assertNotIn("window", done.stdout)

    def test_refuses_when_the_remote_is_unreachable(self):
        self.git(self.home, "remote", "set-url", "origin", str(self.tmp / "gone"))
        self.assertEqual(self.open().returncode, 1)

    def test_warns_about_an_unfinished_pass(self):
        (self.home / "draft.md").write_text("x")
        self.assertIn("uncommitted changes", self.open().stdout)
        self.git(self.home, "add", "-A")
        self.git(self.home, "commit", "-qm", "x")
        self.assertIn("1 commit(s) not on origin/main", self.open().stdout)


if __name__ == "__main__":
    unittest.main()
