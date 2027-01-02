---
adr: ADR-0035
slug: le-plugin-dans-son-propre-dossier
title: Le plugin dans son propre dossier
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes: []
check: python3 -m unittest discover tests -p test_plugin_folder.py
instructions:
  - "Keep in `plugin/` all that Jeanne needs to run, and nothing else: no `package.json`, no lockfile, no development tool. The folder is installed alone, so nothing in it may read a file outside it."
  - "Read from `plugin/` the paths `skills/`, `hooks/`, `scripts/` and `.claude-plugin/plugin.json` that the other rulings name. Two stay at the root of the repository: `.claude-plugin/marketplace.json`, where Claude looks for it, and `scripts/check_skills.py`, which Jeanne never runs."
traits:
  plugin_folder:
    path: plugin/
    contents: runtime-only
---

# Le plugin dans son propre dossier

## Status

Accepted

## Context

Le plugin était la racine du dépôt. Claude copie tout le dossier d'un plugin, donc chaque installation recevait la documentation, les tests et le site. Claude Code installait en plus nos outils de développement : 51 Mo dans un essai, à cause du `package.json` de la racine.

Aucun réglage documenté ne permet d'exclure des fichiers. Claude sait en revanche n'installer qu'un sous-dossier. Un essai l'a confirmé dans l'app Mac.

## Decision

Ce qui sert à Jeanne vit dans `plugin/`, et rien d'autre n'y entre.

- **Les chemins des autres ADR** se lisent depuis ce dossier. Aucun de ces ADR n'est remplacé, car leurs décisions tiennent.
- **La marketplace** reste à la racine, où Claude la cherche.
- **Le contrôle du format des skills** reste dans le dossier `scripts/` de la racine : il sert au dépôt, pas à Jeanne.

## Consequences

### Positive

- Une installation ne contiendra que ce qui sert.
- Un outil ajouté au dépôt n'arrive plus chez les gens.

### Negative

- Un lecteur d'un ancien ADR doit connaître celui-ci pour trouver les fichiers.
- La licence existe en deux exemplaires. Un test les compare.
- La marketplace reste sur la 0.16.0 tant qu'aucune version publiée ne contient ce dossier. L'[ADR-0018, publier sur sa propre marketplace](ADR-0018-publier-sur-sa-propre-marketplace.md), attend jusque-là.

### Neutral

- Le contrôle de l'[ADR-0016, aucun serveur de l'auteur](ADR-0016-aucun-serveur-de-l-auteur.md), ne lit plus que la feuille du grand tri et les outils du dépôt. Celui du présent ADR cherche les appels réseau dans `plugin/`.

## Alternatives Considered

### Sortir seulement `package.json` de la racine

Les 51 Mo disparaîtraient, mais la documentation et les tests arriveraient encore chez les gens.

### Une branche qui ne contient que le plugin

Rien ne bougerait dans `main`, mais il faudrait construire et publier cette branche à chaque version.

### Réécrire chaque ADR qui cite un ancien chemin

Plusieurs ADR seraient remplacés sans qu'aucune décision change.

## References

- [Ranger ce qui sert à Jeanne dans son propre dossier, issue 245](https://github.com/trivoallan/mademoisellejeanne/issues/245)
- [L'essai dans l'app Mac, issue 244](https://github.com/trivoallan/mademoisellejeanne/issues/244#issuecomment-8304047572)
- [Source `git-subdir`, documentation de Claude Code](https://code.claude.com/docs/en/plugins/marketplace-reference)
