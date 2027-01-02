"""claude.ai loads the skills without the root of the plugin, so each one must run alone."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from helpers import PLUGIN, ROOT, SKILLS

COPIES = [SKILLS / skill / "scripts" / name for skill in ("pass", "setup") for name in ("settings.py", "shared.py")]
COPIES += [SKILLS / "pass" / "scripts" / "session.py", SKILLS / "pass" / "assets" / "rules.json"]


class Standalone(unittest.TestCase):
    def test_a_skill_copied_out_of_the_plugin_runs(self):
        for script in ("pass/scripts/open.py", "setup/scripts/setup.py"):
            with self.subTest(script), tempfile.TemporaryDirectory() as tmp:
                skill = script.split("/")[0]
                shutil.copytree(SKILLS / skill, Path(tmp) / skill, ignore=shutil.ignore_patterns("__pycache__"))
                done = subprocess.run([sys.executable, script], cwd=tmp, input="{}", capture_output=True, text=True)
                # Called with nothing, a script refuses. That it can say so proves that it loaded.
                self.assertTrue(done.stderr.startswith("STOP: "), done.stderr)

    def test_the_copies_match_their_source(self):
        for copy in COPIES:
            with self.subTest(copy.relative_to(ROOT)):
                self.assertEqual(copy.read_bytes() if copy.exists() else None, (PLUGIN / "scripts" / copy.name).read_bytes(),
                                 "run `mise run build:skills`")


if __name__ == "__main__":
    unittest.main()
