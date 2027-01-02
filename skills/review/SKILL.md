---
name: review
description: How the assistant runs the user's weekly review of what no longer moves, and rereads what they keep for someday. Use when the opening of a pass prints a review line, or when the user asks for their review.
---

# Weekly review

The briefing says what moves. The review says what no longer does. It reads every open matter, and shows only those that sleep. It follows a pass in `live`, once a week, on the day `review.day` names, or Friday.

It needs the user, because every matter ends with their choice. Never run it without them, and never decide for them.

## When it is due

The opening prints a `review` line. Without one, do nothing from this skill.

| The line says | What to do |
| --- | --- |
| `not set up` | See [Set it up](#set-it-up) |
| `not started` | In `live`, write a first line in the tab `tabs.reviews`: today's date, and two empty cells. Nothing else: the first review comes on its day |
| `due`, and the user is there | Run it after the briefing and its questions, in the same conversation |
| `due`, and the user is not there | End the briefing with one line: the review is ready, and they start it with the word "review", in their language. Ask nothing |

A review that was skipped stays due, so this line comes back in each briefing until it is made. Write it once per briefing. Two missed reviews make one.

**When the user asks for it** on another day, or answers the line later, open again as step 1 of `pass` says, with `"review": true`. The matters may have moved since. Do not run a whole pass for it. In a dry run, say that the review starts in `live`.

## What sleeps

With the actions tab, the opening lists the lines to look at, the longest asleep first. With Trello, it gives the dates, and you find the cards: take their last change from the board's `list_activity`.

Each is only a candidate. Look for its last trace in the mail, the calendar, the journal and the documents. Something that moved within two weeks does not sleep: count it with the rest.

- **No trace for two weeks**: it sleeps, unless it has a date within two months. A date already past does not keep it awake.
- **A far date**, beyond two months: it is checked at the first review of the month only. The question is whether the date still holds.
- **An open matter without an action**: look at the last three months of the journal and the follow-up section of the mail. If the traces show that something is left to do and no action holds it, show it, with the action you propose.

Leave out what the briefing of this pass already asked about. Join the actions of one matter in one card.

## Write it

Keep this order. Start with a few lines, and put the rest on the cards.

1. **The count**, in two sentences: how many matters are open, how many sleep, and that the others move or have a date. Say how many far dates are to check, if there are any.
2. **What to prepare**: the appointments and deadlines of the next two weeks that need something first, such as a paper to find. Leave out those that need nothing.
3. **The cards**, one per matter, the longest asleep first. Show seven at most, as "Ask the questions" says in the skill `pass`. Do not list them before.
4. **"Shall we go on?"** if some are left, with their number. Yes brings seven more.
5. **What they keep for someday**, at the first review of the month.
6. **The result**, in one line each: how many go on, wait, are kept for someday, or are closed. Give the day of the next review.

Each question opens with the last trace and its date, then asks. **A silence is a question**: see `facts`. Offer four answers:

| Answer | What you do |
| --- | --- |
| The action you propose, such as a reminder | Write the draft or the action. You never send it |
| Wait until a date you name | Set the wake date in a waiting column. Choose a date that suits the matter, never one of routine |
| Keep for someday | Move it there, without a date |
| Drop it | Close its cards, and record the decision in "Known and settled" |

For a far date, the first answer keeps it. If the settings name no someday state or column, leave that answer out.

Apply what the user chose, and nothing more. An unanswered card changes nothing, and comes back next week.

## Someday

`someday` holds what the user wants to keep without a promise, such as learning the piano. It has no date, and it is never late.

- **It enters with their agreement.** Offer it when a request has neither a date nor any urgency. They may also write the state themselves.
- **It is read once a month.** List what it holds in one question with several choices allowed: which ones to start? Use several questions if there are more than four. Silence means not now. These questions come on top of the seven.
- **It starts as an action.** When they pick one, propose its first action, rewrite the line, and move it to `todo`.
- **After six months**, ask once whether they keep it. If they do, record it in "Known and settled", and read that section before you ask. If they do not, close it.

In what you write, call it "someday" in the user's language, never "ideas": a mail section has that name. In French, the gesture is « remettre à plus tard ». A new state or column is « plus tard ». An existing one keeps the word the settings or the boards tab give, until the user asks to change it.

## End it

Add a line to the tab `tabs.reviews`: today's date, the number of matters shown, and the number left for next time. Write `0` if nothing slept: an empty cell would not count as a review. Look first for the line already there.

Write it when the user has answered, or stops on the way. If they close the first cards without an answer, write nothing: the review stays due. This line does not touch the window of the pass.

## Set it up

The spreadsheet is older than the review. In `live`, do this during step 6 of the pass, and say so in the briefing. In a dry run, only announce it. The review starts at the next opening. Use the headers and the words of `assets/draft.json` in the skill `setup`, put in the user's language.

1. **With the actions tab**, check that its column J is empty. If it holds something of the user's, stop and ask them to move it, with the link to the column. Write "Moved on" as its header. Leave the lines as they are: until one moves, its creation date stands in.
2. **Still with the actions tab**, add the setting `actions.someday`, with a word no other state has.
3. **With Trello**, write the name of the someday column in column I of the boards tab, with its header. The next opening prints it. Create that list on the board if it is not there, after the others.
4. **Last**, add the reviews tab with its header, then the setting `tabs.reviews`.

If the user does not want a weekly review, they remove the line `tabs.reviews` from the settings: give the link to it. Record their decision in "Known and settled", and do not offer to set it up again. Read that section before you start.

If a write is refused because the tab is too narrow, ask the user to add a column on its right, with the link to the tab. Go on at the next pass.
