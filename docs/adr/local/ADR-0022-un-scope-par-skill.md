---
adr: ADR-0022
slug: un-scope-par-skill
title: Un scope de commit par skill
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes:
  - ontrack-engineering/ADR-0006
check: npx --no-install commitlint --from origin/HEAD --to HEAD
instructions:
  - "Scope a commit with the name of the one skill it changes, in the list of `commits.scopes`. Give no scope to a change outside the skills, or across several. A new skill adds its scope to `commitlint.config.mjs` in the same pull request."
traits:
  commits:
    scopes: [board, calendar, declutter, facts, guardrails, mail, month, now, pass, records, review, setup, themes, welcome]
    tool: commitlint
---

# Un scope de commit par skill

## Status

Accepted

## Context

L'[ADR-0006, commits](../ontrack-engineering/ADR-0006-commits.md) nommait sept scopes : six skills, et le garde-fou. Le plugin compte aujourd'hui quatorze skills, et le garde-fou n'existe plus. Un changement de `welcome` ou de `declutter` n'avait donc pas de scope.

## Decision

Chaque skill donne son nom à un scope. `guard` disparaît, et `guardrails` prend sa place.

- **Hors des skills**, un commit ne porte pas de scope : site, lab, CI, documentation.
- **commitlint** contrôle le titre des pull requests et les commits de la branche.
- **Le type du commit** décide de la version, car release-please la calcule.

## Consequences

### Positive

- L'historique se filtre par skill.
- Un nouveau skill ne demande plus de remplacer un ADR : `commitlint.config.mjs` fait foi pour lui.

### Negative

- La liste existe à deux endroits, et rien ne les compare.

### Neutral

- Les anciens commits gardent leur scope, dont `guard`.

## Alternatives Considered

### Aucun scope

Plus simple, mais l'historique de `pass` se noierait dans le reste.

## References

- [ADR-0006, commits](../ontrack-engineering/ADR-0006-commits.md)
