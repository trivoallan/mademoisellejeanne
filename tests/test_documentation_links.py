"""Jeanne gives links to the documentation site: each one must lead to a page."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
LINK = re.compile(r"https://trivoallan\.github\.io/mademoisellejeanne/([^\s)|#]*)")


class DocumentationLinks(unittest.TestCase):
    def test_every_link_of_a_skill_leads_to_a_page(self):
        links = [
            (path.relative_to(ROOT), page)
            for path in sorted((ROOT / "plugin" / "skills").rglob("*.md"))
            for page in LINK.findall(path.read_text(encoding="utf-8"))
        ]
        self.assertTrue(links)
        for path, page in links:
            with self.subTest(skill=str(path), page=page):
                self.assertTrue(page.endswith("/"), "the address ends with a slash")
                self.assertTrue((ROOT / "docs" / f"{page[:-1]}.md").is_file())


if __name__ == "__main__":
    unittest.main()
