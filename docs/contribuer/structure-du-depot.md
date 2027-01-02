# Structure du dépôt

## Premier niveau

| Chemin | Contenu |
| --- | --- |
| `plugin/` | Tout ce qui sert à Jeanne, et rien d'autre |
| `.claude-plugin/` | La marketplace, que Claude cherche à la racine du dépôt |
| `scripts/` | Le contrôle du format des skills |
| `clear-out-sheet/` | Le script Google de [la feuille du grand tri](modifier-la-feuille.md) |
| `lab/` | Les personnes simulées qui parlent à Jeanne, pour [jouer les scènes](jouer-les-scenes.md) |
| `tests/` | Les tests des scripts |
| `docs/` | La documentation et les décisions |
| `site/` | Le site de documentation, construit avec `mise run build:site` |
| `.vale/` | Les règles d'écriture |
| `mise.toml` | Les outils et les commandes |

## Le plugin

| Chemin de `plugin/` | Contenu | Dans le zip |
| --- | --- | --- |
| `.claude-plugin/` | Fiche du plugin | Oui |
| `.antigravity-plugin/` | Fiche du plugin pour Antigravity | Oui |
| `mcp_config.json` | Les adresses de Trello et de YNAB, pour Antigravity | Oui |
| `assets/` | Le logo que demande la place de marché d'Antigravity | Oui |
| `README.md` | La présentation que demande cette place de marché | Non |
| `skills/` | La méthode, en anglais | Oui |
| `hooks/` | La déclaration du garde-fou | Oui |
| `scripts/` | Le garde-fou et les scripts partagés | Oui |
| `LICENSE` | Une copie de la licence | Oui |

Le dossier s'installe seul. N'y mettez ni `package.json`, ni outil de développement : un test le refuse.

À la place du `README.md` de ce dossier, le zip contient celui du dépôt. Ses liens vers `docs/` sont donc des adresses complètes.

## Skills

| Skill | Ce qu'il couvre |
| --- | --- |
| `welcome` | Le bonjour, et la première conversation avec un nouvel utilisateur |
| `setup` | L'entretien d'installation |
| `pass` | Le topo, du début à la fin |
| `board` | Les actions, leurs états et la clôture |
| `mail` | Le tri de la boîte de réception |
| `declutter` | Le grand tri d'une boîte pleine, hors de tout topo |
| `calendar` | Les rendez-vous |
| `records` | Le journal et les papiers |
| `month` | Le bouclage du mois et les échéances suivantes |
| `review` | La revue de la semaine, et ce qui est remis à plus tard |
| `now` | Le choix de quoi faire maintenant |
| `themes` | Les thèmes de la vie de l'utilisateur |
| `facts` | La vérification d'un fait avant de l'écrire |
| `guardrails` | Les interdits et les règles locales |

Un skill contient un fichier `SKILL.md`, et au besoin trois dossiers :

| Dossier | Contenu |
| --- | --- |
| `references/` | Les textes lus à la demande, dont les fiches des connecteurs, datées de leur dernière vérification |
| `scripts/` | Les scripts que ce skill lance, et une copie des scripts partagés dont ils ont besoin |
| `assets/` | Les modèles et les données |

## Scripts partagés

| Fichier de `plugin/scripts/` | Rôle |
| --- | --- |
| `shared.py` | Ce que les scripts partagent : le refus, et la lecture des liens Google |
| `guard.py` | Le garde-fou, que Claude lance avant chaque appel de connecteur |
| `rules.json` | Ce que le garde-fou refuse. `rules.schema.json` en décrit la forme, et un test la vérifie |
| `session.py` | Ce que le garde-fou et l'ouverture du topo se disent |
| `settings.py` | La description et le contrôle des réglages |

Dans le chat, claude.ai charge les skills sans la racine du plugin. Les skills `pass` et `setup` contiennent donc une copie de `shared.py` et de `settings.py`. `pass` a aussi celles de `session.py` et de `rules.json`. Modifiez les fichiers de `plugin/scripts/`, puis lancez `mise run build:skills`. Un test refuse une copie périmée.

Pour la même raison, un skill ne contient aucun lien vers un fichier d'un autre skill. Il nomme le skill et le fichier, et Claude charge ce skill pour le lire.

Il n'y a pas de dossier `bin/` dans `plugin/` : claude.ai refuse un plugin qui en a un.

## Documentation

| Chemin | Contenu |
| --- | --- |
| `docs/glossary.md` | Les termes dans les deux langues |
| `docs/adr/local/` | Les décisions du projet |
| `docs/adr/ontrack-engineering/` | Les conventions importées avec [ontrack](https://trivoallan.github.io/ontrack/), à ne pas modifier ici |
| `docs/agents/` | Les consignes des agents |
| `docs/releases/` | Le texte de présentation de chaque version |
| `docs/contribuer/` | Les pages du contributeur |

## Voir aussi

- [Contribuer](../../CONTRIBUTING.md)
- [Jouer les scènes du lab](jouer-les-scenes.md)
- [Glossaire](../glossary.md)
