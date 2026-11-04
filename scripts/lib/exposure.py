"""Observed source coverage and delegation, distinct from command success."""

import json
import re
from pathlib import Path

from lib.common import sha256

TRUNCATION = re.compile(r"truncated output|output.*truncated|\d+ (?:tokens|characters|chars) (?:truncated|omitted)", re.I)
LINE_NUMBER = re.compile(r"^[ \t]*\d+(?:\t|→ ?)", re.M)


def text_blocks(value):
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return "\n".join(text_blocks(v) for v in value)
    if isinstance(value, dict):
        if value.get("type") in ("text", "input_text", "output_text"):
            return value.get("text", "")
        return text_blocks(value.get("content", ""))
    return ""


def snapshot(root):
    root = Path(root)
    return {p.relative_to(root).as_posix(): p.read_text(encoding="utf-8")
            for p in sorted((Path(root) / "skills").rglob("*.md"))}


def _payloads(text):
    """Find whole JSON records, never repair a truncated record into a receipt."""
    for candidate in (text, *text.splitlines()):
        try:
            value = json.loads(candidate)
        except (TypeError, ValueError):
            continue
        if isinstance(value, dict) and "reference" in value:
            yield value


def returned_text(text):
    """Decode complete JSON tool wrappers, never reconstruct omitted output."""
    yield text
    try:
        value = json.loads(text)
    except ValueError:
        return
    if isinstance(value, dict):
        nested = value.get("output")
        if isinstance(nested, str):
            yield from returned_text(nested)
        content = value.get("content")
        if isinstance(content, list):
            for block in content:
                if isinstance(block, dict) and block.get("type") == "text":
                    yield from returned_text(block.get("text", ""))


def _covered(ranges, length):
    end = 0
    for start, stop in sorted(ranges):
        if start > end:
            return False
        end = max(end, stop)
    return end >= length


def source_coverage(outputs, sources):
    """Match actual returned text/chunks to pinned files; a read request is not exposure."""
    ranges = {path: [] for path in sources}
    observations = []
    for index, output in enumerate(outputs):
        text = text_blocks(output)
        observations.append({"index": index, "truncated": bool(TRUNCATION.search(text))
                             or (isinstance(output, dict) and output.get("truncated") is True),
                             "output_sha256": sha256(text)})
        decoded = list(returned_text(text))
        for visible in decoded:
            # Numbered tool displays are one representation, not a reason to
            # discard literal numbered/tabbed lines in an exact source return.
            unnumbered = LINE_NUMBER.sub("", visible)
            for path, expected in sources.items():
                if expected.strip() and any(expected.strip() in candidate
                                            for candidate in (visible, unnumbered)):
                    ranges[path].append((0, len(expected)))
        for receipt in (r for visible in decoded for r in _payloads(visible)):
            for path, expected in sources.items():
                name = receipt.get("reference")
                if not isinstance(name, str) or not path.endswith("/references/" + name):
                    continue
                start, end = receipt.get("offset"), receipt.get("end")
                part = receipt.get("text")
                if (type(start) is int and type(end) is int and 0 <= start <= end <= len(expected)
                        and receipt.get("length") == len(expected)
                        and receipt.get("source_sha256") == sha256(expected)
                        and isinstance(part, str) and part == expected[start:end]
                        and receipt.get("chunk_sha256") == sha256(part)):
                    ranges[path].append((start, end))
    return {"sources": [{"path": path, "source_sha256": sha256(sources[path]),
                         "coverage": "full" if _covered(spans, len(sources[path])) and spans
                         else "partial" if spans else "not_observed",
                         "observed_ranges": sorted(set(spans))}
                        for path, spans in ranges.items()],
            "outputs": observations,
            "limits": "Returned source text only; not comprehension, compliance or causal benefit."}


def reviewer_source_coverage(calls, results, sources):
    """Attribute returned text to observed Claude reviewer parent-call IDs."""
    parents = {call.get("id"): call for call in calls
               if call.get("name") in ("Agent", "Task") and call.get("id")}
    children = {call.get("id"): call.get("parent_tool_use_id") for call in calls
                if call.get("id") and call.get("parent_tool_use_id") in parents}
    outputs = {identifier: [] for identifier in parents}
    for result in results:
        parent = children.get(result.get("tool_use_id"))
        if parent is not None and not result.get("is_error"):
            outputs[parent].append(result.get("content", ""))
    return {"reviewers": [
        {"parent_tool_use_id": identifier,
         "role": call.get("input", {}).get("subagent_type"),
         "source_coverage": source_coverage(outputs[identifier], sources)}
        for identifier, call in parents.items()],
        "limits": "Claude Agent/Task parent links and successful child tool returns only. Excludes parent reads, inline handoffs, inherited context and Codex child sessions. Coverage may span follow-ups; it proves neither final-revision review nor comprehension."}


def delegation(calls, results, events=()):
    """Observe requested/completed calls; never infer a reviewer from a role file."""
    by_id = {r.get("tool_use_id"): r for r in results if isinstance(r, dict)}
    tasks, starts = {}, {}
    for event in events:
        if event.get("type") != "system" or not event.get("tool_use_id"):
            continue
        subtype = event.get("subtype")
        if subtype == "task_started":
            starts[event["tool_use_id"]] = event
            tasks.setdefault(event["tool_use_id"], {"status": "started", "result_observed": False})
        elif subtype == "task_notification":
            status = event.get("status")
            if status in ("completed", "failed", "stopped"):
                tasks[event["tool_use_id"]] = {
                    "status": status,
                    "result_observed": isinstance(event.get("summary"), str)
                    and bool(event["summary"].strip()),
                }
    observations = []
    for call in calls:
        if not isinstance(call, dict) or call.get("name") not in (
                "Agent", "Task", "spawn_agent", "SendMessage"):
            continue
        start = starts.get(call.get("id"), {})
        followup = call["name"] == "SendMessage"
        # A message receipt alone is not an observed subagent continuation.
        if followup and not start.get("task_id"):
            continue
        result = by_id.get(call.get("id"))
        observations.append({"id": call.get("id"), "tool": call["name"],
                             "phase": "followup" if followup else
                             "launch" if call["name"] == "spawn_agent" else "review_call",
                             "role": call.get("input", {}).get("subagent_type")
                             or start.get("subagent_type"),
                             **({"agent_id": start["task_id"]} if start.get("task_id") else {}),
                             "status": "unknown" if result is None else
                             "failed" if result.get("is_error") else "returned",
                             "independence": "unverified",
                             **tasks.get(call.get("id"), {})})
    latest = {}
    for event in events:
        item = event.get("item", event.get("params", {}).get("item", {}))
        if not isinstance(item, dict):
            continue
        kind = item.get("type", "")
        if kind in ("collab_tool_call", "collabToolCall") and item.get("tool") == "spawn_agent":
            latest[item.get("id")] = {"id": item.get("id"), "tool": item["tool"],
                                 "status": item.get("status", "unknown"),
                                 "receiver_thread_ids": item.get("receiver_thread_ids", item.get("receiverThreadIds", [])),
                                 "independence": "unverified"}
    return observations + list(latest.values())


def agent_activity(events):
    """Observed desktop/app-server child lifecycle, separate from review verdicts.

    Accept exported item objects as well as item notification wrappers. Do not
    search arbitrary message bodies for activity or treat reuse as fresh context.
    """
    observations, seen = [], set()
    for event in events:
        item = event.get("item", event.get("params", {}).get("item", event))
        if not isinstance(item, dict) or item.get("type") != "subAgentActivity":
            continue
        child, kind = item.get("agentThreadId"), item.get("kind")
        if not isinstance(child, str) or kind not in ("started", "interacted", "completed"):
            continue
        identity = (item.get("id"), child, kind)
        if identity[0] is not None and identity in seen:
            continue
        seen.add(identity)
        observations.append({"id": item.get("id"), "agent_thread_id": child,
                             "agent_path": item.get("agentPath"), "activity": kind,
                             "context_freshness": "unverified",
                             "review_verdict": "not_inferred"})
    return observations


def codex_calls(events):
    """Raw response call/result pairs, where the host exposes them."""
    calls, results = [], []
    for event in events:
        if event.get("type") != "response_item":
            continue
        item = event.get("payload", {})
        if item.get("type") == "function_call":
            try:
                args = json.loads(item.get("arguments", "{}"))
            except ValueError:
                args = {}
            calls.append({"id": item.get("call_id"), "name": item.get("name", "").split(".")[-1],
                          "input": args if isinstance(args, dict) else {}})
        elif item.get("type") == "function_call_output":
            output = item.get("output", "")
            try:
                value = json.loads(output) if isinstance(output, str) else output
            except ValueError:
                value = {}
            results.append({"tool_use_id": item.get("call_id"), "content": output,
                            "is_error": bool(isinstance(value, dict) and value.get("error"))})
    return calls, results


def codex_visible_outputs(events):
    """Exec/app-server outputs, desktop tool results and exported command items.

    Pass read_thread turn items explicitly; do not recursively search messages.
    Export truncation describes the inspected snapshot, not the original read.
    """
    outputs = []
    for event in events:
        payload = event.get("payload", event)
        if event.get("type") == "response_item" and payload.get("type") in (
                "custom_tool_call_output", "function_call_output"):
            outputs.append(payload.get("output", ""))
        item = event.get("item", event.get("params", {}).get("item", {}))
        if isinstance(item, dict) and item.get("type") in ("command_execution", "commandExecution"):
            if event.get("type") == "item.completed" or event.get("method") == "item/completed":
                outputs.append(item.get("aggregated_output", item.get("aggregatedOutput", "")))
        if (event.get("type") == "commandExecution" and event.get("status") == "completed"
                and type(event.get("exitCode")) is int and event["exitCode"] == 0):
            output = event.get("output")
            if isinstance(output, dict) and isinstance(output.get("text"), str):
                outputs.append({"type": "text", "text": output["text"],
                                "truncated": output.get("truncated") is True})
    return outputs
