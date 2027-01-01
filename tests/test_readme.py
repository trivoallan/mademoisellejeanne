import re
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).parent.parent
MAIN = "https://github.com/trivoallan/mademoisellejeanne/blob/main/"


class Readme(unittest.TestCase):
    def test_its_links_to_the_repository_lead_to_a_file(self):
        """The site checks the links of docs/, but it does not publish the README."""
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        paths = re.findall(re.escape(MAIN) + r"([^)#]+)", text)
        self.assertTrue(paths)
        for path in paths:
            with self.subTest(path):
                self.assertTrue((ROOT / unquote(path)).is_file())


if __name__ == "__main__":
    unittest.main()
