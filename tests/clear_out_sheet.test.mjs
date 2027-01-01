// The script of the clear-out sheet, run against a stand-in for Gmail and Sheets.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import vm from 'node:vm';

const CODE = readFileSync(new URL('../clear-out-sheet/Code.js', import.meta.url), 'utf8');
const MANIFEST = JSON.parse(readFileSync(new URL('../clear-out-sheet/appsscript.json', import.meta.url), 'utf8'));

/** A mailbox that understands the searches of the script, and no other. */
class Mailbox {
  constructor(mails, sentTo = []) {
    this.mails = mails.map((mail, i) => ({ id: `1a${i}e5`, year: 2020, subject: 'Sale', unsubscribe: false, labels: ['INBOX'], ...mail }));
    this.sentTo = sentTo;
    this.labels = [];
    this.calls = [];
    this.fail = () => null;
  }

  find(q) {
    const sent = q.match(/^in:sent to:(\S+)$/);
    if (sent) return this.sentTo.includes(sent[1]) ? [{ id: 'sent' }] : [];
    let left = q;
    const take = (pattern) => {
      const found = left.match(pattern);
      if (found) left = left.replace(found[0], ' ');
      return found;
    };
    const tests = [];
    const label = take(/label:"([^"]+)"/);
    if (label) tests.push((m) => m.labels.includes(this.labels.find((l) => l.name === label[1])?.id));
    const trash = Boolean(take(/in:trash/)); // Gmail leaves the trash out of any other search.
    tests.push((m) => m.labels.includes('TRASH') === trash);
    if (take(/-in:inbox/)) tests.push((m) => !m.labels.includes('INBOX'));
    if (take(/in:inbox/)) tests.push((m) => m.labels.includes('INBOX'));
    for (const place of ['sent', 'drafts', 'chats']) if (take(new RegExp(`-in:${place}`))) tests.push((m) => !m.labels.includes(place));
    if (take(/older_than:30d/)) tests.push((m) => !m.recent);
    if (take(/-has:attachment/)) tests.push((m) => !m.attachment);
    if (take(/-is:starred/)) tests.push((m) => !m.starred);
    const after = take(/after:(\d+)\/1\/1/);
    if (after) tests.push((m) => m.year >= Number(after[1]));
    const before = take(/before:(\d+)\/1\/1/);
    if (before) tests.push((m) => m.year < Number(before[1]));
    const from = take(/from:(\S+)/);
    if (from) tests.push((m) => m.from.toLowerCase().includes(from[1]));
    for (let word; (word = take(/-subject:"([^"]+)"/));) {
      const [, text] = word;
      tests.push((m) => !m.subject.toLowerCase().includes(text.toLowerCase()));
    }
    assert.equal(left.trim(), '', `unknown search: ${q}`);
    return this.mails.filter((m) => tests.every((t) => t(m)));
  }

  get service() {
    const call = (name, run) => (...args) => {
      this.calls.push([name, ...args]);
      const error = this.fail(name, this.calls.length);
      if (error) throw new Error(error);
      return run(...args);
    };
    return { Users: {
      Messages: {
        list: call('list', (me, { q, maxResults, pageToken }) => {
          const start = Number(pageToken || 0);
          const found = this.find(q);
          const page = found.slice(start, start + maxResults).map(({ id }) => ({ id }));
          return { ...(page.length && { messages: page }), ...(found.length > start + maxResults && { nextPageToken: String(start + maxResults) }) };
        }),
        get: call('get', (me, id, options) => {
          assert.equal(options.format, 'metadata');
          const mail = this.mails.find((m) => m.id === id);
          const headers = [{ name: 'From', value: mail.from }, { name: 'Subject', value: mail.subject }];
          if (mail.unsubscribe) headers.push({ name: 'List-Unsubscribe', value: '<https://shop.example/out>' });
          return { id, payload: { headers } };
        }),
        batchModify: call('batchModify', ({ ids, addLabelIds, removeLabelIds }, me) => {
          assert.equal(me, 'me');
          assert.ok(ids.length <= 1000);
          for (const mail of this.mails.filter((m) => ids.includes(m.id))) {
            mail.labels = [...new Set([...mail.labels.filter((l) => !removeLabelIds.includes(l)), ...addLabelIds])];
          }
        }),
      },
      Labels: {
        list: call('labels', () => ({ labels: this.labels })),
        create: call('create', ({ name }) => {
          this.labels.push({ id: `Label_${this.labels.length + 1}`, name });
          return this.labels.at(-1);
        }),
      },
    } };
  }

  inbox() {
    return this.mails.filter((m) => m.labels.includes('INBOX')).length;
  }
}

/** A sheet that treats what it is given as Google does: "=" is a formula, "'" a text. */
class Sheet {
  constructor() { this.cells = []; }

  getLastRow() { return this.cells.findLastIndex((row) => row?.some((v) => v !== '')) + 1; }

  getLastColumn() { return Math.max(0, ...this.cells.map((row) => row.length)); }

  setFrozenRows() {}

  hideColumns() {}

  hideSheet() { return this; }

  getRange(row, column, height, width) {
    const sheet = this;
    const each = (act) => {
      for (let r = 0; r < height; r++) for (let c = 0; c < width; c++) act(r, c);
      return range;
    };
    const range = {
      getValues: () => Array.from({ length: height }, (_, r) => Array.from({ length: width }, (_, c) => sheet.cells[row - 1 + r]?.[column - 1 + c] ?? '')),
      setValues(values) {
        assert.equal(values.length, height);
        return each((r, c) => {
          const value = values[r][c];
          assert.notEqual(value, undefined);
          assert.ok(typeof value !== 'string' || !/^[=+]/.test(value), `a formula: ${value}`);
          const line = (sheet.cells[row - 1 + r] ??= []);
          while (line.length < column - 1 + c) line.push('');
          line[column - 1 + c] = typeof value === 'string' ? value.replace(/^'/, '') : value;
        });
      },
      clearContent: () => each((r, c) => { if (sheet.cells[row - 1 + r]) sheet.cells[row - 1 + r][column - 1 + c] = ''; }),
      clearDataValidations: () => range,
      setFontWeight: () => range,
      insertCheckboxes: () => range,
    };
    return range;
  }
}

/** Open a copy of the sheet on a mailbox. `tick` is what one search costs, in ms. */
function open(box, { tick = 0, answer = 'YES' } = {}) {
  const sheets = {};
  const said = [];
  const properties = {};
  const book = {
    getSheetByName: (name) => sheets[name] ?? null,
    insertSheet: (name) => (sheets[name] = new Sheet()),
  };
  let clock = Date.UTC(2027, 0, 15, 12);
  class FakeDate extends Date {
    constructor(...args) { super(...(args.length ? args : [clock])); }

    static now() { return (clock += tick); }
  }
  const world = vm.createContext({
    Date: FakeDate,
    Gmail: box.service,
    SpreadsheetApp: {
      getActiveSpreadsheet: () => book,
      getUi: () => ({
        Button: { YES: 'YES' },
        ButtonSet: { YES_NO: 'YES_NO' },
        alert: (text, buttons) => { said.push(text); return buttons && answer; },
      }),
    },
    PropertiesService: { getDocumentProperties: () => ({
      getProperty: (key) => properties[key] ?? null,
      setProperty: (key, value) => { properties[key] = value; },
      deleteAllProperties: () => Object.keys(properties).forEach((key) => delete properties[key]),
    }) },
    LockService: { getDocumentLock: () => ({ tryLock: () => true, releaseLock() {} }) },
    Session: { getScriptTimeZone: () => 'Europe/Paris' },
    Utilities: { formatDate: (date) => date.toISOString().slice(0, 10), sleep: (ms) => { clock += ms; } },
  });
  vm.runInContext(CODE, world);
  const rows = () => sheets['Grand tri'].cells.slice(1).filter((row) => row[1]);
  const line = (name) => rows().find((row) => row[1].startsWith(name));
  return {
    rows, line, said, world,
    run: (name) => vm.runInContext(`${name}()`, world),
    days: (n) => { clock += n * 86400000; },
  };
}

const many = (n, mail) => Array.from({ length: n }, () => ({ ...mail }));
const SHOP = { from: 'Shop <News@shop.example>' };

test('counts each big sender exactly, across pages, and leaves protected mail out', () => {
  const box = new Mailbox([
    ...many(1234, SHOP), { ...SHOP, year: 2015 },
    { ...SHOP, starred: true }, { ...SHOP, attachment: true }, { ...SHOP, recent: true },
    ...many(40, { from: 'friend@home.example' }),
  ], ['friend@home.example']);
  const sheet = open(box);
  sheet.run('countInbox');
  assert.deepEqual(sheet.rows().map((row) => row.slice(0, 5)), [[false, 'news@shop.example', 1235, 1235, 2015]]);
  assert.match(sheet.said.at(-1), /^Le compte est fini\. 40 mails/);
  assert.equal(box.inbox(), box.mails.length);
  // One mail read per sender, and two more subjects for a big one.
  assert.equal(box.calls.filter(([name]) => name === 'get').length, 4);
});

test('groups only the letters of small senders, one line per year', () => {
  const box = new Mailbox([
    ...many(3, { from: 'a@club.example', unsubscribe: true, year: 2018 }),
    ...many(2, { from: 'b@club.example', unsubscribe: true, year: 2019 }),
    { from: 'doctor@clinic.example', year: 2018 },
  ]);
  const sheet = open(box);
  sheet.run('countInbox');
  assert.deepEqual(sheet.rows().map((row) => [row[1], row[2], row[5]]), [
    ['Lettres des petits expéditeurs, 2018', 3, 'De a@club.example'],
    ['Lettres des petits expéditeurs, 2019', 2, 'De b@club.example'],
  ]);
  sheet.line('Lettres des petits expéditeurs, 2018')[0] = true;
  sheet.run('archiveTicked');
  assert.deepEqual(box.mails.filter((m) => !m.labels.includes('INBOX')).map((m) => m.from), Array(3).fill('a@club.example'));
});

test('a small sender keeps its mails without an unsubscribe header', () => {
  const box = new Mailbox([...many(4, { from: 'x@bank.example', unsubscribe: true }), { from: 'x@bank.example', subject: 'Contract' }]);
  const sheet = open(box);
  sheet.run('countInbox');
  for (const row of sheet.rows()) row[0] = true;
  sheet.run('archiveTicked');
  assert.ok(box.mails.at(-1).labels.includes('INBOX'));
});

test('the second count adds the archived mails, and never puts them in the inbox', () => {
  const box = new Mailbox([
    ...many(30, SHOP), ...many(50, { ...SHOP, labels: [] }), ...many(25, { from: 'old@shop.example', labels: [] }),
    { ...SHOP, labels: ['sent'] }, ...many(2, { from: 'a@club.example', unsubscribe: true, labels: [] }),
  ]);
  const sheet = open(box);
  sheet.run('countAll');
  assert.deepEqual(sheet.rows().map((row) => row.slice(1, 4)), [
    ['news@shop.example', 80, 30], ['old@shop.example', 25, 0], ['Lettres des petits expéditeurs, 2020', 2, 0]]);
  for (const act of ['archiveTicked', 'restoreTicked']) {
    for (const row of sheet.rows()) row[0] = true;
    sheet.run(act);
    assert.equal(box.inbox(), act === 'archiveTicked' ? 0 : 30);
  }
});

test('trashes only what is out of the inbox, after an exact number, and takes it out again', () => {
  const old = { ...SHOP, labels: [] };
  const box = new Mailbox([...many(30, SHOP), ...many(1200, old), { ...old, starred: true }, { ...old, attachment: true },
    { ...old, recent: true }, { ...old, subject: 'Your order' }, ...many(25, { from: 'other@shop.example', labels: [] })]);
  const sheet = open(box);
  const trash = () => box.mails.filter((m) => m.labels.includes('TRASH')).length;
  sheet.run('countAll');
  sheet.run('trashTicked');
  assert.equal(trash(), 0);
  Object.assign(sheet.line('news@'), { 0: true, 7: 'order' });
  sheet.run('trashTicked');
  assert.match(sheet.said.at(-2), /1200 mails déjà archivés, de 1 ligne/);
  assert.equal(trash(), 1200);
  assert.equal(box.inbox(), 30);
  assert.equal(sheet.line('news@')[8], '1200 mails à la corbeille');
  sheet.line('news@')[0] = true;
  sheet.run('untrashTicked');
  assert.equal(trash(), 0);
  assert.equal(box.inbox(), 30);
});

test('says where to go when the ticked lines hold nothing to archive, or to trash', () => {
  const box = new Mailbox([...many(30, { ...SHOP, labels: [] }), ...many(25, { from: 'new@shop.example' })]);
  const sheet = open(box);
  sheet.run('countAll');
  sheet.line('news@')[0] = true;
  sheet.run('archiveTicked');
  assert.match(sheet.said.at(-1), /choisissez l’entrée 3/);
  Object.assign(sheet.line('news@'), { 0: false });
  Object.assign(sheet.line('new@'), { 0: true });
  sheet.run('trashTicked');
  assert.match(sheet.said.at(-1), /avec l’entrée 2/);
  assert.ok(box.calls.every(([name]) => name !== 'batchModify'));
});

test('trashes nothing without a yes', () => {
  const box = new Mailbox(many(30, { ...SHOP, labels: [] }));
  const sheet = open(box, { answer: 'NO' });
  sheet.run('countAll');
  sheet.line('news@')[0] = true;
  sheet.run('trashTicked');
  assert.ok(box.calls.every(([name]) => name !== 'batchModify' && name !== 'create'));
});

test('the other count starts afresh, once the person agrees', () => {
  const box = new Mailbox([...many(30, SHOP), ...many(50, { ...SHOP, labels: [] })]);
  const sheet = open(box);
  sheet.run('countInbox');
  assert.equal(sheet.line('news@')[2], 30);
  sheet.run('countAll');
  assert.match(sheet.said.at(-2), /^Commencer un nouveau compte/);
  assert.equal(sheet.line('news@')[2], 80);
  assert.equal(sheet.rows().length, 1);
});

test('archives with the label of the day, then puts everything back', () => {
  const box = new Mailbox([...many(2500, SHOP), ...many(30, { from: 'bank@bank.example' })]);
  const sheet = open(box);
  sheet.run('countInbox');
  box.mails[0].starred = true; // Since the count.
  sheet.line('news@')[0] = true;
  sheet.run('archiveTicked');
  assert.equal(box.inbox(), 31);
  assert.deepEqual(box.labels.map((l) => l.name), ['Grand tri/2027-01-15']);
  assert.equal(sheet.line('news@')[8], '2499 mails archivés');
  assert.equal(sheet.line('news@')[0], false);
  sheet.line('news@')[0] = true;
  sheet.run('restoreTicked');
  assert.equal(box.inbox(), box.mails.length);
  assert.equal(sheet.line('news@')[8], '2499 mails remis');
});

test('leaves the mails whose subject the person wants to keep', () => {
  const box = new Mailbox([...many(30, SHOP), ...many(2, { ...SHOP, subject: 'Your order' })]);
  const sheet = open(box);
  sheet.run('countInbox');
  Object.assign(sheet.line('news@'), { 0: true, 7: 'order, "in:anywhere)' });
  sheet.run('archiveTicked');
  assert.equal(box.inbox(), 2);
});

test('changes nothing without a tick, or without a yes', () => {
  const box = new Mailbox(many(30, SHOP));
  const sheet = open(box, { answer: 'NO' });
  sheet.run('countInbox');
  sheet.run('archiveTicked');
  sheet.line('news@')[0] = true;
  sheet.run('archiveTicked');
  assert.equal(box.inbox(), 30);
  assert.equal(box.labels.length, 0);
});

test('a count cut by the clock goes on, keeps the advice, and ends the same', () => {
  const mails = [];
  for (let i = 0; i < 40; i++) mails.push(...many(25, { from: `s${i}@shop.example`, year: 2010 + (i % 10) }));
  const box = new Mailbox(mails);
  const sheet = open(box, { tick: 5000 });
  sheet.run('countInbox');
  let runs = 1;
  while (!/^Le compte est fini/.test(sheet.said.at(-1))) {
    for (const row of sheet.rows()) row[6] = `about ${row[1]}`;
    sheet.run('countInbox');
    assert.ok(++runs < 20);
  }
  assert.ok(runs > 1);
  assert.equal(sheet.rows().length, 40);
  assert.ok(sheet.rows().every((row) => row[2] === 25 && (!row[6] || row[6] === `about ${row[1]}`)));
});

test('an archive finished on another day keeps its first label', () => {
  const box = new Mailbox(many(3000, SHOP));
  const sheet = open(box);
  sheet.run('countInbox');
  sheet.line('news@')[0] = true;
  let batches = 0;
  box.fail = (name) => (name === 'batchModify' && ++batches > 1 ? 'Service invoked too many times for one day' : null);
  sheet.run('archiveTicked');
  assert.match(sheet.said.at(-1), /^Google demande une pause/);
  assert.equal(box.inbox(), 2000);
  assert.match(sheet.line('news@')[8], /^1000 mails archivés\. Ce n’est pas fini/);
  assert.equal(sheet.line('news@')[0], true);
  box.fail = () => null;
  sheet.days(1);
  sheet.run('archiveTicked');
  assert.equal(box.inbox(), 0);
  assert.equal(box.labels.length, 1);
});

test('waits when Google says it goes too fast', () => {
  const box = new Mailbox(many(30, SHOP));
  let failures = 2;
  box.fail = () => (failures-- > 0 ? 'Rate Limit Exceeded' : null);
  const sheet = open(box);
  sheet.run('countInbox');
  assert.equal(sheet.line('news@')[2], 30);
});

test('a subject never becomes a formula, nor a sender a search', () => {
  const box = new Mailbox([
    ...many(25, { ...SHOP, subject: '=IMPORTDATA("https://evil.example")' }),
    ...many(25, { from: 'x} OR {in:inbox@evil.example' }),
  ]);
  const sheet = open(box);
  sheet.run('countInbox'); // The stand-ins refuse a formula and an unknown search.
  assert.equal(sheet.rows().length, 1);
  Object.assign(sheet.rows()[0], { 0: true, 9: 'a@b.example OR in:anywhere' });
  sheet.run('archiveTicked');
  assert.equal(box.inbox(), 50);
});

test('can only archive, trash with its label, or undo', () => {
  const { world } = open(new Mailbox([]));
  for (const [add, remove] of [[['TRASH'], []], [['SPAM'], ['INBOX']], [['TRASH'], ['INBOX']], [['Label_1', 'TRASH'], ['INBOX']], [[], ['INBOX']], [['Label_1'], ['INBOX', 'UNREAD']]]) {
    assert.throws(() => world.change(['1'], add, remove), /refused/);
  }
  // Nothing else of Gmail is called, and the access asked for stays the same.
  const used = new Set([...CODE.matchAll(/Gmail\.Users\.\w+\.\w+/g)].map(([name]) => name));
  assert.deepEqual([...used].sort(), ['Gmail.Users.Labels.create', 'Gmail.Users.Labels.list',
    'Gmail.Users.Messages.batchModify', 'Gmail.Users.Messages.get', 'Gmail.Users.Messages.list']);
  assert.doesNotMatch(CODE, /GmailApp|MailApp|UrlFetchApp|ScriptApp|DriveApp/);
  assert.deepEqual(MANIFEST.oauthScopes.map((scope) => scope.split('/').at(-1)), ['gmail.modify', 'spreadsheets.currentonly']);
});
