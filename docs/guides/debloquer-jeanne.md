# Débloquer Jeanne quand elle s'arrête

Jeanne s'arrête quand continuer serait risqué, et dit pourquoi. Arrêtée à l'ouverture d'un topo, elle n'a rien changé. D'autres messages signalent un problème sans l'arrêter. Cherchez votre cas, corrigez, puis demandez un topo dans une conversation neuve.

## Jeanne signale des outils ouverts

Dans Claude, cela n'arrive que si vous laissez Jeanne agir, et que son garde-fou ne tourne pas. Le topo ne s'arrête pas, mais un topo programmé ne change rien. Bloquez les outils qu'elle nomme, en suivant [la liste](../reference/modes-et-garde-fou.md#outils-à-bloquer).

Si un outil bloqué est encore signalé, dites-le dans une [issue](https://github.com/trivoallan/mademoisellejeanne/issues).

## Le garde-fou refuse une action

Jeanne vous dit ce qu'il a refusé. [Certaines actions](../reference/modes-et-garde-fou.md#garde-fou), comme un envoi, un partage ou une suppression, restent toujours à faire par vous. S'il l'a refusée parce qu'elle observe encore, [laissez-la agir](laisser-jeanne-agir.md), puis ouvrez une conversation neuve.

## Un réglage est faux

Jeanne donne la liste complète des erreurs. Corrigez chaque ligne dans le classeur, à l'aide de la page [Réglages](../reference/reglages.md). Les plus courantes :

- une valeur vide, ou un réglage présent deux fois ;
- une date mal écrite : il faut `2030-01-07` ;
- une ligne d'en-tête effacée.

## Le dossier privé est partagé

Ouvrez dans Google Drive le fichier ou le dossier que Jeanne nomme, puis son partage. Retirez toutes les personnes et l'accès par lien. Vous devez rester seul.

## Le dernier topo n'a pas de date utilisable

Ouvrez la feuille « Topos », qui s'appelle « Points » ou « Passages » dans un classeur plus ancien. La dernière ligne doit porter une date passée, en temps universel, sous cette forme :

```text
2030-01-07T06:42:00Z
```

Dans le doute, mettez une date plus ancienne. Jeanne relira un peu plus, et ne manquera rien.

## L'installation n'est pas finie

Demandez « reprends l'installation de mademoisellejeanne ». Jeanne repart de ce qui existe déjà.

## Un connecteur est débranché

Reconnectez-le dans [les connecteurs de Claude](https://claude.ai/customize/connectors). Pour un topo programmé, vérifiez aussi que la tâche y a accès.

> **Jeanne :** « Je ne vois plus votre agenda. Dernière ligne lue : Jardin des Plantes, 15 heures, pour la cage. Est-ce toujours prévu ? »
>
> **Vous :** « Oui. Je rebranche l'agenda. »

## Jeanne demande quelle configuration ouvrir

Un topo programmé s'arrête s'il en existe plusieurs et que son texte n'en nomme aucune. Ajoutez le nom au texte de la tâche.

## Jeanne dit que le topo n'est pas fermé

Une écriture a échoué en route. N'annulez rien et demandez un nouveau topo. Il reprend la même période et retrouve ce qui est déjà fait.

## Rien n'y fait

Ouvrez une [issue](https://github.com/trivoallan/mademoisellejeanne/issues) avec le message d'arrêt et la version du plugin.

> [!WARNING]
> Une issue est publique : retirez-en les noms, les courriels et les liens. Pour une faille, suivez [Signaler une faille](../../SECURITY.md).
