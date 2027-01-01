import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

GUARD = Path(__file__).parent.parent / "scripts" / "guard.py"
sys.path.insert(0, str(GUARD.parent))
from guard import CHANGES, PLAN_READS, READS, REFUSED, refusal  # noqa: E402
from session import CONFIGURATIONS  # noqa: E402

# A bare environment, plus what coverage needs to measure the subprocess.
ENV = {"PATH": "/usr/bin:/bin",
       **{k: v for k, v in os.environ.items() if k.startswith("COVERAGE_")}}


SESSION = "a-session"
LIVE = {"mode": "live", "book": "BOOK", "docs": ["JOURNAL", "RULE"], "folders": ["PRIVATE", "REPORTS"],
        "trello": True}
DRY = {**LIVE, "mode": "dry-run"}
SETUP = {"mode": "setup", "book": "BOOK"}


def hook(home, event):
    done = subprocess.run([sys.executable, str(GUARD)], input=json.dumps({"session_id": SESSION, **event}), text=True,
                          capture_output=True, env={**ENV, "HOME": str(home)})
    return '"deny"' in done.stdout, done.returncode


def run(tool, args=None, state=LIVE):
    """Run the hook as Claude Code does. Returns (refused, exit code)."""
    with tempfile.TemporaryDirectory() as home:
        if state is not None:
            file = Path(home) / ".claude" / "mademoisellejeanne" / f"{SESSION}.json"
            file.parent.mkdir(parents=True)
            file.write_text(state if isinstance(state, str) else json.dumps(state))
        return hook(home, {"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": args or {}})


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

read_doc update_doc

append_values batch_clear_values copy_sheet_to_another_spreadsheet get_spreadsheet get_values insert_dimension
update_formulas update_spreadsheet update_values

create_category create_scheduled_transaction create_transaction get_ynab_skill get_ynab_skill_data list_accounts
list_category_details list_current_month list_months list_payee_activity list_plans list_scheduled_transactions
list_transactions search_payees update_categories update_category_group update_month_categories
update_scheduled_transaction update_transactions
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
                     "claude-in-chrome__computer", "Google_Slides__read_presentation", "Trello"):
            for state in (LIVE, DRY, SETUP):
                self.refused("mcp__" + tool, state=state)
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
        """The tools of the seven connectors, as listed on 1 January 2027."""
        reads = refused = 0
        for tool in CONNECTOR_TOOLS.split():
            families = {key.split()[0] for key in CHANGES} if tool.startswith("trelloWrite") else set(CHANGES)
            rulings = (tool in READS) + (tool in PLAN_READS) + (tool in REFUSED) + (tool in families)
            self.assertEqual(rulings, 1, tool)
            reads += refusal(f"mcp__x__{tool}", {}, DRY) is None
            refused += tool in REFUSED
        self.assertEqual((reads, refused), (len(READS), len([r for r in REFUSED if " " not in r])))

    def test_creates_a_theme_label_on_a_board_of_the_settings_only(self):
        tool, live = "mcp__Trello__trelloWriteBoard", {**LIVE, "boards": ["B1"]}
        label = {"action": "create_label", "boardId": "B1", "name": "Home", "color": "green"}
        self.allowed(tool, label, state=live)
        for state in (LIVE, {**live, "mode": "dry-run"}, {**live, "mode": "setup"}):
            self.refused(tool, label, state=state)
        for change in ({"boardId": "B2"}, {"boardId": None}, {"name": " "}, {"name": ""}, {"visibility": "PUBLIC"}):
            self.refused(tool, {**label, **change}, state=live)
        for action in ("update_label", "update", "archive", "create"):
            self.refused(tool, {**label, "action": action}, state=live)
        self.refused("mcp__Gmail__create_label", {"displayName": "Home"}, state=live)

    def test_creates_the_someday_column_of_a_board_of_the_settings_only(self):
        tool, live = "mcp__Trello__trelloWriteList", {**LIVE, "someday": {"B1": "Someday"}}
        column = {"action": "create", "boardId": "B1", "name": "Someday", "pos": 6}
        self.allowed(tool, column, state=live)
        self.allowed(tool, {**column, "name": "To do"}, state=SETUP)
        for state in (LIVE, {**live, "mode": "dry-run"}, {**live, "trello": False}):
            self.refused(tool, column, state=state)
        for change in ({"boardId": "B2"}, {"boardId": None}, {"name": "Other"}, {"name": None}, {"action": "archive"},
                       {"action": "update"}):
            self.refused(tool, {**column, **change}, state=live)

    def test_trello_is_read_only_when_the_actions_are_in_the_spreadsheet(self):
        for state in ({**LIVE, "trello": False}, {k: v for k, v in LIVE.items() if k != "trello"}):
            for action in ("create", "update", "move", "archive", "attach_label", "detach_label"):
                self.refused("mcp__Trello__trelloWriteCard", {"action": action}, state=state)
            self.refused("mcp__Trello__trelloWriteChecklist", {"action": "create", "cardId": "1"}, state=state)
            self.refused("mcp__Trello__trelloWriteBoard", {"action": "create_label", "boardId": "B1", "name": "Home"},
                         state={**state, "boards": ["B1"]})
            self.allowed("mcp__Trello__trelloReadCard", {"action": "get"}, state=state)

    def test_never_writes_in_the_notes_of_an_action(self):
        tool, live = "mcp__Google_Sheets__update_spreadsheet", {**LIVE, "notes": [5, 6]}

        def edit(column, width=1, tab=5, **start):
            cells = [{"userEnteredValue": {"stringValue": "x"}}] * width
            return {"spreadsheetId": "BOOK", "requests": [{"updateCells": {
                "start": {"sheetId": tab, "rowIndex": 3, "columnIndex": column, **start},
                "fields": "userEnteredValue", "rows": [{"values": cells}]}}]}

        for args in (edit(0, 6), edit(7, 2), edit(6, tab=4)):
            self.allowed(tool, args, state=live)
        for args in (edit(6), edit(0, 7), edit(0, 9), edit(6, tab="5"), edit(0, sheet_id=5)):
            self.refused(tool, args, state=live)
        self.allowed(tool, edit(6))
        # A new line may carry them: the move from Trello copies the user's notes.
        line = [{"userEnteredValue": {"stringValue": "x"}}] * 9
        self.allowed(tool, {"spreadsheetId": "BOOK", "requests": [{"appendCells": {
            "sheetId": 5, "fields": "userEnteredValue", "rows": [{"values": line}]}}]}, state=live)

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
        self.allowed("mcp__Google_Drive__get_file_permissions", {"fileId": "1"}, state=DRY)
        self.refused(create, {"title": "x", "parentId": "1"}, state=DRY)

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
        self.refused("mcp__Gmail__label_thread", state=DRY)
        self.refused("mcp__Trello__trelloWriteCard", {"action": "move"}, state=DRY)
        self.allowed("mcp__Gmail__get_thread", state=DRY)
        self.allowed("mcp__Trello__trelloReadCard", {"action": "get"}, state=DRY)

    def test_a_broken_state_counts_as_dry_run(self):
        for state in ("", "[]", "{}", '{"mode": "lvie"}'):
            self.refused("mcp__Gmail__label_thread", state=state)

    def test_scope(self):
        self.allowed("mcp__Gmail__send_message", state=None)
        self.refused("mcp__Gmail__send_message")
        self.allowed("mcp__hearthbot__message_thread")
        self.allowed("mcp__claude-code-remote__send_message")

    def test_wakes_up_when_a_skill_of_the_plugin_loads(self):
        send = {"hook_event_name": "PreToolUse", "tool_name": "mcp__Gmail__send_message", "tool_input": {}}
        label = {**send, "tool_name": "mcp__Gmail__label_thread"}
        read = {**send, "tool_name": "mcp__Gmail__get_thread"}

        def skill(name):
            return {"hook_event_name": "PreToolUse", "tool_name": "Skill", "tool_input": {"skill": name}}

        def typed(name):
            return {"hook_event_name": "UserPromptExpansion", "command_name": name}
        for load in (skill, typed):
            with tempfile.TemporaryDirectory() as home:
                hook(home, load("other:pass"))
                self.assertEqual(hook(home, send), (False, 0))
                self.assertEqual(hook(home, load("mademoisellejeanne:pass")), (False, 0))
                self.assertEqual([hook(home, e)[0] for e in (send, label, read)], [True, True, False])
                self.assertEqual(hook(home, {**send, "session_id": "another"}), (False, 0))
                # Another skill must not undo what the opening wrote.
                file = Path(home) / ".claude" / "mademoisellejeanne" / f"{SESSION}.json"
                file.write_text(json.dumps(LIVE))
                hook(home, load("mademoisellejeanne:mail"))
                self.assertEqual(hook(home, label), (False, 0))

    def test_a_dry_run_writes_its_report_and_nothing_else(self):
        create = "mcp__Google_Drive__create_file"
        self.allowed(create, {"title": "Report", "parentId": "REPORTS"}, state=DRY)
        self.refused(create, {"title": "Report", "parentId": "DOCUMENTS"}, state=DRY)
        self.refused(create, {"title": "Report"}, state=DRY)
        self.refused(create, {"title": "Report", "parentId": "REPORTS"}, state={})

    def test_sheets(self):
        tool = "mcp__Google_Sheets__update_spreadsheet"

        def append(value, **more):
            rows = [{"values": [{"userEnteredValue": value}]}]
            return {"spreadsheetId": "BOOK", "requests": [{"appendCells": {"sheetId": 1, "rows": rows}}], **more}
        text = append({"stringValue": "=1+1"})
        self.allowed(tool, text)
        self.allowed(tool, text, state=SETUP)
        self.refused(tool, text, state=DRY)
        self.refused(tool, append({"formulaValue": "=1+1"}))
        self.refused(tool, {**text, "spreadsheetId": "OTHER"})
        self.refused(tool, {**text, "spreadsheetId": "OTHER"}, state=SETUP)
        self.refused(tool, {"requests": text["requests"]}, state={"mode": "setup"})
        for requests in ([{"deleteDimension": {}}], [{"appendCells": {}, "deleteSheet": {}}], "[]", ["x"]):
            self.refused(tool, {"spreadsheetId": "BOOK", "requests": requests})
        for other in ("update_values", "append_values", "batch_clear_values"):
            self.refused("mcp__Google_Sheets__" + other, {"spreadsheetId": "BOOK"})
        self.allowed("mcp__Google_Sheets__get_values", state=DRY)

    def test_another_account_follows_the_choice_of_the_user(self):
        label, thread = {"threadId": "1", "labelIds": ["Label_1"]}, {"threadId": "1"}
        sort, read, other = "mcp__Gmail_0a1b2c3d__", "mcp__Gmail_0a1b2c3e__", "mcp__Gmail_0a1b2c3f__"
        known = {"accounts": {"Gmail_0a1b2c3d": "sort", "Gmail_0a1b2c3e": "read"}, "labels": ["Sort/Today"]}
        live, dry = {**LIVE, **known}, {**DRY, **known}
        for state in (live, dry):
            for account in (sort, read):
                self.allowed(account + "get_thread", thread, state=state)
            self.refused(other + "get_thread", thread, state=state)
        self.allowed(sort + "label_thread", label, state=live)
        self.refused(sort + "label_thread", label, state=dry)
        self.refused(sort + "send_message", state=live)
        for tool in ("label_thread", "create_draft", "create_label"):
            self.refused(read + tool, label if tool == "label_thread" else {}, state=live)
        self.refused("mcp__Gmail_2__label_thread", label, state={**LIVE, "accounts": {"Gmail_2": "read"}})
        # Without an open pass, no other account is read.
        for state in ({}, SETUP, LIVE, DRY):
            self.refused(sort + "get_thread", thread, state=state)
        self.allowed("mcp__Gmail__get_thread", thread, state={})
        self.allowed(sort + "create_label", {"displayName": "Sort/Today"}, state=live)
        self.refused(sort + "create_label", {"displayName": "Home"}, state=live)
        self.refused(sort + "create_label", {"displayName": "Sort/Today"}, state=dry)
        self.refused("mcp__Gmail__create_label", {"displayName": "Sort/Today"}, state=live)

    def test_only_the_list_of_configurations_is_read_in_a_closed_account(self):
        search, thread = "mcp__Google_Drive_0a1b2c3d__search_files", {"threadId": "1"}
        for state in ({}, LIVE, {"own": ["Gmail_0a1b2c3e"]}):
            self.allowed(search, CONFIGURATIONS, state=state)
            for more in ({"excludeContentSnippets": False}, {"query": "title contains 'a'"}, {"includeRichMetadata": True}):
                self.refused(search, {**CONFIGURATIONS, **more}, state=state)
            self.refused("mcp__Gmail_0a1b2c3d__get_thread", thread, state=state)

    def test_a_chosen_configuration_closes_the_other_accounts(self):
        own = {"own": ["Gmail_0a1b2c3d", "Google_Drive_0a1b2c3d"]}
        thread, label = {"threadId": "1"}, {"threadId": "1", "labelIds": ["Label_1"]}
        for state in (own, {**SETUP, **own}, {**DRY, **own}, {**LIVE, **own}):
            self.allowed("mcp__Gmail_0a1b2c3d__get_thread", thread, state=state)
            for server in ("Gmail", "Gmail_0a1b2c3e", "claude_ai_Gmail"):
                self.refused(f"mcp__{server}__get_thread", thread, state=state)
            self.refused("mcp__Google_Drive__read_file_content", {"fileId": "1"}, state=state)
            self.allowed("mcp__Trello__trelloReadBoard", {"action": "get"}, state=state)
            self.allowed("mcp__YNAB__list_plans", state=state)
        self.allowed("mcp__Gmail_0a1b2c3d__label_thread", label, state={**LIVE, **own})
        self.refused("mcp__Gmail_0a1b2c3d__label_thread", label, state={**DRY, **own})
        self.refused("mcp__Gmail_0a1b2c3d__send_message", state={**LIVE, **own})
        self.allowed("mcp__Gmail_0a1b2c3d__create_label", {"displayName": "Sort/Today"}, state={**SETUP, **own})
        # An account this configuration follows stays open, the main one included.
        self.allowed("mcp__Gmail__get_thread", thread, state={**LIVE, **own, "accounts": {"Gmail": "read"}})

    def test_a_cell_changes_only_for_a_text(self):
        tool, dry = "mcp__Google_Sheets__update_spreadsheet", {**DRY, "themes_tab": 7}
        link = "userEnteredValue,userEnteredFormat.textFormat.link"

        def edit(*cells, **more):
            return {"spreadsheetId": "BOOK", "requests": [{"updateCells": {
                "start": {"sheetId": 7}, "fields": "userEnteredValue", "rows": [{"values": list(cells)}], **more}}]}
        text = {"userEnteredValue": {"stringValue": "Home"}}
        for state in (LIVE, SETUP, dry):
            for right in (edit(text), edit(text, fields=link), edit({"userEnteredValue": {"stringValue": ""}})):
                self.allowed(tool, right, state=state)
            for wrong in (edit(text, fields="*"), edit(text, fields=None), edit(text, fields="note"), edit(text, rows=[]),
                          edit(text, rows="x"), edit(text, rows=[{}]), edit(text, rows=["x"]), edit(text, start=None),
                          edit(text, range={"sheetId": 7}), edit(), edit({}), edit(text, {}), edit("x"),
                          edit({"userEnteredValue": None}), edit({"userEnteredValue": {"numberValue": 1}}),
                          {"spreadsheetId": "BOOK", "requests": [{"updateCells": "x"}]}):
                self.refused(tool, wrong, state=state)

    def test_only_the_user_writes_live(self):
        tool = "mcp__Google_Sheets__update_spreadsheet"
        for state in (LIVE, SETUP):
            for text, ok in (("live", False), (" live\n", False), ("dry-run", True), ("live music", True)):
                rows = [{"values": [{"userEnteredValue": {"stringValue": text}}]}]
                for edit in ({"appendCells": {"sheetId": 0, "rows": rows}},
                             {"updateCells": {"start": {"sheetId": 0}, "rows": rows, "fields": "userEnteredValue"}}):
                    (self.allowed if ok else self.refused)(tool, {"spreadsheetId": "BOOK", "requests": [edit]}, state=state)

    def test_a_dry_run_writes_in_the_themes_tab_only(self):
        tool, dry = "mcp__Google_Sheets__update_spreadsheet", {**DRY, "themes_tab": 7}
        rows = [{"values": [{"userEnteredValue": {"stringValue": "Home"}}]}]
        append = {"appendCells": {"sheetId": 7, "rows": rows, "fields": "userEnteredValue"}}
        update = {"updateCells": {"start": {"sheetId": 7, "rowIndex": 1}, "rows": rows, "fields": "userEnteredValue"}}

        def call(*requests, **more):
            return {"spreadsheetId": "BOOK", "requests": list(requests), **more}
        self.allowed(tool, call(append, update), state=dry)
        for state in (DRY, {**dry, "themes_tab": None}, {**dry, "themes_tab": True}):
            self.refused(tool, call(append), state=state)
        self.refused(tool, call(append, spreadsheetId="OTHER"), state=dry)
        self.refused(tool, call(), state=dry)
        for wrong in ({"appendCells": {"sheetId": 0, "rows": rows}}, {"appendCells": {"rows": rows}},
                      {"appendCells": {"sheetId": 7, "tableId": "1", "rows": rows}}, {"appendCells": {}},
                      {"updateCells": {"start": {"rowIndex": 1}, "rows": rows}},
                      {"updateCells": {"range": {"sheetId": 7}, "rows": rows}},
                      {"updateCells": {"start": {"sheetId": 7}, "range": {"sheetId": 0}}},
                      {"updateCells": {"start": "7"}}, {"addSheet": {}}, {**append, **update},
                      {"appendCells": {"sheetId": 7, "rows": [{"values": [{"userEnteredValue": {"formulaValue": "=1"}}]}]}}):
            self.refused(tool, call(append, wrong), state=dry)

    def test_ynab_is_only_read_and_only_the_named_plans(self):
        state = {**DRY, "plans": ["HOME"]}
        self.allowed("mcp__YNAB__list_plans", state=DRY)
        for tool in PLAN_READS:
            self.allowed("mcp__YNAB__" + tool, {"plan_id": "HOME"}, state=state)
            self.refused("mcp__YNAB__" + tool, {"plan_id": "OTHER"}, state=state)
            self.refused("mcp__YNAB__" + tool, state=state)
            self.refused("mcp__YNAB__" + tool, {"plan_id": "HOME"}, state=DRY)
        self.refused("mcp__YNAB__update_month_categories", {"plan_id": "HOME"}, state={**LIVE, "plans": ["HOME"]})

    def test_budget_cells(self):
        tool = "mcp__Google_Sheets__update_spreadsheet"
        state = {**LIVE, "budget": {"file": "BUDGET", "cells": [[0, 4, 5]]}}

        def edit(value={"numberValue": 84.5}, row=4, fields="userEnteredValue", **more):
            return {"start": {"sheetId": 0, "rowIndex": row, "columnIndex": 5}, "fields": fields,
                    "rows": [{"values": [{"userEnteredValue": value}]}], **more}

        def call(*edits, kind="updateCells"):
            return {"spreadsheetId": "BUDGET", "requests": [{kind: e} for e in edits]}
        self.allowed(tool, call(edit(), edit()), state=state)
        self.refused(tool, call(edit()), state={**state, "mode": "dry-run"})
        self.refused(tool, call(edit()), state=LIVE)
        two = [{"values": [{"userEnteredValue": {"numberValue": 1}}] * 2}]
        for wrong in (edit(row=5), edit({"stringValue": "84"}), edit({"formulaValue": "=1"}), edit({"numberValue": True}),
                      edit({}), edit(fields="*"), edit(rows=two), edit(rows=[]), edit(range={})):
            self.refused(tool, call(edit(), wrong), state=state)
        self.refused(tool, call(edit(), kind="appendCells"), state=state)
        self.refused(tool, {"spreadsheetId": "BUDGET", "requests": "x"}, state=state)

    def test_the_assistant_does_not_list_the_budget_cells_itself(self):
        tool = "mcp__Google_Sheets__update_spreadsheet"
        for text, ok in (("Charges!F5", False), ("'My costs'!F5", False), ("Paid!", True)):
            rows = [{"values": [{"userEnteredValue": {"stringValue": text}}]}]
            args = {"spreadsheetId": "BOOK", "requests": [{"appendCells": {"sheetId": 1, "rows": rows}}]}
            (self.allowed if ok else self.refused)(tool, args)

    def test_docs(self):
        tool = "mcp__Google_Docs__update_doc"
        edit = {"documentId": "JOURNAL", "requests": [{"insertText": {"text": "x"}}],
                "writeControl": {"requiredRevisionId": "r"}}
        self.allowed(tool, edit)
        self.allowed(tool, {**edit, "documentId": "RULE"})
        self.refused(tool, edit, state=DRY)
        self.refused(tool, edit, state=SETUP)
        self.refused(tool, {**edit, "documentId": "OTHER"})
        self.refused(tool, {**edit, "writeControl": {}})
        for kind in ("deleteContentRange", "replaceAllText", "insertInlineImage"):
            self.refused(tool, {**edit, "requests": [{kind: {}}]})

    def test_a_setup_creates_and_changes_nothing(self):
        board, lists = "mcp__Trello__trelloWriteBoard", "mcp__Trello__trelloWriteList"
        calls = [("mcp__Gmail__create_label", {"displayName": "Sort/Today"}),
                 (board, {"action": "create", "name": "x", "workspaceId": "1"}),
                 (lists, {"action": "create", "name": "x", "boardId": "1", "pos": 1}),
                 ("mcp__Google_Drive__create_file", {"title": "x", "parentId": "root"})]
        for tool, args in calls:
            self.allowed(tool, args, state=SETUP)
        for tool, args in calls[:3]:
            for state in (LIVE, DRY):
                self.refused(tool, args, state=state)
        self.refused(board, {"action": "create", "name": "x", "visibility": "PUBLIC"}, state=SETUP)
        self.refused(board, {"action": "archive", "boardId": "1"}, state=SETUP)
        self.refused("mcp__Google_Drive__create_file", {"title": "x"}, state=SETUP)
        for tool in ("Gmail__send_message", "Gmail__label_thread", "Google_Drive__trash_file", "Google_Drive__share_file"):
            self.refused("mcp__" + tool, state=SETUP)

    def test_an_internal_error_blocks(self):
        done = subprocess.run([sys.executable, str(GUARD)], input="not json", text=True, capture_output=True)
        self.assertEqual(done.returncode, 2)

    def test_every_hook_blocks_on_failure(self):
        events = json.loads((GUARD.parent.parent / "hooks" / "hooks.json").read_text(encoding="utf-8"))["hooks"]
        for event, groups in events.items():
            for handler in (handler for group in groups for handler in group["hooks"]):
                self.assertEqual(handler.get("onFailure"), "block", event)


if __name__ == "__main__":
    unittest.main()
