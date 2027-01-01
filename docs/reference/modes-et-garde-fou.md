# Modes et garde-fou

Le mode se règle à la ligne `mode` du classeur. Le garde-fou est un hook du plugin : il juge chaque appel de connecteur avant qu'il parte.

## Modes

| Mode | Ce que Jeanne peut changer |
| --- | --- |
| `setup` | Créer ce que demande l'installation, et rien d'autre. Ce mode prend fin avec elle |
| `dry-run` | Écrire des comptes rendus dans le dossier privé, et les thèmes dans le classeur |
| `live` | Faire les changements que décrivent les skills |

Seul l'utilisateur écrit `live`. Le mode est relu à chaque ouverture. Tant qu'aucun passage n'est ouvert, rien ne change.

## Ce qui est refusé dans tous les modes

- Envoyer ou transférer un mail, et répondre à une invitation.
- Inviter quelqu'un à un rendez-vous.
- Partager un fichier, ou changer qui peut le lire.
- Supprimer un mail, un fichier, un label ou un rendez-vous.
- Modifier YNAB.
- Écrire dans la colonne « Notes » de la feuille des actions.
- Écrire dans Trello quand les actions sont dans le classeur.
- Employer un outil de connecteur inconnu, même en lecture.

Une règle locale ne lève aucun de ces refus.

## Quand il s'active

Il s'active dès qu'un skill du plugin se charge, et reste actif pour la session. Les autres conversations ne changent pas. Il a besoin de `python3`.

| Où | État |
| --- | --- |
| Cowork, Claude Code | Il se charge |
| Chat classique de Claude | Il ne se charge pas : l'installation et le passage s'arrêtent |
| Conversation reprise après une longue pause | Il revient au chargement d'un skill, à blanc |

## Services connus

- Gmail, Google Agenda, Google Drive, Google Docs et Google Sheets.
- Trello et YNAB.

Il reconnaît un autre compte Google au nom que Claude donne à ses outils. Si Claude change cette façon de nommer, il faudra l'adapter.

## Ce qu'il ne voit pas

- Les commandes shell.
- Les actions menées dans un navigateur, sans connecteur.
- Le partage d'un board ou d'un dossier. L'ouverture vérifie celui du dossier privé.
- Les erreurs de jugement, comme un mail mal classé.

## Voir aussi

- [Avant d'installer](../explications/avant-d-installer.md)
- [Ce que Jeanne lit, change et garde](donnees.md)
- [Signaler une faille](../../SECURITY.md)
- [Sommaire](../../README.md)
