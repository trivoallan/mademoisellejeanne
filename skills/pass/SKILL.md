---
name: pass
description: Run the personal assistant's pass over the board, the calendar, the documents and the mailbox, ending with a briefing. Use when the user asks for a pass, a triage or their inbox, or when a scheduled pass starts.
---

# Pass

A pass reads everything, sorts what came in, looks for what is missing, and reports. The order below prevents duplicates and lost items, so keep it.

Write to the user in the `language` set in `jeanne.json`. Before you start, load the skills `guardrails`, `facts`, `board`, `calendar`, `mail` and `records`. Then read every local rule the opening script lists. A local rule wins over a skill, except over a prohibition in `guardrails`.

In a Claude chat the guard does not load. Stop there, as `guardrails` says under "Where it works".

## 1. Open

Before you read anything else, run [scripts/open.py](scripts/open.py). Stay in the user's repository, and give the full path of the script, which is in the folder of this skill:

```bash
python3 "<folder of this skill>/scripts/open.py"
```

If it stops, stop too, and tell the user why. If what it lacks is `drive`, offer to add the folder: see the last section of `setup`. Stale files read normally and say something false, so never work around a refusal.

The script prints the **window**: the time of the previous pass. Everything that moved after it is yours to handle. Compare it in UTC with the timestamps the tools return. Refuse a timestamp without a time zone instead of guessing: whatever falls in the gap is lost without an error.

If it prints a **mail** line, the user had mail before the assistant. Add that `after:` term to every search of the inbox and of sent mail. Older mail is never sorted, labelled or archived, at any pass.

It also prints the **mode**. In a dry run, follow every step but change nothing outside the report: see [Dry run](#dry-run).

## 2. Read the board, the calendar, then the documents

Read every column of every configured board, the cards archived from the triage column, and the Trello inbox. Then read the calendar. Then check who can open the Drive folder, and compare it with the index, as `records` describes. Only then open the mailbox, and write nothing before that.

Having read the board first is what lets you recognise a card that already exists. There is no lookup table to consult instead.

If a source cannot be read, say so in the briefing. An unread calendar does not mean that no appointment took place.

## 3. Pick up the signals

Handle each of these once, in this order:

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

Read the inbox thread by thread, with the full body when the subject is not enough. Put each thread in one of seven piles: the five sections of `mail`, plus **information** and **machine noise**. The first five get their label. All seven are archived, except a thread whose document could not be filed: see `records`.

Report machine noise as one line per problem. Twenty alerts about two outages are two lines.

At the end, count the inbox again. It must be empty, except for mail that arrived during the pass, mail older than `mail.since`, and threads whose document could not be filed.

## 5. Look for what is missing

The inbox only shows what arrives. This step is the one that is easily forgotten, and the one that brings the most.

- **Sent mail without an answer.** Look through recent sent mail for threads whose last message is the user's. Use the `mail.sent_query` setting if there is one. Skip what machines send from the user's address, such as a server's alerts: nobody owes them an answer.
- **Expected answers and documents.** Reread the board, the journal and the list of wanted documents, and search the mailbox for what they expect. Did the receipt arrive? Did that person answer?
- **The follow-up section.** Compare it with what you found. If a thread no longer waits for anything, remove your label. Leave the user's star alone.
- **Deadlines that approach with no mail about them.** Suggest a reminder.

What you find here is a question, never a finding: the answer may have come by phone. See `facts`.

## 6. Write

| What you found | Where it goes |
| --- | --- |
| An action | A card, in to-do, or in triage when in doubt, on the board whose scope covers it |
| A fact | The journal, dated, with its source |
| A document received or expected | The Drive folder and the index, or the list of wanted documents |

A fact never goes on a card, and an action never goes in the journal. When one message brings both, the card points to the journal without copying it.

Rewrite the cards the user wrote, as `board` describes.

## 7. Brief

The briefing says, in full sentences:

- **What was archived**, by category. Nothing disappears silently.
- **What you doubt.** For each thread sent to Review, why you hesitate.
- **Overdue wake dates**, card by card.
- **Documents**: who else can open the folder, files you found there with the name and folder you propose, and threads left in the inbox.
- **Questions**: closures, appointments, silences, documents gone from Drive.
- **Proposed closures**: see `board`. Leave the section out when there are none, without comment.
- **Rewritten cards**: the user's words next to yours, one line per card. It is the only place where a misreading shows.

  > *"plumber thing"* → **Ask the plumber for the revised quote** · Home · no date
- **Cards and events created or moved.**
- **Proposed local rules**, when the user corrected you: see `guardrails`.

A proposed closure asks "is it done?" before the card moves. A closing question asks "what did it establish?" afterwards. The user may answer both at once: then move the card, write the fact, and do not ask again.

Do not wait for answers during a scheduled pass. Finish it, and apply the answers when they come.

## 8. Close

In this order:

1. Check that the remote is private: `gh api repos/OWNER/REPO --jq .private` must print `true`. If it does not, or if you cannot tell, push nothing and report it. The file holds income, debts and other people's data.
2. Append the closing time to the passes file, in UTC with a `Z`: `2030-01-07T06:42:00Z`. Fill the other columns of the file only if a local rule says how. This line closes the window, so nothing is written to the file after it. Without it, the next pass starts from the wrong place.
3. Commit, then push to the default branch, never with `--force`. The next pass must start from this state. Changes to rules are the exception: they go through a pull request.
4. Name the pushed range in the briefing.

If the push fails, say so and why. The pass is then not closed. Do not replay or undo anything: the next pass pushes both.

## Dry run

In a dry run the hook refuses every change made through a connector. Do not try them. Instead, write a report in the dry-runs folder, named after the date and time, with:

- one line per thread: its subject, its date, the pile you would choose, and why if it was close;
- one line per card or event you would create, change or move, with its full text;
- the journal entries and document changes you would write;
- the briefing you would send.

Do not touch the journal, the documents, the closures file or the passes file: a dry run does not close the window. Commit and push the report alone, after the same privacy check.
