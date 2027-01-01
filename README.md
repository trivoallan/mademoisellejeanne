# Mademoiselle Jeanne

Une assistante personnelle, dans Claude. Elle trie vos mails, suit vos affaires en cours et range vos papiers. Puis elle vous dit ce qui attend une réponse.

Voici ce que vous recevez à chaque passage (exemple inventé) :

> **Ce qui attend une réponse**
> - Maison : le syndic attend votre vote avant vendredi.
> - École : l'école réclame une attestation d'assurance. L'avez-vous ?
>
> **Ce qui a été fait**
> 41 mails archivés, 6 actions notées, 3 pièces rangées.

> **État : à peine éprouvé.** Jeanne est expérimentale. Le mode `live`, où elle agit pour de bon, n'a servi que le 1er janvier 2027, chez une seule personne. Gardez-la en `dry-run`, son mode de départ, pour l'instant.
>
> **Version décrite : la 0.10.0.** Vérifiez qu'elle est bien la [dernière version publiée](https://github.com/trivoallan/mademoisellejeanne/releases/latest).
> Sinon, mettez le plugin à jour.

## Avant d'installer

- Jeanne lit vos mails, votre agenda et vos pièces. Ce qu'elle lit passe par les serveurs d'Anthropic, ou par ceux de Google si vous choisissez Antigravity.
- Ce qu'elle retient reste dans votre Google Drive. Son auteur ne reçoit rien.
- Elle commence à blanc, et vous seul la faites passer en `live`.
- Elle a pour règle de ne rien envoyer, partager ni supprimer. Bloquez ces outils dans Claude : sinon, rien d'autre que cette règle ne la retient.
- Elle se trompe parfois. C'est un logiciel expérimental, sans garantie.

Lisez [les risques en deux minutes](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/explications/avant-d-installer.md), puis [ce qu'elle lit, change et garde](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/donnees.md).

## Installation

Il vous faut :

- avoir 18 ans, l'âge que demande Claude ;
- un compte Claude. Un compte gratuit devrait suffire, mais personne ne l'a encore essayé ;
- un compte Google.

### 1. Brancher les connecteurs

Dans [les connecteurs de Claude](https://claude.ai/customize/connectors), branchez Gmail, Google Agenda, Google Drive, Google Docs et Google Sheets.

### 2. Bloquer les outils dangereux

Dans la même page, ouvrez chaque connecteur et bloquez les outils qui envoient, partagent ou suppriment. [La liste est ici](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/modes-et-garde-fou.md#outils-à-bloquer). Claude ne pourra plus s'en servir, même dans vos autres conversations.

### 3. Ajouter le plugin

**Dans Claude**, ouvrez *Personnaliser > Plugins* et ajoutez une marketplace avec cette adresse. Choisissez ensuite le plugin.

```text
https://github.com/trivoallan/mademoisellejeanne
```

**Dans Claude Code**, lancez :

```text
/plugin install mademoisellejeanne --marketplace trivoallan/mademoisellejeanne
```

### 4. Installer Jeanne

Ouvrez une conversation neuve et demandez « installe mademoisellejeanne ». Jeanne dit ce qu'elle va lire et attend votre « ok ». Elle pose quatre questions, crée ses dossiers, puis fait un premier passage à blanc.

Si l'installation s'interrompt, redemandez-la : elle reprend où elle en était.

La page [Votre première journée avec Jeanne](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/tutoriel/premiere-journee.md) vous accompagne pas à pas.

### Dans Antigravity, à l'essai

Jeanne s'installe aussi dans Antigravity, l'outil de Google qui fait travailler Gemini. Deux personnes l'y ont essayée le 1er janvier 2027 :

- avec Google AI Plus, l'installation et un passage à blanc sont allés au bout. Il restait ensuite 94 % de la limite affichée ;
- avec un compte gratuit, la limite de la semaine s'est épuisée pendant l'installation, après d'autres essais le même jour.

Le mode `live` n'y a pas encore servi. Ces essais ont eu lieu sur Mac. N'installez pas Jeanne dans Antigravity sur un autre système pour l'instant.

Pour l'essayer :

1. Dans *Paramètres > Compte*, coupez la télémétrie. Sinon, des relecteurs de Google peuvent voir vos échanges. Google n'a pas précisé tout ce que ce réglage arrête.
2. Dans *Plug-ins*, installez ceux de Google : Gmail, Agenda, Drive, Docs et Sheets.
3. Bloquez les commandes dangereuses avec [ces cinq règles](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/modes-et-garde-fou.md#dans-antigravity).
4. Dans le Terminal, lancez la commande ci-dessous. Demandez ensuite « installe mademoisellejeanne » dans une conversation neuve.

```text
agy plugin install https://github.com/trivoallan/mademoisellejeanne
```

### Mettre à jour

Dans Claude, cherchez les mises à jour depuis *Personnaliser > Plugins*. Gardez une seule copie du plugin. Un [zip](https://github.com/trivoallan/mademoisellejeanne/releases/latest) existe aussi, mais il faut l'importer de nouveau à chaque version.

## Laisser Jeanne agir

Après l'installation, chaque passage est à blanc : Jeanne dit ce qu'elle ferait, et ne doit toucher ni à vos mails, ni à vos actions, ni à votre agenda. Pour en sortir :

1. Lisez ses comptes rendus, et corrigez-la si elle se trompe. Un bon repère : trois comptes rendus de suite, à des jours différents, sans rien à corriger. C'est un conseil, pas une condition.
2. Ouvrez le classeur du dossier privé. À la première feuille, à la ligne `mode`, remplacez `dry-run` par `live`. Elle a pour règle de ne jamais le faire à votre place.
3. Ouvrez une conversation neuve et demandez un passage.

Lancez ce premier passage vous-même, plutôt que de le laisser à une tâche programmée. C'est le plus gros : il traite tout ce qui s'est accumulé depuis l'installation. Il vérifie aussi les réponses que vous avez données à blanc, puis les applique.

Avant le premier changement, elle annonce combien de mails, d'actions, de rendez-vous et de pièces vont bouger, puis attend votre « ok ». Si vous refusez, rien ne change. Elle ne le demande qu'à ce passage. Lancé par une tâche programmée, il n'attend pas : les nombres sont dans le briefing.

Pour revenir en arrière, écrivez `dry-run` au même endroit. Ce qui a déjà été fait le reste.

## Documentation

Jeanne s'inspire de la méthode GTD (*Getting Things Done*). Vous n'avez pas besoin de la connaître.

**Comprendre**

- [Votre première journée avec Jeanne](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/tutoriel/premiere-journee.md)
- [Avant d'installer](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/explications/avant-d-installer.md)
- [Comment Jeanne travaille](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/explications/comment-jeanne-travaille.md)

**Au quotidien**

- [Demander et programmer un passage](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/programmer-un-passage.md)
- [Répondre à Jeanne et la corriger](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/repondre-et-corriger.md)
- [Gérer ses actions](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/gerer-ses-actions.md), dans le classeur ou dans Trello
- [Suivre un sujet](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/suivre-un-sujet.md)
- [Faire sa revue de la semaine](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/faire-sa-revue.md)
- [Débloquer un passage qui s'arrête](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/debloquer-un-passage.md)
- [Arrêter Jeanne](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/arreter-jeanne.md)

**Adapter Jeanne**, quand vous en aurez besoin

- [Ranger par thème](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/ranger-par-theme.md)
- [Partir d'un dossier déjà rempli](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/dossier-existant.md)
- [Suivre les mois et un budget](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/mois-et-budget.md)
- [Choisir ses comptes Google](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/comptes-google.md)
- [Gérer plusieurs configurations](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/plusieurs-configurations.md)

**Consulter**

- [Réglages](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/reglages.md)
- [Feuilles du classeur](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/classeur.md)
- [Ce que Jeanne lit, change et garde](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/donnees.md)
- [Modes et outils à bloquer](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/modes-et-garde-fou.md)
- [Glossaire](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/glossary.md)

## Aide et contributions

Tout passe par GitHub, avec un compte gratuit. Tout est lu, sans délai promis.

- **Signaler un bug** : les [issues](https://github.com/trivoallan/mademoisellejeanne/issues). Elles sont publiques : n'y collez ni mail, ni nom, ni document.
- **Signaler une faille** : [en privé](https://github.com/trivoallan/mademoisellejeanne/blob/main/SECURITY.md), jamais dans une issue.
- **Modifier le plugin** : [le guide du contributeur](https://github.com/trivoallan/mademoisellejeanne/blob/main/CONTRIBUTING.md).

Vous veniez d'une version qui rangeait tout dans un dépôt GitHub ? Suivez les [notes de la 0.5.0](https://github.com/trivoallan/mademoisellejeanne/releases/tag/v0.5.0).

## Licence

[AGPL-3.0-or-later](LICENSE)
