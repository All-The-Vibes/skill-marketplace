---
title: Fail-closed PR review artifacts and mutations
date: 2026-07-21
category: best-practices
module: pr-review-workbench-marketplace
problem_type: best_practice
component: tooling
severity: high
applies_when:
  - generating decision-oriented summaries from untrusted pull-request data
  - submitting a review through a separately confirmed foreground action
  - synchronizing skill packages across independent marketplaces
tags: [pr-review, fail-closed, hostile-input, mutation-safety, package-integrity]
---

# Fail-closed PR review artifacts and mutations

## Context

A terse PR workbench makes incomplete evidence easier to act on. Snapshot
stability, attractive HTML, or a locally editable review draft can therefore
become a false clean signal unless readiness and mutation authority are separate.

## Guidance

- Treat missing, partial, forbidden, unsupported, stale, or failed evidence as
  `not ready`; stable SHA alone never means the evidence is sufficient.
- Keep HTML inert, escaped, credential-free, offline, and incapable of GitHub
  mutation. Inspect hostile source from a bare repository by immutable blob SHA
  without checking out PR-controlled filters or hooks.
- Bind review confirmation to repository, PR, immutable head SHA, event, and a
  digest of the exact body. Revalidate the head immediately before submission,
  submit with an explicit `commit_id`, and never retry an ambiguous timeout.
- Compute marketplace integrity over every publishable package file. Exclude
  ignored runtime debris such as `__pycache__` and `.pyc` from parity checks.
- Test every no-mutation path plus hostile HTML, wrong-PR selection, inbox
  switching, SHA drift, body changes, timeout ambiguity, and package parity.

## Why This Matters

The smaller the decision surface, the more carefully it must distinguish proof
from missing evidence. Content- and commit-bound confirmation makes the user's
approval meaningful, while normalized package hashing prevents both accidental
publication drift and false failures caused by local runtime files.

## When to Apply

- PR summaries, deployment gates, or other evidence-to-action workflows.
- External mutations prepared by an inert artifact and executed later.
- Skill or plugin packages synchronized across repositories or registries.

## Examples

```python
if decision_state != "ready for human decision" or blockers:
    raise RuntimeError("evidence is not ready")

body_hash = sha256(body.encode()).hexdigest()
confirmation = f"{repo}#{number}@{head_sha}:{event}:body-{body_hash}"

assert refetch_head(repo, number) == head_sha
post_review(repo, number, commit_id=head_sha, event=event, body=body)
```

## Related

- [`docs/context/research/pr-review-cognitive-load.md`](../../context/research/pr-review-cognitive-load.md)
- [`docs/brainstorms/2026-07-21-pr-review-workbench-requirements.md`](../../brainstorms/2026-07-21-pr-review-workbench-requirements.md)
- [`docs/plans/2026-07-21-003-review-actions-release-sync-plan.md`](../../plans/2026-07-21-003-review-actions-release-sync-plan.md)
