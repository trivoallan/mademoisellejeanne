import json
import re
import subprocess
import sys
import unittest
from datetime import datetime, timezone

from helpers import OWNER, ROOT, SKILLS, STATES, boards, monthly, opening, settings, tracked
from open import RULES, UNSAFE, Refusal, closure_advice, report, window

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
        text = report(opening(), NOW)
        for part in ("DRY RUN", "since 2026-01-02T06:00:00Z", "Close garden cards", "Garden club", "after:2026/01/01",
                     "folders/DOCUMENTS", "todo = To do"):
            self.assertIn(part, text)
        self.assertNotIn("WARNING", text)
        self.assertNotIn("open tools", text)

    def test_announces_the_first_live_pass_only(self):
        live, start, later = settings(mode="live"), ["2029-12-01T06:00:00Z"], ["2030-01-04T06:00:00Z"]
        # With one line in the tab, the agent may give it once, or as the first and the last.
        for passes in ([["Date"], start], [["Date"], start, start]):
            self.assertIn("first live  announce", report(opening(settings=live, passes=passes), NOW))
            text = report(opening(settings=live, passes=passes, scheduled=True), NOW)
            self.assertIn("first live  nobody is here: do not wait", text)
            self.assertNotIn("first live", report(opening(passes=passes), NOW))
        self.assertNotIn("first live", report(opening(settings=live, passes=[["Date"], start, later]), NOW))
        blocked = opening(settings=live, scheduled=True, tools=["mcp__Gmail__search_threads", "mcp__Gmail__reply"])
        self.assertNotIn("first live", report(blocked, NOW))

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
        self.assertIn("'x'", report(opening(settings=[*settings(), ["x", "y"]]), NOW))


class Monthly(unittest.TestCase):
    RENT = ["Rent", "notice", "monthly", "monthly", "500", "lease", "Charges!F5", "Rent"]
    TAX = ["Tax", "", "9", "unknown"]
    FILE = "https://docs.google.com/spreadsheets/d/BUDGET/edit"

    def text(self, *flows, now=NOW, **changes):
        return report(monthly(*flows, **changes), now)

    def errors(self, **changes):
        with self.assertRaises(Refusal) as caught:
            report(monthly(self.RENT, **changes), NOW)
        return str(caught.exception)

    def test_an_ordinary_pass_says_nothing(self):
        text = self.text(self.TAX, months=[["2029-12", "2030-01-02"]])
        self.assertNotIn("month  ", text)
        self.assertNotIn("Tax", text)
        self.assertIn("not set up", report(opening(), NOW))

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

    def test_names_the_budget_and_the_plans(self):
        text = report(self.budget(), NOW)
        self.assertIn(self.FILE, text)
        self.assertIn("ynab        Home", text)
        self.assertNotIn("WARNING", text)
        self.assertIn("YNAB was not read", report(self.budget(plans=None), NOW))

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
    OWN = [f"{name}_0a1b2c4{i}" for i, name in enumerate(
        ("Gmail", "Google_Calendar", "Google_Docs", "Google_Drive", "Google_Sheets"))]

    def open(self, *rows, **changes):
        return report(opening(**{"settings": settings(tabs__accounts="Accounts"), "accounts": [self.HEAD, *rows],
                                 **changes}), NOW)

    def test_one_account_changes_nothing(self):
        self.assertEqual(self.open(), report(opening(), NOW))

    def test_names_the_tools_of_each_account(self):
        drive = {"server": "Google_Drive_0a1b2c3e", "account": "club"}
        work, old = ({"server": f"Gmail_0000000{i}", "account": name} for i, name in enumerate(("Work", "Old")))
        text = self.open([*self.CLUB, self.FOLDER + "CLUB"], ["Work", "read", "2030-01-02"], ["Old", "ignore"],
                         connections=[self.GMAIL, drive, work, old])
        for part in ("account     Club: sort, only `after:2030/01/01`, folder " + self.FOLDER + "CLUB",
                     "Gmail_0a1b2c3d: Club, sort", "Google_Drive_0a1b2c3e: club, sort", "Gmail_00000000: Work, read",
                     "account     Old: ignore"):
            self.assertIn(part, text)
        self.assertNotIn("WARNING", text)
        self.assertNotIn("Gmail_00000001", text)

    def test_an_account_nobody_chose_stays_closed(self):
        for changes in ({}, {"settings": settings()}):
            text = self.open(connections=[self.GMAIL, {**self.GMAIL, "server": "Google_Drive_0a1b2c3e"}], **changes)
            self.assertEqual(text.count("connected, not chosen"), 1)
            self.assertNotIn("  tools", text)

    def test_an_account_that_does_not_answer_does_not_stop_the_pass(self):
        self.assertIn("'Club' has no Gmail tools here", self.open(self.CLUB, ["Old", "ignore"]))
        drive = [{**self.GMAIL, "server": "Google_Drive_0a1b2c3e"}]
        self.assertIn("'Club' has no Gmail tools here", self.open(self.CLUB, connections=drive))
        self.assertNotIn("'Old'", self.open(self.CLUB, ["Old", "ignore"]))

    def test_an_account_belongs_to_one_configuration(self):
        self.assertNotIn("Club", self.open(connections=[self.GMAIL], configured=["club"]))
        with self.assertRaisesRegex(Refusal, "holds another configuration"):
            self.open(self.CLUB, connections=[self.GMAIL], configured=["Club"])

    def test_a_chosen_configuration_can_follow_the_main_account(self):
        plain = opening(settings=settings(tabs__accounts="Accounts"), accounts=[self.HEAD, self.CLUB], own=self.OWN,
                        connections=[{"server": "Gmail", "account": "Club"}])
        text = report(plain, NOW)
        self.assertIn("tools     Gmail: Club, sort", text)
        self.assertNotIn("no Gmail tools", text)
        with self.assertRaisesRegex(Refusal, "belongs to this configuration"):
            report({**plain, "connections": [{**self.GMAIL, "server": self.OWN[0]}]}, NOW)

    def test_refuses_an_incomplete_account_for_the_configuration(self):
        for own in (self.OWN[:4], [*self.OWN[:4], self.OWN[0]], [*self.OWN[:4], "Google_Sheets"]):
            with self.assertRaisesRegex(Refusal, "own: "):
                report(opening(own=own), NOW)

    def test_refuses_a_tab_it_cannot_trust(self):
        for rows, changes, reason in (((), {"accounts": None}, "'Accounts' was not read"),
                                      ((["Club", "sort"],), {}, "since is empty"),
                                      ((["Club", "read", "2030-01-08"],), {}, "in the future"),
                                      ((self.CLUB,), {"connections": [{**self.GMAIL, "server": "Gmail_2"}]}, "leave the main one out"),
                                      ((self.CLUB,), {"connections": [self.GMAIL, {**self.GMAIL, "server": "Gmail_ffffffff"}]},
                                       "both called"),
                                      (([*self.CLUB, self.FOLDER + "RULES"],), {}, "private folder"),
                                      (([*self.CLUB, self.FOLDER + "DOCUMENTS"],), {}, "already")):
            with self.assertRaises(Refusal) as caught:
                self.open(*rows, **changes)
            self.assertIn(reason, str(caught.exception))


class People(unittest.TestCase):
    HEAD = ["Name", "Role", "Addresses"]

    def open(self, *rows, **changes):
        data = {"settings": settings(tabs__people="People"), "people": [self.HEAD, *rows],
                "book_tabs": [{"title": "People", "sheetId": 9}], **changes}
        return report(opening(**data), NOW)

    def test_a_file_made_before_says_how_to_set_it_up(self):
        self.assertIn("people      not set up", report(opening(), NOW))

    def test_prints_who_the_subjects_involve(self):
        text = self.open(["Canal", "building manager", "desk@canal.example"], ["Town hall", "", "", "", "", "2030-01-01"])
        self.assertIn("people      tab 'People', sheetId 9: 2 listed", text)
        self.assertIn("  person    Canal, building manager, desk@canal.example\n", text)
        self.assertIn("  person    Town hall: the user keeps this line", text)
        self.assertNotIn("WARNING", text)

    def test_a_doubt_warns_and_does_not_stop(self):
        text = self.open(["Canal"], ["canal"], book_tabs=None)
        self.assertIn("is on two lines", text)
        self.assertIn("do not write in it", text)

    def test_refuses_a_tab_that_was_not_read(self):
        with self.assertRaises(Refusal) as caught:
            self.open(people=None)
        self.assertIn("'People' was not read", str(caught.exception))


class Actions(unittest.TestCase):
    def line(self, state="To do", date="", seen=None):
        return ["Call the plumber", state, date, "", "", "", "", "", state if seen is None else seen]

    def signals(self, *lines):
        return [text for text in report(tracked(*lines), NOW).splitlines() if text.startswith("  line")]

    def test_a_quiet_list_says_nothing(self):
        text = report(tracked(self.line(), self.line("Waiting", "2030-01-08"), self.line("Closed", "x")), NOW)
        self.assertIn("2 to follow, 1 closed", text)
        self.assertIn("waiting = Waiting", text)
        self.assertNotIn("  line", text)
        self.assertIn("sheetId 5", text)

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
            self.assertEqual("wake date" in report(data, late), found)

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
        text = report(data, now).splitlines()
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
                       reviews=[["Date"], ["2029-12-28", "1", "0"]])
        text = report(data, NOW)
        self.assertIn("without a trace since 2029-12-24", text)
        self.assertIn("someday = Someday", text)


class Themes(unittest.TestCase):
    HEAD = ["Theme", "Subject", "State", "Label", "Folder"]

    def open(self, *rows, **changes):
        data = {"settings": settings(tabs__themes="Themes"), "themes": [self.HEAD, *rows],
                "book_tabs": [{"title": "Settings"}, {"title": "Themes", "sheetId": 7}]}
        return report(opening(**{**data, **changes}), NOW)

    def test_says_what_to_do_without_a_theme(self):
        self.assertIn("themes      not set up", report(opening(), NOW))
        self.assertIn("none yet: propose a list", self.open())

    def test_prints_the_themes(self):
        text = self.open(["Home", "", "open", "House"], ["Home", "Works", "open"], ["Pets", "", "refused"])
        for part in ("Home: open, label House", "Home > Works: open", "Pets: refused", "sheetId 7"):
            self.assertIn(part, text)
        self.assertNotIn("WARNING", text)

    def test_a_tab_without_its_identifier_is_not_written(self):
        self.assertIn("do not write in it", self.open(book_tabs=None))

    def test_refuses_a_tab_it_cannot_trust(self):
        for changes, reason in (({"themes": None}, "'Themes' was not read"),
                                ({"themes": [self.HEAD, ["Home", "", "x"]]}, "state must be")):
            with self.assertRaises(Refusal) as caught:
                self.open(**changes)
            self.assertIn(reason, str(caught.exception))


class Tools(unittest.TestCase):
    OPEN = ["mcp__Gmail__search_threads", "mcp__Gmail__send_message", "mcp__Gmail__label_thread", "mcp__Drive__share_file"]

    def mode(self, mode, scheduled, tools):
        return report(opening(settings=settings(mode=mode), scheduled=scheduled, tools=tools), NOW)

    def test_names_what_is_left_open_and_goes_on(self):
        self.assertEqual(self.mode("agir", True, self.OPEN), self.mode("live", True, self.OPEN))
        self.assertEqual(self.mode("observer", False, self.OPEN), self.mode("dry-run", False, self.OPEN))
        text = self.mode("live", False, self.OPEN)
        self.assertIn("mode        live\n", text)
        self.assertIn("open tools  Gmail: send_message (sends)\n", text)
        self.assertIn("open tools  Drive: share_file (shares)\n", text)
        self.assertNotIn("label_thread", text)

    def test_a_dry_run_asks_for_no_blocking(self):
        for scheduled in (False, True):
            self.assertNotIn("open tools", self.mode("dry-run", scheduled, self.OPEN))

    def test_a_scheduled_pass_only_reads_when_a_tool_is_open(self):
        self.assertIn("DRY RUN for this pass", self.mode("live", True, self.OPEN))
        self.assertIn("mode        live\n", self.mode("live", True, self.OPEN[:1]))
        self.assertIn("DRY RUN: change", self.mode("dry-run", True, self.OPEN))
        data = opening(settings=settings(mode="live", tabs__reviews="Reviews"), reviews=[["Date"]], scheduled=True)
        self.assertIn("review      not started", report(data, NOW))
        self.assertNotIn("review  ", report({**data, "tools": self.OPEN}, NOW))

    def test_the_lists_the_user_reads_name_the_same_tools(self):
        for page in (SKILLS / "guardrails" / "SKILL.md", ROOT / "docs" / "reference" / "modes-et-garde-fou.md"):
            rows = [line for line in page.read_text(encoding="utf-8").splitlines() if re.match(r"\| (Gmail|Google)", line)]
            self.assertEqual(set(re.findall(r"`(\w+)`", "\n".join(rows))), set(UNSAFE), page)

    def test_refuses_to_guess(self):
        for changes, reason in (({"tools": None}, "were not listed"), ({"tools": self.OPEN[3:]}, "were not listed"),
                                ({"scheduled": None}, "scheduled is missing")):
            with self.assertRaisesRegex(Refusal, reason):
                report(opening(**changes), NOW)

    def test_antigravity_gives_commands_instead_of_tools(self):
        def pass_(mode="live", scheduled=False, **commands):
            return report(opening(settings=settings(mode=mode), tools=None, scheduled=scheduled,
                                  commands={**dict.fromkeys(RULES, "refused"), **commands}), NOW)
        self.assertNotIn("open tools", pass_())
        self.assertIn("open tools  gdocs: this rule is missing: regex:gdocs mutate (share|delete-doc)\n", pass_(gdocs="open"))
        self.assertIn("open tools  gdocs", pass_("dry-run", gdocs="open"))
        self.assertIn("mode        live\n", pass_(gdocs="open"))
        self.assertIn("DRY RUN for this pass", pass_(scheduled=True, gdocs="open"))
        for commands in ({"gmail": "not found"}, {"gmial": "refused"}):
            with self.assertRaisesRegex(Refusal, "commands must say"):
                pass_(**commands)

    def test_the_rules_the_user_pastes_are_the_ones_it_checks(self):
        for page in (SKILLS / "guardrails" / "references" / "antigravity.md", ROOT / "docs" / "reference" / "modes-et-garde-fou.md"):
            self.assertEqual(re.findall(r"^regex:.*$", page.read_text(encoding="utf-8"), re.M), list(RULES.values()), page)


class Script(unittest.TestCase):
    def open(self, data):
        return subprocess.run([sys.executable, str(SKILLS / "pass" / "scripts" / "open.py")], input=json.dumps(data),
                              capture_output=True, text=True)

    def test_prints_the_opening_or_says_why_not(self):
        done = self.open(opening(settings=settings(mode="live")))
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertIn("mode        live", done.stdout)
        done = self.open(opening(passes=[]))
        self.assertEqual((done.returncode, done.stdout), (1, ""))
        self.assertIn("STOP: ", done.stderr)


if __name__ == "__main__":
    unittest.main()
