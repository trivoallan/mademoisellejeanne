# Réglages

Les réglages tiennent dans la première feuille du classeur, une ligne par réglage : son nom, puis sa valeur. Ils sont relus à chaque ouverture.

> [!WARNING]
> Ne traduisez pas les noms, et gardez la ligne d'en-tête.

« Oui » signale un réglage obligatoire.

## Général

| Nom | Valeur | Oblig. |
| --- | --- | --- |
| `mode` | `observer` ou `agir` | Oui |
| `language` | La langue de Jeanne | Oui |
| `timezone` | Un fuseau, comme `Europe/Paris` | Oui |
| `calendar` | L'agenda à lire et à remplir | Oui |

## Courriel

| Nom | Valeur | Oblig. |
| --- | --- | --- |
| `mail.labels.today` | Label du jour | Oui |
| `mail.labels.todo` | Label des choses à faire | Oui |
| `mail.labels.follow_up` | Label des réponses attendues | Oui |
| `mail.labels.ideas` | Label des lectures | Oui |
| `mail.labels.review` | Label des doutes | Oui |
| `mail.draft_label` | Label des brouillons | Oui |
| `mail.since` | Date, comme `2030-01-07`. Les courriels plus anciens ne sont pas triés | Non |
| `mail.sent_query` | Recherche Gmail qui cible vos envois | Non |
| `mail.ideas_sources` | Expéditeur à classer dans les lectures. Une ligne chacun | Non |

L'installation fixe `mail.since` à 30 jours avant elle.

## Papiers et fichiers

| Nom | Valeur | Oblig. |
| --- | --- | --- |
| `drive.name` | Nom du dossier des papiers | Oui |
| `drive.url` | Son lien | Oui |
| `files.journal` | Lien du journal | Oui |
| `files.rules` | Lien du dossier des règles locales | Oui |
| `files.dry_runs` | Lien du dossier des comptes rendus | Oui |

## Actions

| Nom | Valeur |
| --- | --- |
| `tabs.actions` | Nom de la feuille des actions |
| `tabs.boards` | Nom de la feuille des boards, avec Trello |
| `actions.triage` | Mot pour « à trier » |
| `actions.scheduled` | Mot pour « attend une date » |
| `actions.todo` | Mot pour « à faire » |
| `actions.waiting` | Mot pour « attend quelqu'un » |
| `actions.done` | Mot pour « fait » |
| `actions.someday` | Mot pour « plus tard » |
| `actions.closed` | Mot pour « classé » |

Il faut l'une des deux premières lignes, jamais les deux. Avec `tabs.actions`, les mots sont tous différents. Seul `actions.someday` est facultatif : Jeanne l'ajoute aux classeurs plus anciens.

## Noms des feuilles

| Nom | Feuille | Oblig. |
| --- | --- | --- |
| `tabs.index` | Index des papiers | Oui |
| `tabs.wanted` | Papiers manquants | Oui |
| `tabs.passes` | Points | Oui |
| `tabs.closures` | Clôtures proposées | Oui |
| `tabs.flows` | Flux | Non |
| `tabs.months` | Mois | Non |
| `tabs.themes` | Thèmes | Non |
| `tabs.accounts` | Autres comptes Google | Non |
| `tabs.reviews` | Revues de la semaine | Non |

`tabs.flows` et `tabs.months` vont ensemble. Si vous renommez une feuille, changez aussi sa ligne.

## Revue de la semaine

| Nom | Valeur | Oblig. |
| --- | --- | --- |
| `review.day` | Jour de la revue, en anglais, comme `monday`. Sans cette ligne : `friday` | Non |

## Budget

| Nom | Valeur | Oblig. |
| --- | --- | --- |
| `budget.plans` | Nom d'un plan YNAB. Une ligne chacun | Non |
| `budget.file` | Lien d'un budget Google Sheets | Non |

## Voir aussi

- [Débloquer Jeanne quand elle s'arrête](../guides/debloquer-jeanne.md)
- [Modes et outils à bloquer](modes-et-garde-fou.md)
- [Accueil](../../README.md)
