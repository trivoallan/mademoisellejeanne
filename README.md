# Mademoiselle Jeanne

Un assistant personnel expérimental, sous la forme d'un plugin Claude. Il suit vos affaires en cours à votre place : ce que vous attendez, ce qui traîne, ce qu'il faut relancer. Pour cela, il tient une boucle GTD (boîte mail, actions, agenda, briefing) et un dossier personnel (journal et pièces), avec Gmail, Google Agenda, Google Drive, Docs et Sheets. Trello est possible, sans être nécessaire. Il ne demande pas de compte GitHub.

> **État : à peine éprouvé.** Un premier passage à blanc a abouti le 1er janvier 2027. Le mode `live` n'a servi que ce jour-là, chez une seule personne : gardez l'assistant en `dry-run` pour l'instant. La marche à suivre pour [le laisser agir](#laisser-jeanne-agir) est déjà décrite.
>
> **Version décrite : la 0.8.0.** Vérifiez qu'elle est bien la [dernière version publiée](https://github.com/trivoallan/mademoisellejeanne/releases/latest).
> Sinon, mettez le plugin à jour.

## Fonctionnement

Le plugin porte la méthode, la même pour tout le monde. Vos données, vos réglages et vos propres règles vivent dans votre Google Drive, à deux endroits :

- **Le dossier privé**, « Mademoiselle Jeanne », contient un classeur, le journal, vos règles locales et les comptes rendus des passages à blanc. Le classeur porte les réglages, vos actions, l'index et la liste des pièces manquantes. Vous seul pouvez ouvrir ce dossier : s'il est partagé, l'assistant s'arrête.
- **Le dossier des pièces** contient les PDF, les scans et les photos. Vous les consultez et en ajoutez depuis votre téléphone. Le passage suivant inscrit dans l'index celles que vous avez ajoutées. Vous pouvez partager ce dossier avec un proche. S'il est ouvert par un lien public, l'assistant n'y dépose plus rien et vous prévient. Ce dossier peut être neuf, ou [celui que vous avez déjà](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/dossier-existant.md).

L'assistant commence en `dry-run` : il lit, et n'écrit que ses comptes rendus et vos thèmes. En `live`, il agit pour de bon. Dans les deux modes, un garde-fou refuse d'envoyer, de partager, d'inviter ou de supprimer.

Pour aller plus loin :

- [Comment Jeanne travaille](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/explications/comment-jeanne-travaille.md)
- [Modes et garde-fou](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/modes-et-garde-fou.md)

## Avant d'installer

- Jeanne lit vos mails, votre agenda et vos pièces. Ce qu'elle lit passe par les serveurs d'Anthropic.
- Ce qu'elle retient reste dans votre Google Drive. Son auteur ne reçoit rien.
- Elle commence à blanc, et vous seul la faites passer en `live`.
- Un garde-fou lui refuse d'envoyer, de partager et de supprimer. Il réduit le risque sans l'annuler.
- Elle se trompe parfois. C'est un logiciel expérimental, sans garantie.

Lisez [les risques en deux minutes](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/explications/avant-d-installer.md), puis [ce qu'elle lit, change et garde](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/donnees.md).

## Installation

Il vous faut :

- avoir 18 ans, l'âge que demande Claude ;
- un forfait Claude payant, à partir de Pro ;
- un compte Google ;
- les connecteurs Gmail, Google Agenda, Google Drive, Google Docs et Google Sheets, branchés sur Claude.

Utilisez Cowork ou Claude Code. Dans le chat classique de Claude, le garde-fou ne se charge pas, et l'assistant refuse de travailler.

[Ajoutez le plugin](#obtenir-le-plugin) sur votre compte Claude, ouvrez une conversation, et demandez « installe mademoisellejeanne ».

L'assistant pose quatre questions : la langue, le fuseau, l'agenda et le dossier des pièces. Il crée ensuite ce qui manque : les dossiers Drive, le classeur, le journal et des labels, puis fait un premier passage à blanc. Avant de lire quoi que ce soit, il dit ce qu'il va lire et attend votre « ok ». S'il est interrompu, redemandez-lui l'installation : il reprend où il en était.

Il ne trie que les mails des 30 derniers jours. Les plus anciens restent où ils sont : il n'en ouvre que pour [suivre vos sujets](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/suivre-un-sujet.md). La date se change dans le classeur, à la ligne `mail.since`.

### Laisser Jeanne agir

Après l'installation, chaque passage est à blanc : Jeanne dit ce qu'elle ferait, et ne touche ni à vos mails, ni à vos actions, ni à votre agenda. Pour en sortir :

1. Lisez quelques comptes rendus, et corrigez-la si elle se trompe.
2. Ouvrez le classeur du dossier privé. À la première feuille, à la ligne `mode`, remplacez `dry-run` par `live`. Le garde-fou refuse qu'elle le fasse à votre place.
3. Ouvrez une conversation neuve et demandez un passage.

Lancez ce premier passage vous-même, plutôt que de le laisser à une tâche programmée. C'est le plus gros : il traite tout ce qui s'est accumulé depuis l'installation. Il reprend aussi les réponses que vous avez données à blanc. Il les vérifie d'abord, et vous repose la question si la situation a changé.

Pour revenir en arrière, écrivez `dry-run` au même endroit. Ce qui a déjà été fait le reste.

### Vivre avec Jeanne

- [Demander et programmer un passage](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/programmer-un-passage.md)
- [Répondre à Jeanne et la corriger](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/repondre-et-corriger.md)
- [Gérer ses actions](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/gerer-ses-actions.md), dans le classeur ou dans Trello
- [Suivre un sujet](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/suivre-un-sujet.md), et demander « où en est le devis ? »
- [Débloquer un passage qui s'arrête](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/debloquer-un-passage.md)
- [Arrêter Jeanne](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/arreter-jeanne.md)
- [Tous les réglages](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/reglages.md)

### Adapter Jeanne

Rien de tout cela n'est nécessaire pour commencer.

- [Partir d'un dossier déjà rempli](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/dossier-existant.md)
- [Ranger par thème](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/ranger-par-theme.md)
- [Suivre les mois et un budget](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/mois-et-budget.md)
- [Choisir ses comptes Google](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/comptes-google.md), quand plusieurs sont reliés à Claude
- [Gérer plusieurs configurations](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/plusieurs-configurations.md), pour une association par exemple
- [Les feuilles du classeur](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/classeur.md)

### Venir d'un dépôt GitHub

Jusqu'à la version 0.4.0, le dossier vivait dans un dépôt GitHub privé. Ouvrez une session sur ce dépôt et demandez « déménage mon dossier vers Google Drive ». L'assistant recopie le journal, l'index, les réglages et les règles, puis compare les deux. Il ne change rien au dépôt. Les pièces et les anciens comptes rendus qui s'y trouvent y restent.

### Obtenir le plugin

Dans Claude Code, la marketplace `trivoallan` propose la dernière version publiée :

```
/plugin install mademoisellejeanne --marketplace trivoallan/mademoisellejeanne
```

Dans Cowork, ouvrez *Personnaliser > Plugins*, ajoutez une marketplace et donnez l'adresse `https://github.com/trivoallan/mademoisellejeanne`. Choisissez ensuite le plugin.

Vous pouvez aussi importer au même endroit le zip de la [dernière version](https://github.com/trivoallan/mademoisellejeanne/releases/latest). Il faudra alors importer vous-même chaque nouvelle version.

`skills/pass/scripts/open.py` ouvre chaque passage. Il refuse de continuer quand le garde-fou ne répond pas, quand un réglage est faux, quand le dossier privé est partagé, ou quand le dernier passage n'a pas de date utilisable.

## Limites du garde-fou

Le garde-fou a répondu dans une conversation de claude.ai et dans une session cloud de Claude Code, le 1er janvier 2027. Là où il ne répond pas, l'installation et le passage s'arrêtent.

Prenez une conversation neuve à chaque passage. Une conversation reprise après une longue pause peut changer de machine, et le garde-fou ne s'y active qu'au chargement d'un skill.

Il ne voit ni les commandes shell ni les actions menées dans un navigateur sans connecteur. La page [Modes et garde-fou](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/modes-et-garde-fou.md) dit ce qu'il refuse et ce qu'il ne voit pas.

## Contribuer

- **Modifier le plugin** : [le guide du contributeur](https://github.com/trivoallan/mademoisellejeanne/blob/main/CONTRIBUTING.md) et [la structure du dépôt](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/contribuer/structure-du-depot.md).
- **Signaler un bug** : les [issues](https://github.com/trivoallan/mademoisellejeanne/issues). Elles sont publiques : n'y collez ni mail, ni nom, ni document.
- **Signaler une faille** : [en privé](https://github.com/trivoallan/mademoisellejeanne/blob/main/SECURITY.md), jamais dans une issue.

Tout est lu, sans délai promis.

## Licence

[AGPL-3.0-or-later](LICENSE)
