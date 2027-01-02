# Gérer plusieurs configurations

Jeanne peut s'occuper de dossiers séparés depuis le même compte Claude : le vôtre et celui d'une association, par exemple. Chaque configuration a son classeur, son journal, ses courriels et ses règles. Rien ne passe de l'une à l'autre.

> [!NOTE]
> Cette fonction n'a pas encore été essayée avec deux configurations réelles.

## Préparer le compte Google

Il faut un compte Google par configuration.

1. Ouvrez [les connecteurs de Claude](https://claude.ai/customize/connectors).
2. Ajoutez le compte dédié à Gmail, Google Agenda, Google Drive, Google Docs et Google Sheets.
3. Si Jeanne suit déjà ce compte ailleurs, réglez-le d'abord sur `ignore` dans cette configuration.

## Installer la configuration

1. Ouvrez une conversation neuve.
2. Demandez « installe une autre configuration ».
3. Donnez-lui un nom court, comme « Association ».
4. Répondez aux questions, comme à la première installation.

La première configuration s'appelle « Mademoiselle Jeanne ».

## Corriger les tâches programmées

Nommez la configuration dans le texte de chaque tâche, y compris les anciennes :

```text
Run the `pass` skill of mademoisellejeanne for the configuration Association
```

Sans nom, le point s'arrête.

## Demander un point

Dites « fais le point pour l'association ». Si vous ne nommez rien, Jeanne demande laquelle ouvrir. Prenez une conversation par configuration.

## Savoir ce qui reste commun

Trello et YNAB servent à toutes les configurations. Jeanne s'en tient aux boards de la configuration ouverte, mais rien ne peut le garantir. Seule la première lit la boîte de réception de Trello.

## Vérifier

Le titre du topo porte le nom de la configuration.

> **Jeanne :** « Association. Les voisins se réunissent jeudi. L'Italien jure avoir entendu du russe, une langue qu'il ne connaît pas. »

## Voir aussi

- [Choisir ses comptes Google](comptes-google.md)
- [Demander et programmer un point](programmer-un-point.md)
- [Accueil](../../README.md)
