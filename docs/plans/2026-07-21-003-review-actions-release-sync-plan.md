---
kb_id: kb-2026-07-21-pr-review-workbench
slice_id: slice-003
title: "Prepare confirmed review actions and publish synchronized packages"
blockers: [slice-002]
verification: integration
test_level: full
functional_risk: broad
model_tier: large
model_tier_reason: "External review authority and two-repository release integrity require fail-closed validation."
model_requirements: ["GitHub CLI", "dry-run tests", "hash verification", "cross-repo parity"]
escalation_triggers: ["unconfirmed mutation", "stale payload submits", "target drift is overwritten", "secret scan hit"]
proof_check: {kind: command_exit, command: "powershell -NoProfile -ExecutionPolicy Bypass -File scripts/release-check.ps1", expect: 0}
hitl: false
expected_files:
  - {path: "skills/pr-review-workbench/scripts/pr_review_workbench.py", op: edit, scope: "Foreground preview/confirm review submission with SHA revalidation and no ambiguous retry."}
  - {path: "catalog/skills.json", op: edit, scope: "Add pr-review-workbench hash while retaining interactive-workflow-workbench."}
  - {path: "scripts/verify.ps1", op: edit, scope: "Validate both catalog packages."}
  - {path: "scripts/release-check.ps1", op: create, scope: "Run tests, skill validation, catalog, safety, and cross-repo parity."}
  - {path: "README.md", op: edit, scope: "List both independent public skills."}
  - {path: "tests/test_pr_review_workbench.py", op: edit, scope: "Dry-run confirmation, stale SHA, canceled action, and timeout tests."}
protected_oracles:
  - {path: "tests/test_pr_review_workbench.py", role: "review action oracle", sha256: "0e28e42f565a3820a9f95c6073bb10608e3d4ccc420ebc901870ef20eeba5325", update_policy: "updated after review findings expanded the protected action oracle"}
status: done
owner: agent
notes:
  - "proof: ReviewActionTests passed 4/4; dry-run/cancel/stale-SHA/timeout paths make no retry or unintended mutation"
  - "release: scripts/release-check.ps1 passed 16 tests, two Codex validations, whole-package catalog hashes, safety scan, and exact two-package parity"
  - "qa: both repository verification scripts and git diff --check passed"
  - "scope-check: forecast=6 changed=7 discovered=1 unexplained=0"
  - "scope-discovery: .gitignore - excludes generated QA, snapshot, and Python cache artifacts from publication"
  - "scope-forecast-unused: tests/test_pr_review_workbench.py - action oracles were created during the initial RED setup and preserved unchanged"
  - "sync: exact packages copied to E:/Dev/Tools/agent-marketplace-public after confirming the target branch was clean and the existing workbench package matched"
  - "snapshot: .kb/snapshots/slice-003.json; snapshot verify PASS 3/3"
  - "memory-impact: durable; release, action authority, and parity contracts are documented in the package and README"
---

# Confirmed Actions and Synchronized Release

## Build

Add a foreground CLI path that reloads an inert review draft, previews identity
and immutable targets, revalidates SHA, requires explicit confirmation, submits
once, and reports the GitHub URL. Validate and synchronize the two exact skill
packages into `Irtechie/agent-marketplace-public` without treating either whole
repository as a mirror.

## Acceptance

- Dry-run and cancellation never mutate GitHub.
- Stale or incomplete data fails closed before mutation.
- Ambiguous mutation timeout is never retried automatically.
- Both skill packages pass Codex validation and package parity checks.
- Catalog contains the two requested skills with current hashes.

## Scope Boundary

No merge action, autonomous approval, credential storage, or overwrite of
unexpected target divergence.
