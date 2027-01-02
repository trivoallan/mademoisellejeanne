# Demander et programmer un topo

Pour vous faire un topo, Jeanne parcourt vos courriels, vos rendez-vous, vos actions et vos papiers. Puis elle vous dit où vous en êtes. Demandez-le quand vous voulez. Une tâche programmée peut aussi le lancer à heure fixe. Il faut que Jeanne soit installée.

## Demander un topo

1. Ouvrez [une conversation neuve](https://claude.ai/new) dans Claude.
2. Écrivez « fais-moi un topo ».
3. Lisez le topo, puis [répondez aux questions](repondre-et-corriger.md).

Prenez une conversation neuve à chaque topo : une vieille garde en tête des réglages et des courriels dépassés.

## Décider si vous le programmez

> [!WARNING]
> Un topo programmé lit vos courriels sans que vous soyez là. Anthropic [déconseille les tâches programmées](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely) sur des données sensibles. Si vous hésitez, continuez à le demander vous-même.

Avant de le programmer pour que Jeanne agisse :

- lancez vous-même [le premier topo où elle agit](laisser-jeanne-agir.md#le-premier-topo-où-elle-agit) ;
- bloquez [les outils dangereux](../reference/modes-et-garde-fou.md#outils-à-bloquer), sinon elle ne changera rien. Vous pouvez vous en passer là où son [garde-fou](../reference/modes-et-garde-fou.md#garde-fou) tourne.

Un compte Claude gratuit n'a pas de tâches programmées. Mettez plutôt un rappel dans votre agenda, avec la phrase « fais-moi un topo ».

## Programmer le topo

1. Demandez à Jeanne « fais-moi un topo chaque matin à 8 heures ». Si elle a l'outil qu'il faut, elle crée la tâche après votre accord.
2. Sinon, créez [une tâche programmée](https://claude.ai/scheduled-task) dans Claude, avec ce texte :

   ```text
   Run the `pass` skill of mademoisellejeanne
   ```

3. Donnez à la tâche vos cinq connecteurs Google : Gmail, Agenda, Drive, Docs et Sheets. Ajoutez Trello ou YNAB si vous vous en servez.
4. Si vous avez plusieurs configurations, ajoutez le nom au texte :

   ```text
   Run the `pass` skill of mademoisellejeanne for the configuration Association
   ```

## Vérifier que la tâche marche

Ouvrez la conversation du premier topo programmé. Elle doit contenir une liste numérotée de questions. [Répondez-y](repondre-et-corriger.md#répondre-aux-questions) dans la même conversation.

> **Jeanne :** « 1. Le serrurier a trouvé la porte et les fenêtres fermées de l'intérieur. Je note sa facture ? 2. Un voisin demande qui marchait sur le toit. Que lui répondre ? »
>
> **Vous :** « 1 oui. 2 que je dormais. »

Surveillez les premiers topos programmés, et ne comptez pas dessus ordinateur éteint.

## Arrêter la tâche

Supprimez-la là où vous l'avez créée, dans [les tâches programmées](https://claude.ai/scheduled-task) de Claude.
