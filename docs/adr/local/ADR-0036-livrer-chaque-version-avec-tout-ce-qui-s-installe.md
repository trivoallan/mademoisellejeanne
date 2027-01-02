---
adr: ADR-0036
slug: livrer-chaque-version-avec-tout-ce-qui-s-installe
title: Livrer chaque version avec tout ce qui s'installe
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes:
  - local/ADR-0025
check: npx --no-install ontrack-engineering-check ADR-0012 && grep -q actions/deploy-pages .github/workflows/pages.yml && grep -q refs/heads/stable .github/workflows/release.yml && grep -q grand-tri.zip .github/workflows/release.yml && grep -q script.googleapis.com .github/workflows/sheet.yml
instructions:
  - "Commit `docs/releases/v<version>/highlights.md` to `main` before the release pull request is merged."
  - "Point people to a released version, never to `main`: the marketplace for Claude, the branch `stable` for Antigravity, and the Google Sheets model for the clear-out sheet. Only the workflow `release` moves `stable`, and only the workflow `sheet` writes the script of the model."
  - "Never print, copy or ask for the Google access of the environment `grand-tri`. Only `sheet.yml` reads it."
traits:
  delivery:
    target: none
    environments: [github-pages, grand-tri]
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
- **La feuille du grand tri** se copie depuis un modèle Google. Le workflow `sheet` y met le script de chaque version, avec un accès gardé dans l'environnement `grand-tri`. `grand-tri.zip`, joint à la version, permet de recréer la feuille.
- **Le site** reste sur GitHub Pages, dans l'environnement `github-pages`. Il montre la dernière version et `main`.

`delivery.target` reste à `none`, faute de valeur pour un plugin.

## Consequences

### Positive

- Un travail en cours sur `main` n'atteint plus personne, dans Antigravity non plus.
- La commande d'Antigravity ne change pas d'une version à l'autre.
- La feuille à copier suit les versions sans geste du mainteneur.

### Negative

- GitHub garde un accès à un compte Google. S'il fuite, quelqu'un peut changer le script que les gens copient. Un compte à part et la seule branche `main` limitent ce risque.
- Google oublie cet accès après six mois sans version.
- Une copie déjà faite garde son ancien script.
- Un texte de présentation oublié fait échouer la fin de la publication.

### Neutral

- L'[ADR-0013, interface](../ontrack-engineering/ADR-0013-frontend.md), reste écarté : le site est une documentation, réglée par l'[ADR-0013 local, pages en Markdown](ADR-0013-pages-markdown-habillees-par-le-site.md).
- Un échec du workflow `sheet` ne bloque pas la version : le modèle garde l'ancien script.

## Alternatives Considered

### L'adresse du tag pour Antigravity

La commande changerait à chaque version, et chacun devrait revenir la chercher.

### Joindre le script, sans modèle à copier

Aucun accès à Google, mais chacun devrait coller deux fichiers dans Apps Script.

### Une commande sur l'ordinateur du mainteneur

L'accès ne quitterait pas cet ordinateur, mais le modèle vieillirait à chaque oubli.

### Un compte de service

Il éviterait un jeton à renouveler, mais l'API Apps Script les refuse.

## References

- [ADR-0012, livraison](../ontrack-engineering/ADR-0012-delivery.md)
- [Publier une version](../../contribuer/publier-une-version.md)
- [L'API Apps Script refuse les comptes de service](https://developers.google.com/apps-script/api/concepts)
- [Modifier la feuille du grand tri](../../contribuer/modifier-la-feuille.md)
