/**
 * The clear-out sheet of Mademoiselle Jeanne, for a Gmail inbox of thousands of
 * mails. It runs in the Google account of the person who pasted it in their sheet.
 * Version 0.16.0 x-release-please-version
 * https://github.com/trivoallan/mademoisellejeanne, AGPL-3.0-or-later
 *
 * It does four things, and only when the person picks them in the menu:
 *   count     who fills the inbox, from the senders, subjects and dates
 *   archive   the ticked lines, after it has added the label of the day
 *   trash     what the ticked lines hold outside the inbox, for 30 days
 *   put back  what it archived, or what it put in the trash
 *
 * It never sends, opens or forwards a mail, never empties the trash, and runs
 * on no timer.
 * All that changes the mailbox goes through `change`, at the end.
 */

const KEEP = 'older_than:30d -has:attachment -is:starred';
const BASE = `in:inbox ${KEEP}`;
// Without `in:inbox`, a search also returns the archived mails, and never the spam or the trash.
const SCOPES = { inbox: BASE, all: `${KEEP} -in:sent -in:drafts -in:chats` };
const BIG = 20; // From this many mails on, a sender has a line of its own.
const SECONDS = 240; // Google stops a script after six minutes.
const PAGE = 500;
const BATCH = 1000;
const LETTERS = 'letters:';
const LABEL = /^Grand tri\/\d{4}-\d{2}-\d{2}$/;
const TRASH_LABEL = /^Grand tri\/Corbeille \d{4}-\d{2}-\d{2}$/;

const COLUMNS = ['Cocher', 'Expéditeur', 'Mails', 'Dans la boîte', 'Depuis', 'Exemples d’objets', 'Conseil de Jeanne',
  'Garder si l’objet contient', 'Résultat', 'Clé', 'Label', 'Label de la corbeille'];
const [TICK, NAME, COUNT, INBOX, SINCE, SUBJECTS, ADVICE, EXCEPT, RESULT, KEY, DAY, TRASHED] = COLUMNS.keys();

// What the person reads. To translate the sheet, change these, COLUMNS and both labels.
const SAY = {
  menu: 'Mademoiselle Jeanne',
  count: { inbox: '1. Compter la boîte de réception', all: '1. Compter aussi les mails archivés' },
  archive: '2. Archiver les lignes cochées',
  trash: '3. Mettre à la corbeille les mails archivés des lignes cochées',
  restore: 'Remettre dans la boîte les lignes cochées',
  untrash: 'Ressortir de la corbeille les lignes cochées',
  table: 'Grand tri',
  mails: 'Mails à lire (ne pas modifier)',
  letters: (year) => `Lettres des petits expéditeurs, ${year}`,
  senders: (all) => `De ${all.slice(0, 10).join(', ')}${all.length > 10 ? `, et ${all.length - 10} autres` : ''}`,
  more: (left, scope) => `Il reste ${left} mails à compter. Choisissez encore « ${SAY.count[scope]} ».`,
  moreYears: (scope) => `Le compte n’est pas fini. Choisissez encore « ${SAY.count[scope]} ».`,
  counted: (rest) => `Le compte est fini. ${rest} mails de petits expéditeurs, ou de personnes à qui vous avez écrit, ne sont pas dans la liste.`,
  again: 'Commencer un nouveau compte ? Les lignes actuelles seront effacées. Vos mails ne bougent pas.',
  nothing: 'Aucune ligne cochée ne convient.',
  noInbox: 'Ces lignes n’ont plus de mail à archiver dans la boîte de réception. Pour jeter les mails déjà archivés, choisissez l’entrée 3.',
  noArchived: 'Ces lignes n’ont pas de mail archivé à jeter. Archivez d’abord ceux de la boîte de réception, avec l’entrée 2.',
  sure: (rows, mails) => `Archiver ${rows} ligne(s), soit ${mails} mails ? Ils quittent la boîte de réception. Rien n’est supprimé.`,
  sureBack: (rows) => `Remettre ${rows} ligne(s) dans la boîte de réception ?`,
  sureTrash: (rows, mails) => `Mettre à la corbeille ${mails} mails déjà archivés, de ${rows} ligne(s) ? Gmail les efface pour de bon après 30 jours. D’ici là, cette feuille peut les ressortir.`,
  sureUntrash: (rows) => `Ressortir de la corbeille ${rows} ligne(s) ? Les mails redeviennent archivés.`,
  trashed: (n) => `${n} mails à la corbeille`,
  untrashed: (n) => `${n} mails ressortis de la corbeille`,
  archived: (n) => `${n} mails archivés`,
  restored: (n) => `${n} mails remis`,
  partly: (done) => `${done}. Ce n’est pas fini : recommencez.`,
  done: 'C’est fait.',
  busy: 'Un travail est déjà en cours dans cette feuille. Attendez qu’il se termine.',
  quota: 'Google demande une pause. Réessayez dans une heure, ou demain. Ce qui est fait est gardé.',
};

function onOpen() {
  SpreadsheetApp.getUi().createMenu(SAY.menu)
    .addItem(SAY.count.inbox, 'countInbox')
    .addItem(SAY.count.all, 'countAll')
    .addItem(SAY.archive, 'archiveTicked')
    .addItem(SAY.trash, 'trashTicked')
    .addSeparator()
    .addItem(SAY.restore, 'restoreTicked')
    .addItem(SAY.untrash, 'untrashTicked')
    .addToUi();
}

// ---- The choices of the menu

function countInbox() {
  count('inbox');
}

function countAll() {
  count('all');
}

function count(scope) {
  alone(() => {
    const store = PropertiesService.getDocumentProperties();
    const before = store.getProperty('scope');
    if (store.getProperty('finished') || (before && before !== scope)) {
      if (!confirmed(SAY.again)) return null;
      store.deleteAllProperties();
      clearSheet(table());
      clearSheet(hidden());
    }
    store.setProperty('scope', scope);
    const clock = timer();
    const mails = readMails();
    const rows = readRows();
    try {
      if (!listYears(mails, store, clock, scope)) return SAY.moreYears(scope);
      nameSenders(mails, rows, clock, SCOPES[scope]);
    } finally {
      // Even after an error: what was read is not read again.
      countLetters(mails, rows);
      writeMails(mails);
      writeRows(rows);
    }
    const kinds = [...mails.values()].map((mail) => mail.kind);
    const left = kinds.filter((kind) => kind === 'todo' || kind === 'small').length;
    if (left) return SAY.more(left, scope);
    store.setProperty('finished', 'yes');
    return SAY.counted(kinds.filter((kind) => kind === 'rest').length);
  });
}

function archiveTicked() {
  moveTicked(BASE, SAY.sure, SAY.noInbox, (row, ids) => {
    // A line finished on another day keeps its first label: one label puts it all back.
    if (!LABEL.test(row[DAY])) row[DAY] = `Grand tri/${today()}`;
    return [ids, [labelId(row[DAY])], ['INBOX'], SAY.archived];
  });
}

/** Only what is out of the inbox: what fills the inbox is archived first. */
function trashTicked() {
  moveTicked(`${SCOPES.all} -in:inbox`, SAY.sureTrash, SAY.noArchived, (row, ids) => {
    if (!TRASH_LABEL.test(row[TRASHED])) row[TRASHED] = `Grand tri/Corbeille ${today()}`;
    return [ids, [labelId(row[TRASHED]), 'TRASH'], [], SAY.trashed];
  });
}

/** Search again, since a mail may have got a star, and ask about the exact number. */
function moveTicked(query, ask, none, plan) {
  alone(() => {
    const clock = timer(); // The searches of a very large line take a good part of the time.
    const rows = readRows();
    const ticked = rows.filter((row) => row[TICK] === true && row[KEY]);
    if (!ticked.length) return SAY.nothing;
    const mails = readMails();
    const found = new Map(ticked.map((row) => [row, idsOf(row, query + exceptions(row[EXCEPT]), mails)])
      .filter(([, ids]) => ids.length));
    if (!found.size) return none;
    if (!confirmed(ask(found.size, [...found.values()].reduce((sum, ids) => sum + ids.length, 0)))) return null;
    return eachRow(rows, [...found.keys()], clock, (row) => plan(row, found.get(row)));
  });
}

function restoreTicked() {
  alone(() => {
    const rows = readRows();
    const chosen = rows.filter((row) => row[TICK] === true && row[KEY] && LABEL.test(row[DAY]));
    if (!chosen.length) return SAY.nothing;
    if (!confirmed(SAY.sureBack(chosen.length))) return null;
    const mails = readMails();
    return eachRow(rows, chosen, timer(), (row) =>
      [idsOf(row, `label:"${row[DAY]}" -in:inbox`, mails), ['INBOX'], [], SAY.restored]);
  });
}

function untrashTicked() {
  alone(() => {
    const rows = readRows();
    const chosen = rows.filter((row) => row[TICK] === true && row[KEY] && TRASH_LABEL.test(row[TRASHED]));
    if (!chosen.length) return SAY.nothing;
    if (!confirmed(SAY.sureUntrash(chosen.length))) return null;
    const mails = readMails();
    return eachRow(rows, chosen, timer(), (row) =>
      [idsOf(row, `in:trash label:"${row[TRASHED]}"`, mails), [], ['TRASH'], SAY.untrashed]);
  });
}

function today() {
  return Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd');
}

/** Apply `plan` to each chosen row, and write its result in the sheet at once. */
function eachRow(rows, chosen, clock, plan) {
  for (const row of chosen) {
    if (clock.over()) return SAY.partly('Une partie est faite');
    const [ids, add, remove, say] = plan(row);
    writeRows(rows); // The label is on record before the first mail moves.
    let done = 0;
    try {
      while (done < ids.length && !clock.over()) {
        const part = ids.slice(done, done + BATCH);
        change(part, add, remove);
        done += part.length;
      }
    } finally {
      const finished = done === ids.length;
      row[RESULT] = finished ? say(done) : SAY.partly(say(done));
      if (finished) row[TICK] = false;
      writeRows(rows);
    }
  }
  return SAY.done;
}

// ---- Counting

/** List the identifiers, one year at a time. False when time ran out. */
function listYears(mails, store, clock, scope) {
  const now = new Date().getFullYear();
  // Gmail opened in 2004. What was imported from before goes with that year.
  for (let year = Number(store.getProperty('year') || now); year >= 2004; year--) {
    if (clock.over()) return false;
    const after = year === 2004 ? '' : ` after:${year}/1/1`;
    const list = (base, inbox) => search(`${base}${after} before:${year + 1}/1/1`)
      .forEach((id) => mails.has(id) || mails.set(id, { year, kind: 'todo', from: '', inbox }));
    list(BASE, true);
    if (scope === 'all') list(SCOPES.all, false);
    store.setProperty('year', String(year - 1));
  }
  return true;
}

/**
 * Read one mail, find its sender, then set aside all the mails of that sender
 * at once. Picking at random meets the biggest senders first.
 */
function nameSenders(mails, rows, clock, base) {
  const todo = shuffled([...mails].filter(([, mail]) => mail.kind === 'todo').map(([id]) => id));
  const small = [...mails].filter(([, mail]) => mail.kind === 'small').map(([id]) => id);
  for (const id of todo) {
    while (small.length && !clock.over()) isLetter(small.pop(), mails);
    if (clock.over()) return;
    if (mails.get(id).kind !== 'todo') continue;
    const first = read(id);
    const address = addressOf(first.from);
    const found = address ? search(`${base} from:${address}`).filter((one) => mails.has(one)) : [];
    const group = [...new Set([id, ...found])].filter((one) => mails.get(one).kind === 'todo');
    const mark = (kind) => group.forEach((one) => { mails.get(one).kind = kind; });
    if (!address || retry(() => Gmail.Users.Messages.list('me', { q: `in:sent to:${address}`, maxResults: 1 })).messages) {
      mark('rest');
    } else if (group.length >= BIG) {
      const subjects = [first, ...[group[1], group[group.length - 1]].map(read)].map((mail) => mail.subject);
      const since = Math.min(...group.map((one) => mails.get(one).year));
      const inbox = group.filter((one) => mails.get(one).inbox).length;
      rows.push(newRow(address, address, group.length, inbox, since, subjects));
      mark('done');
    } else if (!first.letter) {
      mark('rest');
    } else {
      mark('small');
      Object.assign(mails.get(id), { kind: 'letter', from: address });
      small.push(...group.filter((one) => one !== id));
    }
  }
  while (small.length && !clock.over()) isLetter(small.pop(), mails);
}

/** A small sender may write both letters and real mail: look at each one. */
function isLetter(id, mails) {
  const mail = read(id);
  Object.assign(mails.get(id), { kind: mail.letter ? 'letter' : 'rest', from: addressOf(mail.from) });
}

/** One line per year for the letters of the small senders. */
function countLetters(mails, rows) {
  const years = new Map();
  for (const mail of mails.values()) {
    if (mail.kind === 'letter') years.set(mail.year, years.get(mail.year) || []).get(mail.year).push(mail);
  }
  for (const [year, letters] of years) {
    let row = rows.find((one) => one[KEY] === LETTERS + year);
    if (!row) rows.push(row = newRow(LETTERS + year, SAY.letters(year), 0, 0, year, []));
    row[COUNT] = letters.length;
    row[INBOX] = letters.filter((mail) => mail.inbox).length;
    row[SUBJECTS] = SAY.senders([...new Set(letters.map((mail) => mail.from))]);
  }
  rows.sort((a, b) => b[COUNT] - a[COUNT]);
}

function newRow(key, name, count, inbox, since, subjects) {
  const row = COLUMNS.map(() => '');
  row[TICK] = false;
  [row[KEY], row[NAME], row[COUNT], row[INBOX], row[SINCE]] = [key, name, count, inbox, since];
  row[SUBJECTS] = [...new Set(subjects)].filter(Boolean).map((one) => one.slice(0, 80)).join(' | ');
  return row;
}

// ---- Gmail

/** The mails of a line that `query` still returns. */
function idsOf(row, query, mails) {
  if (!String(row[KEY]).startsWith(LETTERS)) {
    // The hidden key comes back from the sheet: read it as strictly as a mail.
    const address = addressOf(row[KEY]);
    return address ? search(`${query} from:${address}`) : [];
  }
  const year = Number(row[KEY].slice(LETTERS.length));
  return search(query).filter((id) => mails.has(id) && mails.get(id).kind === 'letter' && mails.get(id).year === year);
}

/** All the identifiers that a search returns. */
function search(q) {
  const ids = [];
  let pageToken;
  do {
    const page = retry(() => Gmail.Users.Messages.list('me', { q, maxResults: PAGE, ...(pageToken && { pageToken }) }));
    ids.push(...(page.messages || []).map((mail) => mail.id));
    pageToken = page.nextPageToken;
  } while (pageToken);
  return ids;
}

/** Three headers of a mail, never its text. */
function read(id) {
  const mail = retry(() => Gmail.Users.Messages.get('me', id,
    { format: 'metadata', metadataHeaders: ['From', 'Subject', 'List-Unsubscribe'] }));
  const header = (name) => ((mail.payload && mail.payload.headers) || [])
    .filter((one) => one.name.toLowerCase() === name).map((one) => one.value)[0] || '';
  return { from: header('from'), subject: header('subject'), letter: header('list-unsubscribe') !== '' };
}

/** The address, or nothing when it could change the meaning of a search. */
function addressOf(from) {
  const found = String(from).match(/<([^<>]*)>\s*$/);
  const address = (found ? found[1] : String(from)).trim().toLowerCase();
  return /^[a-z0-9][a-z0-9._%+=&'-]*@[a-z0-9-]+(\.[a-z0-9-]+)+$/.test(address) ? address : '';
}

/** "order, invoice" becomes ` -subject:"order" -subject:"invoice"`. */
function exceptions(words) {
  return String(words).split(',').map((word) => word.replace(/["\\(){}]/g, ' ').trim()).filter(Boolean)
    .map((word) => ` -subject:"${word}"`).join('');
}

/** The identifier of a label, created if it does not exist. */
function labelId(name) {
  const label = (retry(() => Gmail.Users.Labels.list('me')).labels || []).find((one) => one.name === name);
  return (label || retry(() => Gmail.Users.Labels.create({ name }, 'me'))).id;
}

/** The only changes to the mailbox besides the new labels: out of the inbox or the trash, or in. */
function change(ids, add, remove) {
  // Our own label always goes with the trash: without it, nothing could be taken out again.
  const plan = `+${add.map((id) => (/^Label_\w+$/.test(id) ? 'ours' : id))} -${remove}`;
  if (!['+ours -INBOX', '+INBOX -', '+ours,TRASH -', '+ -TRASH'].includes(plan)) throw new Error(`refused: ${plan}`);
  retry(() => Gmail.Users.Messages.batchModify({ ids, addLabelIds: add, removeLabelIds: remove }, 'me'));
}

/** Google answers "too fast" above a pace per minute: wait, then try again. */
function retry(call) {
  for (let wait = 2000; ; wait *= 2) {
    try {
      return call();
    } catch (error) {
      if (wait > 40000 || !/\brate|quota|too many|backend|internal|empty response/i.test(error.message)) throw error;
      Utilities.sleep(wait);
    }
  }
}

// ---- The sheet

function table() {
  const book = SpreadsheetApp.getActiveSpreadsheet();
  return book.getSheetByName(SAY.table) || book.insertSheet(SAY.table, 0);
}

function hidden() {
  const book = SpreadsheetApp.getActiveSpreadsheet();
  const sheet = book.getSheetByName(SAY.mails) || book.insertSheet(SAY.mails);
  // Google refuses to hide the only sheet: the table must be there first.
  table();
  return sheet.hideSheet();
}

function clearSheet(sheet) {
  if (sheet.getLastRow() > 0) sheet.getRange(1, 1, sheet.getLastRow(), sheet.getLastColumn()).clearContent().clearDataValidations();
}

/** A subject that starts with "=" must stay a text, never become a formula. */
function asText(value) {
  return typeof value === 'string' && value !== '' ? `'${value}` : value;
}

function readRows() {
  const sheet = table();
  const last = sheet.getLastRow();
  return last < 2 ? [] : sheet.getRange(2, 1, last - 1, COLUMNS.length).getValues();
}

function writeRows(rows) {
  const sheet = table();
  sheet.getRange(1, 1, 1, COLUMNS.length).setValues([COLUMNS]).setFontWeight('bold');
  sheet.setFrozenRows(1);
  sheet.hideColumns(KEY + 1, 3);
  if (!rows.length) return;
  sheet.getRange(2, 1, rows.length, COLUMNS.length).setValues(rows.map((row) => row.map(asText)));
  sheet.getRange(2, TICK + 1, rows.length, 1).insertCheckboxes();
}

/** Each mail still to sort: its year, then `todo`, `small`, `letter`, `rest` or `done`, then
 * the sender of a letter, and whether the inbox held it. */
function readMails() {
  const sheet = hidden();
  const last = sheet.getLastRow();
  const lines = last < 1 ? [] : sheet.getRange(1, 1, last, 5).getValues();
  return new Map(lines.filter(([id]) => id)
    .map(([id, year, kind, from, inbox]) => [String(id), { year: Number(year), kind, from, inbox }]));
}

function writeMails(mails) {
  const sheet = hidden();
  const lines = [...mails].map(([id, { year, kind, from, inbox }]) => [asText(id), year, kind, asText(from), inbox]);
  if (lines.length) sheet.getRange(1, 1, lines.length, 5).setValues(lines);
}

// ---- Running

/** One job at a time, and a sentence at the end. */
function alone(job) {
  const ui = SpreadsheetApp.getUi();
  const lock = LockService.getDocumentLock();
  if (!lock.tryLock(1000)) {
    ui.alert(SAY.busy);
    return;
  }
  try {
    const sentence = job();
    if (sentence) ui.alert(sentence);
  } catch (error) {
    if (!/\brate|quota|too many/i.test(error.message)) throw error;
    ui.alert(SAY.quota);
  } finally {
    lock.releaseLock();
  }
}

function confirmed(question) {
  const ui = SpreadsheetApp.getUi();
  return ui.alert(question, ui.ButtonSet.YES_NO) === ui.Button.YES;
}

function timer() {
  const end = Date.now() + SECONDS * 1000;
  return { over: () => Date.now() > end };
}

function shuffled(list) {
  for (let i = list.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [list[i], list[j]] = [list[j], list[i]];
  }
  return list;
}
