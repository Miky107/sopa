"""Provider adapters. Each client runs one fresh session; CLIENTS dispatches by name."""

import json
import shutil
import subprocess
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from lib.common import skill_names
from lib.evals.records import digest_json

_TARGET_KEYS = ("file_path", "pattern", "skill", "command")
_EXPOSURE_TOOLS = frozenset({"Read", "Grep", "Glob"})
_TAIL = 2000


def _tool_call(block):
    data = block.get("input", {})
    return {
        "id": block.get("id"),
        "name": block.get("name"),
        "input": data,
        "target": next((data[key] for key in _TARGET_KEYS if data.get(key)), ""),
    }


def _events(stdout):
    events, errors = [], []
    for number, line in enumerate(stdout.splitlines(), 1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
            if not isinstance(event, dict):
                raise ValueError("event is not an object")
            events.append(event)
        except ValueError as exc:
            errors.append({"line": number, "error": str(exc)})
    return events, errors


def _execute(command, prompt, workdir, timeout):
    """Keep partial traces on timeout; do not retry or substitute a provider."""
    try:
        process = subprocess.run(command, input=prompt, capture_output=True,
                                 text=True, cwd=workdir, timeout=timeout)
        return process, False
    except subprocess.TimeoutExpired as exc:
        def decoded(value):
            return value.decode("utf-8", errors="replace") if isinstance(value, bytes) else value or ""
        return subprocess.CompletedProcess(command, 124, decoded(exc.stdout), decoded(exc.stderr)), True


def _claude_trace(events):
    """The result event, loaded plugin names, tool calls, and tool results of a stream-json run."""
    result, plugins, calls, tool_results = None, [], [], []
    for event in events:
        kind = event.get("type")
        message = event.get("message")
        content = message.get("content", []) if isinstance(message, dict) else []
        blocks = [
            b
            for b in (content if isinstance(content, list) else [])
            if isinstance(b, dict)
        ]
        if kind == "system" and event.get("subtype") == "init":
            plugins = [plugin.get("name") for plugin in event.get("plugins", [])]
        elif kind == "assistant":
            calls += [{**_tool_call(b), "parent_tool_use_id": event.get("parent_tool_use_id")}
                      for b in blocks if b.get("type") == "tool_use"]
        elif kind == "user":
            tool_results += [b for b in blocks if b.get("type") == "tool_result"]
        elif kind == "result":
            result = event
    return result, plugins, calls, tool_results


def claude(
    prompt,
    *,
    model,
    plugin_dir=None,
    tools="",
    allowed_tools=None,
    schema=None,
    budget=1.0,
    timeout=900,
    agent=None,
    effort=None,
    persist_session=False,
):
    """One fresh, restricted session in an empty directory; persistence is opt-in.

    Returns the result event plus the plugins that loaded and every tool call, so a run can
    show whether Sopa was active and which references it read.
    """
    command = [
        "claude",
        "-p",
        "--model",
        model,
        "--output-format",
        "stream-json",
        "--input-format",
        "stream-json",
        "--replay-user-messages",
        "--verbose",
        "--restricted",
        "--strict-mcp-config",
        "--mcp-config",
        '{"mcpServers":{}}',
        "--setting-sources",
        "",
        "--max-budget-usd",
        str(budget),
        "--tools",
        tools,
    ]
    if not persist_session:
        command.append("--no-session-persistence")
    optional = (
        ("--allowedTools", allowed_tools),
        ("--effort", effort),
        ("--plugin-dir", plugin_dir),
        ("--add-dir", plugin_dir),
        ("--json-schema", schema and json.dumps(schema)),
        ("--agent", agent),
    )
    command += [
        part for flag, value in optional if value for part in (flag, str(value))
    ]
    with tempfile.TemporaryDirectory(prefix="sopa-eval-") as workdir:
        started = time.time()
        stdin = json.dumps({"type": "user", "message": {"role": "user", "content": prompt}}) + "\n"
        process, timed_out = _execute(command, stdin, workdir, timeout)
    events, errors = _events(process.stdout)
    result, plugins, calls, tool_results = _claude_trace(events)
    result = result or {"result": "", "subtype": "incomplete", "is_error": True}
    failed = (timed_out or process.returncode != 0 or bool(errors)
              or result.get("is_error", False) or any(e.get("type") == "error" for e in events))
    return {
        **result,
        "is_error": failed,
        "subtype": "incomplete" if failed else result.get("subtype"),
        "events": events,
        "raw_stdout": process.stdout,
        "protocol_errors": errors,
        "timed_out": timed_out,
        "_seconds": round(time.time() - started, 1),
        "_plugins": plugins,
        "_tool_calls": calls,
        "_tool_results": tool_results,
        "_returncode": process.returncode,
        "_stderr": process.stderr[-_TAIL:],
    }


def _codex_workspace(root, prompt, plugin_dir):
    """Disposable workspace skills; leave the user's home, authentication and settings intact."""
    work = root / "work"
    work.mkdir()
    if plugin_dir is not None:
        skills = work / ".agents" / "skills"
        skills.mkdir(parents=True)
        for name in skill_names(Path(plugin_dir)):
            shutil.copytree(Path(plugin_dir) / "skills" / name, skills / name)
        first, rest = prompt.split("\n", 1)
        entry = first.removeprefix("/sopa:")
        prompt = f"Use the ${entry} skill in .agents/skills/{entry}/SKILL.md.\n{rest}"
    return work, prompt


def _codex_command(binary, model, schema_path=None, allow_subagents=False, persist_session=False):
    command = [
        binary,
        "exec",
        "--ignore-user-config",
        "--ignore-rules",
        "--skip-git-repo-check",
        "--sandbox",
        "read-only",
        "--json",
        "--model",
        model,
        "-c",
        'web_search="disabled"',
        "-c",
        f"agents.enabled={str(allow_subagents).lower()}",
    ]
    if not persist_session:
        command.append("--ephemeral")
    if schema_path is not None:
        command += ["--output-schema", str(schema_path)]
    return [*command, "-"]


def codex(prompt, *, model, plugin_dir=None, binary="codex", timeout=300, schema=None,
          allow_subagents=False, persist_session=False):
    """One read-only Codex session, ephemeral by default; a provider error is reported, never retried."""
    with tempfile.TemporaryDirectory(prefix="sopa-codex-") as temporary:
        work, prompt = _codex_workspace(Path(temporary), prompt, plugin_dir)
        schema_path = work / "output-schema.json" if schema is not None else None
        if schema_path is not None:
            schema_path.write_text(json.dumps(schema))
        started = time.time()
        process, timed_out = _execute(_codex_command(binary, model, schema_path, allow_subagents, persist_session),
                                      prompt, work, timeout)
    return _codex_result(process, timed_out, time.time() - started, prompt, plugin_dir)


def _codex_result(process, timed_out, seconds, prompt, plugin_dir):
    """Parse a native turn without inferring success from prose or losing partial traces."""
    events, errors = _events(process.stdout)
    completed = [
        e["item"] for e in events if e.get("type") == "item.completed" and "item" in e
    ]
    messages = [
        item["text"] for item in completed if item.get("type") == "agent_message"
    ]
    done = (any(event.get("type") == "turn.completed" for event in events)
            and not any(event.get("type") in ("error", "turn.failed") for event in events)
            and process.returncode == 0 and not errors and not timed_out)
    return {
        "result": messages[-1] if messages else "",
        "is_error": not done,
        "subtype": "success" if done else "incomplete",
        "num_turns": 1,
        "total_cost_usd": None,
        "_returncode": process.returncode,
        "_seconds": round(seconds, 1),
        "_stderr": process.stderr[-_TAIL:],
        "_plugins": [],  # Exec events do not report a plugin-registration inventory.
        "_workspace_skills": skill_names(Path(plugin_dir)) if plugin_dir is not None else [],
        "_tool_calls": [i for i in completed if i.get("type") == "command_execution"],
        "_tool_results": [],
        "events": events,
        "raw_stdout": process.stdout,
        "protocol_errors": errors,
        "timed_out": timed_out,
        "usage": next((e.get("usage") for e in events if e.get("type") == "turn.completed"), None),
        "wire_prompt": prompt,
        "exposure_method": "workspace skill discovery, not marketplace installation",
    }


@dataclass(frozen=True)
class Client:
    run: Callable  # (prompt, args, runtime_or_None) -> provider result
    isolation: str
    activation: str


def _claude_subject(prompt, args, runtime):
    tools = "Read,Glob,Grep" + (",Skill" if runtime else "")
    execution = getattr(args, "allow_execution", False)
    if execution:
        tools += ",Bash"
    if getattr(args, "allow_subagents", False):
        tools += ",Agent,SendMessage"
    wire_prompt = prompt
    if runtime:
        first, task = prompt.split("\n", 1)
        # Passing a model-rewritten task through Skill.args can replace the
        # requested review object with a quoted claim or omit constraints.
        wire_prompt = (f"Invoke the Skill tool with skill={json.dumps(first[1:])} and omit args. "
                       "Apply the loaded skill to the complete user request below; "
                       "do not replace it with a summary.\n" + task)
    result = claude(
        wire_prompt,
        model=args.model,
        tools=tools,
        budget=args.budget,
        plugin_dir=runtime,
        effort=args.effort,
        persist_session=getattr(args, "persist_claude_session", False),
        **({"allowed_tools": "Bash"} if execution else {}),
    )
    return {**result, "wire_prompt": wire_prompt}


def _codex_subject(prompt, args, runtime):
    return codex(prompt, model=args.model, plugin_dir=runtime, binary=args.binary,
                 allow_subagents=getattr(args, "allow_subagents", False),
                 persist_session=getattr(args, "persist_codex_session", False))


CLIENTS = {
    "claude": Client(
        _claude_subject,
        "--restricted file-tool directories; not an OS read sandbox",
        "native session plugin with explicit Skill-tool invocation request",
    ),
    "codex": Client(
        _codex_subject,
        "ephemeral read-only workspace; user config ignored; inherited host skills unverified",
        "workspace native skills, not plugin install",
    ),
}


def reference_exposure(record):
    """File-reading tool calls with a status correlated from their matching tool results."""
    results = {
        r.get("tool_use_id"): r
        for r in record.get("tool_results", [])
        if isinstance(r, dict)
    }
    exposure = []
    for call in record.get("tool_calls", []):
        if not isinstance(call, dict):
            exposure.append({"call": call, "status": "unknown"})
        elif call.get("name") in _EXPOSURE_TOOLS:
            result = results.get(call.get("id"))
            status = (
                "unknown"
                if result is None
                else "failed"
                if result.get("is_error")
                else "completed"
            )
            exposure.append(
                {
                    **call,
                    "status": status,
                    "result_sha256": None if result is None else digest_json(result),
                }
            )
    return exposure
