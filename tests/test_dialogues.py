import re
import unittest
from pathlib import Path

DOCS = Path(__file__).parent.parent / "docs"
DIALOGUE = re.compile(r"^ *> \*\*(Vous|Jeanne) :\*\* «", re.MULTILINE)


class Dialogues(unittest.TestCase):
    """Local ADR-0030: a reader hears Jeanne, or what to say to her."""

    def test_each_ability_shows_an_example_of_dialogue(self):
        pages = sorted((DOCS / "explications").glob("fonctions-*.md"))
        self.assertTrue(pages)
        for page in pages:
            abilities = re.split(r"^## ", page.read_text(encoding="utf-8"), flags=re.MULTILINE)[1:]
            self.assertTrue(abilities, page.name)
            for ability in abilities:
                with self.subTest(page=page.name, ability=ability.partition("\n")[0]):
                    self.assertRegex(ability, DIALOGUE)

    def test_each_guide_shows_an_example_of_dialogue(self):
        pages = sorted((DOCS / "guides").glob("*.md"))
        self.assertTrue(pages)
        for page in pages:
            with self.subTest(page.name):
                self.assertRegex(page.read_text(encoding="utf-8"), DIALOGUE)


if __name__ == "__main__":
    unittest.main()
