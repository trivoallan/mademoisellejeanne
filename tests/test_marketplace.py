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

    def test_release_please_moves_the_tag(self):
        files = read("release-please-config.json")["packages"]["."]["extra-files"]
        self.assertIn(
            {"type": "json", "path": ".claude-plugin/marketplace.json", "jsonpath": "$.plugins[0].source.ref"},
            files,
        )


if __name__ == "__main__":
    unittest.main()
