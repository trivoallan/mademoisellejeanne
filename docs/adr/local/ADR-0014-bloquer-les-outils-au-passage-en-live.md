---
adr: ADR-0014
slug: bloquer-les-outils-au-passage-en-live
title: Bloquer les outils au passage en live
summary: >-
  Le plugin reste sans hook. Le blocage des outils dangereux n'est plus demandé
  à l'installation : il est conseillé au passage en live, et nécessaire pour
  qu'un passage programmé agisse.
status: accepted
date: 2027-01-01
authors: [Tristan Rivoallan]
supersedes: [ADR-0011]
instructions:
  - "Ship no hook: the plugin must work in every Claude conversation, free accounts included. Write in the skills what the assistant may change, tool by tool, and never claim that a program enforces it. List each connector tool that sends, shares or deletes in `UNSAFE` of `skills/pass/scripts/open.py`, in the skill `guardrails` and in `docs/reference/modes-et-garde-fou.md`."
  - "Never ask the user to block a tool in Claude during a setup, a clear-out or a dry run. Advise it when they go live or schedule a pass. In `live`, an open tool is a warning, and turns a scheduled pass into a dry run."
---

# Bloquer les outils au passage en live

## Status

Accepted

## Context

L'ADR-0011 (sans hook, les outils se bloquent dans Claude) demandait le blocage à l'installation. Il faut fermer quinze outils, un par un, dans quatre connecteurs, avant d'avoir rien vu de Jeanne. Le mainteneur juge cette étape vraiment fastidieuse.

Or, hors du mode Auto, Claude [demande un accord avant chaque action](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors). Tant que la personne est là, rien ne part sans elle.

## Decision

Le plugin reste sans hook. Seul le moment du blocage change.

- **À l'installation, pendant un grand tri et à blanc**, Jeanne ne le demande pas. Elle conseille de rester hors du mode Auto.
- **Au passage en `live`**, elle le conseille, sans l'exiger. Un outil resté ouvert est signalé en tête de chaque briefing.
- **Un passage programmé** qui trouve un outil ouvert lit sans rien changer.
- **Dans Antigravity**, les cinq règles se posent toujours à l'installation.

## Consequences

### Positive

- Un nouveau arrive plus vite à un premier résultat.
- Le blocage vient quand il sert le plus : la personne autorise alors des outils pour de bon, ou n'est plus là.

### Negative

- Avant le `live`, la protection tient à un clic, que l'habitude rend distrait.
- En mode Auto, ou pour un outil réglé sur « Toujours autoriser », une action peut partir sans question. Un mail piégé en profiterait.

### Neutral

- Le blocage n'a toujours pas été essayé.

## Alternatives Considered

### Le proposer à l'installation, mais facultatif

La protection serait offerte plus tôt. La personne lirait quand même une liste de quinze outils avant de commencer.

### Le garder à l'installation

C'est la protection la plus forte, et l'étape la plus décourageante.

## References

- [Régler les permissions d'un connecteur](https://claude.com/docs/connectors/getting-started)
