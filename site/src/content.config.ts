import { readFile } from 'node:fs/promises';
import { defineCollection } from 'astro:content';
import { glob, type Loader } from 'astro/loaders';
import { docsSchema } from '@astrojs/starlight/schema';
import { FOLDERS, HOME, slugOf, typeset } from './pages.mjs';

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

// The title is the page's first heading, so that no page
// needs a frontmatter. Only the home page has one.
const loader: Loader = {
  name: 'repository-pages',
  load: (context) =>
    pages.load({
      ...context,
      parseData: async (entry) => {
        const title = /^# (.+)$/m.exec(await readFile(entry.filePath!, 'utf8'))?.[1];
        return context.parseData({ ...entry, data: { title: title && typeset(title), ...(banner && { banner }), ...entry.data } });
      },
    }),
};

export const collections = { docs: defineCollection({ loader, schema: docsSchema() }) };
