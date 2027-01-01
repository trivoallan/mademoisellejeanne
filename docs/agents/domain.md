# Documentation du domaine

Ce dépôt n'a qu'un contexte. Son vocabulaire et ses décisions sont déjà rangés, sous d'autres noms que ceux attendus par les skills.

| Ce que cherche un skill | Où le trouver ici |
| --- | --- |
| `CONTEXT.md` | `docs/glossary.md` |
| `docs/adr/`, décisions du projet | `docs/adr/local/` |
| `docs/adr/`, conventions communes | `docs/adr/ontrack-engineering/` |

Ne pas créer de `CONTEXT.md` : il doublerait le glossaire.

## Avant d'explorer le code

- Lire le glossaire.
- Lire les ADR qui touchent la zone de travail. `AGENTS.md` résume les règles en vigueur.

Si un fichier manque, continuer sans le signaler.

## Employer le vocabulaire du glossaire

Nommer un concept comme le glossaire, dans une issue, un test ou une proposition. Les skills et le code prennent la colonne anglaise, la documentation et les commits la colonne française. Les formes à éviter bloquent le contrôle Vale.

S'il manque un terme, vérifier d'abord que le projet l'emploie vraiment. Proposer ensuite une entrée au glossaire dans une pull request, puis régénérer les styles de Vale :

```sh
npx --no-install ontrack-engineering-glossary docs/glossary.md
```

## Enregistrer ou contredire une décision

Une nouvelle décision passe par ontrack, jamais par un fichier écrit à la main :

```sh
npx -p @trivoallan/ontrack ontrack decide
```

Ne pas modifier les textes de `docs/adr/ontrack-engineering/`. Ils viennent de conventions partagées.

Signaler toute proposition qui contredit un ADR, avec son sujet et la raison de le rouvrir :

> _Contredit l'ADR-0006 (dossier sur Google Drive), à rouvrir parce que…_
