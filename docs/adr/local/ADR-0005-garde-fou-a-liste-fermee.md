---
adr: ADR-0005
slug: garde-fou-a-liste-fermee
title: Un garde-fou à liste fermée
status: accepted
date: 2027-01-01
authors: [Tristan Rivoallan]
supersedes: []
instructions:
  - "Give every connector tool a ruling in `scripts/guard.py`: read, change or refused. The guard refuses any tool or argument it does not list, reads included. When a skill needs a new one, add it there with a test, in the same pull request, and never guess from a tool's name what it does."
---

# Un garde-fou à liste fermée

## Status

Accepted

## Context

Le garde-fou doit tenir deux interdits : ne rien envoyer, ne rien supprimer. Il ne dispose que du nom de l'outil et de ses arguments.

Les connecteurs ne dépendent pas du plugin. Ils ajoutent des outils et des arguments sans prévenir. Le nom d'un outil ne dit pas toujours ce qu'il fait.

## Decision

Le garde-fou tient la liste des outils de chaque connecteur dont l'assistant se sert. Chaque outil y a une règle : lecture, changement ou refus.

- **Un outil absent de la liste** est refusé, même en lecture.
- **Un changement** n'est permis que si un skill le décrit, et avec les seuls arguments prévus.
- **Aucun réglage** ne permet à l'utilisateur d'ajouter une exception.

## Consequences

### Positive

- Une nouveauté d'un connecteur ne passe pas avant d'avoir été lue.
- Un test vérifie que chaque outil connu a une règle, et une seule.

### Negative

- Un outil renommé ou ajouté attend une mise à jour du plugin.
- Les autres connecteurs ne répondent plus dans une session de l'assistant.

### Neutral

- Le garde-fou ne sait pas si un board ou un dossier est déjà partagé. Les skills le vérifient.

## Alternatives Considered

### Juger un outil à son nom

Un nom inconnu oblige à deviner, et une erreur ne se voit qu'après coup.

### Laisser l'utilisateur tenir sa propre liste

Le garde-fou laisserait passer un outil dont il ne sait pas ce qu'il fait.

### Permettre tout ce qui se défait

Archiver un board entier se défait, mais aucun skill ne le demande. Une erreur toucherait plus que le travail de l'assistant.
