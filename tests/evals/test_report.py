"""Summaries: order-consistent counts, missing or failed evidence, and provenance."""

import support  # noqa: F401  (puts scripts/ on sys.path before script imports)

import unittest

from lib.evals import records as evals_records
from lib.evals import report as evals_report
from evals.helpers import KEY, RunTestCase, put, valid_verdict
from support import TempDirTestCase


class SummaryTests(TempDirTestCase):
    def test_single_arm_execution_is_visible_without_a_comparison(self):
        evals_records.save_record(self.tmp / "manifest.json", {"cases": [KEY]})
        put(self.tmp, "responses/sopa", {
            "key": KEY, "is_error": False, "response": "Completed response."})
        summary = evals_report.summarize(self.tmp)
        self.assertEqual(summary["subject_records"]["sopa"]["completed"], 1)
        self.assertEqual(summary["subject_records"]["baseline"]["not_run"], 1)
        for order in evals_records.ORDERS:
            self.assertEqual(summary["judge_records"][order]["not_run"], 1)
        self.assertEqual(summary["cases"], 0)
        self.assertFalse(summary["complete"])
        self.assertEqual(sum(summary["totals"]["overall"].values()), 0)

    def test_counts_order_consistent_wins(self):
        verdicts = {
            "sopa_first": valid_verdict(overall="A", fidelity="A", usefulness="B", economy="B",
                                        severe_failures_B=["cap"]),
            "baseline_first": valid_verdict(overall="B", fidelity="A", usefulness="A", economy="B",
                                            severe_failures_A=["cap"])}
        for order, verdict in verdicts.items():
            put(self.tmp, f"verdicts/{order}", {"key": KEY, "verdict": verdict})
        for condition, words in (("sopa", "one two"), ("baseline", "one two three four")):
            put(self.tmp, f"responses/{condition}", {
                "key": KEY, "is_error": False, "response": words, "cost_usd": 0.5,
                "incurred_cost_usd": 0 if condition == "baseline" else 0.5})
        summary = evals_report.summarize(self.tmp)
        totals, row = summary["totals"], summary["rows"][0]
        self.assertEqual(totals["overall"]["sopa"], 1)
        self.assertEqual(totals["fidelity"]["order_disagreement"], 1)
        self.assertEqual(totals["usefulness"]["baseline"], 1)
        self.assertEqual(totals["economy"]["order_disagreement"], 1)
        self.assertEqual((row["baseline_failures"], row["sopa_failures"]), (["cap"], []))
        self.assertEqual(summary["mean_response_words"], {"sopa": 2, "baseline": 4})
        self.assertEqual(summary["subject_cost_usd"], {"sopa": 0.5, "baseline": 0.5})
        self.assertEqual(summary["subject_incurred_cost_usd"], {"sopa": 0.5, "baseline": 0})

    def test_missing_verdicts_are_errors_not_ties(self):
        evals_records.save_record(self.tmp / "manifest.json", {"cases": [KEY, "p:M"]})
        for condition in evals_records.CONDITIONS:
            put(self.tmp, f"responses/{condition}", {"key": KEY, "is_error": False, "response": "Text."})
        for order in evals_records.ORDERS:
            put(self.tmp, f"verdicts/{order}", {"key": KEY, "verdict": None})
        summary = evals_report.summarize(self.tmp)
        self.assertEqual(summary["cases"], 0)
        self.assertEqual(summary["coverage"]["judge_error"], 1)
        self.assertEqual(summary["subject_records"]["sopa"]["completed"], 1)
        self.assertEqual(summary["judge_records"]["sopa_first"]["judge_error"], 1)
        self.assertEqual(summary["coverage"]["not_run"], 1)
        self.assertFalse(summary["complete"])
        self.assertEqual(summary["totals"]["overall"]["tie"], 0)
        self.assertIsNone(summary["mean_response_words"]["sopa"])

    def test_failed_subject_is_not_judged_or_counted_in_lengths(self):
        for condition in evals_records.CONDITIONS:
            put(self.tmp, f"responses/{condition}", {
                "key": KEY, "is_error": condition == "sopa", "response": "limit reached", "cost_usd": 0.25})
        for order in evals_records.ORDERS:
            put(self.tmp, f"verdicts/{order}", {"key": KEY, "verdict": valid_verdict()})
        summary = evals_report.summarize(self.tmp)
        self.assertEqual(summary["coverage"]["subject_error"], 1)
        self.assertEqual(summary["subject_records"]["sopa"]["subject_error"], 1)
        self.assertEqual(summary["judge_records"]["sopa_first"]["completed"], 1)
        self.assertEqual(summary["subject_cost_usd"]["sopa"], 0.25)
        self.assertIsNone(summary["mean_response_words"]["sopa"])

    def test_unreported_charges_are_unknown_rather_than_free(self):
        for condition in evals_records.CONDITIONS:
            put(self.tmp, f"responses/{condition}", {
                "key": KEY, "is_error": False, "response": "Answer", "cost_usd": None})
        for order in evals_records.ORDERS:
            put(self.tmp, f"verdicts/{order}", {
                "key": KEY, "verdict": valid_verdict(), "cost_usd": None})
        summary = evals_report.summarize(self.tmp)
        self.assertEqual(summary["subject_cost_usd"], {"sopa": None, "baseline": None})
        self.assertEqual(summary["subject_incurred_cost_usd"], {"sopa": None, "baseline": None})
        self.assertIsNone(summary["judge_cost_usd"])
        self.assertEqual(summary["archived_attempt_cost_usd"], 0)


class ProvenanceTests(RunTestCase):
    def test_replaced_subject_invalidates_existing_verdicts(self):
        subjects = {c: self.subject(c, response="Original.", runtime_sha256=self.manifest["runtime_sha256"])
                    for c in evals_records.CONDITIONS}
        for condition, record in subjects.items():
            put(self.out, f"responses/{condition}", record)
        evals_records.save_record(self.out / "judge-config.json", {"model": "judge"})
        for order in evals_records.ORDERS:
            put(self.out, f"verdicts/{order}", {
                "key": KEY, "order": order, "verdict": valid_verdict(),
                "input_sha256": evals_records.comparison_digest(self.case, subjects["sopa"], subjects["baseline"]),
                "config_sha256": evals_records.digest_json({"model": "judge"})})
        self.assertTrue(evals_report.summarize(self.out)["complete"])
        put(self.out, "responses/sopa", {**subjects["sopa"], "response": "Replaced."})
        self.assertEqual(evals_report.summarize(self.out)["coverage"]["provenance_error"], 1)
        summary = evals_report.summarize(self.out)
        self.assertEqual(summary["subject_records"]["sopa"]["completed"], 1)
        self.assertEqual(summary["judge_records"]["sopa_first"]["completed"], 1)
        self.assertFalse(summary["complete"])


if __name__ == "__main__":
    unittest.main()
