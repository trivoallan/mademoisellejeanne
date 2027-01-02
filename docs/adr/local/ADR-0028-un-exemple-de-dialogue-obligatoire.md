---
adr: ADR-0028
slug: un-exemple-de-dialogue-obligatoire
title: Un exemple de dialogue obligatoire
summary: >-
  Chaque capacité de « Ce que Jeanne sait faire » et chaque guide montrent un
  exemple de dialogue avec Jeanne. Un test le vérifie.
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes: []
check: python3 -m unittest tests.test_dialogues
traits:
  dialogues:
    abilities: required
    guides: required
instructions:
  - "Give an example of dialogue to each section of `docs/explications/fonctions-*.md`, and at least one to each page of `docs/guides/`. Write it as a quote that opens with `**Vous :**` or `**Jeanne :**`."
  - "Write a line that someone who does not know how Jeanne works understands. Give a direct link when Jeanne can give one."
---

# Un exemple de dialogue obligatoire

## Status

Accepted

## Context

Les pages « Ce que Jeanne sait faire » s'adressent à qui hésite à installer Jeanne. Un exemple y montre ce qu'on lui dit, ou ce qu'elle répond.

Rien ne l'exigeait. Cinq capacités n'en avaient pas, comme « Relancer sans y penser ». Deux guides sur dix-huit non plus.

## Decision

Un exemple de dialogue est obligatoire à deux endroits :

- **chaque capacité** de « Ce que Jeanne sait faire », donc chaque partie des pages `fonctions-*.md` ;
- **chaque guide**, une fois au moins dans la page.

Une seule réplique suffit, de Jeanne ou du lecteur. Elle se comprend sans connaître le fonctionnement de Jeanne.

`tests/test_dialogues.py` échoue quand un exemple manque.

## Consequences

### Positive

- Le lecteur entend Jeanne avant de l'installer.
- Un oubli se voit avant la fusion.

### Negative

- Les pages s'allongent, alors que leur temps de lecture est limité.
- Le test voit qu'un exemple existe, pas qu'il est bon.

### Neutral

- Le tutoriel, la référence et les autres explications restent libres.

## Alternatives Considered

### Un exemple seulement quand il éclaire

C'était l'usage. Chaque page en décidait, et des capacités restaient sans exemple.

### Seulement les capacités

Les guides auraient gardé leurs exemples sans y être tenus.

## References

- [ADR-0029, des exemples qui racontent une histoire](ADR-0029-des-exemples-qui-racontent-une-histoire.md)
