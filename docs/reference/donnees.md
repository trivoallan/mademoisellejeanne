# Ce que Jeanne lit, change et garde

Tout ce que Jeanne lit passe par les serveurs d'Anthropic avec Claude, ou par ceux de Google avec Antigravity.

## Ce qu'elle lit quand vous lui dites bonjour

Elle cherche d'abord son classeur dans votre Drive, par son titre, pour savoir si vous vous connaissez. Si elle ne le trouve pas, elle lit les noms de vos labels Gmail, sans lire aucun courriel. Un label de Grand Tri lui dit que vous vous connaissez déjà.

Si c'est la première fois, elle demande votre accord. Elle regarde alors l'expéditeur, l'objet et les premiers mots des courriels de votre boîte, et vos rendez-vous des sept prochains jours. Elle n'ouvre aucun courriel.

## Ce qu'elle lit pendant l'installation

Elle lit la liste de vos agendas, les noms des dossiers à la racine de votre Drive, et ceux de vos labels Gmail. Elle n'ouvre aucun courriel.

## Ce qu'elle lit à chaque topo

| Service | Lecture |
| --- | --- |
| Gmail | Les courriels reçus et envoyés, depuis les 30 jours avant l'installation |
| Google Agenda | L'agenda choisi à l'installation |
| Google Drive | Le dossier privé et le dossier des papiers |
| Trello, en option | Les boards inscrits dans les réglages, et la boîte de réception |
| YNAB, en option | Les plans nommés dans les réglages |

Elle lit aussi les autres comptes Google réglés sur `read` ou `sort`. Dans le Drive de chaque compte branché, même réglé sur `ignore`, elle cherche ses propres classeurs par leur titre.

Si vous lui nommez une affaire ou une personne, elle cherche dans 12 mois de courriels.

## Ce qu'elle regarde une seule fois

Au premier topo, pour trouver vos thèmes, elle voit sans rien ouvrir :

- les expéditeurs, les objets et les extraits de 12 mois de courriels ;
- les titres de 12 mois de rendez-vous ;
- les noms des dossiers et des fichiers de tout votre Drive.

Elle ouvre aussi quelques courriels envoyés ces 12 derniers mois, pour trouver une affaire restée sans réponse. Vous pouvez refuser ces deux recherches.

## Pendant un Grand Tri

Elle lit l'expéditeur, l'objet, la date et les premiers mots de courriels de votre boîte de réception, sans les ouvrir. Elle cherche aussi dans vos envois si vous avez déjà écrit à l'expéditeur. Elle crée deux labels, et en pose un sur les expéditeurs que vous gardez. Dans Claude, c'est vous qui archivez. Dans Antigravity, elle archive les paquets que vous nommez.

Pour une très grosse boîte, [une feuille à préparer](../guides/vider-une-tres-grosse-boite.md) compte, archive et met à la corbeille à votre demande. Elle garde les adresses des expéditeurs et quelques objets, dans votre compte Google. Jeanne lit cette feuille et y écrit ses conseils.

## Ce qu'elle change

| Moment | Changements |
| --- | --- |
| Installation | Elle crée le dossier privé, le classeur, le journal et le dossier des papiers, sauf si vous donnez le vôtre. Avec Trello, elle crée un board privé |
| Quand elle observe | Elle écrit des comptes rendus et vos réponses dans le dossier privé, et les thèmes dans le classeur |
| Quand elle agit | Elle crée ses labels dans Gmail, étiquette et archive des courriels, écrit des brouillons, crée des rendez-vous, classe des papiers, et met à jour les actions, les personnes et le journal. Elle remplit les cases de budget que vous avez inscrites. Elle peut retirer l'étoile jaune d'une lettre d'information, d'une notification ou d'un reçu |

Un courriel archivé reste dans « Tous les messages ». Si elle reformule une action, seul le topo garde vos mots d'origine.

## Ce qui est gardé

| Où | Quoi | Combien de temps |
| --- | --- | --- |
| Dossier privé | Réglages, actions, personnes et leurs coordonnées, index, journal, règles locales, comptes rendus. Avec YNAB, une copie datée de vos opérations et catégories, chaque fois que vous dites « c'est saisi » | Jusqu'à ce que vous le supprimiez |
| Dossier des papiers | Vos documents | Jusqu'à ce que vous le supprimiez |
| Anthropic | Vos conversations, avec ce que Claude y a lu | [30 jours après leur suppression](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data), sauf exceptions |
| Auteur de Jeanne | Rien | – |

Si vous autorisez l'entraînement des modèles, Anthropic peut garder une copie sans votre identité jusqu'à cinq ans. Anthropic [n'entraîne pas ses modèles](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors) sur vos courriels, votre Drive et votre agenda. L'autorisation fait exception pour les réponses qui les citent, comme un topo.

Ces règles d'Anthropic ont été relues le 1er janvier 2027.
