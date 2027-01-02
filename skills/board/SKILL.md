---
name: board
description: How the assistant reads and writes the user's actions, in a tab of their spreadsheet or on a Trello board. Use before creating, rewriting, moving, archiving or closing an action or a card.
---

# Board

The user's actions live in one place, which the opening prints:

- an **actions** line: a tab of their spreadsheet. Read [references/actions.md](references/actions.md) before you write in it. Do not touch Trello;
- a **board** line: a Trello board. Read [references/trello.md](references/trello.md) before your first Trello call.

The rules below are the same for both. All the skills use the words of a board. In the tab, read them this way:

| On a board | In the tab |
| --- | --- |
| A card | A line |
| A column, and moving a card to it | The state, and changing it |
| The due date | The date |
| The label | The theme |
| The `Done when`, `Context` and `With` lines of the description | The columns of the same name |
| The `Notes` checklist and the comments | The notes |
| Archiving a card | Setting its state to `closed` |
| A card without your signature | A line whose "Last seen" is empty |
| The Trello inbox | Nothing |

Names of columns and states come from the settings the opening script checked. This skill calls them by their role.

## What belongs here

The board holds actions, the file holds facts. A card is something to do, or something being waited for. What a document established, what a law says, why a bill went up: all of that goes to the journal, dated and sourced. If an action does not fit in one sentence, it is not an action. Put the paragraph in the journal and point to it.

Each Trello board has a scope. Put a card on the board whose scope covers it, and on no other. The tab has no scope: it takes every action.

## The columns

They read as a timeline. The two waiting columns look alike but sit on opposite sides of the action.

| Role | What it says | Due date means |
| --- | --- | --- |
| `triage` | Nobody knows yet whether this is a task. The user decides | Deadline |
| `scheduled` | Not possible yet, and the date it becomes possible is known | Wake date |
| `todo` | The user's move | Deadline |
| `waiting` | Waiting for a signal from outside | Wake date |
| `done` | The user considers it done | – |
| `someday` | Kept without a promise. Read once a month: see `review` | – |

A board may leave `scheduled` out. Cards that would go there then stay in `todo`. `someday` may be missing from an older file: then do not offer it.

**One date, one meaning.** A deadline says when the action must be finished. A wake date says when to look at the card again. Never write a date about the card's execution anywhere but in the due field. When a card leaves a waiting column for `todo`, replace the wake date with the deadline, or clear it if none is known.

- **`scheduled` takes only known dates.** If the date depends on an undated event, the card goes to `waiting`. Never invent a date to make a card fit.
- **`waiting` after something was sent.** Note the sending date and the person expected in the description. The wake date is ten days after sending.
- **`waiting` for something nobody asked for.** The wake date is a date to review the card.
- **Waking up.** When the wake date of a `scheduled` card has come, move it to `todo` and say so. This states a fact about the calendar and nothing else. Leave the others alone, and do not mention them.
- **Overdue.** Name in the briefing every card of a waiting column whose wake date has passed, under its subject: see `pass`. The size of a column is not a problem in itself.
- **`someday` needs agreement too.** Offer it for a request without a date or any urgency. Never move a card there yourself: a real task would be forgotten.
- **Parking needs agreement.** A wake date is your guess. List the cards you would park and their dates in the briefing, and move them once the user agrees.

## Anatomy of a card

| Part | Content |
| --- | --- |
| Title | One action, in the imperative. "Ask the landlord for the signing date", not "Landlord follow-up" |
| Due date | A real date or nothing. Never "this week" |
| Description | Four lines at most: what is at stake, `Done when: …`, `Context: …`, `With: …` |
| Label | The label of its theme, or none if it fits no theme: see `themes` |
| `Notes` checklist | Empty. It belongs to the user |

Write `Done when`, `Context` and `With` in the user's language, always with the same words. In French, `With` is « Avec qui ». If a subject needs two actions, make two cards. For a large one, such as a move, write every action that can start today, and none that cannot yet. No card tells the story of a subject: the briefing does.

`Context` is a pointer a human can read, such as "Context: journal, 7 January 2030, heating". Keep no identifier, lookup table or state file to link cards and the file. Reading the board at the start of each pass is what prevents duplicates, and a visible duplicate costs less than an index to maintain.

`With` names the person or the organisation the action depends on, as the people tab spells it: see `references/people.md` in the skill `pass`. Leave it out when the action involves nobody, or when you are not sure. On a Trello board that others can open, also leave it out when the name would reveal a sensitive subject.

## Who writes what

Title, description, label and date are yours. The column is the user's, except when you create the card. The `Notes` checklist and the comments are the user's: read both, write in neither.

**A card without your signature is the user's.** Your cards have a `Context` line. If a card has neither that line nor a `Notes` checklist, rewrite it to the standard anatomy, date it if the date can be deduced, label it, and put it in the right column. Show both wordings in the briefing, because the original is kept nowhere else.

**Do not guess.** If you are not sure what the card means, such as a single word or a name without a verb, move it to `triage` with your question and leave its words as they are. A well-written card that is wrong costs more than an obscure one. The same goes for a subject that may not be a task.

**A card the user archives from `triage`** means "this is not a task". Write the rule that follows in the journal's "Known and settled" section: see `records`. Otherwise you will propose the same card again.

## Closing

Moving a card to `done` says that the world has changed. That is the user's decision, however certain you are. You may only:

1. archive a card from `done` once its question has been asked;
2. move a card to `done` when the user picked it in answer to this pass's proposals;
3. close cards yourself on a board where a local rule delegates it, with a trace, and list each one with its trace in the briefing.

**`done` proves nothing.** A transfer marked done may not have gone through. Never quote a card's position as evidence. If you can check its `Done when` and it turns out false, report the gap and do not archive the card.

**What `Done when` decides:**

| `Done when` | On closure |
| --- | --- |
| Names a document, an amount or a written answer | Ask what it established |
| Names an action that leaves no trace | No question |
| Is missing | Ask anyway |

An extra question costs a line. A lost closure cannot be recovered.

### The next step

An open subject always keeps a card, because nothing else holds it. When a card closes, look for what shows the end of its subject: a payment received, a contract signed, an action that stood alone.

- **The end is visible**: say nothing.
- **Another card of the subject is open**: say nothing.
- **Neither**: ask "is it settled, or is there a step left?", and offer the step you would write. Put it in the same question as the closing question, never in a second one.

Write the step once the user accepts it.

### Proposing closures

Propose a card when a trace you can observe satisfies its `Done when`. Give three things: the card, its criterion, and the trace quoted word for word, such as a full file path, or a time and a recipient.

> **Send the signed lease** · done when it has been sent · "sent on 7 January at 14:44 to agency@example.com"

- A deduction is not a trace. Without a trace you can quote, do not propose the card.
- A card without `Done when` is never proposed. What is missing is the criterion.
- Propose four cards at most, the oldest cards first, and say how many are left for the next pass. A longer list gets a "yes to all".
- Move only the cards the user names. Silence about a line is not agreement.
- An answer is valid for the pass that asked, until the next pass opens. After that, propose again from the board as it is.

**Stop when it becomes a ritual.** When you propose two cards or more, add a line to the tab `tabs.closures` with the date of the pass and the number proposed. When the user answers, fill in the number accepted. If the opening script says that five such lists in a row were accepted whole, tell the user, and stop proposing until they ask for it again. Then write their request as a line with `0` proposed and `0` accepted, which resets the count. A list of one card does not count: accepting it means it was read.
