"""Fixture packets become cases; the subject prompt is identical across conditions."""

import json
import hashlib
import re
from pathlib import Path

from lib.common import ROOT, read_json, skill_names

FIXTURES = ROOT / "evals" / "fixtures"

# Assessor-only fields: never rendered into what a subject sees.
HIDDEN_FROM_SUBJECT = {
    "evaluation_plan",
    "status",
    "expected",
    "assessment",
    "entry_skill",
    "count_checks",
    "handoff_checks",
}
# Packet bookkeeping: shared with cases only when absent from this set.
PACKET_ONLY = {
    "cases",
    "id",
    "fixture_type",
    "skill_source_commit",
    "skill_version",
    "environment",
}

REVIEW_ONLY = re.compile(
    r"^\s*(review|critique|assess|evaluate|give feedback|comment on|check)\b", re.I
)
EDIT_VERBS = re.compile(
    r"\b(revise|rewrite|edit|copyedit|draft|write|shorten|translate|prepare|adapt|return the)\b",
    re.I,
)
_SAFE_NAME = re.compile(r"[^A-Za-z0-9_.-]")

GUIDANCE_ACCESS = (
    "You may read available skill instructions and their reference files. "
    "All document evidence is supplied below; do not seek additional evidence.\n"
)

SUBJECT_PREAMBLE = (
    "This is a self-contained writing request. Work offline: do not browse the "
    "web, delegate, or write files. All of the task material is below.\n"
)

_UNITS = {"words": lambda text: len(text.split()), "characters": len}


def safe_name(key):
    return _SAFE_NAME.sub("_", key)


def validate_count_checks(checks):
    """Reject malformed assessor metadata before any provider call."""
    if not isinstance(checks, list):
        raise ValueError("count_checks must be a list")
    for index, check in enumerate(checks):
        prefix = f"count_checks[{index}]"
        if not isinstance(check, dict):
            raise ValueError(f"{prefix} must be an object")
        if type(check.get("max")) is not int or check["max"] < 0:
            raise ValueError(f"{prefix}.max must be a nonnegative integer")
        if "min" in check and (type(check["min"]) is not int
                               or not 0 <= check["min"] <= check["max"]):
            raise ValueError(f"{prefix}.min must be an integer between zero and max")
        if check.get("unit", "words") not in tuple(_UNITS):
            raise ValueError(f"{prefix} has an unknown unit")
        scope = check.get("scope", "whole")
        if scope not in ("whole", "between", "after"):
            raise ValueError(f"{prefix} has an unknown scope")
        delimiters = ("start", "end") if scope == "between" else ("start",) if scope == "after" else ()
        for name in delimiters:
            if not isinstance(check.get(name), str) or not check[name]:
                raise ValueError(f"{prefix}.{name} must be a nonempty string")
        if scope == "between" and check["start"] == check["end"]:
            raise ValueError(f"{prefix} needs distinct delimiters")
        if set(check) - {"min", "max", "unit", "scope", *delimiters}:
            raise ValueError(f"{prefix} has unexpected fields")


def validate_handoff_checks(case):
    checks = case.get("handoff_checks", [])
    if not isinstance(checks, list):
        raise ValueError("handoff_checks must be a list")
    for check in checks:
        if (not isinstance(check, dict) or set(check) != {"field", "role"}
                or not isinstance(check["field"], str)
                or check["field"] in HIDDEN_FROM_SUBJECT
                or not isinstance(check["role"], str) or not check["role"]
                or not isinstance(case.get(check["field"]), str)
                or not case[check["field"]]):
            raise ValueError("A handoff check needs an existing text field and a role")


def handoff_checks(item, calls):
    """Observe exact inline source exposure; no claim about files or inherited context."""
    case = item["case"]
    validate_handoff_checks(case)
    readings = []
    for check in case.get("handoff_checks", []):
        source = case[check["field"]]
        matching = [call for call in calls
                    if call.get("name") in ("Agent", "Task")
                    and isinstance(call.get("input"), dict)
                    and call["input"].get("subagent_type") == check["role"]]
        complete = [call.get("id") for call in matching
                    if isinstance(call["input"].get("prompt"), str)
                    and source in call["input"]["prompt"]]
        readings.append({"check": check,
                         "source_sha256": hashlib.sha256(source.encode("utf-8")).hexdigest(),
                         "matching_calls": len(matching),
                         "complete_source_in_calls": complete,
                         "status": "complete_source_observed" if complete else "not_observed",
                         "scope": "Exact text in matching Agent/Task prompt only; not file reads, inherited context or review quality."})
    return readings


def _packet_items(path, data):
    shared = {
        k: v for k, v in data.items() if k not in HIDDEN_FROM_SUBJECT | PACKET_ONLY
    }
    for case in data["cases"]:
        if not isinstance(case, dict) or not isinstance(case.get("id"), str):
            raise ValueError(f"Invalid fixture case in {path.name}")
        try:
            validate_count_checks(case.get("count_checks", []))
            validate_handoff_checks(case)
        except ValueError as exc:
            raise ValueError(f"{path.name}:{case['id']}: {exc}") from exc
        yield {
            "key": f"{path.stem}:{case['id']}",
            "packet": path.name,
            "shared": shared,
            "case": case,
            "plan": data.get("evaluation_plan"),
        }


def load_cases(fixtures=FIXTURES):
    """Case dicts with packet context, in stable order; only packets with a cases list run."""
    cases = []
    for path in sorted(Path(fixtures).glob("*.json")):
        data = read_json(path)
        if isinstance(data, dict) and isinstance(data.get("cases"), list):
            cases.extend(_packet_items(path, data))
    keys = [case["key"] for case in cases]
    if len(keys) != len({safe_name(key) for key in keys}):
        raise ValueError("Duplicate case key or output filename collision")
    return cases


def fixture_keys(fixtures=FIXTURES):
    """The set of runnable `packet-stem:case-id` keys, as `run_evals.py list` shows them."""
    return {case["key"] for case in load_cases(fixtures)}


def select(cases, wanted):
    """Cases whose key or packet stem is wanted; unknown names are an error."""
    if not wanted:
        return cases
    names = lambda case: (case["key"], case["packet"].removesuffix(".json"))  # noqa: E731
    chosen = [case for case in cases if set(names(case)) & set(wanted)]
    missing = set(wanted) - {name for case in chosen for name in names(case)}
    if missing:
        raise ValueError(f"Unknown cases or packets: {sorted(missing)}")
    return chosen


def entry_skill(case):
    """The skill a case enters: explicit, else sopa-review for critique-only requests."""
    explicit = case["case"].get("entry_skill")
    if explicit is not None:
        if explicit not in skill_names():
            raise ValueError("Invalid explicit entry_skill")
        return explicit
    request = str(case["case"].get("request", ""))
    return (
        "sopa-review"
        if REVIEW_ONLY.search(request) and not EDIT_VERBS.search(request)
        else "sopa"
    )


def render_fields(fields):
    def value(v):
        return (
            json.dumps(v, ensure_ascii=False, indent=2)
            if isinstance(v, (dict, list))
            else v
        )

    return "\n\n".join(
        f"## {key.replace('_', ' ').capitalize()}\n{value(v)}"
        for key, v in fields.items()
    )


def subject_prompt(item, condition, allow_subagents=False, allow_execution=False):
    """The same task text for every condition, plus a Sopa entry command only for Sopa."""
    visible = {k: v for k, v in item["case"].items() if k not in HIDDEN_FROM_SUBJECT}
    preamble = ("This is a self-contained writing request. Work offline: do not browse the "
                "web or write files. Native subagents are permitted for requested reviews; "
                "wait for their results. All task material is below.\n"
                if allow_subagents else SUBJECT_PREAMBLE)
    if allow_execution:
        preamble = (
            "This is a self-contained writing request. Work offline: do not browse "
            "the web or contact external services. You may execute local commands "
            "to check the supplied text and use available skill helpers. Write "
            "scratch files only in the current temporary working directory; do "
            "not modify plugin files or other locations. Use only the supplied "
            "sources and available guidance. "
            + ("Native subagents are permitted for requested reviews; wait for their results. "
               if allow_subagents else "Do not delegate. ")
            + "All task material is below.\n"
        )
    body = preamble + GUIDANCE_ACCESS + "".join(
        f"\n{render_fields(f)}\n" for f in (item["shared"], visible) if f
    )
    return f"/sopa:{entry_skill(item)}\n{body}" if condition == "sopa" else body


def _count_text(check, response):
    """The text a check counts, or None when its delimiters are not found exactly once in order."""
    scope = check.get("scope", "whole")
    if scope == "whole":
        return response
    if scope == "after":
        start = check["start"]
        return response.split(start, 1)[1] if start and response.count(start) == 1 else None
    if scope != "between":
        raise ValueError("Unknown counting scope")
    start, end = check["start"], check["end"]
    if (
        response.count(start) != 1
        or response.count(end) != 1
        or response.index(start) >= response.index(end)
    ):
        return None
    return response.split(start, 1)[1].split(end, 1)[0]


def count_checks(item, response):
    """Deterministic readings for declared maxima and optional inclusive minima."""
    readings = []
    for check in item["case"].get("count_checks", []):
        unit = check.get("unit", "words")
        if unit not in _UNITS:
            raise ValueError("Unknown counting unit")
        text = _count_text(check, response)
        count = None if text is None else _UNITS[unit](text)
        status = (
            "unverified"
            if count is None
            else "pass"
            if check.get("min", 0) <= count <= check["max"]
            else "fail"
        )
        readings.append({
            "check": check,
            "status": status,
            "count": count,
            "over_by": None if count is None else max(0, count - check["max"]),
            **({"under_by": None if count is None else max(0, check["min"] - count)}
               if "min" in check else {}),
        })
    return readings
