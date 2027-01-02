**Un garde-fou, là où Claude le fait tourner**

Un programme du plugin juge maintenant les appels de Jeanne à vos connecteurs. Il refuse d'envoyer, de partager, d'inviter et de supprimer, même si vous le demandez. Tant que Jeanne observe, il refuse presque tout changement.

- **Il ne tourne pas partout.** Il a servi dans l'app de Claude sur Mac, avec un forfait Max. [La page du garde-fou](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/modes-et-garde-fou.md#garde-fou) dit où il a été essayé, et ce qu'il ne voit pas.
- **Là où il tourne**, Jeanne ne vous demande plus de bloquer d'outils, et un topo programmé peut agir.
- **Ailleurs, rien ne change** : bloquez toujours [les outils dangereux](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/modes-et-garde-fou.md#outils-à-bloquer) avant de la laisser agir.

**Demandez où vous en êtes avec quelqu'un**

Dites « où en est-on avec le syndic ? ». Jeanne réunit [toutes vos affaires en cours avec lui](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/suivre-une-affaire.md#demander-où-vous-en-êtes-avec-quelquun), et commence par celle qui vous attend. Elle retient qui est qui dans une nouvelle feuille, [« Personnes »](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/classeur.md#personnes).

**Demandez « et maintenant ? »**

Jeanne regarde votre prochain rendez-vous, puis propose [une seule action](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/guides/gerer-ses-actions.md#savoir-quoi-faire-maintenant) qui tient dans ce temps.

**Des messages plus simples à suivre**

- **Un geste demandé vient avec son lien**, par exemple vers la case à corriger.
- **Jeanne relit le mode** quand vous lui dites « réessaye ». Elle ne répond plus de mémoire.

**Ce que vous devez faire**

1. Mettre le plugin à jour, et n'en garder qu'une copie.
2. Ouvrir une conversation neuve.
3. Si vous avez programmé un topo, écrire `observer` à la ligne `mode` du classeur avant le prochain. Remettez `agir` après un topo demandé par vous et réussi.

Votre classeur se complète seul. Au prochain topo où elle agit, Jeanne ajoute la feuille « Personnes » et note avec qui se fait chaque action. Elle vous le dit dans le topo.

**Ce qui a été essayé, et ce qui ne l'a pas été**

- **Le garde-fou** a laissé passer un vrai topo et refusé un vrai envoi, sur un Mac. Le web, le téléphone, les comptes gratuits et les topos programmés n'ont pas été essayés.
- **Tout le reste** n'a encore servi dans aucune vraie conversation : les personnes, « et maintenant ? », les liens et la relecture du mode.
