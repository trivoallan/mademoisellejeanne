---
adr: ADR-0015
slug: un-seul-plugin-claude-et-antigravity
title: Un seul plugin pour Claude et Antigravity
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes: []
check: python3 -m unittest discover tests -p test_marketplace.py
instructions:
  - "Serve Claude and Antigravity from one plugin, with one version number. Share the skills, the scripts and the settings. Keep apart only the manifest, the connector sheets and the way to block a tool. A change for one host must not change what Jeanne does in the other."
traits:
  plugin:
    hosts: [claude, antigravity]
    version: shared
---

# Un seul plugin pour Claude et Antigravity

## Status

Accepted

## Context

Jeanne est née dans Claude. Antigravity, l'outil d'agents de Google, sait aussi charger des skills. Ses connecteurs diffèrent : Gmail, l'agenda et Drive y sont des commandes, pas des outils.

## Decision

Un seul plugin sert les deux outils, avec un seul numéro de version.

- **En commun** : les skills, les scripts, les réglages et la voix de Jeanne.
- **À part** : le manifeste, les fiches des connecteurs et la façon de bloquer un outil.
- **Un changement pour Antigravity** ne modifie pas ce que Jeanne fait dans Claude.

Un test compare les deux manifestes.

## Consequences

### Positive

- Une règle s'écrit une seule fois.
- Une personne peut passer d'un outil à l'autre avec le même dossier.

### Negative

- Plusieurs skills portent un paragraphe qui ne vaut que dans Antigravity.
- Les deux outils sortent ensemble, même quand un seul a changé.

### Neutral

- Aucun point complet n'a encore tourné dans Antigravity.

## Alternatives Considered

### Un plugin par outil

Chaque règle se serait écrite et testée deux fois.

## References

- [Partager le plugin entre Claude et Antigravity, issue 59](https://github.com/trivoallan/mademoisellejeanne/issues/59#issuecomment-8280839206)
- [Préparer l'installation dans Antigravity, PR 125](https://github.com/trivoallan/mademoisellejeanne/pull/125)
