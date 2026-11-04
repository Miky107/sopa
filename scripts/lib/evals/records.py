"""Run records: constants, digests, persistence, and validity of stored subject responses."""

import json
import shutil
import time
from pathlib import Path

from lib.common import dump_json, sha256
from lib.evals.cases import safe_name, subject_prompt

CONDITIONS = ("sopa", "baseline")
ORDERS = ("sopa_first", "baseline_first")
DIMENSIONS = ("fidelity", "task", "usefulness", "economy", "overall")


def digest_json(value):
    return sha256(
        json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    )


def parse_json(text):
    """Parse a JSON object, tolerating one fenced ```json block."""
    text = text.strip()
    if text.startswith("```json\n") and text.endswith("\n```"):
        text = text[8:-4]
    return json.loads(text)


def read_record(path):
    """A record dict; unreadable or non-object files become {"error": ...}, never an exception."""
    try:
        value = json.loads(Path(path).read_text())
        return value if isinstance(value, dict) else {"error": "not an object"}
    except (OSError, ValueError) as exc:
        return {"error": str(exc)}


def record_name(key):
    return f"{safe_name(key)}.json"


def load_records(out, section, categories, name):
    """One record per category (condition or order) for the same case file name."""
    return {
        category: read_record(Path(out) / section / category / name)
        for category in categories
    }


def save_record(path, record):
    """Write atomically, first copying any record being replaced into .attempts/."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        attempts = path.parent / ".attempts" / path.stem
        attempts.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, attempts / f"{time.time_ns()}.json")
    temporary = path.with_suffix(".tmp")
    temporary.write_text(dump_json(record))
    temporary.replace(path)


def subject_error(record):
    """Why a stored subject response is unusable, or None."""
    if record.get("error"):
        return str(record["error"])
    if record.get("is_error") is not False or record.get("returncode", 0) != 0:
        return "provider error or unsuccessful exit"
    if record.get("subtype", "success") != "success":
        return "incomplete provider result"
    response = record.get("response")
    if not isinstance(response, str) or not response.strip():
        return "empty response"
    return None


def response_matches(record, item, condition, manifest):
    """A successful record produced by exactly this case, prompt, and run configuration."""
    frozen = manifest.get("subject_prompts", {}).get(item["key"], {})
    expected = {
        "key": item["key"],
        "condition": condition,
        "prompt": frozen[condition] if condition in frozen else subject_prompt(item, condition),
        "case_sha256": digest_json(item),
        "model": manifest.get("subject_model"),
        "client": manifest.get("client"),
        "budget_usd": manifest.get("subject_budget_usd"),
        "effort": manifest.get("subject_effort"),
    }
    if condition == "sopa":
        expected["runtime_sha256"] = manifest.get("runtime_sha256")
    if "runner_sha256" in manifest:
        expected["runner_sha256"] = manifest["runner_sha256"]
    if record.get("execution_enabled", False) != manifest.get("execution_enabled", False):
        return False
    if record.get("codex_session_persistence", False) != manifest.get("codex_session_persistence", False):
        return False
    if record.get("claude_session_persistence", False) != manifest.get("claude_session_persistence", False):
        return False
    if "delegation_enabled" in manifest:
        expected["delegation_enabled"] = manifest["delegation_enabled"]
    return not subject_error(record) and all(
        record.get(k) == v for k, v in expected.items()
    )


def valid_subject_pair(subjects, item, manifest):
    return all(response_matches(subjects[c], item, c, manifest) for c in CONDITIONS)


def comparison_digest(item, sopa, baseline):
    return digest_json({"item": item, "sopa": sopa, "baseline": baseline})
