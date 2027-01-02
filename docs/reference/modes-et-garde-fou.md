# Modes et outils à bloquer

Le mode se règle à la ligne `mode` du classeur. Il dit à Jeanne ce qu'elle peut changer. Les outils se bloquent dans Claude, et c'est le seul vrai verrou.

## Modes

| Mode | Ce que Jeanne peut changer |
| --- | --- |
| `setup` | Créer ce que demande l'installation, et rien d'autre. Ce mode prend fin avec elle |
| `observer` | Écrire des comptes rendus dans le dossier privé, et les thèmes dans le classeur |
| `agir` | Faire les changements que décrivent les skills |

Seul l'utilisateur écrit `agir`. Le mode est relu à chaque ouverture. Ces limites sont des consignes : aucun programme ne les impose.

`dry-run` et `live` sont les anciens noms d'`observer` et d'`agir`. Ils marchent toujours, et servent aux classeurs qui ne sont pas en français.

## Outils à bloquer

Rien n'est à bloquer pour installer Jeanne, désencombrer votre boîte ou faire un topo d'observation. Claude demande [votre accord avant chaque action](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors), sauf en mode Auto ou pour un outil réglé sur « Toujours autoriser ».

Le blocage est conseillé avant de laisser Jeanne agir, et nécessaire pour qu'un topo programmé agisse. Ouvrez [les connecteurs de Claude](https://claude.ai/customize/connectors), choisissez un connecteur, puis bloquez ces outils dans ses permissions. Claude peut les afficher sous un nom plus clair.

| Connecteur | Envoi et partage | Suppression |
| --- | --- | --- |
| Gmail | `send_message`, `reply`, `forward` | `trash_message`, `trash_thread`, `mark_message_spam`, `mark_thread_spam`, `delete_draft`, `delete_label` |
| Google Agenda | `respond_to_event` | `delete_event` |
| Google Drive | `share_file`, `request_access` | `trash_file` |
| Google Sheets | – | `batch_clear_values` |

Faites de même pour chaque autre compte Google branché. Le blocage vaut aussi pour vos autres conversations avec Claude.

> [!NOTE]
> Ce blocage n'a pas encore été essayé, sur aucun forfait.

### Dans Antigravity

Ici, les règles se posent dès l'installation. Ouvrez Paramètres > Autorisations > Commandes de terminal. Ajoutez ces cinq règles une par une, chacune sur « refuser ». Elles ont été essayées le 1er janvier 2027.

```text
regex:gmail mutate (send|send-draft|send-with-attachment|reply|forward|react|trash|delete-draft|delete-label|batch-modify|thread-modify|filter-apply)
regex:gcalendar mutate (delete|rsvp)
regex:gdrive mutate (share|remove-permission|trash|empty-trash|batch)
regex:gdocs mutate (share|delete-doc)
regex:gsheets mutate (share|delete|clear)
```

Elles valent pour toutes vos conversations Antigravity. Jeanne n'y a encore fait aucun topo complet.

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

## Voir aussi

- [Avant d'installer](../explications/avant-d-installer.md)
- [Ce que Jeanne lit, change et garde](donnees.md)
- [Signaler une faille](../../SECURITY.md)
- [Accueil](../../README.md)
