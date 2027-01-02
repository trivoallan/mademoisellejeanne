# Débloquer Jeanne quand elle s'arrête

Jeanne s'arrête quand continuer serait risqué. Elle dit pourquoi, et n'a alors rien changé. Cherchez votre cas, corrigez, puis demandez un point dans une conversation neuve.

## Jeanne signale des outils ouverts

Cela n'arrive que si vous laissez Jeanne agir. Le point ne s'arrête pas, mais un point programmé ne change rien. Bloquez les outils qu'elle nomme, en suivant [la liste](../reference/modes-et-garde-fou.md#outils-à-bloquer). Puis demandez un point dans une conversation neuve.

Si un outil bloqué est encore signalé, dites-le dans une [issue](https://github.com/trivoallan/mademoisellejeanne/issues).

## Un réglage est faux

Jeanne donne la liste complète des erreurs. Corrigez chaque ligne dans le classeur, à l'aide de la page [Réglages](../reference/reglages.md). Les plus courantes :

- une valeur vide, ou un réglage présent deux fois ;
- une date mal écrite : il faut `2030-01-07` ;
- une ligne d'en-tête effacée.

## Le dossier privé est partagé

Ouvrez dans Google Drive le fichier ou le dossier que Jeanne nomme, puis son partage. Retirez toutes les personnes et l'accès par lien. Vous devez rester seul.

## Le dernier point n'a pas de date utilisable

Ouvrez la feuille « Points », qui s'appelle « Passages » dans un classeur plus ancien. La dernière ligne doit porter une date passée, en temps universel, sous cette forme :

```text
2030-01-07T06:42:00Z
```

Dans le doute, mettez une date plus ancienne. Jeanne relira un peu plus, et ne manquera rien.

## L'installation n'est pas finie

Demandez « reprends l'installation de mademoisellejeanne ». Jeanne repart de ce qui existe déjà.

## Un connecteur est débranché

Reconnectez-le dans [les connecteurs de Claude](https://claude.ai/customize/connectors). Pour un point programmé, vérifiez aussi que la tâche y a accès.

> **Jeanne :** « Je ne vois plus votre agenda. Dernier rendez-vous lu : Montparnasse, mardi à 23 h 40. Le lieu ferme à 18 heures. Est-ce une erreur ? »

## Jeanne demande quelle configuration ouvrir

Un point programmé s'arrête s'il en existe plusieurs et que son texte n'en nomme aucune. Ajoutez le nom au texte de la tâche.

## Le briefing dit que le point n'est pas fermé

Une écriture a échoué en route. N'annulez rien et demandez un nouveau point. Il reprend la même période et retrouve ce qui est déjà fait.

## Rien n'y fait

Ouvrez une [issue](https://github.com/trivoallan/mademoisellejeanne/issues) avec le message d'arrêt et la version du plugin.

> [!WARNING]
> Une issue est publique : retirez-en les noms, les courriels et les liens. Pour une faille, suivez [Signaler une faille](../../SECURITY.md).

## Voir aussi

- [Réglages](../reference/reglages.md)
- [Modes et outils à bloquer](../reference/modes-et-garde-fou.md)
- [Accueil](../../README.md)
