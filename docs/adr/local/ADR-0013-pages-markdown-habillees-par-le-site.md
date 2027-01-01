---
adr: ADR-0013
slug: pages-markdown-habillees-par-le-site
title: Les pages en Markdown, habillées par le site
summary: >-
  Les pages de docs/ restent du Markdown que GitHub affiche aussi. Le site en
  tire des encarts et des étapes. Seul son accueil emploie les composants de
  Starlight.
status: accepted
date: 2027-01-01
authors: [Tristan Rivoallan]
supersedes: [ADR-0010]
check: npx --no-install ontrack-engineering-check ADR-0008
traits:
  docs:
    tool: starlight
    root: docs/
    audience: public
    channels: [release, main]
instructions:
  - "Write a user page as plain Markdown in `docs/tutoriel/`, `docs/guides/`, `docs/reference/` or `docs/explications/`: its title as the first heading, no frontmatter, no component, relative links. The site's menu follows the folders."
  - "Set apart in a GitHub alert, two per page at most: `[!WARNING]` for a risk, `[!NOTE]` for what was never tried, `[!TIP]` for advice. Number a list only when its items are steps: the site draws it as such."
---

# Les pages en Markdown, habillées par le site

## Status

Accepted

## Context

L'ADR-0010 (la documentation sur un site Starlight) a mis en ligne les pages telles quelles. Starlight propose des [composants](https://starlight.astro.build/fr/components/using-components/), comme les encarts et les étapes. Ils demandent des pages en MDX ou en Markdoc, que GitHub affiche mal.

L'accueil est le README, écrit pour GitHub. Or l'annonce vise des gens qui ne connaissent pas GitHub.

## Decision

Le site, son hébergement et ses deux versions ne changent pas : la dernière version publiée à la racine, `main` sous `next/`.

- **Les pages restent en Markdown.** `site/src/pages.mjs` change les alertes de GitHub en encarts, et les listes numérotées en étapes.
- **Trois encarts** : un risque, une chose jamais essayée, un conseil. Deux au plus par page, sinon les risques ne se voient plus.
- **L'accueil devient une page du site**, avec des composants : `site/src/accueil.mdx`. Sur GitHub, le README garde ce rôle, sans sommaire.
- **Seules les pages pour l'utilisateur** sont publiées. Un lien vers un fichier absent, ou une alerte inconnue, fait échouer la construction.

## Consequences

### Positive

- Un seul texte, lisible sur GitHub comme sur le site.
- Aucune dépendance de plus : quelques lignes et une feuille de style suffisent.

### Negative

- Ni onglets ni cartes dans les pages.
- GitHub titre les alertes en anglais.
- Le style des étapes est à nous, dans `site/src/steps.css`. Il ne suivra pas celui de Starlight.

### Neutral

- Le site garde les couleurs de Starlight, sans logo.

## Alternatives Considered

### Passer les pages en MDX

Tous les composants seraient possibles, mais les pages se liraient mal sur GitHub.

### L'extension `starlight-github-alerts`

Elle fait les encarts, mais pas les étapes, et ajoute une dépendance pour quelques lignes.

## References

- [Starlight](https://starlight.astro.build/)
