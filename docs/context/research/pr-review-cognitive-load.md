# PR Review Cognitive Load

Checked: 2026-07-21
Budget mode: standard

## Question

What should a public Codex skill collect and show so a reviewer can understand
and responsibly approve a pull request with the least necessary cognitive load?

## Findings

1. `ayghri/i-have-adhd` validates action-first output, numbered steps, bounded
   primary lists, visible progress, and suppressed tangents. Those constraints
   should shape the default surface, but proof, risk, blockers, and safety must
   expand past the cap when necessary.
2. CodeRabbit Change Stack validates logical cohorts and ordered layers over an
   alphabetical file list. Its range-anchored summaries, selective diagrams,
   keyboard navigation, stale-snapshot protection, and GitHub review write-back
   are the closest current analogue.
3. GitHub exposes pull-request metadata, commits, changed files, reviews,
   comments, requested reviewers, and check runs. Collection can be
   deterministic and SHA-pinned before an agent interprets behavioral impact.
4. A diff cannot prove integration behavior by itself. Selected PRs need
   hardened task-owned materialization for surrounding-code inspection. PR
   commands are untrusted code and remain out of the first release.
5. Codex skills use progressive disclosure: concise trigger metadata, a focused
   `SKILL.md`, and scripts/references/assets loaded only when selected.

## Sources

- https://github.com/ayghri/i-have-adhd
- https://docs.coderabbit.ai/pr-reviews/change-stack
- https://docs.coderabbit.ai/pr-reviews/walkthroughs
- https://docs.github.com/en/rest/pulls
- https://docs.github.com/en/rest/checks/runs
- https://developers.openai.com/codex/codex-manual.md

## Applies When

- Designing the `pr-review-workbench` skill.
- Evaluating compact PR summaries, interactive review packets, or approval
  write-back behavior.

## Stale When

- GitHub changes PR/review/check APIs materially.
- Codex changes the public skill package contract.
- New review tools materially change the cohort/layer interaction baseline.

## Rejected Approaches

- A prose-only PR summary: too easy to hide relationships, evidence gaps, and
  stale state.
- Diff-only approval recommendation: insufficient context for callers,
  migrations, integration behavior, and test validity.
- Direct approval from static HTML: would require unsafe credential handling
  or obscure the final write action.
- Always-maximal detail: defeats the cognitive-load objective.

## Impact On Current Project

Build a public, self-contained Codex skill that creates a repository inbox and
SHA-pinned HTML review workbench. Keep the default surface to minimum sufficient
evidence, force expansion for high-risk changes, and require preview/confirm
before GitHub comments or review submission.
