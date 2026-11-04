"""Preserve comparison evidence without rewriting the source run directories."""

from pathlib import Path

from lib.common import dump_json, sha256, write_new
from lib.evals.records import read_record
from lib.evals.report import summarize
from lib.evals.runtime import runtime_digest, snapshot_cases

_RETAINED = frozenset({"manifest.json", "judge-config.json", "cases.json"})
_LIMITS = (
    "Legacy provenance is not reconstructed. Hashes alone do not retain file contents. "
    "Full archives include JSON records and available runtime and executing-runner snapshots."
)


def _json_files(source, full):
    files = {}
    for path in sorted(source.rglob("*.json")):
        if path.name == "summary.json":
            continue
        relative = path.relative_to(source).as_posix()
        files[relative] = {
            "sha256": sha256(path.read_bytes()),
            **({"record": read_record(path)} if full or relative in _RETAINED else {}),
        }
    return files


def _runtime_snapshot(source, manifest, full):
    if not full or manifest.get("schema_version") != 2:
        return {}
    snapshot_cases(source)
    root = source / "runtime"
    if runtime_digest(root) != manifest.get("runtime_sha256"):
        raise ValueError("Runtime snapshot digest mismatch")
    return {
        path.relative_to(root).as_posix(): {
            "sha256": sha256(path.read_bytes()),
            "text": path.read_text(),
        }
        for path in sorted(root.rglob("*"))
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    }


def archive_run(source, full=False):
    source = Path(source)
    if not (source / "manifest.json").is_file():
        raise ValueError(f"Missing run manifest: {source.name}")
    manifest = read_record(source / "manifest.json")
    return {
        "run": source.name,
        "audit": summarize(source),
        "files": _json_files(source, full),
        "runtime_snapshot": _runtime_snapshot(source, manifest, full),
        "runner_snapshot": {
            path.relative_to(source / "executing-runner").as_posix(): {
                "sha256": sha256(path.read_bytes()), "text": path.read_text()}
            for path in sorted((source / "executing-runner").rglob("*.py"))
        } if full else {},
        "limits": _LIMITS,
    }


def archive(args):
    """Write one archive file for the given runs; never overwrites an existing one."""
    records = [archive_run(source, args.full) for source in args.sources]
    write_new(args.output, dump_json({"schema_version": 1, "runs": records}))
    for record in records:
        audit = record["audit"]
        print(
            f"{record['run']}: valid pairs {audit['cases']}/{audit['expected_cases']}; "
            f"subject records {audit['subject_records']}; judge records {audit['judge_records']}; "
            f"comparison coverage {audit['coverage']}"
        )
        print(audit["status_note"])
    return True
