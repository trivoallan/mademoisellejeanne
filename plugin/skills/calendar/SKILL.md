---
name: calendar
description: How the assistant reads and writes the user's calendar. Use before creating or changing an event, or drawing anything from a past one.
---

# Calendar

Read [references/google-calendar.md](references/google-calendar.md) before your first calendar call. In Antigravity, where the calendar is a command of the shell, read [references/google-calendar-commands.md](references/google-calendar-commands.md) instead.

## One home per appointment

An appointment is a moment when the user must be present. It lives in the calendar and nowhere else. When you find one, create an event and no card.

**Look before you create.** Search for an event at that moment first. A card about the appointment does not prove that the calendar lacks it.

- If one covers the moment, do not create a second.
- If its title leaves a doubt about whether it is the same appointment, ask, and change nothing until the user answers.
- If it has guests, do not write in it. Give the user the text to add.

**If a card describes an appointment**, move it to the calendar. Copy its instructions word for word into the event's description, with its `Context` pointer. List the instructions you moved in the briefing. Archive the card only once the event exists. Keep no identifier to link the two.

**With several Google accounts**, look in the calendar of each account the opening lets you read. The event goes in the calendar of the account the message came from, or in the main one if that account is only read.

## What a past event says

Nothing, except that it was planned. It does not prove that the user was there, what was said, or what came of it.

When an event ended after the window, compared in UTC, ask in the briefing what it established. Ask once. Without an answer, nothing enters the journal and the question does not come back.

If the calendar could not be read, say so, and do not conclude that nothing took place.

## Guests make it a letter

An event without guests is a personal note: create it, and mention it in the briefing. An event with a guest is an invitation, so it reaches someone. Prepare its text and let the user send it. The same goes for adding a guest to an existing event.
