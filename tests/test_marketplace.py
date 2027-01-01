import json
import unittest
from pathlib import Path

ROOT = Path(__file__).parent.parent


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class Marketplace(unittest.TestCase):
    def test_offers_the_released_version(self):
        """Users get the last release, never what main holds."""
        plugin = read(".claude-plugin/plugin.json")
        [entry] = read(".claude-plugin/marketplace.json")["plugins"]
        self.assertEqual(entry["name"], plugin["name"])
        self.assertEqual(entry["source"]["ref"], "v" + plugin["version"])

    def test_describes_one_plugin_to_claude_and_antigravity(self):
        """One plugin and one version for both: the second manifest only adds fields."""
        claude, antigravity = read(".claude-plugin/plugin.json"), read(".antigravity-plugin/plugin.json")
        self.assertEqual(claude, {key: antigravity.get(key) for key in claude})

    def test_release_please_moves_the_tag(self):
        files = read("release-please-config.json")["packages"]["."]["extra-files"]
        self.assertIn(
            {"type": "json", "path": ".claude-plugin/marketplace.json", "jsonpath": "$.plugins[0].source.ref"},
            files,
        )
        for manifest in (".claude-plugin/plugin.json", ".antigravity-plugin/plugin.json"):
            self.assertIn({"type": "json", "path": manifest, "jsonpath": "$.version"}, files)

    def test_release_please_moves_the_version_of_the_readme(self):
        """It rewrites the version on the line that carries its marker, and only there."""
        files = read("release-please-config.json")["packages"]["."]["extra-files"]
        self.assertIn({"type": "generic", "path": "README.md"}, files)
        lines = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
        [line] = [line for line in lines if "x-release-please-version" in line]
        self.assertIn(f"la {read('.claude-plugin/plugin.json')['version']}.", line)


if __name__ == "__main__":
    unittest.main()
