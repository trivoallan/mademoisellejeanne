---
adr: ADR-0018
slug: publier-sur-sa-propre-marketplace
title: Publier sur sa propre marketplace
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes: []
check: python3 -m unittest discover tests -p test_marketplace.py
instructions:
  - "Publish the plugin on the `trivoallan` marketplace, kept in `.claude-plugin/marketplace.json` of this repository. It offers the last released tag, never `main`. Let release-please move that tag."
traits:
  marketplace:
    name: trivoallan
    offers: last-release
---

# Publier sur sa propre marketplace

## Status

Accepted

## Context

Claude installe un plugin depuis une marketplace. Anthropic tient un annuaire, et chacun peut tenir la sienne dans un dépôt GitHub.

## Decision

Le plugin se publie sur la marketplace `trivoallan`, dont le fichier vit dans ce dépôt.

- **Elle propose le dernier tag publié**, jamais l'état de `main`.
- **release-please déplace ce tag** dans la pull request de version. Un test vérifie qu'il suit le numéro du plugin.

## Consequences

### Positive

- Une version sort sans attendre l'accord d'un tiers.
- Un travail en cours sur `main` n'atteint personne.

### Negative

- Personne ne découvre Jeanne en parcourant l'annuaire d'Anthropic.
- La personne ajoute la marketplace à la main avant d'installer.

### Neutral

- Le zip joint à chaque version reste une autre façon d'installer.

## Alternatives Considered

### L'annuaire d'Anthropic

Plus visible. Le mainteneur l'a écarté, même depuis que le plugin n'a plus de hook.

### Une marketplace qui suit `main`

Rien à déplacer à chaque version, mais chaque fusion arriverait chez les gens.

## References

- [Proposer le plugin sur la marketplace, PR 13](https://github.com/trivoallan/mademoisellejeanne/pull/13)
- [Publier une version](../../contribuer/publier-une-version.md)
