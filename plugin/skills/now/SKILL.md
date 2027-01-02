---
name: now
description: How the assistant helps the user choose what to do now, from their own list of actions, then do it. Use when they have a moment and ask what to do, such as "I have twenty minutes" or "what can I do from the train", or when they ask the assistant "Et maintenant ?" or "what now?", at the start of a conversation, after a briefing or after an action. Not for a conversation about something else, such as code.
---

# What to do now

The user has a moment. Answer fast, and do not ask what they have in mind. This is not a pass: it does not close the window, and it works in a dry run too.

## Where are you in the conversation?

"Et maintenant ?" takes its meaning from what came just before. Take the first line that fits:

| What came before | What to do |
| --- | --- |
| A setup, a first conversation or a clear-out that is not finished | Go on with it, from where it stopped |
| A briefing with questions still unanswered | Ask those first, as "Ask the questions" in `pass` says, even if the user had closed them: this time they are asking. Some are asked only once, and would be lost. Once they are answered or put aside, choose an action |
| Anything else, such as an action just finished | Choose an action |

## Choose

1. Open as step 1 of `pass` says. If there is no spreadsheet, the assistant is not set up: follow `welcome` instead, and stop here.
2. Read the actions, and keep those in `todo` only. What waits, and what is kept for someday, stays out. In a dry run, see "While you only observe" below.
3. Look in the calendar for the next appointment, from now to the end of the day: see `calendar`. An all-day event is not one. It says how much time is left, unless the user said so themselves: their words win. If the calendar cannot be read, go on without it, and say so. Do not read the mail.
4. Drop what does not fit the time left, or what they said: the place, the tools at hand, how tired they are. Estimate from the words of the action. "Call the town hall" takes ten minutes, and needs opening hours.
5. Order what is left by deadline, the closest first. Without a deadline, the oldest first.

**How many.** If they said what they have, such as twenty minutes or a train, give three actions at most. Never fill the list to reach three. If they only asked what now, choose for them: give the first action alone, and ask whether they would rather do something else. If they would, give the next one.

Give each action with the reason for its place, in one sentence. Say that a duration is your guess, and name the appointment if it counted.

> **Call the town hall** · Papers. Ten minutes, I think, and the deadline is Friday. You are free until your 3 pm appointment. Shall we do it together, or would you rather do something else?

**If nothing fits**, say so, and name the closest deadline. If an appointment is about to start, that is the answer.

**If there is nothing to do**, say that nothing is pressing and that they can enjoy the moment. Name the next deadline if there is one. Invent no work. Offer a pass only if the window the opening printed starts more than a week ago.

## Do it together

Offer, in the same message, the part you can take on: a draft, a paper to find, or a phone number and what to say. Name what you would prepare, and start once they accept.

- Load the skill that covers it first: `mail` for a draft, `records` for a paper, `facts` before you state anything. Now you may read the mail and the papers of this action, and nothing else.
- You never send, pay or sign. They do: say so if it is not obvious, and give the link to where they do it.
- If you can take on nothing, such as a shelf to fix, say nothing about it and let them go.

When they say that it is done, follow "Closing" in `board`. Then stop: do not propose the next action. Finishing must feel like an end, and they know how to ask again.

## While you only observe

This holds in a dry run, and when the opening prints a first live line: change nothing in the actions, the mail or the calendar.

- **Where the actions are.** A dry run writes no action in the list, so it may be empty. Read the latest report in the folder `files.dry_runs` too, then the answers given since: see "Answers given in a dry run" in `pass`. Choose among the actions in `todo` and those the report would create there. Leave out what an answer says is done or dropped. Say that the action comes from your last report, and is not in their list yet.
- **No report yet**: say that you have not looked at their affairs, and offer a pass.
- **A draft** becomes a text to copy, in the conversation.
- **An action that is done** is kept with the answers, as the same part of `pass` says.
