# Modifier la feuille du grand tri

Chacun crée sa feuille et y colle le script. Ce script vient de `clear-out-sheet/`, et chaque version publiée le joint dans `grand-tri.zip`. Aucune feuille n'est hébergée pour les autres.

| Fichier de `clear-out-sheet/` | Nom dans le zip |
| --- | --- |
| `Code.js` | `Code.gs.txt` |
| `appsscript.json` | `appsscript.json.txt` |
| `LISEZ-MOI.txt` | `LISEZ-MOI.txt` |

Le numéro en tête de `Code.js` dit de quelle version vient une feuille. release-please l'avance, ne le modifiez pas à la main.

## Essayer un changement

1. Enregistrez votre changement dans un commit, puis construisez le zip :

   ```sh
   mise run build
   ```

2. Préparez une feuille avec ce zip, en suivant [le guide](../guides/vider-une-tres-grosse-boite.md#préparer-la-feuille).
3. Comptez, archivez une petite ligne, puis remettez-la.

> [!WARNING]
> Ne partagez jamais une feuille d'essai. Vider les cases visibles ne suffit pas : vos expéditeurs restent dans des colonnes et une feuille cachées.

## Changer les étapes

Les étapes figurent à trois endroits. Changez-les ensemble :

- `docs/guides/vider-une-tres-grosse-boite.md`, que lisent les gens ;
- `plugin/skills/declutter/references/sheet.md`, que lit Jeanne ;
- `clear-out-sheet/LISEZ-MOI.txt`, dans le zip.

Une feuille déjà préparée garde son ancien script. Pour le remplacer, la personne recolle les deux fichiers.

## Voir aussi

- [Publier une version](publier-une-version.md)
- [Structure du dépôt](structure-du-depot.md)
