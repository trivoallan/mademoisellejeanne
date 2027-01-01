---
adr: ADR-0003
slug: longueur-des-phrases-francaises
title: Longueur des phrases françaises
status: accepted
date: 2027-01-01
authors: [Tristan Rivoallan]
supersedes: [ontrack-engineering/ADR-0028]
check: >-
  npx --no-install ontrack-engineering-check ADR-0028
  && grep -qx 'max. 25' .vale/styles/SentenceLength/French.yml
  && grep -qx 'SentenceLength.French = YES' .vale.ini
instructions:
  - "Write the glossary's term at `writing.glossary`, never a form from the `avoid <language>` column of the language you write. For a term it lacks, follow `writing.loanwords`, and propose an entry in a pull request."
  - "Put one idea in each sentence, within `writing.sentence_length` words for its language. List three or more parallel items or steps. Keep the reasoning in prose."
traits:
  writing:
    glossary: docs/glossary.md
    loanwords: keep
    sentence_length:
      english: 25
      french: 25
    summary:
      adr: 40
      change: none
      track: none
---

# Longueur des phrases françaises

## Status

Accepted

## Context

L'[ADR-0028 d'ontrack-engineering, écriture](../ontrack-engineering/ADR-0028-writing.md)
a été accepté quand le dépôt s'écrivait en anglais. Il ne fixe donc pas de
limite pour le français. L'[ADR-0002, documentation et commits en français](ADR-0002-documentation-et-commits-en-francais.md)
a changé la langue de la documentation, qui s'est retrouvée sans contrôle de
longueur.

## Decision

Une phrase française compte 25 mots au plus, comme une phrase anglaise. C'est
la valeur que conseille ontrack-engineering. Le reste de l'ADR remplacé est
repris sans changement : le glossaire, les emprunts et les résumés.

Vale signale les phrases trop longues du README et de `docs/`, sans bloquer.

## Consequences

### Positive

- La documentation a la même règle que les skills.

### Negative

- Le contrôle d'ontrack-engineering lit les valeurs de l'ADR remplacé. La limite
  française est donc vérifiée par deux commandes ajoutées à la sienne.

### Neutral

- Les ADR écrits en anglais avant le changement de langue sont laissés de côté.

## Alternatives Considered

### Laisser le français sans limite

La documentation aurait échappé à une règle que le mainteneur a adoptée pour
tous les textes.

## References

- L'ADR remplacé donne la source de la limite de 25 mots.
