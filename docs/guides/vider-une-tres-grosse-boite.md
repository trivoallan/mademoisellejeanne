# Faire le Grand Tri avec une feuille

Il reste plus de 1 000 conversations après un premier paquet ? Une feuille de calcul peut compter tous vos gros expéditeurs, puis archiver des milliers de courriels en quelques clics. Vous cochez, elle archive.

Commencez par [un premier paquet avec Jeanne](vider-sa-boite.md). Installez-vous ensuite devant un ordinateur.

## Ce que vous acceptez

> [!WARNING]
> L'accès que Google vous demande permet aussi d'envoyer des courriels. Le script n'en envoie aucun, et [son code est public](https://github.com/trivoallan/mademoisellejeanne/tree/main/clear-out-sheet).

- Google avertit qu'il n'a pas validé l'application. C'est normal : le script est dans votre feuille, et vous en êtes le propriétaire.
- Votre feuille contient les adresses de vos expéditeurs et quelques objets. Ne la partagez pas.

## Préparer la feuille

1. Téléchargez [grand-tri.zip](https://github.com/trivoallan/mademoisellejeanne/releases/latest/download/grand-tri.zip) et ouvrez-le. Il contient deux textes à coller.
2. Avec le compte Google à trier, ouvrez [une feuille de calcul vide](https://sheets.new) et nommez-la « Grand tri ».
3. Ouvrez *Extensions*, puis *Apps Script*.
4. Remplacez tout le contenu de `Code.gs` par celui de `Code.gs.txt`.
5. Dans les paramètres du projet, la roue dentée, affichez le fichier manifeste `appsscript.json`.
6. Revenez à l'éditeur, et remplacez tout le contenu de ce fichier par celui de `appsscript.json.txt`.
7. Enregistrez les deux fichiers, puis rechargez la feuille de calcul.

Le menu « Mademoiselle Jeanne » apparaît au bout de quelques secondes.

## Compter

1. Dans ce menu, choisissez un des deux comptes ci-dessous.
2. Donnez l'accès, puis choisissez à nouveau le même compte.
3. Recommencez tant que la feuille dit qu'il reste des courriels à compter.

| Compte | Ce qu'il montre |
| --- | --- |
| « 1. Compter la boîte de réception » | Ce qui vous encombre aujourd'hui. Commencez par lui |
| « 1. Compter aussi les mails archivés » | Toute votre boîte, sauf les courriels envoyés, le spam et la corbeille. C'est plus long |

Les gros expéditeurs ont chacun leur ligne. Les lettres des petits sont réunies par année.

## Décider et archiver

1. Donnez à Jeanne le lien de votre feuille. Elle écrit un conseil à côté des lignes.
2. Cochez ce que vous voulez archiver.
3. Choisissez « 2. Archiver les lignes cochées », et confirmez.

Pour garder les commandes d'une boutique, écrivez des mots dans la colonne « Garder si l'objet contient », séparés par des virgules.

> **Vous :** « Que faire des avis de décès ? »
>
> **Jeanne :** « Il y en a 1 204, de onze journaux. Vous les ouvrez tous, le matin même. Je conseille de garder. »

La feuille laisse dans la boîte les courriels récents, étoilés ou avec une pièce jointe, et ceux des personnes à qui vous avez écrit.

## Mettre à la corbeille

Si vous voulez aussi vous débarrasser de vieux courriels archivés :

1. Cochez les lignes.
2. Choisissez « 3. Mettre à la corbeille les mails archivés des lignes cochées ».
3. Vérifiez le nombre annoncé, et confirmez.

Les courriels encore dans la boîte de réception ne partent pas : archivez-les d'abord. **Gmail efface la corbeille après 30 jours, pour de bon.**

## Revenir en arrière

Cochez la ligne, puis choisissez :

- « Remettre dans la boîte les lignes cochées », pour des courriels archivés ;
- « Ressortir de la corbeille les lignes cochées », dans les 30 jours.

## Terminer

1. Mettez votre feuille à la corbeille dans Google Drive.
2. Retirez l'accès dans [les connexions de votre compte Google](https://myaccount.google.com/connections).

Les labels restent dans Gmail : vous pourrez encore remettre les courriels archivés. Si vous avez utilisé la corbeille, gardez la feuille 30 jours.
