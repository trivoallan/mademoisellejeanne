---
name: month
description: How the assistant closes the month that ended and prepares the one that begins, with an optional budget in YNAB or Google Sheets. Use when the opening of a pass prints a month line, when the user asks to close a month, or when they say that their budget is entered.
---

# Month

The first pass after a month ends does more than an ordinary one. It checks that everything due that month is in the file, and lists what the new month brings. The opening script says so with lines that start with `month`. Without such a line, do nothing from this skill.

This step is part of a pass, and follows its rules, its mode and its close. If the user asks for it in a new conversation, follow the first step of `pass` before anything else.

## Two tabs of the spreadsheet

**The flows**, in the tab `tabs.flows`: one line for everything that comes back, such as a rent, a salary, a loan or a subscription.

| Column | What it holds |
| --- | --- |
| Flow | Its name |
| Document | The document it brings, such as a payslip. Empty if there is none |
| Document due | The months when the document is expected |
| Payment due | The months when the money moves |
| Amount | The last known amount, with a minus sign when it is paid |
| Source | The document the line comes from, or "said by the user" with the date |
| Budget cell | The cell of the budget that takes the amount. Only the user fills it in |
| Budget label | The text in the first column of that line of the budget |

The two due columns hold `monthly`, `never`, `unknown`, or the numbers of the months, such as `1 4 7 10`. These words stay in English, like `live`. The two often differ: a yearly tax notice may be paid in ten instalments. Taking one for the other would claim documents that do not exist, or miss payments.

**The months**, in the tab `tabs.months`: one line per closed month.

| Column | What it holds |
| --- | --- |
| Month | `2030-01` |
| Closed on | The date of the pass |
| Found | How many facts, missing documents and cards this step brought |
| Still missing | What the month waits for, in words. Empty when it waits for nothing |

## Set it up

- **The two settings are missing.** The spreadsheet is older than this step. In `live`, add the two tabs, each with its header, then the lines `tabs.flows` and `tabs.months` in the settings. Say so in the briefing. The step starts at the next opening. In a dry run, only announce it.
- **No flow is listed.** Draw a list from the series of the index, the journal and the mail of the last three months. Propose it in the briefing, one line per flow, with its source. Write only the lines the user accepts.
- **A new flow appears** later, such as a signed schedule: propose its line in the same way.

Never guess when something is due. Without a document or a word from the user, write `unknown`, and ask once. A target amount is not a schedule.

## Close a month

Close each month the script names on its own, the oldest first. For each line it prints as due that month:

1. **A document due.** Look for it in the index, in Drive, then in the mail. If it is missing, list it as wanted: see `records`.
2. **A payment due.** Look for it in a statement of the file, or in YNAB if the settings name a plan. YNAB is what the user typed, not a statement: say which one you read. Without either, say once that payments were not checked. That does not keep the month waiting.
3. **The amounts.** Compare the document, the payment and the line of the tab. Write a difference in the journal as it is, with both figures and their sources. Never choose between them.

A missing document is never estimated, even for a rent that arrives every month. What did not fall due is neither claimed nor mentioned.

Something to enter in another tool is a card. Never write that it was entered before you have seen it.

Then write the line of the month. Under "Still missing", name each missing document, and "YNAB" when the settings name a plan. Write it just before the line that closes the pass, so that a failed pass does the month again. Before you add it, look for the one already there.

## Prepare the month that begins

List what falls due: the payments the script prints, and what the file has just brought, such as an accepted quote. Give each one its amount, its date if known, and its source. An amount without a document is **estimated**: say so, and say on what it rests. A forecast never enters the journal.

**If the settings name `budget.file`**, fill in the cells the user listed, and no other. Read [the budget file](references/budget.md) first.

## When the user says the budget is entered

Until they say so, an empty category in YNAB proves nothing: they may not have got there yet. When they do, even days later:

1. Follow the first step of `pass`, if this conversation has not opened one.
2. Read YNAB as [its sheet](references/ynab.md) says: the transactions of the month that ended, and the categories of the current one.
3. Keep a dated copy of that reading, one Google Doc per plan, in the private folder. YNAB changes, and a figure quoted without a copy can no longer be checked.
4. Compare the transactions with the month you closed, and the categories with your list. A due date without a category, or with too little in it, goes to the user as a card to create. Never shift money between categories on paper: that choice is theirs.
5. Write what you found in the journal, with a link to the copy. Then take "YNAB" out of "Still missing".

If YNAB does not answer, the month goes on waiting. Ask for no export.

## A month that still waits

When a document it waits for arrives, file it, compare its amount as above, and take its name out of "Still missing". If it corrects an estimate in the budget, write the cell again and say so. Do not claim the same document twice.

## In the briefing

**Say that the step ran.** Otherwise the user believes that the month was forgotten. In "What to know", before anything else, give one line to each month you closed in this pass: its name, what you compared, and what it still waits for. Say there too what the user can do to end the wait: file the missing document, or tell you that the budget is entered. For example:

> January is closed, with reservations. The five payments expected are in YNAB. It still waits for the January payslip, and for your word that February's budget is entered.

In the passes that follow, keep one shorter line for each month that still waits, with the date when it was closed.

Add no other section for the month. Put the details where they belong:

- missing documents, differences and unknown schedules are questions. Group those that call for the same answer;
- what falls due is something to know;
- each budget cell written is something done, with the value before, the value after and its source.

In a dry run all this goes in the report, and no month is closed.

If the script says that the last three months brought nothing, offer to stop. If the user agrees, they remove the lines `tabs.flows` and `tabs.months` from the settings. Write their decision in the journal, and do not offer to set up the step again.
