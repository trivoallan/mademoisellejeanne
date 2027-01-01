# Mademoiselle Jeanne

Un assistant personnel expérimental, sous la forme d'un plugin Claude. Il tient une boucle GTD (boîte mail, board, agenda, briefing) et un dossier personnel (journal et pièces), avec Gmail, Google Agenda, Google Drive et Trello.

> **État : jamais éprouvé.** Le passage quotidien est écrit, mais n'a encore tourné sur aucune vraie boîte mail. Gardez-le en `dry-run`.

## Fonctionnement

Le plugin porte la méthode, la même pour tout le monde. Vos données, vos réglages et vos propres règles vivent dans un dépôt GitHub privé qui vous appartient, reconnaissable au fichier `jeanne.json` placé à sa racine. Partez de [l'exemple](examples/jeanne.json), qui montre tous les réglages.

Les pièces (PDF, scans, photos) font exception : elles vivent dans un dossier Google Drive. Vous les consultez et en ajoutez depuis votre téléphone. Le passage suivant inscrit dans l'index celles que vous avez ajoutées. Si le dossier est ouvert par un lien public, l'assistant n'y dépose plus rien et vous prévient.

| Mode | Ce que l'assistant peut faire par les connecteurs |
| --- | --- |
| `dry-run` | Lire seulement. Toute valeur autre que `live` compte comme un passage à blanc |
| `live` | Lire, écrire des brouillons, étiqueter, archiver, créer et déplacer des cartes, déposer des pièces |

Dans les deux modes, un hook refuse d'envoyer, de partager, d'inviter ou de supprimer. Il n'agit que dans les sessions où il trouve un `jeanne.json` : vos autres sessions ne changent pas.

## Les skills

Les skills sont écrits en anglais. L'assistant, lui, vous parle dans la langue réglée dans `jeanne.json`.

| Skill | Ce qu'il couvre |
| --- | --- |
| `setup` | L'entretien d'installation |
| `pass` | Le passage quotidien, de l'ouverture au briefing |
| `board` | Les cartes, les colonnes et la clôture |
| `mail` | Le tri de la boîte mail |
| `calendar` | Les rendez-vous |
| `records` | Le journal et les pièces |
| `facts` | Comment un fait se vérifie avant d'être écrit |
| `guardrails` | Ce qui n'arrive jamais, et comment vos propres règles s'ajoutent |

Ce qui est propre à un connecteur tient dans une fiche de son skill, comme `skills/mail/references/gmail.md`, avec la date de sa dernière vérification.

## Installation

Il faut un compte GitHub, et les connecteurs Gmail, Google Agenda, Google Drive et Trello branchés sur Claude. Activez le plugin sur votre compte Claude, ouvrez une session, et demandez « installe mademoisellejeanne ».

L'assistant pose quatre questions : la langue, le fuseau, l'agenda et le nom du dossier. Il crée ensuite un dépôt privé, un board, des labels et un dossier Drive neufs, puis fait un premier passage à blanc. S'il est interrompu, redemandez-lui l'installation : il reprend où il en était.

Il ne trie que les mails des 30 derniers jours. Les plus anciens restent où ils sont. La date se change dans `jeanne.json`, sous `mail.since`.

Une installation faite avant l'arrivée de Drive n'a pas ce dossier : le passage s'arrête et propose de l'ajouter. Les pièces déjà dans le dépôt y restent.

Pour qu'il puisse agir, lisez quelques comptes rendus, puis demandez-lui de passer en `live`.

### Obtenir le plugin

Dans Claude Code, la marketplace `trivoallan` propose la dernière version publiée :

```
/plugin install mademoisellejeanne --marketplace trivoallan/mademoisellejeanne
```

Dans Cowork et les sessions cloud, importez le zip de la [dernière version](https://github.com/trivoallan/mademoisellejeanne/releases/latest) sur votre compte Claude, sous *Personnaliser > Plugins*.

Le plugin refuse de travailler dans le chat de Claude, car le garde-fou ne s'y charge pas.

### À la main

Dans un dépôt GitHub privé :

1. Copiez `examples/jeanne.json` à la racine et adaptez-le. Les boards, les colonnes, les labels et le dossier Drive qu'il nomme doivent exister.
2. Créez `passes.csv` avec un en-tête `date` et une ligne : l'heure UTC de départ, comme `2030-01-07T06:00:00Z`.
3. Créez `closures.csv` avec l'en-tête `date,proposed,accepted`.
4. Créez le journal, l'index, la liste des pièces manquantes et les dossiers que `files` nomme.
5. Activez le plugin sur votre compte Claude, ouvrez une session sur le dépôt, et demandez un passage.

`skills/pass/scripts/open.py` ouvre chaque passage. Il refuse de continuer quand le dépôt n'est pas à jour, quand un réglage manque, ou quand le dernier passage n'a pas de date utilisable.

## Limites du garde-fou

Le garde-fou se charge dans Claude Code et Cowork, pas dans le chat de Claude. Là, seule une consigne écrite retient l'assistant.

Il connaît un par un les outils de Gmail, Google Agenda, Google Drive et Trello. Dans une session où il agit, il refuse tout autre outil de connecteur, même en lecture. En `live`, il n'autorise que les changements décrits par les skills.

Il ne voit ni les commandes shell ni les actions menées dans un navigateur sans passer par un connecteur. Il ne sait pas non plus si un board ou un dossier est déjà partagé. Il a besoin de `python3`.

## Développement

Le plugin lui-même n'a besoin que de `python3`. Pour y travailler, installez [mise](https://mise.jdx.dev), qui apporte les autres outils aux versions de `mise.toml` :

```bash
mise trust && mise run setup   # une fois par clone, active aussi le hook qui refuse les secrets
mise run check                 # avant de pousser : tests, règles d'écriture, conventions
claude plugin validate .
```

`mise tasks` liste les autres commandes. Le travail se suit dans les [issues](https://github.com/trivoallan/mademoisellejeanne/issues).

La documentation et les commits s'écrivent en français, les skills et le code en anglais. Le [glossaire](docs/glossary.md) donne les termes dans les deux langues.

Le dépôt suit des conventions importées avec [ontrack](https://trivoallan.github.io/ontrack/). Celles qui sont décidées figurent dans `AGENTS.md`, et leurs raisons dans `docs/adr/`.

Les skills suivent le [format Agent Skills](https://agentskills.io/specification), et `python3 scripts/check_skills.py` le contrôle. Un script lancé par un seul skill vit dans ce skill. Les autres restent dans `scripts/` : claude.ai refuse un plugin qui a un dossier `bin/` à sa racine.

### Versions

[release-please](https://github.com/googleapis/release-please) tient une PR ouverte, intitulée `chore: version X.Y.Z`, dès que `main` contient un `feat` ou un `fix`. Pour publier :

1. Déposez `docs/releases/vX.Y.Z/highlights.md` sur `main` : ce que la version apporte et ce que l'utilisateur doit faire. Pas de titre, le workflow l'ajoute.
2. Fusionnez la PR de version. La version GitHub contient alors le changelog, ce texte et le zip à importer sur claude.ai.

La PR de version met aussi à jour le tag que propose la marketplace, dans `.claude-plugin/marketplace.json`. Ce tag et le numéro de version de `.claude-plugin/plugin.json` ne se modifient jamais à la main.

## Licence

[AGPL-3.0-or-later](LICENSE)
