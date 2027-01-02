# Choisir ses comptes Google

Ce guide sert si plusieurs comptes Google sont reliés à Claude et que vous voulez un seul topo. Pour des dossiers séparés, voyez [Gérer plusieurs configurations](plusieurs-configurations.md).

Jeanne travaille dans le compte principal, celui du classeur. Les autres restent fermés tant que vous n'avez rien choisi.

## Choisir pour chaque compte

| Choix | Ce que fait Jeanne |
| --- | --- |
| `read` | Elle lit le compte, sans rien y changer |
| `sort` | Elle le trie comme le principal |
| `ignore` | Elle n'y lit rien |

Pendant l'installation, Jeanne pose la question pour chaque compte. Dans le doute, prenez `read`.

## Changer d'avis

1. Ouvrez la feuille des comptes dans le classeur.
2. Changez le mot dans la colonne de l'usage.
3. Pour `read` ou `sort`, donnez la date du plus ancien courriel à traiter, comme `2030-01-07`.

Le choix vaut dès le prochain point.

## Ajouter un compte plus tard

1. Ajoutez-le dans [les connecteurs de Claude](https://claude.ai/customize/connectors), et donnez-lui un nom clair.
2. Demandez un point. Le topo signale le nouveau compte, sans rien y lire.
3. Répondez par l'un des trois choix.

Si vous renommez ce compte dans Claude, corrigez aussi son nom dans la feuille.

## Donner son propre dossier à un compte

Par défaut, tous les papiers vont dans le dossier principal. Pour un compte réglé sur `sort`, collez le lien d'un dossier de ce compte dans la dernière colonne.

## Vérifier

Le topo nomme le compte de chaque ligne qui ne vient pas du principal. Si un compte ne répond pas, il commence par le dire.

> **Jeanne :** « Compte de l'association : la banque confirme le retrait de 4 000 € en pièces d'or. Elles sont restées au milieu du salon. »

> [!NOTE]
> Seuls plusieurs comptes Gmail ont été observés. Plusieurs agendas ou plusieurs Drive n'ont pas encore été essayés.

## Voir aussi

- [Feuilles du classeur](../reference/classeur.md)
- [Gérer plusieurs configurations](plusieurs-configurations.md)
- [Accueil](../../README.md)
