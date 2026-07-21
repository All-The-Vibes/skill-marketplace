# All The Vibes Skill Marketplace

Public, reusable agent skills. Each package under `skills/` can be installed
independently; this repository is the canonical home for the packages listed
below and is not a whole-repository mirror of another marketplace.

## Available Skills

| Skill | Purpose |
|---|---|
| [`interactive-workflow-workbench`](skills/interactive-workflow-workbench/) | Build evidence-grounded interactive HTML workflow and architecture workbenches. |
| [`pr-review-workbench`](skills/pr-review-workbench/) | Turn a repository PR inbox into a terse, visual, minimum-evidence review workbench. |

Machine-readable metadata and pinned whole-package hashes live in
[`catalog/skills.json`](catalog/skills.json).

## Verify

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/release-check.ps1
```

The release check validates both skill packages, tests the PR workbench,
scans public packages for common secret markers, and verifies exact package
parity with a sibling `agent-marketplace-public` checkout.

## Trust

Review a skill before installing it. Publication does not override the host's
security, approval, or execution boundaries. The PR helper never treats an HTML
summary as proof and requires explicit foreground confirmation for review
write-back.

## License

Apache-2.0. See [`LICENSE`](LICENSE).
