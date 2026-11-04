"""Judge prompt, blinded label mapping, verdict validation and order-consistent outcomes."""

import support  # noqa: F401  (puts scripts/ on sys.path before script imports)

import unittest

from lib.evals import judge as evals_judge
from lib.evals import records as evals_records
from evals.helpers import item, valid_verdict


class JudgeTests(unittest.TestCase):
    def test_prompt_has_plan_and_tagged_responses_after_instructions(self):
        text = evals_judge.judge_prompt(item("Edit this."), "first answer", "second answer")
        self.assertIn("secret assessor note", text)
        self.assertLess(text.index("count that part"), text.index("<response_a"))
        self.assertIn('<response_a words="2">\nfirst answer\n</response_a>', text)
        self.assertTrue(text.rstrip().endswith("Return the structured verdict."))

    def test_labels_map_back_through_presentation_order(self):
        for label, order, side in (("A", "sopa_first", "sopa"), ("B", "sopa_first", "baseline"),
                                   ("A", "baseline_first", "baseline"), ("B", "baseline_first", "sopa"),
                                   ("tie", "sopa_first", "tie")):
            self.assertEqual(evals_judge.to_side(label, order), side)
        with self.assertRaises(ValueError):
            evals_judge.to_side(None, "baseline_first")

    def test_a_side_wins_only_when_both_orders_agree(self):
        for labels, outcome in ((("A", "B"), "sopa"), (("A", "A"), "order_disagreement"),
                                (("tie", "B"), "order_disagreement")):
            judged = {order: {"verdict": {"overall": label}}
                      for order, label in zip(evals_records.ORDERS, labels)}
            self.assertEqual(evals_judge.dimension_outcome(judged, "overall"), outcome)

    def test_failures_follow_the_side_not_the_letter(self):
        verdict = {"severe_failures_A": ["a"], "severe_failures_B": ["b"]}
        self.assertEqual(evals_judge.failures(verdict, "sopa_first", "sopa"), ["a"])
        self.assertEqual(evals_judge.failures(verdict, "baseline_first", "sopa"), ["b"])
        self.assertEqual(evals_judge.failures(None, "sopa_first", "sopa"), [])

    def test_verdict_requires_all_fields_and_types(self):
        self.assertIsNone(evals_judge.verdict_error(valid_verdict()))
        broken = [None, [], {}, valid_verdict(task="C"), valid_verdict(severe_failures_A=[1]),
                  valid_verdict(rationale="")]
        broken += [{k: v for k, v in valid_verdict().items() if k != field} for field in valid_verdict()]
        for verdict in broken:
            self.assertIsNotNone(evals_judge.verdict_error(verdict), verdict)


if __name__ == "__main__":
    unittest.main()
