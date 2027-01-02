"""The folder `plugin/` is installed alone: it holds what Jeanne needs, and nothing else."""

import re
import unittest

from helpers import PLUGIN, ROOT

CONTENT = {".antigravity-plugin", ".claude-plugin", "LICENSE", "README.md", "assets", "hooks", "mcp_config.json", "scripts", "skills"}
NETWORK = re.compile(r"UrlFetchApp|urllib.request|http.client|import.socket|import.requests")


class PluginFolder(unittest.TestCase):
    def test_holds_only_what_the_plugin_needs(self):
        """With a package.json and its lockfile, Claude Code would install our development tools."""
        self.assertEqual({path.name for path in PLUGIN.iterdir()}, CONTENT)

    def test_runs_scripts_it_holds(self):
        commands = (PLUGIN / "hooks" / "hooks.json").read_text(encoding="utf-8")
        scripts = re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w/.]+)", commands)
        self.assertTrue(scripts)
        for script in scripts:
            self.assertTrue((PLUGIN / script).is_file(), script)

    def test_carries_the_license_of_the_repository(self):
        self.assertEqual((PLUGIN / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())

    def test_calls_no_server(self):
        """Local ADR-0016, whose own check does not read this folder (local ADR-0035)."""
        for path in sorted(PLUGIN.rglob("*.py")):
            with self.subTest(path.relative_to(ROOT)):
                self.assertIsNone(NETWORK.search(path.read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
