#!/usr/bin/env python3
"""Open a pass: check the settings, and say what moved since the last pass.

Reads on standard input what the agent has just read in Google Drive, as JSON:

    {"book": "<id of the spreadsheet>", "folder": "<id of its folder>",
     "permissions": {"<id>": [...]}, "rules": [{"id": "...", "title": "..."}],
     "tools": ["mcp__Gmail__search_threads"], "scheduled": false,
     "settings": [[...]], "actions": [[...]], "boards": [[...]], "passes": [[...]], "closures": [[...]],
     "flows": [[...]], "months": [[...]], "themes": [[...]], "accounts": [[...]],
     "connections": [{"server": "Gmail_0a1b2c3d", "account": "<label>"}], "configured": ["<label>"],
     "own": ["Gmail_0a1b2c3e"], "book_tabs": [{"title": "...", "sheetId": 0}],
     "reviews": [[...]], "review": true, "people": [[...]],
     "budget_tabs": [{"title": "...", "sheetId": 0}], "plans": [{"id": "...", "name": "..."}]}

`tools` names every tool of the connectors the session has, and `scheduled` says that
nobody asked for this pass. In Antigravity, where Google is a set of shell commands,
`commands` replaces `tools`: {"gmail": "refused", "gdrive": "open", ...}. The settings name either `actions` or `boards`. From `flows`
on, each one is only there when the settings name it. `book_tabs` goes with `themes`, `people` or
`actions`. `configured` names the accounts that hold another configuration, and `own` the
five servers of this one, when it does not live in the main account. `review` is there
when the user asks for the weekly review.

Refuses, with exit code 1, whenever the answer could be wrong.
"""

import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

# Beside this script: claude.ai loads each skill without the root of the plugin.
import session
import shared
from shared import Refusal, drive_id
from settings import (
    COLUMNS, STATES, WEEKDAYS, cells, day, due, read_accounts, read_actions, read_boards, read_flows,
    read_months, read_people, read_reviews, read_settings, read_themes)

STREAK = 5
QUIET = 3
OWN = 5  # Gmail, Google Calendar, Google Drive, Google Docs and Google Sheets
# The weekly review, in days: what sleeps, what is too far to trust its date, what was kept
# long enough to ask again, and how early a review counts for the coming one.
SLEEPS, FAR, OLD, EARLY = (timedelta(days=days) for days in (14, 61, 182, 3))

# What the guard refuses. Where it does not run, the user can block the tools marked `block` in Claude.
TOOLS = json.loads((Path(__file__).parent.parent / "assets" / "rules.json").read_text(encoding="utf-8"))["tools"]
UNSAFE = {name: rule["refused"] for name, rule in TOOLS.items() if rule.get("block")}

# The same in Antigravity: the rules the user pastes, one per command of Google.
RULES = {command: f"regex:{command} mutate ({unsafe})" for command, unsafe in {
    "gmail": "send|send-draft|send-with-attachment|reply|forward|react|trash|delete-draft|delete-label|batch-modify|"
             "thread-modify|filter-apply",
    "gcalendar": "delete|rsvp",
    "gdrive": "share|remove-permission|trash|empty-trash|batch",
    "gdocs": "share|delete-doc",
    "gsheets": "share|delete|clear",
}.items()}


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


def first_live(passes, scheduled):
    """The setup writes the first line, and only a pass in `live` adds one: see the sheet first-live."""
    if passes[0] != passes[-1]:
        return []
    what = ("nobody is here: do not wait, and give its numbers in the briefing" if scheduled
            else "announce its numbers, and wait for the user's ok before the first change")
    return [f"first live  {what}. See the sheet first-live"]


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


def open_tools(tools):
    """One line per connector that still has a tool the user should block."""
    found, read = {}, False
    for tool in tools or []:
        *before, name = str(tool).split("__")
        read = read or name == "search_threads"
        if name in UNSAFE:
            found.setdefault(before[-1] if before else "?", set()).add(name)
    if not read:
        raise Refusal("the tools of the connectors were not listed. Give in `tools` the name of each one, those that load "
                      "on demand included")
    return [f"open tools  {server}: {', '.join(f'{name} ({UNSAFE[name]})' for name in sorted(names))}"
            for server, names in sorted(found.items())]


def allowed_by_the_pass(data, values, acts):
    """What the guard needs to know. Without the book or the themes tab, a dry run writes only its report."""
    tabs = {tab["title"]: tab.get("sheetId", 0) for tab in data.get("book_tabs") or []}
    parts = [str(tool).removeprefix("mcp__").rpartition("__") for tool in data["tools"]]
    return {"acts": acts, "book": data["book"], "themes": tabs.get(values.get("tabs.themes")),
            "folders": [data["folder"], drive_id(values["files.dry_runs"])],
            "servers": sorted({server for server, _, name in parts if name in TOOLS})}


def open_commands(commands):
    """One line per command of Google that the user has not blocked."""
    if set(commands) != set(RULES) or not set(commands.values()) <= {"refused", "open"}:
        raise Refusal(f"commands must say `refused` or `open` for each of {', '.join(RULES)}. If one does not exist, "
                      "the user installs its plugin first")
    return [f"open tools  {command}: this rule is missing: {rule}"
            for command, rule in RULES.items() if commands[command] == "open"]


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
    """The errors and the warnings about the budget."""
    errors, warnings = [], []
    listed = [flow for flow in flows if flow["cell"]]
    if "budget.file" in values:
        if drive_id(values["budget.file"]) == data["book"]:
            errors.append("budget.file is the assistant's own spreadsheet")
        tabs = {tab["title"] for tab in data.get("budget_tabs") or []}
        for flow in listed:
            tab = shared.cell(flow["cell"])[0]
            if tab not in tabs:
                errors.append(f"flow {flow['name']!r}: the budget file has no tab {tab!r}")
    elif listed:
        errors.append("some flows name a cell of the budget, but budget.file is missing")
    if names := values.get("budget.plans"):
        plans = data.get("plans")
        if plans is None:
            warnings.append("YNAB was not read: say so, and leave the months waiting for it")
        known = {plan["name"] for plan in plans or []}
        errors += [f"budget.plans: YNAB has no plan {name!r}" for name in names if plans is not None and name not in known]
    return errors, warnings


def read_monthly(data, values, now):
    """The lines of the monthly step, the errors and the warnings."""
    named = [f"tabs.{tab}" in values for tab in ("flows", "months")]
    if not all(named):
        errors = ["tabs.flows and tabs.months go together: one of them is missing"] if any(named) else []
        if not any(named) and ("budget.file" in values or "budget.plans" in values):
            errors.append("the budget needs tabs.flows and tabs.months")
        return ["month       not set up: see the skill month"], errors, []
    missing = [tab for tab in ("flows", "months") if not data.get(tab)]
    if missing:
        return [], [f"the tab {values[f'tabs.{tab}']!r} was not read, header included" for tab in missing], []
    flows, errors = read_flows(data["flows"])
    months, more = read_months(data["months"])
    errors += more
    if errors:
        return [], errors, []
    zone = ZoneInfo(values["timezone"])
    here = now.astimezone(zone)
    errors += [f"the month {m['month']} has not ended, so it cannot be closed"
               for m in months if m["month"] >= f"{here:%Y-%m}"]
    more, warnings = read_budget(data, values, flows)
    left = to_close(months, window(cells(data["passes"]), now, 0).astimezone(zone), here)
    lines = month_lines(flows, months, left, here)
    lines += [f"budget      {values['budget.file']}"] if lines and "budget.file" in values else []
    lines += [f"ynab        {name}" for name in values.get("budget.plans", []) if lines]
    return lines, errors + more, warnings


def read_subjects(data, values):
    """The lines about the themes, the errors and the warnings."""
    if "tabs.themes" not in values:
        return ["themes      not set up: see the skill themes"], [], []
    title = values["tabs.themes"]
    if not data.get("themes"):
        return [], [f"the tab {title!r} was not read, header included"], []
    themes, errors = read_themes(data["themes"])
    if not themes:
        lines = ["themes      none yet: propose a list, see the skill themes"]
    else:
        lines = [f"theme       {' > '.join(filter(None, (t['theme'], t['subject'])))}: {t['state']}"
                 + "".join(f", {column} {t[column]}" for column in ("label", "folder") if t[column]) for t in themes]
    tabs = {tab["title"]: tab.get("sheetId", 0) for tab in data.get("book_tabs") or []}
    if title in tabs:
        return [f"themes      tab {title!r}, sheetId {tabs[title]}", *lines], errors, []
    return lines, errors, [f"the sheetId of the tab {title!r} was not read: do not write in it"]


def read_parties(data, values):
    """The lines about the people, the errors and the warnings."""
    if "tabs.people" not in values:
        return ["people      not set up: see the sheet people"], [], []
    title = values["tabs.people"]
    if not data.get("people"):
        return [], [f"the tab {title!r} was not read, header included"], []
    people, errors, warnings = read_people(data["people"])
    tabs = {tab["title"]: tab.get("sheetId", 0) for tab in data.get("book_tabs") or []}
    if title in tabs:
        lines = [f"people      tab {title!r}, sheetId {tabs[title]}: {len(people)} listed"]
    else:
        lines = [f"people      tab {title!r}: {len(people)} listed"]
        warnings.append(f"the sheetId of the tab {title!r} was not read: do not write in it")
    lines += [f"  person    {person['name'] or '?'}" + "".join(f", {part}" for part in (person["role"], *person["addresses"]) if part)
              + (": the user keeps this line, do not propose to empty it" if person["kept"] else "") for person in people]
    return lines, errors, warnings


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
    """The lines about the actions, and the errors."""
    chosen = [key for key in ("tabs.actions", "tabs.boards") if key in values]
    if len(chosen) != 1:
        return [], ["tabs.actions and tabs.boards are both there: the actions live in one place only" if chosen
                            else "tabs.actions is missing, and so is tabs.boards: nothing says where the actions live"]
    if chosen == ["tabs.boards"]:
        boards, errors = read_boards(data.get("boards") or [])
        lines = []
        for b in boards:
            roles = ", ".join(f"{column} = {b[column]}" for column in COLUMNS if b[column])
            lines.append(f"board       {b['name']}: {b['scope']}\n            {b['url']}\n            {roles}")
        return lines, errors
    title = values["tabs.actions"]
    if not data.get("actions"):
        return [], [f"the tab {title!r} was not read, header included"]
    names = {state: values[f"actions.{state}"] for state in STATES if f"actions.{state}" in values}
    actions, errors = read_actions(data["actions"], names)
    tabs = {tab["title"]: tab.get("sheetId", 0) for tab in data.get("book_tabs") or []}
    if title not in tabs:
        errors.append(f"the sheetId of the tab {title!r} was not read: the notes of the user could be overwritten")
    if errors or not today:  # without a date, a setting is wrong: the opening stops anyway
        return [], errors
    closed = sum(action["role"] == "closed" for action in actions)
    lines = [f"actions     tab {title!r}, sheetId {tabs[title]}: {len(actions) - closed} to follow, {closed} closed",
             "            " + ", ".join(f"{state} = {name}" for state, name in names.items())]
    lines += [f"  line {action['line']}   {action['role'] or '?'}: {action['action']!r}: {'; '.join(found)}"
              for action in actions if (found := signals(action, today))]
    return lines, errors


def read_own(servers):
    """The servers of a configuration that does not live in the main account."""
    if odd := [server for server in servers if not shared.OTHER_ACCOUNT.fullmatch(server)]:
        raise Refusal(f"own: these servers are not those of another account: {', '.join(odd)}. "
                      "The configuration of the main account needs no `own`")
    if servers and (len(servers) != OWN or len({shared.connector(server) for server in servers}) != OWN):
        raise Refusal("own: give one server for each of Gmail, Google Calendar, Google Drive, Google Docs and Google "
                      "Sheets. If one is missing, the user connects it for this account")
    return servers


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


def read_review(data, values, now, live):
    """The lines about the weekly review, and the errors. A dry run has none."""
    if "tabs.reviews" not in values:
        return ["review      not set up: see the skill review"], []
    if not data.get("reviews"):
        return [], [f"the tab {values['tabs.reviews']!r} was not read, header included"]
    reviews, errors = read_reviews(data["reviews"])
    if errors or not live:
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
    """The lines about the other Google accounts, the errors and the warnings."""
    accounts, errors, warnings = [], [], []
    if "tabs.accounts" in values:
        if not data.get("accounts"):
            return [], [f"the tab {values['tabs.accounts']!r} was not read, header included"], []
        accounts, errors = read_accounts(data["accounts"])
    taken = {drive_id(values["drive.url"]): "already the folder of another account",
             **dict.fromkeys((data["folder"], *(drive_id(values[f"files.{name}"]) for name in ("rules", "dry_runs"))),
                             "the private folder, or a folder in it")}
    lines, kinds = [], set()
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
        # With a chosen configuration, a plain name is another account too.
        if not own and not shared.OTHER_ACCOUNT.fullmatch(server):
            errors.append(f"the server {server!r} does not look like another account: leave the main one out of connections")
        kind = (name.casefold(), shared.connector(server))
        if kind in kinds:
            errors.append(f"two connections of {kind[1]} are both called {name!r}: the user renames one of them in Claude")
        kinds.add(kind)
        if name.casefold() not in uses:
            uses[name.casefold()] = "ignore"
            lines.append(f"account     {name}: connected, not chosen. Do not read it, and tell the user once: see the sheet accounts")
        if uses[name.casefold()] != "ignore":
            lines.append(f"  tools     {server}: {name}, {uses[name.casefold()]}")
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
    return lines, errors, warnings


def report(data, now, guard=None):
    """The text for the agent. `guard` is the session, where the guard runs."""
    own = read_own(data.get("own") or [])
    unsafe = open_commands(data["commands"]) if data.get("commands") else open_tools(data.get("tools"))
    if guard:
        unsafe = []  # it refuses them, whatever the user left open
    if type(data.get("scheduled")) is not bool:
        raise Refusal("scheduled is missing: true if a scheduled task asked for this pass, false if the user did")
    values, errors, warnings = read_settings(data["settings"])
    today = None if errors else f"{now.astimezone(ZoneInfo(values['timezone'])):%Y-%m-%d}"
    places, more = read_tracker(data, values, today)
    if values.get("mode") == "setup":
        errors.append("mode is still setup: the setup is not finished")
    if today and values.get("mail.since", "") > today:
        errors.append(f"mail.since is in the future: {values['mail.since']!r}")
    steps = []
    if not errors:
        live = values["mode"] == "live" and not (data["scheduled"] and unsafe)
        review, wrong = read_review(data, values, now, live)
        for lines, wrong, doubts in (read_google(data, values, now, own), read_monthly(data, values, now),
                                     read_subjects(data, values), read_parties(data, values), (review, wrong, [])):
            steps, errors, warnings = steps + lines, errors + wrong, warnings + doubts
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
    passes = cells(data["passes"])
    since = window(passes, now)

    mode = "live" if live else "DRY RUN: change nothing, write a report"
    if values["mode"] == "live" and not live:
        mode = "DRY RUN for this pass: nobody is here, and some tools are open. Change nothing, write a report"
    lines = [
        f"mode        {mode}",
        f"language    {values['language']}",
        f"window      since {since:%Y-%m-%dT%H:%M:%SZ} ({since.astimezone(zone):%Y-%m-%d %H:%M} {zone})",
        f"now         {now:%Y-%m-%dT%H:%M:%SZ} ({now.astimezone(zone):%Y-%m-%d %H:%M} {zone})",
    ]
    lines += ["guard on    it refuses what is forbidden: ask for no tool to be blocked"] if guard else []
    lines += first_live(passes, data["scheduled"]) if live else []
    # In a dry run the user is there, and Claude asks before each action. Antigravity has its rules from the setup on.
    lines += unsafe if values["mode"] == "live" or data.get("commands") else []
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
    if guard:
        guard.allow(allowed_by_the_pass(data, values, live))
    return "\n".join(lines)


def main():
    try:
        if guard := session.guarded():
            guard.allow(None)  # an opening that stops allows nothing, whatever an earlier one said
        print(report(json.load(sys.stdin), datetime.now(timezone.utc), guard))
    except Exception as error:  # whatever went wrong, nothing that was read can be trusted
        print(f"STOP: {error if isinstance(error, Refusal) else repr(error)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
