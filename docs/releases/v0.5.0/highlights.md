L'assistant ne demande plus de compte GitHub. Le journal, l'index, les réglages et vos règles vivent dans votre Google Drive, dans un dossier que vous seul pouvez ouvrir. Vous les lisez et les corrigez depuis votre téléphone.

**Le passage mensuel**

Au premier passage d'un nouveau mois, l'assistant boucle le précédent. Il réclame les pièces attendues, signale les écarts de montant et liste les échéances à venir. Il s'appuie sur une liste de ce qui revient, comme un loyer ou un salaire, qu'il vous propose et que vous acceptez.

En option, il suit aussi votre budget :

- Il lit les plans YNAB que vous nommez dans les réglages, sans jamais les modifier.
- Il remplit un budget Google Sheets, seulement dans les cases que vous avez inscrites.

**Les thèmes**

Au premier passage, l'assistant vous propose les thèmes de votre vie, comme la maison ou l'école. Ceux que vous acceptez rangent les cartes, les pièces et le briefing. Pour les trouver, il regarde 12 mois de mails et d'agenda et les noms des fichiers de votre Drive, sans rien ouvrir. Il l'annonce avant, et attend votre accord.

**Votre dossier de documents**

Si vous gardez déjà vos documents dans un dossier Google Drive, l'assistant peut l'adopter tel quel. Donnez son lien pendant l'installation. Si l'assistant est déjà installé, glissez ce dossier dans celui des pièces. Il ne renomme et ne déplace rien.

**Ce qui change pour une installation existante**

- Un dossier tenu dans un dépôt GitHub doit déménager. L'assistant recopie tout et compare. Le dépôt n'est ni modifié ni supprimé.
- Les réglages se changent dans un classeur Google Sheets. S'ils sont faux, l'ouverture liste toutes les erreurs d'un coup.
- Pour passer en `live`, vous écrivez vous-même ce mot dans le classeur.
- Le garde-fou s'active dès qu'un skill du plugin se charge.

**Ce que vous devez faire**

1. Brancher les connecteurs Google Docs et Google Sheets sur Claude.
2. Importer le nouveau zip sur claude.ai.
3. Ouvrir une session sur votre dépôt et demander « déménage mon dossier vers Google Drive ».
4. Reprogrammer vos passages : ils n'ont plus besoin du dépôt.

La version reste expérimentale. Gardez le mode `dry-run` tant que vous n'avez pas lu quelques comptes rendus.
