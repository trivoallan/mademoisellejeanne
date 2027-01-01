import { unified } from '@astrojs/markdown-remark';
import starlight from '@astrojs/starlight';
import { defineConfig } from 'astro/config';
import { menuOf, remarkPages, REPOSITORY } from './src/pages.mjs';

// build-channels.sh sets both, one value per channel (local ADR-0013).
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
      // The pages live outside src/content/docs/, where Starlight looks for asides.
      markdown: { processedDirs: ['../docs'] },
      customCss: ['./src/steps.css'],
      social: [{ icon: 'github', label: 'GitHub', href: REPOSITORY }],
      // Each group follows its folder: a new page needs no line here.
      sidebar: [
        { label: 'Commencer', items: [{ slug: 'index' }, ...menuOf('tutoriel')] },
        { label: 'Comprendre', items: [...menuOf('explications')] },
        { label: 'Guides', items: [...menuOf('guides')] },
        { label: 'Référence', items: [...menuOf('reference'), { slug: 'glossary' }] },
      ],
    }),
  ],
});
