---
adr: ADR-0033
slug: un-garde-fou-la-ou-claude-le-fait-tourner
title: Un garde-fou, là où Claude le fait tourner
summary: >-
  Un hook refuse les envois, les partages et les suppressions, et tout
  changement quand Jeanne observe. Là où il ne tourne pas, Jeanne travaille
  comme avant, avec le blocage des outils.
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes: [ADR-0014]
instructions:
  - "Keep the plugin working in every Claude conversation, with or without its hook. Never require the hook, and never tell the user that it protects them unless the opening of the pass found it at work. Keep writing in the skills what the assistant may change, tool by tool: the hook does not see everything."
  - "Declare what the hook refuses in `scripts/rules.json`, never in code, and run `mise run build:skills` after a change. Add there each connector tool that changes something. Give `refused` and `block` to one that sends, shares or deletes, and list it in the skill `guardrails` and in `docs/reference/modes-et-garde-fou.md`."
  - "Where the hook runs, never ask the user to block a tool, and let a scheduled pass act. Where it does not, advise the blocking when they go live or schedule a pass, never before. There, in `live`, an open tool is a warning, and turns a scheduled pass into a dry run."
---

# Un garde-fou, là où Claude le fait tourner

## Status

Accepted

## Context

L'ADR-0014 (bloquer les outils au passage en live) laissait le plugin sans hook, pour marcher aussi sur un compte gratuit. Les interdits ne tenaient qu'aux consignes, et à un blocage fastidieux de quinze outils.

Un hook n'empêche pourtant pas le plugin de marcher ailleurs : [le chat l'ignore](https://claude.com/docs/plugins/platform-support). Le 2 janvier 2027, un hook d'essai a refusé une commande et une recherche dans Drive. C'était dans l'app Mac, avec un forfait Max, côté chat et côté Code.

## Decision

Le plugin retrouve un hook. Il ne dépend pas du forfait, qu'un plugin ne connaît pas, mais de la conversation.

- **Toujours refusés** : envoyer, partager, supprimer, inviter, même à la demande de la personne.
- **Refusé quand Jeanne observe** : tout changement, sauf l'installation, les comptes rendus, les thèmes et les étiquettes du grand tri.
- **Un outil inconnu** passe s'il lit. Sinon, il est refusé si son nom évoque un interdit. Quand Jeanne observe, il l'est aussi s'il vient d'un de ses connecteurs.
- **Là où le hook tourne**, Jeanne ne demande plus de bloquer d'outil, et un topo programmé agit.
- **Là où il ne tourne pas**, rien ne change.
- **S'il tombe en panne**, l'appel est bloqué. Sans Python, il ne se lance pas.

L'ouverture du topo le croit actif s'il a déjà jugé un outil dans la conversation.

## Consequences

### Positive

- Un courriel piégé rencontre un vrai refus, même en mode Auto.
- Un topo programmé peut agir sans quinze réglages.

### Negative

- Il y a deux fonctionnements à expliquer et à essayer.
- Le hook ne voit ni le terminal ni le navigateur, et ne juge pas le tri.
- Il est moins strict que la liste fermée de l'ADR-0005 (un garde-fou à liste fermée).

### Neutral

- Le topo programmé, le web et le téléphone n'ont pas été essayés.
- Antigravity garde ses cinq règles.

## Alternatives Considered

### La liste fermée de l'ADR-0005

Elle refusait tout outil et tout argument inconnus. Plus stricte, elle demandait une mise à jour à chaque nouveau skill.

### Demander un accord au lieu de refuser

L'envoi serait possible d'un clic, que l'habitude rend distrait.

## References

- [Ce que chaque application de Claude charge d'un plugin](https://claude.com/docs/plugins/platform-support)
- [ADR-0014, blocage des outils](ADR-0014-bloquer-les-outils-au-passage-en-live.md)
