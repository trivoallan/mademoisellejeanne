---
adr: ADR-0036
slug: livrer-chaque-version-avec-tout-ce-qui-s-installe
title: Livrer chaque version avec tout ce qui s'installe
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes:
  - local/ADR-0025
check: npx --no-install ontrack-engineering-check ADR-0012 && grep -q actions/deploy-pages .github/workflows/pages.yml && grep -q refs/heads/stable .github/workflows/release.yml && grep -q grand-tri.zip .github/workflows/release.yml
instructions:
  - "Commit `docs/releases/v<version>/highlights.md` to `main` before the release pull request is merged."
  - "Point people to a released version, never to `main`: the marketplace for Claude, the branch `stable` for Antigravity, and `releases/latest/download/grand-tri.zip` for the script of the clear-out sheet. Only the workflow `release` moves `stable`. Never host a sheet for people to copy."
traits:
  delivery:
    target: none
    environments: [github-pages]
    release_tool: release-please
    release_notes: highlights
    registry: none
    stable_branch: stable
  deployment:
    manifests: none
---

# Livrer chaque version avec tout ce qui s'installe

## Status

Accepted

## Context

L'[ADR-0025, livrer un zip et un site](ADR-0025-livrer-un-zip-et-un-site.md), livrait le plugin pour Claude et le site. Deux choses arrivaient aux gens par un autre chemin :

- **Antigravity** installait Jeanne depuis `main`, donc une version en préparation ;
- **La feuille du grand tri** se copiait depuis un modèle Google, que le mainteneur mettait à jour à la main.

## Decision

Tout ce qui s'installe vient d'une version publiée. Fusionner la pull request de version suffit.

- **Le plugin pour Claude** passe par la marketplace.
- **Le plugin pour Antigravity** s'installe depuis la branche `stable`. Chaque version la fait avancer jusqu'à son tag.
- **Le zip du plugin**, joint à la version, sert aux deux.
- **Le script du grand tri** est joint dans `grand-tri.zip`. La personne crée sa feuille et l'y colle.
- **Le site** reste sur GitHub Pages, dans l'environnement `github-pages`. Il montre la dernière version et `main`.

`delivery.target` reste à `none`, faute de valeur pour un plugin.

## Consequences

### Positive

- Un travail en cours sur `main` n'atteint plus personne, dans Antigravity non plus.
- La commande d'Antigravity ne change pas d'une version à l'autre.
- Le script du grand tri porte une preuve d'origine, et aucun compte Google ne l'héberge.

### Negative

- Préparer la feuille demande plus de gestes qu'une copie.
- Une feuille déjà préparée garde son ancien script.
- Un texte de présentation oublié fait échouer la fin de la publication.

### Neutral

- L'[ADR-0013, interface](../ontrack-engineering/ADR-0013-frontend.md), reste écarté : le site est une documentation, réglée par l'[ADR-0013 local, pages en Markdown](ADR-0013-pages-markdown-habillees-par-le-site.md).
- L'ancien modèle Google reste partagé tant que la marketplace propose la 0.16.0, qui donne son lien.

## Alternatives Considered

### L'adresse du tag pour Antigravity

La commande changerait à chaque version, et chacun devrait revenir la chercher.

### Pousser le script dans un modèle Google

La feuille se copierait en deux clics. Mais GitHub garderait un accès au compte Google du mainteneur.

## References

- [ADR-0012, livraison](../ontrack-engineering/ADR-0012-delivery.md)
- [Publier une version](../../contribuer/publier-une-version.md)
- [Modifier la feuille du grand tri](../../contribuer/modifier-la-feuille.md)
