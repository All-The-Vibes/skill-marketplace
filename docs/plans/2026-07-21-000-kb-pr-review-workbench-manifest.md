---
type: kb-manifest
kb_id: kb-2026-07-21-pr-review-workbench
brainstorm_path: docs/brainstorms/2026-07-21-pr-review-workbench-requirements.md
created: 2026-07-21
status: reviewed
workflow_shape: "skill-bundle-change"
objective_contract: true
done_check:
  kind: command_exit
  command: "powershell -NoProfile -ExecutionPolicy Bypass -File scripts/release-check.ps1"
  expect: 0
  why: "Validates both skills, deterministic tests, catalog hashes, public-safety scan, and cross-repository package parity."
model_tier_contract:
  allowed: [small, medium, large]
  default: medium
model_selection_contract:
  timing: work-time
  catalog: host-native-plus-user
  fallback: same-tier-then-higher-then-current
  automatic_downgrade: false
gate_ledger:
  - gate_id: brainstorm-to-plan
    owner_skill: kb-brainstorm
    status: passed
    required_evidence:
      - "requirements exists"
      - "Question Gate classified"
      - "Resolve Before Planning empty"
      - "review blockers resolved"
    proof:
      - docs/brainstorms/2026-07-21-pr-review-workbench-requirements.md
    blockers:
    passed_at: "2026-07-21"
    allowed_next_action: "kb-plan docs/brainstorms/2026-07-21-pr-review-workbench-requirements.md"
  - gate_id: plan-to-work
    owner_skill: kb-plan
    status: passed
    required_evidence:
      - "manifest exists"
      - "three slice plans exist"
      - "DAG is acyclic"
      - "slice contracts complete"
    proof:
      - docs/plans/2026-07-21-000-kb-pr-review-workbench-manifest.md
      - docs/plans/2026-07-21-001-pr-inbox-evidence-plan.md
      - docs/plans/2026-07-21-002-pr-html-workbench-plan.md
      - docs/plans/2026-07-21-003-review-actions-release-sync-plan.md
    blockers:
    passed_at: "2026-07-21"
    allowed_next_action: "kb-work docs/plans/2026-07-21-000-kb-pr-review-workbench-manifest.md"
  - gate_id: slice-slice-001-to-done
    owner_skill: kb-work
    status: passed
    required_evidence:
      - "implementation finished"
      - "scope check passed"
      - "protected oracle recorded"
      - "deterministic and functional checks passed"
      - "regression snapshot captured"
      - "proof check passed"
    proof:
      - tests/test_pr_review_workbench.py
      - skills/pr-review-workbench/scripts/pr_review_workbench.py
      - tests/fixtures/pr-small.json
      - tests/fixtures/pr-layered.json
      - docs/plans/2026-07-21-001-pr-inbox-evidence-plan.md
      - scripts/release-check.ps1
    blockers:
    passed_at: "2026-07-21"
    allowed_next_action: "kb-work docs/plans/2026-07-21-000-kb-pr-review-workbench-manifest.md"
  - gate_id: slice-slice-002-to-done
    owner_skill: kb-work
    status: passed
    required_evidence:
      - "implementation finished"
      - "scope check passed"
      - "protected oracle preserved"
      - "structural and browser checks passed"
      - "regression snapshot captured"
      - "proof check passed"
    proof:
      - tests/test_pr_review_workbench.py
      - tests/pr_review_workbench_browser.mjs
      - skills/pr-review-workbench/SKILL.md
      - skills/pr-review-workbench/references/evidence-contract.md
      - skills/pr-review-workbench/scripts/pr_review_workbench.py
      - scripts/release-check.ps1
    blockers:
    passed_at: "2026-07-21"
    allowed_next_action: "kb-work docs/plans/2026-07-21-000-kb-pr-review-workbench-manifest.md"
  - gate_id: slice-slice-003-to-done
    owner_skill: kb-work
    status: passed
    required_evidence:
      - "implementation finished"
      - "scope check passed"
      - "protected oracle preserved"
      - "action and release checks passed"
      - "regression snapshot captured"
      - "proof check passed"
    proof:
      - tests/test_pr_review_workbench.py
      - scripts/release-check.ps1
      - catalog/skills.json
      - scripts/verify.ps1
      - skills/pr-review-workbench/scripts/pr_review_workbench.py
      - README.md
    blockers:
    passed_at: "2026-07-21"
    allowed_next_action: "kb-work docs/plans/2026-07-21-000-kb-pr-review-workbench-manifest.md"
  - gate_id: work-to-complete
    owner_skill: kb-work
    status: passed
    required_evidence:
      - "all slice gates passed"
      - "final release check passed"
      - "no unresolved P0 or P1 findings"
      - "board and manifest synchronized"
      - "scope verified files populated"
    proof:
      - scripts/release-check.ps1
      - todo-done.md
      - docs/plans/2026-07-21-000-kb-pr-review-workbench-manifest.md
      - .kb/snapshots/slice-003.json
      - catalog/skills.json
    blockers:
    passed_at: "2026-07-21"
    allowed_next_action: "kb-finalize docs/plans/2026-07-21-000-kb-pr-review-workbench-manifest.md"
  - gate_id: complete-to-ship
    owner_skill: kb-finalize
    status: passed
    required_evidence:
      - "final deterministic and objective checks passed"
      - "every slice proof check is recorded"
      - "functional CLI and browser coverage is recorded"
      - "multi-agent review completed"
      - "P0 and P1 findings resolved"
      - "follow-up resolution completed"
      - "proof and demo evidence recorded"
      - "compound and learning cadence completed"
      - "project memory and maintenance refreshed"
      - "cleanup completed"
    proof:
      - scripts/release-check.ps1
      - tests/test_pr_review_workbench.py
      - tests/pr_review_workbench_browser.mjs
      - docs/plans/2026-07-21-000-kb-pr-review-workbench-manifest.md
      - docs/solutions/best-practices/fail-closed-pr-review-artifacts-2026-07-21.md
      - docs/context/PROJECT.md
      - docs/context/operations/testing.md
      - docs/context/memory-maintenance.md
      - todo-done.md
      - catalog/skills.json
    blockers:
    passed_at: "2026-07-21"
    allowed_next_action: "kb-complete docs/plans/2026-07-21-000-kb-pr-review-workbench-manifest.md"
finalization_notes:
  - "review-mode: multi-agent; three read-only reviewer bundles covered correctness/security/reliability, tests/CLI/agent-native behavior, and structure/standards/learnings"
  - "review: P0=0 P1=5(resolved or narrowed to explicit first-release scope) P2=6(rectified or documented) P3=0"
  - "follow-up-resolution: resolved 11, logged 0, blocked 0"
  - "proof: scripts/release-check.ps1 exit 0 with 16 tests, two Codex validations, whole-package hashes, safety scan, and exact parity"
  - "browser-proof: tests/pr_review_workbench_browser.mjs exit 0 at 1440x900; inbox switch, tabs, console, and network assertions passed"
  - "compound: wrote docs/solutions/best-practices/fail-closed-pr-review-artifacts-2026-07-21.md"
  - "learn: no separate instinct promoted; the new skill and solution doc are the narrow owning artifacts"
  - "evolve: skipped; completion cadence 1 of 5"
  - "kb-map-refresh: done - docs/context/PROJECT.md and docs/context/operations/testing.md"
  - "memory-maintenance: counters updated; no unresolved signals"
  - "compact: skipped - no startup bloat"
  - "cleanup: generated QA screenshots pruned; observations log absent"
  - "alerts: none"
scope-verified-files:
  - .gitignore
  - README.md
  - catalog/skills.json
  - docs/brainstorms/2026-07-21-pr-review-workbench-requirements.md
  - docs/context/research/README.md
  - docs/context/research/pr-review-cognitive-load.md
  - docs/context/PROJECT.md
  - docs/context/kb/kb-completions.txt
  - docs/context/memory-maintenance.md
  - docs/context/operations/testing.md
  - docs/plans/2026-07-21-000-kb-pr-review-workbench-manifest.md
  - docs/plans/2026-07-21-001-pr-inbox-evidence-plan.md
  - docs/plans/2026-07-21-002-pr-html-workbench-plan.md
  - docs/plans/2026-07-21-003-review-actions-release-sync-plan.md
  - docs/solutions/best-practices/fail-closed-pr-review-artifacts-2026-07-21.md
  - scripts/release-check.ps1
  - scripts/verify.ps1
  - skills/interactive-workflow-workbench/SKILL.md
  - skills/interactive-workflow-workbench/agents/openai.yaml
  - skills/interactive-workflow-workbench/examples/review-gate-workbench.html
  - skills/pr-review-workbench/SKILL.md
  - skills/pr-review-workbench/agents/openai.yaml
  - skills/pr-review-workbench/references/evidence-contract.md
  - skills/pr-review-workbench/scripts/pr_review_workbench.py
  - tests/__init__.py
  - tests/fixtures/pr-layered.json
  - tests/fixtures/pr-small.json
  - tests/pr_review_workbench_browser.mjs
  - tests/test_pr_review_workbench.py
  - todo-done.md
  - todo.md
slices:
  - id: slice-001
    title: "Collect a bounded repository inbox and PR evidence packet"
    path: docs/plans/2026-07-21-001-pr-inbox-evidence-plan.md
    blockers: []
    verification: tdd
    test_level: functional-cli
    functional_risk: broad
    model_tier: large
    model_tier_reason: "Untrusted GitHub data, hardened source materialization, partial snapshots, and fail-closed readiness require security-sensitive cross-boundary judgment."
    model_requirements: ["Python stdlib", "GitHub CLI contract", "security boundary reasoning", "fixture-based CLI proof"]
    escalation_triggers: ["collector executes repository code", "partial data can rank as ready", "materialization inherits credentials or filters"]
    proof_check: {kind: command_exit, command: "python -m unittest tests.test_pr_review_workbench.PrEvidenceTests -v", expect: 0}
    hitl: false
    status: done
    owner: agent
    notes:
      - "router-unavailable: binary-not-found; reasoner-required because the slice is security-sensitive and the current reasoner satisfies the planned large-tier authority and tool floor"
      - "manifest-validator: unavailable; portable objective contract verified directly"
      - "packet-validator: unavailable; slice plan is the bounded context packet"
      - "scope-forecast: loaded 4 expected files + 0 convention-matched tests"
      - "scope-check: forecast=4 changed=5 discovered=1 unexplained=0"
      - "proof: python -m unittest tests.test_pr_review_workbench.PrEvidenceTests -v; exit 0; 6 tests"
      - "qa: py_compile and git diff --check passed; functional CLI exercised; snapshot .kb/snapshots/slice-001.json"
      - "memory-impact: durable; package documentation is the owning durable surface"
  - id: slice-002
    title: "Render the minimum-sufficient-evidence HTML workbench"
    path: docs/plans/2026-07-21-002-pr-html-workbench-plan.md
    blockers: [slice-001]
    verification: tdd
    test_level: functional-browser
    functional_risk: broad
    model_tier: large
    model_tier_reason: "The public HTML must preserve cognitive-load, evidence, accessibility, injection, and offline safety contracts simultaneously."
    model_requirements: ["secure HTML escaping", "interactive workflow design", "browser/structural verification", "progressive disclosure"]
    escalation_triggers: ["untrusted text becomes executable markup", "first screen requires scrolling", "claims lose evidence anchors"]
    proof_check: {kind: command_exit, command: "python -m unittest tests.test_pr_review_workbench.RenderTests -v", expect: 0}
    hitl: false
    status: done
    owner: agent
    notes:
      - "router-unavailable: binary-not-found; reasoner-required because secure rendering and cognitive-load policy require the planned large-tier authority"
      - "packet-validator: unavailable; slice plan is the bounded context packet"
      - "regression-verify: PASS 1/1 snapshots before implementation"
      - "scope-forecast: loaded 5 expected files + 0 convention-matched tests"
      - "scope-check: forecast=5 changed=6 discovered=1 unexplained=0"
      - "proof: python -m unittest tests.test_pr_review_workbench.RenderTests -v; exit 0; 4 tests"
      - "qa: Playwright 1440x900 interaction passed; screenshot .kb/qa-screenshots/slice-002.png; snapshot .kb/snapshots/slice-002.json"
      - "memory-impact: durable; package documentation is the owning durable surface"
  - id: slice-003
    title: "Prepare confirmed review actions and publish synchronized packages"
    path: docs/plans/2026-07-21-003-review-actions-release-sync-plan.md
    blockers: [slice-002]
    verification: integration
    test_level: full
    functional_risk: broad
    model_tier: large
    model_tier_reason: "Authenticated write-back, stale-SHA prevention, catalog integrity, and cross-repository synchronization carry external authority and release risk."
    model_requirements: ["dry-run mutation proof", "SHA revalidation", "Codex skill validation", "exact package parity"]
    escalation_triggers: ["mutation occurs without confirmation", "ambiguous timeout retries", "unexpected target drift", "private content scan hit"]
    proof_check: {kind: command_exit, command: "powershell -NoProfile -ExecutionPolicy Bypass -File scripts/release-check.ps1", expect: 0}
    hitl: false
    status: done
    owner: agent
    notes:
      - "router-unavailable: binary-not-found; reasoner-required because authenticated action and release integrity require the planned large-tier authority"
      - "packet-validator: unavailable; slice plan is the bounded context packet"
      - "regression-verify: PASS 2/2 snapshots before implementation"
      - "scope-forecast: loaded 6 expected files + 0 convention-matched tests"
      - "scope-check: forecast=6 changed=7 discovered=1 unexplained=0"
      - "proof: powershell -NoProfile -ExecutionPolicy Bypass -File scripts/release-check.ps1; exit 0; 16 tests and parity passed"
      - "qa: both marketplace verification scripts and git diff --check passed; snapshot verify PASS 3/3"
      - "memory-impact: durable; package and release documentation refreshed"
---

# KB: PR Review Workbench

## Origin

Brainstorm: `docs/brainstorms/2026-07-21-pr-review-workbench-requirements.md`

## Workflow Shape

`skill-bundle-change` — one new public skill, shared renderer contract, scripts,
tests, catalog updates, and exact cross-repository synchronization.

## Slice Overview

| # | Slice | Blocked By | Verification | HITL | Status |
|---|---|---|---|---|---|
| 1 | Repository inbox and evidence packet | - | TDD functional CLI | no | done |
| 2 | Minimum-evidence HTML workbench | 1 | TDD functional browser | no | done |
| 3 | Confirmed review actions and synchronized release | 2 | integration/full | no | done |
