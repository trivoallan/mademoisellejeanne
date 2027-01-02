# Suivre les mois et un budget

Au premier point d'un nouveau mois, Jeanne boucle le précédent. Elle réclame les papiers attendus, signale les écarts de montant et liste les échéances à venir. Le budget est facultatif.

## Accepter la liste de ce qui revient

Jeanne propose des flux : loyer, salaire, prêts, abonnements. Acceptez, corrigez ou refusez chaque ligne dans la conversation.

Si vous ignorez quand un papier doit arriver, dites-le. Jeanne n'attend alors rien.

## Lire le bouclage

Le briefing dit ce qui a été comparé, et ce que le mois attend encore.

> **Jeanne :** « Le loyer d'octobre est passé. La quittance est au nom de l'ancienne locataire, comme en septembre. Est-ce normal ? »

Pour finir un mois en attente, déposez le papier manquant dans le dossier des papiers.

## Ajouter un budget YNAB

> [!WARNING]
> Vos comptes et vos paiements passeront par Claude, et parfois ceux d'un proche. Ajouter la ligne vaut accord.

1. Branchez le connecteur YNAB sur Claude.
2. Dans les réglages, ajoutez une ligne par plan :

   ```text
   budget.plans    Maison
   ```

3. Chaque mois, remplissez YNAB, puis dites à Jeanne « c'est saisi ».

Elle compare vos catégories aux échéances. Elle ne modifie jamais YNAB.

## Ajouter un budget Google Sheets

1. Dans les réglages, ajoutez le lien du fichier à la ligne `budget.file`.
2. Dans la feuille des flux, écrivez vous-même la case à remplir, comme `Charges!F5`.
3. Dans la colonne suivante, recopiez le texte qui ouvre cette ligne du budget.

Quand elle agit, Jeanne n'écrit que des montants, et seulement dans ces cases. Elle s'abstient si la case contient une formule, ou si la ligne a bougé.

## Vérifier

Au bouclage suivant, le briefing cite le mois par son nom. Pour chaque case remplie, il donne l'ancienne valeur, la nouvelle et sa source.

## Arrêter ce suivi

Retirez des réglages les lignes `tabs.flows` et `tabs.months`, et celles du budget.

## Voir aussi

- [Réglages](../reference/reglages.md)
- [Feuilles du classeur](../reference/classeur.md)
- [Les rituels de Jeanne](../explications/les-rituels.md)
- [Accueil](../../README.md)
