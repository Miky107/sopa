"""Fixture loading, subject-prompt blinding, entry routing and deterministic count checks."""

import support  # noqa: F401  (puts scripts/ on sys.path before script imports)

from support import TempDirTestCase  # isort: skip  (puts scripts/ on sys.path)

import unittest

from lib.evals import cases as evals_cases
from lib.evals import records as evals_records
from evals.helpers import item


class FixtureTests(TempDirTestCase):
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
