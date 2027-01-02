---
adr: ADR-0026
slug: une-application-github-pour-les-versions
title: Une application GitHub pour les versions
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes: []
check: grep -q 'actions/create-github-app-token' .github/workflows/release.yml
instructions:
  - "Never print, copy or ask for the private key of the release app. Only the `release-please` job of `release.yml` reads it."
---

# Une application GitHub pour les versions

## Status

Accepted

## Context

L'[ADR-0021, des contrôles qui bloquent](ADR-0021-des-controles-qui-bloquent-la-fusion.md) exige des contrôles verts avant chaque fusion. Il écartait un jeton à part pour release-please.

Or GitHub ne lance pas seul les contrôles d'une pull request ouverte avec le jeton intégré. Une personne doit les approuver, et recommencer après chaque mise à jour.

## Decision

Une application GitHub, privée et installée sur ce seul dépôt, ouvre la pull request de version.

- **Ses droits** : écrire le contenu, les pull requests et les issues. Rien d'autre.
- **Son jeton** est créé à chaque lancement, et ne dure qu'une heure.
- **Sa clé** est un secret du dépôt. Seul le job `release-please` la lit.

Ce choix remplace, sur ce seul point, ce que disait l'ADR-0021. La règle de fusion ne change pas.

## Consequences

### Positive

- Les contrôles de la pull request de version partent seuls.
- Le jeton intégré de ce job n'a plus aucun droit.

### Negative

- La clé n'expire pas. Il faut la remplacer si elle fuite.
- Sans la clé, plus aucune version ne sort.

### Neutral

- Un tag ne publie plus le site. Le workflow `release` s'en charge.

## Alternatives Considered

### Approuver à la main

Rien à installer, mais un geste de plus à chaque mise à jour.

### Un jeton personnel

Plus rapide à créer. Il expire, et agit au nom du mainteneur.

### Lancer les contrôles par `workflow_dispatch`

Aucun secret, mais GitHub ne compte pas ces contrôles pour la fusion.

## References

- [Le jeton intégré de GitHub](https://docs.github.com/en/actions/concepts/security/github_token)
- [Contrôles exigés : ce que GitHub compte](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)
