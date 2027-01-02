---
adr: ADR-0030
slug: un-echange-plutot-qu-un-monologue
title: Un échange plutôt qu'un monologue
summary: >-
  Un exemple de dialogue reste obligatoire pour chaque capacité et chaque guide.
  Il montre de préférence un échange entre le lecteur et Jeanne, plutôt qu'une
  réplique seule.
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes: [local/ADR-0028]
check: python3 -m unittest tests.test_dialogues
traits:
  dialogues:
    abilities: required
    guides: required
    form: exchange-preferred
instructions:
  - "Give an example of dialogue to each section of `docs/explications/fonctions-*.md`, and at least one to each page of `docs/guides/`. Write it as a quote whose lines open with `**Vous :**` or `**Jeanne :**`."
  - "Prefer an exchange to a monologue: one line from the reader and one from Jeanne, three lines at most. Either may speak first. Keep a line alone only when the other one would add nothing."
  - "Write lines that someone who does not know how Jeanne works understands. Give a direct link when Jeanne can give one."
---

# Un échange plutôt qu'un monologue

## Status

Accepted

## Context

L'[ADR-0028, un exemple de dialogue obligatoire](ADR-0028-un-exemple-de-dialogue-obligatoire.md), disait qu'une seule réplique suffit. Le 2 janvier 2027, 38 exemples sur 44 étaient des monologues, presque tous de Jeanne.

Le lecteur voyait ce qu'elle dit, mais pas ce qu'il faut lui dire.

## Decision

L'exemple reste obligatoire aux deux mêmes endroits : chaque partie des pages `fonctions-*.md`, et chaque guide.

Il montre de préférence **un échange** :

- une réplique du lecteur et une de Jeanne, trois répliques au plus ;
- l'un ou l'autre parle en premier ;
- une réplique reste seule quand l'autre n'apporterait rien.

`tests/test_dialogues.py` échoue quand un exemple manque. Il ne vérifie pas l'échange : c'est une préférence.

## Consequences

### Positive

- Le lecteur apprend quoi dire à Jeanne, et ce qu'elle répond.

### Negative

- Chaque exemple s'allonge d'une ligne ou deux.
- Un monologue peut revenir sans que le test le voie.

### Neutral

- Le tutoriel, la référence et les autres explications restent libres.

## Alternatives Considered

### Rendre l'échange obligatoire

Le test pourrait le vérifier. Mais il forcerait une réplique vide là où une seule suffit, comme après une phrase à copier.

### Garder l'ADR-0028

Les pages montreraient surtout Jeanne qui parle seule.

## References

- [ADR-0029, des exemples qui racontent une histoire](ADR-0029-des-exemples-qui-racontent-une-histoire.md)
