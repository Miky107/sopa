#!/usr/bin/env python3
"""Inspect a supplied Claude JSONL trace without printing prompt or document bodies."""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys


def text_content(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        if any(not isinstance(block.get("text", ""), str) for block in content
               if isinstance(block, dict) and block.get("type") == "text"):
            raise ValueError("Text block does not contain a string")
        return "\n".join(block.get("text", "") for block in content
                         if isinstance(block, dict) and block.get("type") == "text")
    return ""


def skill_body(source):
    if source.startswith("---\n"):
        _, separator, source = source.partition("\n---\n")
        if not separator:
            raise ValueError("Skill frontmatter has no closing delimiter")
    return source.strip()


def audit(events, snapshot, plugin_root, skill="sopa"):
    """Report observed exposure and completed reads; do not grade prose or readiness."""
    source_path = f"skills/{skill}/SKILL.md"
    body = skill_body(snapshot[source_path])
    if not body:
        raise ValueError("Skill body is empty")
    directory = str(PurePosixPath(plugin_root) / "skills" / skill)
    prefix = f"Base directory for this skill: {directory}\n\n"
    calls, invocations, expansions, reads = {}, [], [], []
    awaiting = None
    command_parsed = False
    registered, advertised, model, client = False, False, None, None
    versions = []

    def record_expansion(text, index, call_id):
        if not text.startswith(prefix):
            return False
        remainder = text[len(prefix):]
        if not remainder.startswith(body):
            return False
        suffix = remainder[len(body):]
        if suffix.strip() and not re.match(r"\n+ARGUMENTS: ", suffix):
            return False
        expansions.append({"event_index": index, "tool_use_id": call_id,
                           "source_path": source_path,
                           "source_body_sha256": hashlib.sha256(body.encode()).hexdigest(),
                           "complete_source_body_matches": True})
        return True

    for index, event in enumerate(events):
        if not isinstance(event, dict):
            raise ValueError(f"Event {index} is not an object")
        kind = event.get("type")
        if kind == "system" and event.get("subtype") == "init":
            plugins = event.get("plugins", [])
            if not isinstance(plugins, list) or any(not isinstance(p, dict) for p in plugins):
                raise ValueError("Unsupported plugin list")
            versions = [p.get("version") for p in plugins if p.get("name") == "sopa"]
            registered = bool(versions)
            advertised = f"sopa:{skill}" in event.get("skills", [])
            model, client = event.get("model"), event.get("claude_code_version")
        message = event.get("message", {})
        if not isinstance(message, dict):
            raise ValueError("Unsupported message object")
        content = message.get("content", [])
        visible = text_content(content)
        if kind == "user" and event.get("isReplay"):
            command_parsed |= visible.startswith(
                f"<command-message>sopa:{skill}</command-message>\n"
                f"<command-name>/sopa:{skill}</command-name>")
        elif kind == "user" and visible and awaiting:
            record_expansion(visible, index, awaiting)
            awaiting = None
        elif kind == "assistant":
            awaiting = None
        for block in content if isinstance(content, list) else []:
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_use":
                calls[block["id"]] = block
            elif block.get("type") == "tool_result":
                call_id = block.get("tool_use_id")
                call = calls.get(call_id, {})
                value = text_content(block.get("content"))
                successful = not block.get("is_error", False)
                arguments = call.get("input", {})
                if not isinstance(arguments, dict):
                    raise ValueError("Unsupported tool input")
                if call.get("name") == "Skill" and arguments.get("skill") in (
                        skill, f"sopa:{skill}"):
                    invocations.append({"tool_use_id": call_id,
                                        "successful_result": successful})
                    if successful and not record_expansion(value, index, call_id):
                        awaiting = call_id
                elif call.get("name") == "Read":
                    path = arguments.get("file_path", "")
                    if not isinstance(path, str):
                        raise ValueError("Read path is not a string")
                    try:
                        relative = PurePosixPath(path).relative_to(PurePosixPath(plugin_root))
                        relative = str(relative) if ".." not in relative.parts else None
                    except ValueError:
                        relative = None
                    normalized = re.sub(r"^\s*\d+\t", "", value, flags=re.M).strip()
                    expected = snapshot.get(relative)
                    reads.append({"source_path": relative if expected is not None else None,
                                  "successful_result": successful,
                                  "complete_source_matches": successful and expected is not None
                                  and normalized == expected.strip(),
                                  "source_sha256": hashlib.sha256(expected.encode()).hexdigest()
                                  if expected is not None else None})
    return {"plugin_registered": registered, "registered_plugin_versions": versions,
            "skill_advertised": advertised,
            "model": model, "client": client, "direct_command_parsed": command_parsed,
            "skill_invocations": invocations, "skill_expansions": expansions,
            "exposure_status": "complete_body_observed" if expansions else "not_observed",
            "completed_read_results": reads,
            "limits": "No prose grading or required-reference verdict. Not observed does not "
            "mean not internally loaded. A body match does not prove compliance or reader benefit."}


def load_events(path):
    events = []
    for number, line in enumerate(path.read_text().splitlines(), 1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except ValueError as error:
            raise ValueError(f"Invalid JSON at line {number}; trace content omitted") from error
        if not isinstance(event, dict):
            raise ValueError(f"Expected an event object at line {number}; content omitted")
        events.append(event)
    return events


def load_snapshot(root, source_ref):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args],
                                       text=True, stderr=subprocess.PIPE)
    commit = git("rev-parse", "--verify", "--end-of-options", source_ref + "^{commit}").strip()
    paths = git("ls-tree", "-r", "--name-only", commit, "--", "skills").splitlines()
    snapshot = {path: git("show", f"{commit}:{path}") for path in paths
                if re.fullmatch(r"skills/(sopa|sopa-review)/(SKILL\.md|references/[a-z0-9-]+\.md)", path)}
    return commit, snapshot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path, help="Explicit JSONL file, kept outside the repository")
    parser.add_argument("--source-ref", required=True, help="Pinned source commit")
    parser.add_argument("--source-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--plugin-root", help="POSIX plugin path observed in the trace")
    parser.add_argument("--skill", choices=("sopa", "sopa-review"), default="sopa")
    args = parser.parse_args()
    try:
        commit, snapshot = load_snapshot(args.source_root, args.source_ref)
        report = audit(load_events(args.trace), snapshot,
                       args.plugin_root or str(args.source_root.resolve()), args.skill)
        print(json.dumps({"source_commit": commit, **report}, indent=2))
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError):
        print("Trace audit failed; check the file, event schema, and source ref. "
              "Raw content was not printed.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
