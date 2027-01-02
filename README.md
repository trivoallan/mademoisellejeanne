# Mademoiselle Jeanne

Jeanne trie vos courriels, suit vos affaires en cours et classe vos papiers. Puis elle vous dit ce qui attend une réponse.

Voici ce que vous recevez quand Jeanne vous fait un topo :

> **Ce qui attend une réponse**
> - Commissariat : je ne trouve pas de réponse à votre courriel du 12 mars, sur le vol du petit secrétaire. Vous a-t-on rappelé ?
> - Assurance : la liste des objets volés est demandée avant vendredi. Je l'ai trouvée dans vos courriels. Le voleur l'a tapée lui-même.
>
> **Ce qui a été fait**
> - Électricité : facture classée, 84 € à payer le 15.
> - Boîte de réception : 41 publicités archivées.

Voyez [tout ce que Jeanne sait faire](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/explications/ce-que-jeanne-sait-faire.md), et [pourquoi elle existe](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/explications/pourquoi-jeanne.md).

> **État : à peine éprouvé.** Jeanne est expérimentale. Elle n'agit pour de bon que depuis le 1er janvier 2027, chez une seule personne.
>
> **Version décrite : la 0.18.0.** Vérifiez qu'elle est bien la [dernière version publiée](https://github.com/trivoallan/mademoisellejeanne/releases/latest). <!-- x-release-please-version -->
> Sinon, mettez le plugin à jour.

## Les risques à connaître

- Jeanne lit vos courriels, votre agenda et vos papiers. Ce qu'elle lit passe par les serveurs d'Anthropic, ou par ceux de Google dans Antigravity.
- Ce qu'elle retient reste dans votre Google Drive. Son auteur ne reçoit rien.
- Elle commence par observer, et vous seul décidez de la laisser agir.
- Elle a pour règle de ne rien envoyer, partager ni supprimer. Claude vous demande aussi votre accord avant chaque action, sauf en mode Auto : restez en dehors de ce mode.
- Elle se trompe parfois. C'est un logiciel expérimental, sans garantie.

Lisez [les risques en deux minutes](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/explications/avant-d-installer.md), puis [ce qu'elle lit, change et garde](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/donnees.md).

## Installation

Il vous faut un compte Claude et un compte Google. Claude demande d'avoir 18 ans.

1. Branchez Gmail dans [les connecteurs de Claude](https://claude.ai/customize/connectors). Google Agenda, Drive, Docs et Sheets peuvent attendre.
2. Dans *Personnaliser > Plugins*, ajoutez une marketplace avec l'adresse `https://github.com/trivoallan/mademoisellejeanne`, puis choisissez le plugin.
3. Dans une conversation neuve, écrivez « Bonjour Jeanne ».

Le guide [« Jeanne s'installe »](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/installer-jeanne.md) détaille ces étapes, l'ajout dans Claude Code et les mises à jour.

Jeanne s'installe aussi [dans Antigravity](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/installer-dans-antigravity.md), l'outil de Google qui fait travailler Gemini. Elle y est moins éprouvée, et seul le Mac a été essayé.

## Laisser Jeanne agir

Après l'installation, Jeanne observe : à chaque topo, elle dit ce qu'elle ferait, sans rien changer. Vous seul décidez de la laisser agir, quand ses comptes rendus vous conviennent. Suivez le guide [Laisser Jeanne agir](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/laisser-jeanne-agir.md).

## Documentation

Le [site de documentation](https://mademoiselle.incongru.org/) réunit les guides et la référence. Il décrit la dernière version publiée.

Jeanne s'inspire de la méthode GTD (*Getting Things Done*). Vous n'avez pas besoin de la connaître.

## Aide et contributions

Tout passe par GitHub, avec un compte gratuit. Tout est lu, sans délai promis.

- **Signaler un bug** : les [issues](https://github.com/trivoallan/mademoisellejeanne/issues). Elles sont publiques : n'y collez ni courriel, ni nom, ni document.
- **Signaler une faille** : [en privé](https://github.com/trivoallan/mademoisellejeanne/blob/main/SECURITY.md), jamais dans une issue.
- **Modifier le plugin** : [le guide du contributeur](https://github.com/trivoallan/mademoisellejeanne/blob/main/CONTRIBUTING.md).

Vous veniez d'une version qui rangeait tout dans un dépôt GitHub ? Suivez les [notes de la 0.5.0](https://github.com/trivoallan/mademoisellejeanne/releases/tag/v0.5.0).

## Licence

[AGPL-3.0-or-later](LICENSE)
