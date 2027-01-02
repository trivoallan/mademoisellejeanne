# Gmail connector

Checked on 1 January 2027, unless stated otherwise. Connectors change: when a call contradicts this sheet, trust the call and report the difference.

**An empty answer is not proof.** The first two traps below return nothing, without an error. Confirm any count of zero with a second query of a different form before you write it down.

- **Coloured stars.** `has:yellow-star` returns nothing, even when there are some. Use the internal names:

  | Star | Query | Role |
  | --- | --- | --- |
  | Red star | `l:^ss_sr` | `today` |
  | Yellow star | `l:^ss_sy` | `todo` |
  | Purple question mark | `l:^ss_cp` | `follow_up` |
  | Orange guillemet | `l:^ss_co` | to send: the user's own list, leave it alone |
  | Blue info | `l:^ss_cb` | `ideas` |

  Only the yellow one was checked again on that date.
- **Labels in a search** go by their displayed name: `label:Sort/Ideas`. An identifier such as `label:Label_12` returns nothing. The labelling tools want the identifier instead. Get it from `list_labels`.
- **Creating a label**: `create_label` with its full name, such as `Sort/Today`. Gmail creates the parent by itself.
- **Search results are previews.** They show at most five messages of a thread, and the newest may be missing. `get_thread` returned all 16 messages of a 16-message thread. In the past it stopped at five without saying so, hence the count to compare.
- **Addresses in previews can be altered.** Copy an address from `get_thread` only.
- **Archiving** is removing the `INBOX` label from the thread.
- **Labels change one tool at a time.** Use `label_thread` and `unlabel_thread`. Do not use the tool that adds and removes in one call. Never add `TRASH` or `SPAM`: it deletes.
- **Results are paginated**, 50 threads at most per page. A full page in the default view can be too large to read: one reached 196,000 characters. Use `THREAD_VIEW_SUMMARY`, which returns one message per thread.
- **A noisy sender hides the rest.** When one machine fills the inbox, query it alone, then query the inbox without it: `in:inbox -from:notifications@example.com`.
