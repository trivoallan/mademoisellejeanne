# Modes et garde-fou

Le mode se règle à la ligne `mode` du classeur. Il dit à Jeanne ce qu'elle peut changer. Là où Claude le fait tourner, un garde-fou refuse ce qui est interdit. Ailleurs, vous pouvez bloquer les outils vous-même.

## Modes

| Mode | Ce que Jeanne peut changer |
| --- | --- |
| `setup` | Créer ce que demande l'installation, et rien d'autre. Ce mode prend fin avec elle |
| `observer` | Écrire des comptes rendus et vos réponses dans le dossier privé, et les thèmes dans le classeur. Pendant un Grand Tri, poser ses deux labels |
| `agir` | Faire les changements que décrivent les skills |

Seul l'utilisateur écrit `agir`. Le mode est relu à chaque ouverture. Là où le garde-fou ne tourne pas, ces limites sont de simples consignes.

`dry-run` et `live` sont les anciens noms d'`observer` et d'`agir`. Ils marchent toujours, et servent aux classeurs qui ne sont pas en français.

## Garde-fou

C'est un programme du plugin. Il juge chaque appel de Jeanne à un connecteur avant qu'il parte. Il refuse toujours, même si vous le demandez :

- d'envoyer, de transférer ou de répondre : Jeanne prépare un brouillon ;
- d'inviter quelqu'un, ou de commenter une carte Trello ;
- de partager un fichier, ou de changer qui peut le lire ;
- de supprimer, de mettre à la corbeille ou en spam, et d'effacer dans vos fichiers ;
- de modifier YNAB ;
- d'écrire `agir` à votre place.

Tant que Jeanne observe, il refuse aussi tout autre changement. Restent permis l'installation, les comptes rendus, vos réponses, les thèmes et les labels du Grand Tri.

### Où il tourne

| Où | État |
| --- | --- |
| App de Claude sur Mac, forfait Max | Essayé le 2 janvier 2027, côté chat et côté Code |
| Compte gratuit, web, téléphone, topo programmé | Pas encore essayé |
| Antigravity | Il ne tourne pas |

Jeanne ne connaît pas votre forfait. À chaque topo, elle constate si le garde-fou tourne. Il a besoin de Python.

### Ce qu'il ne voit pas

- Les commandes du terminal et les actions dans un navigateur.
- Une erreur de jugement, comme un courriel mal classé.
- Vos notes dans la feuille des actions, et les comptes réglés sur `read`.

Il ne s'active que dans les conversations où Jeanne travaille.

## Outils à bloquer

Là où le garde-fou tourne, vous n'avez rien à bloquer. Ailleurs, le guide [Bloquer les outils dangereux](../guides/bloquer-les-outils.md) dit quand et comment le faire.

Dans Claude, ces outils se bloquent dans les permissions de chaque connecteur. Claude peut les afficher sous un nom plus clair.

| Connecteur | Envoi et partage | Suppression |
| --- | --- | --- |
| Gmail | `send_message`, `reply`, `forward` | `trash_message`, `trash_thread`, `mark_message_spam`, `mark_thread_spam`, `delete_draft`, `delete_label` |
| Google Agenda | `respond_to_event` | `delete_event` |
| Google Drive | `share_file`, `request_access` | `trash_file` |
| Google Sheets | – | `batch_clear_values` |

Chaque compte Google branché a ses propres connecteurs. Le blocage vaut aussi pour vos autres conversations avec Claude.

Ce blocage n'a pas encore été essayé, sur aucun forfait.

### Dans Antigravity

Cinq règles refusent les commandes dangereuses. Elles ont été essayées le 1er janvier 2027.

```text
regex:gmail mutate (send|send-draft|send-with-attachment|reply|forward|react|trash|delete-draft|delete-label|batch-modify|thread-modify|filter-apply)
regex:gcalendar mutate (delete|rsvp)
regex:gdrive mutate (share|remove-permission|trash|empty-trash|batch)
regex:gdocs mutate (share|delete-doc)
regex:gsheets mutate (share|delete|clear)
```

Elles valent pour toutes vos conversations Antigravity. Un topo d'observation y a abouti. Jeanne n'y a encore jamais agi. Seul [le Mac](../guides/installer-dans-antigravity.md) a été essayé.

## Si un outil reste ouvert quand Jeanne agit

| Topo | Ce que fait Jeanne |
| --- | --- |
| Demandé par vous | Elle le signale dès les premières lignes, et continue |
| Programmé | Elle lit et le signale, mais ne change rien ce jour-là |

## Ce que le blocage n'empêche pas

Il ferme un outil entier, sans regarder ce qu'on en fait. Seules les consignes interdisent encore à Jeanne :

- d'inviter quelqu'un en créant un rendez-vous ;
- de vider une case ou de supprimer une feuille du classeur ;
- d'écrire dans la colonne « Notes » des actions ;
- de modifier un compte réglé sur `read`, ou YNAB ;
- de mettre un courriel à la corbeille au moyen de son label ;
- de mal classer un courriel.

Une règle locale ne lève aucun interdit.
