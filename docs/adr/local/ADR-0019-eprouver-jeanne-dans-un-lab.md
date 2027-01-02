---
adr: ADR-0019
slug: eprouver-jeanne-dans-un-lab
title: Éprouver Jeanne dans un lab, hors de la CI
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes: []
check: '! grep -rn -e run.lab -e lab/ .github/workflows'
instructions:
  - "Try Jeanne's conversations in the lab, with simulated people and a fake Google. A person starts it by hand, on their own Claude plan: never run it in a workflow, and never with an API key. Never publish its conversations, nor commit them."
traits:
  lab:
    runs: by-hand
    billing: subscription
    transcripts: private
---

# Éprouver Jeanne dans un lab, hors de la CI

## Status

Accepted

## Context

Les tests contrôlent les scripts de Jeanne, pas ses mots. Un défaut de conversation ne se voyait donc qu'avec une vraie personne.

## Decision

Des personnes simulées parlent à Jeanne dans un faux Gmail et un faux agenda.

- **Le lab se lance à la main**, sur l'ordinateur et l'abonnement Claude de qui le lance.
- **Un programme contrôle les actions**, puis un agent juge relit la conversation. Le programme l'emporte.
- **Le code est public**, hors du plugin installé. Les conversations restent sur l'ordinateur, car elles peuvent montrer une faille.

## Consequences

### Positive

- Un défaut se corrige avant qu'une vraie personne le rencontre.
- Aucun vrai compte n'est lu, et aucune clé d'API n'est à protéger.

### Negative

- Une pull request peut être fusionnée sans que personne ait joué les scènes.
- Les scènes consomment les limites de l'abonnement.

### Neutral

- Le lab tourne dans Claude Code. Il ne prouve rien sur claude.ai, ni sur le soulagement d'une vraie personne.

## Alternatives Considered

### Un lancement automatique sur GitHub

Chaque pull request serait éprouvée. Il faudrait une clé d'API payante dans la CI, et les conversations passeraient par un dépôt public.

## References

- [Spec du lab, issue 193](https://github.com/trivoallan/mademoisellejeanne/issues/193)
- [Jouer les scènes du lab](../../contribuer/jouer-les-scenes.md)
