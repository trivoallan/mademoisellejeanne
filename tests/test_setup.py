import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree

from helpers import SKILLS
from settings import ACCOUNT, ACTION, BOARD, FLOW, MONTH, PERSON, SETTINGS, STATES, THEME, read_actions, read_boards, read_settings
from setup import Refusal, book, move
import workbook
from workbook import MAIN, RELS

SETUP = SKILLS / "setup"
# Already the 7th in Paris.
NOW = datetime(2030, 1, 6, 23, 30, tzinfo=timezone.utc)
NS = {"m": MAIN}


def load(path):
    """The tabs of a spreadsheet file, and its links by tab and cell."""
    tabs, links = {}, {}
    with zipfile.ZipFile(path) as file:
        for i, sheet in enumerate(ElementTree.fromstring(file.read("xl/workbook.xml")).iterfind(".//m:sheet", NS), 1):
            tree = ElementTree.fromstring(file.read(f"xl/worksheets/sheet{i}.xml"))
            tabs[sheet.get("name")] = [[c.find(".//m:t", NS).text or "" for c in row] for row in tree.iterfind(".//m:row", NS)]
            if anchors := tree.findall(".//m:hyperlink", NS):
                targets = {r.get("Id"): r.get("Target")
                           for r in ElementTree.fromstring(file.read(f"xl/worksheets/_rels/sheet{i}.xml.rels"))}
                links[sheet.get("name")] = {a.get("ref"): targets[a.get(f"{{{RELS}}}id")] for a in anchors}
    return tabs, links


class Case(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.out = self.root / "book.xlsx"
        self.draft = json.loads((SETUP / "assets" / "draft.json").read_text())
        self.draft["settings"].update({"language": "fr", "timezone": "Europe/Paris", "calendar": "alex@example.com",
                                       "drive.name": 'Éphémère & "co"'})
        self.draft["boards"][0]["name"] = "Éphémère"


class Book(Case):
    def test_writes_a_spreadsheet_the_pass_understands(self):
        text = book(self.draft, self.out, NOW)
        tabs, _ = load(self.out)
        self.assertEqual(list(tabs), ["Settings", "Actions", "Index", "Wanted", "Passes", "Closures", "Flows", "Months",
                                      "Themes", "Accounts", "Reviews", "People"])
        values, errors, warnings = read_settings(tabs["Settings"])
        self.assertEqual((values["mode"], values["mail.since"], warnings), ("setup", "2029-12-08", []))
        self.assertEqual(values["drive.name"], 'Éphémère & "co"')
        self.assertEqual(tabs["Passes"], [["Date"], ["2030-01-06T23:30:00Z"]])
        # Only the links are left, and the script names their cells.
        left = ["drive.url", "files.journal", "files.rules", "files.dry_runs"]
        self.assertEqual(errors, [f"{key} is empty" for key in left])
        for key in [*left, "mode"]:
            row = [r[0] for r in tabs["Settings"]].index(key) + 1
            self.assertIn(f"Settings!B{row}  {key}", text)
        self.assertNotIn("Boards", text)
        self.assertNotIn("tabs.boards", values)
        self.assertEqual(read_actions(tabs["Actions"], {state: values[f"actions.{state}"] for state in STATES}), ([], []))

    def test_writes_a_board_when_the_user_asks_for_trello(self):
        text = book({**self.draft, "trello": True}, self.out, NOW)
        tabs, _ = load(self.out)
        self.assertNotIn("Actions", tabs)
        self.assertFalse([row for row in tabs["Settings"] if row[0].startswith("actions.") or row[0] == "tabs.actions"])
        self.assertIn("Boards!B2", text)
        self.assertEqual(len(read_boards(tabs["Boards"])[1]), 1)

    def test_writes_the_same_spreadsheet_as_requests(self):
        self.draft["accounts"] = [{"account": "Club", "use": "sort"}]
        text = book(self.draft, self.out, NOW)
        out = self.root / "book.json"
        self.assertEqual(book(self.draft, out, NOW).replace("book.json", "book.xlsx"), text)
        requests = json.loads(out.read_text(encoding="utf-8"))["requests"]
        titles = {p["sheetId"]: p["title"] for r in requests for kind in ("addSheet", "updateSheetProperties")
                  if kind in r for p in [r[kind]["properties"]]}
        tabs = {titles[r["updateCells"]["start"]["sheetId"]]: [
            [c["userEnteredValue"]["stringValue"] for c in row["values"]] for row in r["updateCells"]["rows"]]
            for r in requests if "updateCells" in r}
        self.assertEqual(tabs, load(self.out)[0])
        # A link goes on the cell, and nothing is deleted.
        linked = workbook.requests({"Index": [["Document"], [("Quote", "https://example.com/1")]]})["requests"][-1]
        self.assertEqual(linked["updateCells"]["rows"][1]["values"][0]["userEnteredFormat"]["textFormat"],
                         {"link": {"uri": "https://example.com/1"}})
        self.assertEqual({kind for r in requests for kind in r},
                         {"addSheet", "updateSheetProperties", "repeatCell", "updateCells"})

    def test_keeps_the_link_of_an_adopted_folder(self):
        link = "https://drive.google.com/drive/folders/THEIRS"
        self.draft["settings"]["drive.url"] = link
        text = book(self.draft, self.out, NOW)
        self.assertEqual(read_settings(load(self.out)[0]["Settings"])[0]["drive.url"], link)
        self.assertNotIn("drive.url", text)

    def test_writes_the_accounts_with_their_first_day(self):
        self.draft["accounts"] = [{"account": "Club", "use": "sort"}, {"account": "Old", "use": "ignore"}]
        book(self.draft, self.out, NOW)
        rows = load(self.out)[0]["Accounts"]
        self.assertEqual([row[:3] for row in rows[1:]], [["Club", "sort", "2029-12-08"], ["Old", "ignore", ""]])

    def test_the_draft_knows_every_required_setting(self):
        required = {key for key, (need, _) in SETTINGS.items() if need == "required"}
        self.assertEqual(set(self.draft["settings"]), required | {"tabs.actions", "tabs.boards", *(f"actions.{state}" for state in STATES),
                                                                "tabs.flows", "tabs.months", "tabs.themes", "tabs.accounts",
                                                                "tabs.reviews", "tabs.people"})
        self.assertEqual(len(self.draft["headers"]["flows"]), len(FLOW))
        self.assertEqual(len(self.draft["headers"]["months"]), len(MONTH))
        self.assertEqual(len(self.draft["headers"]["themes"]), len(THEME))
        self.assertEqual(len(self.draft["headers"]["accounts"]), len(ACCOUNT))
        self.assertEqual(len(self.draft["headers"]["actions"]), len(ACTION))
        self.assertEqual(len(self.draft["headers"]["people"]), len(PERSON))
        self.assertEqual(list(self.draft["boards"][0]), list(BOARD))

    def test_refuses_a_bad_draft(self):
        self.draft["settings"]["timezone"] = "Paris"
        with self.assertRaises(Refusal):
            book(self.draft, self.out, NOW)
        self.draft["settings"].update({"timezone": "Europe/Paris", "tabs.index": "Actions"})
        with self.assertRaises(Refusal):
            book(self.draft, self.out, NOW)
        self.assertFalse(self.out.exists())


class Move(Case):
    def setUp(self):
        super().setUp()
        self.repository = self.root / "file"
        (self.repository / "rules").mkdir(parents=True)
        columns = {"triage": "Received", "todo": "To do", "waiting": "Waiting", "done": "Done"}
        config = {
            "mode": "live", "language": "en", "timezone": "Europe/London", "calendar": "alex@example.com",
            "boards": [{"name": "Garden", "url": "https://trello.com/b/EXAMPLE2", "scope": "all", "columns": columns}],
            "mail": {"labels": {"today": "T", "todo": "D", "follow_up": "F", "ideas": "I", "review": "R"},
                     "draft_label": "paperwork", "ideas_sources": ["a.example", "b.example"]},
            "drive": {"name": "Paperwork", "url": "https://drive.google.com/drive/folders/EXAMPLE3"},
            "files": {"journal": "JOURNAL.md", "index": "INDEX.md", "wanted": "WANTED.md", "passes": "passes.csv",
                      "closures": "closures.csv", "rules": "rules", "dry_runs": "dry-runs"}}
        for name, text in {
            "jeanne.json": json.dumps(config),
            "INDEX.md": "# Index\n\nAn introduction.\n\n| Document | Date | Established |\n| --- | :-: | --- |\n"
                        "| [Quote](https://drive.google.com/file/d/EX1/view) | 007 | =1+1 a \\| b |\n| Old | 2029 | |\n",
            "WANTED.md": "| a | b | c |\n|---|---|---|\n",
            "JOURNAL.md": "# J\n\n**07/01/2030 — One.** x\n\n**08/01/2030 — Two.** y\n",
            "passes.csv": "date,count\n2030-01-05T06:00:00Z,12\n", "closures.csv": "date,proposed,accepted\n",
            "rules/garden.md": "# A rule\n",
        }.items():
            (self.repository / name).write_text(text)

    def test_moves_every_line(self):
        text = move(self.repository, self.draft, self.out, NOW)
        for part in ("index: 2 lines", "NOT MOVED  An introduction.", "wanted: 0 lines", "2 dated titles", "garden.md"):
            self.assertIn(part, text)
        tabs, links = load(self.out)
        self.assertEqual(tabs["Index"][1:], [["Quote", "007", "=1+1 a | b"], ["Old", "2029", ""]])
        self.assertEqual(links, {"Index": {"A2": "https://drive.google.com/file/d/EX1/view"}})
        self.assertEqual(tabs["Passes"], [["date", "count"], ["2030-01-05T06:00:00Z", "12"]])
        values, errors, warnings = read_settings(tabs["Settings"])
        self.assertEqual((values["mode"], values["timezone"], warnings), ("setup", "Europe/London", []))
        self.assertEqual(values["mail.ideas_sources"], ["a.example", "b.example"])
        self.assertEqual(errors, [f"files.{name} is empty" for name in ("journal", "rules", "dry_runs")])
        self.assertEqual(read_boards(tabs["Boards"])[1], [])

    def test_refuses_a_line_it_cannot_place(self):
        (self.repository / "WANTED.md").write_text("| a | b | c |\n|---|---|---|\n| 1 | 2 | 3 | 4 |\n")
        with self.assertRaises(Refusal):
            move(self.repository, self.draft, self.out, NOW)
        self.assertFalse(self.out.exists())


class Script(Case):
    def run_script(self, *args):
        return subprocess.run([sys.executable, str(SETUP / "scripts" / "setup.py"), *map(str, args)],
                              capture_output=True, text=True)

    def test_reads_its_arguments(self):
        draft = self.root / "draft.json"
        draft.write_text(json.dumps(self.draft))
        self.assertEqual(self.run_script("book", draft, self.out).returncode, 0)
        self.assertTrue(self.out.exists())
        self.assertIn("jeanne.json", self.run_script("move", self.root, draft, self.out).stderr)
        self.assertIn("setup.py book", self.run_script().stderr)


if __name__ == "__main__":
    unittest.main()
