#!/usr/bin/env python3
"""Read-only editorial observations. No model, network, rewriting or quality score."""

import argparse
import difflib
import hashlib
import json
import sys
from pathlib import Path

# This sibling ships with both standalone skills. Do not write bytecode into an
# installed plugin merely to reuse its existing, documented counting conventions.
sys.dont_write_bytecode = True
from check_handoff import measure_limits  # noqa: E402


LIMITATIONS = [
    "Exact matches and declarations do not establish truth, support, relevance or meaning.",
    "Judgments belong to the supplying agent; this tool does not evaluate semantics.",
    "Hashes identify the supplied UTF-8 text snapshots, not external files or current sources.",
]


def fields(value, required, optional=()):
    if not isinstance(value, dict):
        raise ValueError("Expected a JSON object")
    missing = set(required) - value.keys()
    extra = value.keys() - set(required) - set(optional)
    if missing or extra:
        raise ValueError(f"Invalid fields: missing={sorted(missing)}, unexpected={sorted(extra)}")


def string(value, name, nonempty=True):
    if not isinstance(value, str) or (nonempty and not value.strip()):
        raise ValueError(f"{name} must be {'a nonempty' if nonempty else 'a'} string")
    # Reject escaped lone surrogates: snapshots must have an actual UTF-8 encoding.
    value.encode("utf-8")
    return value


def sequence(value, name):
    if not isinstance(value, list):
        raise ValueError(f"{name} must be an array")
    return value


def unique(items, name):
    if len(items) != len(set(items)):
        raise ValueError(f"Duplicate {name}")


def texts(value):
    if not isinstance(value, dict) or not value:
        raise ValueError("texts must be a nonempty object of named text snapshots")
    for key, text in value.items():
        string(key, "text ID")
        string(text, f"texts.{key}", nonempty=False)
    return value


def envelope(command, snapshots):
    return {
        "schema_version": 1,
        "command": command,
        "status": "complete",
        "hashes": {key: hashlib.sha256(text.encode("utf-8")).hexdigest()
                   for key, text in snapshots.items()},
        "observations": [],
        "judgments": [],
        "pending": [],
        "limitations": LIMITATIONS.copy(),
    }


def occurrences(text, quote):
    """All exact, overlapping matches; offsets are Python Unicode code points."""
    start = 0
    found = []
    while (start := text.find(quote, start)) >= 0:
        found.append({"start": start, "end": start + len(quote)})
        start += 1
    return found


def resolve_anchors(snapshots, requested):
    result, ids = [], []
    for anchor in sequence(requested, "anchors"):
        fields(anchor, ("id", "text", "quote"), ("occurrence",))
        key = string(anchor["id"], "anchor ID")
        text_id = string(anchor["text"], "anchor text ID")
        quote = string(anchor["quote"], "anchor quote")
        if text_id not in snapshots:
            raise ValueError(f"Unknown text ID: {text_id}")
        occurrence = anchor.get("occurrence")
        if "occurrence" in anchor and (type(occurrence) is not int or occurrence < 1):
            raise ValueError("occurrence must be a positive, one-based integer")
        matches = occurrences(snapshots[text_id], quote)
        selected = None
        if not matches:
            status = "missing"
        elif occurrence is not None:
            if occurrence <= len(matches):
                status, selected = "resolved", matches[occurrence - 1]
            else:
                status = "occurrence_out_of_range"
        elif len(matches) == 1:
            status, selected = "resolved", matches[0]
        else:
            status = "ambiguous"
        result.append({"id": key, "text": text_id, "quote": quote,
                       "occurrence": occurrence, "status": status,
                       "matches": matches, "selected": selected})
        ids.append(key)
    unique(ids, "anchor IDs")
    return result


def compare(data):
    fields(data, ("original", "revision"), ("protected", "schema_version"))
    before = string(data["original"], "original", nonempty=False)
    after = string(data["revision"], "revision", nonempty=False)
    report = envelope("compare", {"original": before, "revision": after})
    # Line-level matching avoids quadratic character matching on repetitive prose.
    # Character offsets still locate the exact changed input, without normalization.
    old_lines, new_lines = before.splitlines(keepends=True), after.splitlines(keepends=True)
    def offsets(lines):
        result = [0]
        for line in lines:
            result.append(result[-1] + len(line))
        return result
    old_at, new_at = offsets(old_lines), offsets(new_lines)
    for operation, a, b, c, d in difflib.SequenceMatcher(
            None, old_lines, new_lines, autojunk=False).get_opcodes():
        if operation != "equal":
            report["observations"].append({
                "kind": "text_change", "operation": operation,
                "original": {"start": old_at[a], "end": old_at[b],
                             "text": before[old_at[a]:old_at[b]]},
                "revision": {"start": new_at[c], "end": new_at[d],
                             "text": after[new_at[c]:new_at[d]]},
            })
    protected = sequence(data.get("protected", []), "protected")
    for quote in protected:
        string(quote, "protected fragment")
    unique(protected, "protected fragments")
    for quote in protected:
        old_matches, new_matches = occurrences(before, quote), occurrences(after, quote)
        if not old_matches:
            raise ValueError("A protected fragment is absent from the original")
        intact = len(old_matches) == len(new_matches)
        report["observations"].append({"kind": "protected_fragment", "quote": quote,
                                       "original_matches": old_matches,
                                       "revision_matches": new_matches,
                                       "status": "pass" if intact else "fail"})
        if not intact:
            report["status"] = "fail"
    report["limitations"].append(
        "A preserved fragment can move or acquire different context; compare does not certify meaning.")
    return report


def anchors(data):
    fields(data, ("texts", "anchors"), ("schema_version",))
    snapshots = texts(data["texts"])
    report = envelope("anchors", snapshots)
    report["observations"] = resolve_anchors(snapshots, data["anchors"])
    report["pending"] = [{"anchor": a["id"], "reason": a["status"]}
                         for a in report["observations"] if a["status"] != "resolved"]
    if report["pending"]:
        report["status"] = "pending"
    return report


def coverage(data):
    fields(data, ("texts", "anchors", "subjects", "assessments"), ("schema_version",))
    report = anchors({"texts": data["texts"], "anchors": data["anchors"]})
    report["command"] = "coverage"
    anchor_map = {anchor["id"]: anchor for anchor in report["observations"]}
    subjects = {}
    for subject in sequence(data["subjects"], "subjects"):
        fields(subject, ("id", "description"))
        key = string(subject["id"], "subject ID")
        string(subject["description"], "subject description")
        if key in subjects:
            raise ValueError("Duplicate subject IDs")
        subjects[key] = subject["description"]
    if not subjects:
        raise ValueError("subjects must not be empty")
    assessed = []
    for assessment in sequence(data["assessments"], "assessments"):
        fields(assessment, ("subject", "status", "reason", "anchor_ids"))
        key = string(assessment["subject"], "assessment subject")
        if key not in subjects:
            raise ValueError(f"Unknown subject ID: {key}")
        status = assessment["status"]
        if status not in ("addressed", "partial", "open"):
            raise ValueError("Assessment status must be addressed, partial or open")
        string(assessment["reason"], "assessment reason")
        refs = sequence(assessment["anchor_ids"], "anchor_ids")
        for ref in refs:
            string(ref, "anchor reference")
            if ref not in anchor_map:
                raise ValueError(f"Unknown anchor ID: {ref}")
        unique(refs, "anchor references")
        unresolved = [ref for ref in refs if anchor_map[ref]["status"] != "resolved"]
        report["judgments"].append({**assessment, "description": subjects[key],
                                    "provenance": "agent_declared",
                                    "anchors_resolved": bool(refs) and not unresolved})
        if status != "addressed" or not refs or unresolved:
            report["pending"].append({"subject": key, "reason":
                "judgment_" + status if status != "addressed" else
                "unanchored" if not refs else "unresolved_anchors"})
        assessed.append(key)
    unique(assessed, "subject assessments")
    for key in sorted(subjects.keys() - set(assessed)):
        report["pending"].append({"subject": key, "reason": "no_assessment"})
    if report["pending"]:
        report["status"] = "pending"
    report["limitations"].append(
        "Subject selection and completeness are agent declarations. Complete means bookkeeping only.")
    return report


def constraints(data):
    fields(data, ("text",), ("limits", "required", "protected", "schema_version"))
    text = string(data["text"], "text", nonempty=False)
    report = envelope("constraints", {"text": text})
    limits = sequence(data.get("limits", []), "limits")
    for result in measure_limits(limits, text):
        report["observations"].append({"kind": "length", **result})
        if result["status"] != "pass":
            report["status"] = "fail"
    for kind in ("required", "protected"):
        fragments = sequence(data.get(kind, []), kind)
        for quote in fragments:
            string(quote, kind + " fragment")
        unique(fragments, kind + " fragments")
        for quote in fragments:
            matches = occurrences(text, quote)
            report["observations"].append({"kind": kind + "_fragment", "quote": quote,
                                           "matches": matches,
                                           "status": "pass" if matches else "fail"})
            if not matches:
                report["status"] = "fail"
    if not report["observations"]:
        raise ValueError("Supply at least one limit, required or protected fragment")
    return report


COMMANDS = {"compare": compare, "anchors": anchors, "coverage": coverage,
            "constraints": constraints}


def evaluate(command, data):
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    version = data.get("schema_version", 1)
    if type(version) is not int or version != 1:
        raise ValueError("Only schema_version 1 is supported")
    return COMMANDS[command](data)


def _object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON field: {key}")
        result[key] = value
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=COMMANDS)
    parser.add_argument("--input", type=Path, help="UTF-8 JSON file; otherwise read stdin")
    args = parser.parse_args(argv)
    try:
        payload = (args.input.read_bytes() if args.input else sys.stdin.buffer.read()).decode("utf-8")
        data = json.loads(payload, object_pairs_hook=_object,
                          parse_constant=lambda value: (_ for _ in ()).throw(
                              ValueError(f"Invalid JSON constant: {value}")))
        report = evaluate(args.command, data)
    except (ValueError, OSError, TypeError, OverflowError, RecursionError) as exc:
        print(f"editorial: {exc}", file=sys.stderr)
        return 2
    sys.stdout.buffer.write((json.dumps(report, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
    return 1 if report["status"] == "fail" else 0


if __name__ == "__main__":
    sys.exit(main())
