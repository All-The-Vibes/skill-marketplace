# Project Map

## Purpose

Public All The Vibes skill catalog. Each directory under `skills/` is an
independently installable package; synchronized copies may also be published to
`Irtechie/agent-marketplace-public` without treating either whole repository as
a mirror.

## Start Here

- `README.md` — catalog purpose, packages, and release command.
- `catalog/skills.json` — exact package IDs, paths, licenses, and normalized
  whole-package hashes.
- `skills/interactive-workflow-workbench/` — general interactive HTML workflow
  skill.
- `skills/pr-review-workbench/` — fail-closed PR evidence and review workflow.
- `docs/context/operations/testing.md` — deterministic and browser proof.
- `docs/solutions/` — reusable implementation lessons, organized by category
  with searchable YAML frontmatter.

## Release Boundary

`All-The-Vibes/skill-marketplace` owns the canonical package contents in this
release. `scripts/release-check.ps1` validates tests, Codex skill shape, public
safety, package hashes, and exact two-package parity with the sibling public
marketplace checkout. Review actions never merge a PR or bypass explicit user
authority.
