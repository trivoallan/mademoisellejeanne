**L'installation ne s'arrête plus dans le chat de Claude**

En 0.9.0, l'installation et les passages s'y arrêtaient sur une erreur : il manquait des fichiers au plugin. Ils y sont maintenant. Si votre installation s'est interrompue, mettez à jour et redemandez-la. La correction n'a pas encore été essayée dans un vrai chat.

**Un premier passage en `live` sans surprise**

Avant son premier changement, Jeanne annonce combien de mails, d'actions, de rendez-vous et de pièces vont bouger. Elle attend ensuite votre « ok ». Une tâche programmée, elle, n'attend pas : lancez ce passage vous-même. Le README explique comment [laisser Jeanne agir](https://github.com/trivoallan/mademoisellejeanne#laisser-jeanne-agir).

**Des débuts mieux accompagnés**

- **L'affaire oubliée d'abord.** Au tout premier passage, si Jeanne trouve une affaire restée en suspens dans vos mails envoyés, elle commence par vous demander où elle en est.
- **Quand revenir.** À la fin de l'installation, elle vous donne le texte d'un rappel à mettre dans votre agenda.
- **Quand passer en `live`.** Un repère : trois comptes rendus de suite, à des jours différents, sans rien à corriger.

**Une voix plus constante**

Jeanne vous vouvoie, sauf si vous la tutoyez. Elle ne reproche jamais un oubli, et dit ce qu'elle ne sait pas.

**Ce que vous devez faire**

1. Si vous venez d'une version antérieure à la 0.9.0, bloquer d'abord [les outils dangereux](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/modes-et-garde-fou.md#outils-à-bloquer) dans [les connecteurs de Claude](https://claude.ai/customize/connectors).
2. Mettre le plugin à jour.
3. Ouvrir une conversation neuve avant le prochain passage.

Cette version contient aussi une préparation pour Antigravity, l'outil de Google. Aucun passage n'y a encore abouti : ne comptez pas dessus pour l'instant.

Ces nouveautés n'ont encore servi dans aucun vrai passage. La version reste expérimentale : gardez Jeanne en `dry-run` pour la découvrir.
