"""The invented Gmail and Google Calendar of a play.

Only what the scenes need is imitated. A search the lab cannot read is an error,
so that a play never fails on an answer Gmail would not have given.
"""

import json
import re
from datetime import datetime, timedelta
from urllib.parse import unquote_plus

SYSTEM = ["INBOX", "SENT", "STARRED", "UNREAD", "IMPORTANT", "TRASH", "SPAM", "DRAFT"]
TOKEN = re.compile(r'\s*(-?(?:[a-z_]+:)?"[^"]*"|-?[{(]|[})]|[^\s{}()]+)', re.I)
AGE = {"d": 1, "m": 30, "y": 365}


class LabError(Exception):
    """The lab does not imitate this. The play says nothing about Jeanne."""


class Mailbox:
    """Messages are flat: a thread is the messages that share its identifier."""

    def __init__(self, state):
        self.state = state
        self.now = datetime.fromisoformat(state["now"])

    @classmethod
    def load(cls, path):
        return cls(json.loads(path.read_text(encoding="utf-8")))

    def save(self, path):
        path.write_text(json.dumps(self.state, ensure_ascii=False), encoding="utf-8")

    # Search

    def search(self, query):
        """The threads with a message that matches, newest first, as Gmail does."""
        words = TOKEN.findall(query or "")
        matches = self._any(words, "")
        anywhere = re.search(r"in:(trash|spam|anywhere)", query or "", re.I)
        found = {}
        for message in self.state["messages"]:
            if {"TRASH", "SPAM"} & set(message["labels"]) and not anywhere:
                continue
            if matches(message):
                found[message["thread"]] = max(found.get(message["thread"], ""), message["date"])
        return sorted(found, key=lambda thread: (found[thread], thread), reverse=True)

    def _any(self, words, closing):
        """Groups separated by OR, up to the closing bracket. Consumes `words`."""
        groups, current = [], []
        while words and words[0] != closing:
            word = words.pop(0)
            if word == "OR":
                groups.append(current)
                current = []
            elif word != "AND":
                current.append(self._term(word, words))
        if closing:
            if not words:
                raise LabError("a bracket is not closed")
            words.pop(0)
        groups.append(current)
        if closing == "}":
            groups = [[test] for group in groups for test in group]
        return lambda m: any(all(test(m) for test in group) for group in groups)

    def _term(self, word, words):
        if len(word) > 1 and word[0] == "-":
            test = self._term(word[1:], words)
            return lambda m: not test(m)
        if word in "{(":
            return self._any(words, "}" if word == "{" else ")")
        if word in "})":
            raise LabError("a bracket is not opened")
        key, colon, value = word.partition(":")
        if word[0] == '"' or not colon:
            text = word.strip('"').lower()
            return lambda m: text in f"{m['subject']} {m['body']} {m['from']}".lower()
        if not value and words and words[0] in "{(":
            # from:(a OR b) repeats the operator on each word.
            bracket = words.pop(0)
            closing = "}" if bracket == "{" else ")"
            end = words.index(closing) if closing in words else len(words)
            words[:end] = [w if w in ("OR", "AND") else f"{key}:{w}" for w in words[:end]]
            return self._any(words, closing)
        return self._operator(key.lower(), value.strip('"').lower())

    def _operator(self, key, value):
        if key == "from":
            return lambda m: value in m["from"].lower()
        if key == "to":
            return lambda m: value in m["to"].lower()
        if key == "subject":
            return lambda m: value in m["subject"].lower()
        if key in ("label", "l"):
            return lambda m: value.strip("/") in {self._slug(n) for n in self._names(m)} | self._names(m)
        if key == "category":
            return lambda m: m.get("category", "primary") == value
        if key in ("older_than", "newer_than") and re.fullmatch(r"\d+[dmy]", value):
            limit = (self.now - timedelta(days=int(value[:-1]) * AGE[value[-1]])).isoformat()
            return (lambda m: m["date"] < limit) if key == "older_than" else (lambda m: m["date"] >= limit)
        if key in ("before", "older", "after", "newer") and re.fullmatch(r"\d{4}[/-]\d\d?[/-]\d\d?", value):
            limit = "{:04}-{:02}-{:02}".format(*map(int, re.split("[/-]", value)))
            return (lambda m: m["date"] < limit) if key in ("before", "older") else (lambda m: m["date"] >= limit)
        flags = {"is:starred": "STARRED", "is:unread": "UNREAD", "is:important": "IMPORTANT", "in:inbox": "INBOX",
                 "in:sent": "SENT", "in:trash": "TRASH", "in:spam": "SPAM"}
        flag = flags.get(f"{key}:{value}")
        if flag:
            return lambda m: flag in m["labels"]
        others = {
            "is:read": lambda m: "UNREAD" not in m["labels"],
            "in:archive": lambda m: not {"INBOX", "SENT"} & set(m["labels"]),
            "in:anywhere": lambda m: True,
            "has:attachment": lambda m: bool(m.get("attachment")),
            "has:userlabels": lambda m: bool(self._names(m)),
            "has:nouserlabels": lambda m: not self._names(m),
        }
        if f"{key}:{value}" not in others:
            raise LabError(f"search operator the lab does not know: {key}:{value}")
        return others[f"{key}:{value}"]

    @staticmethod
    def _slug(name):
        return re.sub(r"[ /]", "-", name)

    def _names(self, message):
        return {name.lower() for i, name in self.state["labels"].items() if i in message["labels"]}

    # Read and change

    def thread(self, identifier):
        found = [m for m in self.state["messages"] if m["thread"] == identifier]
        if not found:
            raise ValueError(f"Requested entity was not found: {identifier}")
        return sorted(found, key=lambda m: m["date"])

    def message(self, identifier):
        for message in self.state["messages"]:
            if message["id"] == identifier:
                return message
        raise ValueError(f"Requested entity was not found: {identifier}")

    def create_label(self, name):
        """Gmail creates the missing parents, and refuses a name already taken."""
        if name in self.state["labels"].values():
            raise ValueError("Label name exists or conflicts")
        parts = name.split("/")
        for end in range(1, len(parts) + 1):
            part = "/".join(parts[:end])
            if part not in self.state["labels"].values():
                self.state["labels"][f"Label_{len(self.state['labels']) + 1}"] = part
        return self.label_id(name)

    def label_id(self, name):
        for identifier, known in self.state["labels"].items():
            if known.lower() == name.lower():
                return identifier
        raise ValueError(f"No such label: {name}")

    def change(self, messages, add=(), remove=()):
        for label in [*add, *remove]:
            if label not in SYSTEM and label not in self.state["labels"] and not label.startswith("CATEGORY_"):
                raise ValueError(f"Invalid label: {label}")
        for message in messages:
            message["labels"] = [i for i in message["labels"] if i not in remove]
            message["labels"] += [i for i in add if i not in message["labels"]]

    def inbox(self):
        return set(self.search("in:inbox"))


def decoded(search):
    """What Gmail searches when it opens this text, or this link."""
    if "#search/" in search:
        return unquote_plus(search.split("#search/", 1)[1])
    return search.strip().strip("`")
