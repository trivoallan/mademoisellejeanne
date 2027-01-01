import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

GUARD = Path(__file__).parent.parent / "scripts" / "guard.py"
sys.path.insert(0, str(GUARD.parent))
from guard import CHANGES, READS, REFUSED, find_config, refusal  # noqa: E402

# A bare environment, plus what coverage needs to measure the subprocess.
ENV = {"PATH": "/usr/bin:/bin",
       **{k: v for k, v in os.environ.items() if k.startswith("COVERAGE_")}}


def run(tool, args=None, config='{"mode": "live"}', below=""):
    """Run the hook as Claude Code does. Returns (refused, exit code)."""
    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp) / below
        home.mkdir(parents=True, exist_ok=True)
        if config is not None:
            (home / "jeanne.json").write_text(config)
        event = json.dumps({"tool_name": tool, "tool_input": args or {}, "cwd": tmp})
        done = subprocess.run([sys.executable, str(GUARD)], input=event, text=True,
                              capture_output=True, env=ENV)
    return '"deny"' in done.stdout, done.returncode


CONNECTOR_TOOLS = """
apply_sensitive_message_label apply_sensitive_thread_label create_draft create_label delete_draft delete_label
download_gmail_attachment forward get_draft get_message get_thread label_message label_thread list_drafts
list_labels mark_message_spam mark_thread_spam reply search_threads send_message trash_message trash_thread
unlabel_message unlabel_thread unmark_message_spam unmark_thread_spam untrash_message untrash_thread update_draft
update_label update_message_labels

create_event delete_event get_event list_calendars list_events respond_to_event search_events suggest_time
update_event

copy_file create_file download_file_content get_file_metadata get_file_permissions get_shared_drive_metadata
list_file_revisions list_recent_files list_shared_drives read_file_content request_access search_files share_file
trash_file update_file

trelloReadBoard trelloReadCard trelloReadChecklist trelloReadInbox trelloReadList trelloReadMember
trelloReadPlanner trelloReadWorkspace trelloSearch trelloWriteBoard trelloWriteCard trelloWriteChecklist
trelloWriteInbox trelloWriteList trelloWritePlanner
"""


class Guard(unittest.TestCase):
    def refused(self, *a, **k):
        self.assertEqual(run(*a, **k), (True, 0), a)

    def allowed(self, *a, **k):
        self.assertEqual(run(*a, **k), (False, 0), a)

    def test_refuses_to_reach_someone(self):
        for tool in ("Gmail__send_message", "Gmail__reply", "Gmail__forward",
                     "Google_Calendar__respond_to_event", "Google_Drive__share_file",
                     "0f3a-connector-id__send_message",
                     "remote-devices__Read_and_Send_iMessages__send_imessage"):
            self.refused("mcp__" + tool)
        for action in ("add_comment", "update_comment"):
            self.refused("mcp__Trello__trelloWriteCard", {"action": action})
        self.refused("mcp__Trello__trelloWriteChecklist", {"action": "add_member"})

    def test_refuses_to_destroy(self):
        for tool in ("Gmail__trash_thread", "Gmail__delete_draft", "Gmail__mark_thread_spam",
                     "Google_Calendar__delete_event", "Google_Drive__trash_file",
                     "Gmail__apply_sensitive_thread_label"):
            self.refused("mcp__" + tool)
        for label in ("TRASH", "SPAM", "trash"):
            self.refused("mcp__Gmail__label_thread", {"threadId": "1", "labelIds": ["Label_1", label]})
        self.refused("mcp__Gmail__label_message", {"messageId": "1", "labelIds": "TRASH"})

    def test_refuses_what_it_does_not_know(self):
        for tool in ("Gmail__purge_everything", "Other__find_and_delete", "Other__get_weather",
                     "claude-in-chrome__computer", "Google_Docs__read_doc", "Trello"):
            for config in ('{"mode": "live"}', '{"mode": "dry-run"}'):
                self.refused("mcp__" + tool, config=config)
        for action in ("copy", None, ["create"]):
            self.refused("mcp__Trello__trelloWriteCard", {"action": action})
        self.refused("mcp__Trello__trelloWriteCard", {"action": "create", "memberId": "1"})
        self.refused("mcp__Gmail__create_draft", {"sendNow": True})

    def test_refuses_to_open_access(self):
        board = "mcp__Trello__trelloWriteBoard"
        self.refused(board, {"action": "update", "boardId": "1", "visibility": "PUBLIC"})
        self.refused(board, {"action": "archive", "boardId": "1"})
        self.refused("mcp__Trello__trelloWriteCard", {"action": "move", "cardId": "1", "listId": "1", "boardId": "1"})
        event = {"summary": "Dentist"}
        self.refused("mcp__Google_Calendar__create_event", {**event, "visibility": "public"})
        self.allowed("mcp__Google_Calendar__create_event", {**event, "visibility": "private"})
        self.refused("mcp__Google_Calendar__create_event", {**event, "guestPermissions": {"guestsCanModify": True}})

    def test_every_listed_tool_has_one_ruling(self):
        """The tools of the four connectors, as listed on 1 January 2027."""
        reads = refused = 0
        for tool in CONNECTOR_TOOLS.split():
            families = {key.split()[0] for key in CHANGES} if tool.startswith("trelloWrite") else set(CHANGES)
            rulings = (tool in READS) + (tool in REFUSED) + (tool in families)
            self.assertEqual(rulings, 1, tool)
            reads += refusal(f"mcp__x__{tool}", {}, True) is None
            refused += tool in REFUSED
        self.assertEqual((reads, refused), (len(READS), len([r for r in REFUSED if " " not in r])))

    def test_guests(self):
        create, update = ("mcp__Google_Calendar__create_event", "mcp__Google_Calendar__update_event")
        self.allowed(create, {"summary": "Dentist"})
        self.allowed(create, {"summary": "Dentist", "attendees": []})
        self.refused(create, {"attendees": [{"email": "a@example.com"}]})
        self.refused(create, {"attendeeEmails": ["a@example.com"]})
        self.refused(update, {"eventId": "1"})
        self.allowed(update, {"eventId": "1", "notificationLevel": "NONE"})
        self.refused(update, {"addedAttendees": [{"email": "a@example.com"}], "notificationLevel": "NONE"})

    def test_drive(self):
        create, update = "mcp__Google_Drive__create_file", "mcp__Google_Drive__update_file"
        self.allowed(create, {"title": "2030-01-07_quote.pdf", "parentId": "1"})
        self.allowed(update, {"fileId": "1", "title": "2030-01-07_quote.pdf"})
        self.refused(create, {"title": "2030-01-07_quote.pdf"})
        self.refused("mcp__Google_Drive__copy_file", {"fileId": "1"})
        self.refused(update, {"fileId": "1", "inheritedPermissionsDisabled": False})
        self.refused(update, {"fileId": "1", "writersCanShare": True})
        self.refused("mcp__Google_Drive__request_access", {"fileId": "1", "role": "reader"})
        self.allowed("mcp__Google_Drive__get_file_permissions", {"fileId": "1"}, config='{"mode": "dry-run"}')
        self.refused(create, {"title": "x", "parentId": "1"}, config='{"mode": "dry-run"}')

    def test_allows_daily_work(self):
        for tool in ("Gmail__create_draft", "Gmail__update_draft", "Gmail__search_threads",
                     "Gmail__unlabel_thread", "Gmail__label_thread"):
            self.allowed("mcp__" + tool)
        self.allowed("mcp__Gmail__unlabel_thread", {"threadId": "1", "labelIds": ["INBOX"]})
        self.allowed("mcp__Trello__trelloWriteChecklist", {"action": "create", "cardId": "1", "name": "Notes"})
        for action in ("create", "update", "move", "archive", "attach_label"):
            self.allowed("mcp__Trello__trelloWriteCard", {"action": action})
        self.allowed("mcp__Trello__trelloReadCard", {"action": "list_comments"})

    def test_dry_run_only_reads(self):
        dry = '{"mode": "dry-run"}'
        self.refused("mcp__Gmail__label_thread", config=dry)
        self.refused("mcp__Trello__trelloWriteCard", {"action": "move"}, config=dry)
        self.allowed("mcp__Gmail__get_thread", config=dry)
        self.allowed("mcp__Trello__trelloReadCard", {"action": "get"}, config=dry)

    def test_a_broken_config_counts_as_dry_run(self):
        for config in ("", "[]", "{}", '{"mode": "lvie"}'):
            self.refused("mcp__Gmail__label_thread", config=config)

    def test_scope(self):
        self.allowed("mcp__Gmail__send_message", config=None)
        self.refused("mcp__Gmail__send_message", below="my-file")
        self.allowed("mcp__hearthbot__message_thread")
        self.allowed("mcp__claude-code-remote__send_message")

    def test_the_example_of_the_plugin_is_not_a_personal_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            plugin = Path(tmp)
            for folder in (".claude-plugin", "examples", "my-file"):
                (plugin / folder).mkdir()
            (plugin / ".claude-plugin" / "plugin.json").write_text("{}")
            example = plugin / "examples" / "jeanne.json"
            example.write_text('{"mode": "dry-run"}')
            self.assertIsNone(find_config([plugin]))
            self.assertIsNone(find_config([plugin / "examples"]))
            # A real file is still found, next to the example or in its place.
            real = plugin / "my-file" / "jeanne.json"
            real.write_text('{"mode": "dry-run"}')
            self.assertEqual(find_config([plugin]), real)
            real.unlink()
            (plugin / ".claude-plugin" / "plugin.json").unlink()
            self.assertEqual(find_config([plugin]), example)

    def test_a_real_file_in_dry_run_still_blocks(self):
        for below in ("", "my-file", "examples"):
            self.refused("mcp__Google_Drive__create_file", config='{"mode": "dry-run"}', below=below)

    def test_an_internal_error_blocks(self):
        done = subprocess.run([sys.executable, str(GUARD)], input="not json", text=True, capture_output=True)
        self.assertEqual(done.returncode, 2)


if __name__ == "__main__":
    unittest.main()
