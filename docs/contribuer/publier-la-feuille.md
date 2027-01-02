# Publier la feuille du grand tri

La feuille que les gens copient est un modèle hébergé dans un compte Google. Son script vient de `clear-out-sheet/`. Rien ne le met à jour tout seul.

## Créer le modèle

1. Créez [une feuille de calcul vide](https://sheets.new) et nommez-la « Grand tri de Jeanne ».
2. Ouvrez Extensions, puis Apps Script.
3. Dans les paramètres du projet, affichez le fichier manifeste `appsscript.json`.
4. Remplacez les deux fichiers par `Code.js` et `appsscript.json` du dépôt, et enregistrez.
5. Rechargez la feuille : le menu « Mademoiselle Jeanne » doit apparaître.

## Essayer

Faites une copie, et essayez dans cette copie. Comptez, archivez une petite ligne, puis remettez-la.

> [!WARNING]
> Ne lancez jamais le compte dans le modèle, et ne partez jamais d'une feuille d'essai. Vider les cases visibles ne suffit pas : vos expéditeurs restent dans des colonnes et une feuille cachées.

## Partager

1. Partagez le modèle en lecture à toute personne qui a le lien.
2. Dans son adresse, remplacez `/edit` et la suite par `/copy`.
3. Mettez cette adresse dans `plugin/skills/declutter/references/sheet.md` et `docs/guides/vider-une-tres-grosse-boite.md`.

Après un changement du script, recopiez les deux fichiers dans le modèle. Les copies déjà faites gardent l'ancien.

## Voir aussi

- [Structure du dépôt](structure-du-depot.md)
