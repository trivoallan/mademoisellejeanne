---
adr: ADR-0027
slug: deux-encarts-risque-et-conseil
title: Deux encarts, le risque et le conseil
summary: >-
  Les pages restent du Markdown, que le site habille. Un encart signale un
  risque ou donne un conseil. Aucun ne dit plus qu'une fonction n'a pas encore
  servi.
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes: [ADR-0013]
check: npx --no-install ontrack-engineering-check ADR-0008
traits:
  docs:
    tool: starlight
    root: docs/
    audience: public
    channels: [release, main]
instructions:
  - "Write a user page as plain Markdown in `docs/tutoriel/`, `docs/guides/`, `docs/reference/` or `docs/explications/`: its title as the first heading, no frontmatter, no component, relative links. The site's menu follows the folders."
  - "Set apart in a GitHub alert, two per page at most: `[!WARNING]` for a risk, `[!TIP]` for advice. Never set apart that a feature was not tried yet: keep only what the reader must watch for, in a plain sentence. Number a list only when its items are steps: the site draws it as such."
---

# Deux encarts, le risque et le conseil

## Status

Accepted

## Context

L'ADR-0013 (les pages en Markdown, habillées par le site) prévoyait trois encarts. Le troisième, « À l'essai », signalait ce qui n'avait jamais servi. Dix pages en portaient un. Le README dit déjà que Jeanne est à peine éprouvée.

Le reste de l'ADR-0013 convient, et est repris ici.

## Decision

Le site, son hébergement et ses deux versions ne changent pas : la dernière version publiée à la racine, `main` sous `next/`.

- **Les pages restent en Markdown.** `site/src/pages.mjs` change les alertes de GitHub en encarts, et les listes numérotées en étapes.
- **Deux encarts** : un risque et un conseil. Deux au plus par page, sinon les risques ne se voient plus.
- **L'accueil devient une page du site**, avec des composants : `site/src/accueil.mdx`. Sur GitHub, le README garde ce rôle, sans sommaire.
- **Seules les pages pour l'utilisateur** sont publiées. Un lien vers un fichier absent, ou une alerte inconnue, fait échouer la construction.

## Consequences

### Positive

- Un seul texte, lisible sur GitHub comme sur le site.
- Aucune dépendance de plus : quelques lignes et une feuille de style suffisent.

### Negative

- Une page ne dit plus qu'une fonction n'a jamais servi.
- Ni onglets ni cartes dans les pages.
- GitHub titre les alertes en anglais.
- Le style des étapes est à nous, dans `site/src/steps.css`. Il ne suivra pas celui de Starlight.

### Neutral

- Le site garde les couleurs de Starlight, sans logo.

## Alternatives Considered

### Garder l'encart « À l'essai »

Il prévenait le lecteur, mais revenait de page en page sans rien lui apprendre à faire.

### Passer les pages en MDX

Tous les composants seraient possibles, mais les pages se liraient mal sur GitHub.

### L'extension `starlight-github-alerts`

Elle fait les encarts, mais pas les étapes, et ajoute une dépendance pour quelques lignes.

## References

- [Starlight](https://starlight.astro.build/)
