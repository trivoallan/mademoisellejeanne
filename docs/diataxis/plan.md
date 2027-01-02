# Redite dans « Au quotidien » Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use diataxis:subagent-driven-development (recommended) or diataxis:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

---

Ce plan porte sur les dix pages du groupe « Au quotidien ». Les autres pages n'y figurent que si elles répètent la même chose. Textes lus sur `main`, au commit `1a5ec6a`.

**Le constat** : oui, il y a de la redite, mais aucune page n'est en trop. Sept passages se répètent d'une page à l'autre, ou dans la même page. Deux autres sont rangés dans la mauvaise page.

## Project Summary

Mademoiselle Jeanne est une assistante personnelle dans Claude, livrée comme un plugin. Elle lit les courriels, l'agenda, les actions et les papiers, puis dit où en sont les affaires. Ses lecteurs ne sont pas développeurs.

- **Entrées** : « Bonjour Jeanne », « fais-moi un topo », une question, une tâche programmée.
- **Notions** : topo, affaire, action, revue, bouclage, observer ou agir, règle locale.
- **Extension** : règles locales, réglages du classeur, Trello et YNAB en option.

## System Architecture Summary

Des skills en Markdown guident Claude, et des scripts Python vérifient les réglages. Tout ce que Jeanne retient vit dans le Google Drive de l'utilisateur.

```mermaid
flowchart LR
  U[Utilisateur] -->|phrase| C[Conversation Claude]
  P[Tâche programmée] --> C
  subgraph Plugin
    S[Skills] --> V[Scripts de vérification]
  end
  C --> S
  S -->|connecteurs| G[Gmail, Agenda]
  S -->|connecteurs| D[Drive : classeur, journal, papiers]
  S -.->|option| T[Trello, YNAB]
  S -->|topo et questions| U
```

## Toolchain Detection

| Sujet | Outil |
| --- | --- |
| Site | Starlight, dans `site/`. Le menu est dans `site/astro.config.mjs` |
| Pages | Markdown simple, sans frontmatter (ADR-0013, les pages en Markdown) |
| Contrôles | `mise run check`, dont Vale pour le style |
| Liens | Un lien vers un fichier absent fait échouer la construction. Une ancre fausse, non : vérifiez-la à la main |

## Existing Documentation

### Les pages du groupe

| Fichier, dans `docs/guides/` | À quoi il sert | Type |
| --- | --- | --- |
| `que-dire-a-jeanne.md` | Phrases à copier | Référence |
| `programmer-un-topo.md` | Demander un topo, ou le programmer | Guide |
| `repondre-et-corriger.md` | Répondre aux questions, corriger une erreur | Guide |
| `gerer-ses-actions.md` | Noter, avancer, écarter une action | Guide |
| `suivre-une-affaire.md` | Confier une affaire, la relancer, la clore | Guide |
| `faire-sa-revue.md` | Répondre à la revue, et choisir quoi faire maintenant | Mixte : deux tâches |
| `vider-sa-boite.md` | Le grand tri, avec Jeanne | Guide |
| `vider-une-tres-grosse-boite.md` | Le grand tri, avec une feuille | Guide |
| `debloquer-jeanne.md` | Comprendre un arrêt et le corriger | Guide |
| `debrancher-jeanne.md` | Mettre en pause ou retirer Jeanne | Guide |

### Les pages voisines

| Pages | Type | Lien avec ce plan |
| --- | --- | --- |
| `guides/laisser-jeanne-agir.md` | Guide | Porte déjà « Le premier topo » |
| `reference/modes-et-garde-fou.md` | Référence | Porte déjà les outils à bloquer |
| `explications/les-rituels.md` | Explication | Dit pourquoi la revue existe |
| `explications/comment-jeanne-travaille.md` | Explication | Définit le topo, l'affaire et l'action |
| `explications/fonctions-*.md` | Explication | Montre les mêmes fonctions à qui hésite |
| `tutoriel/premiere-journee.md` | Tutoriel | Aucune redite à retirer |

### Les redites à retirer

| N° | Ce qui se répète | Où | Page qui le garde |
| --- | --- | --- | --- |
| 1 | Le premier topo où Jeanne agit est le plus gros : elle l'annonce et attend « ok » | `programmer-un-topo`, `laisser-jeanne-agir` | `laisser-jeanne-agir` |
| 2 | Un outil dangereux resté ouvert empêche le topo programmé d'agir | `programmer-un-topo`, `debloquer-jeanne`, `modes-et-garde-fou` | `modes-et-garde-fou` |
| 3 | Répondre à la suite, comme « 1 oui, 3 non » | `programmer-un-topo`, `repondre-et-corriger` | `repondre-et-corriger` |
| 4 | « Jeanne parcourt vos courriels, vos rendez-vous, vos actions et vos papiers », mot pour mot | `que-dire-a-jeanne`, `programmer-un-topo` | `programmer-un-topo` |
| 5 | « Quand elle agit » ou « tant qu'elle observe », six fois | `suivre-une-affaire` | La même page, une fois en tête |
| 6 | Les trois étapes du retrait, redites en liste de vérification | `debrancher-jeanne` | La même page, dans les étapes |
| 7 | « Demandez un topo dans une conversation neuve », deux fois en quatre lignes | `debloquer-jeanne` | La même page, dans l'introduction |

### Les passages mal rangés

- **« Savoir quoi faire maintenant »** est dans la page de la revue. Or `les-rituels.md` dit que « j'ai vingt minutes » n'est pas un rituel, et se dit n'importe quand.
- **« Remettre une envie à plus tard »** aussi. C'est un état d'une action, et `gerer-ses-actions.md` ne fait qu'y renvoyer.

### Les ressemblances à garder

- **« Ce que Jeanne sait faire »** traite les mêmes sujets, mais pour quelqu'un qui hésite à installer Jeanne. Ce choix est récent et voulu.
- **Les deux pages du grand tri** se croisent peu. La feuille rappelle ce qu'elle laisse dans la boîte, car on s'apprête à archiver des milliers de courriels.
- **« Rien ne vous prévient entre deux topos »** est une limite. Elle n'apparaît qu'une fois dans le groupe.
- **« Que dire à Jeanne ? »** reprend des phrases des guides : c'est son rôle.

## Documentation Architecture

**Vision** : quelqu'un qui a déjà Jeanne trouve vite la page de ce qu'il veut faire. Il lit chaque fait à un seul endroit, et un lien y mène depuis les autres.

**Règle** : un guide garde ce que son lecteur doit faire sur place. Le reste devient un lien. Un avertissement peut se répéter là où le risque se prend.

### Navigation

Les groupes du menu restent, sauf « Au quotidien », qui se coupe en deux.

| Groupe | But | Contient | Ne contient pas |
| --- | --- | --- | --- |
| Commencer | Installer Jeanne et la laisser agir | Tutoriel, installation, risques | L'usage courant |
| Ce que Jeanne sait faire | Aider à décider | Une page par famille | Des étapes |
| Au quotidien | Se servir de Jeanne | Huit guides | Les pannes et le départ |
| En cas de besoin | Sortir d'un arrêt, ou arrêter | Débloquer, débrancher | L'usage courant |
| Adapter Jeanne | La régler pour soi | Thèmes, budget, comptes | L'usage courant |
| Comprendre | Dire pourquoi | Explications | Des étapes |
| Référence | Décrire | Classeur, réglages, modes, données | Des conseils |

### Parcours et tâches

Le parcours d'un débutant ne change pas : « Installer Jeanne », « Votre première journée », puis « Que dire à Jeanne ? ».

| Tâches | But du lecteur | Guides | Référence | Explication |
| --- | --- | --- | --- | --- |
| Topo | Savoir où il en est, et répondre | `programmer-un-topo`, `repondre-et-corriger` | `modes-et-garde-fou` | `comment-jeanne-travaille` |
| Actions et affaires | Avancer sans rien oublier | `gerer-ses-actions`, `suivre-une-affaire`, `faire-sa-revue` | `classeur` | `les-rituels` |
| Boîte pleine | Retrouver une boîte lisible | `vider-sa-boite`, `vider-une-tres-grosse-boite` | `donnees` | Aucune |
| Besoin | Reprendre ou arrêter | `debloquer-jeanne`, `debrancher-jeanne` | `reglages` | Aucune |

Les explications, la référence et les pages des contributeurs ne changent pas.

## Documentation Plan

```text
Au quotidien
  - Que dire à Jeanne ?
  - Demander et programmer un topo
  - Répondre à Jeanne et la corriger
  - Gérer ses actions
  - Suivre une affaire
  - Faire sa revue de la semaine
  - Vider une boîte de réception pleine
  - Vider une très grosse boîte avec une feuille
En cas de besoin
  - Débloquer Jeanne quand elle s'arrête
  - Débrancher Jeanne
```

### Tâche 1 : alléger le topo

- [ ] Modifier `programmer-un-topo.md` et `que-dire-a-jeanne.md` (redites 1 à 4).
- [ ] Commit : `docs: dire une seule fois comment se passe un topo`

```text
Title: Demander et programmer un topo
Path: Au quotidien
File: docs/guides/programmer-un-topo.md
Diátaxis classification: how-to
Purpose: Obtenir un topo, à la demande ou à heure fixe.
Contents:
  - Demander un topo
  - Décider si vous le programmez : l'avertissement, puis une phrase,
    « Laissez d'abord Jeanne agir une première fois avec vous »,
    avec un lien vers laisser-jeanne-agir.md#le-premier-topo
  - Garder « Bloquez d'abord les outils dangereux », retirer la suite
  - Programmer le topo
  - Vérifier que la tâche marche : la conversation contient une liste
    de questions. Lien vers repondre-et-corriger.md, sans l'exemple
    « 1 oui, 3 non ». La réplique de Jeanne reste
  - Arrêter la tâche
Depends on: laisser-jeanne-agir.md
Related documents: repondre-et-corriger.md, debloquer-jeanne.md
Priority: Required
Status: Rewrite
Transformation:
  Type: Rewrite
  Source: docs/guides/programmer-un-topo.md
  Target: docs/guides/programmer-un-topo.md
  Reason: Trois passages sont déjà dits ailleurs, mieux et en entier.
```

```text
Title: Que dire à Jeanne ?
Path: Au quotidien
File: docs/guides/que-dire-a-jeanne.md
Diátaxis classification: reference
Purpose: Donner des phrases à copier.
Contents:
  - Mêmes phrases, mêmes moments
  - Sous « Fais-moi un topo » : garder « Elle vous dit où vous en êtes »,
    avec son lien
  - Deux liens à changer après la tâche 2
Depends on: programmer-un-topo.md, gerer-ses-actions.md
Related documents: tous les guides du groupe
Priority: Required
Status: Rewrite
Transformation:
  Type: Rewrite
  Source: docs/guides/que-dire-a-jeanne.md
  Target: docs/guides/que-dire-a-jeanne.md
  Reason: Une phrase est copiée mot pour mot du guide du topo.
```

```text
Title: Répondre à Jeanne et la corriger
Path: Au quotidien
File: docs/guides/repondre-et-corriger.md
Diátaxis classification: how-to
Purpose: Répondre aux questions du topo, et changer ce que fait Jeanne.
Contents: inchangé
Depends on: programmer-un-topo.md
Related documents: gerer-ses-actions.md, suivre-une-affaire.md
Priority: Required
Status: Existing
```

### Tâche 2 : remettre les actions ensemble

- [ ] Déplacer les deux passages mal rangés de `faire-sa-revue.md` vers `gerer-ses-actions.md`.
- [ ] Changer les liens de `que-dire-a-jeanne.md` et `fonctions-suivi.md`.
- [ ] Commit : `docs: réunir ce qui concerne les actions dans leur guide`

```text
Title: Gérer ses actions
Path: Au quotidien
File: docs/guides/gerer-ses-actions.md
Diátaxis classification: how-to
Purpose: Noter, choisir, avancer ou écarter une action.
Contents:
  - Noter une action entre deux topos
  - Savoir quoi faire maintenant (venu de la revue)
  - Avancer ou écarter une action
  - Remettre une envie à plus tard (venu de la revue). Remplace la
    phrase qui renvoyait vers la revue
  - Choisir Trello à la place
  - Quitter Trello pour le classeur
Depends on: aucun
Related documents: suivre-une-affaire.md, faire-sa-revue.md
Priority: Required
Status: Merge
Transformation:
  Type: Merge
  Source: docs/guides/gerer-ses-actions.md, docs/guides/faire-sa-revue.md
  Target: docs/guides/gerer-ses-actions.md
  Reason: Choisir et reporter une action se fait chaque jour, pas le vendredi.
```

```text
Title: Faire sa revue de la semaine
Path: Au quotidien
File: docs/guides/faire-sa-revue.md
Diátaxis classification: how-to
Purpose: Décider du sort de ce qui ne bouge plus.
Contents:
  - Répondre à la revue
  - Une phrase sur la première revue du mois, qui relit les envies
    remises à plus tard. Lien vers gerer-ses-actions.md
  - La faire un autre jour
Depends on: gerer-ses-actions.md, laisser-jeanne-agir.md
Related documents: suivre-une-affaire.md, les-rituels.md
Priority: Required
Status: Split
Transformation:
  Type: Split
  Source: docs/guides/faire-sa-revue.md
  Target: docs/guides/faire-sa-revue.md, docs/guides/gerer-ses-actions.md
  Reason: La page mélange un rendez-vous de la semaine et un geste du jour.
```

### Tâche 3 : dire une fois ce que change le mode

- [ ] Modifier `suivre-une-affaire.md` (redite 5).
- [ ] Commit : `docs: dire une seule fois ce que Jeanne fait tant qu'elle observe`

```text
Title: Suivre une affaire
Path: Au quotidien
File: docs/guides/suivre-une-affaire.md
Diátaxis classification: how-to
Purpose: Confier une affaire à Jeanne, et la suivre jusqu'à sa fin.
Contents:
  - En tête : « Tant que Jeanne observe, elle met l'action et la relance
    dans ses comptes rendus, et n'inscrit rien dans le journal. »
    Lien vers laisser-jeanne-agir.md
  - Mêmes sections ensuite, sans « quand elle agit »
  - Garder : « L'action viendra au premier topo où elle agit »
Depends on: aucun
Related documents: gerer-ses-actions.md
Priority: Required
Status: Rewrite
Transformation:
  Type: Rewrite
  Source: docs/guides/suivre-une-affaire.md
  Target: docs/guides/suivre-une-affaire.md
  Reason: La même condition coupe chaque section.
```

### Tâche 4 : alléger l'arrêt, et couper le menu

- [ ] Modifier `debloquer-jeanne.md` et `debrancher-jeanne.md` (redites 2, 6 et 7).
- [ ] Dans `site/astro.config.mjs`, créer le groupe « En cas de besoin », après « Adapter Jeanne ».
- [ ] Commit : `docs: séparer le quotidien de ce qui sert en cas de besoin`

```text
Title: Débloquer Jeanne quand elle s'arrête
Path: En cas de besoin
File: docs/guides/debloquer-jeanne.md
Diátaxis classification: how-to
Purpose: Trouver la cause d'un arrêt et la corriger.
Contents:
  - Mêmes cas
  - Outils ouverts : garder la cause et le lien vers la liste, retirer
    « Puis demandez un topo dans une conversation neuve »
Depends on: aucun
Related documents: reglages.md, modes-et-garde-fou.md
Priority: Required
Status: Rewrite
Transformation:
  Type: Move
  Source: Au quotidien
  Target: En cas de besoin
  Reason: On la cherche quand rien ne va, pas chaque jour.
```

```text
Title: Débrancher Jeanne
Path: En cas de besoin
File: docs/guides/debrancher-jeanne.md
Diátaxis classification: how-to
Purpose: Mettre Jeanne en pause ou la retirer.
Contents:
  - La mettre en pause
  - La retirer
  - Décider de ce qui reste
  - Retirer « Vérifier que tout est arrêté »
Depends on: aucun
Related documents: donnees.md
Priority: Required
Status: Rewrite
Transformation:
  Type: Move
  Source: Au quotidien
  Target: En cas de besoin
  Reason: La vérification redit les trois étapes, et le geste est rare.
```

### Sans changement

```text
Title: Vider une boîte de réception pleine
Path: Au quotidien
File: docs/guides/vider-sa-boite.md
Diátaxis classification: how-to
Purpose: Archiver les courriels des gros expéditeurs avec Jeanne.
Contents: inchangé
Depends on: aucun
Related documents: vider-une-tres-grosse-boite.md
Priority: Required
Status: Existing
```

```text
Title: Vider une très grosse boîte avec une feuille
Path: Au quotidien
File: docs/guides/vider-une-tres-grosse-boite.md
Diátaxis classification: how-to
Purpose: Archiver des milliers de courriels à l'aide d'une feuille.
Contents: inchangé
Depends on: vider-sa-boite.md
Related documents: donnees.md
Priority: Recommended
Status: Existing
```

### Avant de pousser

- [ ] Chaque page reste proche de 400 mots. Surveillez `gerer-ses-actions.md`, qui grandit.
- [ ] Les adresses des pages ne changent pas : aucune redirection à ajouter.
- [ ] Plus aucun lien ne vise `faire-sa-revue.md#savoir-quoi-faire-maintenant` ni `faire-sa-revue.md#remettre-une-envie-à-plus-tard`.
- [ ] `mise run check` passe.
- [ ] Supprimer ce plan dans la dernière demande de fusion : il aura servi.
