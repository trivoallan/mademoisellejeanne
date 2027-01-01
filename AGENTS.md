<!-- ontrack:begin -->
## Project instructions (ontrack)

When asked to review, rule on or supersede an ADR, run `npx -p @trivoallan/ontrack ontrack review [adr]` and follow its output. When asked to record a new decision, run `npx -p @trivoallan/ontrack ontrack decide` and follow its output. Before pushing, run `npx -p @trivoallan/ontrack ontrack check` and fix what it reports.

### Skills follow the Agent Skills format (local/ADR-0001-skills-follow-the-agent-skills-format)

```yaml
skills:
  format: agentskills.io
```

- Write every skill to the Agent Skills specification, https://agentskills.io/specification. In the frontmatter of a `SKILL.md`, use only the fields it defines, and give `name` the name of the folder.
- Keep only `SKILL.md` at the root of a skill. What an agent reads on demand goes in `references/`, what it runs in `scripts/`, and templates or data in `assets/`, each linked from `SKILL.md` by a relative path.

### Record architecture decisions (ontrack-engineering/ADR-0001-record-architecture-decisions)

```yaml
record-architecture-decisions:
  format: nygard
```

### Commits (ontrack-engineering/ADR-0006-commits)

```yaml
commits:
  scopes: [pass, board, mail, calendar, records, facts, guard]
  tool: commitlint
```

### Delivery (ontrack-engineering/ADR-0012-delivery)

```yaml
delivery:
  target: none
  environments: []
  release_tool: release-please
  release_notes: highlights
  registry: none
deployment:
  manifests: none
```

### Secrets (ontrack-engineering/ADR-0015-secrets)

```yaml
secrets:
  storage: keychain
  guard: gitleaks
```

- Never write a secret's value into a file or a commit; read it through the mechanism `secrets.storage` names.
- When a secret has been pushed, do not rewrite history to remove it, no `git filter-repo`, no rebase, no force-push: say it must be revoked at its provider and a new one issued, and leave the history as it is.

### License (ontrack-engineering/ADR-0023-license)

```yaml
license:
  spdx: AGPL-3.0-or-later
```

### Not yet decided

- Localization (ontrack-engineering/ADR-0002-localization)
- Software architecture (ontrack-engineering/ADR-0003-architecture)
- Languages (ontrack-engineering/ADR-0004-languages)
- Validation (ontrack-engineering/ADR-0005-validation)
- Tests (ontrack-engineering/ADR-0007-tests)
- Documentation (ontrack-engineering/ADR-0008-documentation)
- Branching (ontrack-engineering/ADR-0009-branching)
- Architecture documentation (ontrack-engineering/ADR-0010-architecture-documentation)
- Forge and continuous integration (ontrack-engineering/ADR-0011-forge-and-ci)
- Frontend (ontrack-engineering/ADR-0013-frontend)
- Work tracking (ontrack-engineering/ADR-0014-work-tracking)
- Changes (ontrack-engineering/ADR-0016-changes)
- Agent tooling (ontrack-engineering/ADR-0017-agent-tooling)
- Dependencies (ontrack-engineering/ADR-0018-dependencies)
- Vulnerabilities (ontrack-engineering/ADR-0019-vulnerabilities)
- Adding a dependency (ontrack-engineering/ADR-0020-adding-dependencies)
- Build provenance (ontrack-engineering/ADR-0021-build-provenance)
- Review and merge (ontrack-engineering/ADR-0022-review-and-merge)
- Code scanning (ontrack-engineering/ADR-0024-code-scanning)
- Tools outside the package manager (ontrack-engineering/ADR-0025-tools)
- Agent identity (ontrack-engineering/ADR-0026-agent-identity)
- Infrastructure (ontrack-engineering/ADR-0027-infrastructure)
- Writing (ontrack-engineering/ADR-0028-writing)
- Reading load (ontrack-engineering/ADR-0029-reading-load)
- Pipeline optimization (ontrack-engineering/ADR-0030-pipeline-optimization)
- Task runner (ontrack-engineering/ADR-0031-task-runner)

<!-- ontrack:end -->
