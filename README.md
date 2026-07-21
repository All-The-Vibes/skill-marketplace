# All The Vibes Skill Marketplace

Public distribution mirror for reusable agent skills from
[`Irtechie/agent-marketplace-public`](https://github.com/Irtechie/agent-marketplace-public).
That repository is the canonical source; this repository provides an additional
All The Vibes home for the same reviewed public packages.

Each skill is self-contained under `skills/` and can be installed individually.

## Available Skills

| Skill | Purpose |
|---|---|
| [`interactive-workflow-workbench`](skills/interactive-workflow-workbench/) | Build evidence-grounded interactive HTML workflow and architecture workbenches. |

Machine-readable discovery metadata lives in `catalog/skills.json`. Run the
read-only verifier before publishing mirror updates:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/verify.ps1
```

## Mirror Policy

- Publish only content already approved for the canonical public repository.
- Keep skill files and catalog hashes byte-aligned with the canonical source.
- Never copy private marketplace skills, paths, evidence, or credentials here.
- Review updates through a pull request before merging.

## License

Apache-2.0. See `LICENSE`.
