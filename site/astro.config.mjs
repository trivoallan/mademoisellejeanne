import { unified } from '@astrojs/markdown-remark';
import starlight from '@astrojs/starlight';
import { defineConfig } from 'astro/config';
import { remarkPages, REPOSITORY } from './src/pages.mjs';

// build-channels.sh sets both, one value per channel (local ADR-0010).
const base = process.env.SITE_BASE ?? '/mademoisellejeanne/';
const ref = process.env.SITE_REF ?? 'main';

export default defineConfig({
  site: 'https://trivoallan.github.io',
  base,
  markdown: { processor: unified({ remarkPlugins: [[remarkPages, { base, ref }]] }) },
  integrations: [
    starlight({
      title: 'Mademoiselle Jeanne',
      locales: { root: { label: 'Français', lang: 'fr' } },
      social: [{ icon: 'github', label: 'GitHub', href: REPOSITORY }],
      // Each group follows its folder: a new page needs no line here.
      sidebar: [
        { label: 'Commencer', items: [{ slug: 'index' }, { autogenerate: { directory: 'tutoriel' } }] },
        { label: 'Comprendre', items: [{ autogenerate: { directory: 'explications' } }] },
        { label: 'Guides', items: [{ autogenerate: { directory: 'guides' } }] },
        { label: 'Référence', items: [{ autogenerate: { directory: 'reference' } }, { slug: 'glossary' }] },
      ],
    }),
  ],
});
