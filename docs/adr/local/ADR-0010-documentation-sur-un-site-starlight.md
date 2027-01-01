---
adr: ADR-0010
slug: documentation-sur-un-site-starlight
title: La documentation sur un site Starlight
summary: >-
  Starlight publie les pages de docs/ sur GitHub Pages : la dernière version à
  la racine, main sous next/. Les pages restent du Markdown que GitHub affiche
  aussi.
status: accepted
date: 2027-01-01
authors: [Tristan Rivoallan]
supersedes: [ontrack-engineering/ADR-0008]
check: npx --no-install ontrack-engineering-check ADR-0008
traits:
  docs:
    tool: starlight
    root: docs/
    audience: public
    channels: [release, main]
instructions:
  - "Write a user page as plain Markdown in `docs/tutoriel/`, `docs/guides/`, `docs/reference/` or `docs/explications/`: its title as the first heading, no frontmatter, relative links. The site's menu follows the folders, and its home page is the README."
---

# La documentation sur un site Starlight

## Status

Accepted

## Context

L'[ADR-0008, documentation](../ontrack-engineering/ADR-0008-documentation.md) se passait de site, car la documentation tenait dans le README et quelques pages. Trois choses ont changé :

- le plan de documentation en prévoit une vingtaine ;
- le dépôt est public, et l'annonce vise des gens qui ne connaissent pas GitHub ;
- une page de présentation doit être hébergée sur GitHub.

## Decision

Starlight construit le site, et GitHub Pages l'héberge.

- **L'accueil** est le README. Le menu suit les dossiers de `docs/`.
- **Seules les pages pour l'utilisateur** sont publiées. Celles des contributeurs et des agents, les ADR et les textes de version restent sur GitHub.
- **Les pages ne changent pas.** Le site tire le titre du premier intertitre et réécrit les liens. GitHub les affiche donc toujours bien.
- **La racine montre la dernière version publiée**, celle que la marketplace installe. `main` se lit sous `next/`, avec un bandeau. Une version sortie avant le site n'a rien à montrer : `main` prend alors la racine.
- **Un lien vers un fichier absent** fait échouer la construction, donc la pull request.

Le site vit dans `site/`, avec ses propres dépendances. Le zip du plugin ne le contient pas.

## Consequences

### Positive

- Un menu et une recherche, sans sommaire à tenir pour le site.
- Le lecteur voit les pages de la version qu'il a installée.

### Negative

- Environ 370 paquets npm à tenir à jour, pour la construction seulement.
- Un déploiement de plus à surveiller.
- Le contrôle d'ontrack lit encore l'ancienne valeur jusqu'à `ontrack-engineering` 0.15. Il ne sert qu'à partir de la 0.16.0. D'ici là, la construction du site sur chaque pull request en tient lieu.
- Le README garde son sommaire pour qui le lit sur GitHub.

### Neutral

- La page de présentation n'est pas encore écrite. Elle pourra remplacer le README à l'accueil.

## Alternatives Considered

### Rester sans site

Rien à construire, et vingt pages courtes se lisent sur GitHub. Mais il n'y a ni recherche ni menu, et `main` y devance la version installée.

### Un titre dans l'en-tête de chaque page

C'est l'usage de Starlight. GitHub afficherait cet en-tête en tableau, en haut de chaque page.

## References

- [Starlight](https://starlight.astro.build/)
