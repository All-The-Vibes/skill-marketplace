# Testing and Release Proof

Run the portable release gate from the repository root:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/release-check.ps1
```

It runs 16 fixture/action tests, Python syntax validation, both Codex skill
validators, catalog whole-package hashes, a public-safety scan, and exact
package parity with the sibling `agent-marketplace-public` checkout.

The HTML interaction proof requires Node.js plus Playwright. Generate a packet
and workbench, then run:

```powershell
python skills/pr-review-workbench/scripts/pr_review_workbench.py inbox --fixture tests/fixtures/pr-layered.json --output .kb/pr-layered-packet.json
python skills/pr-review-workbench/scripts/pr_review_workbench.py render --packet .kb/pr-layered-packet.json --pr 44 --output .kb/pr-44-review.html
node tests/pr_review_workbench_browser.mjs .kb/pr-44-review.html .kb/qa-screenshots/pr-review.png
```

The browser assertion checks the 1440x900 decision budget, evidence tabs, inbox
selection, console errors, and external network requests.
