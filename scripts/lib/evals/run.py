"""Run the subject sessions and the A/B judge sessions; both share one job runner."""

import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from lib.evals.cases import FIXTURES, count_checks, handoff_checks, entry_skill, load_cases, select, subject_prompt
from lib.evals.clients import CLIENTS, claude, codex, reference_exposure
from lib.evals.judge import JUDGE_PREAMBLE, JUDGE_SCHEMA, judge_error, judge_prompt
from lib.evals.records import (
    CONDITIONS,
    ORDERS,
    comparison_digest,
    digest_json,
    load_records,
    parse_json,
    read_record,
    record_name,
    response_matches,
    save_record,
    subject_error,
    valid_subject_pair,
)
from lib.evals.runtime import reuse_baseline, snapshot_cases, snapshot_run, stage_runtime
from lib.exposure import agent_activity, codex_visible_outputs, delegation, snapshot, source_coverage, reviewer_source_coverage
from audit_claude_trace import audit as audit_claude


def _run_jobs(jobs, workers, error_of):
    """Run (record, target, tag, execute) jobs in parallel; the first failure stops the rest.

    ``execute()`` returns the fields to merge into the record. An exception becomes its error.
    """
    stopped = threading.Event()

    def one(job):
        record, target, tag, execute = job
        if stopped.is_set():
            return False
        try:
            record.update(execute())
        except Exception as exc:
            record["error"] = str(exc)
        save_record(target, record)
        error = error_of(record)
        print(f"FAILED {tag}: {error}" if error else f"done {tag}", file=sys.stderr)
        if error:
            stopped.set()
        return not error

    with ThreadPoolExecutor(workers) as pool:
        return all(list(pool.map(one, jobs)))


def _target(out, section, category, key):
    return Path(out) / section / category / record_name(key)


def _subject_fields(result, item, condition, runtime=None):
    fields = {
        "response": result.get("result", ""),
        "cost_usd": result.get("total_cost_usd"),
        "incurred_cost_usd": result.get("total_cost_usd"),
        "seconds": result["_seconds"],
        "turns": result.get("num_turns"),
        "is_error": result.get("is_error"),
        "plugins": result["_plugins"],
        "tool_calls": result["_tool_calls"],
        "tool_results": result["_tool_results"],
        "returncode": result["_returncode"],
        "stderr": result["_stderr"],
        "subtype": result.get("subtype"),
        "model_usage": result.get("modelUsage"),
        **{k: result[k] for k in ("events", "exposure_method", "usage", "raw_stdout",
                                  "protocol_errors", "timed_out", "wire_prompt") if k in result},
    }
    workspace_skills = result.get("_workspace_skills")
    if workspace_skills is not None:
        fields["workspace_skills_supplied"] = workspace_skills
        fields["plugin_inventory_observed"] = False
        if (condition == "sopa" and entry_skill(item) not in workspace_skills) or (
            condition == "baseline" and workspace_skills
        ):
            fields["error"] = "wrong supplied workspace skill set"
    elif (condition == "sopa") != ("sopa" in result["_plugins"]):
        fields["error"] = f"wrong plugin set {result['_plugins']}"
    try:
        fields["handoff_checks"] = handoff_checks(item, fields["tool_calls"])
        fields["exposure"] = reference_exposure(fields)
        fields["reviewer_invocations"] = delegation(fields["tool_calls"], fields["tool_results"],
                                                     fields.get("events", []))
        fields["agent_activity"] = agent_activity(fields.get("events", []))
        if runtime is not None and condition == "sopa":
            outputs = ([r.get("content", "") for r in fields["tool_results"] if not r.get("is_error")]
                       + codex_visible_outputs(fields.get("events", [])))
            sources = snapshot(runtime)
            fields["source_coverage"] = source_coverage(outputs, sources)
            reviewer_sources = {**sources, **{
                "case/" + check["field"]: item["case"][check["field"]]
                for check in item["case"].get("handoff_checks", [])}}
            fields["reviewer_source_coverage"] = reviewer_source_coverage(
                fields["tool_calls"], fields["tool_results"], reviewer_sources)
            if workspace_skills is None:
                fields["skill_exposure"] = audit_claude(fields.get("events", []), sources,
                                                        str(Path(runtime).resolve()), entry_skill(item))
    except (ValueError, TypeError, KeyError, AttributeError, OSError) as exc:
        fields["observation_error"] = {"type": type(exc).__name__,
                                       "status": "unverified",
                                       "detail": "Trace audit failed; raw provider evidence retained."}
    if isinstance(fields["response"], str):
        try:
            fields["count_checks"] = count_checks(item, fields["response"])
        except (ValueError, TypeError, KeyError, AttributeError) as exc:
            fields["count_checks"] = []
            fields["count_error"] = {"type": type(exc).__name__, "status": "unverified"}
            fields["error"] = "Length observation failed; raw provider evidence retained."
    return fields


def _subject_jobs(out, items, args, manifest, runtime):
    jobs = []
    for item in items:
        for condition in args.conditions:
            target = _target(out, "responses", condition, item["key"])
            if not args.force and response_matches(
                read_record(target), item, condition, manifest
            ):
                continue
            if condition == "baseline" and args.baseline_from:
                save_record(target, reuse_baseline(args.baseline_from, item, manifest))
                continue
            record = {
                "key": item["key"],
                "condition": condition,
                "prompt": manifest["subject_prompts"][item["key"]][condition],
                "model": args.model,
                "client": args.client,
                "budget_usd": args.budget,
                "case_sha256": digest_json(item),
                "runtime_sha256": manifest["runtime_sha256"],
                "runner_sha256": manifest.get("runner_sha256"),
                "is_error": True,
                "delegation_enabled": getattr(args, "allow_subagents", False),
                **({"execution_enabled": True} if getattr(args, "allow_execution", False) else {}),
                **({"codex_session_persistence": True} if getattr(args, "persist_codex_session", False) else {}),
                **({"claude_session_persistence": True} if getattr(args, "persist_claude_session", False) else {}),
                **({"effort": args.effort} if args.effort else {}),
            }
            run = CLIENTS[args.client].run
            jobs.append(
                (
                    record,
                    target,
                    f"{condition} {item['key']}",
                    lambda r=record, c=condition, i=item: _subject_fields(
                        run(r["prompt"], args, runtime if c == "sopa" else None), i, c, runtime
                    ),
                )
            )
    return jobs


def run_subjects(args):
    if getattr(args, "allow_execution", False) and args.client != "claude":
        raise ValueError("--allow-execution requires --client claude")
    if getattr(args, "persist_codex_session", False) and args.client != "codex":
        raise ValueError("--persist-codex-session requires --client codex")
    if getattr(args, "persist_claude_session", False) and args.client != "claude":
        raise ValueError("--persist-claude-session requires --client claude")
    if args.client == "codex" and args.effort:
        raise ValueError("The effort override is currently supported only for Claude; no Codex override was applied")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    items = select(load_cases(FIXTURES), args.cases)
    with tempfile.TemporaryDirectory(prefix="sopa-plugin-") as temporary:
        manifest = snapshot_run(
            out, items, args, stage_runtime(Path(temporary) / "sopa", args.ref)
        )
    jobs = _subject_jobs(out, items, args, manifest, out.resolve() / "runtime")
    return _run_jobs(jobs, args.jobs, subject_error)


def _judge_fields(result):
    fields = {
        "cost_usd": result.get("total_cost_usd"),
        "is_error": result.get("is_error"),
        "subtype": result.get("subtype"),
        "returncode": result["_returncode"],
        "response": result.get("result", ""),
        "stderr": result["_stderr"],
        **({"events": result["events"]} if "events" in result else {}),
        **({"usage": result["usage"]} if "usage" in result else {}),
        **{k: result[k] for k in ("raw_stdout", "protocol_errors", "timed_out") if k in result},
        **(
            {}
            if result.get("subtype") == "success"
            else {"error": "incomplete judge result"}
        ),
    }
    try:
        verdict = result.get("structured_output")
        fields["verdict"] = parse_json(result.get("result", "")) if verdict is None else verdict
    except (TypeError, ValueError) as exc:
        fields.update(verdict=None, error=f"invalid judge JSON: {exc}")
    return fields


def _judge_call(prompt, args):
    if getattr(args, "judge_client", "claude") == "codex":
        return codex(prompt, model=args.model, schema=JUDGE_SCHEMA, binary=args.binary)
    return claude(prompt, model=args.model, schema=JUDGE_SCHEMA, budget=args.budget)


def _judge_jobs(out, items, args, manifest, config_digest):
    jobs, skipped = [], 0
    for item in items:
        subjects = load_records(out, "responses", CONDITIONS, record_name(item["key"]))
        if not valid_subject_pair(subjects, item, manifest):
            skipped += 1
            continue
        digest = comparison_digest(item, subjects["sopa"], subjects["baseline"])
        for order in ORDERS:
            target = _target(out, "verdicts", order, item["key"])
            saved = read_record(target)
            if (
                not args.force
                and not judge_error(saved)
                and saved.get("input_sha256") == digest
                and saved.get("config_sha256") == config_digest
            ):
                continue
            first, second = (
                subjects[c]
                for c in (CONDITIONS if order == "sopa_first" else reversed(CONDITIONS))
            )
            record = {
                "key": item["key"],
                "order": order,
                "input_sha256": digest,
                "prompt": judge_prompt(item, first["response"], second["response"]),
                "config_sha256": config_digest,
                "model": args.model,
            }
            jobs.append(
                (
                    record,
                    target,
                    f"judge {order} {item['key']}",
                    lambda r=record: _judge_fields(
                        _judge_call(r["prompt"], args)
                    ),
                )
            )
    return jobs, skipped


def run_judges(args):
    out = Path(args.out)
    manifest = read_record(out / "manifest.json")
    items = select(snapshot_cases(out), args.cases)
    configuration = {
        "model": args.model,
        "client": getattr(args, "judge_client", "claude"),
        "budget_usd": args.budget,
        "budget_enforced": getattr(args, "judge_client", "claude") == "claude",
        "preamble": JUDGE_PREAMBLE,
        "schema": JUDGE_SCHEMA,
        "prompt_version": 2,
    }
    path = out / "judge-config.json"
    if not path.exists():
        save_record(path, configuration)
    elif read_record(path) != configuration:
        raise ValueError("Judge configuration changed; use a new run directory")
    jobs, skipped = _judge_jobs(out, items, args, manifest, digest_json(configuration))
    return _run_jobs(jobs, args.jobs, judge_error) and not skipped
