import json
import re
import subprocess
import unittest
from pathlib import Path

RECORDS = Path(__file__).parent.parent / "plugin" / "skills" / "records"
SKILL = (RECORDS / "SKILL.md").read_text(encoding="utf-8")


HEADERS = json.loads((RECORDS.parent / "setup" / "assets" / "draft.json").read_text(encoding="utf-8"))["headers"]


class Templates(unittest.TestCase):
    def test_the_title_search_finds_the_entry_of_the_journal_template(self):
        pattern = re.search(r"^grep -nE '(.+)' JOURNAL$", SKILL, re.M)[1]
        journal = RECORDS / "assets" / "journal.md"
        found = subprocess.run(["grep", "-E", pattern, journal], capture_output=True, text=True).stdout
        entries = [line for line in journal.read_text(encoding="utf-8").splitlines() if line.startswith("**")]
        self.assertEqual(found.splitlines(), entries)
        self.assertEqual(len(entries), 1)

    def test_the_skill_describes_the_columns_of_the_index_in_order(self):
        section = SKILL.split("\n## The index\n")[1].split("\n\n| State |")[0]
        described = re.findall(r"^\| ([^|]+) \|", section, re.M)
        self.assertEqual(HEADERS["index"], [c for c in described if c not in ("Column", "---")])

    def test_the_wanted_list_keeps_its_three_columns(self):
        self.assertEqual(HEADERS["wanted"], ["Document", "Why it is needed", "Who has it"])


if __name__ == "__main__":
    unittest.main()
