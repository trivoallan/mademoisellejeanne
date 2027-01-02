---
name: pass
description: Run the personal assistant's pass over the actions, the calendar, the documents and the mailbox, ending with a briefing. Use when the user asks for a pass, a triage or their inbox, says "fais-moi un topo", "fais le point" or "fais un passage", or when a scheduled pass starts.
---

# Pass

A pass reads everything, sorts what came in, looks for what is missing, and reports. The order below prevents duplicates and lost items, so keep it.

Before you start, load the skills `guardrails`, `facts`, `board`, `calendar`, `mail` and `records`. Read their sheets for Google Sheets, Docs and Drive too: see `records`.

## 1. Open

**In Antigravity**, where Google is a set of shell commands, read [references/antigravity.md](references/antigravity.md) first: it says what changes below.

Find the user's spreadsheet, and read nothing else yet. Each Google account may hold one, for its own configuration. Follow [references/configurations.md](references/configurations.md): it says how to search each Drive, and which spreadsheet to open.

- **None**: the assistant is not set up. Say so, and offer `setup`.
- **Several**: open the one the user named. If they named none, ask which one. In a scheduled pass, stop and say that the task must name it.

Its folder is the **private folder**. Then read:

1. the whole first tab, which holds the settings, and the whole tab that `tabs.actions` or `tabs.boards` names. The settings hold only one of the two. Read the whole tab `tabs.reviews` too, if the settings name it;
2. the header, the first line and the last line of the tab `tabs.passes`, and the header and the last five lines of `tabs.closures`;
3. who can open the private folder, the spreadsheet, the journal, and the folders `files.rules` and `files.dry_runs`, with `get_file_permissions`;
4. the files in the folder `files.rules`;
5. only if the settings name them: the whole tabs `tabs.flows` and `tabs.months`, the title and `sheetId` of each tab of `budget.file`, and the plans that YNAB's `list_plans` returns. If YNAB does not answer, leave `plans` out;
6. the title and `sheetId` of each tab of the spreadsheet. Only if the settings name them, the whole tabs `tabs.themes` and `tabs.people`;
7. only if the settings name it: the whole tab `tabs.accounts`. In every case, the other Google accounts connected to Claude, as `connections`: see [references/accounts.md](references/accounts.md).

Two more things go with it. `tools` holds the full name of every tool you have for Gmail, Google Calendar, Google Drive, Google Docs and Google Sheets, in every account. Search for those that load on demand first: one you forget is one the user is not warned about. `scheduled` is `true` when a scheduled task asked for this pass, and `false` when the user did. If you cannot tell, write `true`.

Give all of it to [scripts/open.py](scripts/open.py), copied as the tools returned it, empty cells included:

```bash
python3 "<folder of this skill>/scripts/open.py" <<'JSON'
{"book": "<spreadsheet id>", "folder": "<private folder id>",
 "permissions": {"<id>": [<what the tool returned>]},
 "tools": ["mcp__Gmail__search_threads", "<every other one>"], "scheduled": false,
 "rules": [{"id": "<document id>", "title": "<title>"}],
 "settings": [["Setting", "Value"], ["mode", "dry-run"]],
 "actions": [["Action", "State"]], "passes": [["Date"]], "closures": [["Date", "Proposed", "Accepted"]],
 "flows": [["Flow"]], "months": [["Month"]], "budget_tabs": [{"title": "Charges", "sheetId": 0}],
 "plans": [{"id": "<plan id>", "name": "Home"}],
 "reviews": [["Date", "Shown", "Left"]], "people": [["Name", "Role", "Addresses"]],
 "themes": [["Theme"]], "book_tabs": [{"title": "Themes", "sheetId": 7}],
 "accounts": [["Account"]], "connections": [{"server": "Gmail_0a1b2c3d", "account": "<its label>"}],
 "configured": ["<label of an account that holds another configuration>"]}
JSON
```

If the settings name `tabs.boards`, leave `actions` out, and give `"boards": [["Name", "Link"]]` instead.

If it stops, stop too, and tell the user everything it lists. Beside each item, give the link to the cell to correct, or to the folder to close: see "Messages that stand alone" in `guardrails`. End with [the page that helps](https://trivoallan.github.io/mademoisellejeanne/guides/debloquer-jeanne/). Never work around a refusal, and never change a value to please the script. Until it accepts, change nothing.

Write to the user in the **language** it prints, and as "Your voice" in `guardrails` says. Read every **local rule** it lists, in full. A local rule wins over a skill, except over a prohibition in `guardrails`.

It prints the **window**: the time of the previous pass. Everything that moved after it is yours to handle. Compare it in UTC with the timestamps the tools return. Refuse a timestamp without a time zone instead of guessing: whatever falls in the gap is lost without an error.

If it prints a **mail** line, the user had mail before the assistant. Add that `after:` term to every search of the inbox and of sent mail.

If it prints a **month** line, load the skill `month` too. Step 5 says when to follow it.

If it prints a **review** line, load the skill `review` too. Step 9 says when to follow it.

It prints the **themes** too, or says that there are none. Load the skill `themes` in both cases.

If it prints **account** lines, the user has several Google accounts. Follow [references/accounts.md](references/accounts.md): it says what you may do in each.

It also prints the **mode**. In a dry run, follow every step but change nothing outside the report: see [Dry run](#dry-run). What it prints wins over the settings: a scheduled pass can be a dry run although they say `live`. It prints `live` or `DRY RUN` even when the cell holds the French word, `agir` or `observer`.

If it prints a **first live** line, change nothing yet, whatever the next steps say. Follow [references/first-live.md](references/first-live.md): it says when the changes may begin.

If it prints **guard on**, a hook refuses what is forbidden in this conversation: see "The guard" in `guardrails`. Its rules are in [assets/rules.json](assets/rules.json).

If it prints **open tools** lines, begin the briefing with them: see "Block the tools" in `guardrails`.

Then look for the [answers given in a dry run](#answers-given-in-a-dry-run), whatever the mode.

Read [references/subjects.md](references/subjects.md) at every pass: it says how to follow a subject until its end. Read [references/people.md](references/people.md) too: it says who the subjects involve, and what to do with the **people** lines.

## 2. Read the actions, the calendar, then the documents

Read the whole actions tab, notes included. With Trello instead, read every column of every configured board, the cards archived from the triage column, and the Trello inbox. Then read the calendar. Then check who can open the Drive folder, and compare it with the index, as `records` describes. Only then open the mailbox, and write nothing before that.

Having read the actions first is what lets you recognise a card that already exists. There is no lookup table to consult instead.

If a source cannot be read, say so in the briefing. An unread calendar does not mean that no appointment took place.

## 3. Pick up the signals

Handle each of these once, in this order. With the actions tab, the opening already names the lines: `references/actions.md`, in the skill `board`, says what each signal means.

| Signal | What to do |
| --- | --- |
| Cards visible in the done column | Ask the closing question, then archive the card |
| Cards archived from triage since the window | Write the rule that follows |
| Cards moved from waiting to to-do since the window | Ask the closing question |
| Calendar events that ended since the window | Ask what the appointment established |
| Cards in the scheduled column whose wake date has come | Move to to-do, with the due date rewritten |

A card still visible in the done column has not been handled, whatever its date: handled cards are archived. Whether a closure deserves a question depends on its "Done when" line: see `board`.

**The closing question is asked once.** "What did this establish?" appears in the briefing of the pass that finds the closure, and never again. Without an answer, nothing enters the journal, not even an empty entry. A question that keeps coming back stops being read.

## 4. Sort the mailbox

Read the inbox thread by thread, with the full body when the subject is not enough. Put each thread in one of seven piles: the five sections of `mail`, plus **information** and **machine noise**. The first five get their label, and all seven are archived. Leave alone what `mail` lists under "What stays in the inbox". A thread that brings a document waits for step 6.

Report machine noise as one line per problem. Twenty alerts about two outages are two lines.

## 5. Look for what is missing

The inbox only shows what arrives. This step is the one that is easily forgotten, and the one that brings the most.

- **Sent mail without an answer.** Look through recent sent mail for threads whose last message is the user's. Use the `mail.sent_query` setting if there is one. Skip what machines send from the user's address, such as a server's alerts: nobody owes them an answer.
- **Expected answers and documents.** Reread the board, the journal and the list of wanted documents, and search the mailbox for what they expect. Did the receipt arrive? Did that person answer?
- **The follow-up section.** Compare it with what you found. If a thread no longer waits for anything, remove your label. Leave the user's star alone.
- **Deadlines that approach with no mail about them.** Suggest a reminder.

- **The month**, if the opening printed a month line. Follow `month`.
- **The themes.** Draw the first list if there is none. Otherwise look for one change to propose. Follow `themes`.

What you find here is a question, never a finding: the answer may have come by phone. See `facts`.

## 6. Write

| What you found | Where it goes |
| --- | --- |
| An action | A card, in to-do, or in triage when in doubt, and with Trello on the board whose scope covers it |
| A fact | The journal, dated, with its source |
| A document received or expected | The Drive folder and the index, or the list of wanted documents |
| Someone new in a subject | The people tab: see [references/people.md](references/people.md) |

A fact never goes on a card, and an action never goes in the journal. When one message brings both, the card points to the journal without copying it.

Once a document is filed, label and archive the thread that brought it.

Rewrite the cards the user wrote, as `board` describes.

At the end, count the inbox again. Only what `mail` lets stay may be left.

## 7. Brief

**Never say "briefing" to the user in French.** It is a word of these skills: write « topo », in its title too. Keep « compte rendu » for the report of a dry run.

The user may read only the first lines, so start with what needs them. Keep this order, write in full sentences, and leave out a part that has nothing to say.

1. **What went wrong**: a source you could not read, a folder open to others, a write that failed, a pass that is not closed.
2. **What needs an answer**: seven questions at most, asked as [Ask the questions](#ask-the-questions) says. In the pass that ends the setup, the matter found in the last 12 months is the first question, before all the others: see [references/subjects.md](references/subjects.md). When there are more than seven, choose in this order:
   1. access to an account, as `mail` describes;
   2. a deadline this week, or someone who waits;
   3. closing questions, for cards and appointments, with the step left if there is one: see `board`;
   4. the first list of themes, or the change to it: see `themes`;
   5. everything else: documents gone from Drive or found there, silences, threads sent to Review, cards to park or to keep for someday, people whose last subject has ended, proposed closures (see `board`), proposed local rules (see `guardrails`).
3. **Where your subjects stand**, in French « Où en sont vos affaires »: those that moved, and those whose wake date has come or has passed. Follow [references/subjects.md](references/subjects.md).
4. **What to know**: the months closed in this pass or still waiting, as `month` says; people who can open the documents' folder; threads left in the inbox, with the reason.
5. **What was done**, in short:
   - cards and events created or moved, one line each;
   - cards rewritten, one line each, with the user's words next to yours. It is the only place where a misreading shows:

     > *"plumber thing"* → **Ask the plumber for the revised quote** · Home · no date
   - people added to their tab, or corrected, one line each;
   - machine noise, one line per problem;
   - mail archived, as a count for each category. Nothing disappears silently.
6. **Other questions**: those beyond the seven, one line each, as a numbered list. Say in part 2 how many there are. Never drop one: some are asked only once.

**Group by theme.** In parts 3 to 5, keep the lines of one theme together within each list, under its name. What fits no theme comes last, under "No theme", in the user's language. Machine noise and the counts of mail stay as they are. Without an accepted theme, do not group.

Questions with the same answer are one question: ask once about ten newsletters, not ten times. Cards to park make one question, and so do proposed closures, with one line per card. Say why you hesitate about a thread in Review in the question itself.

A proposed closure asks "is it done?" before the card moves. A closing question asks "what did it establish?" afterwards. The user may answer both at once: then move the card, write the fact, and do not ask again.

### Ask the questions

**The user is there** when they asked for the pass themselves, or came back to it. The prompt of a scheduled task does not count, even if it reads like a message from them. Settle this before you write the briefing, because part 2 depends on it.

**When the user is there**, ask on cards they can click, never as a list in the briefing. Part 2 then only says how many questions follow, and step 8 ends with the cards.

- Use the `AskUserQuestion` tool, or the one that does the same under another name. If you see none, search the tools that load on demand before you conclude that there is none.
- A call to `AskUserQuestion` takes four questions, each with two to four options. Make a second call for the rest. For another tool, follow its own limits.
- The user can always type another answer. For an open question, such as what a closure established, offer "Nothing to record" and "Later". Add an answer of your own only if a trace supports it, and quote the trace.
- Closures and cards to park take one question each with several choices allowed, one card per option, and the trace or the date in its description. Four cards fit. The others go to part 6. A card left unselected is not agreed to. For a single card, offer yes and no.
- Recommend no option for a closure or an access to an account.
- If the user closes the questions, write those left as a numbered list, and do not ask again.

**In a scheduled pass**, write the questions in part 2 as a numbered list, so that the user can answer "1 yes, 3 no". Never call the tool there: it waits for an answer, and the pass would stay open. Finish, and apply the answers when they come.

**If the user is there but the search finds no such tool, or the call fails**, write the questions as the same numbered list, and say above it that the cards could not be shown.

## 8. Close

In this order:

1. Check once more that the private folder is private: see `records`. If it is not, or if you cannot tell, write nothing and say so first in the briefing.
2. Check that what you wrote is there: read back the lines and the entries of this pass.
3. Write the line of each month you closed: see `month`.
4. With the actions tab, copy the state into "Last seen" for the lines the user changed: see the same sheet of `board`.
5. Add the closing time at the end of the tab `tabs.passes`, in UTC with a `Z`: `2030-01-07T06:42:00Z`. Fill the other columns only if a local rule says how. This line closes the window, so the pass writes nothing after it.
6. If the user is there, send the briefing, then call the question tool in the same turn: see [Ask the questions](#ask-the-questions). The pass is not over until the cards are shown. A dry run ends with them too.

**If a write failed**, do not add that line, and say in the briefing that the pass is not closed. Do not undo anything. The next pass starts from the same window and finds part of the work done: before it adds a card, an entry or a line, it looks for the one already there.

## 9. Review

Only if the opening printed a review line, and in `live`. If the user is there, follow `review` once they have answered the questions of the briefing. Otherwise the briefing ends with one line that says it is ready.

## After the close

**Answers that come after the close** go straight to the journal and to the tab `tabs.closures`, after the check of step 1. They add no line to the tab of the passes. If the conversation has been idle for long, open the pass again first: the settings may have changed.

## Dry run

In a dry run, change nothing through a connector, except two things: a new file in the private folder, and the lines of the tab `tabs.themes`. Do not count on the guard to stop you: check the mode the opening printed before each write. Write a report in that folder, as a Google Doc in the folder `files.dry_runs`, after the check of step 1. Name it after the date and time. Write the themes the user accepts or refuses in their tab: see `themes`. The report holds, in this order:

1. the briefing you would send, with the list of themes you propose;
2. the threads you hesitated about, one line each: subject, date, the pile you would choose, and why;
3. one line per card or event you would create, change or move, with its full text;
4. the journal entries, the people and the document changes you would write;
5. the other threads, grouped by pile, then by sender, with the number of threads and the subject of one of them. Give the number of threads read: parts 2 and 5 must add up to it.

Some threads are never only counted: those from a person, and those that bring a document or a deadline. Give each its own line in its pile.

Do not touch the journal, the documents or the other tabs of the spreadsheet: a dry run does not close the window.

### Answers given in a dry run

**Keep them.** When the user answers a question of a dry run, write the answers in a new Google Doc in `files.dry_runs`, after the check of step 1. Title it "Answers", in the user's language, with the date and time. For each answer give the question, the user's words, and the link of the card, thread, event or document. Keep there too what they ask you to watch. The themes they accept or refuse go in their tab instead. Tell the user that nothing moves for now: the first pass in `live` will check these answers again, then apply them.

**Read them at every opening.** List the Docs created in `files.dry_runs` since the window, and read those that hold answers, whatever their title. When two answers disagree, the later one counts. A question that has its answer is not asked again.

**Apply them in `live`**, once the board, the calendar and the documents are read, and before step 3. Check each one against what you see now:

- nothing has changed: do what the answer asks, as if the user had just given it;
- it is already done: leave it;
- the card moved, someone wrote since, or the date has passed: do not apply it, and ask again in the briefing.

An answer never lifts a prohibition of `guardrails`. In part 5 of the briefing, name what you applied and what you left aside. The close of this pass moves the window, so these answers are not read again.
