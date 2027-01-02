// What the site publishes, and where each link of a page goes. The pages stay
// plain Markdown that GitHub also shows: no frontmatter, a title as the first
// heading, relative links between them.
import { existsSync, readdirSync } from 'node:fs';
import path from 'node:path';

export const ROOT = path.resolve(import.meta.dirname, '../..');
export const REPOSITORY = 'https://github.com/trivoallan/mademoisellejeanne';

// The folders of docs/ for users. Contributors, agents and ADRs stay on GitHub.
// The only page that uses components. On GitHub, the README stands for it.
export const HOME = 'site/src/accueil.mdx';
export const FOLDERS = ['tutoriel', 'guides', 'reference', 'explications'];

// The path of a page on the site, or null when it is not published.
export function slugOf(file) {
  if (file === 'README.md' || file === HOME) return '';
  if (file === 'docs/glossary.md') return 'glossary';
  const page = /^docs\/(.+)\.md$/.exec(file)?.[1];
  return page && FOLDERS.includes(page.split('/')[0]) ? page : null;
}

// The menu entries of one folder, by file name. Starlight's own `autogenerate`
// finds no page outside src/content/docs/.
export function menuOf(folder) {
  const directory = path.join(ROOT, 'docs', folder);
  if (!existsSync(directory)) return [];
  return readdirSync(directory, { recursive: true })
    .filter((file) => file.endsWith('.md'))
    .sort()
    .map((file) => ({ slug: `${folder}/${file.slice(0, -3).split(path.sep).join('/')}` }));
}

// Where `url`, written in `from`, leads on the site. `from` is relative to the
// root of the repository. Throws on a link to a file that does not exist.
export function resolveLink(url, from, { base, ref }) {
  if (/^([a-z][a-z+.-]*:|#|\/)/i.test(url)) return url;
  const target = path.posix.join(path.posix.dirname(from), url);
  const [file, anchor] = target.split('#');
  if (!existsSync(path.join(ROOT, file))) throw new Error(`${from}: broken link ${url}`);
  const hash = anchor ? `#${anchor}` : '';
  const slug = slugOf(file);
  if (slug === null) return `${REPOSITORY}/blob/${ref}/${file}${hash}`;
  return `${base}${slug}${slug ? '/' : ''}${hash}`;
}

const relative = (file) => path.relative(ROOT, file).split(path.sep).join('/');

// The asides of Starlight and their titles, by the GitHub alert that stands for each.
const ASIDES = { WARNING: ['caution', 'Attention'], TIP: ['tip', 'Conseil'] };

// `> [!WARNING]` is an alert on GitHub. Here it becomes one of Starlight's asides.
function dressAlert(node, from) {
  const text = node.children[0]?.children?.[0];
  const marker = text?.type === 'text' && /^\[!(\w+)\]\s*/.exec(text.value);
  if (!marker) return;
  const aside = ASIDES[marker[1]];
  if (!aside) throw new Error(`${from}: unknown alert ${marker[1]}, use ${Object.keys(ASIDES).join(', ')}`);
  text.value = text.value.slice(marker[0].length);
  const [name, title] = aside;
  const label = { type: 'paragraph', data: { directiveLabel: true }, children: [{ type: 'text', value: title }] };
  Object.assign(node, { type: 'containerDirective', name, children: [label, ...node.children] });
}

// French typography, which the pages leave to the site: a space that never breaks
// inside « » and before ; : ! ?, and curly apostrophes.
export function typeset(text) {
  return text
    .replace(/ (?=[;!?])/g, '\u202f')
    .replace(/ (?=[:»])|(?<=«) /g, '\u00a0')
    .replace(/(?<=\p{L})'(?=\p{L})/gu, '\u2019');
}

// What a shared link says of a page: its first paragraph, without the Markdown.
// Titles, lists, quotes, tables, code and comments are not paragraphs.
export function summaryOf(markdown) {
  const paragraph = markdown.split(/\n\s*\n/).map((block) => block.trim()).find((block) => block && !/^(#|>|\||```|<|[-*] |\d+\. )/.test(block));
  return paragraph && typeset(paragraph.replace(/\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/\*\*|`/g, '').replace(/\s+/g, ' '));
}

// A list whose every item is `**[Title](page.md)** : what it is` becomes cards.
// Drawn by listes.css.
const CARD_TEXT = /^ : (.)/u;
function dressList(node) {
  const items = node.children.map((item) => item.children[0]?.children ?? []);
  const isCard = ([title, text, ...others]) =>
    !others.length && title?.children?.[0]?.type === 'link' && text?.type === 'text' && CARD_TEXT.test(text.value);
  if (!items.every(isCard)) return;
  node.data = { hProperties: { class: 'jeanne-cards', role: 'list' } };
  for (const [, text] of items) {
    const value = text.value.replace(CARD_TEXT, (_, first) => first.toUpperCase());
    Object.assign(text, { type: 'emphasis', data: { hName: 'span' }, children: [{ type: 'text', value }] });
    delete text.value;
  }
}

// A paragraph that holds one link in bold, and nothing else, is a button. GitHub
// shows the link in bold. Drawn by identite.css.
function dressButton(node) {
  const [strong, ...others] = node.children;
  if (others.length || strong?.type !== 'strong') return;
  if (strong.children.length === 1 && strong.children[0].type === 'link') node.data = { hProperties: { class: 'jeanne-button' } };
}

// Starlight shows the title itself, so the first heading leaves the body.
export function remarkPages(options) {
  const visit = (node, from) => {
    if (node.type === 'link' || node.type === 'definition') node.url = resolveLink(node.url, from, options);
    if (node.type === 'text') node.value = typeset(node.value);
    if (node.type === 'blockquote') dressAlert(node, from);
    if (node.type === 'paragraph') dressButton(node);
    // Drawn by steps.css.
    if (node.type === 'list' && node.ordered) node.data = { hProperties: { class: 'sl-steps', role: 'list' } };
    node.children?.forEach((child) => {
      if (child.type === 'list' && !child.ordered) dressList(child);
      visit(child, from);
    });
  };
  return (tree, file) => {
    const title = tree.children.findIndex((node) => node.type === 'heading' && node.depth === 1);
    if (title !== -1) tree.children.splice(title, 1);
    visit(tree, relative(file.path));
  };
}
