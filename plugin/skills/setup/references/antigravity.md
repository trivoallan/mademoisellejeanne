# Set up in Antigravity

One whole setup has been done there, on 1 January 2027. When a command contradicts this sheet, trust the command and report the difference.

Read `references/antigravity.md` in the skill `guardrails` first. Then follow the steps of `setup`, with what changes here.

## Before you read anything

In step 1, what you read passes through Antigravity, so through Google's servers, and not through Claude. Say this too, then wait for two answers, the "ok" and the telemetry:

- **People at Google may read these conversations** to improve their products, unless the user turns that off. They open Settings > Account and turn off **Enable Telemetry**.
- **Even then, Google uses the data to run the service.** It does not say everything the setting stops.
- **Some models of other publishers require telemetry.** Advise the user to keep a Gemini model.

**Until the user says that telemetry is off, read nothing**: no mail, no event, no file. You cannot check the setting yourself. If they refuse, stop the setup there.

## Check the ground

**Only a Mac is supported here for now.** On Windows or Linux, say that nobody has tried it there, and stop the setup.

1. **Python.** Run `python3 --version`. If it is missing, a window may offer to install Apple's tools: the user accepts, or installs Python from https://www.python.org/downloads/. Wait, and check again. Without Python, stop: the opening of a pass needs it.
2. **Google.** In Plugins > Marketplace, the user installs Google's plugins for Gmail, Calendar, Drive, Docs and Sheets. Each asks them to sign in at its first use, with the same account. Make one read with each.
3. **Trello**, only if they asked for it, and **YNAB**, only for a budget: Plugins > Installed, then Authenticate.
4. **An existing spreadsheet.** Look for it as `references/antigravity.md` in the skill `pass` describes. One made with Claude serves here too: the assistant is already set up, so offer a pass. An empty one comes from an interrupted setup: fill it as below.
5. **The five rules.** Ask the user to paste them, as `guardrails` says, then check them.

## The folders

Drive often refuses to create a folder here. It is Google's limit, and not the user's fault. Try `gdrive mutate mkdir` as the Drive sheet of `records` says, three times at most.

If it still refuses, ask the user to create them in Drive, all at once, and to paste the links:

- "Mademoiselle Jeanne", at the root of their Drive, shared with nobody;
- inside it, one folder for the local rules and one for the dry-run reports;
- the documents' folder, at the root, unless they adopt one they have.

Check each link with `gdrive readonly info` and `gdrive readonly permissions` before you use it.

To adopt a folder, `gdrive readonly info` gives its `owners` and `parents`. `gdrive readonly capabilities FOLDER_ID --json` gives `canAddChildren`. If one of them is missing from the answer, ask the user.

## The spreadsheet

Ask the script for requests instead of a file, with an output that ends in `.json`:

```bash
python3 "<folder of this skill>/scripts/setup.py" book draft.json book.json
```

1. Create it empty: `gsheets mutate create --title 'Mademoiselle Jeanne' --json`.
2. Run `gsheets readonly info ID --json`. It must have one tab, without a `sheetId`, or with 0. Otherwise stop, and say so.
3. Fill it: `gsheets mutate raw-batch ID --file book.json --json`.
4. Read the first tab back, and compare it with the draft.
5. Put it in the private folder: `gdrive mutate mv ID FOLDER_ID`. If Drive refuses, ask the user to move it there themselves, and wait. A pass takes the folder that holds this file for the private folder.

Fill the cells left, such as the links, as the Sheets sheet of `records` describes. Write the journal and the other Docs as its Docs sheet describes.

## At the end

- Say that the same spreadsheet works with Claude, but never for two passes at the same time.
- Do not offer a scheduled pass: nobody has tried one here.
- To go live, the user should know that no pass in `live` has been tried in Antigravity either.
