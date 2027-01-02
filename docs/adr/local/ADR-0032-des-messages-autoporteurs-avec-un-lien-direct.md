---
adr: ADR-0032
slug: des-messages-autoporteurs-avec-un-lien-direct
title: Des messages autoporteurs, avec un lien direct
summary: >-
  Chaque message de Jeanne se comprend seul. Quand elle demande un geste, elle
  donne toujours le lien vers l'endroit où le faire. La documentation complète,
  sans jamais remplacer.
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes: []
traits:
  messages:
    self_contained: true
    action_link: required
    documentation: complement
instructions:
  - "Write what Jeanne says so that each message is understood alone: what happens, what she asks, and why. A link to the documentation adds to an explanation, and never replaces it."
  - "When a skill makes Jeanne ask the user for a gesture, always make it give the link to the place where it is done: the cell, the thread, the file, the reminder or the setting. Where nothing opens the exact place, make it link the closest page and give the clicks that are left."
---

# Des messages autoporteurs, avec un lien direct

## Status

Accepted

## Context

Pour qu'elle puisse agir, Jeanne disait à l'utilisateur de changer la ligne `mode` dans la première feuille de son classeur. Il devait retrouver seul le fichier, la feuille et la ligne.

Le skill `guardrails` demandait le lien du classeur, mais pas celui de la ligne. Aucune règle générale n'existait.

## Decision

- **Un message se suffit.** Il dit ce qui se passe, ce que Jeanne demande, et pourquoi.
- **Un geste demandé vient toujours avec un lien** : la cellule, le courriel, le fichier, le rappel ou le réglage. Si rien n'ouvre l'endroit exact, Jeanne donne la page la plus proche, puis les clics qui restent.
- **La documentation complète.** Un lien vers une page ne remplace pas l'explication.

La règle est écrite une fois, dans `guardrails`. Aucun test ne la vérifie : elle porte sur des conversations.

## Consequences

### Positive

- L'utilisateur agit tout de suite, sans chercher.
- Un message reste clair pour qui n'a jamais ouvert le site.

### Negative

- Jeanne doit lire l'identifiant de la feuille avant de donner le lien d'une cellule.
- Les messages s'allongent un peu.
- Google peut changer la forme de ces liens.
- Dans Antigravity, rien n'ouvre une tâche programmée : Jeanne donne le chemin.

### Neutral

- Les pages du site ne changent pas : elles ne connaissent pas le classeur de chacun.

## Alternatives Considered

### Nommer l'endroit, sans lien

Le message est plus court, mais l'utilisateur cherche.

### Renvoyer vers une page de la documentation

Le message est plus court aussi. Mais il faut quitter la conversation pour savoir quoi faire, et la page ne peut pas ouvrir le bon classeur.
