# The people of the subjects

Nobody has tried this sheet in a real pass yet, on 2 January 2027.

The user thinks of a matter by who it is with: "where do we stand with the building manager?". The tab `tabs.people` of their spreadsheet says who that is, and under which addresses. In French, a person here is « une personne », even when it is an organisation, and the tab is « Personnes ».

It lists people, never subjects: those are still rebuilt at every pass, as [subjects.md](subjects.md) says.

## The tab

| Column | What it holds |
| --- | --- |
| Name | The person or the organisation, as the user calls them |
| Role | What they are to the user, such as "building manager". For an organisation, also who writes in its name |
| Addresses | Every mail address they use, separated by commas |
| Phone | Their number, if one of their own messages or documents gives it |
| Contact | The link to their card in Google Contacts. The user fills it in, and you never open it |
| Kept on | The day the user chose to keep a line you proposed to empty |

The user may correct any cell. Their correction stands.

## Who belongs there

**Someone a subject under way depends on**, human or organisation: the user waits for them, or they wait for the user. Nobody else enters it:

- not a friend or a relative, unless a subject is under way with them;
- not a newsletter, a shop's machine or a sender you only archive;
- not someone who is only in a flow, such as a landlord paid each month.

An organisation has one line, whoever writes in its name.

## Add and correct

In `live`, during step 6 of the pass, after the check that the private folder is private. Ask nothing first, and name in part 5 of the briefing each person you added or corrected.

1. Look for the person in the tab, by address, then by name. Add a line only if there is none.
2. Write only what a trace shows. Leave the rest empty.
3. Put the same name in `With`, on the actions that depend on them: see `board`.

**A new address needs a proof.** Add it to a line that exists only if that person gave it from an address already listed, if a document the user holds shows it, or if the user says so. The same name on another address proves nothing: someone may pretend to be them. Ask. The same goes for a new phone number.

In a dry run, write nothing in this tab. The report says who you would add.

## When the user asks about someone

Answer without a whole pass. Open first, as step 1 of `pass` says, and change nothing in the tab.

1. Find the line, by name or by role. If two fit, ask which one. If none does, look for the person by the words the user gave.
2. Look in the actions whose `With` names them, and in those whose text does.
3. Search the mail to and from every address on the line, over 12 months: `newer_than:1y {from:A to:A from:B to:B}`. Then the calendar, the journal, the index and the documents.
4. Give one short paragraph per subject under way, in the form of "Say where subjects stand" in [subjects.md](subjects.md). Begin with the one that waits for the user.
5. If nothing is under way, say so, with the last dated trace.

> **With the building manager**, two matters. The leak: they asked for photos on 7 January, and I see no answer from you. The keys: you wrote on 3 January, and I see no written answer.

A call leaves no trace: see `facts`.

## When their last subject ends

A person is done with when no open action names them, `someday` included, no mail waits in either direction, and the closing question of their last subject has its answer.

Then propose to empty their line. It makes **one question per pass** for everyone concerned, with one option per person. Say what goes, the name, the addresses and the phone, and what stays: the actions, the journal and the mail.

- **They agree**: empty every cell of the line, just after finding it again by its name. Nothing removes a line.
- **They answer and keep someone**: write today in "Kept on". Never ask again about a line that holds a date there.
- **They do not answer**: change nothing, and ask at the next pass.

Do it only in `live`. Someone whose line was emptied comes back if a new subject begins with them.

## Set it up

If the opening says that the people are not set up, the spreadsheet is older than this sheet. In `live`, do this during step 6, and say so in the briefing. In a dry run, only announce it. Take the headers from `assets/draft.json` in the skill `setup`, put in the user's language.

1. **With the actions tab**, check that its column K is empty. If it holds something of the user's, stop and ask them to move it, with the link to the column. Otherwise write "With" as its header. In French: « Avec qui ».
2. Add the people tab with its header, then the setting `tabs.people`, last.
3. Add the people of the subjects under way. Fill in `With` for the open actions of the tab when you are sure. With Trello, follow its sheet in `board`.

If a write is refused because the tab is too narrow, ask the user to add a column on its right, with the link to the tab. Go on at the next pass.

If the user does not want this tab, they remove the line `tabs.people` from the settings: give the link to it. Record their decision in "Known and settled", and do not set it up again. Read that section before you start.
