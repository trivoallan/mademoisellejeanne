# Mademoiselle Jeanne Documentation Implementation Plan

<!-- vale GlossaryFrench.Typography = NO -->

> **For agentic workers:** REQUIRED SUB-SKILL: Use diataxis:subagent-driven-development (recommended) or diataxis:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

<!-- vale GlossaryFrench.Typography = YES -->

---

Plan établi le 1er janvier 2027, sur `main` à la version 0.8.0. C'est un document de travail : la dernière tâche le supprime. Il dépasse donc exprès le budget de lecture de deux minutes.

## Project Summary

**But.** Un plugin Claude qui suit les affaires en cours d'une personne : ce qu'elle attend, ce qui traîne, ce qu'il faut relancer. Il lit la boîte mail, l'agenda, les actions et les pièces, puis rend un briefing.

**Lecteurs de la documentation.**

| Lecteur | Ce qu'il sait déjà | Ce qu'il cherche |
| --- | --- | --- |
| Le nouveau | Il utilise Claude et Google Drive, jamais la ligne de commande | Savoir s'il peut faire confiance, puis installer |
| L'utilisateur installé | Il a lu quelques briefings | Répondre, corriger, régler, arrêter |
| Le contributeur | Python, git | Modifier un skill, tester, publier |

**Concepts à connaître.**

- Le passage, sa fenêtre et son briefing.
- Le passage à blanc et le mode `live`.
- Le dossier privé, son classeur, et le dossier des pièces.
- L'action, qui va dans la feuille des actions, et le fait, qui va au journal.
- Le sujet et le thème.
- Le garde-fou, les interdits et les règles locales.

**Parcours principal.** Ajouter le plugin, répondre à l'entretien, lire le premier passage à blanc. Puis corriger, écrire `live` soi-même, et demander ou programmer les passages suivants.

## System Architecture Summary

Le plugin ne tourne sur aucun serveur à lui. Claude suit les skills, des textes en anglais, et agit par les connecteurs de l'utilisateur. Deux sortes de scripts Python encadrent ce travail :

- **l'ouverture** vérifie les réglages et le partage du dossier privé avant chaque passage ;
- **le garde-fou**, un hook, juge chaque appel de connecteur et refuse ce qu'il ne connaît pas.

Aucune donnée ne reste dans le plugin : tout ce qui dure vit dans le Google Drive de l'utilisateur.

```mermaid
flowchart TB
    U([Utilisateur])
    T[Tâche programmée]

    subgraph Claude["Cowork ou Claude Code"]
        subgraph Plugin["Plugin"]
            SETUP[Skill setup]
            PASS[Skill pass]
            METHOD["Skills de méthode<br/>board, calendar, mail, records,<br/>month, themes, facts, guardrails"]
            OPEN[Script d'ouverture]
            SETTINGS[Contrôle des réglages]
            GUARD{{Garde-fou}}
        end
        CONN[Connecteurs]
    end

    subgraph Drive["Google Drive de l'utilisateur"]
        PRIVATE["Dossier privé<br/>classeur, journal, règles locales,<br/>comptes rendus"]
        DOCS[Dossier des pièces]
    end

    EXT["Gmail, Google Agenda,<br/>Trello et YNAB en option"]

    U -- "installe" --> SETUP
    U -- "demande un passage" --> PASS
    T --> PASS
    SETUP -- "premier passage à blanc" --> PASS
    PASS --> METHOD
    PASS -- "1. ouvre" --> OPEN
    OPEN --> SETTINGS
    OPEN -- "mode et droits" --> GUARD
    METHOD -- "2. chaque appel" --> GUARD
    GUARD -- "accepté" --> CONN
    CONN --> PRIVATE
    CONN --> DOCS
    CONN --> EXT
    PASS -- "3. briefing et questions" --> U
    U -- "réponses, corrections" --> PASS
    U -- "change les réglages" --> PRIVATE
```

**Déroulé d'un passage.** Ouvrir, lire les actions, l'agenda et les pièces, relever les signaux, trier les mails, chercher ce qui manque, écrire, rendre le briefing, fermer.

**Points d'entrée de l'utilisateur.**

- Une phrase dans une conversation : « installe mademoisellejeanne », « fais un passage », « où en est le devis ? ».
- Une tâche programmée.
- Le classeur, pour les réglages.
- Le dossier des pièces, où il dépose ses documents.

**Points d'extension.** Les règles locales, les thèmes, le budget, les comptes Google en plus, les configurations en plus. Pour un contributeur : un skill, une fiche de connecteur, une entrée dans la liste du garde-fou.

## Toolchain Detection

| Sujet | Constat |
| --- | --- |
| Site de documentation | Aucun, par décision ([ADR-0008, documentation](../adr/ontrack-engineering/ADR-0008-documentation.md)). GitHub affiche les pages |
| Emplacement et public | `docs/`, pour tout le monde |
| Langue | Français pour la documentation, anglais pour les skills et le code |
| Contrôle des textes | Vale : les formes à éviter du glossaire bloquent, les longueurs avertissent |
| Budget d'une page | 400 mots, 25 mots par phrase, 5 extraits de code pour 100 mots |
| Document d'architecture | Aucun, par décision ([ADR-0010, documentation d'architecture](../adr/ontrack-engineering/ADR-0010-architecture-documentation.md)) |
| Tests | `unittest` et `coverage`, 90 % au moins |
| Commandes | `mise run setup`, `test`, `lint`, `build`, `check` |
| Intégration continue | Le workflow `check` sur chaque pull request |
| Versions | release-please, avec un texte de présentation par version |

Le zip du plugin contient le README, mais pas `docs/`. Les liens du README vers `docs/` sont donc des adresses complètes.

## Existing Documentation

### Catalogue

```text
File: README.md
Purpose: Présenter Jeanne, l'installer, la régler, décrire ses limites et aider à la développer.
Classification: Mixed

File: docs/glossary.md
Purpose: Fixer les termes du projet en français et en anglais.
Classification: Reference

File: docs/adr/local/*.md (9 fichiers)
Purpose: Garder les décisions propres au projet et leurs raisons.
Classification: Explanation

File: docs/adr/ontrack-engineering/*.md (31 fichiers)
Purpose: Garder les conventions importées et leurs raisons.
Classification: Explanation

File: docs/agents/domain.md
Purpose: Dire aux agents où trouver le vocabulaire et les décisions.
Classification: Mixed (référence et guide)

File: docs/agents/issue-tracker.md
Purpose: Donner aux agents les commandes du suivi des issues.
Classification: How-to guide

File: docs/agents/triage-labels.md
Purpose: Associer les rôles de tri aux étiquettes GitHub.
Classification: Reference

File: docs/releases/*/highlights.md (7 fichiers)
Purpose: Dire ce qu'apporte chaque version et ce que l'utilisateur doit faire.
Classification: Mixed (annonce et marche à suivre)

File: CHANGELOG.md
Purpose: Lister les changements de chaque version, écrit par release-please.
Classification: Reference

File: AGENTS.md
Purpose: Donner aux agents les règles en vigueur, écrites en partie par ontrack.
Classification: Reference
```

Les fichiers de `skills/` sont le produit lui-même, pas sa documentation. Ils servent ici de source.

### Problèmes de structure

- **Document mélangé.** Le README fait environ 2 500 mots. Il sert à la fois d'accueil, de guide, de référence, d'explication et de manuel du contributeur.
- **Ordre confus.** L'installation demande d'abord d'ajouter le plugin, mais la marche à suivre arrive neuf sections plus bas. La plupart de ces sections sont facultatives.
- **Aucun tutoriel.** Rien ne montre un briefing ni un premier passage.
- **Vie quotidienne absente.** Rien n'explique comment programmer un passage, répondre au briefing, corriger Jeanne ou l'arrêter.
- **Réglages presque muets.** Le README en explique quatre : `mode`, `mail.since`, `budget.plans` et `budget.file`. Le code en connaît 36.
- **Refus sans remède.** L'ouverture s'arrête avec un message précis, mais aucune page ne dit quoi faire.
- **Risques dispersés.** Ce que Jeanne lit, garde et change est réparti entre plusieurs sections.
- **Texte périssable.** L'état et la version décrite se corrigent à la main.
- **Signalement absent.** Ni `SECURITY.md` ni `CONTRIBUTING.md` n'existent. Le signalement privé de GitHub est pourtant ouvert.

## Documentation Architecture

### Vision

La documentation aide une personne qui n'a jamais ouvert un terminal à décider si elle confie ses mails à Jeanne. Elle l'aide ensuite à l'installer, à vivre avec elle et à l'arrêter. Elle doit comprendre ce que Jeanne lit, ce qu'elle change et ce que le garde-fou n'empêche pas.

Le contributeur vient en second, avec ses propres pages.

### Navigation

Le README sert d'accueil et porte le sommaire : il n'y a ni site ni fichier de navigation. Chaque page finit par deux à quatre liens vers la suite, et un lien vers le sommaire.

```text
Section: Accueil (README.md)
Purpose: Dire ce qu'est Jeanne, montrer un briefing, mener à l'installation et au passage en live.
Contains: Promesse, état, conditions, installation, passage en live, sommaire.
Excludes: Options, réglages, développement.

Section: Tutoriel (docs/tutoriel/)
Purpose: Faire vivre une première journée avec Jeanne.
Contains: Une seule leçon, sans option.
Excludes: Comptes multiples, budget, Trello, explications longues.

Section: Guides (docs/guides/)
Purpose: Accomplir une tâche précise.
Contains: Un guide par but de l'utilisateur, dépannage compris.
Excludes: Listes exhaustives, raisons.

Section: Référence (docs/reference/)
Purpose: Décrire les faits : réglages, feuilles, données, droits, termes.
Contains: Des tables fidèles au code.
Excludes: Conseils et marches à suivre.

Section: Explications (docs/explications/)
Purpose: Aider à comprendre la méthode et les risques.
Contains: Le modèle mental et la confiance.
Excludes: Étapes, tables de réglages.

Section: Contribuer (CONTRIBUTING.md, SECURITY.md, docs/contribuer/)
Purpose: Modifier, tester, publier, signaler.
Contains: Les guides du contributeur et la carte du dépôt.
Excludes: L'usage de Jeanne.
```

Quatre sections du modèle habituel manquent exprès. « Getting Started » tient dans le README et le tutoriel. « Troubleshooting » est un guide. « About » est le haut du README. « Architecture » contredirait l'ADR-0010 (documentation d'architecture) : les ADR suffisent.

`docs/glossary.md` ne bouge pas. Son chemin est fixé par l'ADR-0028 (écriture) et par les outils.

### Parcours d'apprentissage

1. **Première page** : le README.
2. **Avant de décider** : « Avant d'installer », puis « Ce que Jeanne lit, change et garde ».
3. **Premier succès** : lire le briefing du premier passage à blanc, sans que rien n'ait bougé.
4. **Leçon unique** : « Votre première journée avec Jeanne ».
5. **Pour comprendre** : « Comment Jeanne travaille », proposé à la fin de la leçon.
6. **Ensuite** : « Demander et programmer un passage », « Répondre à Jeanne et la corriger », puis la section « Laisser Jeanne agir » du README.

Le tutoriel renvoie aux guides dès qu'un choix se présente. Il ne décrit aucune variante.

### Parcours par tâche

```text
Task group: Au quotidien
User goal: Garder ses affaires à jour sans effort.
Likely documents: Programmer un passage, répondre et corriger, gérer ses actions, suivre un sujet.
Related reference: Modes et garde-fou.
Related explanation: Comment Jeanne travaille.

Task group: Adapter Jeanne
User goal: La faire coller à sa vie et à ses outils.
Likely documents: Thèmes, dossier existant, mois et budget, comptes Google, configurations.
Related reference: Réglages, feuilles du classeur.
Related explanation: Comment Jeanne travaille.

Task group: Résoudre et arrêter
User goal: Repartir après un refus, ou tout arrêter proprement.
Likely documents: Débloquer un passage, arrêter Jeanne.
Related reference: Réglages, modes et garde-fou.
Related explanation: Avant d'installer.
```

### Architecture des concepts

Deux pages suffisent, et suivent le modèle mental plutôt que l'arborescence :

- **La méthode.** Le passage relie tout. Une fenêtre fixe ce qui est neuf. Ce qui arrive devient une action ou un fait. Le sujet réunit les traces d'une affaire, et le thème la range. Le briefing rend compte.
- **La confiance.** Jeanne lit beaucoup et change peu. Le garde-fou bloque des actions, pas des erreurs. L'utilisateur garde trois gestes : écrire `live`, envoyer, supprimer.

Les raisons techniques restent dans les ADR. Les pages y renvoient sans les recopier.

### Architecture de la référence

L'interface publique de Jeanne est son classeur, ses droits et ses données. La référence les suit :

| Page | Source à suivre |
| --- | --- |
| Réglages | `SETTINGS` dans `scripts/settings.py` |
| Feuilles du classeur | Les tables de colonnes du même fichier |
| Ce que Jeanne lit, change et garde | Étape 1 de `setup`, skills `records` et `themes` |
| Modes et garde-fou | `scripts/guard.py`, skill `guardrails` |
| Glossaire | Existant |

Il n'y a ni API ni ligne de commande pour l'utilisateur.

### Architecture du contributeur

- `CONTRIBUTING.md` : installer, tester, respecter les conventions, ouvrir une pull request.
- `docs/contribuer/structure-du-depot.md` : où vit chaque chose, skills compris.
- `docs/contribuer/publier-une-version.md` : publier.
- `SECURITY.md` : signaler une faille en privé.

`AGENTS.md`, `docs/agents/` et les ADR gardent leur place.

### Écarts avec l'existant

| Constat | Action |
| --- | --- |
| Glossaire, ADR, pages des agents, textes de version | Garder tels quels |
| Sept sections d'usage du README, des actions aux configurations | Déplacer chacune vers son guide |
| « Fonctionnement » et « Limites du garde-fou » | Découper entre explication et référence |
| « Venir d'un dépôt GitHub » | Retirer : le texte de la 0.5.0 le décrit déjà |
| « Les skills », « Développement » et « Versions » | Déplacer hors du README |
| Tutoriel, dépannage, réglages, risques | Créer |
| Lien « Avant d'installer » | Le placer avant l'installation, jamais après |

### Choix à valider par Tristan

Le plan suit chaque fois la recommandation.

1. **Couper « Avant d'installer » en deux.** Le brouillon approuvé fait 800 mots, le double du budget. Les risques vont dans une explication, les données lues et gardées dans une référence. L'autre voie serait d'accepter l'écart et de garder une seule page.
2. **Retirer la section sur le dépôt GitHub.** Elle ne sert qu'aux installations d'avant la 0.5.0. L'autre voie serait un guide de plus.

## Documentation Plan

### Hiérarchie

```text
Accueil
  - README
Tutoriel
  - Votre première journée avec Jeanne
Guides
  - Au quotidien
    - Demander et programmer un passage
    - Répondre à Jeanne et la corriger
    - Gérer ses actions
    - Suivre un sujet
  - Adapter Jeanne
    - Ranger par thème
    - Partir d'un dossier déjà rempli
    - Suivre les mois et un budget
    - Choisir ses comptes Google
    - Gérer plusieurs configurations
  - Résoudre et arrêter
    - Débloquer un passage qui s'arrête
    - Arrêter Jeanne
Référence
  - Réglages
  - Feuilles du classeur
  - Ce que Jeanne lit, change et garde
  - Modes et garde-fou
  - Glossaire
Explications
  - Avant d'installer
  - Comment Jeanne travaille
Contribuer
  - Contribuer
  - Structure du dépôt
  - Publier une version
  - Signaler une faille
```

### Règles communes à toutes les pages

- Écrire en français, avec les termes du glossaire, et s'adresser au lecteur par « vous ».
- Tenir en 400 mots. Si une page déborde, couper du texte avant d'ajouter une page.
- Ne jamais montrer un script, un chemin du plugin ou un identifiant à l'utilisateur.
- Inventer tous les exemples et le dire. Ne jamais copier un vrai mail.
- Vérifier chaque fait dans le skill ou le script cité en source, pas dans le README.
- Dire ce qui n'a pas été essayé, comme le README le fait aujourd'hui.
- Écrire « Depuis la version X.Y.Z » quand une page décrit une fonction récente : `main` est en avance sur la version installée.
- Ne jamais décrire une faille non publiée.
- Entre pages de `docs/`, employer des liens relatifs. Depuis le README, des adresses complètes.

### Fiches

#### 1. README

```text
Title: Mademoiselle Jeanne
Path: Accueil
File: README.md
Diátaxis classification: how-to
Purpose: Mener un visiteur de la découverte à l'installation, puis au mode live.
Contents:
  - Ce que Jeanne fait pour vous, avec un court briefing inventé
  - État du projet et version décrite
  - Avant d'installer : cinq lignes de risques et le lien vers la page
  - Ce qu'il vous faut
  - Installer, dans Cowork puis dans Claude Code, et mettre à jour
  - Laisser Jeanne agir (reste ici, par décision)
  - Sommaire de la documentation
  - Aide et retours : GitHub seulement, sans délai promis, sans coller de mail
  - Licence
Depends on:
  - Toutes les pages citées au sommaire
Related documents:
  - Avant d'installer
  - Votre première journée avec Jeanne
Priority: Required
Status: Split
Transformation:
  Type: Split
  Source:
    - README.md
  Target:
    - README.md
    - Les pages des fiches 5 à 11, 17 et 20 à 23
  Reason: Le README mélange cinq usages et cache l'installation.
```

Ce texte est une page d'accueil. Le type how-to est le plus proche, car son cœur est l'installation.

#### 2. Votre première journée avec Jeanne

```text
Title: Votre première journée avec Jeanne
Path: Tutoriel
File: docs/tutoriel/premiere-journee.md
Diátaxis classification: tutorial
Purpose: Conduire un nouveau de l'installation au premier briefing à blanc, puis à sa première réponse.
Contents:
  - Ce que vous aurez à la fin : un briefing, et rien de changé dans vos mails
  - Lancer l'installation et donner votre « ok »
  - Répondre aux quatre questions, avec les choix proposés
  - Ouvrir le classeur et le dossier privé créés
  - Lire le briefing, sur un exemple inventé
  - Répondre à une question, et voir où la réponse est gardée
  - Demander « où en est … ? »
Depends on:
  - README
  - Avant d'installer
Related documents:
  - Comment Jeanne travaille
  - Demander et programmer un passage
  - Répondre à Jeanne et la corriger
Priority: Required
Status: New
```

Sources : le skill `setup` et le parcours approuvé dans l'issue #29 (accueil d'un nouvel utilisateur). Ne traiter qu'un seul compte Google.

#### 3. Demander et programmer un passage

```text
Title: Demander et programmer un passage
Path: Guides > Au quotidien
File: docs/guides/programmer-un-passage.md
Diátaxis classification: how-to
Purpose: Lancer un passage à la main, puis à heure fixe.
Contents:
  - Demander un passage dans une conversation neuve
  - Lire l'avertissement d'Anthropic sur les tâches programmées
  - Créer la tâche, avec le texte exact à coller
  - Brancher les connecteurs sur la tâche
  - Répondre ensuite à un briefing programmé
Depends on:
  - Votre première journée avec Jeanne
Related documents:
  - Répondre à Jeanne et la corriger
  - Débloquer un passage qui s'arrête
Priority: Required
Status: New
```

Ne pas promettre qu'un passage programmé marche ordinateur éteint avant la fin de l'essai suivi dans l'issue #32 (passage programmé dans Cowork).

#### 4. Répondre à Jeanne et la corriger

```text
Title: Répondre à Jeanne et la corriger
Path: Guides > Au quotidien
File: docs/guides/repondre-et-corriger.md
Diátaxis classification: how-to
Purpose: Répondre aux questions d'un briefing et changer durablement ce que Jeanne fait.
Contents:
  - Répondre sur les cartes, ou à une liste numérotée
  - Répondre pendant un passage à blanc
  - Corriger une erreur ponctuelle
  - Accepter une règle locale, la relire, la modifier
  - Retrouver un mail archivé
Depends on:
  - Votre première journée avec Jeanne
Related documents:
  - Suivre un sujet
  - Modes et garde-fou
Priority: Required
Status: New
```

Sources : les skills `pass` (questions, réponses à blanc) et `guardrails` (règles locales).

#### 5. Suivre un sujet

```text
Title: Suivre un sujet
Path: Guides > Au quotidien
File: docs/guides/suivre-un-sujet.md
Diátaxis classification: how-to
Purpose: Confier une affaire à Jeanne, faire le point et la clore.
Contents:
  - Faire surveiller une affaire
  - Demander où elle en est
  - Demander ce que vous avez oublié
  - Envoyer la relance préparée
  - Clore ou abandonner le sujet
Depends on:
  - Votre première journée avec Jeanne
Related documents:
  - Ranger par thème
  - Comment Jeanne travaille
Priority: Required
Status: Split
Transformation:
  Type: Move
  Source:
    - README.md, « Suivre vos sujets »
  Target:
    - docs/guides/suivre-un-sujet.md
  Reason: Une tâche courante mérite sa page, hors de l'installation.
```

#### 6. Ranger par thème

```text
Title: Ranger par thème
Path: Guides > Adapter Jeanne
File: docs/guides/ranger-par-theme.md
Diátaxis classification: how-to
Purpose: Accepter, corriger et fermer les thèmes proposés.
Contents:
  - Accepter ou refuser la liste proposée
  - Changer un thème en conversation ou dans le classeur
  - Choisir un nom neutre pour un thème sensible
  - Refuser la recherche élargie
Depends on:
  - Votre première journée avec Jeanne
Related documents:
  - Feuilles du classeur
  - Ce que Jeanne lit, change et garde
Priority: Recommended
Status: Split
Transformation:
  Type: Move
  Source:
    - README.md, « Ranger par thème »
  Target:
    - docs/guides/ranger-par-theme.md
  Reason: Réglage facultatif, inutile avant la première réussite.
```

#### 7. Partir d'un dossier déjà rempli

```text
Title: Partir d'un dossier déjà rempli
Path: Guides > Adapter Jeanne
File: docs/guides/dossier-existant.md
Diátaxis classification: how-to
Purpose: Confier à Jeanne un dossier Google Drive existant.
Contents:
  - Vérifier que le dossier convient
  - Sortir ce que Jeanne ne doit pas voir
  - Donner le lien pendant l'installation
  - Ajouter un ancien dossier après l'installation
Depends on:
  - README
Related documents:
  - Ce que Jeanne lit, change et garde
Priority: Recommended
Status: Split
Transformation:
  Type: Move
  Source:
    - README.md, « Partir d'un dossier déjà rempli »
  Target:
    - docs/guides/dossier-existant.md
  Reason: Ne concerne qu'une partie des nouveaux.
```

#### 8. Suivre les mois et un budget

```text
Title: Suivre les mois et un budget
Path: Guides > Adapter Jeanne
File: docs/guides/mois-et-budget.md
Diátaxis classification: how-to
Purpose: Mettre en place le bouclage mensuel, puis un budget facultatif.
Contents:
  - Accepter les lignes de flux
  - Lire le bouclage dans le briefing
  - Ajouter un plan YNAB, et ce que cela implique
  - Ajouter un budget Google Sheets et ses cases de budget
  - Dire « c'est saisi »
Depends on:
  - Votre première journée avec Jeanne
Related documents:
  - Réglages
  - Feuilles du classeur
Priority: Recommended
Status: Split
Transformation:
  Type: Move
  Source:
    - README.md, « Suivre les mois, et un budget »
  Target:
    - docs/guides/mois-et-budget.md
  Reason: Fonction facultative et indépendante.
```

#### 9. Choisir ses comptes Google

```text
Title: Choisir ses comptes Google
Path: Guides > Adapter Jeanne
File: docs/guides/comptes-google.md
Diátaxis classification: how-to
Purpose: Dire ce que Jeanne peut faire dans chaque compte Google relié.
Contents:
  - Choisir entre trier, lire et ignorer
  - Changer ce choix dans le classeur
  - Ajouter un compte plus tard
  - Donner à un compte trié son propre dossier
Depends on:
  - README
Related documents:
  - Gérer plusieurs configurations
  - Feuilles du classeur
Priority: Recommended
Status: Split
Transformation:
  Type: Move
  Source:
    - README.md, « Choisir vos comptes Google »
  Target:
    - docs/guides/comptes-google.md
  Reason: Ne concerne que les utilisateurs de plusieurs comptes.
```

Ouvrir par une phrase qui distingue cette page de la suivante : un seul briefing ici, des dossiers séparés là.

#### 10. Gérer plusieurs configurations

```text
Title: Gérer plusieurs configurations
Path: Guides > Adapter Jeanne
File: docs/guides/plusieurs-configurations.md
Diátaxis classification: how-to
Purpose: Ajouter une deuxième Jeanne, étanche, pour une association ou un proche.
Contents:
  - Relier le compte Google dédié
  - Installer et nommer la configuration
  - Nommer la configuration dans chaque tâche programmée
  - Savoir ce qui reste commun
Depends on:
  - Demander et programmer un passage
Related documents:
  - Choisir ses comptes Google
Priority: Optional
Status: Split
Transformation:
  Type: Move
  Source:
    - README.md, « Tenir plusieurs configurations »
  Target:
    - docs/guides/plusieurs-configurations.md
  Reason: Usage avancé qui alourdit l'accueil.
```

#### 11. Gérer ses actions

```text
Title: Gérer ses actions
Path: Guides > Au quotidien
File: docs/guides/gerer-ses-actions.md
Diátaxis classification: how-to
Purpose: Ajouter, avancer et finir une action dans le classeur, ou choisir Trello à la place.
Contents:
  - Ajouter une action depuis son téléphone
  - Changer son état ou sa date
  - Écrire dans la colonne « Notes »
  - Choisir Trello pendant l'installation
  - Déménager ses actions de Trello vers le classeur
Depends on:
  - Votre première journée avec Jeanne
Related documents:
  - Suivre un sujet
  - Feuilles du classeur
Priority: Required
Status: Split
Transformation:
  Type: Move
  Source:
    - README.md, « Retrouver vos actions »
  Target:
    - docs/guides/gerer-ses-actions.md
  Reason: Un geste quotidien mérite sa page, hors de l'installation.
```

Source : le skill `board` et sa fiche `actions.md`. Trello reste en fin de page, car c'est l'option.

#### 12. Débloquer un passage qui s'arrête

```text
Title: Débloquer un passage qui s'arrête
Path: Guides > Résoudre et arrêter
File: docs/guides/debloquer-un-passage.md
Diátaxis classification: how-to
Purpose: Repartir après un refus d'ouverture, sans contourner la protection.
Contents:
  - Le garde-fou ne répond pas
  - Un réglage est faux
  - Le dossier privé est partagé
  - Le dernier passage n'a pas de date utilisable
  - L'installation n'est pas finie
  - Un connecteur est débranché
  - Le passage n'est pas fermé
  - Signaler un bug sans coller de mail
Depends on:
  - Réglages
Related documents:
  - Modes et garde-fou
  - Signaler une faille
Priority: Required
Status: New
```

Sources : les refus de `skills/pass/scripts/open.py`. Donner pour chaque cas ce que Jeanne dit, puis le geste à faire.

#### 13. Arrêter Jeanne

```text
Title: Arrêter Jeanne
Path: Guides > Résoudre et arrêter
File: docs/guides/arreter-jeanne.md
Diátaxis classification: how-to
Purpose: Suspendre Jeanne, ou la retirer et décider de ses données.
Contents:
  - Revenir à blanc
  - Supprimer les tâches programmées
  - Désinstaller le plugin et débrancher les connecteurs
  - Garder ou supprimer dossiers, labels, board et conversations
Depends on:
  - README
Related documents:
  - Ce que Jeanne lit, change et garde
Priority: Required
Status: New
```

#### 14. Réglages

```text
Title: Réglages
Path: Référence
File: docs/reference/reglages.md
Diátaxis classification: reference
Purpose: Décrire chaque ligne de la première feuille du classeur.
Contents:
  - Général : mode, langue, fuseau, agenda
  - Mail : labels, date de départ, sources
  - Noms des états d'une action
  - Pièces et fichiers
  - Noms des feuilles
  - Budget
Depends on:
  - Rien
Related documents:
  - Feuilles du classeur
  - Débloquer un passage qui s'arrête
Priority: Required
Status: New
```

Une table par groupe : nom, valeur attendue, obligatoire ou non, valeur de départ. Les noms doivent être exactement ceux de `SETTINGS`. Regrouper les cinq labels de mail en une ligne si le budget de mots l'exige.

#### 15. Feuilles du classeur

```text
Title: Feuilles du classeur
Path: Référence
File: docs/reference/classeur.md
Diátaxis classification: reference
Purpose: Décrire les colonnes de chaque feuille, et qui les remplit.
Contents:
  - Actions, ou boards avec Trello
  - Index et pièces manquantes
  - Passages et clôtures
  - Flux et mois
  - Thèmes
  - Comptes
Depends on:
  - Réglages
Related documents:
  - Suivre les mois et un budget
  - Ranger par thème
  - Choisir ses comptes Google
Priority: Recommended
Status: New
```

Les noms de feuilles changent avec la langue de l'utilisateur. Donner le nom français et la valeur de départ.

#### 16. Ce que Jeanne lit, change et garde

```text
Title: Ce que Jeanne lit, change et garde
Path: Référence
File: docs/reference/donnees.md
Diátaxis classification: reference
Purpose: Lister les données lues, modifiées et conservées, par service et par moment.
Contents:
  - Ce qu'elle lit à chaque passage
  - Ce qu'elle regarde une seule fois
  - Ce qu'elle crée à l'installation
  - Ce qu'elle change en live
  - Ce qui est gardé : votre Drive, Anthropic, l'auteur
Depends on:
  - Rien
Related documents:
  - Avant d'installer
  - Modes et garde-fou
Priority: Required
Status: New
```

Partir du brouillon approuvé dans l'issue #26 (ce que Jeanne lit, garde et risque). Le mettre à jour : il précède les sujets, qui font ouvrir quelques mails envoyés sur 12 mois. Revérifier les durées de conservation chez Anthropic et garder les liens.

#### 17. Modes et garde-fou

```text
Title: Modes et garde-fou
Path: Référence
File: docs/reference/modes-et-garde-fou.md
Diátaxis classification: reference
Purpose: Dire ce qui est permis et refusé dans chaque mode, et ce que le garde-fou ne voit pas.
Contents:
  - Table des modes
  - Ce qui est toujours refusé
  - Quand le garde-fou s'active
  - Services connus
  - Ce qu'il ne voit pas
Depends on:
  - Rien
Related documents:
  - Avant d'installer
  - Débloquer un passage qui s'arrête
Priority: Required
Status: Merge
Transformation:
  Type: Merge
  Source:
    - README.md, « Fonctionnement » (table des modes)
    - README.md, « Limites du garde-fou »
  Target:
    - docs/reference/modes-et-garde-fou.md
  Reason: Droits et limites sont aujourd'hui à deux endroits éloignés.
```

Ne reprendre que les limites déjà publiées dans le README.

#### 18. Glossaire

```text
Title: Glossaire
Path: Référence
File: docs/glossary.md
Diátaxis classification: reference
Purpose: Fixer les termes du projet dans les deux langues.
Contents:
  - Table des termes
Depends on:
  - Rien
Related documents:
  - Comment Jeanne travaille
Priority: Required
Status: Existing
```

#### 19. Avant d'installer

```text
Title: Avant d'installer
Path: Explications
File: docs/explications/avant-d-installer.md
Diátaxis classification: explanation
Purpose: Aider à décider, en connaissance des risques, si l'on confie ses mails à Jeanne.
Contents:
  - L'essentiel en cinq lignes
  - Lire beaucoup, changer peu : où est le vrai risque
  - Ce que le garde-fou n'empêche pas
  - Vos mails parlent aussi d'autres gens
  - Passages programmés et avertissement d'Anthropic
  - Sans garantie
Depends on:
  - Rien
Related documents:
  - Ce que Jeanne lit, change et garde
  - Arrêter Jeanne
Priority: Required
Status: New
```

Partir du même brouillon que la fiche 16. Les tables de données vont en référence, l'arrêt dans son guide.

#### 20. Comment Jeanne travaille

```text
Title: Comment Jeanne travaille
Path: Explications
File: docs/explications/comment-jeanne-travaille.md
Diátaxis classification: explanation
Purpose: Donner le modèle mental qui rend les briefings prévisibles.
Contents:
  - Le passage et sa fenêtre
  - Une action ou un fait, jamais les deux
  - Sujets et thèmes
  - Pourquoi Jeanne questionne au lieu d'affirmer
  - Pourquoi elle commence à blanc
  - Où vit quoi, dans votre Drive
Depends on:
  - Votre première journée avec Jeanne
Related documents:
  - Glossaire
  - Modes et garde-fou
Priority: Required
Status: Split
Transformation:
  Type: Split
  Source:
    - README.md, « Fonctionnement »
  Target:
    - docs/explications/comment-jeanne-travaille.md
    - docs/reference/modes-et-garde-fou.md
  Reason: La section mêle le modèle mental et la table des droits.
```

#### 21. Contribuer

```text
Title: Contribuer
Path: Contribuer
File: CONTRIBUTING.md
Diátaxis classification: how-to
Purpose: Préparer un clone, modifier le plugin et ouvrir une pull request acceptable.
Contents:
  - Installer les outils
  - Modifier un skill ou un script
  - Ajouter un outil de connecteur au garde-fou, avec son test
  - Contrôler avant de pousser
  - Langues, commits et pull requests
  - Écrire la documentation : type Diátaxis, budget, glossaire
Depends on:
  - Rien
Related documents:
  - Structure du dépôt
  - Publier une version
  - Signaler une faille
Priority: Required
Status: Split
Transformation:
  Type: Move
  Source:
    - README.md, « Développement »
  Target:
    - CONTRIBUTING.md
  Reason: GitHub propose ce fichier aux contributeurs, et le README s'adresse aux utilisateurs.
```

#### 22. Structure du dépôt

```text
Title: Structure du dépôt
Path: Contribuer
File: docs/contribuer/structure-du-depot.md
Diátaxis classification: reference
Purpose: Dire où vit chaque partie du plugin.
Contents:
  - Dossiers de premier niveau
  - Les dix skills et ce qu'ils couvrent
  - Scripts partagés et scripts d'un skill
  - Tests et contrôles
Depends on:
  - Contribuer
Related documents:
  - Glossaire
Priority: Recommended
Status: Split
Transformation:
  Type: Move
  Source:
    - README.md, « Les skills »
    - README.md, « Développement »
  Target:
    - docs/contribuer/structure-du-depot.md
  Reason: La liste des skills sert au contributeur, pas à l'utilisateur.
```

Rester une table de dossiers. Ni schéma ni choix de conception, pour respecter l'ADR-0010 (documentation d'architecture).

#### 23. Publier une version

```text
Title: Publier une version
Path: Contribuer
File: docs/contribuer/publier-une-version.md
Diátaxis classification: how-to
Purpose: Sortir une version avec release-please et son texte de présentation.
Contents:
  - Écrire le texte de présentation
  - Fusionner la pull request de version
  - Vérifier la version, le zip et la marketplace
  - Corriger la version décrite dans le README
Depends on:
  - Contribuer
Related documents:
  - Structure du dépôt
Priority: Recommended
Status: Split
Transformation:
  Type: Move
  Source:
    - README.md, « Versions »
  Target:
    - docs/contribuer/publier-une-version.md
  Reason: Ne concerne que le mainteneur.
```

#### 24. Signaler une faille

```text
Title: Signaler une faille
Path: Contribuer
File: SECURITY.md
Diátaxis classification: how-to
Purpose: Faire parvenir une faille en privé, sans la décrire en public.
Contents:
  - Ce qui compte comme une faille
  - Ouvrir un signalement privé sur GitHub
  - Ce qu'il faut joindre, sans donnée personnelle
  - À quoi s'attendre : tout est lu, sans délai promis
Depends on:
  - Rien
Related documents:
  - Contribuer
  - Modes et garde-fou
Priority: Required
Status: New
```

Suivre la décision de l'issue #27 (retours, bugs et failles).

#### Section retirée

```text
Title: Venir d'un dépôt GitHub
Path: Aucun
File: README.md, « Venir d'un dépôt GitHub »
Diátaxis classification: how-to
Purpose: Déménager un dossier d'avant la version 0.5.0.
Contents:
  - Aucun contenu à écrire
Priority: Recommended
Status: Remove
Transformation:
  Type: Remove
  Source:
    - README.md, « Venir d'un dépôt GitHub »
  Target:
    - docs/releases/v0.5.0/highlights.md, qui décrit déjà la marche à suivre
  Reason: Ne concerne que les installations d'avant la 0.5.0.
```

### Tâches

Une pull request par lot, un commit par page. Pour chaque page : lire la fiche et ses sources, écrire, lancer `mise run lint`, suivre chaque lien, puis créer le commit. Une section ne quitte le README que dans la pull request qui publie sa page.

**Lot 1 : contribuer et signaler**

- [x] Écrire la fiche 24, Signaler une faille.
- [x] Écrire la fiche 21, Contribuer.
- [x] Écrire la fiche 22, Structure du dépôt.
- [x] Écrire la fiche 23, Publier une version.
- [x] Retirer du README les sections déplacées.

**Lot 2 : décider et comprendre**

- [x] Écrire la fiche 16, Ce que Jeanne lit, change et garde.
- [x] Écrire la fiche 17, Modes et garde-fou.
- [x] Écrire la fiche 19, Avant d'installer.
- [x] Écrire la fiche 20, Comment Jeanne travaille.
- [x] Mettre le résumé des risques avant l'installation dans le README.

**Lot 3 : vivre avec Jeanne**

- [x] Écrire la fiche 14, Réglages.
- [x] Écrire la fiche 12, Débloquer un passage qui s'arrête.
- [x] Écrire la fiche 3, Demander et programmer un passage.
- [x] Écrire la fiche 4, Répondre à Jeanne et la corriger.
- [x] Écrire la fiche 11, Gérer ses actions.
- [x] Écrire la fiche 5, Suivre un sujet.
- [x] Écrire la fiche 13, Arrêter Jeanne.

**Lot 4 : adapter Jeanne**

- [ ] Écrire la fiche 15, Feuilles du classeur.
- [ ] Écrire les fiches 6, 7, 8 et 9, un commit chacune.
- [ ] Écrire la fiche 10, facultative.

**Lot 5 : l'accueil**

- [ ] Écrire la fiche 2, Votre première journée avec Jeanne.
- [ ] Récrire le README selon la fiche 1, et retirer la section sur le dépôt GitHub.
- [ ] Vérifier que toute page est au sommaire, et que toute section retirée a sa nouvelle place.
- [ ] Supprimer ce plan.
