import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

from helpers import PLUGIN, SKILLS, opening, settings
from guard import RULES, TOOLS, refusal
from open import report
from session import Session, guarded
from settings import MODES

GUARD = PLUGIN / "scripts" / "guard.py"
NOW = datetime(2030, 1, 7, 7, 0, tzinfo=timezone.utc)
SID = "a-session"
# A bare environment, plus what coverage needs to measure the subprocess.
ENV = {"PATH": "/usr/bin:/bin", **{k: v for k, v in os.environ.items() if k.startswith("COVERAGE_")}}
ACTS = {"acts": True, "book": "BOOK", "themes": 7, "folders": ["PRIVATE", "REPORTS"], "servers": ["0a1b-uuid"]}
OBSERVES = {**ACTS, "acts": False}


def write(*requests, book="BOOK"):
    return {"spreadsheetId": book, "requests": list(requests)}


def cell(value, sheet=7, **edit):
    return {"updateCells": {"start": {"sheetId": sheet, "rowIndex": 1, "columnIndex": 1}, "fields": "userEnteredValue",
                            "rows": [{"values": [{"userEnteredValue": value}]}], **edit}}


def line(text, sheet=7):
    return {"appendCells": {"sheetId": sheet, "fields": "userEnteredValue",
                            "rows": [{"values": [{"userEnteredValue": {"stringValue": text}}]}]}}


class Home(unittest.TestCase):
    """A home folder of its own, for the marks of the session."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = folder.name
        patch = mock.patch.dict(os.environ, {"HOME": self.home, "CLAUDE_CODE_SESSION_ID": SID})
        patch.start()
        self.addCleanup(patch.stop)
        self.session = Session(SID)

    def state(self, allowed, *skills):
        self.session.mark("judged")
        for skill in skills:
            self.session.mark(skill)
        self.session.allow(allowed)

    def refused(self, tool, args=None):
        return refusal(tool if tool.startswith("mcp__") else f"mcp__Gmail__{tool}", args or {}, self.session)


class Refusals(Home):
    def test_what_is_forbidden_is_refused_in_every_mode(self):
        for allowed in (ACTS, OBSERVES, None):
            self.state(allowed, "setup", "declutter")
            for name in [name for name, rule in TOOLS.items() if "refused" in rule]:
                tool, _, action = name.partition(" ")
                self.assertTrue(self.refused(tool, {"action": action}), name)

    def test_what_the_skills_do_is_allowed_when_it_acts(self):
        self.state(ACTS)
        for tool, args in (
                ("create_draft", {"to": ["sam@example.com"], "body": "x"}), ("label_thread", {"labelIds": ["Label_1"]}),
                ("unlabel_thread", {"labelIds": ["INBOX"]}), ("create_event", {"summary": "x", "visibility": "private"}),
                ("update_event", {"eventId": "x", "notificationLevel": "NONE"}), ("create_file", {"parentId": "DOCS"}),
                ("update_file", {"title": "x"}), ("trelloWriteCard", {"action": "archive"}),
                ("trelloWriteCard", {"action": "move", "listId": "x"}), ("trelloWriteList", {"action": "create", "boardId": "x"}),
                ("trelloWriteBoard", {"action": "create_label", "name": "x"}),
                ("update_doc", {"requests": [{"insertText": {"text": "agir"}}]}),
                ("update_spreadsheet", write(line("x", 0), cell({"stringValue": ""}, 3), {"addSheet": {}}, cell({"stringValue": "observer"}))),
                ("update_spreadsheet", write(cell({"numberValue": 84.5}), book="BUDGET"))):
            self.assertIsNone(self.refused(tool, args), (tool, args))

    def test_an_argument_can_send_share_or_delete(self):
        self.state(ACTS)
        for tool, args, word in (
                ("label_thread", {"labelIds": ["Label_1", "trash"]}, "destroys"), ("label_message", {"labelIds": "SPAM"}, "destroys"),
                ("create_event", {"attendees": [{"email": "sam@example.com"}]}, "attendees"),
                ("create_event", {"visibility": "public"}, "who can read"), ("update_event", {"eventId": "x"}, "NONE"),
                ("update_event", {"notificationLevel": "ALL"}, "NONE"),
                ("create_file", {"inheritedPermissionsDisabled": False}, "who can read"),
                ("trelloWriteBoard", {"action": "create", "visibility": "PUBLIC"}, "who can read"),
                ("trelloWriteCard", {"action": "move", "boardId": "x"}, "boardId"),
                ("trelloWriteCard", {"action": "delete"}, "delete")):
            self.assertIn(word, self.refused(tool, args) or "", (tool, args))

    def test_nothing_is_emptied_in_a_file(self):
        self.state(ACTS)
        bad = [{"deleteSheet": {"sheetId": 1}}, {"findReplace": {}}, cell({"formulaValue": "=1"}), cell({}), cell(None),
               cell({"stringValue": "x"}, fields="*"), cell({"stringValue": "x"}, rows=[]), cell({"stringValue": "x"}, range={}),
               cell({"stringValue": "x"}, rows=[{}]), {"updateCells": {"range": {}, "fields": "*"}}, {"updateCells": []},
               cell({"stringValue": "x"}, start=None), cell({"stringValue": "x"}, fields="userEnteredFormat")]
        for request in bad:
            self.assertTrue(self.refused("update_spreadsheet", write(request)), request)
        for args in ({}, {"requests": "x"}, {"requests": ["x"]}):
            self.assertIn("cannot be read", self.refused("update_spreadsheet", args))
        self.assertTrue(self.refused("update_doc", {"requests": [{"deleteContentRange": {}}]}))

    def test_only_the_user_lets_it_act(self):
        self.assertEqual(set(RULES["never_written"]), {word for word, mode in MODES.items() if mode == "live"})
        for allowed in (ACTS, OBSERVES, None):
            self.state(allowed, "setup")
            for word in ("agir", " Live "):
                self.assertIn("only the user", self.refused("update_spreadsheet", write(cell({"stringValue": word}))))
                self.assertIn("only the user", self.refused("update_spreadsheet", write(line(word))))


class Observing(Home):
    def test_nothing_changes(self):
        for allowed in (OBSERVES, None):
            self.state(allowed)
            for name in TOOLS:
                tool, _, action = name.partition(" ")
                self.assertTrue(self.refused(tool, {"action": action}), name)
            for tool in ("search_threads", "get_file_permissions", "read_doc", "suggest_time", "list_plans"):
                self.assertIsNone(self.refused(tool), tool)
            for tool in ("trelloReadCard", "trelloSearch"):
                self.assertIsNone(self.refused(f"mcp__Trello__{tool}"), tool)

    def test_it_writes_its_report_and_the_themes(self):
        self.state(OBSERVES)
        self.assertIsNone(self.refused("create_file", {"parentId": "REPORTS"}))
        self.assertTrue(self.refused("create_file", {"parentId": "DOCS"}))
        self.assertIsNone(self.refused("update_spreadsheet", write(line("Home"), cell({"stringValue": "yes"}))))
        for args in (write(line("Home"), line("x", 3)), write(cell({"stringValue": "x"}, 0)), write({"addSheet": {}}), write(),
                     write(line("Home"), book="OTHER"), write({"appendCells": {"sheetId": 7, "rows": [], "tableId": "x"}})):
            self.assertTrue(self.refused("update_spreadsheet", args), args)
        self.state({**OBSERVES, "themes": None})
        self.assertTrue(self.refused("update_spreadsheet", write(line("Home"))))

    def test_a_setup_creates_until_a_pass_opens(self):
        created = (("create_file", {"parentId": "root"}), ("update_spreadsheet", write(cell({"stringValue": "observer"}, 0))),
                   ("trelloWriteBoard", {"action": "create", "visibility": "PRIVATE"}), ("trelloWriteList", {"action": "create", "boardId": "x"}))
        for allowed, skills, expected in ((None, ["setup"], True), (None, ["pass"], False), (OBSERVES, ["setup"], False)):
            with self.subTest(skills, allowed=allowed):
                (self.session.folder / "setup").unlink(missing_ok=True)
                self.state(allowed, *skills)
                for tool, args in created:
                    self.assertEqual(self.refused(tool, args) is None, expected, tool)
                self.assertTrue(self.refused("create_draft"))

    def test_a_clear_out_adds_its_labels_only(self):
        for allowed in (OBSERVES, None):
            self.state(allowed, "declutter")
            self.assertIsNone(self.refused("create_label", {"displayName": "Grand tri/Gardé"}))
            self.assertIsNone(self.refused("label_thread", {"labelIds": ["INBOX"]}))
            self.assertTrue(self.refused("label_thread", {"labelIds": ["TRASH"]}))
            self.assertTrue(self.refused("unlabel_thread", {"labelIds": ["INBOX"]}))


class Unknown(Home):
    def test_a_tool_it_does_not_know(self):
        new, app = ("mcp__Gmail__snooze_thread", "mcp__claude_ai_Gmail__snooze_thread", "mcp__Google_Drive_0a1b2c3d__star_file"), \
            "mcp__ccd_turn__update_plan"
        self.state(ACTS)
        for tool in (*new, app, "mcp__0a1b-uuid__snooze_thread", "mcp__slack__slack_read_channel"):
            self.assertIsNone(self.refused(tool), tool)
        for tool in ("mcp__slack__slack_send_message", "mcp__Gmail__sendDraft", "mcp__Outlook__delete_mail"):
            self.assertIn("its name says", self.refused(tool), tool)
        self.state(OBSERVES)
        for tool in (*new, "mcp__0a1b-uuid__snooze_thread", "mcp__Gmail__create_list"):
            self.assertTrue(self.refused(tool), tool)
        for tool in (app, "mcp__hearthbot__reply", "mcp__charts__draw", "mcp__Gmail__list_filters"):
            self.assertIsNone(self.refused(tool), tool)


class Hook(Home):
    def hook(self, tool=None, event="PreToolUse", session=SID, **given):
        given = {"session_id": session, "hook_event_name": event, "tool_name": tool, **given}
        done = subprocess.run([sys.executable, str(GUARD)], input=json.dumps(given), text=True, capture_output=True,
                              env={**ENV, "HOME": self.home})
        self.assertEqual(done.returncode, 0, done.stderr)
        return '"deny"' in done.stdout

    def test_it_starts_with_a_skill_of_the_plugin(self):
        send = "mcp__Gmail__send_message"
        self.assertFalse(self.hook(send))
        self.assertFalse(self.hook("Skill", tool_input={"skill": "other:pass"}))
        self.assertFalse(self.hook(send))
        self.assertFalse(Path(self.home, ".claude").exists())
        self.assertFalse(self.hook("Skill", tool_input={"skill": "mademoisellejeanne:pass"}))
        self.assertTrue(self.hook(send))
        self.assertFalse(self.hook(send, session="another"))
        self.assertFalse(self.hook(event="UserPromptExpansion", session="another", command_name="mademoisellejeanne:pass"))
        self.assertTrue(self.hook(send, session="another"))

    def test_an_error_blocks_the_call(self):
        done = subprocess.run([sys.executable, str(GUARD)], input="not json", text=True, capture_output=True, env=ENV)
        self.assertEqual(done.returncode, 2)
        self.session.mark("pass")
        (self.session.folder / "pass.json").write_text("{")
        given = json.dumps({"session_id": SID, "tool_name": "mcp__Gmail__create_draft"})
        done = subprocess.run([sys.executable, str(GUARD)], input=given, text=True, capture_output=True,
                              env={**ENV, "HOME": self.home})
        self.assertEqual(done.returncode, 2)

    def test_the_command_runs_as_declared(self):
        events = json.loads((PLUGIN / "hooks" / "hooks.json").read_text(encoding="utf-8"))["hooks"]
        commands = {hook["command"] for groups in events.values() for group in groups for hook in group["hooks"]}
        for groups in events.values():
            self.assertEqual({hook["onFailure"] for group in groups for hook in group["hooks"]}, {"block"})
        [command] = commands
        for path, code in ((ENV["PATH"], 2), (self.home, 0)):  # without Python, the plugin works as if it had no hook
            done = subprocess.run(["/bin/sh", "-c", command], input="not json", text=True, capture_output=True,
                                  env={"PATH": path, "HOME": self.home, "CLAUDE_PLUGIN_ROOT": str(PLUGIN)})
            self.assertEqual(done.returncode, code, done.stderr)


class Opening(Home):
    TOOLS = ["mcp__0a1b__search_threads", "mcp__0a1b__send_message"]

    def text(self, mode="live", guard=None, **changes):
        return report(opening(settings=settings(mode=mode), tools=self.TOOLS, **changes), NOW, guard)

    def test_the_guard_replaces_the_blocking(self):
        self.assertIsNone(guarded())
        self.assertIn("DRY RUN for this pass", self.text(scheduled=True))
        self.session.mark("pass")
        self.assertIsNone(guarded())  # a hook that never judged a tool proves nothing
        self.session.mark("judged")
        text = self.text(scheduled=True, guard=guarded())
        self.assertIn("mode        live\n", text)
        self.assertIn("guard on", text)
        self.assertNotIn("open tools", text)
        self.assertIsNone(self.refused("create_draft"))
        self.assertEqual(self.session.allowed()["servers"], ["0a1b"])

    def test_it_tells_the_guard_what_a_dry_run_may_write(self):
        self.session.mark("judged")
        rows = settings(tabs__themes="Themes")
        report(opening(settings=rows, themes=[["Theme", "Subject", "State"]], book_tabs=[{"title": "Themes", "sheetId": 7}]),
               NOW, self.session)
        self.assertEqual(self.session.allowed(), {"acts": False, "book": "BOOK", "themes": 7, "folders": ["PRIVATE", "REPORTS"],
                                                  "servers": []})

    def test_an_opening_that_stops_allows_nothing(self):
        self.state(ACTS)
        script = [sys.executable, str(SKILLS / "pass" / "scripts" / "open.py")]
        done = subprocess.run(script, input="{}", text=True, capture_output=True,
                              env={**ENV, "HOME": self.home, "CLAUDE_CODE_SESSION_ID": SID})
        self.assertEqual(done.returncode, 1)
        self.assertIsNone(self.session.allowed())


class Lists(unittest.TestCase):
    def test_each_connector_change_the_skills_name_is_known(self):
        text = "\n".join(path.read_text(encoding="utf-8") for path in SKILLS.rglob("*.md"))
        named = set(re.findall(r"`((?:create|update|delete|label|unlabel|append|batch|trash|share|mark)_[a-z_]+)`", text))
        self.assertLessEqual(named - {"mark_done"}, set(TOOLS))


if __name__ == "__main__":
    unittest.main()
