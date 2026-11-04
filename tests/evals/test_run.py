"""Run snapshots, resume and reuse rules, judging guards, and staged-runtime contents."""

import support  # noqa: F401  (puts scripts/ on sys.path before script imports)

import unittest
from unittest.mock import patch

from lib.evals import records as evals_records
from lib.evals import run as evals_run
from lib.evals import runtime as evals_runtime
from evals.helpers import RunTestCase, put
from support import ROOT, TempDirTestCase


class SnapshotTests(RunTestCase):
    def test_execution_mode_is_frozen_and_cannot_reuse_other_mode(self):
        from lib.evals.cases import subject_prompt
        record = self.subject("baseline")
        enabled_record = {**record, "execution_enabled": True}
        enabled_manifest = {**self.manifest, "execution_enabled": True}
        self.assertFalse(evals_records.response_matches(record, self.case, "baseline", enabled_manifest))
        self.assertFalse(evals_records.response_matches(enabled_record, self.case, "baseline", self.manifest))
        self.assertTrue(evals_records.response_matches(enabled_record, self.case, "baseline", enabled_manifest))
        prompt = subject_prompt(self.case, "baseline", allow_execution=True)
        self.assertIn("scratch files only in the current temporary working directory", prompt)
        self.assertIn("Do not delegate", prompt)
        self.assertNotIn("or write files", prompt)
        both = subject_prompt(self.case, "baseline", allow_subagents=True, allow_execution=True)
        self.assertIn("Native subagents are permitted", both)
        self.args.allow_execution = True
        with self.assertRaisesRegex(ValueError, "configuration changed"):
            evals_runtime.snapshot_run(self.out, [self.case], self.args, self.staged)

    def test_execution_mode_rejects_codex_before_launch(self):
        self.args.allow_execution = True
        self.args.client = "codex"
        with patch.object(evals_run, "_run_jobs") as launch:
            with self.assertRaisesRegex(ValueError, "requires --client claude"):
                evals_run.run_subjects(self.args)
            launch.assert_not_called()

    def test_generated_bytecode_is_not_editorial_runtime(self):
        original = evals_runtime.runtime_digest(self.staged)
        cache = self.staged / "skills/sopa/scripts/__pycache__"
        cache.mkdir(parents=True)
        (cache / "temporary.pyc").write_bytes(b"not a source file")
        self.assertEqual(evals_runtime.runtime_digest(self.staged), original)

    def test_agent_mode_changes_prompt_and_cannot_reuse_baseline(self):
        from lib.evals.cases import subject_prompt
        self.assertIn("do not browse the web, delegate", subject_prompt(self.case, "baseline"))
        enabled = subject_prompt(self.case, "baseline", allow_subagents=True)
        self.assertIn("Native subagents are permitted", enabled)
        self.assertFalse(evals_records.response_matches(
            self.subject("baseline"), self.case, "baseline",
            {**self.manifest, "delegation_enabled": True}))

    def test_persistence_is_frozen_and_reuse_checks_both_directions(self):
        record = self.subject("baseline")
        retained_record = {**record, "codex_session_persistence": True}
        retained_manifest = {**self.manifest, "codex_session_persistence": True}
        self.assertFalse(evals_records.response_matches(record, self.case, "baseline", retained_manifest))
        self.assertFalse(evals_records.response_matches(retained_record, self.case, "baseline", self.manifest))
        self.assertTrue(evals_records.response_matches(retained_record, self.case, "baseline", retained_manifest))
        self.args.persist_codex_session = True
        with self.assertRaisesRegex(ValueError, "configuration changed"):
            evals_runtime.snapshot_run(self.out, [self.case], self.args, self.staged)

    def test_persistence_is_rejected_for_non_codex_subjects(self):
        self.args.persist_codex_session = True
        self.args.client = "claude"
        with patch.object(evals_run, "_run_jobs") as launch:
            with self.assertRaisesRegex(ValueError, "requires --client codex"):
                evals_run.run_subjects(self.args)
            launch.assert_not_called()

    def test_claude_persistence_is_frozen_and_cannot_reuse_other_mode(self):
        record = self.subject("baseline")
        retained_record = {**record, "claude_session_persistence": True}
        retained_manifest = {**self.manifest, "claude_session_persistence": True}
        self.assertFalse(evals_records.response_matches(record, self.case, "baseline", retained_manifest))
        self.assertFalse(evals_records.response_matches(retained_record, self.case, "baseline", self.manifest))
        self.assertTrue(evals_records.response_matches(retained_record, self.case, "baseline", retained_manifest))
        self.args.persist_claude_session = True
        with self.assertRaisesRegex(ValueError, "configuration changed"):
            evals_runtime.snapshot_run(self.out, [self.case], self.args, self.staged)

    def test_claude_persistence_rejects_codex_before_launch(self):
        self.args.persist_claude_session = True
        self.args.client = "codex"
        with patch.object(evals_run, "_run_jobs") as launch:
            with self.assertRaisesRegex(ValueError, "requires --client claude"):
                evals_run.run_subjects(self.args)
            launch.assert_not_called()

    def test_snapshot_is_immutable_and_includes_runtime(self):
        self.assertEqual(evals_runtime.snapshot_cases(self.out), [self.case])
        self.assertEqual(evals_runtime.runtime_digest(self.out / "runtime"), self.manifest["runtime_sha256"])
        self.assertEqual(evals_runtime.snapshot_run(self.out, [self.case], self.args, self.staged), self.manifest)
        self.args.model = "different"
        with self.assertRaises(ValueError):
            evals_runtime.snapshot_run(self.out, [self.case], self.args, self.staged)

    def test_tampered_cases_and_runtime_are_rejected(self):
        evals_records.save_record(self.out / "cases.json", {"items": []})
        with self.assertRaises(ValueError):
            evals_runtime.snapshot_cases(self.out)
        evals_records.save_record(self.out / "cases.json", {"items": [self.case]})
        (self.out / "runtime" / "skills" / "sopa" / "SKILL.md").write_text("Changed")
        with self.assertRaises(ValueError):
            evals_runtime.snapshot_run(self.out, [self.case], self.args, self.staged)

    def test_legacy_runs_are_not_silently_rejudged(self):
        evals_records.save_record(self.tmp / "manifest.json", {"cases": ["p:K"]})
        with self.assertRaises(ValueError):
            evals_runtime.snapshot_cases(self.tmp)

    def test_runner_snapshot_tampering_is_not_resumable(self):
        target = self.out / "executing-runner" / "scripts" / "run_evals.py"
        target.write_text(target.read_text() + "\n# changed\n")
        with self.assertRaisesRegex(ValueError, "runner snapshot"):
            evals_runtime.snapshot_run(self.out, [self.case], self.args, self.staged)

    def test_frozen_prompt_survives_a_later_renderer_change(self):
        record = self.subject("baseline")
        with patch.object(evals_records, "subject_prompt", return_value="changed renderer"):
            self.assertTrue(evals_records.response_matches(record, self.case, "baseline", self.manifest))


class ReuseTests(RunTestCase):
    def test_resume_skips_only_compatible_successful_responses(self):
        record = self.subject("baseline")
        self.assertTrue(evals_records.response_matches(record, self.case, "baseline", self.manifest))
        for field, value in (("model", "other"), ("client", "codex"), ("budget_usd", 3), ("is_error", True),
                             ("case_sha256", "wrong"), ("prompt", "Changed")):
            self.assertFalse(evals_records.response_matches(
                {**record, field: value}, self.case, "baseline", self.manifest), field)

    def test_baseline_reuse_checks_snapshot_and_configuration(self):
        put(self.out, "responses/baseline", self.subject("baseline", cost_usd=0.2))
        reused = evals_runtime.reuse_baseline(self.out, self.case, self.manifest)
        self.assertEqual((reused["incurred_cost_usd"], reused["cost_usd"]), (0, 0.2))
        with self.assertRaises(ValueError):
            evals_runtime.reuse_baseline(self.out, self.case, {**self.manifest, "subject_model": "other"})

    def test_judging_refuses_failed_subjects_without_provider_call(self):
        for condition in evals_records.CONDITIONS:
            put(self.out, f"responses/{condition}", {"key": self.case["key"], "is_error": True})
        self.args.out, self.args.cases, self.args.force, self.args.jobs = str(self.out), [], False, 1
        with patch.object(evals_run, "claude") as provider:
            self.assertFalse(evals_run.run_judges(self.args))
            provider.assert_not_called()

    def test_invalid_judge_json_keeps_raw_output_and_charge(self):
        result = {"result": "not JSON", "total_cost_usd": 0.12, "is_error": False,
                  "subtype": "success", "_returncode": 0, "_stderr": "diagnostic"}
        record = evals_run._judge_fields(result)
        self.assertIn("error", record)
        self.assertIsNone(record["verdict"])
        self.assertEqual(record["response"], "not JSON")
        self.assertEqual(record["cost_usd"], 0.12)
        self.assertEqual(record["stderr"], "diagnostic")

    def test_explicit_judge_client_does_not_call_another_provider(self):
        self.args.judge_client, self.args.binary = "codex", "/selected/codex"
        with patch.object(evals_run, "codex", return_value={"result": "answer"}) as selected, \
                patch.object(evals_run, "claude") as other:
            self.assertEqual(evals_run._judge_call("judge", self.args), {"result": "answer"})
        selected.assert_called_once()
        self.assertEqual(selected.call_args.kwargs["model"], "test-model")
        self.assertEqual(selected.call_args.kwargs["binary"], "/selected/codex")
        other.assert_not_called()


class StagingTests(TempDirTestCase):
    def test_staged_runtime_holds_only_installed_files(self):
        dest = evals_runtime.stage_runtime(self.tmp / "sopa")
        self.assertEqual(sorted(p.name for p in dest.iterdir()), [".claude-plugin", "agents", "skills"])
        self.assertFalse([p for p in dest.rglob("*") if p.name in ("evals", "docs", "fixtures")])
        self.assertEqual(evals_runtime.runtime_digest(dest), evals_runtime.runtime_digest(ROOT))


if __name__ == "__main__":
    unittest.main()
