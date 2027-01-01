# The clear-out, in Antigravity

Here you archive the groups the user names, with the two commands that a pass already uses: `add-label` and `archive`. **The user's blocking rules stay as they are.** You do not need the command that changes many messages at once, which can also delete. Never ask to unblock it.

**Tried once, on 1 January 2027**: the script archived, and a conversation came back to the inbox. A group of thousands takes long: say so before you start. Always start with "First, one conversation".

The script [../scripts/inbox.py](../scripts/inbox.py) repeats these commands over a group. It can search, add one label and archive, and nothing else. Run it as it is. Never write another one, and never edit it. Keep its files in the temporary folder, and delete them at the end.

**Ask for one-time agreements.** Antigravity asks the user before the script runs. Tell them to allow it this time only, and never to always allow Python.

## What changes

| Step | Here |
| --- | --- |
| 1. Ask | Say that you will archive the groups they name, and that Antigravity will ask for their agreement. What you read goes through the servers of Google. A phone is no obstacle |
| 2. Find | Sample, then count, with the commands below |
| 3. Leave out | The script leaves the mixed conversations in the inbox by itself |
| 5. Archive | You do it, one group at a time. Give no link to archive. What step 5 says about unsubscribing holds here |
| 6. Go back | You do it |

Type each query between single quotes: see `antigravity.md` of `guardrails`.

## Find and count

```bash
python3 SCRIPT senders 'in:inbox older_than:30d -has:attachment -is:starred'
```

It reads 200 conversations and prints, for each sender, a count in this sample, the address and up to three subjects. For a large inbox, run it again with `before:` on two or three older years. Each run may take a minute.

Then list each sender you propose. The last part names what must stay:

```bash
python3 SCRIPT list 'in:inbox older_than:30d -has:attachment -is:starred from:news@example.com' GROUP 'in:inbox from:news@example.com {is:starred has:attachment newer_than:30d}'
```

It counts the group, and keeps its identifiers in the file `GROUP`, one file per group. At 500 there are more: say "more than 500".

**If the script says that it cannot read the senders or reach `gmail`**, tell the user what it printed. Then follow the steps of `SKILL.md` as in Claude, with links: search with `gmail readonly threads`.

## First, one conversation

Before the first group of a session, type the commands yourself on one of its conversations, one at a time:

1. create the dated label with `create-label`, and keep the identifier it returns;
2. `gmail mutate add-label ID LABEL_ID`, where `ID` is the first line of the file;
3. `gmail mutate archive --thread ID`;
4. search for the dated label: the conversation must be there, and out of the inbox;
5. `gmail mutate add-label ID INBOX`, then check that it is back.

If Antigravity or the user refuses one, stop there, and do not start the script. If step 5 fails, say so before you archive anything else: the user would put the groups back in Gmail, by the label.

## Archive a group

```bash
python3 SCRIPT archive GROUP LABEL_ID
```

It labels each conversation, then archives it. It stops after about 90 seconds and says how many are left: run it again until none is. For a large group, tell the user the pace after the first run. If it stops for another reason, report it, and wait a minute before one new try.

Then search again, and say what left the inbox and what stayed. For a group of more than 500, list it again, and go on. The user's "ok" covers the whole group they named, and no other.

## Put a group back

In the same conversation, the file says what was archived:

```bash
python3 SCRIPT restore GROUP
```

Later, list the group again from its label, then put each conversation back with `add-label ID INBOX`. Above twenty, give the user a link to the label instead: they sort it by date, select everything as step 5 of the skill says, and move it to the inbox.
