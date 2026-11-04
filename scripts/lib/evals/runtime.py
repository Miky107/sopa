"""The staged plugin runtime and the frozen run snapshot (manifest, cases, runtime copy)."""

import shutil
import subprocess
from pathlib import Path

from lib.common import ROOT, sha256
from lib.evals.cases import subject_prompt
from lib.evals.clients import CLIENTS
from lib.evals.records import (
    CONDITIONS,
    digest_json,
    read_record,
    record_name,
    response_matches,
    save_record,
)

RUNTIME_PATHS = (".claude-plugin/plugin.json", "skills", "agents")
_SCHEMA_VERSION = 2


def runner_digest(root=ROOT):
    root = Path(root)
    return digest_json({p.relative_to(root).as_posix(): sha256(p.read_bytes())
                        for p in sorted((root / "scripts").rglob("*.py"))
                        if "__pycache__" not in p.parts})


def stage_runtime(dest, ref=None):
    """Stage only the installed files (no evals or docs), from a git ref or the working tree."""
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    if ref:
        archive = subprocess.run(
            ["git", "archive", ref, *RUNTIME_PATHS],
            cwd=ROOT,
            capture_output=True,
            check=True,
        ).stdout
        subprocess.run(["tar", "-x", "-C", str(dest)], input=archive, check=True)
        return dest
    for relative in RUNTIME_PATHS:
        source, target = ROOT / relative, dest / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc")) if source.is_dir() else shutil.copy2(
            source, target
        )
    return dest


def runtime_digest(root=ROOT):
    """Digest of relative path and bytes of every staged runtime file."""
    root = Path(root)
    files = sorted(
        path
        for relative in RUNTIME_PATHS
        for path in (
            (root / relative).rglob("*")
            if (root / relative).is_dir()
            else [root / relative]
        )
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    )
    return sha256(
        b"".join(
            path.relative_to(root).as_posix().encode() + path.read_bytes()
            for path in files
        )
    )


def _manifest(items, args, plugin_dir):
    client = CLIENTS[args.client]
    return {
        "schema_version": _SCHEMA_VERSION,
        "runtime_ref": args.ref or "working tree",
        "runtime_sha256": runtime_digest(plugin_dir),
        "runner_sha256": runner_digest(),
        "subject_client_version": getattr(args, "client_version", None),
        "subject_model": args.model,
        "subject_budget_usd": args.budget,
        "subject_budget_enforced": args.client == "claude",
        "client": args.client,
        "delegation_enabled": getattr(args, "allow_subagents", False),
        **({"execution_enabled": True} if getattr(args, "allow_execution", False) else {}),
        **({"codex_session_persistence": True} if getattr(args, "persist_codex_session", False) else {}),
        **({"claude_session_persistence": True} if getattr(args, "persist_claude_session", False) else {}),
        **({"subject_effort": args.effort} if args.effort else {}),
        "cases": [item["key"] for item in items],
        "cases_sha256": digest_json(items),
        "prompts_sha256": digest_json(
            [subject_prompt(item, c, getattr(args, "allow_subagents", False),
                            getattr(args, "allow_execution", False)) for item in items for c in CONDITIONS]
        ),
        "subject_prompts": {item["key"]: {c: subject_prompt(item, c, getattr(args, "allow_subagents", False),
                                                         getattr(args, "allow_execution", False)) for c in CONDITIONS}
                            for item in items},
        "isolation": (client.isolation.replace("ephemeral read-only workspace",
                      "temporary read-only workspace; session persistence requested")
                      if getattr(args, "persist_codex_session", False) else client.isolation),
        "activation": client.activation,
        **({"execution_boundary": "Bash is allowed; temporary cwd and prompt restrictions are not a filesystem or network sandbox."}
           if getattr(args, "allow_execution", False) else {}),
    }


def snapshot_run(out, items, args, plugin_dir):
    """Freeze the run on first use; afterwards require the same configuration, cases and runtime."""
    manifest = _manifest(items, args, plugin_dir)
    path = out / "manifest.json"
    if not path.exists():
        shutil.copytree(plugin_dir, out / "runtime")
        shutil.copytree(ROOT / "scripts", out / "executing-runner" / "scripts",
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        save_record(out / "cases.json", {"items": items})
        save_record(path, manifest)
        return manifest
    if read_record(path) != manifest:
        raise ValueError("Run configuration changed or legacy run: use a new --out")
    if read_record(out / "cases.json").get("items") != items:
        raise ValueError("Case snapshot changed")
    if runtime_digest(out / "runtime") != manifest["runtime_sha256"]:
        raise ValueError("Runtime snapshot changed")
    if runner_digest(out / "executing-runner") != manifest["runner_sha256"]:
        raise ValueError("Executing runner snapshot changed")
    return manifest


def snapshot_cases(out):
    """The frozen case items of a run; legacy runs without a snapshot are audit-only."""
    out = Path(out)
    manifest, items = (
        read_record(out / "manifest.json"),
        read_record(out / "cases.json").get("items"),
    )
    if manifest.get("schema_version") != _SCHEMA_VERSION or not isinstance(items, list):
        raise ValueError("No frozen case snapshot; legacy runs are audit-only")
    if digest_json(items) != manifest.get("cases_sha256"):
        raise ValueError("Case snapshot digest mismatch")
    if "subject_prompts" in manifest:
        prompts = manifest["subject_prompts"]
        if digest_json([prompts[item["key"]][c] for item in items for c in CONDITIONS]) != manifest["prompts_sha256"]:
            raise ValueError("Prompt snapshot digest mismatch")
    if "runner_sha256" in manifest and runner_digest(out / "executing-runner") != manifest["runner_sha256"]:
        raise ValueError("Executing runner snapshot changed")
    return items


def reuse_baseline(source, item, manifest):
    """A baseline response from an earlier run, if it is valid under both runs' configurations."""
    source = Path(source)
    prior = read_record(source / "manifest.json")
    record = read_record(source / "responses" / "baseline" / record_name(item["key"]))
    prior_items = {case["key"]: case for case in snapshot_cases(source)}
    if (
        prior_items.get(item["key"]) != item
        or not response_matches(record, item, "baseline", prior)
        or not response_matches(record, item, "baseline", manifest)
    ):
        raise ValueError(f"Incompatible baseline for {item['key']}")
    return {**record, "reused_from_run": source.name, "incurred_cost_usd": 0}
