import unittest

from helpers import boards, settings
from settings import read_boards, read_settings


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

    def test_boards(self):
        found, errors = read_boards(boards())
        self.assertEqual((found[0]["done"], errors), ("Done", []))
        self.assertEqual(read_boards([["Name"]])[1], ["no board is listed"])
        errors = "\n".join(read_boards([["Name"], ["Garden", "trello", "x"]])[1])
        for text in ("'Garden': url is not a link", "triage is empty", "done is empty"):
            self.assertIn(text, errors)


if __name__ == "__main__":
    unittest.main()
