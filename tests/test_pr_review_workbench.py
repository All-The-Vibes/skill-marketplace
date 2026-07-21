import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "pr-review-workbench" / "scripts" / "pr_review_workbench.py"
FIXTURES = ROOT / "tests" / "fixtures"
sys.path.insert(0, str(SCRIPT.parent))

import pr_review_workbench as workbench  # noqa: E402


class PrEvidenceTests(unittest.TestCase):
    def test_fixture_collection_is_sha_pinned_and_deterministic(self):
        packet = workbench.collect_fixture(FIXTURES / "pr-layered.json")
        self.assertEqual([44, 45], [item["number"] for item in packet["pull_requests"]])
        self.assertEqual("not ready", packet["pull_requests"][0]["decision_state"])
        self.assertEqual("stale", packet["pull_requests"][1]["packet_state"])

    def test_partial_unknown_and_failed_checks_block_readiness(self):
        packet = workbench.collect_fixture(FIXTURES / "pr-layered.json")
        first = packet["pull_requests"][0]
        self.assertIn("checks: partial", first["blockers"])
        self.assertTrue(any("unit" in blocker for blocker in first["blockers"]))

    def test_only_known_dataset_states_are_accepted(self):
        raw = json.loads((FIXTURES / "pr-small.json").read_text(encoding="utf-8"))
        raw["pull_requests"][0]["datasets"]["checks"] = "maybe"
        with self.assertRaisesRegex(ValueError, "dataset state"):
            workbench.normalize_repository(raw)

    def test_materialization_is_preview_only_and_hardened(self):
        preview = workbench.materialization_preview("https://github.com/acme/widgets.git", "a" * 40, "C:/tmp/review")
        joined = " ".join(part for command in preview["commands"] for part in command)
        self.assertIn("core.hooksPath", joined)
        self.assertIn("--bare", joined)
        self.assertNotIn("checkout", joined)
        self.assertNotIn("submodule update", joined)
        self.assertEqual("none", preview["credential_policy"])

    def test_materialization_rejects_shell_metacharacter_boundaries(self):
        with self.assertRaises(ValueError):
            workbench.materialization_preview('https://github.com/acme/widgets.git"; calc', "a" * 40, "C:/tmp/review")

    def test_cli_writes_normalized_packet(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "packet.json"
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "inbox", "--fixture", str(FIXTURES / "pr-small.json"), "--output", str(output)],
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(0, result.returncode, result.stderr)
            self.assertEqual(12, json.loads(output.read_text(encoding="utf-8"))["pull_requests"][0]["number"])


class RenderTests(unittest.TestCase):
    def test_render_is_offline_escaped_and_no_referrer(self):
        packet = workbench.collect_fixture(FIXTURES / "pr-layered.json")
        rendered = workbench.render_html(packet, selected_pr=44)
        self.assertIn("default-src &#x27;none&#x27;", rendered)
        self.assertIn('name="referrer" content="no-referrer"', rendered)
        self.assertNotIn("<img src=x onerror=alert(1)>", rendered)
        self.assertIn("&lt;img src=x onerror=alert(1)&gt;", rendered)
        self.assertNotIn("onclick=", rendered.lower())
        self.assertNotIn("https://cdn", rendered.lower())

    def test_first_screen_has_one_state_five_facts_and_one_next_action(self):
        packet = workbench.collect_fixture(FIXTURES / "pr-layered.json")
        rendered = workbench.render_html(packet, selected_pr=44)
        self.assertEqual(1, rendered.count('data-role="decision-state"'))
        self.assertLessEqual(rendered.count('data-role="primary-fact"'), 5)
        self.assertEqual(1, rendered.count('data-role="next-action"'))

    def test_behavioral_claims_keep_proof_states_and_anchors(self):
        packet = workbench.collect_fixture(FIXTURES / "pr-layered.json")
        rendered = workbench.render_html(packet, selected_pr=44)
        self.assertIn("Retries are bounded to three attempts.", rendered)
        self.assertIn("Proof: partial", rendered)
        self.assertIn("src/retry.py:18", rendered)

    def test_missing_selected_pr_fails_closed(self):
        packet = workbench.collect_fixture(FIXTURES / "pr-layered.json")
        with self.assertRaisesRegex(ValueError, "PR #999"):
            workbench.render_html(packet, selected_pr=999)


class ReviewActionTests(unittest.TestCase):
    def setUp(self):
        self.packet = workbench.collect_fixture(FIXTURES / "pr-small.json")

    def test_prepare_review_is_inert_and_sha_pinned(self):
        draft = workbench.prepare_review(self.packet, 12, "COMMENT", "Looks focused.")
        self.assertEqual("a" * 40, draft["head_sha"])
        self.assertFalse(draft["submitted"])

    def test_not_ready_evidence_blocks_every_review_event(self):
        packet = workbench.collect_fixture(FIXTURES / "pr-layered.json")
        for event in workbench.REVIEW_EVENTS:
            with self.subTest(event=event), self.assertRaisesRegex(RuntimeError, "ready for human decision"):
                workbench.prepare_review(packet, 44, event, "Do not submit.")

    def test_dry_run_and_cancel_never_call_github(self):
        draft = workbench.prepare_review(self.packet, 12, "COMMENT", "Looks focused.")
        runner = mock.Mock()
        self.assertEqual("dry-run", workbench.submit_review(draft, dry_run=True, confirm=None, runner=runner)["status"])
        self.assertEqual("cancelled", workbench.submit_review(draft, dry_run=False, confirm="no", runner=runner)["status"])
        runner.assert_not_called()

    def test_stale_sha_blocks_before_mutation(self):
        draft = workbench.prepare_review(self.packet, 12, "APPROVE", "Evidence checked.")
        runner = mock.Mock(side_effect=[mock.Mock(returncode=0, stdout=json.dumps({"headRefOid": "b" * 40}), stderr="")])
        with self.assertRaisesRegex(RuntimeError, "head SHA changed"):
            workbench.submit_review(draft, dry_run=False, confirm=draft["confirmation"], runner=runner)
        self.assertEqual(1, runner.call_count)

    def test_mutation_timeout_is_not_retried(self):
        draft = workbench.prepare_review(self.packet, 12, "COMMENT", "Evidence checked.")
        fresh = mock.Mock(returncode=0, stdout=json.dumps({"headRefOid": "a" * 40}), stderr="")
        runner = mock.Mock(side_effect=[fresh, subprocess.TimeoutExpired(cmd=["gh"], timeout=30)])
        with self.assertRaisesRegex(RuntimeError, "unknown submission state"):
            workbench.submit_review(draft, dry_run=False, confirm=draft["confirmation"], runner=runner)
        self.assertEqual(2, runner.call_count)

    def test_confirmation_binds_body_and_success_pins_commit(self):
        draft = workbench.prepare_review(self.packet, 12, "COMMENT", "Evidence checked.")
        changed = dict(draft, body="Changed after preview.")
        with self.assertRaisesRegex(RuntimeError, "content changed"):
            workbench.submit_review(changed, dry_run=True, confirm=None, runner=mock.Mock())
        fresh = mock.Mock(returncode=0, stdout=json.dumps({"headRefOid": "a" * 40}), stderr="")
        submitted = mock.Mock(returncode=0, stdout=json.dumps({"html_url": "https://github.com/acme/widgets/pull/12#pullrequestreview-1"}), stderr="")
        runner = mock.Mock(side_effect=[fresh, submitted])
        result = workbench.submit_review(draft, dry_run=False, confirm=draft["confirmation"], runner=runner)
        self.assertEqual("https://github.com/acme/widgets/pull/12#pullrequestreview-1", result["url"])
        mutation = runner.call_args_list[1].args[0]
        self.assertIn(f"commit_id={'a' * 40}", mutation)


if __name__ == "__main__":
    unittest.main()
