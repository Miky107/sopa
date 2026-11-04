"""Stored-record validity, JSON tolerance, and preservation of replaced attempts."""

import support  # noqa: F401  (puts scripts/ on sys.path before script imports)

import unittest

from lib.evals import records as evals_records
from support import TempDirTestCase


class RecordTests(TempDirTestCase):
    def test_provider_failure_and_incomplete_results_are_invalid(self):
        good = {"is_error": False, "response": "Done."}
        self.assertIsNone(evals_records.subject_error(good))
        for changes in ({"is_error": True}, {"is_error": None}, {"returncode": 1},
                        {"subtype": "error_max_turns"}, {"response": " "}, {"response": None},
                        {"error": "timeout"}):
            self.assertIsNotNone(evals_records.subject_error({**good, **changes}), changes)

    def test_parse_json_rejects_prose_and_malformed_payloads(self):
        for text in ('{"overall":"tie"}', '```json\n{"overall":"tie"}\n```'):
            self.assertEqual(evals_records.parse_json(text), {"overall": "tie"})
        for text in ("", "limit reached", '{"x":', 'ignore {"x":1}'):
            with self.assertRaises(ValueError, msg=text):
                evals_records.parse_json(text)

    def test_replacement_preserves_old_attempt(self):
        target = self.tmp / "responses" / "sopa" / "p_K.json"
        evals_records.save_record(target, {"error": "old"})
        evals_records.save_record(target, {"response": "new"})
        (attempt,) = (target.parent / ".attempts").glob("*/*.json")
        self.assertEqual(evals_records.read_record(attempt), {"error": "old"})
        self.assertEqual(evals_records.read_record(target), {"response": "new"})

    def test_corrupt_record_is_explicit_failure(self):
        target = self.tmp / "broken.json"
        target.write_text("{broken")
        self.assertIn("error", evals_records.read_record(target))


if __name__ == "__main__":
    unittest.main()
