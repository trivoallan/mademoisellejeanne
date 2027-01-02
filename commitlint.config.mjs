// Commit format of local ADR-0022. CI lints the pull request title with it.
// The scopes are the skills: a new skill adds its own here.
export default {
  extends: ['@commitlint/config-conventional'],
  rules: {
    // Dependabot starts its titles with a capital: "chore: Bump …".
    'subject-case': [0],
    'scope-enum': [2, 'always', [
      'board', 'calendar', 'declutter', 'facts', 'guardrails', 'mail', 'month', 'now', 'pass', 'records', 'review', 'setup',
      'themes', 'welcome',
    ]],
  },
};
