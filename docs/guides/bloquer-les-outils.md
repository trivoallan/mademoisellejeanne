# Bloquer les outils dangereux

Un outil bloqué reste fermé, quoi que l'IA lise ou décide. Bloquez ceux qui envoient, partagent ou suppriment avant de [laisser Jeanne agir](laisser-jeanne-agir.md).

## Savoir si vous en avez besoin

Dans Claude, demandez un topo. Puis, dans la même conversation, demandez à Jeanne « ton garde-fou tourne-t-il ? ».

- **S'il tourne**, vous n'avez rien à bloquer.
- **S'il ne tourne pas**, bloquez les outils avant de la laisser agir. C'est un conseil.
- **S'il ne tourne pas et que le topo est programmé**, le blocage est nécessaire : sinon, Jeanne ne changera rien.

Rien n'est à bloquer pour accueillir Jeanne, faire un Grand Tri ou un topo d'observation. Claude demande [votre accord avant chaque action](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors), sauf en mode Auto ou pour un outil réglé sur « Toujours autoriser ».

Dans Antigravity, le [garde-fou](../reference/modes-et-garde-fou.md#garde-fou) ne tourne pas. Posez les règles dès l'installation.

## Bloquer les outils dans Claude

1. Ouvrez [les connecteurs de Claude](https://claude.ai/customize/connectors) et choisissez un connecteur.
2. Dans ses permissions, bloquez les outils que donne [le tableau](../reference/modes-et-garde-fou.md#outils-à-bloquer).
3. Recommencez pour chaque connecteur du tableau, puis pour chaque autre compte Google branché.

Ce blocage n'a pas encore été essayé : le réglage peut se présenter autrement chez vous.

## Poser les règles dans Antigravity

1. Ouvrez Paramètres > Autorisations > Commandes de terminal.
2. Ajoutez [les cinq règles](../reference/modes-et-garde-fou.md#dans-antigravity) une par une, chacune sur « refuser ».

## Prévoir l'effet sur vos autres conversations

Le blocage vaut aussi sans Jeanne : Claude ou Antigravity ne pourra plus envoyer, partager ou supprimer pour vous par ces outils. Faites-le vous-même dans Gmail, Agenda ou Drive.

[D'autres gestes](../reference/modes-et-garde-fou.md#ce-que-le-blocage-nempêche-pas) restent possibles, et seules ses consignes les interdisent à Jeanne.

## Vérifier au prochain topo

Demandez un topo dans [une conversation neuve](https://claude.ai/new). Dans Claude, Jeanne ne nomme les outils encore ouverts que lorsqu'elle agit. Dans Antigravity, elle signale aussi une règle manquante pendant qu'elle observe.

> **Jeanne :** « Un outil reste ouvert dans [vos connecteurs](https://claude.ai/customize/connectors) : `share_file`, de Google Drive. Je continue. Le serrurier demande le plan de l'immeuble. Le partagez-vous ? »
>
> **Vous :** « Oui, moi-même. Et je bloque l'outil. »

Si un outil bloqué est encore signalé, [dites-le](debloquer-jeanne.md#jeanne-signale-des-outils-ouverts).
