import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from check_skills import problems  # noqa: E402

GOOD = "---\nname: demo\ndescription: Does a thing. Use when asked.\n---\n\n# Demo\n"


class Format(unittest.TestCase):
    def found(self, text, *files):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "demo"
            skill.mkdir()
            (skill / "SKILL.md").write_text(text)
            for name in files:
                (skill / name).parent.mkdir(exist_ok=True)
                (skill / name).write_text("")
            return problems(skill)

    def test_accepts_the_format(self):
        self.assertEqual(self.found(GOOD), [])
        nested = GOOD.replace("name: demo", "name: demo\nmetadata:\n  version: '1'")
        self.assertEqual(self.found(nested + "[a](references/a.md)", "references/a.md"), [])

    def test_names_each_departure(self):
        cases = {
            "name must be": GOOD.replace("name: demo\n", ""),
            "name must be ": GOOD.replace("demo", "Demo", 1),
            "description": GOOD.replace("Does a thing. Use when asked.", ""),
            "unknown field: model": GOOD.replace("name: demo", "name: demo\nmodel: opus"),
            "quote the value": GOOD.replace("Does", "Note: does"),
            "over 500 lines": GOOD + "x\n" * 500,
            "broken link": GOOD + "[a](references/a.md)",
            "does not start": "# Demo\n",
        }
        for expected, text in cases.items():
            with self.subTest(expected):
                found = self.found(text)
                self.assertEqual(len(found), 1, found)
                self.assertIn(expected.strip(), found[0])

    def test_refuses_a_stray_file(self):
        self.assertIn("sheet.md belongs", self.found(GOOD, "sheet.md")[0])


if __name__ == "__main__":
    unittest.main()
