# Installer Jeanne

Ce guide branche vos comptes, ajoute le plugin et lance l'installation. Rien ne changera dans vos mails : Jeanne commence à blanc.

Lisez d'abord [Avant d'installer](../explications/avant-d-installer.md).

## Ce qu'il vous faut

- avoir 18 ans, l'âge que demande Claude ;
- un compte Claude. Un compte gratuit devrait suffire, mais personne ne l'a encore essayé ;
- un compte Google.

## 1. Brancher les connecteurs

Dans [les connecteurs de Claude](https://claude.ai/customize/connectors), branchez Gmail, Google Agenda, Google Drive, Google Docs et Google Sheets.

## 2. Bloquer les outils dangereux

Dans la même page, ouvrez chaque connecteur et bloquez les outils qui envoient, partagent ou suppriment. [La liste est ici](../reference/modes-et-garde-fou.md#outils-à-bloquer). Claude ne pourra plus s'en servir, même dans vos autres conversations.

> [!WARNING]
> Ne sautez pas cette étape. Sans ce blocage, seules ses consignes retiennent Jeanne d'envoyer, de partager ou de supprimer.

## 3. Ajouter le plugin

**Dans Claude**, ouvrez *Personnaliser > Plugins* et ajoutez une marketplace avec cette adresse. Choisissez ensuite le plugin.

```text
https://github.com/trivoallan/mademoisellejeanne
```

**Dans Claude Code**, lancez :

```text
/plugin install mademoisellejeanne --marketplace trivoallan/mademoisellejeanne
```

## 4. Lancer l'installation

Ouvrez une conversation neuve et demandez « installe mademoisellejeanne ». Jeanne dit ce qu'elle va lire et attend votre « ok ». Elle annonce ses quatre réglages, que vous pouvez corriger d'une phrase. Elle crée ensuite ses dossiers, puis fait un premier passage à blanc.

Si l'installation s'interrompt, redemandez-la : elle reprend où elle en était.

La page [Votre première journée avec Jeanne](../tutoriel/premiere-journee.md) vous accompagne pas à pas.

## Mettre à jour

Dans Claude, cherchez les mises à jour depuis *Personnaliser > Plugins*. Gardez une seule copie du plugin.

Un [zip](https://github.com/trivoallan/mademoisellejeanne/releases/latest) existe aussi, mais il faut l'importer de nouveau à chaque version.

## Voir aussi

- [Votre première journée avec Jeanne](../tutoriel/premiere-journee.md)
- [Laisser Jeanne agir](laisser-jeanne-agir.md)
- [Débloquer un passage qui s'arrête](debloquer-un-passage.md)
- [Accueil](../../README.md)
