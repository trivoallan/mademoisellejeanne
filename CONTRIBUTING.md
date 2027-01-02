# Contribuer

Ce guide mène d'un clone à une pull request prête à relire. Il suppose que vous connaissez git et Python. Pour une faille, suivez plutôt [Signaler une faille](SECURITY.md).

## Préparer le clone

Installez [mise](https://mise.jdx.dev), qui apporte les autres outils aux bonnes versions. Puis, une fois par clone :

```bash
mise trust && mise run setup
```

Cette commande active aussi le hook qui refuse un commit contenant un secret.

## Modifier un skill ou un script

1. Trouvez le fichier dans la [structure du dépôt](docs/contribuer/structure-du-depot.md).
2. Lisez les règles en vigueur dans [AGENTS.md](AGENTS.md). Leurs raisons sont dans `docs/adr/`.
3. Suivez le [format Agent Skills](https://agentskills.io/specification) pour un skill.
4. Ajoutez un test pour tout changement de script.
5. Après un changement d'un script partagé ou de `plugin/scripts/rules.json`, lancez `mise run build:skills`.

## Employer un nouvel outil de connecteur

Jeanne ne fait que ce que les skills décrivent, et le garde-fou ne tourne pas partout. Dans la même pull request :

1. Lisez la description de l'outil. Ne devinez pas son effet d'après son nom.
2. Décrivez-le dans la fiche du connecteur, avec les arguments permis et ceux à laisser de côté.
3. Ajoutez-le à `plugin/scripts/rules.json`, que lit le garde-fou, dès qu'il change quelque chose. Son schéma, à côté, dit quoi écrire.
4. S'il envoie, partage ou supprime, donnez-lui `refused` et `block`. Ajoutez-le alors au skill `guardrails` et à [la page des outils à bloquer](docs/reference/modes-et-garde-fou.md). Un test compare les trois.

## Écrire la documentation

- Donnez à chaque page un seul type [Diátaxis](https://diataxis.fr/) : tutoriel, guide, référence ou explication.
- Tenez en 400 mots, avec des phrases de 25 mots au plus.
- Employez les termes du [glossaire](docs/glossary.md).
- Mettez en valeur avec une alerte, deux par page au plus : `[!WARNING]` pour un risque, `[!TIP]` pour un conseil.
- Un nouveau guide se place seul à la fin de « Au quotidien ». Pour choisir sa place, modifiez le menu dans `site/astro.config.mjs`.
- Inventez tous les exemples. Ne copiez jamais un vrai courriel.

## Contrôler avant de pousser

```bash
mise run check
claude plugin validate .
claude plugin validate plugin
```

La première commande lance les tests, les règles d'écriture et les conventions. Une forme à éviter du glossaire bloque. Une longueur dépassée avertit seulement.

Après un changement de l'accueil ou du grand tri, [jouez les scènes du lab](docs/contribuer/jouer-les-scenes.md). Elles consomment votre abonnement Claude.

## Ouvrir la pull request

- Écrivez en français la documentation, les commits et la pull request. Gardez l'anglais pour les skills et le code.
- Donnez à la pull request un titre [Conventional Commits](https://www.conventionalcommits.org/fr/), comme `fix(mail): garder les courriels sans date`. Il devient le message du commit.
- Prenez le scope, facultatif, dans la liste de `commitlint.config.mjs`.

Les contrôles `check`, `scan` et CodeQL doivent passer avant la fusion. Le travail se suit dans les [issues](https://github.com/trivoallan/mademoisellejeanne/issues).

## Voir aussi

- [Structure du dépôt](docs/contribuer/structure-du-depot.md)
- [Publier une version](docs/contribuer/publier-une-version.md)
