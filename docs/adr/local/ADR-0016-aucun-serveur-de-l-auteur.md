---
adr: ADR-0016
slug: aucun-serveur-de-l-auteur
title: Aucun serveur de l'auteur
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes: []
check: '! grep -rn -e UrlFetchApp -e urllib.request -e http.client -e import.socket -e import.requests clear-out-sheet skills scripts'
instructions:
  - "Never add a server, a hosted application or a statistics call that the author runs. Jeanne works in the user's own accounts, and the author receives nothing of what it reads."
traits:
  hosting:
    author_server: none
    data_to_author: none
---

# Aucun serveur de l'auteur

## Status

Accepted

## Context

Jeanne lit des courriels, un agenda et des papiers. Le README promet déjà que son auteur ne reçoit rien.

L'[ADR-0011, sans hook](ADR-0011-sans-hook-les-outils-se-bloquent-dans-claude.md), écarte un serveur pour le seul blocage des outils. Aucun texte ne posait la règle générale.

## Decision

L'auteur n'exploite aucun service, et ne reçoit aucune donnée des utilisateurs.

- **Jeanne** tourne dans le compte Claude ou Antigravity de la personne.
- **Ce qu'elle retient** reste dans le Google Drive de la personne.
- **Le script du grand tri** vit dans la copie que la personne fait de la feuille.
- **Aucune statistique d'usage** ne part vers l'auteur.

## Consequences

### Positive

- La promesse du README tient sans demander de confiance à l'auteur.
- Il n'y a ni machine à payer, ni base de données à protéger.

### Negative

- L'auteur ne sait pas combien de gens se servent de Jeanne, ni où elle échoue.
- Google avertit que le script du grand tri n'est pas vérifié.
- Le contrôle cherche les appels réseau courants dans les scripts livrés. Il ne voit pas un serveur ajouté autrement.

### Neutral

- Ce que Jeanne lit passe toujours par les serveurs d'Anthropic ou de Google.

## Alternatives Considered

### Un serveur entre Claude et Google

Il permettrait des refus plus précis. Mais les courriels passeraient par l'auteur, et Google exige alors un audit de sécurité chaque année.

### Une application Google hébergée par l'auteur

Elle éviterait de copier une feuille. L'auteur tiendrait alors l'accès aux boîtes de tous.

## References

- [Ce que Jeanne lit et garde](../../reference/donnees.md)
- [La feuille du grand tri, PR 177](https://github.com/trivoallan/mademoisellejeanne/pull/177)
