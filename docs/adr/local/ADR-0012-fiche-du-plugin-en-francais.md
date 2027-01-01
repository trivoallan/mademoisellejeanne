---
adr: ADR-0012
slug: fiche-du-plugin-en-francais
title: Documentation, commits et fiche du plugin en français
status: accepted
date: 2027-01-01
authors: [Tristan Rivoallan]
supersedes: [ADR-0002]
instructions:
  - "Write in French what newcomers and contributors read: the README, `docs/`, new ADRs in `docs/adr/local/`, release highlights, and the descriptions in `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`. So are commit messages, pull request titles and bodies. Keep the Conventional Commits types and scopes, and the section headings of an ADR, as they are."
  - "Write skills, code, comments and script messages in English."
traits:
  localization:
    language:
      default: english
      documentation: french
      commits: french
      code:
      comments:
---

# Documentation, commits et fiche du plugin en français

## Status

Accepted

## Context

L'ADR-0002 (documentation et commits en français) laissait en anglais les métadonnées du plugin. Or sa description est l'un des premiers textes que lit un nouveau, dans la page des plugins de Claude.

Jeanne s'adresse à un public francophone. Le mainteneur a décidé que tout ce que lisent les nouveaux est en français.

## Decision

La description du plugin et celle de la marketplace passent en français. Le reste de l'ADR-0002 ne change pas.

- **En français** : la documentation, les commits, les PR, les textes de version et la fiche du plugin.
- **En anglais** : les skills, le code, les commentaires et les messages des scripts.

## Consequences

### Positive

- Un nouveau lit la même langue de la fiche au premier briefing.

### Negative

- Qui ne lit pas le français ne comprend pas la fiche.

### Neutral

- Une version anglaise peut s'ajouter plus tard.

## Alternatives Considered

### Garder la fiche en anglais

Un public plus large la comprendrait, mais le README et l'installation qui suivent sont en français.

### Une fiche dans les deux langues

Il faudrait tenir deux textes à jour à chaque version.

## References

- [La langue de ce que lisent les nouveaux](https://github.com/trivoallan/mademoisellejeanne/issues/25)
