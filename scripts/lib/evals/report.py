"""Summarise a run directory into per-case statuses, outcome totals, costs, and a printed report."""

from pathlib import Path

from lib.common import dump_json
from lib.evals.cases import count_checks
from lib.evals.judge import dimension_outcome, judge_error, side_failures
from lib.evals.records import (
    CONDITIONS,
    DIMENSIONS,
    ORDERS,
    comparison_digest,
    digest_json,
    load_records,
    read_record,
    record_name,
    subject_error,
    valid_subject_pair,
)
from lib.evals.runtime import snapshot_cases

COVERAGE = (
    "valid",
    "not_run",
    "subject_error",
    "judge_error",
    "missing_judgment",
    "provenance_error",
)
OUTCOMES = ("sopa", "baseline", "tie", "order_disagreement")
COUNT_STATUSES = ("pass", "fail", "unverified")
_READINESS = "diagnostic_only; human, workflow, and cross-client gates separate"
_COST_NOTE = "Recorded amounts only; null means unreported charges, not zero cost. Reused baseline costs are not new spend."


def _zeros(keys):
    return dict.fromkeys(keys, 0)


def _record_names(out):
    """File name per case key, from whichever record carries the key."""
    return {
        record["key"]: path.name
        for section in ("responses", "verdicts")
        for path in (out / section).glob("*/*.json")
        if isinstance(record := read_record(path), dict)
        and isinstance(record.get("key"), str)
    }


def _case_status(
    out, key, item, name, subjects, judges, states, manifest, configuration
):
    if "subject_error" in states.values():
        return "subject_error"
    if "not_run" in states.values():
        return "not_run"
    modern = item is not None
    if modern and not valid_subject_pair(subjects, item, manifest):
        return "provenance_error"
    if any(not (out / "verdicts" / order / name).exists() for order in ORDERS):
        return "missing_judgment"
    if any(judge_error(record) for record in judges.values()):
        return "judge_error"
    if modern:
        input_digest = comparison_digest(item, subjects["sopa"], subjects["baseline"])
        if any(
            record.get("input_sha256") != input_digest
            or record.get("config_sha256") != digest_json(configuration)
            or record.get("key") != key
            or record.get("order") != order
            for order, record in judges.items()
        ):
            return "provenance_error"
    return "valid"


def _row(out, key, name, item, manifest, configuration, totals):
    subjects = load_records(out, "responses", CONDITIONS, name)
    judges = load_records(out, "verdicts", ORDERS, name)
    states = {
        c: "not_run"
        if not (out / "responses" / c / name).exists()
        else "subject_error"
        if subject_error(subjects[c])
        else "completed"
        for c in CONDITIONS
    }
    row = {"key": key, "sopa_failures": [], "baseline_failures": [], "subjects": states}
    row["judges"] = {
        order: "not_run"
        if not (out / "verdicts" / order / name).exists()
        else "judge_error" if judge_error(judges[order]) else "completed"
        for order in ORDERS
    }
    row["observability"] = {c: {
        "observation_error": subjects[c].get("observation_error"),
        "agent_activity": subjects[c].get("agent_activity"),
        "reviewer_invocations": subjects[c].get("reviewer_invocations"),
        "source_coverage": subjects[c].get("source_coverage"),
        "reviewer_source_coverage": subjects[c].get("reviewer_source_coverage"),
        "handoff_checks": subjects[c].get("handoff_checks"),
    } for c in CONDITIONS}
    if item is not None:
        row["count_checks"] = {
            c: count_checks(item, subjects[c]["response"])
            for c in CONDITIONS
            if isinstance(subjects[c].get("response"), str)
            and not subject_error(subjects[c])
        }
    row["status"] = _case_status(
        out, key, item, name, subjects, judges, states, manifest, configuration
    )
    if row["status"] == "valid":
        for dimension in DIMENSIONS:
            row[dimension] = dimension_outcome(judges, dimension)
            totals[dimension][row[dimension]] += 1
        for condition in CONDITIONS:
            row[f"{condition}_failures"] = side_failures(judges, condition)
    return row


def _total_cost(values):
    values = list(values)
    return None if any(value is None for value in values) else sum(values)


def _money(value):
    return None if value is None else round(value, 2)


def _sum_cost(paths):
    return _total_cost(read_record(path).get("cost_usd") for path in paths)


def _subject_statistics(out, valid_keys):
    cost, incurred = ({c: [] for c in CONDITIONS} for _ in range(2))
    lengths = {c: [] for c in CONDITIONS}
    for condition in CONDITIONS:
        for path in (out / "responses" / condition).glob("*.json"):
            record = read_record(path)
            cost[condition].append(record.get("cost_usd"))
            incurred[condition].append(record.get("incurred_cost_usd", record.get("cost_usd")))
            if record.get("key") in valid_keys:
                lengths[condition].append(len(record["response"].split()))
    return ({c: _total_cost(values) for c, values in cost.items()},
            {c: _total_cost(values) for c, values in incurred.items()}, lengths)


def summarize(out):
    out = Path(out)
    manifest = read_record(out / "manifest.json")
    modern = manifest.get("schema_version") == 2
    items = {item["key"]: item for item in snapshot_cases(out)} if modern else {}
    names = _record_names(out)
    expected = manifest.get("cases", sorted(names))
    configuration = read_record(out / "judge-config.json")
    totals = {d: _zeros(OUTCOMES) for d in DIMENSIONS}
    rows = [
        _row(
            out,
            key,
            names.get(key, record_name(key)),
            items.get(key),
            manifest,
            configuration,
            totals,
        )
        for key in expected
    ]
    coverage = _zeros(COVERAGE)
    subject_records = {c: _zeros(("completed", "subject_error", "not_run"))
                       for c in CONDITIONS}
    judge_records = {order: _zeros(("completed", "judge_error", "not_run"))
                     for order in ORDERS}
    for row in rows:
        coverage[row["status"]] += 1
        for condition, status in row["subjects"].items():
            subject_records[condition][status] += 1
        for order, status in row["judges"].items():
            judge_records[order][status] += 1
    cost, incurred, lengths = _subject_statistics(
        out, {row["key"] for row in rows if row["status"] == "valid"}
    )
    counts = {c: _zeros(COUNT_STATUSES) for c in CONDITIONS}
    overshoot = {c: [] for c in CONDITIONS}
    undershoot = {c: [] for c in CONDITIONS}
    for row in rows:
        for condition, checks in row.get("count_checks", {}).items():
            for check in checks:
                counts[condition][check["status"]] += 1
                if check["status"] == "fail" and check["over_by"]:
                    overshoot[condition].append(check["over_by"])
                if check["status"] == "fail" and check.get("under_by"):
                    undershoot[condition].append(check["under_by"])
    for condition, values in overshoot.items():
        counts[condition]["overshoot_words_or_chars"] = sorted(values)
        counts[condition]["undershoot_words_or_chars"] = sorted(undershoot[condition])
    return {
        "cases": coverage["valid"],
        "expected_cases": len(expected),
        "coverage": coverage,
        "subject_records": subject_records,
        "judge_records": judge_records,
        "status_note": (
            "Record completion is separate from comparison validity and writing quality. "
            "not_run means no record for that arm/order; it may not have been requested. "
            "complete and coverage describe paired comparisons, including provenance checks."
        ),
        "complete": bool(expected) and coverage["valid"] == len(expected),
        "provenance": "frozen" if modern else "legacy_unverified_snapshot",
        "totals": totals,
        "subject_cost_usd": {c: _money(v) for c, v in cost.items()},
        "subject_incurred_cost_usd": {c: _money(v) for c, v in incurred.items()},
        "judge_cost_usd": _money(_sum_cost((out / "verdicts").glob("*/*.json"))),
        "archived_attempt_cost_usd": _money(_sum_cost(out.glob("**/.attempts/*/*.json"))),
        "deterministic_counts": counts,
        "readiness": _READINESS,
        "cost_note": _COST_NOTE,
        "mean_response_words": {
            c: round(sum(v) / len(v)) if v else None for c, v in lengths.items()
        },
        "rows": rows,
    }


def wilson(wins, total, z=1.96):
    """95% Wilson interval for a share; descriptive only at these sample sizes."""
    if not total:
        return None
    centre = (wins / total + z * z / (2 * total)) / (1 + z * z / total)
    half = (
        z
        * (
            (wins / total * (1 - wins / total) / total + z * z / (4 * total * total))
            ** 0.5
        )
        / (1 + z * z / total)
    )
    return round(centre - half, 3), round(centre + half, 3)


def _print_report(summary):
    print(
        f"Valid pairs: {summary['cases']}/{summary['expected_cases']}; "
        f"provenance: {summary['provenance']}"
    )
    print(f"Subject records: {summary['subject_records']}")
    print(f"Judge records: {summary['judge_records']}")
    print(f"Comparison coverage: {summary['coverage']}")
    print(summary["status_note"])
    for dimension, t in summary["totals"].items():
        print(
            f"  {dimension:<11} sopa {t['sopa']:>3}  baseline {t['baseline']:>3}  "
            f"tie {t['tie']:>3}  order disagreement {t['order_disagreement']:>3}"
        )
    for dimension, t in summary["totals"].items():
        decisive = t["sopa"] + t["baseline"]
        if interval := wilson(t["sopa"], decisive):
            print(
                f"  {dimension:<11} Sopa share of decisive pairs {t['sopa']}/{decisive}, "
                f"95% Wilson {interval[0]}-{interval[1]} (descriptive; one judge run per order)"
            )
    print(f"Deterministic counts: {summary['deterministic_counts']}")
    print(f"Mean response words (valid pairs): {summary['mean_response_words']}")
    print(f"Subject cost USD: {summary['subject_cost_usd']}")
    for row in summary["rows"]:
        flags = "".join(
            f"  {'SOPA-FAIL' if c == 'sopa' else 'BASE-FAIL'}: "
            f"{'; '.join(row[f'{c}_failures'])[:160]}"
            for c in CONDITIONS
            if row[f"{c}_failures"]
        )
        print(f"{row['key']:<48} {row.get('overall', row['status']):<18}{flags}")


def report(args):
    summary = summarize(args.out)
    (Path(args.out) / "summary.json").write_text(dump_json(summary))
    _print_report(summary)
    return summary["complete"]
