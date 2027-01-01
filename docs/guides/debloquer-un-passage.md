# Débloquer un passage qui s'arrête

Jeanne s'arrête quand continuer serait risqué. Elle dit pourquoi, et n'a alors rien changé. Cherchez votre cas, corrigez, puis demandez un passage dans une conversation neuve.

## Le garde-fou ne répond pas

1. Vérifiez que vous êtes dans Cowork ou Claude Code, pas dans le chat classique.
2. Ouvrez une conversation neuve.
3. Si cela recommence, mettez le plugin à jour et vérifiez qu'il n'est installé qu'une fois.

Ne demandez jamais à Jeanne de s'en passer : rien n'empêcherait plus un envoi.

## Un réglage est faux

Jeanne donne la liste complète des erreurs. Corrigez chaque ligne dans le classeur, à l'aide de la page [Réglages](../reference/reglages.md). Les plus courantes :

- une valeur vide, ou un réglage présent deux fois ;
- une date mal écrite : il faut `2030-01-07` ;
- une ligne d'en-tête effacée.

## Le dossier privé est partagé

Ouvrez dans Google Drive le fichier ou le dossier que Jeanne nomme, puis son partage. Retirez toutes les personnes et l'accès par lien. Vous devez rester seul.

## Le dernier passage n'a pas de date utilisable

Ouvrez la feuille des passages. La dernière ligne doit porter une date passée, en temps universel, sous cette forme :

```text
2030-01-07T06:42:00Z
```

Dans le doute, mettez une date plus ancienne. Jeanne relira un peu plus, et ne manquera rien.

## L'installation n'est pas finie

Demandez « reprends l'installation de mademoisellejeanne ». Jeanne repart de ce qui existe déjà.

## Un connecteur est débranché

Reconnectez-le dans [les connecteurs de Claude](https://claude.ai/customize/connectors). Pour un passage programmé, vérifiez aussi que la tâche y a accès.

## Jeanne demande quelle configuration ouvrir

Un passage programmé s'arrête s'il en existe plusieurs et que son texte n'en nomme aucune. Ajoutez le nom au texte de la tâche.

## Le briefing dit que le passage n'est pas fermé

Une écriture a échoué en route. N'annulez rien et demandez un nouveau passage. Il reprend la même période et retrouve ce qui est déjà fait.

## Rien n'y fait

Ouvrez une [issue](https://github.com/trivoallan/mademoisellejeanne/issues) avec le message d'arrêt et la version du plugin. Elle est publique : retirez-en les noms, les mails et les liens. Pour une faille, suivez [Signaler une faille](../../SECURITY.md).

## Voir aussi

- [Réglages](../reference/reglages.md)
- [Modes et garde-fou](../reference/modes-et-garde-fou.md)
- [Sommaire](../../README.md)
