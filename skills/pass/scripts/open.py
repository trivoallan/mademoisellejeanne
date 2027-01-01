#!/usr/bin/env python3
"""Open a pass: check the settings, and say what moved since the last pass.

Reads on standard input what the agent has just read in Google Drive, as JSON:

    {"book": "<id of the spreadsheet>", "folder": "<id of its folder>",
     "permissions": {"<id>": [...]}, "rules": [{"id": "...", "title": "..."}],
     "settings": [[...]], "actions": [[...]], "boards": [[...]], "passes": [[...]], "closures": [[...]],
     "flows": [[...]], "months": [[...]], "themes": [[...]], "accounts": [[...]],
     "connections": [{"server": "Gmail_0a1b2c3d", "account": "<label>"}], "configured": ["<label>"],
     "board_ids": {"<link of a board>": "<its id>"}, "book_tabs": [{"title": "...", "sheetId": 0}],
     "reviews": [[...]], "review": true,
     "budget_tabs": [{"title": "...", "sheetId": 0}], "plans": [{"id": "...", "name": "..."}]}

The settings name either `actions` or `boards`. From `flows` on, each one is only
there when the settings name it. `board_ids` goes with `boards`, and `book_tabs` with
`themes` or `actions`. `review` is there when the user asks for the weekly review. `configured` names the accounts that hold another
configuration.

Refuses, with exit code 1, whenever the answer could be wrong. Until it has
accepted, the guard keeps the session in dry run.
"""

import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

# The hook and this script must agree on the session, so they share its reader.
# It lives at the root of the plugin: this script does not run without it.
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
import session  # noqa: E402
from session import Refusal, drive_id  # noqa: E402
from settings import (  # noqa: E402
    ACTION, COLUMNS, STATES, WEEKDAYS, cells, day, due, read_accounts, read_actions, read_boards, read_flows,
    read_months, read_reviews, read_settings, read_themes)

STREAK = 5
QUIET = 3
# The weekly review, in days: what sleeps, what is too far to trust its date, what was kept
# long enough to ask again, and how early a review counts for the coming one.
SLEEPS, FAR, OLD, EARLY = (timedelta(days=days) for days in (14, 61, 182, 3))


def window(passes, now, line=-1):
    """When the previous pass closed, or the pass on another line."""
    if not passes:
        raise Refusal("no pass is recorded. Add a first line with the date to start from.")
    raw = passes[line][0]
    try:
        closed = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    except ValueError:
        raise Refusal(f"the last pass has an unreadable date: {raw!r}") from None
    if closed.tzinfo is None:
        raise Refusal(f"the last pass has no time zone: {raw!r}. Comparing it would lose changes "
                      "without an error. Write it in UTC, ending with Z.")
    if closed > now:
        raise Refusal(f"the last pass is in the future: {raw!r}")
    return closed.astimezone(timezone.utc)


def closure_advice(closures):
    """Stop proposing after five lists of two cards or more, all accepted whole."""
    last = [(row + ["", ""])[1:3] for row in closures[-STREAK:]]
    if any(not cell.isdecimal() for row in last[:-1] for cell in row):
        return "closures    WARNING: one of the last lines cannot be read. Go on proposing, and say so"
    if len(last) == STREAK and all(p.isdecimal() and int(p) >= 2 and a == p for p, a in last):
        return f"closures    the last {STREAK} lists were accepted whole: stop proposing, and say so"
    return None


def check_private(permissions, wanted):
    """Only the owner may open the file: it holds incomes, debts and the rules."""
    for what, identifier in wanted.items():
        entries = (permissions or {}).get(identifier)
        if not entries:
            raise Refusal(f"who can open the {what} was not read. Call get_file_permissions on {identifier}")
        others = [e for e in entries if (e.get("type"), e.get("role")) != ("user", "owner")]
        if others or len(entries) != 1:
            names = ", ".join(str(e.get("emailAddress") or e.get("type")) for e in others or entries)
            raise Refusal(f"the {what} is shared ({names}). Only the user may open it: they close the access in Drive")


def to_close(months, first, now):
    """The months that ended without a line in the tab, oldest first. Both dates are local."""
    done = {m["month"] for m in months}
    year, month = map(int, min(done, default=f"{first:%Y-%m}").split("-"))
    left = []
    while (year, month) < (now.year, now.month):
        left += [f"{year}-{month:02}"] if f"{year}-{month:02}" not in done else []
        year, month = (year + 1, 1) if month == 12 else (year, month + 1)
    return left


def month_lines(flows, months, left, now):
    """What the monthly step has to do. Nothing in an ordinary pass."""
    waiting = [m for m in months if m["missing"]]
    lines = [f"month       {m['month']} still waits for: {m['missing']}" for m in waiting]
    lines += [f"month       {month} has ended: close it" for month in left]
    if not lines:
        return []
    lines += [f"month       {now:%Y-%m} has begun: prepare it"] if left else []
    for month in [*left, f"{now:%Y-%m}"]:
        for flow in flows:
            what = {"document": flow["document"] or "document", "payment": flow["amount"] or "payment"}
            lines += [f"  {month}   {kind} due  {flow['name']}: {text}" for kind, text in what.items()
                      if int(month[-2:]) in (due(flow[f"{kind}_due"]) or ())]
    lines += [f"  unknown   {kind} of {flow['name']}: ask, and expect nothing meanwhile"
              for flow in flows for kind in ("document", "payment") if due(flow[f"{kind}_due"]) is None]
    if not flows:
        lines.append("  no flow is listed: propose a list")
    last = sorted(months, key=lambda m: m["month"])[-QUIET:]
    if len(last) == QUIET and all(m["found"] == "0" for m in last):
        lines.append(f"  the last {QUIET} months brought nothing: offer to stop the monthly step")
    return lines


def read_budget(data, values, flows):
    """What the guard allows around the budget, the errors and the warnings."""
    state, errors, warnings = {}, [], []
    listed = [flow for flow in flows if flow["cell"]]
    if "budget.file" in values:
        identifier = drive_id(values["budget.file"])
        if identifier == data["book"]:
            errors.append("budget.file is the assistant's own spreadsheet")
        tabs = {tab["title"]: tab.get("sheetId", 0) for tab in data.get("budget_tabs") or []}
        allowed = []
        for flow in listed:
            tab, row, column = session.cell(flow["cell"])
            if tab in tabs:
                allowed.append([tabs[tab], row, column])
            else:
                errors.append(f"flow {flow['name']!r}: the budget file has no tab {tab!r}")
        state["budget"] = {"file": identifier, "cells": allowed}
    elif listed:
        errors.append("some flows name a cell of the budget, but budget.file is missing")
    if names := values.get("budget.plans"):
        plans = data.get("plans")
        if plans is None:
            warnings.append("YNAB was not read: say so, and leave the months waiting for it")
        ids = {plan["name"]: plan["id"] for plan in plans or []}
        errors += [f"budget.plans: YNAB has no plan {name!r}" for name in names if plans is not None and name not in ids]
        state["plans"] = [ids[name] for name in names if name in ids]
    return state, errors, warnings


def read_monthly(data, values, now):
    """The lines of the monthly step, what the guard allows for it, the errors and the warnings."""
    named = [f"tabs.{tab}" in values for tab in ("flows", "months")]
    if not all(named):
        errors = ["tabs.flows and tabs.months go together: one of them is missing"] if any(named) else []
        if not any(named) and ("budget.file" in values or "budget.plans" in values):
            errors.append("the budget needs tabs.flows and tabs.months")
        return ["month       not set up: see the skill month"], {}, errors, []
    missing = [tab for tab in ("flows", "months") if not data.get(tab)]
    if missing:
        return [], {}, [f"the tab {values[f'tabs.{tab}']!r} was not read, header included" for tab in missing], []
    flows, errors = read_flows(data["flows"])
    months, more = read_months(data["months"])
    errors += more
    if errors:
        return [], {}, errors, []
    zone = ZoneInfo(values["timezone"])
    here = now.astimezone(zone)
    errors += [f"the month {m['month']} has not ended, so it cannot be closed"
               for m in months if m["month"] >= f"{here:%Y-%m}"]
    state, more, warnings = read_budget(data, values, flows)
    left = to_close(months, window(cells(data["passes"]), now, 0).astimezone(zone), here)
    lines = month_lines(flows, months, left, here)
    lines += [f"budget      {values['budget.file']}"] if lines and "budget.file" in values else []
    lines += [f"ynab        {name}" for name in values.get("budget.plans", []) if lines]
    return lines, state, errors + more, warnings


def read_subjects(data, values, boards):
    """The lines about the themes, what the guard allows for them, the errors and the warnings."""
    if "tabs.themes" not in values:
        return ["themes      not set up: see the skill themes"], {}, [], []
    if not data.get("themes"):
        return [], {}, [f"the tab {values['tabs.themes']!r} was not read, header included"], []
    themes, errors = read_themes(data["themes"])
    if not themes:
        lines = ["themes      none yet: propose a list, see the skill themes"]
    else:
        lines = [f"theme       {' > '.join(filter(None, (t['theme'], t['subject'])))}: {t['state']}"
                 + "".join(f", {column} {t[column]}" for column in ("label", "folder") if t[column]) for t in themes]
    known = data.get("board_ids") or {}
    warnings = [f"the identifier of the board {b['name']!r} was not read: its labels cannot be created"
                for b in boards if not known.get(b["url"])]
    state = {"boards": [known[b["url"]] for b in boards if known.get(b["url"])]}
    tabs = {tab["title"]: tab.get("sheetId", 0) for tab in data.get("book_tabs") or []}
    if values["tabs.themes"] in tabs:
        state["themes_tab"] = tabs[values["tabs.themes"]]
    elif values["mode"] != "live":
        warnings.append(f"the sheetId of the tab {values['tabs.themes']!r} was not read: a dry run cannot write in it")
    return lines, state, errors, warnings


def signals(action, today):
    """What one line of the actions tab asks for."""
    found, role, when = [], action["role"], action["date"]
    if not action["seen"]:
        found.append("the user wrote it")
    elif role and action["seen_role"] != role:
        found.append(f"the user moved it from {action['seen_role'] or repr(action['seen'])}")
    elif role == "done":
        found.append("not closed yet")
    if not role:
        found.append(f"its state {action['state']!r} is not one of the settings: ask" if action["state"] else "no state yet")
    if when and role != "closed":
        if day(when):
            found.append(f"its date {when!r} cannot be read")
        elif role in ("scheduled", "waiting") and when <= today:
            found.append(f"wake date {when}")
        elif role == "todo" and when < today:
            found.append(f"deadline {when} has passed")
    return found


def read_tracker(data, values, today):
    """The lines about the actions, the boards, what the guard allows for them, and the errors."""
    chosen = [key for key in ("tabs.actions", "tabs.boards") if key in values]
    if len(chosen) != 1:
        return [], [], {}, ["tabs.actions and tabs.boards are both there: the actions live in one place only" if chosen
                            else "tabs.actions is missing, and so is tabs.boards: nothing says where the actions live"]
    if chosen == ["tabs.boards"]:
        boards, errors = read_boards(data.get("boards") or [])
        lines = []
        for b in boards:
            roles = ", ".join(f"{column} = {b[column]}" for column in COLUMNS if b[column])
            lines.append(f"board       {b['name']}: {b['scope']}\n            {b['url']}\n            {roles}")
        known = data.get("board_ids") or {}
        someday = {known[b["url"]]: b["someday"] for b in boards if b["someday"] and known.get(b["url"])}
        return lines, boards, {"trello": True, **({"someday": someday} if someday else {})}, errors
    title = values["tabs.actions"]
    if not data.get("actions"):
        return [], [], {}, [f"the tab {title!r} was not read, header included"]
    names = {state: values[f"actions.{state}"] for state in STATES if f"actions.{state}" in values}
    actions, errors = read_actions(data["actions"], names)
    tabs = {tab["title"]: tab.get("sheetId", 0) for tab in data.get("book_tabs") or []}
    if title not in tabs:
        errors.append(f"the sheetId of the tab {title!r} was not read: the guard could not protect the user's notes")
    if errors or not today:  # without a date, a setting is wrong: the opening stops anyway
        return [], [], {}, errors
    closed = sum(action["role"] == "closed" for action in actions)
    lines = [f"actions     tab {title!r}, sheetId {tabs[title]}: {len(actions) - closed} to follow, {closed} closed",
             "            " + ", ".join(f"{state} = {name}" for state, name in names.items())]
    lines += [f"  line {action['line']}   {action['role'] or '?'}: {action['action']!r}: {'; '.join(found)}"
              for action in actions if (found := signals(action, today))]
    return lines, [], {"notes": [tabs[title], ACTION.index("notes")]}, errors


def asleep(action, today, monthly):
    """Why the weekly review looks at an action, or None."""
    role, when = action["role"], action["date"]
    moved = action["moved"] or action["created"]
    since = None if day(moved) else date.fromisoformat(moved)
    if role == "someday":
        old = since and since <= today - OLD
        return f"someday{f', kept since {moved}: ask once whether to keep it' if old else ''}" if monthly else None
    if role in (None, "done", "closed"):
        return None
    if when and not day(when) and (due_on := date.fromisoformat(when)) >= today:
        return f"far date {when}: check that it still holds" if monthly and due_on > today + FAR else None
    if since is None:
        return "nothing says since when: look for its last trace"
    return f"no change since {moved}" if since <= today - SLEEPS else None


def read_review(data, values, now):
    """The lines about the weekly review, and the errors. A dry run has none."""
    if "tabs.reviews" not in values:
        return ["review      not set up: see the skill review"], []
    if not data.get("reviews"):
        return [], [f"the tab {values['tabs.reviews']!r} was not read, header included"]
    reviews, errors = read_reviews(data["reviews"])
    if errors or values["mode"] != "live":
        return [], errors
    today = now.astimezone(ZoneInfo(values["timezone"])).date()
    if late := [r["date"] for r in reviews if date.fromisoformat(r["date"]) > today]:
        return [], [f"the review {when} is in the future" for when in late]
    asked = bool(data.get("review"))
    if not reviews and not asked:
        return ["review      not started: add a first line with the date of today, and nothing else"], []
    target = today - timedelta(days=(today.weekday() - WEEKDAYS.index(values.get("review.day", "friday"))) % 7)
    # A review made just before its day counts for it. The line that starts the count does not.
    made = any(date.fromisoformat(r["date"]) >= (target - EARLY if r["shown"] else target) for r in reviews)
    if made and not asked:
        return [], []
    monthly = not any(r["shown"] and r["date"][:7] == f"{today:%Y-%m}" for r in reviews)
    lines = [f"review      {'asked by the user' if asked else f'due since {target}'}: follow the skill review",
             f"  asleep    without a trace since {today - SLEEPS}", f"  calendar  until {today + SLEEPS}"]
    if monthly:
        lines.append(f"  month     first review of the month: also the someday list, and the dates after {today + FAR}")
    if "tabs.actions" in values:
        names = {state: values[f"actions.{state}"] for state in STATES if f"actions.{state}" in values}
        actions = [a for a in read_actions(data["actions"], names)[0] if a["role"] not in ("done", "closed")]
        found = [(a["moved"] or a["created"], a, why) for a in actions if (why := asleep(a, today, monthly))]
        idle = sum(a["role"] == "someday" for a in actions)
        lines.append(f"  actions   {len(actions) - idle} open, {idle} for someday")
        lines += [f"  line {a['line']}   {a['role']}: {a['action']!r}: {why}"
                  for _, a, why in sorted(found, key=lambda f: f[0])]
    return lines, []


def read_google(data, values, now, own):
    """The lines about the other Google accounts, what the guard allows in them, the errors and the warnings."""
    accounts, errors, warnings = [], [], []
    if "tabs.accounts" in values:
        if not data.get("accounts"):
            return [], {}, [f"the tab {values['tabs.accounts']!r} was not read, header included"], []
        accounts, errors = read_accounts(data["accounts"])
    taken = {drive_id(values["drive.url"]): "already the folder of another account",
             **dict.fromkeys((data["folder"], *(drive_id(values[f"files.{name}"]) for name in ("rules", "dry_runs"))),
                             "the private folder, or a folder in it")}
    lines, servers, kinds = [], {}, set()
    uses = {account["account"].casefold(): account["use"] for account in accounts}
    configured = {name.strip().casefold() for name in data.get("configured") or []}
    errors += [f"account {account['account']}: it holds another configuration, so this one cannot {account['use']} it"
               for account in accounts if account["account"].casefold() in configured and account["use"] != "ignore"]
    for connection in data.get("connections") or []:
        server, name = connection["server"], connection["account"].strip()
        if name.casefold() in configured:
            continue
        if server in own:
            errors.append(f"the server {server!r} belongs to this configuration: leave it out of connections")
        # With a chosen configuration, a plain name is another account too, and the guard closes it.
        if not own and not session.OTHER_ACCOUNT.fullmatch(server):
            errors.append(f"the server {server!r} does not look like another account: the guard could not tell it apart")
        kind = (name.casefold(), session.connector(server))
        if kind in kinds:
            errors.append(f"two connections of {kind[1]} are both called {name!r}: the user renames one of them in Claude")
        kinds.add(kind)
        if name.casefold() not in uses:
            uses[name.casefold()] = "ignore"
            lines.append(f"account     {name}: connected, not chosen. Do not read it, and tell the user once: see the sheet accounts")
        if uses[name.casefold()] != "ignore":
            servers[server] = uses[name.casefold()]
            lines.append(f"  tools     {server}: {name}, {servers[server]}")
    for account in accounts:
        name = account["account"]
        if folder := drive_id(account["folder"]):
            if folder in taken:
                errors.append(f"account {name}: its folder is {taken[folder]}")
            taken.setdefault(folder, "already the folder of another account")
        if account["since"] > f"{now.astimezone(ZoneInfo(values['timezone'])):%Y-%m-%d}":
            errors.append(f"account {name}: since is in the future: {account['since']!r}")
        since = f", only `after:{account['since'].replace('-', '/')}`" if account["since"] else ""
        lines.append(f"account     {name}: {account['use']}{since}" + (f", folder {account['folder']}" if folder else ""))
        if account["use"] != "ignore" and (name.casefold(), "Gmail") not in kinds:
            warnings.append(f"the account {name!r} has no Gmail tools here: begin the briefing with it, and go on without it")
    labels = [value for key, value in values.items() if key.startswith("mail.labels.") or key == "mail.draft_label"]
    return lines, {"accounts": servers, "labels": labels} if servers else {}, errors, warnings


def report(data, now, own=()):
    """The text for the agent, and the state for the guard."""
    values, errors, warnings = read_settings(data["settings"])
    today = None if errors else f"{now.astimezone(ZoneInfo(values['timezone'])):%Y-%m-%d}"
    places, boards, tracker, more = read_tracker(data, values, today)
    if values.get("mode") == "setup":
        errors.append("mode is still setup: the setup is not finished")
    if today and values.get("mail.since", "") > today:
        errors.append(f"mail.since is in the future: {values['mail.since']!r}")
    steps, allowed = [], {}
    if not errors:
        steps, allowed, wrong, doubts = read_monthly(data, values, now)
        errors, warnings = errors + wrong, warnings + doubts
        subjects, labels, wrong, doubts = read_subjects(data, values, boards)
        steps, allowed = steps + subjects, {**allowed, **labels}
        errors, warnings = errors + wrong, warnings + doubts
        review, wrong = read_review(data, values, now)
        steps, errors = steps + review, errors + wrong
        accounts, known, wrong, doubts = read_google(data, values, now, own)
        steps, allowed = accounts + steps, {**allowed, **known}
        errors, warnings = errors + wrong, warnings + doubts
    if errors + more:
        raise Refusal("fix these in the spreadsheet, then open again:\n" + "\n".join(f"  - {e}" for e in errors + more))
    journal = drive_id(values["files.journal"])
    folders = {name: drive_id(values[f"files.{name}"]) for name in ("rules", "dry_runs")}
    check_private(data.get("permissions"), {
        "private folder": data["folder"], "spreadsheet": data["book"], "journal": journal,
        "folder of the local rules": folders["rules"], "folder of the dry runs": folders["dry_runs"]})
    if drive_id(values["drive.url"]) in (data["folder"], *folders.values()):
        raise Refusal("drive.url is the private folder, or a folder in it. The documents need a folder of their own, "
                      "which others may open")
    zone = ZoneInfo(values["timezone"])
    since = window(cells(data["passes"]), now)

    lines = [
        "mode        " + ("live" if values["mode"] == "live" else "DRY RUN: change nothing, write a report"),
        f"language    {values['language']}",
        f"window      since {since:%Y-%m-%dT%H:%M:%SZ} ({since.astimezone(zone):%Y-%m-%d %H:%M} {zone})",
        f"now         {now:%Y-%m-%dT%H:%M:%SZ} ({now.astimezone(zone):%Y-%m-%d %H:%M} {zone})",
    ]
    lines += places
    lines += [f"drive       {values['drive.name']}\n            {values['drive.url']}",
              f"journal     {values['files.journal']}", f"dry runs    {values['files.dry_runs']}"]
    if "mail.since" in values:
        lines.append(f"mail        only `after:{values['mail.since'].replace('-', '/')}`: leave older mail where it is")
    rules = data.get("rules") or []
    lines += [f"local rule  {r['title']}: read it, {r['id']}" for r in rules] or ["local rule  none"]
    lines += steps
    lines += [f"WARNING     {warning}" for warning in warnings]
    if advice := closure_advice(cells(data["closures"])):
        lines.append(advice)
    state = {"mode": values["mode"], "book": data["book"], "docs": [journal, *(r["id"] for r in rules)],
             "folders": [data["folder"], *folders.values()], **tracker, **allowed}
    return "\n".join(lines), state


def main():
    try:
        session_id, before = session.current()
        # Until this opening has succeeded, nothing is live and no other account is open.
        kept = {k: before[k] for k in ("own", "opened") if k in before}
        closed = kept if before.get("mode") == "live" else {k: v for k, v in before.items() if k not in ("accounts", "labels")}
        if closed != before:
            session.write(session_id, closed)
        data = json.load(sys.stdin)
        if before.get("opened", data["book"]) != data["book"]:
            raise Refusal("this conversation already opened another configuration. Ask for a new conversation")
        text, state = report(data, datetime.now(timezone.utc), before.get("own") or [])
        session.write(session_id, {**kept, **state, "opened": data["book"]})
        print(text)
    except Exception as error:  # whatever went wrong, the state is not known
        reason = error if isinstance(error, Refusal) else repr(error)
        print(f"STOP: {reason}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
