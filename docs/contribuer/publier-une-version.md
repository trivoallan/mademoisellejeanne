# Publier une version

Ce guide s'adresse au mainteneur. Il suppose que la pull request de version est ouverte.

[release-please](https://github.com/googleapis/release-please) l'ouvre dès que `main` reçoit un `feat` ou un `fix`. Elle s'intitule `chore: version X.Y.Z`.

## Écrire le texte de présentation

Faites-le avant de fusionner la pull request de version. Sinon, la publication échoue en route.

1. Créez ce fichier, avec le numéro de la pull request de version :

   ```text
   docs/releases/vX.Y.Z/highlights.md
   ```

2. Dites ce que la version apporte, puis ce que l'utilisateur doit faire. Ne mettez pas de titre : le workflow l'ajoute.
3. Fusionnez ce fichier dans `main`.

## Fusionner la pull request de version

Un robot ouvre cette pull request. GitHub attend donc votre accord pour lancer les contrôles, et la fusion reste bloquée sans eux.

1. En bas de la pull request, approuvez le lancement des workflows.
2. Relisez le changelog pendant qu'ils tournent.
3. Fusionnez quand tout est vert.

Chaque changement dans `main` peut mettre à jour cette pull request. Il faut alors approuver de nouveau.

Elle change elle-même ces numéros, à ne jamais modifier à la main :

- celui du plugin ;
- le tag proposé par la marketplace ;
- la version décrite en haut du README.

Le site tire le sien du tag publié. N'écrivez aucun numéro de version dans ses pages.

## Vérifier la publication

Ouvrez la [dernière version](https://github.com/trivoallan/mademoisellejeanne/releases/latest). Elle doit porter :

- le bon numéro ;
- le texte de présentation, sous « À retenir », puis le changelog ;
- le zip du plugin.

Le zip porte une preuve d'origine. Après l'avoir téléchargé, vérifiez-la :

```sh
gh attestation verify mademoisellejeanne-X.Y.Z.zip -R trivoallan/mademoisellejeanne
```

Mettez ensuite le plugin à jour depuis la marketplace, et vérifiez que la nouvelle version arrive.

## Réparer un texte oublié

Si le fichier manquait, le workflow `release` échoue, mais la version et le zip existent déjà.

1. Ajoutez le fichier sur `main`.
2. Relancez le job en échec dans les [actions du dépôt](https://github.com/trivoallan/mademoisellejeanne/actions/workflows/release.yml).

## Voir aussi

- [Contribuer](../../CONTRIBUTING.md)
- [Structure du dépôt](structure-du-depot.md)
