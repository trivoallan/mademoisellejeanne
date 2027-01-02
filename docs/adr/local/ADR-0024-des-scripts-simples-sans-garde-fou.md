---
adr: ADR-0024
slug: des-scripts-simples-sans-garde-fou
title: Des scripts simples, sans garde-fou
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes:
  - ontrack-engineering/ADR-0003
  - ontrack-engineering/ADR-0005
instructions:
  - "Keep each shipped script standalone, on Python's standard library alone. Check what it reads from outside where it reads it, and refuse with a message that says what to fix. Describe a setting only in `scripts/settings.py`."
traits:
  architecture:
    pattern: monolithic
  validation:
    boundary: stdlib
    data_files: none
---

# Des scripts simples, sans garde-fou

## Status

Accepted

## Context

L'[ADR-0003, architecture](../ontrack-engineering/ADR-0003-architecture.md) parlait de trois scripts et de 340 lignes. Le plugin en compte environ 1 400. L'[ADR-0005, validation](../ontrack-engineering/ADR-0005-validation.md) s'appuyait sur le garde-fou et sur `jeanne.json`, qui ont disparu.

## Decision

Les valeurs ne changent pas, mais leurs raisons sont nouvelles.

- **Monolithique** : chaque script fait une seule chose, lit du JSON et répond en texte. Aucun n'appelle de service, donc les tests tournent déjà sans rien autour.
- **Bibliothèque standard** : une dépendance serait à installer dans la session de chaque personne, chat compris.
- **Une seule description** des réglages, dans `scripts/settings.py`. Un réglage faux arrête l'ouverture.
- **Aucun schéma de fichier** : les réglages vivent dans le classeur de la personne.

## Consequences

### Positive

- Le plugin marche partout où Python est présent, sans installation.

### Negative

- Une nouvelle entrée n'est contrôlée que si quelqu'un écrit son contrôle.

### Neutral

- Les ADR locaux 0006 (dossier sur Google Drive), 0008 (une configuration par compte) et 0009 (actions dans le classeur) parlent encore du garde-fou. Ces phrases ne valent plus : seules les consignes des skills tiennent ces limites. Le reste de ces ADR tient.
- Le script du grand tri est en JavaScript, car Google Sheets l'exige. Ses tests tournent, sans mesure de couverture.

## Alternatives Considered

### Une architecture hexagonale

Elle sépare le métier des entrées et des sorties. Les scripts le font déjà, puisqu'un agent leur donne les données.

## References

- [ADR-0003, architecture](../ontrack-engineering/ADR-0003-architecture.md)
- [ADR-0005, validation](../ontrack-engineering/ADR-0005-validation.md)
- [ADR-0014, blocage des outils](ADR-0014-bloquer-les-outils-au-passage-en-live.md)
