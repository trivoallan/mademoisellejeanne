# Publier une version

[release-please](https://github.com/googleapis/release-please) ouvre la pull request de version dès que `main` reçoit un `feat` ou un `fix`. Elle s'intitule `chore: version X.Y.Z`.

## Écrire le texte de présentation

Faites-le avant de fusionner la pull request de version. Sinon, la publication échoue en route.

1. Créez ce fichier, avec le numéro de la pull request de version :

   ```text
   docs/releases/vX.Y.Z/highlights.md
   ```

2. Dites ce que la version apporte, puis ce que l'utilisateur doit faire. Ne mettez pas de titre : le workflow l'ajoute.
3. Fusionnez ce fichier dans `main`.

## Fusionner la pull request de version

L'application GitHub du dépôt ouvre cette pull request, et les contrôles partent seuls.

1. Relisez le changelog pendant qu'ils tournent.
2. Fusionnez quand tout est vert.

Elle change elle-même ces numéros, à ne jamais modifier à la main :

- celui du plugin, dans ses deux fiches ;
- celui du script du grand tri ;
- la version décrite en haut du README.

Le site tire le sien du tag publié. N'écrivez aucun numéro de version dans ses pages.

## Vérifier la publication

Ouvrez la [dernière version](https://github.com/trivoallan/mademoisellejeanne/releases/latest). Elle doit porter :

- le bon numéro ;
- le texte de présentation, sous « À retenir », puis le changelog ;
- le zip du plugin ;
- `grand-tri.zip`, [le script de la feuille](modifier-la-feuille.md).

La branche `stable` doit désigner ce tag, car Antigravity installe Jeanne depuis elle. N'y poussez rien à la main.

Le workflow [`sheet`](https://github.com/trivoallan/mademoisellejeanne/actions/workflows/sheet.yml) doit être vert : il met le script dans le modèle que les gens copient. Sinon, [réparez l'accès](modifier-la-feuille.md#réparer-un-accès-refusé).

Chaque zip porte une preuve d'origine. Après en avoir téléchargé un, vérifiez-la :

```sh
gh attestation verify mademoisellejeanne-X.Y.Z.zip -R trivoallan/mademoisellejeanne
```

Pour l'instant, la marketplace reste sur la 0.16.0, la dernière version qui s'installe depuis la racine du dépôt. Le ticket [Faire installer ce seul dossier par la marketplace](https://github.com/trivoallan/mademoisellejeanne/issues/246) la fera avancer. Traitez-le juste après la prochaine publication : d'ici là, le README annoncera une version que la marketplace ne propose pas.

## Réparer un texte oublié

Si le fichier manquait, le workflow `release` échoue, mais la version et ses zips existent déjà.

1. Ajoutez le fichier sur `main`.
2. Relancez le job en échec dans les [actions du dépôt](https://github.com/trivoallan/mademoisellejeanne/actions/workflows/release.yml).

## Remplacer la clé de l'application

Faites-le si le job `release-please` ne peut plus obtenir son jeton, ou si la clé a pu fuiter.

1. Ouvrez [vos applications GitHub](https://github.com/settings/apps), puis celle du dépôt.
2. Générez une clé privée, et supprimez l'ancienne.
3. Collez la nouvelle dans le secret `RELEASE_APP_PRIVATE_KEY` du dépôt.

## Voir aussi

- [Contribuer](../../CONTRIBUTING.md)
- [Structure du dépôt](structure-du-depot.md)
