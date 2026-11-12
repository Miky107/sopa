#!/usr/bin/env python3
"""Run fixed synthetic revision sequences in actual resumed Codex sessions.

Each case owns one temporary workspace and an exact returned session UUID.
Follow-ups contain new user requests, not replayed copies of prior responses.
No automatic retry, judge, installation, model fallback or hidden delegation.
"""

import argparse
import json
import shutil
import subprocess
import tempfile
import time
from pathlib import Path, PurePosixPath
from uuid import UUID

from lib.common import ROOT, dump_json, sha256, write_new
from lib.evals.cases import count_checks, safe_name, validate_count_checks
from lib.evals.clients import _codex_command, _codex_result, _codex_workspace, _execute
from lib.evals.runtime import runner_digest, runtime_digest, stage_runtime
from lib.exposure import codex_visible_outputs, snapshot, source_coverage


def validate(packet):
    """Accept bounded, explicit test requests; prevent source paths overwriting skills."""
    if not isinstance(packet, dict):
        raise ValueError("Expected a synthetic packet object")
    cases = packet.get("sessions")
    if packet.get("fixture_type") != "synthetic" or not isinstance(cases, list) or not cases:
        raise ValueError("Expected nonempty synthetic sessions")
    keys = []
    for case in cases:
        if not isinstance(case, dict):
            raise ValueError("Expected session objects")
        key = case.get("id")
        if not isinstance(key, str) or not key or safe_name(key) != key:
            raise ValueError("Session IDs must be nonempty safe names")
        keys.append(key)
        if case.get("entry_skill", "sopa") not in ("sopa", "sopa-review"):
            raise ValueError("Unknown entry skill")
        files = case.get("files", {})
        if not isinstance(files, dict):
            raise ValueError("Expected source file mapping")
        for name, text in files.items():
            if not isinstance(name, str):
                raise ValueError("Source paths must be strings")
            path = PurePosixPath(name)
            if (not isinstance(text, str) or path.is_absolute() or ".." in path.parts
                    or len(path.parts) < 2 or path.parts[0] != "sources"
                    or "\\" in name or str(path) != name):
                raise ValueError("Sources must have normalized paths within sources/")
        turns = case.get("turns")
        if not isinstance(turns, list) or not 1 <= len(turns) <= 8:
            raise ValueError("Each session needs 1 to 8 bounded turns")
        for turn in turns:
            if (not isinstance(turn, dict) or not isinstance(turn.get("request"), str)
                    or not turn["request"].strip()):
                raise ValueError("Each turn needs a request")
            validate_count_checks(turn.get("count_checks", []))
    if len(set(keys)) != len(keys):
        raise ValueError("Duplicate session IDs")


def session_id(events):
    """Require one explicit native identity; never continue the user's last session."""
    ids = {event.get("thread_id") for event in events if event.get("type") == "thread.started"}
    if len(ids) != 1:
        raise ValueError("Missing or ambiguous native session identity")
    value = ids.pop()
    if not isinstance(value, str) or str(UUID(value)) != value:
        raise ValueError("Invalid native session UUID")
    return value


def run_case(case, root, runtime, model, binary, timeout):
    root.mkdir()
    expected_id = None
    sources = snapshot(runtime)
    with tempfile.TemporaryDirectory(prefix="sopa-revision-") as directory:
        work, _ = _codex_workspace(Path(directory), "/sopa:sopa\n", runtime)
        for name, text in case.get("files", {}).items():
            path = work / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        original_files = {p.relative_to(work).as_posix(): sha256(p.read_bytes())
                          for p in work.rglob("*") if p.is_file()}
        for index, turn in enumerate(case["turns"], 1):
            prompt = turn["request"]
            if index == 1:
                entry = case.get("entry_skill", "sopa")
                prompt = (f"Use the ${entry} skill in .agents/skills/{entry}/SKILL.md.\n"
                          "This is a synthetic writing task. Work offline using only the supplied "
                          "sources/ files and skill guidance. Do not browse, delegate, contact anyone "
                          "or write files.\n\n" + prompt)
            # Keep every execution boundary on the parent exec command, including resumes.
            command = _codex_command(binary, model, persist_session=True)[:-1]
            command += ["-"] if index == 1 else ["resume", expected_id, "-"]
            started = time.time()
            process, timed_out = _execute(command, prompt, work, timeout)
            result = _codex_result(process, timed_out, time.time() - started, prompt, runtime)
            record = {"index": index, "request": prompt, "command": command, **result}
            try:
                observed = session_id(result["events"])
                if expected_id is not None and expected_id != observed:
                    raise ValueError("Resumed turn changed native session identity")
                expected_id = observed
                record["session_id"] = observed
            except (ValueError, TypeError) as exc:
                record["identity_error"] = str(exc)
            current = {p.relative_to(work).as_posix(): sha256(p.read_bytes())
                       for p in work.rglob("*") if p.is_file()}
            record["workspace_unchanged"] = current == original_files
            record["count_checks"] = count_checks({"case": turn}, result["result"])
            record["source_coverage"] = source_coverage(
                codex_visible_outputs(result["events"]), sources)
            record["passed_execution"] = (not result["is_error"]
                                          and not record.get("identity_error")
                                          and record["workspace_unchanged"])
            write_new(root / f"turn-{index}.json", dump_json(record))
            print(f"{case['id']} turn {index}: "
                  f"{'completed' if record['passed_execution'] else 'FAILED'}", flush=True)
            if not record["passed_execution"]:
                return False
    return True


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--runtime", type=Path, help="Use an already frozen runtime")
    parser.add_argument("--model", required=True)
    parser.add_argument("--binary", default="codex")
    parser.add_argument("--timeout", type=int, default=300)
    args = parser.parse_args(argv)
    packet_text = args.packet.read_bytes().decode("utf-8")
    packet = json.loads(packet_text)
    validate(packet)
    if args.timeout <= 0:
        raise ValueError("Timeout must be positive")
    if args.out.exists():
        raise ValueError("Output exists; choose a new directory to preserve evidence")
    args.out.mkdir(parents=True)
    runtime = args.out / "runtime"
    if args.runtime:
        shutil.copytree(args.runtime, runtime)
    else:
        stage_runtime(runtime)
    manifest = {"schema_version": 1, "model": args.model,
                "client_version": subprocess.check_output([args.binary, "--version"], text=True).strip(),
                "runtime_sha256": runtime_digest(runtime), "runner_sha256": runner_digest(),
                "packet_sha256": sha256(packet_text),
                "session_persistence": True, "delegation": False, "web": False,
                "permissions": "read-only; user config and rules ignored",
                "limits": "Synthetic fixed feedback; real native continuation, not human acceptance. "
                          "Execution completion and count checks are not editorial judgments. "
                          "Synthetic native session logs persist in the client's normal storage."}
    write_new(args.out / "manifest.json", dump_json(manifest))
    write_new(args.out / "packet.json", packet_text)
    shutil.copytree(ROOT / "scripts", args.out / "executing-runner" / "scripts",
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    success = all(run_case(case, args.out / case["id"], runtime, args.model,
                           args.binary, args.timeout) for case in packet["sessions"])
    return 0 if success else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        print(f"ERROR: {exc}")
        raise SystemExit(1)
