# Section « Commencer » Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use diataxis:subagent-driven-development (recommended) or diataxis:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

---

Ce plan est un document de travail : il se supprime avant la fusion. Les deux skills ci-dessus n'existent pas dans le plugin installé. Employez `diataxis-documentation:tutorial` et `diataxis-documentation:how-to-guide`. Les titres de section restent ceux du skill `survey`.

**Périmètre** : les six pages du groupe « Commencer », plus la page où mène le bouton de l'accueil. Le reste du site n'est pas revu.

## Project Summary

- **But** : une assistante personnelle, faite de consignes que Claude suit. Elle trie les courriels, suit les affaires et classe les papiers.
- **Lecteur de la section** : quelqu'un qui hésite, puis qui installe. Il connaît Claude et Google Drive, pas les plugins.
- **Premier soulagement** : Gmail seul, le plugin et un « ok » suffisent.
- **Suite, facultative** : les quatre autres connecteurs, les dossiers, le classeur, puis le premier topo d'observation.
- **Plus tard** : le lecteur laisse Jeanne agir, après quelques comptes rendus justes.

## System Architecture Summary

```mermaid
flowchart TD
    accueil[Accueil : « Entrez ! »] --> vue[Ce que Jeanne sait faire]
    vue -. aucun lien .-> risques[Avant d'installer]
    risques --> plugin[Connecteur Gmail et plugin]
    plugin --> bonjour["« Bonjour Jeanne » : skill welcome"]
    bonjour --> allege[Une chose allégée : skill declutter]
    allege -->|un autre jour| retour["« Installe mademoisellejeanne »"]
    allege -->|maintenant| setup[Skill setup : dossiers et classeur]
    retour --> setup
    setup --> topo[Premier topo, mode observer : skill pass]
    topo --> agir[L'utilisateur écrit agir]
```

Deux coupures comptent pour la documentation :

- `welcome` finit par un au revoir. L'installation complète est proposée une fois, pour maintenant ou un autre jour.
- `setup` s'arrête s'il manque un des cinq connecteurs Google, puis demande un premier « ok » avant de lire quoi que ce soit.

## Toolchain Detection

| Sujet | Constat |
| --- | --- |
| Site | Starlight, dans `site/`. Les pages sont du Markdown sans frontmatter, dans `docs/` |
| Menu | `site/astro.config.mjs`, constantes `START` et `FEATURES`. Le tutoriel y entre seul, par nom de fichier |
| Liens | Un fichier absent fait échouer la construction. Une ancre fausse, non |
| Contrôles | `mise run check` : tests, Vale, site, ADR |
| Règles | 400 mots, 25 mots par phrase, deux encarts au plus, un dialogue par guide |
| Exemples | « Installer Jeanne » suit le cambrioleur, le tutoriel les trois frères (ADR-0029, des exemples qui racontent une histoire) |

## Existing Documentation

### Catalogue

```text
File: docs/explications/qui-fait-quoi.md
Purpose: dire qui fait quoi entre vous, Claude, Jeanne et Google
Classification: explanation

File: docs/explications/jeanne-en-situation.md
Purpose: montrer six problèmes et ce que Jeanne en dit
Classification: explanation (vitrine)

File: docs/explications/avant-d-installer.md
Purpose: dire les risques avant d'installer
Classification: explanation

File: docs/guides/installer-jeanne.md
Purpose: brancher, ajouter le plugin, puis raconter la première conversation
Classification: Mixed (guide, puis début du tutoriel)

File: docs/tutoriel/premiere-journee.md
Purpose: accompagner du bonjour au premier topo
Classification: tutorial

File: docs/guides/laisser-jeanne-agir.md
Purpose: passer d'observer à agir, et en revenir
Classification: how-to
```

### Défauts, du plus gênant au moins gênant

1. **Le lecteur dit bonjour deux fois.** Le guide raconte le bonjour et l'installation, puis envoie au tutoriel, qui recommence au bonjour. Or Jeanne, déjà installée, ne se présente plus : elle propose un topo. Les étapes 1 et 2 du tutoriel ne correspondent plus à l'écran.
2. **Le tutoriel saute deux moments.** Il ne dit pas de brancher les quatre autres connecteurs, et `setup` s'arrête sans eux. Il oublie aussi l'accord demandé avant les réglages.
3. **Le tutoriel ne parle pas du mode Auto.** L'avertissement n'est que dans le guide et dans « Avant d'installer ».
4. **Rien ne mène de la visite à l'installation.** Le bouton de l'accueil ouvre « Ce que Jeanne sait faire », qui n'a aucun lien vers la section.
5. **Le tutoriel est trop long** : environ 540 mots pour 400, parce qu'il enseigne deux choses, alléger sa boîte et lire un topo.
6. **« Jeanne en situation » n'aide pas à commencer.** C'est une vitrine, entre les rôles et les risques.
7. **Un fait est écrit deux fois** : reprendre une installation interrompue est aussi dans « Débloquer Jeanne ».
8. **Le guide parle du compte Claude gratuit**, que le guide de voix demande de taire avant un essai réussi.

## Documentation Architecture

### Vision

Une personne qui hésite comprend ce qu'elle confie et à qui. Elle installe, sort soulagée de sa première conversation, puis lit son premier topo sans surprise.

### Navigation

Les sept groupes du menu restent. Seul « Commencer » change, et cède une page à « Ce que Jeanne sait faire ».

```text
Section: Commencer
Purpose: mener de la première question au moment où Jeanne agit
Contains: les rôles, les risques, l'installation, deux leçons, le passage à l'action
Excludes: la vitrine, l'usage quotidien, le détail des outils et des données

Section: Ce que Jeanne sait faire
Purpose: montrer, à qui hésite, ce que Jeanne apporte
Contains: la vue d'ensemble, les six familles, « Jeanne en situation »
Excludes: les consignes
```

### Parcours d'apprentissage

| Étape | Page | Ce que le lecteur obtient |
| --- | --- | --- |
| Comprendre | Qui fait quoi autour de Jeanne | Il sait qui lit ses courriels |
| Décider | Avant d'installer | Il accepte les risques, ou renonce |
| Installer | Installer Jeanne | Le plugin est là |
| Premier succès | Votre premier bonjour | Sa boîte est plus légère |
| Deuxième succès | Votre premier topo | Il a lu un topo et répondu à une question |
| Confier | Laisser Jeanne agir | Jeanne change ce qu'elle annonce |

Le lecteur peut s'arrêter après chaque page. C'est aussi ce que Jeanne lui dit.

### Tâches

```text
Task group: Installer
User goal: avoir Jeanne dans Claude, et la garder à jour
Likely documents: Installer Jeanne
Related reference: aucune
Related explanation: Avant d'installer

Task group: Confier
User goal: laisser Jeanne agir, ou revenir en arrière
Likely documents: Laisser Jeanne agir
Related reference: Modes et outils à bloquer
Related explanation: Comment Jeanne travaille
```

### Concepts

Trois idées suffisent ici : qui fait quoi, des consignes et non des verrous, observer avant d'agir. Chacune a déjà sa page. La fenêtre d'un topo, les affaires et les thèmes restent dans « Comprendre ».

### Référence et contributeurs

Rien à créer. Les pages de la section renvoient à « Ce que Jeanne lit, change et garde » et à « Modes et outils à bloquer ». `docs/contribuer/` ne change pas.

### Ce qui change

| Action | Pages |
| --- | --- |
| Garder | Qui fait quoi, Avant d'installer, Laisser Jeanne agir |
| Raccourcir | Installer Jeanne |
| Couper en deux | Votre première journée avec Jeanne |
| Déplacer dans le menu | Jeanne en situation |
| Compléter d'une phrase | Ce que Jeanne sait faire |

Écarté : une page à part pour les mises à jour. Trois phrases suffisent, dans le guide.

## Documentation Plan

### Hiérarchie

```text
Commencer
  - Qui fait quoi autour de Jeanne
  - Avant d'installer
  - Installer Jeanne
  - Votre premier bonjour (nouveau)
  - Votre premier topo (ex « Votre première journée avec Jeanne »)
  - Laisser Jeanne agir
Ce que Jeanne sait faire
  - Vue d'ensemble
  - les six familles, inchangées
  - Jeanne en situation (déplacée)
```

### Pages

```text
Title: Qui fait quoi autour de Jeanne
Path: Commencer, 1
File: docs/explications/qui-fait-quoi.md
Diátaxis classification: explanation
Purpose: dire qui lit, qui décide et où restent les papiers
Contents:
  - Le rôle de chacun
  - Le trajet d'un courriel
Depends on:
  - rien
Related documents:
  - Avant d'installer
Priority: Required
Status: Existing
```

```text
Title: Avant d'installer
Path: Commencer, 2
File: docs/explications/avant-d-installer.md
Diátaxis classification: explanation
Purpose: laisser le lecteur décider en connaissant les risques
Contents:
  - inchangé
Depends on:
  - Qui fait quoi autour de Jeanne
Related documents:
  - Installer Jeanne
  - Modes et outils à bloquer
Priority: Required
Status: Existing
```

```text
Title: Installer Jeanne
Path: Commencer, 3
File: docs/guides/installer-jeanne.md
Diátaxis classification: how-to
Purpose: mettre Jeanne dans Claude, et la tenir à jour
Contents:
  - Ce qu'il vous faut
  - 1. Brancher Gmail
  - 2. Ajouter le plugin
  - 3. Ouvrir une conversation neuve
  - Mettre à jour
Depends on:
  - Avant d'installer
Related documents:
  - Votre premier bonjour
Priority: Required
Status: Rewrite
Transformation:
  Type: Split
  Source:
    - docs/guides/installer-jeanne.md
  Target:
    - docs/guides/installer-jeanne.md
    - docs/tutoriel/premier-bonjour.md
    - docs/tutoriel/premier-topo.md
  Reason: le guide raconte la leçon, et le lecteur la vit deux fois
```

```text
Title: Votre premier bonjour
Path: Commencer, 4
File: docs/tutoriel/premier-bonjour.md
Diátaxis classification: tutorial
Purpose: alléger sa boîte avec Jeanne, en une conversation
Contents:
  - Avant de commencer
  - 1. Dites bonjour
  - 2. Laissez-la regarder
  - 3. Allégez une chose
  - 4. Vérifiez dans Gmail
  - Arrêtez-vous là, ou continuez
Depends on:
  - Installer Jeanne
Related documents:
  - Faire le Grand Tri
  - Votre premier topo
Priority: Required
Status: New
Transformation:
  Type: Split
  Source:
    - docs/tutoriel/premiere-journee.md
    - docs/guides/installer-jeanne.md
  Target:
    - docs/tutoriel/premier-bonjour.md
  Reason: une leçon par page, et Gmail suffit pour celle-ci
```

```text
Title: Votre premier topo
Path: Commencer, 5
File: docs/tutoriel/premier-topo.md
Diátaxis classification: tutorial
Purpose: installer la suite, puis lire un topo et y répondre
Contents:
  - Avant de commencer
  - 1. Demandez l'installation
  - 2. Vérifiez les quatre réglages
  - 3. Regardez ce qu'elle a créé
  - 4. Lisez votre premier topo
  - 5. Répondez à une question
  - Demain
Depends on:
  - Votre premier bonjour
Related documents:
  - Répondre à Jeanne et la corriger
  - Laisser Jeanne agir
Priority: Required
Status: Split
Transformation:
  Type: Split
  Source:
    - docs/tutoriel/premiere-journee.md
  Target:
    - docs/tutoriel/premier-topo.md
  Reason: la page dépasse 400 mots et saute les connecteurs manquants
```

```text
Title: Laisser Jeanne agir
Path: Commencer, 6
File: docs/guides/laisser-jeanne-agir.md
Diátaxis classification: how-to
Purpose: passer d'observer à agir, et en revenir
Contents:
  - inchangé
Depends on:
  - Votre premier topo
Related documents:
  - Modes et outils à bloquer
Priority: Required
Status: Existing
```

```text
Title: Jeanne en situation
Path: Ce que Jeanne sait faire, dernière
File: docs/explications/jeanne-en-situation.md
Diátaxis classification: explanation
Purpose: montrer Jeanne devant six problèmes concrets
Contents:
  - inchangé
Depends on:
  - Ce que Jeanne sait faire
Related documents:
  - Avant d'installer
Priority: Recommended
Status: Existing
Transformation:
  Type: Move
  Source:
    - docs/explications/jeanne-en-situation.md
  Target:
    - docs/explications/jeanne-en-situation.md
  Reason: c'est une vitrine, seule sa place dans le menu change
```

```text
Title: Ce que Jeanne sait faire
Path: Ce que Jeanne sait faire, Vue d'ensemble
File: docs/explications/ce-que-jeanne-sait-faire.md
Diátaxis classification: explanation
Purpose: résumer les six familles, et ouvrir la voie vers l'installation
Contents:
  - la liste, inchangée
  - une phrase vers « Avant d'installer » et « Installer Jeanne »
Depends on:
  - rien
Related documents:
  - Avant d'installer
Priority: Required
Status: Existing
```

### Tâches, dans l'ordre

Avant d'écrire, lisez le guide de voix, `.claude/brand-voice-guidelines.md`, et l'ADR-0029. Un commit par tâche, en français, comme `docs: ...`.

#### Tâche 1 : « Votre premier bonjour »

- [ ] Lisez `skills/welcome/SKILL.md` et `skills/declutter/SKILL.md` : chaque étape doit montrer ce que Jeanne dit vraiment.
- [ ] Créez `docs/tutoriel/premier-bonjour.md`. Prérequis : Gmail branché, le plugin ajouté, un ordinateur.
- [ ] Déplacez-y l'encart du guide sur le mode Auto. C'est le seul encart de la page.
- [ ] Dites que Claude peut demander son propre accord pendant qu'elle regarde, et que c'est normal.
- [ ] Prévoyez le cas d'une boîte calme : Jeanne le dit, et la leçon finit là.
- [ ] Finissez par la phrase à copier dans son agenda : « Ouvrir Claude et écrire : Bonjour Jeanne, on s'installe ».
- [ ] Inventez une réplique de l'histoire des trois frères, sans contredire le topo de l'autre leçon.

#### Tâche 2 : « Votre premier topo »

- [ ] Renommez avec `git mv docs/tutoriel/premiere-journee.md docs/tutoriel/premier-topo.md`, puis changez le titre.
- [ ] Ajoutez la redirection dans `site/astro.config.mjs` :

```js
'/tutoriel/premiere-journee': `${base}tutoriel/premier-topo/`,
```

- [ ] Prérequis : les cinq connecteurs Google, avec le lien `https://claude.ai/customize/connectors`.
- [ ] Étape 1 : une conversation neuve, « installe mademoisellejeanne », ce qu'elle annonce lire, puis « ok ».
- [ ] Gardez les étapes 2 à 5 d'aujourd'hui, et le topo des trois frères.
- [ ] Retirez l'étape « Demandez où en est une affaire ». « Suivre une affaire » en parle déjà. Vérifiez que la réplique du ramoneur ne manque à aucune autre page.
- [ ] Remplacez la liste « La suite » par deux liens, placés dans les phrases de « Demain ».

#### Tâche 3 : « Installer Jeanne »

- [ ] Retirez « 3. Dire bonjour », « 4. Installer la suite » et la phrase sur l'installation interrompue.
- [ ] Étape 1 : Gmail seul. Les quatre autres connecteurs passent dans « Votre premier topo ».
- [ ] Nouvelle étape 3 : ouvrir une conversation neuve, puis suivre « Votre premier bonjour ». Une phrase pour qui veut aller droit au but : « installe mademoisellejeanne ».
- [ ] Gardez un dialogue, qu'un test exige. La réplique du petit secrétaire convient à l'étape 3.
- [ ] Retirez la mention du compte gratuit : « un compte Claude » suffit.

#### Tâche 4 : le menu et l'entrée

- [ ] Dans `site/astro.config.mjs`, passez `jeanne-en-situation` de `START` à la fin de `FEATURES`.
- [ ] À la fin de « Ce que Jeanne sait faire », ajoutez une phrase, à ajuster : « Si elle vous tente, lisez [ce que vous lui confiez](avant-d-installer.md), puis [installez-la](../guides/installer-jeanne.md). »
- [ ] Ne touchez pas à l'accueil.

#### Tâche 5 : vérifier

- [ ] `grep -rn premiere-journee docs site/src README.md skills` ne rend rien.
- [ ] `mise run check` passe.
- [ ] Ouvrez le site construit : six pages dans « Commencer », et l'ancienne adresse du tutoriel redirige.
- [ ] Suivez les pages dans l'ordre : aucune étape n'est demandée deux fois.
- [ ] Supprimez `docs/diataxis/`.

### Ce que ce plan ne prouve pas

Les écarts entre les pages et Jeanne viennent de la lecture des skills. Aucune nouvelle installation n'a été jouée. Personne n'a encore suivi le tutoriel chez soi.
