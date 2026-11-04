"""Scenario-to-fixture coverage inventory integrity, never model behavior."""

import copy
import unittest

from support import ROOT, TempDirTestCase
from lib.common import read_json
import check_eval_coverage as coverage
from lib.evals.cases import fixture_keys

SCENARIOS = (
    "Process prose is not a scenario.\n\n"
    "| Scenario | Required behavior |\n| --- | --- |\n"
    "| Local edit | Preserve meaning |\n"
    "| Native export | Inspect actual fields |\n\n"
    "| Package check | Tool |\n| --- | --- |\n"
    "| Archive | Unit tests |\n")


class CoverageTests(TempDirTestCase):
    def setUp(self):
        super().setUp()
        self.rows = coverage.scenario_rows(SCENARIOS)
        self.inventory = {
            "schema_version": 1, "kind": "design_mapping_not_execution", "source": "evals/scenarios.md",
            "rows": [dict(row, coverage=level, fixture_keys=keys, rationale="Why.", limitations="Nothing run.")
                     for row, level, keys in zip(self.rows, ("direct", "none"), (["packet:C1"], []))]}

    def errors(self, rows=None, **row_changes):
        """Validate the inventory after overriding fields of its first row."""
        inventory = copy.deepcopy(self.inventory)
        inventory["rows"][0].update(row_changes)
        return coverage.validate_inventory(rows or self.rows, inventory, {"packet:C1"})

    def assertRejected(self, expected, errors):
        self.assertTrue(any(expected in error for error in errors), errors)

    def test_valid_mappings_exclude_prose_headers_and_package_checks(self):
        self.assertEqual(len(self.rows), 2)
        for level in ("direct", "partial"):
            self.assertEqual(self.errors(coverage=level), [])

    def test_source_rows_must_all_be_mapped(self):
        self.inventory["rows"].pop()
        added = SCENARIOS.replace("| Native export", "| New scenario | New behavior |\n| Native export")
        for rows in (self.rows, coverage.scenario_rows(added)):
            self.assertRejected("Missing scenario row", self.errors(rows))

    def test_changed_source_or_tampered_inventory_is_rejected(self):
        for old, new in (("Local edit", "Changed edit"), ("Preserve meaning", "Change meaning")):
            with self.subTest(source=old):
                self.assertRejected("Changed scenario text/hash",
                                    self.errors(coverage.scenario_rows(SCENARIOS.replace(old, new))))
        for field in ("scenario", "required_behavior", "source_sha256"):
            with self.subTest(tampered=field):
                self.assertRejected("Changed scenario text/hash", self.errors(**{field: "tampered"}))

    def test_duplicate_and_unknown_rows_are_rejected(self):
        self.inventory["rows"] += [copy.deepcopy(self.inventory["rows"][0]), dict(self.inventory["rows"][0], id="unknown")]
        errors = self.errors()
        self.assertRejected("Duplicate scenario row", errors)
        self.assertRejected("Unknown scenario row", errors)

    def test_coverage_levels_require_consistent_references(self):
        cases = (("none", ["packet:C1"]), ("direct", []), ("partial", []), ("passed", ["packet:C1"]),
                 ("direct", ["packet:missing"]))
        for level, keys in cases:
            with self.subTest(level=level, keys=keys):
                self.assertTrue(self.errors(coverage=level, fixture_keys=keys))
        self.assertRejected("Invalid fixture reference", self.errors(fixture_keys=["packet:missing"]))

    def test_mapping_must_not_claim_execution(self):
        self.inventory["kind"] = "passed_suite"
        self.assertRejected("kind", self.errors())

    def test_only_packet_cases_have_runnable_keys(self):
        self.write_json("fixtures/packet.json", {"cases": [{"id": "C1"}, {"id": "C2"}]})
        self.write_json("fixtures/workspace.json", {"id": "W1", "files": {"draft.md": "synthetic"}})
        self.write_json("fixtures/other.json", [])
        self.assertEqual(fixture_keys(self.tmp / "fixtures"), {"packet:C1", "packet:C2"})

    def test_duplicate_fixture_keys_are_rejected(self):
        self.write_json("fixtures/packet.json", {"cases": [{"id": "C1"}, {"id": "C1"}]})
        with self.assertRaisesRegex(ValueError, "Duplicate case key"):
            fixture_keys(self.tmp / "fixtures")

    def test_current_repository_inventory(self):
        rows = coverage.scenario_rows((ROOT / "evals/scenarios.md").read_text())
        self.assertEqual(coverage.validate_inventory(rows, read_json(ROOT / "evals/coverage.json"),
                                                     fixture_keys()), [])


if __name__ == "__main__":
    unittest.main()
