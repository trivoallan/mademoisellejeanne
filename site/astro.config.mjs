import { unified } from '@astrojs/markdown-remark';
import starlight from '@astrojs/starlight';
import { defineConfig } from 'astro/config';
import { menuOf, remarkPages, REPOSITORY } from './src/pages.mjs';

// build-channels.sh sets both, one value per channel (local ADR-0027).
const base = process.env.SITE_BASE ?? '/';
const ref = process.env.SITE_REF ?? 'main';

const guides = (...names) => names.map((name) => ({ slug: `guides/${name}` }));
const FEATURES = [
  'fonctions-suivi',
  'fonctions-courriels',
  'fonctions-classement',
  'fonctions-topo',
  'fonctions-controle',
  'fonctions-adaptation',
  'jeanne-en-situation',
].map((name) => ({ slug: `explications/${name}` }));
const DAILY = guides(
  'que-dire-a-jeanne',
  'programmer-un-topo',
  'repondre-et-corriger',
  'traiter-ses-courriels',
  'gerer-ses-actions',
  'suivre-une-affaire',
  'confier-ses-papiers',
  'faire-sa-revue',
  'mois-et-budget',
  'vider-sa-boite',
  'vider-une-tres-grosse-boite',
);
const HELP = guides('debloquer-jeanne', 'bloquer-les-outils', 'debrancher-jeanne');
const ADAPT = guides(
  'classer-par-theme',
  'dossier-existant',
  'comptes-google',
  'plusieurs-configurations',
);
const START = [
  { slug: 'explications/ce-que-jeanne-sait-faire' },
  { slug: 'explications/pourquoi-jeanne' },
  { slug: 'explications/avant-d-installer' },
  ...guides('installer-jeanne', 'installer-dans-antigravity'),
  ...menuOf('tutoriel'),
  ...guides('laisser-jeanne-agir'),
];
const placed = new Set([...START, ...FEATURES, ...DAILY, ...ADAPT, ...HELP].map(({ slug }) => slug));
// The pages of a folder that no list above names: a new page needs no line here.
const others = (folder) => menuOf(folder).filter(({ slug }) => !placed.has(slug));

const SITE = 'https://mademoiselle.incongru.org';
const PREVIEW = `${SITE}${base}apercu.jpg`;

export default defineConfig({
  site: SITE,
  base,
  // Pages that changed names: their old addresses still lead somewhere.
  redirects: {
    '/guides/programmer-un-passage': `${base}guides/programmer-un-topo/`,
    '/guides/programmer-un-point': `${base}guides/programmer-un-topo/`,
    '/explications/fonctions-point': `${base}explications/fonctions-topo/`,
    '/guides/debloquer-un-passage': `${base}guides/debloquer-jeanne/`,
    '/guides/ranger-par-theme': `${base}guides/classer-par-theme/`,
    '/guides/arreter-jeanne': `${base}guides/debrancher-jeanne/`,
    '/explications/qui-fait-quoi': `${base}explications/ce-que-jeanne-sait-faire/`,
    '/tutoriel/premiere-journee': `${base}tutoriel/premier-topo/`,
    '/guides/suivre-un-sujet': `${base}guides/suivre-une-affaire/`,
  },
  markdown: { processor: unified({ remarkPlugins: [[remarkPages, { base, ref }]] }) },
  integrations: [
    starlight({
      title: 'Mademoiselle Jeanne',
      locales: { root: { label: 'Français', lang: 'fr' } },
      // The pages live outside src/content/docs/, where Starlight looks for asides.
      markdown: { processedDirs: ['../docs', './src'] },
      // The released version beside the site's name, and a word set apart on the home's button.
      components: { SiteTitle: './src/SiteTitle.astro', Hero: './src/Hero.astro' },
      customCss: ['./src/grille.css', './src/identite.css', './src/steps.css', './src/listes.css', './src/accueil.css'],
      // The icon on a phone's home screen, then the picture a shared link shows. Its source is apercu.html.
      head: [
        { tag: 'link', attrs: { rel: 'apple-touch-icon', href: `${base}apple-touch-icon.png` } },
        { tag: 'meta', attrs: { property: 'og:image', content: PREVIEW } },
        { tag: 'meta', attrs: { property: 'og:image:alt', content: 'Mademoiselle Jeanne a plus d’un tour dans son sac…' } },
      ],
      social: [{ icon: 'github', label: 'GitHub', href: REPOSITORY }],
      // A command shows in full, on several lines if need be.
      expressiveCode: { defaultProps: { wrap: true } },
      // Only the group of the page being read is open. The glossary is for those who
      // write the pages: it keeps its address, without a line here.
      sidebar: [
        { label: 'Débuter', items: START },
        { label: 'Ce que Jeanne sait faire', items: FEATURES },
        { label: 'Au quotidien', items: [...DAILY, ...others('guides')] },
        { label: 'La mettre au parfum', items: ADAPT },
        { label: 'En cas de besoin', items: HELP },
        { label: 'Comprendre', items: others('explications') },
        { label: 'Référence', items: menuOf('reference') },
      ].map((group) => ({ ...group, collapsed: true })),
    }),
  ],
});
