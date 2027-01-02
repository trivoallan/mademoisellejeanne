---
adr: ADR-0029
slug: des-exemples-qui-racontent-une-histoire
title: Des exemples qui racontent une histoire
summary: >-
  Les exemples d'un même groupe de pages laissent deviner une même histoire
  étrange. Elle vient des papiers et des courriels, jamais de Jeanne. Les pages
  sur les risques restent sobres.
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes: []
traits:
  stories:
    examples: strange
    told_by: papers
    risk_pages: plain
instructions:
  - "Before you write an example in the README or `docs/`, read those of its group of pages, listed in this ADR. Continue their story, and contradict none of its facts."
  - "Let the reader guess the story: never explain it, and add nothing crude. The strangeness comes from the papers, mails and appointments Jeanne cites. Jeanne stays sober, and does not remark on it."
  - "Keep each example clear to someone who misses the story. Never give a source, a quote or the name of a character."
  - "Keep the examples plain in `docs/explications/avant-d-installer.md` and `docs/reference/`."
---

# Des exemples qui racontent une histoire

## Status

Accepted

## Context

Les premiers exemples parlaient du devis d'un plombier. Ils étaient justes, et s'oubliaient aussitôt. Depuis la pull request 200, ils racontent des histoires étranges entre les lignes.

Aucune règle du dépôt ne le disait. Un nouvel exemple pouvait casser une histoire sans que personne le voie.

## Decision

Chaque groupe de pages suit son histoire :

| Pages | Histoire |
|---|---|
| README, « Installer Jeanne » | un cambrioleur courtois |
| « Ce que Jeanne sait faire », guides du Grand Tri | un antiquaire qui sort la nuit |
| « Jeanne en situation » | un employé qui ne quitte plus sa chambre |
| Tutoriel | trois frères et leurs maisons |
| Guides du quotidien | un locataire pris pour la précédente |
| Autres guides, rituels, méthode de Jeanne | une porte fermée de l'intérieur |

Une histoire peut en croiser une autre, le temps d'une réplique.

- **Le lecteur devine.** Rien n'explique l'histoire, et rien n'est cru.
- **Jeanne reste sobre.** L'étrange vient des papiers, des courriels et des rendez-vous qu'elle cite.
- **L'exemple se suffit.** Il montre la fonction à qui ne voit pas l'histoire.
- **Aucune source** : ni titre, ni citation, ni nom de personnage.
- **Les risques restent sobres**, dans « Avant d'installer » et dans la référence.

## Consequences

### Positive

- Les exemples se retiennent, et donnent envie de lire la page suivante.
- Jeanne garde sa voix : discrète devant ce qu'elle lit.

### Negative

- Un exemple demande plus de travail, et la lecture de ceux qui l'entourent.
- Un lecteur peut trouver une histoire déplaisante.
- Aucun contrôle ne le vérifie : cela se juge à la lecture.

### Neutral

- Les skills, en anglais, gardent leurs exemples simples.

## Alternatives Considered

### Des exemples ordinaires

Ils se comprennent sans effort, mais toutes les pages se ressemblent.

### Une seule histoire pour tout le site

Elle obligerait à lire les pages dans l'ordre.

## References

- [Pull request 200](https://github.com/trivoallan/mademoisellejeanne/pull/200)
- [ADR-0028, un exemple de dialogue obligatoire](ADR-0028-un-exemple-de-dialogue-obligatoire.md)
