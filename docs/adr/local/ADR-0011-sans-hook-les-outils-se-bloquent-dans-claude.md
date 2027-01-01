---
adr: ADR-0011
slug: sans-hook-les-outils-se-bloquent-dans-claude
title: Sans hook, les outils se bloquent dans Claude
status: accepted
date: 2027-01-01
authors: [Tristan Rivoallan]
supersedes: [ADR-0005]
instructions:
  - "Ship no hook: the plugin must work in every Claude conversation, free accounts included. Write in the skills what the assistant may change, tool by tool, and never claim that a program enforces it. List each connector tool that sends, shares or deletes in `UNSAFE` of `skills/pass/scripts/open.py`, in the skill `guardrails` and in `docs/reference/modes-et-garde-fou.md`. An open one is a warning, and turns a scheduled pass into a dry run."
---

# Sans hook, les outils se bloquent dans Claude

## Status

Accepted

## Context

Le garde-fou de l'ADR-0005 (un garde-fou à liste fermée) était un hook. Le chat de Claude n'exécute pas les hooks. Jeanne refusait donc d'y travailler, et un compte gratuit ne pouvait pas s'en servir.

Jeanne s'ouvre au grand public. Un forfait payant écarte des gens avant même l'essai.

## Decision

Le plugin n'a plus de hook, sur aucun forfait.

- **L'utilisateur bloque** dans Claude les outils qui envoient, partagent ou suppriment. L'installation le lui demande.
- **Un outil resté ouvert** est signalé en tête du briefing, et le passage continue.
- **Un passage programmé** qui en trouve un lit sans rien changer.
- **Le passage à blanc** tient aux seules consignes des skills.

## Consequences

### Positive

- Jeanne peut tourner dans toute conversation Claude.
- Il n'y a qu'un fonctionnement à expliquer, à essayer et à entretenir.

### Negative

- Le blocage ferme un outil entier. Une invitation ou une case vidée ne sont plus retenues que par les consignes.
- Un mail piégé rencontre moins d'obstacles.
- Le blocage vaut pour tout le compte Claude, pas seulement pour Jeanne.

### Neutral

- Le blocage n'a pas été essayé avant cette décision. Un essai sur un compte gratuit doit le confirmer avant l'annonce.

## Alternatives Considered

### Garder le hook sur les forfaits payants

Les refus précis seraient restés là où ils marchent. Il aurait fallu entretenir et expliquer deux protections.

### Un serveur entre Claude et Google

Les mails passeraient par l'auteur, et Google exige alors un audit de sécurité chaque année.

### Arrêter le passage si un outil est ouvert

Plus sûr, mais l'utilisateur serait bloqué par un réglage qu'il ne trouve peut-être pas.

## References

- [Ce que chaque application de Claude charge d'un plugin](https://claude.com/docs/plugins/platform-support)
- [Les connecteurs Google dans Claude](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors)
