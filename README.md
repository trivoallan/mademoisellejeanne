# Mademoiselle Jeanne

Une assistante personnelle, dans Claude. Elle trie vos mails, suit vos affaires en cours et range vos papiers. Puis elle vous dit ce qui attend une réponse.

Voici ce que vous recevez à chaque passage (exemple inventé) :

> **Ce qui attend une réponse**
> - Maison : le syndic attend votre vote avant vendredi.
> - École : l'école réclame une attestation d'assurance. L'avez-vous ?
>
> **Ce qui a été fait**
> 41 mails archivés, 6 actions notées, 3 pièces rangées.

> **État : à peine éprouvé.** Jeanne est expérimentale. Le mode `live`, où elle agit pour de bon, n'a servi que le 1er janvier 2027, chez une seule personne. Gardez-la en `dry-run`, son mode de départ, pour l'instant.
>
> **Version décrite : la 0.11.0.** Vérifiez qu'elle est bien la [dernière version publiée](https://github.com/trivoallan/mademoisellejeanne/releases/latest).
> Sinon, mettez le plugin à jour.

## Avant d'installer

- Jeanne lit vos mails, votre agenda et vos pièces. Ce qu'elle lit passe par les serveurs d'Anthropic, ou par ceux de Google si vous choisissez Antigravity.
- Ce qu'elle retient reste dans votre Google Drive. Son auteur ne reçoit rien.
- Elle commence à blanc, et vous seul la faites passer en `live`.
- Elle a pour règle de ne rien envoyer, partager ni supprimer. Bloquez ces outils dans Claude : sinon, rien d'autre que cette règle ne la retient.
- Elle se trompe parfois. C'est un logiciel expérimental, sans garantie.

Lisez [les risques en deux minutes](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/explications/avant-d-installer.md), puis [ce qu'elle lit, change et garde](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/donnees.md).

## Installation

Il vous faut un compte Claude et un compte Google. Claude demande d'avoir 18 ans.

1. Branchez Gmail, Google Agenda, Google Drive, Google Docs et Google Sheets dans [les connecteurs de Claude](https://claude.ai/customize/connectors).
2. Dans la même page, bloquez [les outils qui envoient, partagent ou suppriment](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/modes-et-garde-fou.md#outils-à-bloquer).
3. Dans *Personnaliser > Plugins*, ajoutez une marketplace avec l'adresse `https://github.com/trivoallan/mademoisellejeanne`, puis choisissez le plugin.
4. Dans une conversation neuve, demandez « installe mademoisellejeanne ».

Le guide [Installer Jeanne](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/installer-jeanne.md) détaille ces étapes, l'ajout dans Claude Code et les mises à jour.

Jeanne s'installe aussi [dans Antigravity](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/installer-dans-antigravity.md), l'outil de Google qui fait travailler Gemini. C'est à l'essai, et sur Mac seulement.

## Laisser Jeanne agir

Après l'installation, chaque passage est à blanc : Jeanne dit ce qu'elle ferait. Vous seul la faites passer en `live`, quand ses comptes rendus vous conviennent. Suivez le guide [Laisser Jeanne agir](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/laisser-jeanne-agir.md).

## Documentation

Le [site de documentation](https://trivoallan.github.io/mademoisellejeanne/) réunit les guides, la référence et le glossaire, avec un menu et une recherche. Il décrit la dernière version publiée.

Jeanne s'inspire de la méthode GTD (*Getting Things Done*). Vous n'avez pas besoin de la connaître.

## Aide et contributions

Tout passe par GitHub, avec un compte gratuit. Tout est lu, sans délai promis.

- **Signaler un bug** : les [issues](https://github.com/trivoallan/mademoisellejeanne/issues). Elles sont publiques : n'y collez ni mail, ni nom, ni document.
- **Signaler une faille** : [en privé](https://github.com/trivoallan/mademoisellejeanne/blob/main/SECURITY.md), jamais dans une issue.
- **Modifier le plugin** : [le guide du contributeur](https://github.com/trivoallan/mademoisellejeanne/blob/main/CONTRIBUTING.md).

Vous veniez d'une version qui rangeait tout dans un dépôt GitHub ? Suivez les [notes de la 0.5.0](https://github.com/trivoallan/mademoisellejeanne/releases/tag/v0.5.0).

## Licence

[AGPL-3.0-or-later](LICENSE)
