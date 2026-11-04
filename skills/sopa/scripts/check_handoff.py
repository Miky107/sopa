#!/usr/bin/env python3
"""Check declared final-document reviews against current local file hashes.

This checks record consistency, not prose quality, truth or actual agent identity.
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

CHECKS = ("purpose", "audience", "evidence", "meaning", "requirements")
REVIEWER_CHECKS = ("audience", "evidence")
COUNTERS = {
    "words": lambda text: len(text.split()),
    "characters": len,
    "utf8_bytes": lambda text: len(text.encode("utf-8")),
    "utf16_units": lambda text: len(text.encode("utf-16-le")) // 2,
}


def measure_limits(limits, text):
    """Count explicitly scoped UTF-8 source text, without guessing field boundaries."""
    if not isinstance(limits, list):
        raise ValueError("length_limits must be a list")
    readings = []
    for limit in limits:
        if not isinstance(limit, dict) or type(limit.get("max")) is not int or limit["max"] < 0:
            raise ValueError("Each length limit needs a nonnegative integer max")
        if "min" in limit and (type(limit["min"]) is not int
                               or not 0 <= limit["min"] <= limit["max"]):
            raise ValueError("Length min must be an integer between zero and max")
        unit, scope = limit.get("unit"), limit.get("scope", "whole")
        if (not isinstance(unit, str) or unit not in COUNTERS
                or scope not in ("whole", "between", "after")):
            raise ValueError("Unsupported length unit or scope")
        delimiters = ("start", "end") if scope == "between" else ("start",) if scope == "after" else ()
        if set(limit) - {"unit", "scope", "min", "max", *delimiters}:
            raise ValueError("Unexpected length-limit fields")
        selected = text
        if scope != "whole":
            start, end = limit.get("start"), limit.get("end")
            if not isinstance(start, str) or not start:
                raise ValueError("A field limit needs a nonempty start delimiter")
            if scope == "between" and (not isinstance(end, str) or not end):
                raise ValueError("A between-field limit needs a nonempty end delimiter")
            start_at = text.find(start)
            content_at = start_at + len(start)
            end_at = text.find(end) if scope == "between" else len(text)
            if (start_at < 0 or text.find(start, start_at + 1) != -1
                    or (scope == "between" and (
                        end_at < content_at or text.find(end, end_at + 1) != -1))):
                selected = None
            else:
                selected = text[content_at:end_at]
        count = None if selected is None else COUNTERS[unit](selected)
        readings.append({"limit": limit, "count": count,
                         "status": "unverified" if count is None else
                         "pass" if limit.get("min", 0) <= count <= limit["max"] else "fail"})
    return readings


def evaluate(record, current_hashes, length_checks=None):
    issues = []
    if not isinstance(record, dict):
        return {"status": "pending", "issues": ["Expected a handoff object"]}
    sources = record.get("sources", {})
    if not isinstance(sources, dict) or any(not isinstance(k, str) or not k.strip()
                                            for k in sources):
        return {"status": "pending", "issues": ["Expected named source files"]}
    source_hashes = current_hashes.get("sources", {})
    if not isinstance(source_hashes, dict):
        source_hashes = {}
    for name, source in sources.items():
        expected = source.get("sha256") if isinstance(source, dict) else None
        if not expected or source_hashes.get(name) != expected:
            issues.append(f"source {name}: missing or stale file hash")
    for scope in ("draft", "artifact"):
        if scope == "artifact" and scope not in record:
            continue
        declared = record.get(scope)
        expected = declared.get("sha256") if isinstance(declared, dict) else None
        if not expected or current_hashes.get(scope) != expected:
            issues.append(f"{scope}: missing or stale file hash")
        if scope == "artifact" and (
            not isinstance(declared, dict)
            or not current_hashes.get("draft")
            or declared.get("draft_sha256") != current_hashes.get("draft")
        ):
            issues.append("artifact: export does not declare the current draft as its source")
    checks = record.get("checks", {})
    if not isinstance(checks, dict):
        checks = {}
    required = (*CHECKS, *(("artifact",) if "artifact" in record else ()))
    modes = {}
    for name in required:
        check = checks.get(name, {})
        if not isinstance(check, dict):
            check = {}
        scope = "artifact" if name == "artifact" else "draft"
        if check.get("sha256") != current_hashes.get(scope) or not current_hashes.get(scope):
            issues.append(f"{name}: review does not cover the current {scope}")
        dependencies = check.get("source_sha256", {} if not sources else None)
        if not isinstance(dependencies, dict):
            issues.append(f"{name}: source dependencies are not recorded")
        else:
            for source, digest in dependencies.items():
                if (source not in sources or not digest
                        or source_hashes.get(source) != digest):
                    issues.append(f"{name}: review does not cover current source {source}")
        status = check.get("status")
        if status == "not_applicable":
            if not isinstance(check.get("reason"), str) or not check["reason"].strip():
                issues.append(f"{name}: not-applicable needs a reason")
        elif status != "passed":
            issues.append(f"{name}: check pending or failed")
        if name in REVIEWER_CHECKS:
            mode = check.get("mode")
            modes[name] = mode
            if mode not in ("self", "delegated"):
                issues.append(f"{name}: review mode is missing")
            if mode == "delegated" and not check.get("reviewer_id"):
                issues.append(f"{name}: no observed reviewer identifier recorded")
    independent = record.get("independent_required", [])
    if not isinstance(independent, list) or any(n not in REVIEWER_CHECKS for n in independent):
        issues.append("Invalid independent-review requirement")
    else:
        for name in independent:
            if modes.get(name) != "delegated":
                issues.append(f"{name}: requested independent review is pending")
    blockers = record.get("blockers")
    if not isinstance(blockers, list) or blockers:
        issues.append("Material blockers are unresolved or not recorded")
    limits = record.get("length_limits", [])
    if not isinstance(limits, list) or (limits and (
            length_checks is None or len(length_checks) != len(limits))):
        issues.append("Declared length limits have not been measured")
    for index, reading in enumerate(length_checks or []):
        if reading.get("status") != "pass":
            issues.append(f"length limit {index + 1}: {reading.get('status', 'unverified')}")
    return {"status": "pending" if issues else "ready_for_author_review",
            "issues": issues, "review_modes": modes,
            "source_tracking": "declared" if sources else "not_declared",
            "source_hashes": source_hashes,
            "length_checks": length_checks or [],
            "limits": "Declared scope/hash and source-length checks only; no prose, fact, renderer or agent-identity certification."}


def _read_declared_file(root, item):
    if not isinstance(item, dict) or not isinstance(item.get("path"), str):
        raise ValueError("Each declared file needs a relative path")
    relative = Path(item["path"])
    target = (root / relative).resolve()
    if relative.is_absolute() or not target.is_relative_to(root):
        raise ValueError("Declared files must remain inside the handoff folder")
    return target.read_bytes()


def inspect_record(path):
    path = Path(path).resolve()
    root = path.parent
    record = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(record, dict):
        return evaluate(record, {})
    hashes, draft_bytes = {}, None
    for scope in ("draft", "artifact"):
        if scope not in record:
            continue
        contents = _read_declared_file(root, record[scope])
        hashes[scope] = hashlib.sha256(contents).hexdigest()
        if scope == "draft":
            draft_bytes = contents
    sources = record.get("sources", {})
    if not isinstance(sources, dict) or any(not isinstance(k, str) or not k.strip()
                                            for k in sources):
        raise ValueError("Expected named source files")
    hashes["sources"] = {
        name: hashlib.sha256(_read_declared_file(root, item)).hexdigest()
        for name, item in sources.items()
    }
    length_checks = None
    if "length_limits" in record:
        limits = record["length_limits"]
        if limits and draft_bytes is None:
            raise ValueError("Length checks require a declared UTF-8 draft")
        length_checks = measure_limits(limits, draft_bytes.decode("utf-8") if limits else "")
    return evaluate(record, hashes, length_checks)


def inspect_text_bytes(contents, limits):
    """Measure one byte snapshot; no editorial-readiness declaration."""
    if not isinstance(limits, list) or not limits:
        raise ValueError("Text checks require at least one explicit length limit")
    readings = measure_limits(limits, contents.decode("utf-8"))
    status = ("unverified" if any(r["status"] == "unverified" for r in readings)
              else "fail" if any(r["status"] == "fail" for r in readings) else "pass")
    return {"status": status, "sha256": hashlib.sha256(contents).hexdigest(),
            "length_checks": readings,
            "limits": "Source-text length only; no editorial, factual or rendered-artifact certification."}


def inspect_text(path, limits):
    return inspect_text_bytes(Path(path).read_bytes(), limits)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path, nargs="?")
    parser.add_argument("--text", type=Path, help="Check a UTF-8 source file without a review record")
    parser.add_argument("--emit-checked-text", action="store_true",
                        help="Emit the measured bytes only on pass; report on stderr")
    limit_args = parser.add_mutually_exclusive_group()
    limit_args.add_argument("--max-words", type=int, help="Whole-source whitespace-separated word cap")
    limit_args.add_argument("--limits", type=Path, help="JSON array of explicit length limits")
    args = parser.parse_args()
    if (args.record is None) == (args.text is None):
        parser.error("Choose a record or --text, not both")
    if args.emit_checked_text and args.text is None:
        parser.error("--emit-checked-text requires --text")
    has_limits = args.max_words is not None or args.limits is not None
    if bool(args.text) != has_limits:
        parser.error("--text requires --max-words or --limits; record mode uses its declared limits")
    try:
        if args.text:
            limits = ([{"unit": "words", "max": args.max_words}]
                      if args.max_words is not None else
                      json.loads(args.limits.read_text(encoding="utf-8")))
            contents = args.text.read_bytes()
            report = inspect_text_bytes(contents, limits)
        else:
            report = inspect_record(args.record)
    except (OSError, ValueError, TypeError) as exc:
        parser.exit(1, "Handoff check failed: " + str(exc) + "\n")
    if args.emit_checked_text:
        print(json.dumps(report, indent=2), file=sys.stderr)
        if report["status"] == "pass":
            sys.stdout.buffer.write(contents)
    else:
        print(json.dumps(report, indent=2))
    return 0 if report["status"] in ("ready_for_author_review", "pass") else 1


if __name__ == "__main__":
    raise SystemExit(main())
