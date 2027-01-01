// Commit format of ADR-0006. CI lints the pull request title with it.
// The scopes are `commits.scopes` in
// docs/adr/ontrack-engineering/ADR-0006-commits.md: change both together.
export default {
  extends: ['@commitlint/config-conventional'],
  rules: {
    'scope-enum': [2, 'always', ['pass', 'board', 'mail', 'calendar', 'records', 'facts', 'guard']],
  },
};
