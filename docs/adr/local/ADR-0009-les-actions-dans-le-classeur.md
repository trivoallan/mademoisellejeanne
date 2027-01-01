---
adr: ADR-0009
slug: les-actions-dans-le-classeur
title: Les actions dans le classeur, Trello en option
status: accepted
date: 2027-01-01
authors: [Tristan Rivoallan]
instructions:
  - "Keep the user's actions in one place: the actions tab of their spreadsheet by default, or Trello if they ask for it, never both. Never require a Trello account. Write a rule about actions once, in the skill `board`, and keep what differs in its two sheets."
---

# Les actions dans le classeur, Trello en option

## Status

Accepted

## Context

Trello était le seul compte que Jeanne faisait créer en plus de Google. Chaque compte exigé peut écarter des gens, et l'outil s'ouvre au grand public.

L'utilisateur attend que ses affaires soient suivies et ses oublis rattrapés. Le board n'est qu'un moyen, et le classeur existe déjà.

## Decision

Les actions vivent par défaut dans une feuille du classeur. Trello reste possible pour qui le demande.

- **Un seul endroit par configuration.** L'ouverture refuse des réglages qui nomment les deux.
- **Les mêmes règles.** Une ligne vaut une carte, et un état vaut une colonne.
- **Rien n'est effacé.** Une action terminée passe à l'état « classé ».
- **Une colonne remplace l'historique.** Elle garde l'état que Jeanne a vu en dernier. Un écart dit que l'utilisateur est passé par là.
- **Les notes sont à l'utilisateur.** Le garde-fou refuse de modifier cette colonne.
- **Les installations existantes gardent Trello.** Le déménagement se demande, et ne change rien dans Trello.

## Consequences

### Positive

- Un nouveau n'a plus qu'un compte Google et cinq connecteurs à prévoir.
- Chaque configuration a sa propre liste, fermée aux autres.

### Negative

- Chaque passage est à essayer des deux façons.
- Rien ne prévient d'une échéance entre deux passages.
- Une ligne supprimée à la main ne laisse pas de trace, et Jeanne peut la proposer de nouveau.

### Neutral

- Qui suit des actions à plusieurs garde Trello, car le classeur est privé.

## Alternatives Considered

### Trello obligatoire

C'était le premier choix, le même jour. Il demandait un compte de plus à chaque nouveau.

### La feuille seule

Les installations existantes auraient dû déménager, et les boards partagés n'auraient plus eu de place.

### Google Tasks

Son connecteur officiel demande à chaque utilisateur un projet Google Cloud.

## References

- Le skill `board` porte les règles, et `setup` le déménagement.
