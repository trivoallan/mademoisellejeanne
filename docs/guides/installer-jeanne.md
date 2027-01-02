# Installer Jeanne

Ce guide branche vos comptes, ajoute le plugin et lance l'installation. Rien ne changera dans vos courriels : Jeanne commence par observer.

Lisez d'abord [Avant d'installer](../explications/avant-d-installer.md).

## Ce qu'il vous faut

- avoir 18 ans, l'âge que demande Claude ;
- un compte Claude. Un compte gratuit devrait suffire, mais personne ne l'a encore essayé ;
- un compte Google.

## 1. Brancher les connecteurs

Un connecteur ouvre à Claude un de vos comptes, comme Gmail.

Dans [les connecteurs de Claude](https://claude.ai/customize/connectors), branchez Gmail. Il suffit pour faire connaissance.

L'installation complète demande aussi Google Agenda, Google Drive, Google Docs et Google Sheets. Branchez-les maintenant, ou quand Jeanne vous le proposera.

## 2. Ajouter le plugin

Un plugin apprend à Claude une façon de travailler : ici, celle de Jeanne. Une marketplace est l'adresse où Claude le trouve et cherche ses mises à jour.

**Dans Claude**, ouvrez *Personnaliser > Plugins* et ajoutez une marketplace avec cette adresse. Choisissez ensuite le plugin.

```text
https://github.com/trivoallan/mademoisellejeanne
```

**Dans Claude Code**, lancez :

```text
/plugin install mademoisellejeanne --marketplace trivoallan/mademoisellejeanne
```

## 3. Dire bonjour

> [!WARNING]
> Restez hors du mode Auto. Claude vous demande alors votre accord avant chaque action. Lisez-le avant de dire oui.

Ouvrez une conversation neuve et écrivez « Bonjour Jeanne ». Elle se présente, demande votre accord pour un premier coup d'œil, puis propose une chose à alléger tout de suite.

> **Jeanne :** « Un expéditeur ressort. Depuis que vous avez acheté ce petit secrétaire, un monsieur vous a écrit 43 fois pour le racheter, toujours plus cher. On commence par lui ? »

## 4. Installer la suite

À la fin, Jeanne propose de s'installer. Vous pouvez aussi le demander : « installe mademoisellejeanne ». Elle annonce ses quatre réglages, que vous pouvez corriger d'une phrase. Elle crée ensuite ses dossiers. Puis elle dit ce qu'elle lit quand elle fait le point, attend votre « ok », et fait un premier point, sans rien changer.

Vous n'avez aucun outil à bloquer pour commencer. Jeanne vous le conseillera quand vous la laisserez agir.

Si l'installation s'interrompt, redemandez-la : elle reprend où elle en était.

La page [Votre première journée avec Jeanne](../tutoriel/premiere-journee.md) vous accompagne pas à pas.

## Mettre à jour

Dans Claude, cherchez les mises à jour depuis *Personnaliser > Plugins*. Gardez une seule copie du plugin.

Un [zip](https://github.com/trivoallan/mademoisellejeanne/releases/latest) existe aussi, mais il faut l'importer de nouveau à chaque version.

## Voir aussi

- [Votre première journée avec Jeanne](../tutoriel/premiere-journee.md)
- [Laisser Jeanne agir](laisser-jeanne-agir.md)
- [Débloquer Jeanne quand elle s'arrête](debloquer-jeanne.md)
- [Accueil](../../README.md)
