# Demander et programmer un topo

Pour vous faire un topo, Jeanne parcourt vos courriels, vos rendez-vous, vos actions et vos papiers. Puis elle vous dit où vous en êtes. Demandez-le quand vous voulez. Une tâche programmée peut aussi le lancer à heure fixe. Il faut que Jeanne soit installée.

## Demander un topo

1. Ouvrez une conversation neuve dans Claude.
2. Écrivez « fais-moi un topo ».
3. Lisez le topo, puis répondez aux questions.

Prenez une conversation neuve à chaque topo : une vieille garde en tête des réglages et des courriels dépassés.

## Décider si vous le programmez

> [!WARNING]
> Un topo programmé lit vos courriels sans que vous soyez là. Anthropic [déconseille les tâches programmées](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely) sur des données sensibles. Si vous hésitez, continuez à le demander vous-même.

Lancez aussi vous-même le premier topo où Jeanne agit : c'est le plus gros. Elle vous annonce alors ce qui va bouger et attend votre « ok ». Programmé, ce topo agit sans attendre, et donne les nombres à la fin.

Bloquez d'abord [les outils dangereux](../reference/modes-et-garde-fou.md#outils-à-bloquer). S'il en reste un d'ouvert, le topo programmé lit sans rien changer.

Un compte Claude gratuit n'a pas de tâches programmées. Mettez plutôt un rappel dans votre agenda, avec la phrase « fais-moi un topo ».

## Programmer le topo

1. Demandez à Jeanne « fais-moi un topo chaque matin à 8 heures ». Si elle a l'outil qu'il faut, elle crée la tâche après votre accord.
2. Sinon, créez une tâche programmée dans Claude, avec ce texte :

   ```text
   Run the `pass` skill of mademoisellejeanne
   ```

3. Donnez à la tâche vos cinq connecteurs Google : Gmail, Agenda, Drive, Docs et Sheets. Ajoutez Trello ou YNAB si vous vous en servez.
4. Si vous avez plusieurs configurations, ajoutez le nom au texte :

   ```text
   Run the `pass` skill of mademoisellejeanne for the configuration Association
   ```

## Vérifier que la tâche marche

Ouvrez la conversation du premier topo programmé. Elle doit contenir une liste numérotée de questions. Répondez-y à la suite, par exemple « 1 oui, 3 non ».

> **Jeanne :** « 1. Le serrurier a trouvé la porte et les fenêtres fermées de l'intérieur. Je note sa facture ? 2. Un voisin demande qui marchait sur le toit. Que lui répondre ? »

> [!NOTE]
> Le topo programmé n'a pas encore été essayé jusqu'au bout. Surveillez les premiers, et ne comptez pas dessus ordinateur éteint.

## Arrêter la tâche

Supprimez-la là où vous l'avez créée, dans les tâches programmées de Claude.

## Voir aussi

- [Répondre à Jeanne et la corriger](repondre-et-corriger.md)
- [Débloquer Jeanne quand elle s'arrête](debloquer-jeanne.md)
- [Les rituels de Jeanne](../explications/les-rituels.md)
- [Accueil](../../README.md)
