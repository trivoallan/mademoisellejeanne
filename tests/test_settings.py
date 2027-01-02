import unittest

from helpers import boards, settings
from shared import cell
from settings import due, read_accounts, read_boards, read_flows, read_months, read_people, read_settings, read_themes


class Settings(unittest.TestCase):
    def errors(self, rows):
        return "\n".join(read_settings(rows)[1])

    def test_a_complete_file(self):
        values, errors, warnings = read_settings(settings())
        self.assertEqual((errors, warnings), ([], []))
        self.assertEqual(values["timezone"], "Europe/London")

    def test_lists_every_error_at_once(self):
        found = self.errors(settings(mode="lvie", timezone="Europe/Pariss", language="", mail__since="07/01/2030",
                                     drive__url="Paperwork", files__journal=None))
        for text in ("mode must be", "timezone is not", "language is empty", "mail.since is not", "drive.url is not",
                     "files.journal is missing"):
            self.assertIn(text, found)
        self.assertEqual(len(found.splitlines()), 6)

    def test_the_mode_in_french_or_in_english(self):
        for written, mode in (("observer", "dry-run"), ("agir", "live"), ("Agir", "live"), ("dry-run", "dry-run"), ("live", "live")):
            values, errors, _ = read_settings(settings(mode=written))
            self.assertEqual((values["mode"], errors), (mode, []), written)

    def test_an_empty_optional_setting_is_an_error(self):
        self.assertIn("mail.since is empty", self.errors(settings(mail__since="")))
        self.assertEqual(self.errors(settings(mail__since=None)), "")

    def test_refuses_what_is_not_a_time_zone(self):
        for zone in ("../etc", "/etc/passwd", "Europe", "é"):
            self.assertIn("timezone is not", self.errors(settings(timezone=zone)), zone)

    def test_a_repeated_line(self):
        self.assertIn("mode is there twice", self.errors([*settings(), ["mode", "live"]]))
        rows = [*settings(), ["mail.ideas_sources", "a.example"], ["mail.ideas_sources", "b.example"]]
        values, errors, _ = read_settings(rows)
        self.assertEqual((values["mail.ideas_sources"], errors), (["a.example", "b.example"], []))

    def test_an_unknown_setting_only_warns(self):
        _, errors, warnings = read_settings([*settings(), ["mail.sicne", "x"], [], ["", ""]])
        self.assertEqual(errors, [])
        self.assertIn("mail.sicne", warnings[0])

    def test_a_value_without_a_name(self):
        self.assertIn("without a name", self.errors([*settings(), ["", "x"]]))

    def test_refuses_what_is_not_a_table(self):
        for rows in (None, "x", ["x"]):
            with self.assertRaises(ValueError):
                read_settings(rows)

    def test_a_folder_is_not_a_document(self):
        doc, folder = "https://docs.google.com/document/d/X/edit", "https://drive.google.com/drive/u/0/folders/X"
        for key in ("drive__url", "files__rules", "files__dry_runs"):
            self.assertIn("Drive folder", self.errors(settings(**{key: doc})), key)
            self.assertEqual(self.errors(settings(**{key: folder})), "", key)
        self.assertIn("Google Doc", self.errors(settings(files__journal=folder)))

    def test_an_erased_header(self):
        self.assertIn("header line", self.errors([["mail.since", "2026-01-01"], *settings()[1:]]))
        rows = boards()
        self.assertIn("header line", "\n".join(read_boards([rows[1], rows[1]])[1]))

    def test_a_list_has_one_role(self):
        self.assertIn("'done' is the list of several", "\n".join(read_boards(boards(todo="Done"))[1]))

    def test_when_something_is_due(self):
        for text, months in (("monthly", set(range(1, 13))), ("never", set()), ("unknown", None), ("9", {9}),
                             ("1, 4 7;10", {1, 4, 7, 10})):
            self.assertEqual(due(text), months)
        for text in ("13", "0", "yearly", "", "1,"):
            with self.assertRaises(ValueError, msg=text):
                due(text)

    def test_cells(self):
        self.assertEqual(cell("Charges!F5"), ("Charges", 4, 5))
        self.assertEqual(cell("'Alex''s costs'!AA1"), ("Alex's costs", 0, 26))
        for text in ("F5", "Charges!F0", "Charges!F2:F5", "", None):
            self.assertIsNone(cell(text))

    def test_flows(self):
        head = ["Flow", "Document", "Document due", "Payment due"]
        good = ["Rent", "notice", "monthly", "monthly", "", "", "Charges!F5", "Rent"]
        flows, errors = read_flows([head, good, ["Water", "", "unknown", "never"]])
        self.assertEqual(([f["cell"] for f in flows], errors), (["Charges!F5", ""], []))
        errors = "\n".join(read_flows([head, good, [*good[:7]], ["Tax", "", "yearly", ""], [*good[:6], "F5", "x"]])[1])
        for text in ("without the label", "belongs to several", "document_due must be", "payment_due is empty",
                     "cell is not a cell"):
            self.assertIn(text, errors)
        self.assertIn("header line", read_flows([good])[1][0])

    def test_months(self):
        head = ["Month", "Closed on"]
        self.assertEqual(read_months([head, ["2030-01", "2030-02-01"]])[1], [])
        errors = "\n".join(read_months([head, ["2030-01", "x"], ["2030-01", "x"], ["January", ""]])[1])
        for text in ("there twice", "is not a month", "closed is empty"):
            self.assertIn(text, errors)
        self.assertIn("header line", read_months([["2030-01", "x"]])[1][0])

    def test_accounts(self):
        head, day, folder = ["Account", "Use", "Since", "Folder"], "2030-01-01", "https://drive.google.com/drive/folders/CLUB"
        club = ["Club", "sort", day, folder]
        accounts, errors = read_accounts([head, club, ["Work", "read", day], ["Old", "ignore"]])
        self.assertEqual(([a["use"] for a in accounts], errors), (["sort", "read", "ignore"], []))
        self.assertEqual(read_accounts([head]), ([], []))
        for rows, reason in (([club, ["club", "ignore"]], "there twice"), ([["Club", "trier"]], "must be sort, read, ignore"),
                             ([["Club", ""]], "use is empty"), ([["Club", "read"]], "since is empty"),
                             ([["Club", "sort", "x"]], "is not a date"),
                             ([["Club", "read", day, folder]], "only a sorted account")):
            self.assertIn(reason, "\n".join(read_accounts([head, *rows])[1]), rows)
        self.assertIn("header line", read_accounts([club])[1][0])

    def test_themes(self):
        head = ["Theme", "Subject", "State", "Label", "Folder"]
        home = ["Home", "", "open", "Home", "https://drive.google.com/drive/folders/HOME"]
        themes, errors = read_themes([head, home, ["Home", "Works", "open"], ["Pets", "", "refused"]])
        self.assertEqual(([t["subject"] for t in themes], errors), (["", "Works", ""], []))
        self.assertEqual(read_themes([head]), ([], []))
        errors = "\n".join(read_themes([head, home, ["home", "", "ouvert"], ["Car", "Repairs", "open", "", "car"]])[1])
        for text in ("'home' is there twice", "state must be open, closed, refused", "no line of its own: 'Car'",
                     "folder is not the link"):
            self.assertIn(text, errors)
        self.assertIn("header line", read_themes([home])[1][0])

    def test_people(self):
        head = ["Name", "Role", "Addresses", "Phone", "Contact", "Kept on"]
        manager = ["Canal", "building manager", "Desk@canal.example, keys@canal.example"]
        people, errors, warnings = read_people([head, manager, [], ["Town hall", "", "", "", "", "2030-01-01"]])
        self.assertEqual((errors, warnings), ([], []))
        self.assertEqual([p["addresses"] for p in people], [["desk@canal.example", "keys@canal.example"], []])
        self.assertEqual(people[1]["kept"], "2030-01-01")
        self.assertEqual(read_people([head]), ([], [], []))
        warnings = "\n".join(read_people([head, manager, ["canal"], ["Other", "", "keys@canal.example"], ["", "x"]])[2])
        for text in ("'canal' is on two lines", "'keys@canal.example' is on two lines", "has no name"):
            self.assertIn(text, warnings)
        self.assertIn("header line", read_people([manager])[1][0])

    def test_boards(self):
        found, errors = read_boards(boards())
        self.assertEqual((found[0]["done"], errors), ("Done", []))
        self.assertEqual(read_boards([["Name"]])[1], ["no board is listed"])
        errors = "\n".join(read_boards([["Name"], ["Garden", "trello", "x"]])[1])
        for text in ("'Garden': url is not a link", "triage is empty", "done is empty"):
            self.assertIn(text, errors)


if __name__ == "__main__":
    unittest.main()
