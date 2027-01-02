import re
import unittest
from pathlib import Path

PAGES = Path(__file__).parent.parent / "docs" / "explications"


class Features(unittest.TestCase):
    def test_each_ability_shows_an_example_of_dialogue(self):
        """A reader who hesitates to install hears Jeanne, or what to say to her."""
        pages = sorted(PAGES.glob("fonctions-*.md"))
        self.assertTrue(pages)
        for page in pages:
            abilities = re.split(r"^## ", page.read_text(encoding="utf-8"), flags=re.M)[1:]
            self.assertTrue(abilities, page.name)
            for ability in abilities:
                title = ability.partition("\n")[0]
                if title == "Voir aussi":
                    continue
                with self.subTest(page=page.name, ability=title):
                    self.assertRegex(ability, r"(?m)^> \*\*(Vous|Jeanne) :\*\* «")


if __name__ == "__main__":
    unittest.main()
