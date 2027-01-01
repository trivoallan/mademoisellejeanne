# Google Calendar commands, in Antigravity

Taken from the commands' own help on 1 January 2027. Creating and moving an event were tried that day; the rest was not. When a command contradicts this sheet, trust the command and report the difference.

In Antigravity, the calendar is the command `gcalendar`, run in the shell. This sheet replaces the one for the Google Calendar connector.

| Need | Command |
| --- | --- |
| List the calendars | `gcalendar readonly calendars --json` |
| Read a period | `gcalendar readonly events --cal ID --start 2030-01-07T00:00:00Z --end 2030-01-14T00:00:00Z --max 100 --json` |
| Search | `gcalendar readonly search "dentist" --cal ID --start START --end END --json` |
| Read one event | `gcalendar readonly get EVENT_ID --cal ID --json` |
| Create an event | `gcalendar mutate create --cal ID --summary TITLE --start START --end END --description TEXT --send-updates none --json` |
| Change an event | `gcalendar mutate update EVENT_ID --cal ID --start START --end END --send-updates none --json` |

- **Always give `--cal`**, with the calendar of the settings. Without it, the command takes the primary one.
- **Times carry their offset**, as in `2030-01-07T10:00:00+01:00`. For a whole day, give `--all-day` and dates alone.
- **The default period starts now.** To find past events, give `--start` and `--end`. Start well before the window, so that a long event that ended after it is not missed.
- **20 events by default**, and 10 in a search. Always give `--max`. If you receive as many as you asked for, there are more.
- **Guests.** Read the event first, and change it only if it has none. Never give `--attendee`, `--optional-attendee`, `--remove-attendee`, `--autobook`, `--modify` or `--visibility public`.
- **Use no other `mutate` command.**
