---
kb_id: kb-2026-07-21-pr-review-workbench
slice_id: slice-001
title: "Collect a bounded repository inbox and PR evidence packet"
blockers: []
verification: tdd
test_level: functional-cli
functional_risk: broad
model_tier: large
model_tier_reason: "Security-sensitive collection and materialization must fail closed across partial GitHub data and hostile PR content."
model_requirements: ["Python stdlib", "GitHub CLI", "fixture tests", "security constraints"]
escalation_triggers: ["repository code executes", "unknown data becomes ready", "head SHA changes during collection"]
proof_check: {kind: command_exit, command: "python -m unittest tests.test_pr_review_workbench.PrEvidenceTests -v", expect: 0}
hitl: false
expected_files:
  - {path: "skills/pr-review-workbench/scripts/pr_review_workbench.py", op: create, scope: "Bounded gh collection, deterministic ranking, claim states, and hardened materialization."}
  - {path: "tests/test_pr_review_workbench.py", op: create, scope: "Fixture-based inbox, partial-data, SHA, and materialization tests."}
  - {path: "tests/fixtures/pr-small.json", op: create, scope: "Mechanical PR fixture."}
  - {path: "tests/fixtures/pr-layered.json", op: create, scope: "Behavioral multi-layer PR fixture."}
protected_oracles:
  - {path: "tests/test_pr_review_workbench.py", role: "collector behavior oracle", sha256: "0e28e42f565a3820a9f95c6073bb10608e3d4ccc420ebc901870ef20eeba5325", update_policy: "updated after review findings expanded the protected failure-path oracle"}
status: done
owner: agent
notes:
  - "RED: import failed because pr_review_workbench did not exist"
  - "GREEN: python -m unittest tests.test_pr_review_workbench.PrEvidenceTests -v; 6 tests passed"
  - "qa: py_compile and git diff --check passed; no standalone linter configured"
  - "functional-test: functional-cli public surface exercised with real fixture and output file"
  - "snapshot: .kb/snapshots/slice-001.json"
  - "scope-check: forecast=4 changed=5 discovered=1 unexplained=0"
  - "scope-discovery: tests/__init__.py - required Python unittest package marker"
  - "memory-impact: durable; public CLI evidence and materialization contracts documented in the skill package; refresh handled by package docs"
---

# Repository Inbox and Evidence Packet

## Build

Deliver a CLI that accepts captured fixture data or a GitHub repository/PR,
partitions bounded queries, records per-dataset completeness, ranks inbox cards
with visible reasons, and emits a SHA-pinned normalized JSON packet. Source
materialization must disable hooks, filters, LFS smudge, and submodules and must
never execute repository code.

## Acceptance

- Unknown/partial evidence blocks readiness and ranks ahead of clean work.
- Start/end SHA mismatch marks the packet stale.
- Ranking is deterministic with blocker-first and oldest-update tie-breaking.
- Hostile titles/comments remain inert data.
- Materialization command is previewable and uses no inherited secrets.

## Scope Boundary

No HTML, review mutation, build, test, install, hook, filter, or submodule execution.
