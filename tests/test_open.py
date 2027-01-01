import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from helpers import OWNER, SKILLS, STATES, boards, monthly, opening, settings, tracked
from open import Refusal, closure_advice, report, window

NOW = datetime(2030, 1, 7, 7, 0, tzinfo=timezone.utc)


class Window(unittest.TestCase):
    def test_reads_the_last_line(self):
        rows = [["2030-01-02T06:00:00Z"], ["2030-01-04T08:00:00+02:00"]]
        self.assertEqual(window(rows, NOW), datetime(2030, 1, 4, 6, 0, tzinfo=timezone.utc))

    def test_refuses_what_it_cannot_compare(self):
        for date in ("2030-01-04T06:00:00", "yesterday", "", "2031-01-01T00:00:00Z"):
            with self.assertRaises(Refusal, msg=date):
                window([[date]], NOW)
        with self.assertRaises(Refusal):
            window([], NOW)


class Closures(unittest.TestCase):
    def test_five_whole_lists_in_a_row(self):
        whole = ["2030-01-01", "3", "3"]
        self.assertIn("stop proposing", closure_advice([whole] * 5))
        self.assertIsNone(closure_advice([whole] * 4))
        for breaks in (["d", "3", "2"], ["d", "3", ""], ["d", "3"], ["d", "0", "0"]):
            self.assertIsNone(closure_advice([whole] * 4 + [breaks]), breaks)

    def test_an_unreadable_line_does_not_block(self):
        self.assertIn("WARNING", closure_advice([["d", "", "3"]] + [["d", "3", "3"]] * 4))


class Report(unittest.TestCase):
    def refused(self, *words, **changes):
        with self.assertRaises(Refusal) as caught:
            report(opening(**changes), NOW)
        for word in words:
            self.assertIn(word, str(caught.exception))

    def test_says_what_a_pass_needs(self):
        text, state = report(opening(), NOW)
        for part in ("DRY RUN", "since 2026-01-02T06:00:00Z", "Close garden cards", "Garden club", "after:2026/01/01",
                     "folders/DOCUMENTS", "todo = To do"):
            self.assertIn(part, text)
        self.assertNotIn("WARNING", text)
        self.assertEqual(state, {"mode": "dry-run", "book": "BOOK", "docs": ["JOURNAL", "RULE"],
                                 "folders": ["PRIVATE", "RULES", "REPORTS"], "trello": True})

    def test_refuses_with_every_error(self):
        self.refused("language is missing", "done is empty", settings=settings(language=None),
                     boards=[["Name"], ["x", "https://x", "x", "x", "", "x", "x"]])
        self.refused("setup is not finished", settings=settings(mode="setup"))
        self.refused("mail.since is in the future", settings=settings(mail__since="2062-01-01"))

    def test_refuses_a_shared_file(self):
        private = opening()["permissions"]
        friend = {"type": "user", "role": "reader", "emailAddress": "sam@example.com"}
        self.refused("spreadsheet is shared (sam@example.com)", permissions={**private, "BOOK": [OWNER, friend]})
        self.refused("shared (anyone)", permissions={**private, "RULES": [OWNER, {"type": "anyone", "role": "reader"}]})
        self.refused("journal was not read", permissions={**private, "JOURNAL": []})

    def test_refuses_the_private_folder_as_the_documents_folder(self):
        for folder in ("PRIVATE", "RULES", "REPORTS"):
            self.refused("drive.url is the private folder",
                         settings=settings(drive__url=f"https://drive.google.com/drive/folders/{folder}"))

    def test_warns_about_an_unknown_setting(self):
        self.assertIn("'x'", report(opening(settings=[*settings(), ["x", "y"]]), NOW)[0])


class Monthly(unittest.TestCase):
    RENT = ["Rent", "notice", "monthly", "monthly", "500", "lease", "Charges!F5", "Rent"]
    TAX = ["Tax", "", "9", "unknown"]
    FILE = "https://docs.google.com/spreadsheets/d/BUDGET/edit"

    def text(self, *flows, now=NOW, **changes):
        return report(monthly(*flows, **changes), now)[0]

    def errors(self, **changes):
        with self.assertRaises(Refusal) as caught:
            report(monthly(self.RENT, **changes), NOW)
        return str(caught.exception)

    def test_an_ordinary_pass_says_nothing(self):
        text = self.text(self.TAX, months=[["2029-12", "2030-01-02"]])
        self.assertNotIn("month  ", text)
        self.assertNotIn("Tax", text)
        self.assertIn("not set up", report(opening(), NOW)[0])

    def test_closes_every_month_that_ended_one_by_one(self):
        # The first pass took place in November, whatever the later ones wrote.
        passes = [["Date"], ["2029-11-20T06:00:00Z"], ["2030-01-04T06:00:00Z"]]
        text = self.text(self.RENT[:6], self.TAX, passes=passes)
        for part in ("2029-11 has ended", "2029-12 has ended", "2030-01 has begun", "2029-11   document due  Rent: notice",
                     "2030-01   payment due  Rent: 500", "unknown   payment of Tax"):
            self.assertIn(part, text)
        self.assertNotIn("document due  Tax", text)
        text = self.text(months=[["2029-10", "x"], ["2029-12", "x"]], passes=passes)
        self.assertIn("2029-11 has ended", text)
        self.assertNotIn("2029-12 has ended", text)
        self.assertIn("no flow is listed", text)

    def test_the_month_is_the_one_of_the_user(self):
        late = datetime(2029, 12, 31, 23, 30, tzinfo=timezone.utc)
        rows = {"months": [["2029-11", "x"]], "passes": [["Date"], ["2029-12-30T06:00:00Z"]], "now": late}
        paris = settings(tabs__flows="F", tabs__months="M", timezone="Europe/Paris")
        self.assertNotIn("2029-12 has ended", self.text(**rows))
        self.assertIn("2029-12 has ended", self.text(**rows, settings=paris))

    def test_a_month_in_waiting_and_a_useless_step(self):
        text = self.text(months=[["2029-12", "x", "2", "YNAB"]])
        self.assertIn("2029-12 still waits for: YNAB", text)
        self.assertNotIn("has begun", text)
        quiet = [["2029-10", "x", "0"], ["2029-11", "x", "0"]]
        self.assertIn("offer to stop", self.text(months=[*quiet, ["2029-12", "x", "0", "y"]]))
        self.assertNotIn("offer to stop", self.text(months=[*quiet, ["2029-12", "x", "1", "y"]]))

    def budget(self, **changes):
        rows = settings(tabs__flows="F", tabs__months="M", budget__file=self.FILE, budget__plans="Home")
        return monthly(self.RENT, **{"settings": rows, "budget_tabs": [{"title": "Charges"}],
                                     "plans": [{"id": "P1", "name": "Home"}, {"id": "P2", "name": "Old"}], **changes})

    def test_tells_the_guard_the_cells_and_the_plans(self):
        text, state = report(self.budget(), NOW)
        self.assertEqual((state["budget"], state["plans"]), ({"file": "BUDGET", "cells": [[0, 4, 5]]}, ["P1"]))
        self.assertIn(self.FILE, text)
        text, state = report(self.budget(plans=None), NOW)
        self.assertIn("YNAB was not read", text)
        self.assertEqual(state["plans"], [])

    def test_refuses_a_budget_it_cannot_place(self):
        with self.assertRaises(Refusal) as caught:
            report(self.budget(budget_tabs=[], plans=[], book="BUDGET"), NOW)
        for part in ("no tab 'Charges'", "no plan 'Home'", "own spreadsheet"):
            self.assertIn(part, str(caught.exception))
        self.assertIn("budget.file is missing", self.errors())

    def test_refuses_tabs_it_cannot_trust(self):
        self.assertIn("has not ended", self.errors(months=[["2030-01", "x"]], flows=[["Flow"], self.TAX]))
        self.assertIn("'Flows' was not read", self.errors(flows=None))
        self.assertIn("is not a month", self.errors(months=[["x", "x"]]))
        self.assertIn("go together", self.errors(settings=settings(tabs__flows="Flows")))
        self.assertIn("budget needs", self.errors(settings=settings(budget__plans="Home")))


class Accounts(unittest.TestCase):
    HEAD = ["Account", "Use", "Since", "Folder"]
    FOLDER = "https://drive.google.com/drive/folders/"
    CLUB = ["Club", "sort", "2030-01-01"]
    GMAIL = {"server": "Gmail_0a1b2c3d", "account": "Club"}

    def open(self, *rows, **changes):
        return report(opening(**{"settings": settings(tabs__accounts="Accounts"), "accounts": [self.HEAD, *rows],
                                 **changes}), NOW)

    def test_one_account_changes_nothing(self):
        self.assertEqual(self.open(), report(opening(), NOW))

    def test_tells_the_guard_the_tools_of_each_account(self):
        drive = {"server": "Google_Drive_0a1b2c3e", "account": "club"}
        work, old = ({"server": f"Gmail_0000000{i}", "account": name} for i, name in enumerate(("Work", "Old")))
        text, state = self.open([*self.CLUB, self.FOLDER + "CLUB"], ["Work", "read", "2030-01-02"], ["Old", "ignore"],
                                connections=[self.GMAIL, drive, work, old])
        for part in ("account     Club: sort, only `after:2030/01/01`, folder " + self.FOLDER + "CLUB",
                     "Gmail_0a1b2c3d: Club, sort", "account     Old: ignore"):
            self.assertIn(part, text)
        self.assertNotIn("WARNING", text)
        self.assertEqual(state["accounts"], {"Gmail_0a1b2c3d": "sort", "Google_Drive_0a1b2c3e": "sort", "Gmail_00000000": "read"})
        self.assertEqual(sorted(state["labels"]), ["Sort/Follow up", "Sort/Ideas", "Sort/Review", "Sort/To do", "Sort/Today",
                                                   "paperwork"])

    def test_an_account_nobody_chose_stays_closed(self):
        for changes in ({}, {"settings": settings()}):
            text, state = self.open(connections=[self.GMAIL, {**self.GMAIL, "server": "Google_Drive_0a1b2c3e"}], **changes)
            self.assertEqual(text.count("connected, not chosen"), 1)
            self.assertNotIn("accounts", state)

    def test_an_account_that_does_not_answer_does_not_stop_the_pass(self):
        self.assertIn("'Club' has no Gmail tools here", self.open(self.CLUB, ["Old", "ignore"])[0])
        drive = [{**self.GMAIL, "server": "Google_Drive_0a1b2c3e"}]
        self.assertIn("'Club' has no Gmail tools here", self.open(self.CLUB, connections=drive)[0])
        self.assertNotIn("'Old'", self.open(self.CLUB, ["Old", "ignore"])[0])

    def test_an_account_belongs_to_one_configuration(self):
        text, state = self.open(connections=[self.GMAIL], configured=["club"])
        self.assertNotIn("Club", text)
        self.assertNotIn("accounts", state)
        with self.assertRaisesRegex(Refusal, "holds another configuration"):
            self.open(self.CLUB, connections=[self.GMAIL], configured=["Club"])

    def test_a_chosen_configuration_can_follow_the_main_account(self):
        plain = opening(settings=settings(tabs__accounts="Accounts"), accounts=[self.HEAD, self.CLUB],
                        connections=[{"server": "Gmail", "account": "Club"}])
        text, state = report(plain, NOW, ["Gmail_0a1b2c3e"])
        self.assertEqual(state["accounts"], {"Gmail": "sort"})
        self.assertNotIn("no Gmail tools", text)
        with self.assertRaisesRegex(Refusal, "belongs to this configuration"):
            report({**plain, "connections": [self.GMAIL]}, NOW, ["Gmail_0a1b2c3d"])

    def test_refuses_a_tab_it_cannot_trust(self):
        for rows, changes, reason in (((), {"accounts": None}, "'Accounts' was not read"),
                                      ((["Club", "sort"],), {}, "since is empty"),
                                      ((["Club", "read", "2030-01-08"],), {}, "in the future"),
                                      ((self.CLUB,), {"connections": [{**self.GMAIL, "server": "Gmail_2"}]}, "tell it apart"),
                                      ((self.CLUB,), {"connections": [self.GMAIL, {**self.GMAIL, "server": "Gmail_ffffffff"}]},
                                       "both called"),
                                      (([*self.CLUB, self.FOLDER + "RULES"],), {}, "private folder"),
                                      (([*self.CLUB, self.FOLDER + "DOCUMENTS"],), {}, "already")):
            with self.assertRaises(Refusal) as caught:
                self.open(*rows, **changes)
            self.assertIn(reason, str(caught.exception))


class Actions(unittest.TestCase):
    def line(self, state="To do", date="", seen=None):
        return ["Call the plumber", state, date, "", "", "", "", "", state if seen is None else seen]

    def signals(self, *lines):
        return [text for text in report(tracked(*lines), NOW)[0].splitlines() if text.startswith("  line")]

    def test_a_quiet_list_says_nothing(self):
        text, state = report(tracked(self.line(), self.line("Waiting", "2030-01-08"), self.line("Closed", "x")), NOW)
        self.assertIn("2 to follow, 1 closed", text)
        self.assertIn("waiting = Waiting", text)
        self.assertNotIn("  line", text)
        self.assertEqual(state["notes"], [5, 6])
        self.assertNotIn("trello", state)

    def test_names_the_line_of_what_moved(self):
        for line, words in (
                (self.line("Done", seen="To do"), "moved it from todo"),
                (self.line("closed", seen="To sort"), "moved it from triage"),
                (self.line("Done"), "not closed yet"),
                (["Buy seeds"], "the user wrote it; no state yet"),
                (self.line("Later"), "not one of the settings"),
                (self.line("Not yet", "2030-01-07"), "wake date"),
                (self.line("Waiting", "2030-01-02"), "wake date"),
                (self.line("To do", "2030-01-06"), "has passed"),
                (self.line("To do", "Friday"), "cannot be read")):
            found = self.signals(self.line(), [], line)
            self.assertEqual(len(found), 1, words)
            self.assertTrue(found[0].startswith("  line 4 "), found)
            self.assertIn(words, found[0])
        self.assertEqual(self.signals(self.line("To do", "2030-01-07"), self.line("Closed", "2029-01-01")), [])

    def test_the_day_is_the_users(self):
        late = datetime(2030, 1, 6, 23, 30, tzinfo=timezone.utc)
        for zone, found in (("Europe/Paris", True), ("Europe/London", False)):
            data = tracked(self.line("Not yet", "2030-01-07"))
            data["settings"] = [[k, zone if k == "timezone" else v] for k, v in data["settings"]]
            self.assertEqual("wake date" in report(data, late)[0], found)

    def test_refuses_what_it_cannot_trust(self):
        names = {f"actions__{state}": name for state, name in STATES.items()}
        both = settings(tabs__actions="Actions", **names)
        none = settings(tabs__boards=None)
        twice = settings(tabs__boards=None, tabs__actions="Actions", **{**names, "actions__done": "To do"})
        short = settings(tabs__boards=None, tabs__actions="Actions", **{**names, "actions__closed": None})
        for changes, reason in (({"settings": both}, "one place only"), ({"settings": none}, "nothing says where"),
                                ({"settings": twice}, "same name"), ({"settings": short}, "actions.closed is missing"),
                                ({"actions": None}, "was not read"), ({"book_tabs": None}, "sheetId"),
                                ({"actions": [self.line(), self.line()]}, "header line")):
            with self.assertRaises(Refusal) as caught:
                report(tracked(**changes), NOW)
            self.assertIn(reason, str(caught.exception))


class Review(unittest.TestCase):
    """NOW is Monday 7 January 2030, so the last Friday is the 4th."""

    def review(self, *lines, reviews=(["2029-12-28", "3", "0"],), now=NOW, asked=False, **changes):
        names = {f"actions__{state}": name for state, name in {**STATES, "someday": "Someday"}.items()}
        values = {"mode": "live", "tabs__boards": None, "tabs__actions": "Actions", "tabs__reviews": "Reviews", **names}
        data = tracked(*lines, settings=settings(**{**values, **changes}), review=asked,
                       reviews=[["Date", "Shown", "Left"], *reviews])
        text = report(data, now)[0].splitlines()
        start = next((i for i, line in enumerate(text) if line.startswith("review")), len(text))
        return [line for line in text[start:] if line.startswith(("review", "  "))]

    def line(self, name, state="To do", date="", created="2029-06-01", moved="2029-12-01"):
        return [name, state, date, "", "", "", "", created, state, moved]

    def test_a_file_made_before_says_how_to_set_it_up(self):
        self.assertEqual(self.review(tabs__reviews=None), ["review      not set up: see the skill review"])

    def test_a_dry_run_has_no_review(self):
        self.assertEqual(self.review(mode="dry-run"), [])
        self.assertEqual(self.review(mode="dry-run", reviews=(), asked=True), [])

    def test_the_count_starts_with_an_empty_line(self):
        self.assertIn("not started", self.review(reviews=())[0])
        self.assertEqual(self.review(reviews=(["2030-01-07", "", ""],)), [])
        friday = datetime(2030, 1, 11, 7, tzinfo=timezone.utc)
        self.assertIn("due since 2030-01-11", self.review(reviews=(["2030-01-10", "", ""],), now=friday)[0])

    def test_it_stays_due_until_it_is_made(self):
        for reviews, found in (((["2029-12-14", "3", "0"],), True), ((["2029-12-31", "3", "0"],), True),
                               ((["2030-01-02", "3", "0"],), False), ((["2030-01-04", "3", "0"],), False)):
            self.assertEqual(bool(self.review(reviews=reviews)), found, reviews)
        self.assertIn("due since 2030-01-07", self.review(review__day="monday")[0])

    def test_the_user_can_ask_any_day(self):
        text = self.review(reviews=(["2030-01-04", "3", "0"],), asked=True)
        self.assertIn("asked by the user", text[0])
        self.assertFalse([line for line in text if "month" in line])

    def test_shows_what_sleeps_the_oldest_first(self):
        text = self.review(
            self.line("recent", moved="2029-12-25"), self.line("asleep", moved="2029-12-24"),
            self.line("older", "Waiting", moved=""), self.line("dated", date="2030-02-01"),
            self.line("late", date="2029-12-30"), self.line("done", "Done"), self.line("closed", "Closed"),
            self.line("lost", created="", moved=""), self.line("odd", "Later"),
            reviews=(["2029-12-28", "3", "0"], ["2030-01-01", "", ""]))
        names = [line.split("'")[1] for line in text if line.startswith("  line")]
        self.assertEqual(names, ["lost", "older", "late", "asleep"])
        self.assertIn("  actions   7 open, 0 for someday", text)

    def test_the_first_of_the_month_looks_further(self):
        lines = (self.line("passport", date="2030-05-03"), self.line("piano", "Someday", moved="2029-11-01"),
                 self.line("photos", "Someday", moved="2029-06-01"), self.line("near", date="2030-03-01"))
        text = "\n".join(self.review(*lines))
        for words in ("'passport': far date", "'piano': someday", "'photos': someday, kept since", "2 open, 2 for"):
            self.assertIn(words, text)
        self.assertNotIn("near", text)
        later = "\n".join(self.review(*lines, reviews=(["2030-01-04", "3", "0"],), asked=True))
        self.assertNotIn("passport", later)
        self.assertNotIn("piano", later)

    def test_refuses_a_tab_it_cannot_trust(self):
        for reviews, reason in (((["2030-02-01", "1", "0"],), "in the future"), ((["Friday"],), "is not a date")):
            with self.assertRaises(Refusal) as caught:
                self.review(reviews=reviews)
            self.assertIn(reason, str(caught.exception))
        for rows, reason in ((None, "was not read"), ([["2030-01-04", "1", "0"]], "header line")):
            with self.assertRaises(Refusal) as caught:
                report(opening(settings=settings(tabs__reviews="Reviews"), reviews=rows), NOW)
            self.assertIn(reason, str(caught.exception))

    def test_with_trello_it_gives_the_dates_and_names_the_column(self):
        data = opening(settings=settings(mode="live", tabs__reviews="Reviews"), boards=boards(someday="Someday"),
                       board_ids={"https://trello.com/b/EXAMPLE2": "B2"}, reviews=[["Date"], ["2029-12-28", "1", "0"]])
        text, state = report(data, NOW)
        self.assertIn("without a trace since 2029-12-24", text)
        self.assertIn("someday = Someday", text)
        self.assertEqual(state["someday"], {"B2": "Someday"})


class Themes(unittest.TestCase):
    HEAD = ["Theme", "Subject", "State", "Label", "Folder"]
    IDS = {"https://trello.com/b/EXAMPLE2": "ari:board/1"}

    def open(self, *rows, **changes):
        data = {"settings": settings(tabs__themes="Themes"), "themes": [self.HEAD, *rows], "board_ids": self.IDS,
                "book_tabs": [{"title": "Settings"}, {"title": "Themes", "sheetId": 7}]}
        return report(opening(**{**data, **changes}), NOW)

    def test_says_what_to_do_without_a_theme(self):
        self.assertIn("themes      not set up", report(opening(), NOW)[0])
        self.assertIn("none yet: propose a list", self.open()[0])

    def test_prints_the_themes_and_tells_the_guard_the_boards(self):
        text, state = self.open(["Home", "", "open", "House"], ["Home", "Works", "open"], ["Pets", "", "refused"])
        for part in ("Home: open, label House", "Home > Works: open", "Pets: refused"):
            self.assertIn(part, text)
        self.assertNotIn("WARNING", text)
        self.assertEqual((state["boards"], state["themes_tab"]), (["ari:board/1"], 7))

    def test_a_tab_without_its_identifier_is_not_written_in_a_dry_run(self):
        text, state = self.open(book_tabs=None)
        self.assertIn("a dry run cannot write in it", text)
        self.assertNotIn("themes_tab", state)
        live = settings(tabs__themes="Themes", mode="live")
        self.assertNotIn("dry run cannot write", self.open(book_tabs=None, settings=live)[0])

    def test_a_board_without_an_identifier_gets_no_label(self):
        text, state = self.open(board_ids=None)
        self.assertIn("'Garden club' was not read", text)
        self.assertEqual(state["boards"], [])

    def test_refuses_a_tab_it_cannot_trust(self):
        for changes, reason in (({"themes": None}, "'Themes' was not read"),
                                ({"themes": [self.HEAD, ["Home", "", "x"]]}, "state must be")):
            with self.assertRaises(Refusal) as caught:
                self.open(**changes)
            self.assertIn(reason, str(caught.exception))


class Script(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name) / ".claude" / "mademoisellejeanne" / "s1.json"
        self.env = {**os.environ, "HOME": tmp.name, "CLAUDE_CODE_SESSION_ID": "s1"}

    def open(self, data):
        return subprocess.run([sys.executable, str(SKILLS / "pass" / "scripts" / "open.py")], input=json.dumps(data),
                              env=self.env, capture_output=True, text=True)

    def wake(self, state):
        self.file.parent.mkdir(parents=True, exist_ok=True)
        self.file.write_text(json.dumps(state))

    def test_refuses_without_the_guard(self):
        done = self.open(opening())
        self.assertEqual(done.returncode, 1)
        self.assertIn("the guard did not see", done.stderr)
        self.assertFalse(self.file.exists())
        del self.env["CLAUDE_CODE_SESSION_ID"]
        self.assertIn("no identifier", self.open(opening()).stderr)

    def test_tells_the_guard_the_mode(self):
        self.wake({})
        done = self.open(opening(settings=settings(mode="live")))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(json.loads(self.file.read_text())["mode"], "live")

    def test_a_refused_opening_ends_the_live_mode(self):
        self.wake({"mode": "live"})
        self.assertEqual(self.open(opening(passes=[])).returncode, 1)
        self.assertEqual(json.loads(self.file.read_text()), {})

    def test_a_refused_opening_closes_the_other_accounts(self):
        self.wake({"mode": "dry-run", "accounts": {"Gmail_0a1b2c3d": "read"}, "labels": []})
        self.assertEqual(self.open(opening(passes=[])).returncode, 1)
        self.assertEqual(json.loads(self.file.read_text()), {"mode": "dry-run"})

    def choose(self, *servers):
        return subprocess.run([sys.executable, str(SKILLS / "pass" / "scripts" / "choose.py"), *servers], env=self.env,
                              capture_output=True, text=True)

    def test_a_conversation_keeps_its_configuration(self):
        own = [f"{name}_0a1b2c3{i}" for i, name in enumerate(
            ("Gmail", "Google_Calendar", "Google_Docs", "Google_Drive", "Google_Sheets"))]
        other = [name[:-1] + "f" for name in own]
        self.assertIn("the guard did not see", self.choose(*own).stderr)
        self.wake({})
        for wrong in (own[:4], [*own[:4], own[0]], [*own[:4], "Google_Sheets"]):
            self.assertEqual(self.choose(*wrong).returncode, 1)
        for _ in range(2):
            self.assertEqual(self.choose(*own).returncode, 0)
        self.assertEqual(json.loads(self.file.read_text()), {"own": own})
        self.assertIn("already has a configuration", self.choose(*other).stderr)
        for mode in ("dry-run", "live"):
            self.assertEqual(self.open(opening(settings=settings(mode=mode))).returncode, 0)
        self.assertEqual(json.loads(self.file.read_text())["own"], own)
        # A refused opening forgets neither the account nor the spreadsheet.
        self.assertIn("another configuration", self.open(opening(book="OTHER")).stderr)
        self.assertEqual(json.loads(self.file.read_text()), {"own": own, "opened": opening()["book"]})
        self.assertEqual(self.choose(*other).returncode, 1)

    def test_the_first_configuration_cannot_be_left_either(self):
        self.wake({})
        self.assertEqual(self.open(opening()).returncode, 0)
        self.assertEqual(self.choose(*(f"{name}_0a1b2c3d" for name in "ABCDE")).returncode, 1)

    def test_a_refused_opening_lets_a_setup_go_on(self):
        self.wake({"mode": "setup", "book": "BOOK"})
        self.assertEqual(self.open(opening(boards=[])).returncode, 1)
        self.assertEqual(json.loads(self.file.read_text())["mode"], "setup")


if __name__ == "__main__":
    unittest.main()
