---
adr: ADR-0007
slug: adopter-un-dossier-existant
title: Adopter un dossier de documents existant
status: accepted
date: 2027-01-01
authors: [Tristan Rivoallan]
instructions:
  - "Let the user adopt one Drive folder they own as the documents' folder. Never rename, move or delete what it already holds without their agreement. List many files at once by name only, and open one when a subject needs it."
---

# Adopter un dossier de documents existant

## Status

Accepted

## Context

L'installation créait toujours un dossier des pièces neuf, et refusait de toucher à un dossier de l'utilisateur. Or beaucoup de gens ont sans doute déjà un dossier Google Drive rempli de documents. Ils auraient eu deux rangements.

Le connecteur Drive pèse sur le choix. Sur trois dossiers créés par l'utilisateur, il annonce qu'on peut y ajouter un fichier, mais ni les renommer ni les déplacer.

## Decision

L'utilisateur peut donner le lien de son dossier pendant l'installation. L'assistant l'adopte tel quel, comme dossier des pièces.

- **Un seul dossier**, qui appartient à l'utilisateur. Un dossier reçu en partage est refusé, comme la racine de Drive. Si l'utilisateur fait trier un deuxième compte Google, ce compte peut aussi avoir le sien.
- **L'existant ne bouge pas.** Les nouvelles pièces vont dans les sous-dossiers de l'utilisateur.
- **Au-delà de 20 fichiers inconnus**, l'index les liste par leur nom, avec l'état « non lu ». L'assistant en ouvre un quand un sujet le demande.
- **Un vieux fichier ouvert par lien public** est signalé, sans arrêter les dépôts. Seul un dossier ou un sous-dossier public les arrête. Ce point précise l'[ADR-0006, dossier sur Google Drive](ADR-0006-dossier-sur-google-drive.md).
- **Après l'installation**, l'utilisateur glisse son ancien dossier dans celui des pièces.

## Consequences

### Positive

- L'utilisateur garde un seul rangement, le sien, avec ses liens et ses partages.
- Le premier passage reste faisable avec des centaines de fichiers.

### Negative

- L'index contient des lignes dont personne n'a vérifié le contenu. L'assistant doit ouvrir la pièce avant de s'y fier.
- L'assistant peut ouvrir tout le dossier. L'utilisateur en sort lui-même ce qu'il veut garder pour lui.

### Neutral

- Deux classements peuvent se côtoyer, selon que l'utilisateur ou l'assistant a créé le sous-dossier.

## Alternatives Considered

### Consulter l'ancien dossier sans y ranger

Les pièces auraient vécu à deux endroits.

### Recopier dans un dossier neuf

Chaque pièce aurait existé en double, et l'ancien dossier serait devenu périmé.

### Une liste de sous-dossiers interdits

Le mainteneur a préféré une règle simple : tout le dossier, ou rien.

## References

- Le skill `records` dit comment l'index se remplit, et `setup` comment un dossier s'adopte.
