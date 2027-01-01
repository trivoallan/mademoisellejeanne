# Demander et programmer un passage

Un passage se demande quand vous voulez. Une tâche programmée peut aussi le lancer à heure fixe. Il faut que Jeanne soit installée.

## Demander un passage

1. Ouvrez une conversation neuve dans Claude.
2. Écrivez « fais un passage ».
3. Lisez le briefing, puis répondez aux questions.

Prenez une conversation neuve à chaque passage : une vieille garde en tête des réglages et des mails dépassés.

## Décider si vous le programmez

> [!WARNING]
> Un passage programmé lit vos mails sans que vous soyez là. Anthropic [déconseille les tâches programmées](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely) sur des données sensibles. Si vous hésitez, continuez à le demander vous-même.

Lancez aussi vous-même le premier passage en `live` : c'est le plus gros. Jeanne vous annonce alors ce qui va bouger et attend votre « ok ». Programmé, ce passage agit sans attendre, et donne les nombres dans le briefing.

Bloquez d'abord [les outils dangereux](../reference/modes-et-garde-fou.md#outils-à-bloquer). S'il en reste un d'ouvert, le passage programmé lit sans rien changer.

Un compte Claude gratuit n'a pas de tâches programmées. Mettez plutôt un rappel dans votre agenda, avec la phrase « fais un passage ».

## Programmer le passage

1. Demandez à Jeanne « programme un passage chaque matin à 8 heures ». Si elle a l'outil qu'il faut, elle crée la tâche après votre accord.
2. Sinon, créez une tâche programmée dans Claude, avec ce texte :

   ```text
   Run the `pass` skill of mademoisellejeanne
   ```

3. Donnez à la tâche vos cinq connecteurs Google : Gmail, Agenda, Drive, Docs et Sheets. Ajoutez Trello ou YNAB si vous vous en servez.
4. Si vous avez plusieurs configurations, ajoutez le nom au texte :

   ```text
   Run the `pass` skill of mademoisellejeanne for the configuration Club
   ```

## Vérifier que la tâche marche

Ouvrez la conversation du premier passage programmé. Elle doit finir par un briefing, avec les questions en liste numérotée. Répondez-y à la suite, par exemple « 1 oui, 3 non ».

> [!NOTE]
> Le passage programmé n'a pas encore été essayé jusqu'au bout. Surveillez les premiers, et ne comptez pas dessus ordinateur éteint.

## Arrêter la tâche

Supprimez-la là où vous l'avez créée, dans les tâches programmées de Claude.

## Voir aussi

- [Répondre à Jeanne et la corriger](repondre-et-corriger.md)
- [Débloquer un passage qui s'arrête](debloquer-un-passage.md)
- [Sommaire](../../README.md)
