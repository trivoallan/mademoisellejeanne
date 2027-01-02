# Section « Débuter », plan de mise en œuvre

> **Pour les agents** : suivez ce plan tâche par tâche, avec `diataxis-documentation:tutorial` et `diataxis-documentation:how-to-guide`. Cochez chaque étape (`- [ ]`) une fois faite.

---

Ce plan est un document de travail : il se supprime avant la fusion. Les titres de section restent ceux du skill `survey`.

**Périmètre** : les six pages du groupe « Débuter », et les liens qui y mènent. La section a été refaite le 2 janvier 2027 (PR 228, « refaire le parcours Commencer »). Ce plan corrige ce qui ne suit pas Jeanne 0.16.0. Il retire aussi « Qui fait quoi autour de Jeanne », décision de Tristan du même jour.

## Project Summary

- **But** : une assistante personnelle, faite de consignes qu'un assistant d'IA suit. Elle trie les courriels, suit les affaires et classe les papiers.
- **Lecteur de la section** : quelqu'un qui hésite, puis qui installe. Il connaît Claude et Google Drive, pas les plugins.
- **Premier succès** : une boîte plus légère, avec Gmail seul.
- **Deuxième succès** : un premier topo d'observation, avec les cinq connecteurs.
- **Ensuite** : il laisse Jeanne agir, s'il le veut et quand il le veut.

## System Architecture Summary

```mermaid
flowchart TD
    subgraph site [Site]
      accueil[Accueil] --> vue[Ce que Jeanne sait faire]
      vue --> risques[Les risques à connaître]
      vue --> guide[Accueillir Jeanne]
      roles[Qui fait quoi] -. aucun lien n'y mène .- vue
    end
    subgraph claude [Conversation avec Claude]
      guide --> welcome["« Bonjour Jeanne » : skill welcome"]
      welcome --> declutter[Un expéditeur archivé : skill declutter]
      declutter -->|maintenant ou un autre jour| setup["« on s'installe » : skill setup"]
      setup --> pass[Premier topo d'observation : skill pass]
      pass --> fin[Message de fin : revenir, corriger, laisser agir]
    end
    subgraph google [Compte Google du lecteur]
      gmail[Gmail]
      drive[Dossier privé, classeur, papiers]
    end
    welcome --> gmail
    declutter --> gmail
    setup --> drive
    pass --> drive
    fin -->|le lecteur écrit agir| drive
```

Le garde-fou est un programme à part. Claude le fait tourner dans certaines conversations seulement, et Jeanne ne le constate qu'à l'ouverture d'un topo.

## Toolchain Detection

| Sujet | Constat |
| --- | --- |
| Site | Starlight, dans `site/`. Les pages sont du Markdown sans frontmatter, dans `docs/` |
| Menu | `site/astro.config.mjs`, constante `START`. Un tutoriel y entre seul, par nom de fichier |
| Liens | Un fichier absent fait échouer la construction. Une ancre fausse, non |
| Contrôles | `mise run check` : tests, Vale, site, ADR |
| Règles | 400 mots par page, 25 par phrase, deux encarts au plus, un dialogue par guide |
| Histoires | Le guide d'installation suit le cambrioleur, les tutoriels les trois frères (ADR-0031, des histoires qui se tiennent) |
| Skills | Dans `plugin/skills/`, en anglais. Ce sont eux qui disent ce que le lecteur verra |

## Existing Documentation

### Catalogue

Les mots sont comptés avec `wc`. Vale, qui fait foi, en compte un peu moins.

```text
File: docs/explications/qui-fait-quoi.md (368 mots)
Purpose: dire qui fait quoi entre vous, Claude, Jeanne et Google
Classification: explanation

File: docs/explications/avant-d-installer.md (467 mots)
Purpose: dire les risques avant d'installer
Classification: explanation

File: docs/guides/installer-jeanne.md (292 mots)
Purpose: brancher Gmail, ajouter le plugin, le tenir à jour
Classification: how-to

File: docs/tutoriel/premier-bonjour.md (390 mots)
Purpose: alléger sa boîte avec Jeanne, en une conversation
Classification: tutorial

File: docs/tutoriel/premier-topo.md (458 mots)
Purpose: installer la suite, lire un topo, y répondre
Classification: tutorial

File: docs/guides/laisser-jeanne-agir.md (292 mots)
Purpose: passer d'observer à agir, et en revenir
Classification: how-to
```

### Ce qui tient

À part « Qui fait quoi », l'ordre des pages, leurs titres et leur type sont bons. Le lecteur peut s'arrêter après chacune.

### Défauts, du plus gênant au moins gênant

1. **Le premier bonjour passe sous silence le piège de Gmail.** Son exemple compte « plusieurs centaines » de courriels. Sans le tri par date puis un second clic, 50 conversations seulement partent (`declutter`, étape 5).
2. **Le premier topo tait le regard le plus large.** Jeanne demande à voir, une seule fois, douze mois de courriels et de rendez-vous, et les noms de tout le Drive (`setup`, étape 5). Le tutoriel fait répondre « ok » sans le dire, ni dire qu'on peut refuser.
3. **Le premier bonjour suppose un gros expéditeur.** Jeanne propose d'abord une échéance du jour ou du lendemain, si elle en voit une (`welcome`, étape 4). La leçon n'a alors plus de suite.
4. **Une condition invérifiable.** « Laisser Jeanne agir » dit « si son garde-fou ne tourne pas chez vous », sans dire comment le savoir.
5. **Les questions ne sont pas décrites comme elles arrivent.** Elles viennent sur des cartes, et l'une propose des thèmes (`pass`, étape 7). Le tutoriel n'en dit rien.
6. **Les rappels sont à l'ancienne.** Les deux tutoriels font recopier une phrase dans l'agenda. Jeanne donne maintenant un lien qui remplit le rappel (ADR-0032, des messages autoporteurs).
7. **« Qui fait quoi » est orpheline.** Aucune page n'y mène, hors du menu. Or l'accueil envoie le lecteur dans le groupe suivant.
8. **Un lien périmé.** Dans « S'adapter à vous », « l'installation complète » mène à « Accueillir Jeanne », qui ne la contient plus.
9. **Deux « premiers topos ».** Le tutoriel et une section de « Laisser Jeanne agir » portent ce nom, pour deux moments différents.
10. **Le garde-fou arrive trop tôt.** « Accueillir Jeanne » en parle parmi les prérequis. Il ne demande rien au lecteur à ce stade, et la page des risques l'explique déjà.
11. **Une page dépasse 400 mots** : les risques, avec environ 450 mots selon Vale. Le premier topo est juste en dessous, donc tout ajout demande une coupe.

Un doute, aussi : avant même de se présenter, Jeanne cherche son classeur ou lit les noms des labels. Claude peut donc demander son accord dès « Bonjour Jeanne ». Le tutoriel ne l'annonce qu'à l'étape 2. Personne ne l'a observé hors du mode Auto.

## Documentation Architecture

### Vision

Une personne qui hésite comprend ce qu'elle confie et à qui. Elle installe, allège sa boîte, puis lit son premier topo. À chaque étape, l'écran ressemble à la page.

### Navigation

Les sept groupes du menu gardent leur nom. « Débuter » s'ouvre sur la vue d'ensemble, rebaptisée « Qui est Jeanne ? », qui quitte « Ce que Jeanne sait faire ».

```text
Section: Débuter
Purpose: mener de la première question au moment où Jeanne agit
Contains: qui est Jeanne, les risques, l'installation, deux leçons, le passage à l'action
Excludes: le détail des capacités, l'usage quotidien, le détail des outils et des données
```

### Parcours d'apprentissage

| Étape | Page | Ce que le lecteur obtient |
| --- | --- | --- |
| Comprendre | Qui est Jeanne ? | Il sait ce qu'elle fait, et qui lit ses courriels |
| Décider | Les risques à connaître | Il accepte les risques, ou renonce |
| Installer | Accueillir Jeanne | Le plugin est là |
| Premier succès | Votre premier bonjour | Un expéditeur a quitté sa boîte |
| Deuxième succès | Votre premier topo | Il a lu un topo et répondu à une question |
| Confier | Laisser Jeanne agir | Jeanne change ce qu'elle annonce |

Le menu et le bouton de l'accueil mènent maintenant à la même première page.

### Tâches

```text
Task group: Installer
User goal: avoir Jeanne dans Claude, et la garder à jour
Likely documents: Accueillir Jeanne
Related reference: aucune
Related explanation: Les risques à connaître

Task group: Confier
User goal: laisser Jeanne agir, ou revenir en arrière
Likely documents: Laisser Jeanne agir
Related reference: Modes et garde-fou
Related explanation: Comment Jeanne travaille
```

### Concepts

Trois idées suffisent : qui fait quoi, des consignes plus que des verrous, observer avant d'agir. Chacune a déjà sa page. Le garde-fou n'en est pas une quatrième : il ne compte qu'au moment de laisser agir.

### Référence et contributeurs

Rien à créer. Les pages renvoient à « Ce que Jeanne lit, change et garde » et à « Modes et garde-fou ». `docs/contribuer/` ne change pas.

### Ce qui change

| Action | Pages |
| --- | --- |
| Corriger | Votre premier bonjour, Votre premier topo, Laisser Jeanne agir |
| Raccourcir | Accueillir Jeanne, Les risques à connaître |
| Relier | Le premier topo, depuis « S'adapter à vous » |
| Répartir, puis supprimer | Qui fait quoi : les rôles dans « Qui est Jeanne ? », le trajet dans « Comment Jeanne travaille » |
| Renommer et déplacer dans le menu | Ce que Jeanne sait faire, qui devient « Qui est Jeanne ? » |

**Écarté :**

- **Une page de plus**, pour les mises à jour ou pour le sommaire de la section. Le plan précédent l'a déjà jugée inutile.
- **Un conseil sur les limites d'usage de Claude.** L'essai sur un compte gratuit n'est pas fini.

## Documentation Plan

### Hiérarchie

```text
Débuter
  - Qui est Jeanne ? (ex « Ce que Jeanne sait faire »)
  - Les risques à connaître
  - Accueillir Jeanne
  - Votre premier bonjour
  - Votre premier topo
  - Laisser Jeanne agir
```

### Pages

```text
Title: Qui est Jeanne ?
Path: Débuter, 1
File: docs/explications/ce-que-jeanne-sait-faire.md
Diátaxis classification: explanation
Purpose: dire ce que Jeanne fait, et avec qui elle travaille
Contents:
  - les six cartes
  - Avec qui elle travaille : le schéma et le rôle de chacun
  - les risques, puis le bouton « Accueillir Jeanne »
Depends on:
  - rien
Related documents:
  - Les risques à connaître
Priority: Required
Status: Merge
Transformation:
  Type: Merge
  Source:
    - docs/explications/ce-que-jeanne-sait-faire.md
    - docs/explications/qui-fait-quoi.md
  Target:
    - docs/explications/ce-que-jeanne-sait-faire.md
  Reason: aucune page ne menait aux rôles, et l'accueil mène ici
```

```text
Title: Comment Jeanne travaille
Path: Comprendre
File: docs/explications/comment-jeanne-travaille.md
Diátaxis classification: explanation
Purpose: expliquer sa méthode
Contents:
  - les sections actuelles
  - Le trajet d'un courriel : le schéma, et trois phrases au plus
Depends on:
  - Qui est Jeanne ?
Related documents:
  - Affaires, actions et papiers
Priority: Required
Status: Merge
Transformation:
  Type: Merge
  Source:
    - docs/explications/qui-fait-quoi.md
  Target:
    - docs/explications/comment-jeanne-travaille.md
  Reason: le schéma montre Jeanne au travail
```

```text
Title: Les risques à connaître
Path: Débuter, 2
File: docs/explications/avant-d-installer.md
Diátaxis classification: explanation
Purpose: laisser le lecteur décider en connaissant les risques
Contents:
  - les sections actuelles
  - la section sur le topo programmé, raccourcie
Depends on:
  - Qui est Jeanne ?
Related documents:
  - Accueillir Jeanne
  - Modes et garde-fou
Priority: Required
Status: Rewrite
Transformation:
  Type: Rewrite
  Source:
    - docs/explications/avant-d-installer.md
  Target:
    - docs/explications/avant-d-installer.md
  Reason: la page dépasse 400 mots et redit le guide des topos programmés
```

```text
Title: Accueillir Jeanne
Path: Débuter, 3
File: docs/guides/installer-jeanne.md
Diátaxis classification: how-to
Purpose: mettre Jeanne dans Claude, et la tenir à jour
Contents:
  - Ce qu'il vous faut, sans le garde-fou
  - 1. Brancher Gmail
  - 2. Ajouter le plugin
  - 3. Faire connaissance
  - Mettre à jour
Depends on:
  - Les risques à connaître
Related documents:
  - Votre premier bonjour
Priority: Required
Status: Rewrite
Transformation:
  Type: Rewrite
  Source:
    - docs/guides/installer-jeanne.md
  Target:
    - docs/guides/installer-jeanne.md
  Reason: le garde-fou ne demande rien au lecteur à ce stade
```

```text
Title: Votre premier bonjour
Path: Débuter, 4
File: docs/tutoriel/premier-bonjour.md
Diátaxis classification: tutorial
Purpose: alléger sa boîte avec Jeanne, en une conversation
Contents:
  - Avant de commencer
  - 1. Dites bonjour
  - 2. Laissez-la regarder
  - 3. Allégez votre boîte
  - 4. Retrouvez vos courriels
  - Arrêtez-vous là, ou continuez
Depends on:
  - Accueillir Jeanne
Related documents:
  - Faire le Grand Tri
  - Votre premier topo
Priority: Required
Status: Rewrite
Transformation:
  Type: Rewrite
  Source:
    - docs/tutoriel/premier-bonjour.md
  Target:
    - docs/tutoriel/premier-bonjour.md
  Reason: trois moments diffèrent de ce que Jeanne fait
```

```text
Title: Votre premier topo
Path: Débuter, 5
File: docs/tutoriel/premier-topo.md
Diátaxis classification: tutorial
Purpose: installer la suite, puis lire un topo et y répondre
Contents:
  - Avant de commencer
  - 1. Demandez-lui de s'installer
  - 2. Vérifiez les quatre réglages
  - 3. Regardez ce qu'elle a créé
  - 4. Lisez votre premier topo
  - 5. Répondez à une question
  - Demain
Depends on:
  - Votre premier bonjour
Related documents:
  - Partir d'un dossier déjà rempli
  - Répondre à Jeanne et la corriger
  - Laisser Jeanne agir
Priority: Required
Status: Rewrite
Transformation:
  Type: Rewrite
  Source:
    - docs/tutoriel/premier-topo.md
  Target:
    - docs/tutoriel/premier-topo.md
  Reason: la page tait un accord important, et ne décrit pas les cartes
```

```text
Title: Laisser Jeanne agir
Path: Débuter, 6
File: docs/guides/laisser-jeanne-agir.md
Diátaxis classification: how-to
Purpose: passer d'observer à agir, et en revenir
Contents:
  - La laisser agir, avec le moyen de savoir si le garde-fou tourne
  - Le premier topo où elle agit
  - Revenir en arrière
Depends on:
  - Votre premier topo
Related documents:
  - Modes et garde-fou
Priority: Required
Status: Rewrite
Transformation:
  Type: Rewrite
  Source:
    - docs/guides/laisser-jeanne-agir.md
  Target:
    - docs/guides/laisser-jeanne-agir.md
  Reason: une condition est invérifiable, et un titre prête à confusion
```

### Tâches, dans l'ordre

Avant d'écrire, lisez `.claude/brand-voice-guidelines.md`. Un commit par tâche, en français, comme `docs: ...`. Les phrases proposées sont à ajuster, les faits non.

#### Tâche 1 : « Votre premier bonjour »

- [ ] Relisez les étapes 1 à 6 de `welcome` et l'étape 5 de `declutter`.
- [ ] Étape 1 : déplacez-y la phrase sur l'accord de Claude. « Claude peut vous demander son propre accord, dès maintenant ou plus tard : c'est normal. »
- [ ] Étape 2 : prévoyez l'échéance. « Si une échéance tombe aujourd'hui ou demain, elle en parle d'abord. Répondez-lui, puis écrivez « on allège ma boîte ». »
- [ ] Étape 3 : remplacez le premier point de la liste par deux gestes. D'abord, trier par « Les plus récents ». Ensuite, cocher la case du haut, puis cliquer sur la ligne qui propose de sélectionner toutes les conversations. Dites pourquoi : sans ce second clic, 50 seulement partent.
- [ ] Étape 3 : ajoutez que Jeanne dit ensuite comment se désabonner, et que rien n'y oblige.
- [ ] Fin : remplacez la ligne à copier par le lien de rappel que Jeanne donne. Gardez les mots à écrire ce jour-là : « Bonjour Jeanne, on s'installe ».
- [ ] Restez sous 400 mots.

#### Tâche 2 : « Votre premier topo »

- [ ] Relisez les étapes 1 à 6 de `setup`, et « Ask the questions » dans `pass`.
- [ ] Étape 2 : ajoutez une phrase. « Vos papiers ont déjà un dossier ? [Donnez-lui son lien](../guides/dossier-existant.md) maintenant. »
- [ ] Étape 4 : dites ce que couvre l'accord. « Une seule fois, elle propose de regarder plus large : douze mois de courriels et de rendez-vous, et les noms des fichiers de votre Drive. Vous pouvez refuser cette partie. » Ajoutez un lien vers `../reference/donnees.md#ce-quelle-regarde-une-seule-fois`.
- [ ] Étape 5 : dites que les questions arrivent sur des cartes, où l'on choisit ou écrit sa réponse. L'une peut proposer des thèmes, comme « Maison ».
- [ ] Étape 5 : annoncez le message de fin. Il dit comment revenir, la corriger et la laisser agir. Rien n'est à faire le jour même.
- [ ] « Demain » : remplacez le rappel à écrire soi-même par le lien que Jeanne donne.
- [ ] Retirez l'échange sur le ramoneur, mais gardez le lien vers « Suivre une affaire ».
- [ ] Restez sous 400 mots, sans toucher au topo des trois frères.

#### Tâche 3 : « Laisser Jeanne agir »

- [ ] Étape 2 de la liste : donnez le moyen de savoir. « Après un topo, demandez-lui : « ton garde-fou tourne-t-il ? » » Jeanne ne le sait qu'une fois un topo ouvert.
- [ ] Renommez « Le premier topo » en « Le premier topo où elle agit ».
- [ ] Corrigez l'ancre dans `docs/guides/programmer-un-topo.md` : `#le-premier-topo-où-elle-agit`. La construction ne vérifie pas les ancres.

#### Tâche 4 : « Accueillir Jeanne »

- [ ] Retirez le paragraphe sur le garde-fou, sous « Ce qu'il vous faut ».
- [ ] Ne touchez pas aux étapes du plugin, réécrites le 2 janvier 2027.

#### Tâche 5 : les risques et les liens

- [ ] Dans `docs/explications/avant-d-installer.md`, raccourcissez « Un topo programmé travaille sans vous » : gardez que personne n'est là pour l'arrêter, l'avis d'Anthropic, votre responsabilité, et un lien vers `../guides/programmer-un-topo.md`.
- [ ] N'enlevez aucun autre risque. Si la page reste au-dessus de 400 mots, acceptez l'avertissement de Vale.
- [ ] Dans `docs/explications/fonctions-adaptation.md`, faites mener « L'installation complète » à `../tutoriel/premier-topo.md`.

#### Tâche 6 : « Qui est Jeanne ? »

- [ ] Renommez la page `ce-que-jeanne-sait-faire.md`, sans changer son adresse.
- [ ] Après les six cartes, ajoutez « Avec qui elle travaille » : le schéma, le rôle de chacun, les deux services en option. Gardez que l'auteur ne reçoit rien et que tout reste à l'utilisateur.
- [ ] Dans `comment-jeanne-travaille.md`, ajoutez « Le trajet d'un courriel » et son schéma.
- [ ] Supprimez `qui-fait-quoi.md`. Ses deux schémas restent.
- [ ] Dans `site/astro.config.mjs`, mettez la page en tête de `START` et retirez-la de `FEATURES`, avec son libellé « Vue d'ensemble ». Redirigez `/explications/qui-fait-quoi` vers elle.
- [ ] Cherchez `qui-fait-quoi` et « Vue d'ensemble » partout, tests compris.

#### Tâche 7 : vérifier

- [ ] `mise run check` passe.
- [ ] Ouvrez le site construit : six pages dans « Débuter », et les deux ancres et la redirection de ce plan mènent au bon endroit.
- [ ] Lisez chaque tutoriel à côté de son skill : chaque message de Jeanne y est annoncé, dans le même ordre.
- [ ] Supprimez `docs/diataxis/`.

### Ce que ce plan ne prouve pas

Les écarts viennent de la lecture des skills. Un essai sur un compte neuf a montré que l'installation aboutit et que les questions viennent sur des cartes. Personne n'a encore suivi ces pages pas à pas.
