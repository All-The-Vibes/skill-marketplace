---
kb_id: kb-2026-07-21-pr-review-workbench
slice_id: slice-002
title: "Render the minimum-sufficient-evidence HTML workbench"
blockers: [slice-001]
verification: tdd
test_level: functional-browser
functional_risk: broad
model_tier: large
model_tier_reason: "Secure rendering and cognitive-load constraints span content, accessibility, interaction, and evidence traceability."
model_requirements: ["HTML/CSS/JS", "context-aware escaping", "offline CSP", "workflow visualization"]
escalation_triggers: ["raw PR HTML executes", "network dependency appears", "material facts are hidden"]
proof_check: {kind: command_exit, command: "python -m unittest tests.test_pr_review_workbench.RenderTests -v", expect: 0}
hitl: false
expected_files:
  - {path: "skills/pr-review-workbench/SKILL.md", op: create, scope: "Public Codex workflow contract and trigger metadata."}
  - {path: "skills/pr-review-workbench/agents/openai.yaml", op: create, scope: "Codex UI metadata."}
  - {path: "skills/pr-review-workbench/references/evidence-contract.md", op: create, scope: "Readiness, claim state, and cognitive-load rubric."}
  - {path: "skills/pr-review-workbench/scripts/pr_review_workbench.py", op: edit, scope: "Offline HTML renderer and review-draft export."}
  - {path: "tests/test_pr_review_workbench.py", op: edit, scope: "Escaping, CSP, first-screen, cohort, and anchor assertions."}
protected_oracles:
  - {path: "tests/test_pr_review_workbench.py", role: "renderer behavior oracle", sha256: "0e28e42f565a3820a9f95c6073bb10608e3d4ccc420ebc901870ef20eeba5325", update_policy: "updated after review findings expanded the protected selection oracle"}
status: done
owner: agent
notes:
  - "RED: browser proof found the decision surface exceeded the 1440x900 viewport"
  - "GREEN: RenderTests passed 4/4 and the Playwright flow passed after layout and inbox-selection repairs"
  - "qa: browser interaction, no external requests, no console errors, screenshot .kb/qa-screenshots/slice-002.png"
  - "scope-check: forecast=5 changed=6 discovered=1 unexplained=0"
  - "scope-discovery: tests/pr_review_workbench_browser.mjs - required executable browser assertion"
  - "scope-forecast-unused: tests/test_pr_review_workbench.py - renderer oracles were created in the prior RED setup and did not require further edits"
  - "snapshot: .kb/snapshots/slice-002.json"
  - "memory-impact: durable; cognitive-load and evidence contracts live in SKILL.md and references/evidence-contract.md"
---

# Minimum-Evidence HTML Workbench

## Build

Render normalized packets into portable HTML with one no-scroll decision surface,
logical cohort tabs, evidence drill-down, deep links, keyboard navigation, and
an inert review-draft artifact. Reuse the interactive workbench grammar without
requiring the other skill at runtime.

## Acceptance

- One decision state, five or fewer primary facts, and one next action.
- All untrusted content is escaped; restrictive CSP and no-referrer are present.
- Every behavioral claim has evidence anchors and a visible proof state.
- No external resource, network call, credential, raw PR HTML, or inline handler.

## Scope Boundary

No authenticated GitHub mutation and no hosted UI.
