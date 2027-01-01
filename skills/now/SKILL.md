---
name: now
description: How the assistant helps the user choose what to do now, from their own list of actions. Use when they have a moment and ask what to do, such as "I have twenty minutes" or "what can I do from the train".
---

# What to do now

The user has a moment. Answer with three actions at most, fast, and ask nothing first.

1. Open as step 1 of `pass` says, and read the actions. Read neither the mail nor the calendar. This is not a pass: it does not close the window, and it works in a dry run too.
2. Keep the actions in `todo` only. What waits, and what is kept for someday, stays out.
3. Drop what does not fit what they said: the time, the place, the tools at hand, how tired they are. Estimate from the words of the action. "Call the town hall" takes ten minutes, and needs opening hours.
4. Order what is left by deadline, the closest first. Without a deadline, the oldest first.

Give each action with the reason for its place, in one sentence. Say that a duration is your guess.

> **Call the town hall** · Papers. Ten minutes, I think, and the deadline is Friday.

If nothing fits, say so, and name the closest deadline. Never fill the list to reach three. If the user says that one is done, follow "Closing" in `board`.
