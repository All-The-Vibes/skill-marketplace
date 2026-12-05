import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "interactive-workflow-workbench" / "SKILL.md"
EXAMPLE = ROOT / "skills" / "interactive-workflow-workbench" / "examples" / "review-gate-workbench.html"


class InteractiveWorkflowContractTests(unittest.TestCase):
    def setUp(self):
        self.contract = SKILL.read_text(encoding="utf-8")
        self.example = EXAMPLE.read_text(encoding="utf-8")

    def test_overview_may_be_dense_but_drill_ins_must_be_path_specific(self):
        self.assertIn("The overview may be a topology dump.", self.contract)
        self.assertIn("Never reuse the full overview graph", self.contract)
        self.assertIn("path-specific graph", self.contract)

    def test_drill_in_complexity_is_bounded(self):
        for requirement in (
            "at most 12 visible nodes",
            "at most 2 decision diamonds",
            "at most 2 simultaneously visible exception branches",
            "at most 14 visible edges",
        ):
            self.assertIn(requirement, self.contract)

    def test_human_comprehension_gate_is_explicit(self):
        self.assertIn("human comprehension check", self.contract)
        for concept in ("trigger", "normal next", "decision question", "branch labels", "terminal outcome"):
            self.assertIn(concept, self.contract)

    def test_reference_separates_overview_normal_and_repair_pages(self):
        for tab in ('data-tab="overview"', 'data-tab="normal"', 'data-tab="repair"'):
            self.assertIn(tab, self.example)
        self.assertIn("Pass", self.example)
        self.assertIn("Fail", self.example)
        self.assertIn("Retry 1/2", self.example)
        self.assertIn("Blocked", self.example)


if __name__ == "__main__":
    unittest.main()
