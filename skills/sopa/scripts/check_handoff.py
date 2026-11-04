#!/usr/bin/env python3
"""Check declared final-document reviews against current local file hashes.

This checks record consistency, not prose quality, truth or actual agent identity.
"""

import argparse
import hashlib
import json
from pathlib import Path

CHECKS = ("purpose", "audience", "evidence", "meaning", "requirements")
REVIEWER_CHECKS = ("audience", "evidence")


def evaluate(record, current_hashes):
    issues = []
    if not isinstance(record, dict):
        return {"status": "pending", "issues": ["Expected a handoff object"]}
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
    return {"status": "pending" if issues else "ready_for_author_review",
            "issues": issues, "review_modes": modes,
            "limits": "Declared scope/hash consistency only; no prose, fact, renderer or agent-identity certification."}


def inspect_record(path):
    path = Path(path).resolve()
    root = path.parent
    record = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(record, dict):
        return evaluate(record, {})
    hashes = {}
    for scope in ("draft", "artifact"):
        if scope not in record:
            continue
        item = record[scope]
        if not isinstance(item, dict) or not isinstance(item.get("path"), str):
            raise ValueError("Each declared file needs a relative path")
        relative = Path(item["path"])
        target = (root / relative).resolve()
        if relative.is_absolute() or not target.is_relative_to(root):
            raise ValueError("Declared files must remain inside the handoff folder")
        hashes[scope] = hashlib.sha256(target.read_bytes()).hexdigest()
    return evaluate(record, hashes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    args = parser.parse_args()
    try:
        report = inspect_record(args.record)
    except (OSError, ValueError, TypeError) as exc:
        parser.exit(1, "Handoff check failed: " + str(exc) + "\n")
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "ready_for_author_review" else 1


if __name__ == "__main__":
    raise SystemExit(main())
