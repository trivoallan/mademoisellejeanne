---
adr: ADR-0001
slug: skills-follow-the-agent-skills-format
title: Skills follow the Agent Skills format
status: accepted
date: 2027-01-01
authors: [Tristan Rivoallan]
supersedes: []
check: python3 scripts/check_skills.py
instructions:
  - "Write every skill to the Agent Skills specification, https://agentskills.io/specification. In the frontmatter of a `SKILL.md`, use only the fields it defines, and give `name` the name of the folder."
  - "Keep only `SKILL.md` at the root of a skill. What an agent reads on demand goes in `references/`, what it runs in `scripts/`, and templates or data in `assets/`, each linked from `SKILL.md` by a relative path."
traits:
  skills:
    format: agentskills.io
---

# Skills follow the Agent Skills format

## Status

Accepted

## Context

The plugin is made of skills. When this was decided, its seven skills had a
`description` and no `name`, which Claude Code accepts and the
[Agent Skills specification](https://agentskills.io/specification) does not.
The sheets on Gmail, Google Calendar and Trello sat next to `SKILL.md`. The
script that opens a pass was at the root of the plugin, and its skill reached
it through `${CLAUDE_PLUGIN_ROOT}`, a variable of Claude Code.

## Decision

Every skill follows the Agent Skills specification, its recommended folders
included: `references/`, `scripts/` and `assets/`. Fields that only one agent
reads, such as those Claude Code adds to the frontmatter, are not used.

`scripts/check_skills.py` checks it on every pull request. A script that no
skill runs, such as the guard, stays in `scripts/` at the root.

## Consequences

### Positive

- The format has a public description, so a contributor or an agent does not
  have to infer it from the existing skills.
- Another agent that supports the format can read the skills.

### Negative

- The features Claude Code adds to the frontmatter are out of reach.
- The check is ours to maintain. It follows the specification as read on
  2027-01-01, and nothing tells us when the specification changes.

### Neutral

- The plugin still depends on Claude: the guard is a Claude Code hook, and
  without it nothing but the text of the skills refuses to send or delete.
- `open.py` shares the config reader of the guard, so the `pass` skill does
  not run when copied out of the plugin.

## Alternatives Considered

### Claude Code's own frontmatter

More fields, such as the choice of a model or of who may invoke the skill. It
ties the skills to one agent, and no skill uses these fields today.

### The required fields only

Conforms just as well, since the folders are a recommendation. Rejected: the
folders are part of the format a reader expects.

### `skills-ref`, the reference validator

Its README says it is for demonstration only, and it does not look at folders
or links.

## References

- [Agent Skills specification](https://agentskills.io/specification), read on
  2027-01-01.
- [skills-ref](https://github.com/agentskills/agentskills/tree/main/skills-ref).
