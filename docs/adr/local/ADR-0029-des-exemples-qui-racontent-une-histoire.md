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
  - "Before you write an example in the README or `docs/`, read those of its group of pages, listed in this ADR. Continue their story, and contradict none of its facts."
  - "Draw the next turn of a story from its text in `stories.sources`: a situation or an object, never a sentence."
  - "Let the reader guess the story: never explain it. Write nothing sexual, no child and no body, above all for the antique dealer. The strangeness comes from the papers, mails and appointments Jeanne cites. Jeanne stays sober, and does not remark on it."
  - "Keep each example clear to someone who misses the story. Never name a source or a character in the page, and never quote one."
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

| Pages | Histoire | Source |
|---|---|---|
| README, « Installer Jeanne » | un cambrioleur courtois | `cambrioleur` : les deux premiers Arsène Lupin, de Maurice Leblanc |
| « Ce que Jeanne sait faire », guides du Grand Tri | un antiquaire qui sort la nuit | `antiquaire` : *Le Nécrophile*, de Gabrielle Wittkop |
| « Jeanne en situation » | un employé qui ne quitte plus sa chambre | `chambre` : *La Métamorphose*, de Franz Kafka |
| Tutoriel | trois frères et leurs maisons | `freres` : *Les Trois Petits Cochons* |
| Guides du quotidien | un locataire pris pour la précédente | `locataire` : *Le Locataire chimérique*, de Roland Topor |
| Autres guides, rituels, méthode de Jeanne | une porte fermée de l'intérieur | `porte` : *Double assassinat dans la rue Morgue*, d'Edgar Allan Poe |

Les liens sont dans le trait `stories.sources`. Ils mènent au texte, sauf pour Topor et Wittkop, encore protégés : le lien résume le roman. Le Kafka est en anglais.

Une histoire peut en croiser une autre, le temps d'une réplique.

- **Le lecteur devine.** Rien n'explique l'histoire. Ni sexualité, ni enfant, ni corps, surtout chez l'antiquaire.
- **Jeanne reste sobre.** L'étrange vient des papiers, des courriels et des rendez-vous qu'elle cite.
- **L'exemple se suffit.** Il montre la fonction à qui ne voit pas l'histoire.
- **La page ne dit pas sa source** : ni titre, ni citation, ni nom de personnage.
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
