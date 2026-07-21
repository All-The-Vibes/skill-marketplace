---
date: 2026-07-21
topic: pr-review-workbench
brainstorm_style: kb-brainstorm
---

# PR Review Workbench

## Problem Frame

GitHub pull requests expose comprehensive diffs and metadata but make reviewers
reconstruct intent, behavioral impact, dependencies, risk, and proof across a
flat file-oriented interface. The skill should minimize the information a human
must process for a responsible approval without hiding uncertainty or replacing
the original PR.

## Research Summary

**Findings that shaped requirements:**

- ADHD-oriented action-first output supports a bounded primary surface and
  visible progress, but material proof and risk must never be hidden.
- CodeRabbit Change Stack validates logical cohorts, ordered layers,
  range-anchored summaries, selective diagrams, and stale-snapshot protection.
- GitHub exposes deterministic PR, review, file, commit, comment, and check data.
- Codex skill progressive disclosure supports a small core contract with
  scripts and references loaded only when needed.

**Confidence:** High — primary documentation and a live GitHub repository
establish the data and skill surfaces; subjective quality still needs forward
testing on representative pull requests.

## Requirements

**Repository Inbox**

- R1. Accept a GitHub repository URL or `owner/repo` and render a compact inbox
  of open pull requests.
- R2. Rank the inbox by reviewer attention, behavioral impact, merge readiness,
  stale changes, failing or missing proof, and unresolved review state. Rank
  blockers first, then unknown/partial evidence, then impact and freshness;
  display the reason and break ties by oldest update first.
- R3. Keep each inbox card action-first and visually scannable, with no more
  than five primary facts unless a safety or blocker fact requires expansion.

**PR Evidence Packet**

- R4. Pin every packet to repository identity, PR number, base revision, and
  exact head SHA. Revalidate at collection end, explicit refresh, and every
  credentialed action; an already-open static packet shows only its pinned SHA
  until refreshed.
- R5. Collect metadata, commits, files/hunks, linked issues, reviews, review
  threads, requested reviewers, merge state, and status/check results through
  bounded, paginated GitHub queries. Record every dataset as `complete`,
  `partial`, `forbidden`, `unsupported`, or `stale`; unknown data blocks a
  ready state rather than counting as clean.
- R6. Materialize every selected PR into fresh task-owned scratch for source
  inspection. Disable hooks, recursive submodules, LFS/filter smudge, inherited
  secrets, and unverified secondary repositories; constrain canonical paths and
  verify the fetched commit equals GitHub's advertised head SHA. V1 does not
  execute PR-controlled build or test commands.
- R7. Group changes into logical behavioral cohorts and order foundational
  contracts/data before core behavior, consumers/UI, operations, and proof.
- R8. Classify each behavioral claim as `proved`, `claimed`, `uncertain`, or
  `blocked`; evidence records link to claims through exact GitHub, file, hunk,
  check, or review anchors. `proved` requires matching executable or structural
  evidence, `claimed` has author text only, `uncertain` has incomplete or
  conflicting evidence, and `blocked` lacks a required evidence class.

**Interactive Review Experience**

- R9. Produce inert, self-contained HTML using the interaction grammar from
  `interactive-workflow-workbench`: overview, cohort tabs, per-tab steps,
  decision gates, evidence inspector, keyboard navigation, deep links, and
  explicit terminal states. Escape all PR-controlled content, forbid raw HTML
  and inline event handlers, use a restrictive no-network CSP and no-referrer
  policy, validate link schemes/hosts, and redact secrets from excerpts.
- R10. Make the first screen answer: what changed, what behaves differently,
  what could break, what proves it, and what still needs human inspection. At a
  1440x900 viewport it must require no scrolling and show one decision state,
  at most five short change/risk/proof items total, and one next action.
- R11. Generate diagrams only when they reduce ambiguity for call flows, state
  changes, data models, permissions, migrations, or deployment behavior.
- R12. Keep the original GitHub PR and exact changed ranges one click away.

**Review Actions and Safety**

- R13. Default to read-only review and provide a direct GitHub review link.
- R14. HTML may export or copy a canonical, credential-free review-draft
  payload. A separate foreground Codex/CLI step reloads it, shows authenticated
  account, canonical repository, PR, event, pinned head SHA, body, and immutable
  inline coordinates, then requires explicit confirmation. Immediately before
  submission it refetches the head and fails closed on mismatch or incomplete
  data; after submission it refetches and reports the GitHub review URL and any
  concurrent-push warning. Never retry a mutation after an ambiguous timeout.
- R15. Never embed credentials in HTML, auto-approve, submit against a stale
  SHA, modify code, push commits, or merge a PR as part of review generation.
- R16. Report only `ready for human decision` or `not ready`; never claim that a
  PR is correct or should be approved. `not ready` is mandatory for failing or
  unknown required checks, merge conflicts, changes requested, unresolved
  material threads, stale/mixed snapshots, missing linked-requirement evidence,
  or blocked security/data/API/migration/permission claims. Name the smallest
  evidence needed to unblock the decision.
- R17. Differentiate from CodeRabbit through the minimum-sufficient-evidence
  first screen, explicit claim/proof states, hardened local source inspection,
  and portable offline HTML. Compare both experiences on the same fixtures; if
  this skill does not improve the R10 cognitive-load measures without missing
  material risk, narrow it to the uncovered evidence-briefing layer.

### Initial public package boundary

The first published package implements the fail-closed evidence model, bounded
metadata/files/checks/reviews intake, safe bare-repository inspection preview,
repository inbox switching, offline impact/files/gaps drill-down, and
commit/body-bound review submission. The broader portions of R5-R9 and R14 are
future scope: commits/hunks/issues/threads/merge-state pagination, automatic
scratch materialization, semantic cohort generation, full keyboard step rails,
authenticated-account display, inline coordinates, and post-submit concurrent
push reporting. The live collector therefore remains `not ready` until an agent
inspects pinned source blobs and adds anchored behavioral claims; it must not
pretend the deferred evidence is complete.

## Success Criteria

- In scored fixtures, reviewers recover all known material intent, behavior,
  risk, and proof facts with zero fabricated facts and zero missed material
  risks from the first screen plus flagged drill-downs.
- The first screen meets the R10 viewport/item/action budget and requires fewer
  interactions and lower median time-to-decision than GitHub's native PR view
  in the same fixture exercise.
- Every load-bearing statement links to GitHub or repository evidence.
- High-risk changes force expansion rather than disappearing behind brevity.
- Packets deterministically detect stale SHA and partial GitHub collection at
  the R4 checkpoints.
- The skill passes Codex validation and representative forward tests for a
  small mechanical PR, a multi-layer behavioral PR, stale head, partial API
  data, missing proof, canceled confirmation, and write-back revalidation.
- Both public marketplaces contain the two requested skill packages with
  exact package parity and matching integrity hashes; any unexpected target
  divergence fails synchronization without overwriting it.
- `All-The-Vibes/skill-marketplace` is canonical for these two shared packages;
  synchronization copies reviewed package content and regenerated catalog
  metadata to `Irtechie/agent-marketplace-public` only after target-divergence
  checks pass. The repositories remain independent rather than whole-repo
  mirrors.

## Scope Boundaries

- Not a general code-review finding engine or autonomous merge bot.
- Not a replacement for tests, branch protection, code owners, or original
  GitHub review history.
- No background service, GitHub App, hosted dashboard, or credential storage in
  the first release.
- No execution of PR-controlled build, test, install, hook, filter, submodule,
  or other repository commands in the first release.
- No private marketplace skills or evidence may enter this public repository.

## Key Decisions

- Repository inbox followed by one-PR drill-in: matches the user's desired
  repo-first workflow and bounds cognitive load.
- Hardened source materialization for selected PRs: diff-only review cannot
  establish sufficient context, while PR-controlled execution is out of scope.
- Inert HTML plus a separate authenticated preview/confirm CLI step: preserves
  a visual workflow without putting credentials or hidden mutations in static
  output.
- `pr-review-workbench` is the public skill name: short, action-oriented, and
  distinct from generic defect-finding review tools.
- Package ownership: `All-The-Vibes/skill-marketplace` authors these shared
  packages; `Irtechie/agent-marketplace-public` receives reviewed synchronized
  copies without becoming a repository mirror.

## Dependencies / Assumptions

- [safe-assumption] `gh` is the first supported authenticated GitHub client. It
  is replaceable because collection/write-back contracts remain tool-neutral;
  tests will use captured fixtures and a live public PR smoke check.
- [safe-assumption] The new skill may invoke `interactive-workflow-workbench`
  when installed but must remain usable with its own bundled HTML contract. A
  standalone fixture test will catch accidental hard dependency.
- [safe-assumption] Existing GitHub check results may be summarized, but V1 does
  not execute PR-controlled commands. This is reversible in a later isolated
  runner; fixtures prove that unavailable proof blocks readiness now.

## Alternatives Considered

- Prose-only summary: rejected because it cannot support guided inspection or
  evidence drill-down.
- GitHub diff only: rejected because integration impact and proof quality often
  require surrounding code and local checks.
- Automatic write-back: rejected because approval is a human authority boundary.
- Hosted review service: parked because it adds auth, storage, deployment, and
  operational scope before the skill workflow is proven.

## Slice Candidates (advisory for /kb-plan)

- Repository inbox — rank and explain open PR attention/readiness.
- Evidence collection — capture SHA-pinned GitHub and local proof data.
- Approval brief — produce the five-question minimum-evidence overview.
- Interactive walkthrough — navigate logical cohorts, impacts, and evidence.
- Confirmed review actions — export an inert draft, then preview and submit it
  safely through a separate foreground CLI step.
- Marketplace release — validate, forward-test, catalog, and synchronize both
  requested public skills.

## Outstanding Questions

### Resolve Before Planning

- None.

### Deferred to Planning

- [defer-to-planning][Affects R5][Technical] Choose bounded query partitioning
  and fixture shape after inspecting `gh` JSON availability.
- [defer-to-planning][Affects R6][Technical] Implement the cross-platform
  hardened materialization contract without executing repository code.
- [defer-to-planning][Affects R9][Technical] Choose the smallest bundled HTML
  template that remains standalone without duplicating the full workbench skill.

### Parked / Out of Scope

- [parked][Affects R15] Autonomous approval or merge — forbidden claim: the
  first release may not submit an unconfirmed review or merge a PR.
- [parked][Affects R1] Hosted multi-repository dashboard — forbidden claim: the
  first release is not a persistent service.

## Next Steps

-> /kb-plan
