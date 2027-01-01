# Mademoiselle Jeanne

Un assistant personnel expérimental, sous la forme d'un plugin Claude. Il suit vos affaires en cours à votre place : ce que vous attendez, ce qui traîne, ce qu'il faut relancer. Pour cela, il tient une boucle GTD (boîte mail, actions, agenda, briefing) et un dossier personnel (journal et pièces), avec Gmail, Google Agenda, Google Drive, Docs et Sheets. Trello est possible, sans être nécessaire. Il ne demande pas de compte GitHub.

> **État : à peine éprouvé.** Un premier passage à blanc a abouti le 1er janvier 2027. Le mode `live` n'a servi que ce jour-là, chez une seule personne : gardez l'assistant en `dry-run` pour l'instant. La marche à suivre pour [le laisser agir](#laisser-jeanne-agir) est déjà décrite.
>
> **Version décrite : la 0.8.0.** Vérifiez qu'elle est bien la [dernière version publiée](https://github.com/trivoallan/mademoisellejeanne/releases/latest).
> Sinon, mettez le plugin à jour.

## Fonctionnement

Le plugin porte la méthode, la même pour tout le monde. Vos données, vos réglages et vos propres règles vivent dans votre Google Drive, à deux endroits :

- **Le dossier privé**, « Mademoiselle Jeanne », contient un classeur, le journal, vos règles locales et les comptes rendus des passages à blanc. Le classeur porte les réglages, vos actions, l'index et la liste des pièces manquantes. Vous seul pouvez ouvrir ce dossier : s'il est partagé, l'assistant s'arrête.
- **Le dossier des pièces** contient les PDF, les scans et les photos. Vous les consultez et en ajoutez depuis votre téléphone. Le passage suivant inscrit dans l'index celles que vous avez ajoutées. Vous pouvez partager ce dossier avec un proche. S'il est ouvert par un lien public, l'assistant n'y dépose plus rien et vous prévient. Ce dossier peut être neuf, ou [celui que vous avez déjà](#partir-dun-dossier-déjà-rempli).

L'assistant commence en `dry-run` : il lit, et n'écrit que ses comptes rendus et vos thèmes. En `live`, il agit pour de bon. Dans les deux modes, un garde-fou refuse d'envoyer, de partager, d'inviter ou de supprimer.

Pour aller plus loin :

- [Comment Jeanne travaille](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/explications/comment-jeanne-travaille.md)
- [Modes et garde-fou](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/modes-et-garde-fou.md)

## Les skills

Les skills sont écrits en anglais. L'assistant, lui, vous parle dans la langue de vos réglages.

| Skill | Ce qu'il couvre |
| --- | --- |
| `setup` | L'entretien d'installation |
| `pass` | Le passage quotidien, de l'ouverture au briefing |
| `board` | Les actions, leurs états et la clôture |
| `mail` | Le tri de la boîte mail |
| `calendar` | Les rendez-vous |
| `records` | Le journal et les pièces |
| `month` | Le bouclage du mois écoulé et les échéances du suivant |
| `themes` | Les thèmes de votre vie, qui rangent les actions, les pièces et le briefing |
| `facts` | Comment un fait se vérifie avant d'être écrit |
| `guardrails` | Ce qui n'arrive jamais, et comment vos propres règles s'ajoutent |

Ce qui est propre à un connecteur tient dans une fiche de son skill, comme `skills/mail/references/gmail.md`, avec la date de sa dernière vérification.

## Avant d'installer

- Jeanne lit vos mails, votre agenda et vos pièces. Ce qu'elle lit passe par les serveurs d'Anthropic.
- Ce qu'elle retient reste dans votre Google Drive. Son auteur ne reçoit rien.
- Elle commence à blanc, et vous seul la faites passer en `live`.
- Un garde-fou lui refuse d'envoyer, de partager et de supprimer. Il réduit le risque sans l'annuler.
- Elle se trompe parfois. C'est un logiciel expérimental, sans garantie.

Lisez [les risques en deux minutes](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/explications/avant-d-installer.md), puis [ce qu'elle lit, change et garde](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/donnees.md).

## Installation

Il vous faut :

- avoir 18 ans, l'âge que demande Claude ;
- un forfait Claude payant, à partir de Pro ;
- un compte Google ;
- les connecteurs Gmail, Google Agenda, Google Drive, Google Docs et Google Sheets, branchés sur Claude.

Utilisez Cowork ou Claude Code. Dans le chat classique de Claude, le garde-fou ne se charge pas, et l'assistant refuse de travailler.

[Ajoutez le plugin](#obtenir-le-plugin) sur votre compte Claude, ouvrez une conversation, et demandez « installe mademoisellejeanne ».

L'assistant pose quatre questions : la langue, le fuseau, l'agenda et le dossier des pièces. Il crée ensuite ce qui manque : les dossiers Drive, le classeur, le journal et des labels, puis fait un premier passage à blanc. Avant de lire quoi que ce soit, il dit ce qu'il va lire et attend votre « ok ». S'il est interrompu, redemandez-lui l'installation : il reprend où il en était.

Il ne trie que les mails des 30 derniers jours. Les plus anciens restent où ils sont : il n'en ouvre que pour [suivre vos sujets](#suivre-vos-sujets). La date se change dans le classeur, à la ligne `mail.since`.

### Laisser Jeanne agir

Après l'installation, chaque passage est à blanc : Jeanne dit ce qu'elle ferait, et ne touche ni à vos mails, ni à vos actions, ni à votre agenda. Pour en sortir :

1. Lisez quelques comptes rendus, et corrigez-la si elle se trompe.
2. Ouvrez le classeur du dossier privé. Au premier onglet, à la ligne `mode`, remplacez `dry-run` par `live`. Le garde-fou refuse qu'elle le fasse à votre place.
3. Ouvrez une conversation neuve et demandez un passage.

Lancez ce premier passage vous-même, plutôt que de le laisser à une tâche programmée. C'est le plus gros : il traite tout ce qui s'est accumulé depuis l'installation. Il reprend aussi les réponses que vous avez données à blanc. Il les vérifie d'abord, et vous repose la question si la situation a changé.

Pour revenir en arrière, écrivez `dry-run` au même endroit. Ce qui a déjà été fait le reste.

### Partir d'un dossier déjà rempli

Vos documents sont déjà dans un dossier Google Drive ? Donnez son lien pendant l'installation. L'assistant l'adopte tel quel :

- il ne renomme, ne déplace et ne supprime rien de ce qui s'y trouve ;
- il inscrit chaque fichier dans l'index par son nom, et ne l'ouvre que si un sujet le demande ;
- il range les nouvelles pièces dans vos sous-dossiers, et n'en crée un que si aucun ne convient.

Le dossier doit vous appartenir, et il n'y en a qu'un par compte Google. L'assistant peut ouvrir tout ce qu'il contient : sortez-en d'abord ce qu'il ne doit pas voir. Les personnes avec qui vous le partagez verront aussi les pièces qu'il ajoute.

Après l'installation, glissez votre ancien dossier dans celui des pièces. Le passage suivant l'inscrit de la même façon.

### Choisir vos comptes Google

Claude peut être relié à plusieurs comptes Google. Jeanne travaille dans le compte principal, celui du classeur. Pour chaque autre compte, vous choisissez :

| Choix | Ce que fait Jeanne |
| --- | --- |
| `read` | Elle lit le compte, sans rien y changer |
| `sort` | Elle le trie comme le principal |
| `ignore` | Elle n'y lit rien |

L'installation pose la question si plusieurs comptes sont branchés. Le choix se change ensuite dans l'onglet des comptes, et vaut dès le passage suivant. Un compte branché plus tard reste fermé tant que vous ne l'avez pas choisi : un briefing vous le signale.

Il n'y a qu'un briefing, un journal et un index. Les pièces vont dans le dossier principal, sauf si vous donnez à un compte trié son propre dossier.

Plusieurs comptes Gmail ont été observés le 1er janvier 2027. Les passages programmés, et les comptes multiples de l'agenda et de Drive, n'ont pas encore été essayés.

### Tenir plusieurs configurations

Jeanne peut s'occuper de plusieurs dossiers séparés depuis le même compte Claude, par exemple le vôtre et celui d'une association. Chaque configuration a son propre compte Google, avec son classeur, son journal, ses pièces, ses mails et son agenda.

1. Dans [les connecteurs de Claude](https://claude.ai/customize/connectors), ajoutez le compte dédié à Gmail, Google Agenda, Drive, Docs et Sheets.
2. Dans une nouvelle conversation, demandez « installe une autre configuration » et donnez-lui un nom.
3. Nommez la configuration dans chaque tâche programmée, y compris celles qui existaient déjà. Sinon, le passage s'arrête.

Quand vous demandez un passage sans dire lequel, Jeanne vous pose la question. Une conversation ne sert qu'une configuration. Une fois celle-ci choisie, le garde-fou ferme les comptes Google des autres.

Si vous utilisez Trello ou YNAB, ils restent communs, et seule la première configuration lit la boîte de réception de Trello. Jeanne ne travaille que sur les boards de la configuration ouverte, mais le garde-fou ne peut pas le garantir.

Cette fonction n'a pas encore été essayée avec deux configurations réelles.

### Retrouver vos actions

Ce que vous avez à faire, et ce que vous attendez, tient dans l'onglet « Actions » du classeur, une ligne par action. Vous n'avez pas besoin de l'ouvrir : vous répondez aux questions du briefing. Vous pouvez quand même corriger chaque case, et la colonne « Notes » est à vous.

Pour noter une idée entre deux passages, dites-la à Jeanne, envoyez-vous un mail ou ajoutez une ligne. Pour écarter une action, passez-la à l'état « classé » au lieu de supprimer sa ligne.

Rien ne vous prévient d'une échéance entre deux passages.

**Vous préférez Trello ?** Dites-le pendant l'installation. Il faut alors un compte Trello et son connecteur. C'est le seul moyen de suivre des actions à plusieurs, car le classeur est privé.

**Vous utilisiez déjà Trello ?** Rien ne change. Pour passer à l'onglet, ouvrez une conversation neuve et demandez « déménage mes actions de Trello vers le classeur ». L'assistant recopie les cartes ouvertes, compare les deux et laisse vos boards tels quels.

L'onglet n'a pas encore servi dans un passage réel.

### Suivre vos sujets

L'assistant cherche ce qui vous a échappé, sans rien vous demander. À chaque passage, il regarde vos mails récents restés sans réponse écrite. À la fin de l'installation, il remonte une fois à 12 mois de mails envoyés. Il en ouvre quelques-uns et signale une seule affaire, sous forme de question.

Chaque briefing dit où en sont les sujets qui ont bougé, ou qu'il est temps de revoir. Vous n'avez aucune fiche à remplir. Pour en ajouter un, dites « surveille le remboursement du dentiste ». Pour faire le point, demandez « où en est le devis ? » : il cherche alors sur 12 mois, et n'ouvre que les mails qui s'y rapportent.

L'assistant prépare les relances, et c'est vous qui les envoyez.

### Ranger par thème

Au premier passage, l'assistant cherche les thèmes de votre vie, comme la maison, la voiture ou l'école. Il regarde, sans rien ouvrir :

- les expéditeurs, les objets et les extraits de 12 mois de mails ;
- les titres de 12 mois de rendez-vous ;
- les noms des dossiers et des fichiers de tout votre Drive.

Il propose huit thèmes au plus, avec les indices qui l'y ont conduit. Rien n'est créé sans votre accord. Un thème accepté range vos actions. Il devient un dossier des pièces et un groupe de lignes dans le briefing. Si un nom est sensible, l'assistant vous prévient que d'autres peuvent le voir et en propose un plus neutre.

La liste vit dans l'onglet « Thèmes » du classeur, que vous pouvez corriger.

### Suivre les mois, et un budget

Au premier passage d'un nouveau mois, l'assistant boucle le précédent. Il réclame les pièces qui devaient arriver et signale les écarts de montant. Il liste ensuite les échéances à venir. Il s'appuie sur l'onglet des flux, où figure ce qui revient : loyer, salaire, prêts, abonnements. Il vous propose les lignes, et vous les acceptez.

Deux réglages, facultatifs, ajoutent votre budget :

- **`budget.plans`** nomme un plan YNAB, une ligne par plan. L'assistant le lit sans jamais le modifier. Vos comptes et vos paiements passent alors par Claude, et parfois ceux d'un proche. En ajoutant la ligne, vous donnez votre accord.
- **`budget.file`** porte le lien de votre budget Google Sheets. L'assistant n'y écrit que des montants, dans les cases que vous avez inscrites vous-même dans l'onglet des flux.

Quand vous avez rempli YNAB, dites-lui « c'est saisi » : il compare vos enveloppes aux échéances.

### Venir d'un dépôt GitHub

Jusqu'à la version 0.4.0, le dossier vivait dans un dépôt GitHub privé. Ouvrez une session sur ce dépôt et demandez « déménage mon dossier vers Google Drive ». L'assistant recopie le journal, l'index, les réglages et les règles, puis compare les deux. Il ne change rien au dépôt. Les pièces et les anciens comptes rendus qui s'y trouvent y restent.

### Obtenir le plugin

Dans Claude Code, la marketplace `trivoallan` propose la dernière version publiée :

```
/plugin install mademoisellejeanne --marketplace trivoallan/mademoisellejeanne
```

Dans Cowork, ouvrez *Personnaliser > Plugins*, ajoutez une marketplace et donnez l'adresse `https://github.com/trivoallan/mademoisellejeanne`. Choisissez ensuite le plugin.

Vous pouvez aussi importer au même endroit le zip de la [dernière version](https://github.com/trivoallan/mademoisellejeanne/releases/latest). Il faudra alors importer vous-même chaque nouvelle version.

`skills/pass/scripts/open.py` ouvre chaque passage. Il refuse de continuer quand le garde-fou ne répond pas, quand un réglage est faux, quand le dossier privé est partagé, ou quand le dernier passage n'a pas de date utilisable.

## Limites du garde-fou

Le garde-fou a répondu dans une conversation de claude.ai et dans une session cloud de Claude Code, le 1er janvier 2027. Là où il ne répond pas, l'installation et le passage s'arrêtent.

Prenez une conversation neuve à chaque passage. Une conversation reprise après une longue pause peut changer de machine, et le garde-fou ne s'y active qu'au chargement d'un skill.

Il ne voit ni les commandes shell ni les actions menées dans un navigateur sans connecteur. La page [Modes et garde-fou](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/reference/modes-et-garde-fou.md) donne la liste complète de ce qu'il refuse et de ce qu'il ne voit pas.

## Développement

Le plugin lui-même n'a besoin que de `python3`. Pour y travailler, installez [mise](https://mise.jdx.dev), qui apporte les autres outils aux versions de `mise.toml` :

```bash
mise trust && mise run setup   # une fois par clone, active aussi le hook qui refuse les secrets
mise run check                 # avant de pousser : tests, règles d'écriture, conventions
claude plugin validate .
```

`mise tasks` liste les autres commandes. Le travail se suit dans les [issues](https://github.com/trivoallan/mademoisellejeanne/issues).

La documentation et les commits s'écrivent en français, les skills et le code en anglais. Le [glossaire](https://github.com/trivoallan/mademoisellejeanne/blob/main/docs/glossary.md) donne les termes dans les deux langues.

Le dépôt suit des conventions importées avec [ontrack](https://trivoallan.github.io/ontrack/). Celles qui sont décidées figurent dans `AGENTS.md`, et leurs raisons dans `docs/adr/`.

Les skills suivent le [format Agent Skills](https://agentskills.io/specification), et `python3 scripts/check_skills.py` le contrôle. Un script lancé par un seul skill vit dans ce skill. Les autres restent dans `scripts/` : claude.ai refuse un plugin qui a un dossier `bin/` à sa racine.

### Versions

[release-please](https://github.com/googleapis/release-please) tient une PR ouverte, intitulée `chore: version X.Y.Z`, dès que `main` contient un `feat` ou un `fix`. Pour publier :

1. Déposez `docs/releases/vX.Y.Z/highlights.md` sur `main` : ce que la version apporte et ce que l'utilisateur doit faire. Pas de titre, le workflow l'ajoute.
2. Fusionnez la PR de version. La version GitHub contient alors le changelog, ce texte et le zip à importer sur claude.ai.

La PR de version met aussi à jour le tag que propose la marketplace, dans `.claude-plugin/marketplace.json`. Ce tag et le numéro de version de `.claude-plugin/plugin.json` ne se modifient jamais à la main.

## Licence

[AGPL-3.0-or-later](LICENSE)
