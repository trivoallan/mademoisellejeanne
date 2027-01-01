"""The `gmail` command here is a stand-in that writes down what it was asked."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from helpers import SKILLS

SCRIPT = SKILLS / "declutter" / "scripts" / "inbox.py"
FAKE = f"""#!{sys.executable}
import os, sys
from pathlib import Path
here = Path(__file__).parent
words = sys.argv[1:]
with (here / "calls").open("a") as log:
    log.write(" ".join(words) + "\\n")
if words[:2] == ["readonly", "threads"]:
    print((here / ("skip.json" if "starred" in words[2] else "threads.json")).read_text())
elif words[2] in os.environ.get("REFUSED", "").split() or words[1] in os.environ.get("REFUSED", "").split():
    sys.exit("not found")
"""
A, B, C, D = ("1a23000000000001", "1a23000000000002", "1a23000000000003", "1a23000000000004")


def mail(ident, sender="Shop <News@shop.example>", subject="Sale"):
    return {"id": ident, "messages": [{"headers": [{"name": "From", "value": sender},
                                                   {"name": "Subject", "value": subject}]}]}


class Inbox(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.here = Path(tmp.name)
        (self.here / "gmail").write_text(FAKE)
        (self.here / "gmail").chmod(0o755)
        self.group = self.here / "group"

    def run_it(self, *words, threads=None, skip=(), refused="", path=None):
        if threads is not None:
            (self.here / "threads.json").write_text(threads if isinstance(threads, str) else json.dumps(threads))
        (self.here / "skip.json").write_text(json.dumps(list(skip)))
        env = {**os.environ, "PATH": path or str(self.here), "REFUSED": refused}
        done = subprocess.run([sys.executable, SCRIPT, *map(str, words)], capture_output=True, text=True, env=env)
        self.assertEqual(done.stderr, "")
        return done.returncode, done.stdout

    def calls(self):
        log = self.here / "calls"
        return [c for c in log.read_text().splitlines() if c.startswith("mutate")] if log.exists() else []

    def test_counts_the_senders(self):
        found = [mail(A), mail(B, "News@SHOP.example", "Last chance"), {"id": C, "from": "a@club.example", "subject": "Hi"}]
        code, out = self.run_it("senders", "in:inbox", threads={"threads": found})
        self.assertEqual(code, 0)
        self.assertIn("3 conversations read\n2\tnews@shop.example\tSale | Last chance\n1\ta@club.example\tHi", out)

    def test_names_the_fields_but_no_value_when_the_sender_is_missing(self):
        code, out = self.run_it("senders", "in:inbox", threads=[{"id": A, "snippet": "private"}])
        self.assertEqual(code, 1)
        self.assertIn("Fields: id, snippet", out)
        self.assertNotIn("private", out)

    def test_an_empty_search(self):
        self.assertEqual(self.run_it("senders", "x", threads="")[1], "0 conversations read\n")

    def test_refuses_what_it_cannot_read(self):
        for threads, reason in (("oops", "did not return JSON"), ([{"subject": "x"}], "no conversation identifier"),
                                ([7], "Fields: int")):
            with self.subTest(reason):
                code, out = self.run_it("list", "x", self.group, threads=threads)
                self.assertEqual(code, 1)
                self.assertIn(reason, out)

    def test_leaves_mixed_conversations_out(self):
        out = self.run_it("list", "x", self.group, "is:starred", threads=[mail(A), mail(B)], skip=[mail(B)])[1]
        self.assertIn("1 conversations listed, 1 left out", out)
        self.assertEqual(self.group.read_text(), A + "\n")

    def test_refuses_a_cut_list_of_what_to_leave_out(self):
        many = [mail(f"1a23{i:012x}") for i in range(500)]
        code, out = self.run_it("list", "x", self.group, "is:starred", threads=[mail(A)], skip=many)
        self.assertEqual(code, 1)
        self.assertFalse(self.group.exists())
        self.assertIn("there are more", self.run_it("senders", "x", threads=many)[1])

    def test_labels_then_archives_then_restores(self):
        self.group.write_text(f"{A}\n{B}\n")
        self.assertIn("2 done", self.run_it("archive", self.group, "Label_12")[1])
        self.assertEqual(self.calls(), [f"mutate add-label {A} Label_12", f"mutate archive --thread {A}",
                                        f"mutate add-label {B} Label_12", f"mutate archive --thread {B}"])
        self.assertIn("0 done", self.run_it("archive", self.group, "Label_12")[1])
        self.assertIn("2 done", self.run_it("restore", self.group)[1])
        self.assertEqual(self.calls()[4:], [f"mutate add-label {A} INBOX", f"mutate add-label {B} INBOX"])

    def test_does_not_archive_without_the_label(self):
        self.group.write_text(f"{A}\n{B}\n")
        out = self.run_it("archive", self.group, "Label_12", refused=A)[1]
        self.assertIn("1 done", out)
        self.assertIn("0 left, 1 untouched", out)
        self.assertNotIn(f"mutate archive --thread {A}", self.calls())

    def test_stops_after_three_refusals(self):
        self.group.write_text(f"{A}\n{B}\n{C}\n{D}\n")
        code, out = self.run_it("archive", self.group, "Label_12", refused="add-label")
        self.assertEqual(code, 1)
        self.assertIn("three conversations in a row", out)
        self.assertEqual(len(self.calls()), 3)

    def test_stops_when_archiving_is_refused(self):
        self.group.write_text(f"{A}\n{B}\n")
        code, out = self.run_it("archive", self.group, "Label_12", refused="archive")
        self.assertEqual(code, 1)
        self.assertIn("stopped: not found", out)
        self.assertEqual(len(self.calls()), 2)

    def test_never_takes_a_system_label_or_a_strange_line(self):
        self.group.write_text(f"{A}\n")
        for label in ("TRASH", "SPAM", "Label_1 TRASH"):
            self.assertEqual(self.run_it("archive", self.group, label)[0], 1)
        self.group.write_text("--help\n")
        self.assertIn("not a conversation", self.run_it("archive", self.group, "Label_12")[1])
        self.assertIn("nothing was archived", self.run_it("restore", self.group)[1])
        self.assertEqual(self.calls(), [])

    def test_usage_and_missing_command(self):
        self.assertEqual(self.run_it()[0], 2)
        self.assertEqual(self.run_it("list", "x")[0], 2)
        code, out = self.run_it("senders", "x", path="/nowhere")
        self.assertEqual(code, 1)
        self.assertIn("cannot be reached", out)
