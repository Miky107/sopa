#!/usr/bin/env python3
"""Validate scenario-to-fixture design coverage, never model behavior or results."""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

from lib.common import ROOT, read_json, sha256
from lib.evals.cases import fixture_keys

LEVELS = ("direct", "partial", "none")
HEADER = ["Scenario", "Required behavior"]
CONSTANTS = {
    "schema_version": 1,
    "kind": "design_mapping_not_execution",
    "source": "evals/scenarios.md",
}
_INTEGRITY_FIELDS = ("scenario", "required_behavior", "source_sha256")
_TEXT_FIELDS = ("rationale", "limitations")
_CELL = re.compile(r"(?<!\\)\|")
_RULE = re.compile(r":?-{3,}:?")


def scenario_rows(text):
    """Read only Scenario/Required behavior tables, not prose or package tables."""
    rows, active = [], False

    for line in map(str.strip, text.splitlines()):
        if not line.startswith("|"):
            active = False
            continue

        cells = [cell.strip() for cell in _CELL.split(line)[1:-1]]

        if cells == HEADER:
            active = True
        elif active and not (cells and all(_RULE.fullmatch(cell) for cell in cells)):
            if len(cells) != len(HEADER) or not all(cells):
                raise ValueError(f"Malformed scenario table row: {line}")

            rows.append(
                {
                    "id": f"scenario-{len(rows) + 1:03d}",
                    "scenario": cells[0],
                    "required_behavior": cells[1],
                    "source_sha256": sha256(line),
                }
            )

    if not rows:
        raise ValueError("No scenario rows found")

    return rows


def _entry_errors(entry, expected, available):
    if not isinstance(entry, dict) or not isinstance(entry.get("id"), str):
        return ["Inventory row must be an object with a string id"]

    row_id = entry["id"]

    if row_id not in expected:
        return [f"Unknown scenario row: {row_id}"]

    level, refs = entry.get("coverage"), entry.get("fixture_keys")
    errors = [
        f"Changed scenario text/hash: {row_id} ({field})"
        for field in _INTEGRITY_FIELDS
        if entry.get(field) != expected[row_id][field]
    ]
    errors += [
        f"Missing {field}: {row_id}"
        for field in _TEXT_FIELDS
        if not isinstance(entry.get(field), str) or not entry[field].strip()
    ]

    if level not in LEVELS:
        errors.append(f"Invalid coverage level: {row_id}")

    if not isinstance(refs, list) or not all(isinstance(key, str) for key in refs):
        return [*errors, f"fixture_keys must be a string list: {row_id}"]

    if len(refs) != len(set(refs)):
        errors.append(f"Duplicate fixture reference: {row_id}")
    if level == "none" and refs:
        errors.append(f"Uncovered row cannot claim fixture keys: {row_id}")
    if level in ("direct", "partial") and not refs:
        errors.append(f"Covered row needs precise fixture keys: {row_id}")

    return errors + [
        f"Invalid fixture reference: {row_id}: {key}"
        for key in refs
        if key not in available
    ]


def validate_inventory(rows, inventory, available_keys):
    errors = [
        f"Inventory {field} must be {value!r}"
        for field, value in CONSTANTS.items()
        if inventory.get(field) != value
    ]
    entries = inventory.get("rows")

    if not isinstance(entries, list):
        return [*errors, "Inventory rows must be a list"]

    expected = {row["id"]: row for row in rows}
    seen = Counter(
        entry["id"]
        for entry in entries
        if isinstance(entry, dict) and isinstance(entry.get("id"), str)
    )

    for entry in entries:
        errors += _entry_errors(entry, expected, available_keys)

    return [
        *errors,
        *(
            f"Duplicate scenario row: {row_id}"
            for row_id, count in seen.items()
            if count > 1
        ),
        *(
            f"Missing scenario row: {row_id}"
            for row_id in expected
            if row_id not in seen
        ),
    ]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", type=Path, default=ROOT / "evals/coverage.json")
    parser.add_argument("--scenarios", type=Path, default=ROOT / CONSTANTS["source"])
    parser.add_argument("--fixtures", type=Path, default=ROOT / "evals/fixtures")
    args = parser.parse_args(argv)

    try:
        rows = scenario_rows(args.scenarios.read_text(encoding="utf-8"))
        inventory = read_json(args.inventory)

        if not isinstance(inventory, dict):
            raise ValueError("Inventory must be an object")

        errors = validate_inventory(rows, inventory, fixture_keys(args.fixtures))
    except (OSError, ValueError) as exc:
        errors = [str(exc)]

    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors), file=sys.stderr)
        return 1

    totals = Counter(entry["coverage"] for entry in inventory["rows"])
    print(
        f"Design mapping: {len(rows)} scenario rows; "
        + "; ".join(f"{level}={totals[level]}" for level in LEVELS)
    )
    print(
        "Integrity only: no model runs, behavioral passes, or human scores established."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
