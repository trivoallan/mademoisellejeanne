import json
import unittest
from pathlib import Path

ROOT = Path(__file__).parent.parent


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class Marketplace(unittest.TestCase):
    def test_offers_the_folder_of_the_plugin_at_the_released_tag(self):
        """Never `main`, and never the whole repository: local ADR-0018 and ADR-0035."""
        plugin = read("plugin/.claude-plugin/plugin.json")
        [entry] = read(".claude-plugin/marketplace.json")["plugins"]
        self.assertEqual(entry["name"], plugin["name"])
        self.assertEqual(entry["source"], {
            "source": "git-subdir", "url": "https://github.com/trivoallan/mademoisellejeanne.git",
            "path": "plugin", "ref": f"v{plugin['version']}"})

    def test_describes_one_plugin_to_claude_and_antigravity(self):
        """One plugin and one version for both. The second manifest adds fields, and a description as short as Google advises."""
        claude, antigravity = read("plugin/.claude-plugin/plugin.json"), read("plugin/.antigravity-plugin/plugin.json")
        shared = claude.keys() - {"description"}
        self.assertEqual({key: claude[key] for key in shared}, {key: antigravity.get(key) for key in shared})
        self.assertTrue(120 <= len(antigravity["description"]) <= 160)
        self.assertTrue((ROOT / "plugin" / antigravity["logo"]).is_file())

    def test_release_please_moves_the_version_and_the_tag(self):
        files = read("release-please-config.json")["packages"]["."]["extra-files"]
        self.assertIn(
            {"type": "json", "path": ".claude-plugin/marketplace.json", "jsonpath": "$.plugins[0].source.ref"}, files)
        for manifest in ("plugin/.claude-plugin/plugin.json", "plugin/.antigravity-plugin/plugin.json"):
            self.assertIn({"type": "json", "path": manifest, "jsonpath": "$.version"}, files)

    def test_release_please_moves_the_version_of_the_readme(self):
        """It rewrites the version on the line that carries its marker, and only there."""
        files = read("release-please-config.json")["packages"]["."]["extra-files"]
        self.assertIn({"type": "generic", "path": "README.md"}, files)
        lines = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
        [line] = [line for line in lines if "x-release-please-version" in line]
        self.assertIn(f"la {read('plugin/.claude-plugin/plugin.json')['version']}.", line)

    def test_release_please_moves_the_version_of_the_clear_out_script(self):
        """A pasted script never updates itself: its version says where it comes from."""
        files = read("release-please-config.json")["packages"]["."]["extra-files"]
        self.assertIn({"type": "generic", "path": "clear-out-sheet/Code.js"}, files)
        lines = (ROOT / "clear-out-sheet" / "Code.js").read_text(encoding="utf-8").splitlines()
        [line] = [line for line in lines if "x-release-please-version" in line]
        self.assertIn(f"Version {read('plugin/.claude-plugin/plugin.json')['version']} ", line)


if __name__ == "__main__":
    unittest.main()
