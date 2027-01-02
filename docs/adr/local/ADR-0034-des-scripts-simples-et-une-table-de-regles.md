---
adr: ADR-0034
slug: des-scripts-simples-et-une-table-de-regles
title: Des scripts simples et une table de règles
status: accepted
date: 2027-01-02
authors: [Tristan Rivoallan]
supersedes: [ADR-0024]
check: node --test tests/rules_schema.test.mjs
instructions:
  - "Keep each shipped script standalone, on Python's standard library alone. Check what it reads from outside where it reads it, and refuse with a message that says what to fix. Describe a setting only in `scripts/settings.py`."
  - "Describe the shape of `scripts/rules.json` in `scripts/rules.schema.json`. Check it in the tests, never at run time: Python has no validator of its own."
traits:
  architecture:
    pattern: monolithic
  validation:
    boundary: stdlib
    data_files: json-schema
---

# Des scripts simples et une table de règles

## Status

Accepted

## Context

L'ADR-0024 (des scripts simples, sans garde-fou) ne prévoyait aucun schéma, faute de fichier de données. L'ADR-0033 (un garde-fou, là où Claude le fait tourner) en apporte un : la table de ce qui est refusé.

## Decision

Le reste de l'ADR-0024 tient. Une chose s'ajoute.

- **Les règles sont des données**, dans une table JSON. Le garde-fou et l'ouverture du topo la lisent.
- **Un JSON Schema** la décrit, et un test la vérifie. Rien n'est à installer chez la personne.
- **Le mode et les identifiants** restent dans le code : un schéma fixe ne les connaît pas.

## Consequences

### Positive

- Une seule liste sert au garde-fou, à l'ouverture, au skill et à la documentation.

### Negative

- Le test emploie Ajv, que commitlint apporte. Si commitlint s'en passe un jour, il faudra l'ajouter.

## Alternatives Considered

### Valider chaque appel par un schéma

Il faudrait livrer un validateur avec le plugin.

### Tout écrire en Python

La liste serait recopiée à plusieurs endroits.

## References

- [ADR-0024, scripts simples](ADR-0024-des-scripts-simples-sans-garde-fou.md)
