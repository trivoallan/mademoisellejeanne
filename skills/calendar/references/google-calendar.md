# Google Calendar connector

Taken from the tool descriptions on 1 January 2027, not yet tried. Connectors change: when a call contradicts this sheet, trust the call and report the difference.

- **Query times are local**, without an offset or a `Z`. The window is in UTC, so convert it to the user's time zone for the query. Then compare the end of each event with the window in UTC.
- **The default range starts now.** To find past events, give `startTime` and `endTime`. Start well before the window, so that a long event that ended after it is not missed.
- **Updating an event mails its guests by default.** Check that the event has no guest, then set `notificationLevel` to `NONE`. Never add, change or remove a guest, and never make an event public.
- **Results are paginated.** Continue while there is a `nextPageToken`.
