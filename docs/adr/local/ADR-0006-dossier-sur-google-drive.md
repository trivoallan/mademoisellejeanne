---
adr: ADR-0006
slug: dossier-sur-google-drive
title: Tout le dossier sur Google Drive
status: accepted
date: 2027-01-01
authors: [Tristan Rivoallan]
supersedes: [ADR-0004]
instructions:
  - "Keep everything the user owns in their Google Drive, and never require a GitHub account. The documents go in one folder, which the user may share. The settings, the index, the wanted list, the passes and the closures go in one spreadsheet, and the journal, the local rules and the dry-run reports in Google Docs, all in a private folder."
  - "Describe each setting once, in `scripts/settings.py`. The checks take rows already read, because a script cannot call a connector."
---

# Tout le dossier sur Google Drive

## Status

Accepted

## Context

Depuis l'[ADR-0004](ADR-0004-pieces-sur-google-drive.md), les pièces vivent sur Google Drive. Le journal, l'index, les réglages et les règles étaient restés dans un dépôt GitHub privé. Il fallait donc un compte GitHub pour installer l'assistant, ce qui écarte la plupart des gens.

L'ADR-0004 gardait git pour deux raisons : le connecteur Drive ne remplace pas le contenu d'un fichier, et git signale une copie périmée. Un essai du 1er janvier 2027 lève les deux. Les connecteurs Google Docs et Google Sheets modifient un fichier en place. Google Docs refuse une écriture faite sur une version périmée.

## Decision

Tout vit dans le Google Drive de l'utilisateur. Le dépôt GitHub disparaît, sans rester en option.

- **Le dossier des pièces** reste comme avant. Une personne nommée peut y avoir accès, et un lien public arrête les dépôts.
- **Le dossier privé** contient un classeur, le journal, les règles locales et les comptes rendus à blanc. Seul l'utilisateur l'ouvre, sinon le passage s'arrête.
- **Le garde-fou** s'active quand un skill du plugin se charge. Il reste à blanc jusqu'à ce que l'ouverture ait accepté les réglages.
- **Un réglage faux** arrête l'ouverture, avec la liste complète des erreurs. Un réglage inconnu est seulement signalé.
- **Un dépôt existant** se déménage par l'installation. Il n'est ni modifié ni supprimé.

## Consequences

### Positive

- Un compte Google, un compte Trello et Claude suffisent.
- L'utilisateur lit et corrige son dossier depuis son téléphone.
- Le mode `live` ne s'active que de la main de l'utilisateur, dans le classeur.

### Negative

- Google Docs et Google Sheets s'ajoutent aux connecteurs obligatoires.
- L'assistant recopie ce qu'il a lu pour le donner au script d'ouverture. Une copie fausse se voit si elle casse un réglage, pas toujours autrement.
- L'historique des versions de Google est moins précis que celui de git.
- Une règle locale s'écrit après un accord dans la conversation, sans PR à relire.

### Neutral

- Le plugin se développe et se publie toujours sur GitHub.
- Les pièces restées dans un ancien dépôt n'en bougent pas.

## Alternatives Considered

### Garder GitHub en option

Chaque règle de rangement se serait écrite et testée deux fois.

### Un dossier sur l'ordinateur

Les fichiers n'auraient guère changé. Mais un passage programmé aurait exigé un ordinateur allumé.

### Des fichiers texte dans Drive

Chaque changement aurait créé un nouveau fichier, et il aurait fallu reconnaître le dernier.

## References

- Les fiches `google-drive.md`, `google-docs.md` et `google-sheets.md` de `skills/records/references/` disent ce que font les connecteurs.
