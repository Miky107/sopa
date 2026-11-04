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
        "target": next((data[key] for key in _TARGET_KEYS if data.get(key)), ""),
    }


def _claude_trace(stdout):
    """The result event, loaded plugin names, tool calls, and tool results of a stream-json run."""
    result, plugins, calls, tool_results = None, [], [], []
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        kind = event.get("type")
        blocks = [
            b
            for b in event.get("message", {}).get("content", [])
            if isinstance(b, dict)
        ]
        if kind == "system" and event.get("subtype") == "init":
            plugins = [plugin.get("name") for plugin in event.get("plugins", [])]
        elif kind == "assistant":
            calls += [_tool_call(b) for b in blocks if b.get("type") == "tool_use"]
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
    schema=None,
    budget=1.0,
    timeout=900,
    agent=None,
    effort=None,
):
    """One fresh, restricted, non-persistent session in an empty directory.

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
        "--verbose",
        "--no-session-persistence",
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
    optional = (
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
        process = subprocess.run(
            command,
            input=prompt,
            capture_output=True,
            text=True,
            cwd=workdir,
            timeout=timeout,
        )
    result, plugins, calls, tool_results = _claude_trace(process.stdout)
    if result is None:
        raise RuntimeError(process.stderr.strip()[:500] or "no result event")
    return {
        **result,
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


def _codex_command(binary, model, schema_path=None):
    command = [
        binary,
        "exec",
        "--ignore-user-config",
        "--ignore-rules",
        "--ephemeral",
        "--skip-git-repo-check",
        "--sandbox",
        "read-only",
        "--json",
        "--model",
        model,
        "-c",
        'web_search="disabled"',
        "-c",
        "features.multi_agent=false",
    ]
    if schema_path is not None:
        command += ["--output-schema", str(schema_path)]
    return [*command, "-"]


def codex(prompt, *, model, plugin_dir=None, binary="codex", timeout=300, schema=None):
    """One ephemeral read-only Codex session; a provider error is reported, never retried."""
    with tempfile.TemporaryDirectory(prefix="sopa-codex-") as temporary:
        work, prompt = _codex_workspace(Path(temporary), prompt, plugin_dir)
        schema_path = work / "output-schema.json" if schema is not None else None
        if schema_path is not None:
            schema_path.write_text(json.dumps(schema))
        started = time.time()
        process = subprocess.run(
            _codex_command(binary, model, schema_path),
            input=prompt,
            capture_output=True,
            text=True,
            cwd=work,
            timeout=timeout,
        )
    events = [json.loads(line) for line in process.stdout.splitlines() if line.strip()]
    completed = [
        e["item"] for e in events if e.get("type") == "item.completed" and "item" in e
    ]
    messages = [
        item["text"] for item in completed if item.get("type") == "agent_message"
    ]
    done = any(event.get("type") == "turn.completed" for event in events)
    return {
        "result": messages[-1] if messages else "",
        "is_error": not done,
        "subtype": "success" if done else "incomplete",
        "num_turns": 1,
        "total_cost_usd": None,
        "_returncode": process.returncode,
        "_seconds": round(time.time() - started, 1),
        "_stderr": process.stderr[-_TAIL:],
        "_plugins": [],  # Exec events do not report a plugin-registration inventory.
        "_workspace_skills": skill_names(Path(plugin_dir)) if plugin_dir is not None else [],
        "_tool_calls": [i for i in completed if i.get("type") == "command_execution"],
        "_tool_results": [],
        "events": events,
        "usage": next((e.get("usage") for e in events if e.get("type") == "turn.completed"), None),
        "exposure_method": "workspace skill discovery, not marketplace installation",
    }


@dataclass(frozen=True)
class Client:
    run: Callable  # (prompt, args, runtime_or_None) -> provider result
    isolation: str
    activation: str


def _claude_subject(prompt, args, runtime):
    tools = "Read,Glob,Grep" + (",Skill" if runtime else "")
    return claude(
        prompt,
        model=args.model,
        tools=tools,
        budget=args.budget,
        plugin_dir=runtime,
        effort=args.effort,
    )


def _codex_subject(prompt, args, runtime):
    return codex(prompt, model=args.model, plugin_dir=runtime, binary=args.binary)


CLIENTS = {
    "claude": Client(
        _claude_subject,
        "--restricted file-tool directories; not an OS read sandbox",
        "native session plugin",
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
