---
adr: ADR-0002
slug: documentation-et-commits-en-francais
title: Documentation et commits en français
status: accepted
date: 2027-01-01
authors: [Tristan Rivoallan]
supersedes: [ontrack-engineering/ADR-0002]
instructions:
  - "Write the documentation in French: the README, `docs/`, new ADRs in `docs/adr/local/` and release highlights. So are commit messages, pull request titles and bodies. Keep the Conventional Commits types and scopes, and the section headings of an ADR, as they are."
  - "Write skills, code, comments, script messages and the plugin's metadata in English."
traits:
  localization:
    language:
      default: english
      documentation: french
      commits: french
      code:
      comments:
---

# Documentation et commits en français

## Status

Accepted

## Context

L'[ADR-0002 d'ontrack-engineering, localisation](../ontrack-engineering/ADR-0002-localization.md)
a été accepté le 1er janvier 2027 avec l'anglais partout. Le mainteneur l'a
relu le même jour et a choisi le français pour la documentation et les commits.
Il n'a pas donné de raison.

## Decision

La documentation et les commits sont en français. Tout le reste est en anglais.

- **En français** : le README, le glossaire, les nouveaux ADR, les textes de
  version, les messages de commit, les titres et les descriptions de PR.
- **En anglais** : les skills et leurs fiches, le code, les commentaires, les
  messages des scripts et les métadonnées du plugin.

Les skills restent en anglais par une décision antérieure du mainteneur : les
règles de l'assistant s'écrivent en anglais. Ce sont des instructions pour un
agent, pas de la documentation.

## Consequences

### Positive

- Le mainteneur écrit et relit la documentation dans sa langue.

### Negative

- Qui ne lit pas le français contribue plus difficilement, et suit mal
  l'historique.
- Il faut savoir quelle langue vaut où. Le glossaire tient les termes dans les
  deux.
- Les titres de Dependabot et l'en-tête « BREAKING CHANGES » du changelog
  restent en anglais : ces outils ne les traduisent pas.
- La longueur des phrases françaises n'est pas contrôlée. L'ADR-0028 d'ontrack-engineering,
  écriture, n'a fixé de limite que pour l'anglais.

### Neutral

- L'historique et les ADR acceptés avant celui-ci restent en anglais.
- L'assistant s'adresse toujours à chacun dans la langue de son fichier
  `jeanne.json`.

## Alternatives Considered

### Garder l'anglais partout

Une seule langue et aucune règle à retenir. Le mainteneur l'a écarté.

### La documentation seule en français

L'historique et le changelog seraient restés en anglais, à côté de textes de
version en français.

## References

- [Conventional Commits](https://www.conventionalcommits.org/fr/v1.0.0/)
