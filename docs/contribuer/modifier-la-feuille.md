# Modifier la feuille du grand tri

Les gens copient [un modèle](https://docs.google.com/spreadsheets/d/1ZR6Vmo9TRY5YTbSJSlA3CaOIx_NuVp6wbaH3Ny8TfZg/edit) hébergé chez Google. Son script vient de `clear-out-sheet/`. À chaque version, le workflow `sheet` y met le script publié. Ne le modifiez pas à la main : la version suivante l'écraserait.

Chaque version porte aussi `grand-tri.zip`, pour recréer la feuille sans ce modèle.

## Essayer un changement

1. Enregistrez votre changement dans un commit, puis construisez le zip avec `mise run build`.
2. Ouvrez `grand-tri.zip`, et suivez `LISEZ-MOI.txt` pour créer une feuille d'essai.
3. Comptez, archivez une petite ligne, puis remettez-la.

> [!WARNING]
> Ne partagez jamais une feuille d'essai, et ne lancez jamais le compte dans le modèle. Vider les cases visibles ne suffit pas : vos expéditeurs restent dans des colonnes et une feuille cachées.

## Donner l'accès au modèle

À faire une fois. Prenez un compte Google à part : l'accès vaut pour tous les projets Apps Script du compte.

1. Partagez le modèle avec ce compte, en modification. Faites la suite avec lui.
2. Activez l'API dans [les réglages d'Apps Script](https://script.google.com/home/usersettings).
3. Créez un projet dans [Google Cloud](https://console.cloud.google.com/projectcreate), et activez-y [l'API Apps Script](https://console.cloud.google.com/apis/library/script.googleapis.com).
4. Configurez [l'écran de consentement](https://console.cloud.google.com/auth/overview) pour un public externe, puis passez l'application en production. En test, l'accès expire au bout de 7 jours.
5. Créez [un client](https://console.cloud.google.com/auth/clients) de type « Application Web », avec cette adresse de redirection :

   ```text
   https://developers.google.com/oauthplayground
   ```

6. Ouvrez [OAuth Playground](https://developers.google.com/oauthplayground/). Dans la roue dentée, cochez « Use your own OAuth credentials », et donnez l'identifiant et le secret du client.
7. Autorisez ce seul accès, puis échangez le code contre un jeton d'actualisation (« refresh token »). Il commence par `1//` :

   ```text
   https://www.googleapis.com/auth/script.projects
   ```

8. Dans [les environnements du dépôt](https://github.com/trivoallan/mademoisellejeanne/settings/environments), créez `grand-tri` et limitez-le à la branche `main`. Ajoutez-y :

   | Nom | Sorte | Valeur |
   | --- | --- | --- |
   | `GOOGLE_CLIENT_ID` | Variable | L'identifiant du client |
   | `SHEET_SCRIPT_ID` | Variable | L'ID du script, dans les paramètres du projet Apps Script du modèle. Ce n'est pas l'ID de la feuille |
   | `GOOGLE_CLIENT_SECRET` | Secret | Le secret du client |
   | `GOOGLE_REFRESH_TOKEN` | Secret | Le jeton d'actualisation |

9. Lancez [le workflow `sheet`](https://github.com/trivoallan/mademoisellejeanne/actions/workflows/sheet.yml) à la main. Il met dans le modèle le script de la dernière version, puis le relit.

## Réparer un accès refusé

Le workflow affiche la raison que donne Google. `invalid_grant` désigne le jeton, `invalid_client` l'identifiant ou le secret.

Google oublie un jeton inutilisé pendant six mois. Refaites les étapes 6 et 7, remplacez `GOOGLE_REFRESH_TOKEN`, puis relancez le workflow.

Si le jeton a pu fuiter, retirez d'abord l'accès dans [les connexions du compte](https://myaccount.google.com/connections). Comparez ensuite le script du modèle à `Code.js`.

## Voir aussi

- [Publier une version](publier-une-version.md)
- [Structure du dépôt](structure-du-depot.md)
