---
adr: ADR-0025
slug: livrer-un-zip-et-un-site
title: Livrer un zip et un site
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes:
  - ontrack-engineering/ADR-0012
check: npx --no-install ontrack-engineering-check ADR-0012 && grep -q actions/deploy-pages .github/workflows/pages.yml
instructions:
  - "Commit `docs/releases/v<version>/highlights.md` to `main` before the release pull request is merged."
traits:
  delivery:
    target: none
    environments: [github-pages]
    release_tool: release-please
    release_notes: highlights
    registry: none
  deployment:
    manifests: none
---

# Livrer un zip et un site

## Status

Accepted

## Context

L'[ADR-0012, livraison](../ontrack-engineering/ADR-0012-delivery.md) disait que rien n'est déployé. Depuis, le site de documentation part sur GitHub Pages à chaque changement de `main`.

## Decision

Le dépôt livre deux choses.

- **Le plugin**, par la marketplace et par un zip joint à chaque version. Fusionner la pull request de version suffit.
- **Le site**, sur GitHub Pages, dans l'environnement `github-pages`. Il montre la dernière version et `main`.

`delivery.target` reste à `none`, faute de valeur pour un plugin.

## Consequences

### Positive

- Chaque version sort par un seul geste.

### Negative

- Un texte de présentation oublié fait échouer la fin de la publication.

### Neutral

- L'[ADR-0013, interface](../ontrack-engineering/ADR-0013-frontend.md) reste écarté : le site est une documentation, réglée par l'[ADR-0013 local, pages en Markdown](ADR-0013-pages-markdown-habillees-par-le-site.md).

## Alternatives Considered

### Publier le site seulement avec une version

Une correction de la documentation attendrait la version suivante.

## References

- [ADR-0012, livraison](../ontrack-engineering/ADR-0012-delivery.md)
- [Publier une version](../../contribuer/publier-une-version.md)
