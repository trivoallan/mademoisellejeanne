# Jeanne s'installe dans Antigravity

Antigravity est l'outil de Google qui fait travailler Gemini. Jeanne y est moins éprouvée que [dans Claude](installer-jeanne.md) : elle n'y a mené qu'un topo d'observation, et n'y a encore jamais agi.

Lisez d'abord [les risques à connaître](../explications/avant-d-installer.md). Ici, ce que Jeanne lit passe par les serveurs de Google.

## Ce qu'il vous faut

- un Mac, car aucun autre système n'a été essayé ;
- [Antigravity](https://antigravity.google/), avec sa commande `agy` ;
- un compte Google.

Un compte gratuit peut ne pas suffire. Le 1er janvier 2027, sa limite de la semaine s'est épuisée pendant une installation, après d'autres essais. Le même jour, avec Google AI Plus, l'installation et un topo sont allés au bout.

## 1. Couper la télémétrie

Dans *Paramètres > Compte*, coupez la télémétrie. Jeanne ne lit rien tant que vous ne lui avez pas dit que c'est fait.

> [!WARNING]
> Sinon, des relecteurs de Google peuvent voir vos échanges, donc vos courriels. Google ne précise pas tout ce que ce réglage arrête.

## 2. Brancher Google

Dans *Plugins > Marketplace*, installez les plugins de Google : Gmail, Agenda, Drive, Docs et Sheets. Chacun vous demande de vous connecter à sa première utilisation. Prenez toujours le même compte.

## 3. Bloquer les commandes dangereuses

[Posez les cinq règles](bloquer-les-outils.md#poser-les-règles-dans-antigravity) qui refusent les envois, les partages et les suppressions. Elles valent pour toutes vos conversations.

## 4. Ajouter le plugin

Dans le Terminal, lancez :

```text
agy plugin install https://github.com/trivoallan/mademoisellejeanne/tree/main/plugin
```

Cette adresse donne la version en préparation, parfois en avance sur la dernière version publiée. Pour mettre Jeanne à jour, relancez la même commande.

## 5. Dire bonjour

Ouvrez une conversation neuve et écrivez « Bonjour Jeanne ».

> **Jeanne :** « Bonjour. Ici, ce que je lis passe par les serveurs de Google. Avez-vous coupé la télémétrie ? »
>
> **Vous :** « Oui. Et la porte est fermée de l'intérieur. »

Antigravity peut vous demander votre accord avant une commande. Donnez-le pour cette fois seulement.

## 6. Installer le suivi et les papiers

Écrivez « Bonjour Jeanne, on s'installe ». Elle crée ses dossiers et son classeur, puis vous propose un topo d'observation : rien ne change dans vos courriels.

Google refuse parfois d'écrire dans Drive. Jeanne vous demande alors de créer les dossiers vous-même et de coller leurs liens.
