import json
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).parent.parent
SETUP = ROOT / "skills" / "setup"
sys.path.insert(0, str(SETUP / "scripts"))
from finish import Refusal, check, finish  # noqa: E402

TEMPLATE = json.loads((SETUP / "assets" / "jeanne.setup.json").read_text())
# Already the 7th in Paris.
NOW = datetime(2030, 1, 6, 23, 30, tzinfo=timezone.utc)


class Finish(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.config = json.loads(json.dumps(TEMPLATE))
        self.config.update(mode="live", language="fr", timezone="Europe/Paris", calendar="alex@example.com")
        self.config["boards"][0].update(name="Éphémère", url="https://trello.com/b/EXAMPLE1")
        self.config["drive"].update(name="Éphémère", url="https://drive.google.com/drive/folders/EXAMPLE1")
        for name in ("JOURNAL.md", "INDEX.md", "WANTED.md"):
            (self.root / name).write_text("# x\n")
        self.draft()

    def draft(self):
        (self.root / "jeanne.setup.json").write_text(json.dumps(self.config))

    def refused(self, *words):
        with self.assertRaises(Refusal) as caught:
            finish(self.root, NOW)
        for word in words:
            self.assertIn(word, str(caught.exception))
        self.assertTrue((self.root / "jeanne.setup.json").exists())

    def test_writes_a_config_that_opens_in_dry_run(self):
        finish(self.root, NOW)
        text = (self.root / "jeanne.json").read_text()
        config = json.loads(text)
        check(config)
        self.assertEqual(config["mode"], "dry-run")
        self.assertEqual(config["mail"]["since"], "2029-12-08")
        self.assertIn("Éphémère", text)
        self.assertEqual((self.root / "passes.csv").read_text(), "date\n2030-01-06T23:30:00Z\n")
        self.assertEqual((self.root / "closures.csv").read_text(), "date,proposed,accepted\n")
        self.assertFalse((self.root / "jeanne.setup.json").exists())

    def test_keeps_what_is_already_there(self):
        self.config["mail"]["since"] = "2029-01-01"
        self.draft()
        (self.root / "passes.csv").write_text("date\n2030-01-05T06:00:00Z\n")
        finish(self.root, NOW)
        self.assertIn("2030-01-05", (self.root / "passes.csv").read_text())
        self.assertEqual(json.loads((self.root / "jeanne.json").read_text())["mail"]["since"], "2029-01-01")

    def test_refuses_an_unfinished_draft(self):
        self.config["boards"][0]["url"] = ""
        self.draft()
        (self.root / "WANTED.md").unlink()
        self.refused("boards[0].url")
        self.config["drive"]["url"] = ""
        self.draft()
        self.refused("drive.url")
        self.config["drive"]["url"] = "https://drive.google.com/drive/folders/EXAMPLE1"
        self.config["boards"][0]["url"] = "https://trello.com/b/EXAMPLE1"
        self.draft()
        self.refused("WANTED.md")
        self.assertFalse((self.root / "jeanne.json").exists())

    def test_refuses_a_second_setup(self):
        (self.root / "jeanne.json").write_text("{}")
        self.refused("already exists")
        self.assertEqual((self.root / "jeanne.json").read_text(), "{}")

    def test_runs_as_a_script(self):
        run = [sys.executable, str(SETUP / "scripts" / "finish.py")]
        done = subprocess.run(run, cwd=self.root, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        again = subprocess.run(run, cwd=self.root, capture_output=True, text=True)
        self.assertEqual(again.returncode, 1)
        self.assertIn("STOP: jeanne.json already exists", again.stderr)
        (self.root / "jeanne.json").unlink()
        none = subprocess.run(run, cwd=self.root, capture_output=True, text=True)
        self.assertIn("no jeanne.setup.json", none.stderr)


if __name__ == "__main__":
    unittest.main()
