---
adr: ADR-0021
slug: des-controles-qui-bloquent-la-fusion
title: Des contrôles qui bloquent la fusion
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes:
  - ontrack-engineering/ADR-0011
  - ontrack-engineering/ADR-0019
  - ontrack-engineering/ADR-0021
  - ontrack-engineering/ADR-0024
check: grep -q 'mise run audit' .github/workflows/check.yml && grep -q 'severity-cutoff. critical' .github/workflows/scan.yml && grep -q codeql-action/analyze .github/workflows/codeql.yml && grep -q attest-build-provenance .github/workflows/release.yml
instructions:
  - "Keep `.github/rulesets/main.json` equal to the ruleset of `main` on GitHub: a person imports it by hand after each change."
  - "Pin an action to the commit its tag points to, read from the action's repository (`git ls-remote https://github.com/<owner>/<repo> refs/tags/<tag>`, the `^{}` line for an annotated tag), never from memory; when you cannot read it, write no SHA and say which pins are missing."
  - "Never turn a failing vulnerability scan green by silencing it: no ignore rule, no lower `vulnerabilities.fail_on`, no removed or skipped job. Fix it by updating the dependency. When no fix exists or the vulnerable code is not reachable, propose one ignore rule that names the vulnerability and its reason, in a pull request of its own, and leave it to a person to approve and merge, whatever `review.by` says."
  - "Never describe a vulnerability that is not yet public in an issue, a change, a pull request, a commit message or a release note. It goes to the forge's private channel until its advisory is published: a draft security advisory on GitHub, a confidential issue on GitLab. Sort a finding by what you can name: the lower-trust principal, its input, the control, the boundary crossed and the result. All five make a vulnerability; neither a principal nor a boundary makes a hardening note, which may be public; anything in between, write nothing public and ask a person."
  - "Never turn a failing code scan green by silencing it: no dismissed alert, no excluded path, no removed query or rule, no lower `code_scanning.fail_on`. Fix the code, tests included. When the finding is a false positive, propose the exclusion with its reason, in a pull request of its own, and leave it to a person to dismiss or merge, whatever `review.by` says."
traits:
  forge:
    vendor: github
    gate: blocking
    audit: zizmor
    integration: none
  vulnerabilities:
    sbom: none
    scanner: grype
    fail_on: critical
  supply_chain:
    build_level: 2
  code_scanning:
    tool: codeql
    fail_on: high
---

# Des contrôles qui bloquent la fusion

## Status

Accepted

## Context

Quatre conventions d'ontrack-engineering avaient été réglées au plus bas, car le dépôt était cru privé :

- l'[ADR-0011, forge et CI](../ontrack-engineering/ADR-0011-forge-and-ci.md) ;
- l'[ADR-0019, vulnérabilités](../ontrack-engineering/ADR-0019-vulnerabilities.md) ;
- l'[ADR-0021, provenance](../ontrack-engineering/ADR-0021-build-provenance.md) ;
- l'[ADR-0024, analyse du code](../ontrack-engineering/ADR-0024-code-scanning.md).

Trois d'entre elles demandaient leur remplacement quand le dépôt serait public. Il l'est, et ces outils y sont gratuits.

## Decision

Un contrôle rouge empêche la fusion.

| Contrôle | Ce qui bloque |
| --- | --- |
| `check` | Un test, une règle d'écriture, une convention, ou une alerte de zizmor sur les workflows |
| `scan` | Une vulnérabilité critique qui a un correctif, selon Grype |
| CodeQL | Une alerte de gravité haute ou critique dans le code |

- **Le zip de chaque version** porte une preuve d'origine, signée par GitHub.
- **La règle de `main`** vit sur GitHub. Le dépôt en garde une copie à importer.
- **zizmor vient de mise**, et non de son action : le même outil sert sur un poste et dans la CI.
- **Pas d'inventaire des composants** (SBOM) : le plugin n'embarque aucune dépendance.

## Consequences

### Positive

- Une pull request rouge ne peut plus entrer par mégarde.
- Chacun peut vérifier d'où vient le zip.

### Negative

- Sur la pull request de version, ouverte par un robot, une personne doit approuver le lancement des contrôles.
- Une vulnérabilité publiée ailleurs peut bloquer une pull request sans rapport.
- Jusqu'à `ontrack-engineering` 0.16, aucun contrôle ne compare la règle de GitHub à cette décision.

### Neutral

- Une branche en retard sur `main` peut être fusionnée (`integration: none`).

## Alternatives Considered

### Avertir sans bloquer

Plus simple pour les versions, mais un contrôle rouge pourrait être fusionné.

### Un jeton à part pour release-please

Les contrôles partiraient seuls. Il faudrait créer ce jeton, le garder et le renouveler.

## References

- [Protection de la fusion par l'analyse du code](https://docs.github.com/en/code-security/concepts/code-scanning/merge-protection)
- [Approuver les workflows d'une pull request de robot](https://github.blog/changelog/2026-06-11-bot-created-pull-requests-can-run-workflows-if-approved/)
