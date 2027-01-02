# Suivi des issues : GitHub

Les issues et les specs de ce dépôt sont des issues GitHub, comme le fixe l'[ADR-0023, suivre le travail](../adr/local/ADR-0023-suivre-le-travail-sans-ligne-obligatoire.md).

## Commandes

Le CLI `gh` déduit le dépôt du clone. Un corps de plusieurs lignes passe par un heredoc.

```sh
# Créer
gh issue create --title "..." --body "..."
# Lire, commentaires et étiquettes compris
gh issue view <n> --json number,title,body,labels,comments
# Lister, avec --label et --state selon le besoin
gh issue list --state open --json number,title,body,labels,comments
# Commenter
gh issue comment <n> --body "..."
# Poser ou retirer une étiquette
gh issue edit <n> --add-label "..."
gh issue edit <n> --remove-label "..."
# Fermer
gh issue close <n> --comment "..."
```

Une session cloud de Claude Code peut refuser ces commandes. Passer alors par l'API REST, avec `gh api repos/{owner}/{repo}/issues`.

## Ce que demandent les skills

- **Publier dans le suivi** (« publish to the issue tracker ») : créer une issue GitHub.
- **Retrouver le ticket** (« fetch the relevant ticket ») : lire l'issue avec ses commentaires.

## Les pull requests dans le tri

`PRs as a request surface: no`

Le skill `triage` lit cette ligne, d'où l'anglais. Avec `yes`, il trie aussi les pull requests externes, avec les mêmes étiquettes que les issues. Il ne garde que celles dont l'auteur a l'une de ces associations :

```text
CONTRIBUTOR, FIRST_TIME_CONTRIBUTOR, NONE
```

```sh
gh pr list --state open --json number,title,body,labels,author,authorAssociation,comments
gh pr view <n> --comments
gh pr diff <n>
gh pr comment <n> --body "..."
gh pr edit <n> --add-label "..."
gh pr close <n>
```

Issues et pull requests partagent la même numérotation. Pour un numéro seul, essayer d'abord la pull request, puis l'issue.

## Les cartes de wayfinder

La carte est une issue qui porte les notes, les décisions prises et les zones floues. Chaque ticket est une sous-issue de la carte.

| Objet | Étiquette |
| --- | --- |
| Carte | `wayfinder:map` |
| Ticket | `wayfinder:research`, `wayfinder:prototype`, `wayfinder:grilling` ou `wayfinder:task` |

1. **Rattacher** un ticket à la carte par l'API des sous-issues. À défaut, l'ajouter à une liste de tâches dans la carte et ouvrir son corps par `Part of #<carte>`.
2. **Bloquer** un ticket par les dépendances natives de GitHub. À défaut, ouvrir son corps par `Blocked by: #<n>`.
3. **Choisir** le premier ticket ouvert de la carte, sans bloqueur ouvert ni personne assignée.
4. **Prendre** le ticket en se l'assignant, avant toute autre écriture.
5. **Résoudre** en commentant la réponse, puis en fermant le ticket. Ajouter ensuite aux décisions de la carte un résumé et un lien.

L'API attend l'identifiant de base de données d'une issue, pas son numéro :

```sh
gh api repos/<owner>/<repo>/issues/<n> --jq .id
gh api -X POST repos/<owner>/<repo>/issues/<carte>/sub_issues -F sub_issue_id=<id>
gh api -X POST repos/<owner>/<repo>/issues/<ticket>/dependencies/blocked_by -F issue_id=<id-du-bloqueur>
# Nombre de bloqueurs encore ouverts
gh api repos/<owner>/<repo>/issues/<n> --jq .issue_dependencies_summary.blocked_by
gh issue edit <n> --add-assignee @me
```
