import { readFile } from 'node:fs/promises';
import { defineCollection } from 'astro:content';
import { glob, type Loader } from 'astro/loaders';
import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';
import { FOLDERS, HOME, slugOf, summaryOf, typeset } from './pages.mjs';

const pages = glob({
  base: '..',
  pattern: [HOME, 'docs/glossary.md', `docs/{${FOLDERS.join(',')}}/**/*.md`],
  generateId: ({ entry }) => slugOf(entry) || 'index',
});

// Under next/, each page leads back to the released documentation.
const released = process.env.SITE_RELEASED;
const banner = released && {
  content: `Ces pages décrivent la prochaine version de Jeanne. <a href="${released}">Lire celles de la version publiée</a>.`,
};

// The title is the page's first heading and its description the first paragraph,
// so that no page needs a frontmatter. Only the home page has one.
const loader: Loader = {
  name: 'repository-pages',
  load: (context) =>
    pages.load({
      ...context,
      parseData: async (entry) => {
        const markdown = await readFile(entry.filePath!, 'utf8');
        const title = /^# (.+)$/m.exec(markdown)?.[1];
        const data = { title: title && typeset(title), description: summaryOf(markdown) };
        return context.parseData({ ...entry, data: { ...data, ...(banner && { banner }), ...entry.data } });
      },
    }),
};

// Without these, the search answers in English on a French page.
const search = {
  'pagefind.clear_search': 'Effacer',
  'pagefind.load_more': 'Afficher plus de résultats',
  'pagefind.search_label': 'Rechercher dans ce site',
  'pagefind.zero_results': 'Aucun résultat pour « [SEARCH_TERM] »',
  'pagefind.many_results': '[COUNT] résultats pour « [SEARCH_TERM] »',
  'pagefind.one_result': '[COUNT] résultat pour « [SEARCH_TERM] »',
  'pagefind.alt_search': 'Aucun résultat pour « [SEARCH_TERM] ». Voici ceux de « [DIFFERENT_TERM] »',
  'pagefind.search_suggestion': 'Aucun résultat pour « [SEARCH_TERM] ». Essayez plutôt :',
  'pagefind.searching': 'Recherche de « [SEARCH_TERM] »...',
};

export const collections = {
  docs: defineCollection({ loader, schema: docsSchema() }),
  i18n: defineCollection({ loader: () => [{ id: 'fr', ...search }], schema: i18nSchema() }),
};
