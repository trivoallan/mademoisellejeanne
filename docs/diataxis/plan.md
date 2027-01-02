# Documentation de Jeanne, plan de mise en œuvre

> **Pour les agents** : suivez ce plan tâche par tâche, avec `diataxis-documentation:write-doc` pour chaque page. Cochez chaque étape (`- [ ]`) une fois faite.

---

Ce plan est un document de travail : il se supprime avant la fusion. Les titres de section restent ceux du skill `survey`.

**Périmètre** : toute la documentation, comparée aux skills de la version 0.16.0. La section « Débuter » a déjà eu son propre plan le 2 janvier 2027 (PR 249, « ouvrir « Débuter » sur « Qui est Jeanne ? » »). Ce plan n'y change qu'une phrase et des liens.

**En bref** : la structure est bonne et reste. Il manque deux guides, et six pages taisent quelque chose que Jeanne fait.

## Project Summary

- **But** : une assistante personnelle, faite de consignes qu'une IA suit. Elle trie les courriels, suit les affaires et classe les papiers.
- **Lecteurs** : une personne qui hésite, puis qui s'en sert. À part, sur GitHub, qui modifie le plugin.
- **Notions** : affaire, action, papier, fait, thème, flux. Et deux modes : observer, agir.
- **Parcours** : un bonjour, un premier topo, puis laisser agir. Ensuite, des topos, une revue et un bouclage.

## System Architecture Summary

```mermaid
flowchart TD
    vous([Vous]) -->|une phrase, une réponse| ia[IA : Claude ou Antigravity]
    subgraph plugin [Plugin]
      skills[14 skills]
      ouverture[Script d'ouverture]
      garde[Garde-fou, selon la conversation]
    end
    ia --> skills
    skills -->|début d'un topo| ouverture
    ia -->|chaque appel| garde
    subgraph compte [Comptes de l'utilisateur]
      gmail[Gmail]
      agenda[Google Agenda]
      prive[Dossier privé : classeur, journal, règles]
      papiers[Dossier des papiers]
      option[En option : Trello, YNAB]
    end
    ouverture -->|contrôle les réglages lus| prive
    garde --> gmail & agenda & prive & papiers & option
    ia -->|topo et questions| vous
```

- **Entrées** : une phrase dite à Jeanne, une tâche programmée, ou une case du classeur.
- **Ce qui s'adapte** : les réglages, les règles locales, les thèmes, les comptes, les configurations.

## Toolchain Detection

| Sujet | Constat |
| --- | --- |
| Site | Starlight, dans `site/`. Les pages sont du Markdown sans frontmatter, dans `docs/` |
| Menu | `site/astro.config.mjs`. Un nouveau guide va à la fin de « Au quotidien », sauf s'il est nommé dans une liste |
| Liens | Un fichier absent fait échouer la construction. Une ancre fausse, non |
| Contrôles | `mise run check` : tests, Vale, site, ADR |
| Règles | 400 mots par page, 25 par phrase, deux encarts au plus, un dialogue par guide, aucune glose |
| Listes contrôlées | `tests/test_open.py` compare les outils à bloquer de `docs/reference/modes-et-garde-fou.md` avec ceux des scripts. Ils doivent y rester |
| Histoires | Une page que l'ADR-0031 (des histoires qui se tiennent) ne nomme pas suit l'histoire `porte` |

## Existing Documentation

### Catalogue

| Pages | Nombre | Classement |
| --- | --- | --- |
| `docs/tutoriel/` | 2 | tutorial |
| `docs/guides/` | 18 | how-to |
| `docs/reference/` | 4 | reference, sauf `modes-et-garde-fou.md` : Mixed |
| `docs/explications/` | 12 | explanation |
| `docs/contribuer/` | 4 | how-to pour trois, reference pour `structure-du-depot.md` |
| `docs/glossary.md` | 1 | reference |
| `README.md`, `CONTRIBUTING.md`, `SECURITY.md`, accueil du site | 4 | Une vitrine et deux guides, hors des quatre types |

Chaque page a son but et son statut dans « Documentation Plan ». Les ADR, les notes de version et `docs/agents/` ne sont pas concernés.

### Ce qui tient

Chaque dossier a son type, et presque toutes les pages s'y tiennent. Aucun fichier lié ne manque, et aucune ancre n'est fausse. Le menu suit les besoins du lecteur, pas les noms de Diátaxis : c'est une décision de Tristan, à garder.

### Défauts, du plus gênant au moins gênant

1. **Les papiers n'ont pas de guide.** C'est l'une des trois promesses de l'accueil. Aucune page ne dit comment ajouter la photo d'un courrier, fournir un papier manquant ou partager le dossier. Les courriels et les affaires, eux, ont leur guide.
2. **Jeanne garde une copie du budget, et la page des données ne le dit pas.** Quand on écrit « c'est saisi », elle écrit un relevé YNAB par plan dans le dossier privé (`month`, « When the user says the budget is entered »).
3. **Jeanne peut retirer une étoile jaune** d'une lettre d'information, d'une notification ou d'un reçu (`mail`, « Two channels »). Aucune page ne le dit. Aucune ne dit non plus que cette étoile corrige son classement.
4. **Les sept états d'une action ne sont décrits nulle part.** Le lecteur les choisit dans la feuille, mais ne sait pas ce que « fait » ou « classé » déclenchent.
5. **« Modes et garde-fou » mélange deux types.** C'est une référence de plus de 700 mots, avec un mode d'emploi au milieu. Cinq pages du site y envoient le lecteur pour bloquer des outils.
6. **Trois comportements fréquents sont tus.** Jeanne crée un rendez-vous trouvé dans un courriel. Elle demande « était-ce vous ? » devant un avis de connexion. Elle propose de clore une action, preuve à l'appui.
7. **Un dossier des papiers ouvert par un lien** : Jeanne n'y classe plus rien. Seul « Partir d'un dossier déjà rempli » le dit. Ce n'est pas un arrêt : le nouveau guide des papiers le dira.
8. **Quatre pages ne sont liées par aucune autre page du site** : « Que dire à Jeanne ? », « Débrancher Jeanne », « Les rituels de Jeanne » et « Jeanne en situation ».
9. **Le README annonce un glossaire sur le site**, où le menu ne le montre pas.

## Documentation Architecture

### Vision

Une personne qui hésite comprend ce qu'elle confie. Une personne qui s'en sert trouve le geste qu'il lui faut. Une personne prudente trouve tout ce que Jeanne lit, change et garde, sans exception.

### Navigation

Les sept groupes et leurs noms ne changent pas.

| Section | Purpose | Contains | Excludes |
| --- | --- | --- | --- |
| Débuter | Mener du doute au moment où Jeanne agit | Une présentation, les risques, l'installation, deux leçons | Le détail des outils |
| Ce que Jeanne sait faire | Montrer ses capacités | Six pages d'exemples, et des scènes | Les marches à suivre |
| Au quotidien | Faire un geste courant | Des guides, **dont celui des papiers** | Les réglages rares |
| La mettre au parfum | L'adapter à soi | Thèmes, dossier, comptes, configurations | L'usage courant |
| En cas de besoin | Se protéger, se débloquer, arrêter | Dépannage et arrêt, **plus le blocage des outils** | Les explications |
| Comprendre | Expliquer la méthode | Le topo, les rituels, les notions | Les étapes |
| Référence | Décrire, sans rien omettre | Données, classeur, réglages, modes | **Les marches à suivre** |

### Parcours d'apprentissage

Il reste celui de la PR 249 : Qui est Jeanne ?, Les risques, Jeanne s'installe, Votre premier bonjour, Votre premier topo, Laisser Jeanne agir. Le premier succès est une boîte plus légère. Le deuxième est un topo lu. La fin du second tutoriel mènera aussi à « Que dire à Jeanne ? ».

### Tâches

| Task group | User goal | Likely documents | Related reference | Related explanation |
| --- | --- | --- | --- | --- |
| Papiers | Ajouter, retrouver, partager | **Confier ses papiers à Jeanne**, Classer par thème, Partir d'un dossier déjà rempli | Feuilles du classeur | Affaires, actions et papiers |
| Courriels | Répondre, corriger, vider | Traiter ses nouveaux courriels, les deux Grand Tri | Ce que Jeanne lit | Comment Jeanne travaille |
| Affaires | Suivre, agir, clore | Suivre une affaire, Gérer ses actions, Faire sa revue | États d'une action | Les rituels de Jeanne |
| Sécurité | Laisser agir sans crainte | Laisser Jeanne agir, **Bloquer les outils dangereux** | Modes et garde-fou | Les risques à connaître |

### Concepts et référence

Aucune explication ne manque. La référence garde ses quatre pages, qui suivent ce que le lecteur voit : les données, le classeur, les réglages, les modes.

### Contributeurs

Rien à créer. Le dépôt a choisi de ne pas tenir de document d'architecture, et les ADR portent les raisons.

### Écarté

- **Un menu aux noms de Diátaxis** : il déferait des choix de Tristan, sans aider le lecteur.
- **Un guide d'installation pour Antigravity** : il est écrit dans la PR 135, qui attend.
- **Une page de plus pour Trello** : deux courtes sections suffisent à une option.
- **Découper les autres références** : ce sont des tableaux, que l'on consulte sans les lire en entier.
- **Le glossaire dans le menu** : il sert à ceux qui écrivent les pages.
- **Un cas de plus dans « Débloquer Jeanne »** : Tristan ne l'a jamais vue bloquée. La page reste, car Jeanne en donne le lien quand son script d'ouverture refuse de continuer.
- **Les étoiles de couleur** : seule la jaune a été revérifiée. Les autres attendent un essai.

## Documentation Plan

### Hiérarchie

`+` nouvelle page, `~` page corrigée. Les autres ne changent pas.

```text
Accueil
Débuter
  ~ Qui est Jeanne ?
  - Les risques à connaître (un lien change)
  - Jeanne s'installe
  - Votre premier bonjour
  ~ Votre premier topo
  ~ Laisser Jeanne agir
Ce que Jeanne sait faire
  - Suivre vos affaires
  - Trier vos courriels
  ~ Classer vos papiers
  - Vous faire un topo
  - Vous laisser la main (un lien change)
  - S'adapter à vous
  - Jeanne en situation
Au quotidien
  - Que dire à Jeanne ?
  - Demander et programmer un topo (un lien change)
  ~ Répondre à Jeanne et la corriger
  ~ Traiter ses nouveaux courriels
  - Gérer ses actions (un lien s'ajoute)
  - Suivre une affaire
  + Confier ses papiers à Jeanne
  - Faire sa revue de la semaine
  ~ Suivre les mois et un budget
  - Faire le Grand Tri
  - Faire le Grand Tri avec une feuille
La mettre au parfum
  - Classer par thème
  - Partir d'un dossier déjà rempli
  - Choisir ses comptes Google
  - Gérer plusieurs configurations
En cas de besoin
  - Débloquer Jeanne quand elle s'arrête (un lien change)
  + Bloquer les outils dangereux
  - Débrancher Jeanne
Comprendre
  - Affaires, actions et papiers
  ~ Comment Jeanne travaille
  - Les rituels de Jeanne
Référence
  ~ Feuilles du classeur
  ~ Ce que Jeanne lit, change et garde
  ~ Modes et garde-fou
  - Réglages
Sur GitHub
  ~ README
  - CONTRIBUTING, SECURITY, glossaire, quatre pages de docs/contribuer/
```

### Nouvelles pages

```text
Title: Confier ses papiers à Jeanne
Path: Au quotidien, après « Suivre une affaire »
File: docs/guides/confier-ses-papiers.md
Diátaxis classification: how-to
Purpose: ajouter, retrouver et partager ses papiers
Contents:
  - Ajouter un papier : le déposer dans le dossier, ou y envoyer la photo d'un courrier
  - Accepter le nom et le dossier proposés
  - Retrouver un papier
  - Fournir un papier manquant
  - Partager le dossier
  - Déplacer ou supprimer un papier
Depends on:
  - Laisser Jeanne agir
Related documents:
  - Classer par thème
  - Partir d'un dossier déjà rempli
  - Feuilles du classeur
Priority: Required
Status: New
```

```text
Title: Bloquer les outils dangereux
Path: En cas de besoin, après « Débloquer Jeanne »
File: docs/guides/bloquer-les-outils.md
Diátaxis classification: how-to
Purpose: empêcher l'IA d'envoyer, de partager ou de supprimer
Contents:
  - Savoir si vous en avez besoin
  - Bloquer les outils dans Claude
  - Poser les règles dans Antigravity
  - Ce que cela change pour vos autres conversations
  - Vérifier au prochain topo
Depends on:
  - Les risques à connaître
Related documents:
  - Modes et garde-fou
  - Laisser Jeanne agir
Priority: Required
Status: Split
Transformation:
  Type: Split
  Source:
    - docs/reference/modes-et-garde-fou.md
  Target:
    - docs/guides/bloquer-les-outils.md
    - docs/reference/modes-et-garde-fou.md
  Reason: la référence contient une marche à suivre
```

### Pages corrigées

```text
Title: Modes et garde-fou
Path: Référence
File: docs/reference/modes-et-garde-fou.md
Diátaxis classification: reference
Purpose: décrire ce que Jeanne peut changer, et ce qui la retient
Contents:
  - Modes
  - Garde-fou
  - Outils à bloquer : le tableau et les règles, sans les étapes
  - Si un outil reste ouvert quand Jeanne agit
  - Ce que le blocage n'empêche pas
Depends on:
  - rien
Related documents:
  - Bloquer les outils dangereux
Priority: Required
Status: Split
Transformation:
  Type: Split
  Source:
    - docs/reference/modes-et-garde-fou.md
  Target:
    - docs/reference/modes-et-garde-fou.md
    - docs/guides/bloquer-les-outils.md
  Reason: une référence décrit, elle ne guide pas
```

Les corrections suivantes ajoutent ou changent quelques phrases. Le type, l'adresse et le titre de la page restent.

| Page | Type | Correction | Priority |
| --- | --- | --- | --- |
| `docs/reference/donnees.md` | reference | La copie du relevé YNAB, et l'étoile jaune que Jeanne peut retirer | Required |
| `docs/reference/classeur.md` | reference | Un tableau des sept états : ce que chacun veut dire, et ce que Jeanne en fait | Required |
| `docs/guides/traiter-ses-courriels.md` | how-to | L'étoile jaune pour la corriger, un rendez-vous trouvé, un avis de connexion | Required |
| `docs/guides/mois-et-budget.md` | how-to | Une phrase sur la copie du relevé YNAB | Required |
| `docs/guides/repondre-et-corriger.md` | how-to | Les propositions de clôture, et leur preuve | Recommended |
| `docs/guides/laisser-jeanne-agir.md` | how-to | Avant le premier « ok », on peut voir la liste et en retirer des lignes | Recommended |
| `README.md` | hors type | Retirer la mention du glossaire | Optional |

Ces pages ne reçoivent que des liens :

| Page | Nouveau lien |
| --- | --- |
| « Qui est Jeanne ? » | « Jeanne en situation », et « Débrancher Jeanne » à la phrase sur l'arrêt |
| « Votre premier topo » | « Que dire à Jeanne ? » |
| « Comment Jeanne travaille » | « Les rituels de Jeanne » |
| « Classer vos papiers » | « Confier ses papiers à Jeanne » |
| « Gérer ses actions » | Le tableau des états |
| « Demander et programmer un topo », « Les risques à connaître », « Vous laisser la main » | « Bloquer les outils dangereux », au lieu de la référence |

### Pages inchangées

Statut : Existing. Leur type est celui de leur dossier.

| Page | Purpose | Priority |
| --- | --- | --- |
| Les risques à connaître | Décider en connaissant les risques | Required |
| Jeanne s'installe | Ajouter le plugin, et le tenir à jour | Required |
| Votre premier bonjour | Alléger sa boîte en une conversation | Required |
| Suivre vos affaires, Trier vos courriels, Vous faire un topo, Vous laisser la main, S'adapter à vous | Montrer une famille de capacités | Required |
| Jeanne en situation | Montrer six scènes | Optional |
| Que dire à Jeanne ? | Donner des phrases à copier | Recommended |
| Suivre une affaire | Confier, demander, relancer, clore | Required |
| Faire sa revue de la semaine | Décider de ce qui ne bouge plus | Required |
| Faire le Grand Tri, avec ou sans feuille | Vider une boîte pleine | Required |
| Classer par thème | Choisir et changer ses thèmes | Recommended |
| Partir d'un dossier déjà rempli | Faire adopter son dossier | Recommended |
| Choisir ses comptes Google | Dire ce que Jeanne fait de chaque compte | Recommended |
| Gérer plusieurs configurations | Séparer deux vies | Optional |
| Débloquer Jeanne quand elle s'arrête | Corriger ce qui l'a arrêtée | Recommended |
| Débrancher Jeanne | Faire une pause, ou arrêter | Required |
| Affaires, actions et papiers | Relier les notions | Recommended |
| Les rituels de Jeanne | Dire pourquoi trois moments reviennent | Recommended |
| Réglages | Décrire chaque réglage | Required |
| Structure du dépôt | Situer chaque fichier | Required |
| Jouer les scènes du lab, Publier une version, Publier la feuille | Guider le contributeur | Required |

### Tâches, dans l'ordre

Avant d'écrire, lisez `.claude/brand-voice-guidelines.md` et les exemples de l'histoire de la page. Un commit par tâche, en français. Restez sous 400 mots pour un guide.

#### Tâche 1 : « Confier ses papiers à Jeanne »

- [ ] Lisez `plugin/skills/records/SKILL.md`, et `references/google-drive.md` à côté.
- [ ] Écrivez le guide. Ces faits doivent y être : Jeanne voit un nouveau fichier au topo suivant. Elle propose un nom et un dossier. Drive peut lui refuser de renommer votre fichier : vous le faites alors vous-même.
- [ ] Partage : avec des personnes nommées, elle continue et le dit. Avec un lien ouvert, elle ne classe plus rien : donnez le geste qui ferme l'accès, et dites que les courriels concernés restent dans la boîte en attendant.
- [ ] Photo d'un courrier : invitez à relire la date et le montant. L'essai (issue 109, « Essayer la lecture d'un courrier photographié ») n'a pas encore eu lieu.
- [ ] Ajoutez un dialogue, dans l'histoire `porte`.
- [ ] Placez la page dans `DAILY`, dans `site/astro.config.mjs`.

#### Tâche 2 : « Bloquer les outils dangereux »

- [ ] Lisez « Block the tools » dans le skill `guardrails`, et `references/antigravity.md` à côté.
- [ ] Écrivez le guide. Il renvoie aux deux listes de la référence, sans les recopier.
- [ ] Dans la référence, retirez les étapes. Gardez le tableau, les cinq règles, leurs dates d'essai et l'ancre `#outils-à-bloquer`.
- [ ] Gardez aussi, dans l'une des deux pages, que ce blocage n'a pas encore été essayé dans Claude.
- [ ] Menez au guide les pages qui demandent un geste : « Laisser Jeanne agir », « Demander et programmer un topo », « Débloquer Jeanne », les risques et « Vous laisser la main ».
- [ ] Placez la page dans `HELP`.

#### Tâche 3 : la référence

- [ ] `donnees.md` : ajoutez les relevés YNAB au dossier privé, et l'étoile jaune au moment où Jeanne agit.
- [ ] `classeur.md` : ajoutez le tableau des états, d'après `board` et `references/actions.md`. Prenez les noms de `reglages.md`.

#### Tâche 4 : les guides

- [ ] Faites les corrections du tableau, page par page.
- [ ] « Traiter ses nouveaux courriels » : un rendez-vous sans invité est créé, un rendez-vous avec invités reste à envoyer par vous.

#### Tâche 5 : la navigation

- [ ] Ajoutez les liens du tableau, dans la phrase où le lecteur en a besoin. Pas de « Voir aussi ».
- [ ] Ajoutez les deux nouvelles pages à `plugin/skills/guardrails/references/documentation.md`, pour que Jeanne puisse les donner.

#### Tâche 6 : vérifier

- [ ] `mise run check` passe.
- [ ] Contrôlez les ancres à part, et ouvrez les deux nouvelles pages dans le site construit.
- [ ] Relisez chaque phrase ajoutée à côté du skill qui la prouve.
- [ ] Supprimez `docs/diataxis/`.

### Ce que ce plan ne prouve pas

Les écarts viennent de la lecture des skills. Personne n'a vérifié dans une vraie conversation que Jeanne copie un relevé YNAB, retire une étoile ou s'arrête devant un dossier ouvert.
