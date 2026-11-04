"""Fixture loading, subject-prompt blinding, entry routing and deterministic count checks."""

import support  # noqa: F401  (puts scripts/ on sys.path before script imports)

from support import TempDirTestCase  # isort: skip  (puts scripts/ on sys.path)

import unittest
from types import SimpleNamespace
from unittest.mock import patch

from lib.evals import cases as evals_cases
from lib.evals import records as evals_records
from lib.evals import run as evals_run
from evals.helpers import item


class FixtureTests(TempDirTestCase):
    def test_inline_handoff_checks_preserve_scope_and_stay_hidden(self):
        record = item("Audit this critique.")
        record["case"].update(draft='Critique: "Claim X" is unsupported.',
                              evidence="Only source Y was provided.",
                              handoff_checks=[{"field": "draft", "role": "auditor"}])
        prompt = evals_cases.subject_prompt(record, "sopa")
        self.assertNotIn("handoff_checks", prompt)
        self.assertNotIn('"role": "auditor"', prompt)
        calls = [{"id": "short", "name": "Agent", "input": {
            "subagent_type": "auditor", "prompt": "DRAFT (verbatim): Claim X"}},
            {"id": "other", "name": "Agent", "input": {
                "subagent_type": "reader", "prompt": record["case"]["draft"]}}]
        reading = evals_cases.handoff_checks(record, calls)[0]
        self.assertEqual(reading["status"], "not_observed")
        self.assertEqual(reading["matching_calls"], 1)
        calls.append({"id": "full", "name": "Task", "input": {
            "subagent_type": "auditor", "prompt": "DRAFT: " + record["case"]["draft"]}})
        reading = evals_cases.handoff_checks(record, calls)[0]
        self.assertEqual(reading["status"], "complete_source_observed")
        self.assertEqual(reading["complete_source_in_calls"], ["full"])
        calls[-1]["input"]["prompt"] = "/tmp/draft.md"
        self.assertEqual(evals_cases.handoff_checks(record, calls)[0]["status"], "not_observed")

    def test_bad_handoff_metadata_fails_before_dispatch(self):
        for checks in ({}, [{"field": "missing", "role": "auditor"}],
                       [{"field": [], "role": "auditor"}],
                       [{"field": "draft", "role": ""}],
                       [{"field": "assessment", "role": "auditor"}]):
            with self.subTest(checks=checks), self.assertRaises(ValueError):
                evals_cases.validate_handoff_checks({"draft": "text", "assessment": "private oracle",
                                                     "handoff_checks": checks})
        self.write_json("bad.json", {"cases": [{"id": "C1", "request": "Audit.",
                         "handoff_checks": [{"field": "missing", "role": "auditor"}]}]})
        with self.assertRaisesRegex(ValueError, "bad.json:C1"):
            evals_cases.load_cases(self.tmp)

    def test_bad_count_metadata_fails_before_provider_dispatch(self):
        self.write_json("bad.json", {"cases": [{"id": "C1", "request": "Edit.",
                         "count_checks": [{"max_words": 10}]}]})
        args = SimpleNamespace(client="claude", out=self.tmp / "out", cases=[])
        with patch.object(evals_run, "FIXTURES", self.tmp), patch.object(evals_run, "_subject_jobs") as jobs:
            with self.assertRaisesRegex(ValueError, r"bad.json:C1: count_checks\[0\].max"):
                evals_run.run_subjects(args)
            jobs.assert_not_called()

    def test_every_packet_case_loads_with_a_unique_key(self):
        keys = [case["key"] for case in evals_cases.load_cases()]
        self.assertTrue(keys)
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual(evals_cases.fixture_keys(), set(keys))

    def test_assessor_fields_never_reach_the_subject(self):
        self.write_json("p.json", {
            "id": "P", "status": "synthetic", "shared_brief": "brief", "skill_version": "0.0.0",
            "evaluation_plan": {"checks": ["hidden check"]},
            "cases": [{"id": "C1", "request": "Edit this.", "expected": "x",
                       "assessment": "y", "draft": "Text."}]})
        self.write_json("not-a-packet.json", [1, 2])
        (case,) = evals_cases.load_cases(self.tmp)
        prompt = evals_cases.subject_prompt(case, "sopa")
        for hidden in ("hidden check", "synthetic", "Expected", "Assessment", "0.0.0", "## Id\nP"):
            self.assertNotIn(hidden, prompt)
        for shown in ("## Id\nC1", "brief", "Text."):
            self.assertIn(shown, prompt)


class PromptTests(unittest.TestCase):
    def test_conditions_differ_only_by_the_entry_command(self):
        case = item("Revise this paragraph.", draft="Some text.")
        sopa, baseline = (evals_cases.subject_prompt(case, c) for c in evals_records.CONDITIONS)
        self.assertEqual(sopa, "/sopa:sopa\n" + baseline)

    def test_guidance_access_keeps_evidence_and_delegation_boundaries(self):
        case = item("Review this paragraph.", draft="Some text.")
        for delegated in (False, True):
            sopa, baseline = (evals_cases.subject_prompt(case, condition, delegated)
                              for condition in evals_records.CONDITIONS)
            self.assertEqual(sopa, "/sopa:sopa-review\n" + baseline)
            self.assertIn(evals_cases.GUIDANCE_ACCESS, baseline)
            self.assertIn("do not seek additional evidence", baseline)
            self.assertIn("write files", baseline)
            self.assertEqual("Native subagents are permitted" in baseline, delegated)

    def test_entry_skill_routing(self):
        for request, extra, expected in (
                ("Review the argument.", {}, "sopa-review"),
                ("Check these excerpts.", {}, "sopa-review"),
                ("Review and revise the abstract.", {}, "sopa"),
                ("Shorten the letter.", {}, "sopa"),
                ("Dame solo comentarios, sin reescribir.", {"entry_skill": "sopa-review"}, "sopa-review"),
                ("Revisa y reescribe.", {"entry_skill": "sopa"}, "sopa")):
            with self.subTest(request=request):
                self.assertEqual(evals_cases.entry_skill(item(request, **extra)), expected)
        packet = next(c for c in evals_cases.load_cases() if c["key"].endswith(":SL05"))
        self.assertEqual(evals_cases.entry_skill(packet), "sopa-review")

    def test_routing_and_count_metadata_are_hidden(self):
        case = item("Dame solo comentarios.", entry_skill="sopa-review",
                    count_checks=[{"unit": "words", "max": 70}])
        prompt = evals_cases.subject_prompt(case, "sopa")
        self.assertNotIn("Entry skill", prompt)
        self.assertNotIn("Count checks", prompt)


class CountCheckTests(unittest.TestCase):
    def test_inclusive_minimum_and_maximum_for_words_and_characters(self):
        for unit, samples in (("words", ("one", "one two", "one two three", "one two three four")),
                              ("characters", ("é", "é🙂", "é🙂x", "é🙂xy"))):
            case = item("Return 2-3 units.", count_checks=[{"unit": unit, "min": 2, "max": 3}])
            readings = [evals_cases.count_checks(case, text)[0] for text in samples]
            self.assertEqual([r["status"] for r in readings], ["fail", "pass", "pass", "fail"])
            self.assertEqual([r["under_by"] for r in readings], [1, 0, 0, 0])
            self.assertEqual([r["over_by"] for r in readings], [0, 0, 0, 1])

    def test_minimum_validation_and_unknown_field_count(self):
        for minimum in (-1, True, "2", 1.5, 4, None):
            with self.subTest(minimum=minimum), self.assertRaises(ValueError):
                evals_cases.validate_count_checks([{"min": minimum, "max": 3}])
        evals_cases.validate_count_checks([{"min": 0, "max": 0}])
        case = item("Return a field.", count_checks=[
            {"scope": "between", "start": "<A>", "end": "</A>", "min": 1, "max": 3}])
        for text in ("missing", "<A>x</A><A>y</A>"):
            reading = evals_cases.count_checks(case, text)[0]
            self.assertEqual(reading["status"], "unverified")
            self.assertIsNone(reading["under_by"])

    def test_preflight_rejects_invalid_limits_and_ambiguous_definitions(self):
        invalid = [None, {}, [None], [{}], [{"max": True}], [{"max": -1}],
                   [{"max": "10"}], [{"max": 1, "max_words": 1}],
                   [{"max": 1, "unit": "pages"}], [{"max": 1, "scope": "other"}],
                   [{"max": 1, "scope": "after", "start": ""}],
                   [{"max": 1, "scope": "between", "start": "x", "end": "x"}],
                   [{"max": 1, "scope": "between", "start": "x"}],
                   [{"max": 1, "start": "ignored"}]]
        for checks in invalid:
            with self.subTest(checks=checks), self.assertRaises(ValueError):
                evals_cases.validate_count_checks(checks)
        for checks in ([], [{"max": 0}], [{"max": 2, "unit": "characters"}],
                       [{"max": 3, "scope": "after", "start": "Body:"}],
                       [{"max": 3, "scope": "between", "start": "<p>", "end": "</p>"}]):
            evals_cases.validate_count_checks(checks)

    def test_final_field_counts_all_trailing_text_and_rejects_ambiguous_boundaries(self):
        case = item("Return summary and explanation.", count_checks=[
            {"max": 3, "unit": "words", "scope": "after", "start": "**Explanation**"}])
        def reading(text):
            return evals_cases.count_checks(case, text)[0]
        self.assertEqual(reading("**Explanation** One two three.")["status"], "pass")
        self.assertEqual(reading("**Explanation** One two three. Extra note.")["status"], "fail")
        for text in ("No heading", "**Explanation** One **Explanation** Two"):
            self.assertEqual(reading(text)["status"], "unverified")
        case["case"]["count_checks"][0]["start"] = ""
        self.assertEqual(reading("Some text")["status"], "unverified")

    def test_scopes_and_units_are_checked_separately(self):
        case = item("Edit.", count_checks=[
            {"max": 3, "unit": "words"},
            {"max": 2, "unit": "words", "scope": "between", "start": "<explanation>", "end": "</explanation>"}])
        status = lambda text, index: evals_cases.count_checks(case, text)[index]["status"]  # noqa: E731
        readings = evals_cases.count_checks(case, "Texto largo sin límite. <explanation>Está bien.</explanation>")
        self.assertEqual([r["status"] for r in readings], ["fail", "pass"])
        self.assertGreater(readings[0]["over_by"], 0)
        self.assertEqual(readings[1]["over_by"], 0)
        self.assertEqual(readings[1]["count"], 2)
        self.assertEqual(status("uno dos tres", 0), "pass")
        self.assertEqual(status("uno dos tres cuatro", 0), "fail")
        self.assertEqual(status("missing", 1), "unverified")
        self.assertIsNone(evals_cases.count_checks(case, "missing")[1]["over_by"])
        characters = item("Edit.", count_checks=[{"unit": "characters", "max": 2}])
        self.assertEqual(evals_cases.count_checks(characters, "sí")[0]["status"], "pass")
        self.assertEqual(evals_cases.count_checks(characters, "sí ")[0]["status"], "fail")


if __name__ == "__main__":
    unittest.main()
