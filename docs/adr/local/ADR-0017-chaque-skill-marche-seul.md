---
adr: ADR-0017
slug: chaque-skill-marche-seul
title: Chaque skill marche seul
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes: []
check: python3 -m unittest discover tests -p test_standalone.py && python3 scripts/check_skills.py
instructions:
  - "Make each skill run when copied alone, without the root of the plugin. Edit a shared script in `scripts/`, then run `mise run build:skills` to copy it into the skills that need it. Never link from a skill to a file of another: name the skill and the file."
traits:
  skill_packaging:
    shared_scripts: copied
    cross_skill_links: none
---

# Chaque skill marche seul

## Status

Accepted

## Context

Les skills `pass` et `setup` importaient deux scripts placés à la racine du plugin. Claude Code charge tout le plugin, donc rien n'y échouait. Le chat de claude.ai copie chaque skill sans cette racine, et l'installation s'y arrêtait sur une erreur.

## Decision

Un skill contient tout ce qu'il lance.

- **Les scripts partagés** gardent leur source dans `scripts/`. `mise run build:skills` les copie dans les skills qui s'en servent.
- **Un skill ne contient aucun lien** vers un fichier d'un autre skill. Il nomme le skill et le fichier.

Un test lance chaque script hors du plugin, et un autre refuse une copie périmée.

## Consequences

### Positive

- Jeanne s'installe dans le chat de claude.ai comme dans Claude Code.
- Le zip n'a plus besoin du dossier `scripts/`.

### Negative

- Les scripts partagés existent en trois exemplaires dans le dépôt.
- Il faut refaire les copies après chaque changement.

### Neutral

- L'[ADR-0001, format des skills](ADR-0001-skills-follow-the-agent-skills-format.md) dit que `pass` ne tourne pas hors du plugin. Ce n'est plus vrai. Le reste de cet ADR tient.

## Alternatives Considered

### Des scripts communs à la racine

C'était le choix d'avant. Une seule copie, mais rien ne marche dans le chat.

## References

- [Embarquer les scripts partagés, PR 104](https://github.com/trivoallan/mademoisellejeanne/pull/104)
- [Structure du dépôt](../../contribuer/structure-du-depot.md)
