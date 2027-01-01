# Demander et programmer un passage

Un passage se demande quand vous voulez. Une tâche programmée peut aussi le lancer à heure fixe. Il faut que Jeanne soit installée.

## Demander un passage

1. Ouvrez une conversation neuve dans Cowork ou Claude Code.
2. Écrivez « fais un passage ».
3. Lisez le briefing, puis répondez aux questions.

Une vieille conversation peut avoir perdu le garde-fou. C'est pourquoi chaque passage a la sienne.

## Décider si vous le programmez

Un passage programmé lit vos mails sans que vous soyez là. Anthropic [déconseille les tâches programmées](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely) sur des données sensibles. Si vous hésitez, continuez à le demander vous-même.

Lancez aussi vous-même le premier passage en `live` : c'est le plus gros.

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

Le passage programmé n'a pas encore été essayé jusqu'au bout. Surveillez les premiers, et ne comptez pas dessus ordinateur éteint.

## Arrêter la tâche

Supprimez-la là où vous l'avez créée, dans les tâches programmées de Claude.

## Voir aussi

- [Répondre à Jeanne et la corriger](repondre-et-corriger.md)
- [Débloquer un passage qui s'arrête](debloquer-un-passage.md)
- [Sommaire](../../README.md)
