---
adr: ADR-0031
slug: des-histoires-qui-se-tiennent
title: Des histoires qui se tiennent
summary: >-
  Les exemples d'un groupe de pages laissent deviner une même histoire étrange.
  Ses faits concordent partout : une personne, un montant ou une date ne change
  pas d'une page à l'autre.
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes: [local/ADR-0029]
traits:
  stories:
    examples: strange
    facts: consistent
    told_by: papers
    risk_pages: plain
    pages:
      cambrioleur: [README.md, docs/guides/installer-jeanne.md]
      antiquaire:
        - docs/explications/fonctions-*.md
        - docs/guides/vider-sa-boite.md
        - docs/guides/vider-une-tres-grosse-boite.md
      chambre: [docs/explications/jeanne-en-situation.md]
      freres: [docs/tutoriel/]
      locataire:
        - docs/guides/classer-par-theme.md
        - docs/guides/faire-sa-revue.md
        - docs/guides/gerer-ses-actions.md
        - docs/guides/mois-et-budget.md
        - docs/guides/que-dire-a-jeanne.md
        - docs/guides/repondre-et-corriger.md
        - docs/guides/suivre-une-affaire.md
        - docs/guides/traiter-ses-courriels.md
      porte: others
    sources:
      antiquaire: https://en.wikipedia.org/wiki/The_Necrophiliac
      cambrioleur:
        - https://fr.wikisource.org/wiki/Ars%C3%A8ne_Lupin_gentleman-cambrioleur
        - https://fr.wikisource.org/wiki/Ars%C3%A8ne_Lupin_contre_Herlock_Sholm%C3%A8s
      chambre: https://www.gutenberg.org/ebooks/5200
      freres: https://en.wikisource.org/wiki/English_Fairy_Tales/The_Story_of_the_Three_Little_Pigs
      locataire: https://en.wikipedia.org/wiki/The_Tenant_(novel)
      porte: https://www.gutenberg.org/ebooks/20761
instructions:
  - "Before you write an example in the README or `docs/`, read those of its story, on the pages `stories.pages` lists. Continue the story."
  - "Keep the facts of a story consistent. Search the README and `docs/` for each person, object, amount, date and folder you name, diagrams included, and make them agree. When you change one, change it everywhere."
  - "Draw the next turn of a story from its text in `stories.sources`: a situation or an object, never a sentence."
  - "Let the reader guess the story: never explain it. Write nothing sexual, no child and no body, above all for the antique dealer. The strangeness comes from the reader's words, or from the papers, mails and appointments Jeanne cites. Jeanne stays sober, adds no fact of her own, and does not remark on it."
  - "Keep each example clear to someone who misses the story. Never name a source or a character in the page, and never quote one."
  - "Keep the examples plain in `docs/explications/avant-d-installer.md` and `docs/reference/`."
---

# Des histoires qui se tiennent

## Status

Accepted

## Context

L'[ADR-0029, des exemples qui racontent une histoire](ADR-0029-des-exemples-qui-racontent-une-histoire.md), donne une histoire à chaque groupe de pages. Sa relecture, le jour même, a trouvé des incohérences :

- le devis du serrurier était de 400 €, et sa facture de 90 € ;
- une facture était classée dans un dossier que l'antiquaire n'a pas ;
- Jeanne parlait d'une dent que personne n'avait mentionnée ;
- le tableau des pages suivait les groupes du menu, qui ont changé.

## Decision

**Les faits d'une histoire concordent partout.** Une personne, un objet, un montant, une date ou un dossier garde la même valeur sur toutes les pages, schémas compris.

**Jeanne n'ajoute aucun fait.** L'étrange vient des mots du lecteur, ou de ce qu'elle cite.

**Les pages se nomment par leur fichier**, dans le trait `stories.pages`. Une page absente de la liste suit l'histoire `porte`, sauf les pages sur les risques. Le menu peut changer sans toucher aux histoires.

Le reste de l'ADR-0029 est repris : les six histoires, leurs sources, et les règles de discrétion. Une histoire peut en croiser une autre, le temps d'une réplique.

## Consequences

### Positive

- Qui lit plusieurs pages peut recouper les indices.
- Un agent trouve l'histoire d'une page dans `AGENTS.md`.

### Negative

- Changer un montant oblige à relire les autres pages.
- Aucun contrôle ne le vérifie : cela se juge à la lecture.

### Neutral

- Les skills, en anglais, gardent leurs exemples simples.

## Alternatives Considered

### Garder l'ADR-0029

Elle demandait déjà de ne rien contredire, mais sans dire où chercher.

### Tenir une liste des faits de chaque histoire

Elle doublerait les pages, et finirait par les contredire.

## References

- [ADR-0030, un échange plutôt qu'un monologue](ADR-0030-un-echange-plutot-qu-un-monologue.md)
