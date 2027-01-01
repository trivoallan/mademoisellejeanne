---
adr: ADR-0008
slug: une-configuration-par-compte-google
title: Une configuration par compte Google
status: accepted
date: 2027-01-01
authors: [Tristan Rivoallan]
instructions:
  - "Keep configurations sealed off: one Google account each, one configuration per conversation. Never let a pass read the Google account of another configuration, beyond the search that lists the spreadsheets by title."
---

# Une configuration par compte Google

## Status

Accepted

## Context

Une même personne peut tenir plusieurs vies administratives : la sienne, celle d'une association, celle d'un proche. Jeanne ne connaissait qu'un classeur par compte Claude, et s'arrêtait si elle en trouvait deux.

Claude sait relier plusieurs comptes Google, et donne à chacun ses propres outils. Le garde-fou peut donc les distinguer.

## Decision

Une configuration vit entièrement dans un compte Google : classeur, journal, pièces, mails et agenda. Un compte n'appartient qu'à une configuration.

- **La liste** vient d'une recherche par titre dans chaque Drive relié. Aucun registre n'est tenu à part.
- **Le choix** se fait au début de la conversation, et n'y change plus. Le garde-fou ferme ensuite les autres comptes Google.
- **Sans nom**, Jeanne demande laquelle ouvrir. Un passage programmé s'arrête.

## Consequences

### Positive

- Rien ne passe d'une configuration à l'autre par Google.
- Une installation unique ne change pas.

### Negative

- Chaque configuration demande cinq connexions de plus.
- Ajouter une deuxième configuration oblige à nommer la première dans ses tâches programmées.

### Neutral

- Trello et YNAB restent communs. Seules les consignes séparent leurs contenus.

## Alternatives Considered

### Tous les classeurs dans le compte principal

Le titulaire du compte principal aurait pu lire tous les journaux.

### Une configuration par défaut

Un oubli aurait rangé des mails au mauvais endroit.

## References

- Le skill `pass` dit comment choisir une configuration, et `setup` comment en ajouter une.
