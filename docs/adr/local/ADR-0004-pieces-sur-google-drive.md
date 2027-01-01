---
adr: ADR-0004
slug: pieces-sur-google-drive
title: Pièces sur Google Drive
status: accepted
date: 2027-01-01
authors: [Tristan Rivoallan]
supersedes: []
instructions:
  - "Keep the user's documents (PDFs, scans, photos) in their Google Drive folder only, never in their repository. The journal, the index, the list of wanted documents, the settings and the local rules stay in the repository."
---

# Pièces sur Google Drive

## Status

Accepted

## Context

Le dossier de l'utilisateur vivait en entier dans son dépôt GitHub privé, pièces comprises. Consulter une pièce ou en ajouter une à la main y est malcommode, surtout au téléphone.

Le connecteur Google Drive dépose, lit, renomme et déplace un fichier. Il ne remplace pas le contenu d'un fichier déjà déposé. Il peut aussi refuser de modifier un fichier qu'il n'a pas créé.

## Decision

Les pièces vivent dans un dossier Google Drive neuf, créé à l'installation. C'est leur seul rangement. L'index reste dans le dépôt, avec un lien vers chaque pièce.

- **Une pièce ajoutée à la main** est inscrite dans l'index là où elle est.
- **Une pièce disparue** donne lieu à une seule question.
- **Un lien public** arrête les dépôts. Une personne nommée est signalée.
- **Une panne de Drive** n'arrête pas le passage. Les mails dont la pièce n'est pas rangée restent en boîte de réception.

## Consequences

### Positive

- L'utilisateur consulte et ajoute ses pièces sans passer par GitHub.
- Une pièce supprimée ne reste pas dans un historique git.

### Negative

- Google Drive devient un quatrième connecteur obligatoire.
- L'index et les pièces ne changent plus dans un même commit. Chaque passage doit les comparer.
- Une installation antérieure doit ajouter son dossier Drive avant le passage suivant.

### Neutral

- Les pièces déjà dans un dépôt y restent. Les déménager est une décision à part.

## Alternatives Considered

### Laisser le choix entre GitHub et Drive

Chaque règle de rangement se serait écrite et testée deux fois, pour un plugin encore jamais éprouvé.

### Mettre tout le dossier sur Drive

Le journal et l'index changent à chaque passage, ce que le connecteur ne sait pas faire. L'ouverture s'appuie aussi sur git pour refuser un dossier périmé.

## References

- La fiche `skills/records/references/google-drive.md` dit ce que fait le connecteur.
