#!/usr/bin/env python3
"""Inspect a supplied Claude JSONL trace without printing prompt or document bodies."""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

from lib.common import ROOT, dump_json, sha256, skill_names, split_frontmatter

_LINE_NUMBER = re.compile(r"^[ \t]*\d+(?:\t|→ ?)", re.MULTILINE)
_ARGUMENTS = re.compile(r"\n+ARGUMENTS: ")

_LIMITS = (
    "No prose grading or required-reference verdict. Not observed does not "
    "mean not internally loaded. A body match does not prove compliance or reader benefit."
)


def _object(value, what):
    if not isinstance(value, dict):
        raise ValueError(f"Unsupported {what}")
    return value


def text_content(content):
    """Concatenate the text blocks of a message; anything else is empty."""
    if isinstance(content, str):
        return content
    if not isinstance(content, list):
        return ""

    texts = [
        block.get("text", "")
        for block in content
        if isinstance(block, dict) and block.get("type") == "text"
    ]
    if not all(isinstance(text, str) for text in texts):
        raise ValueError("Text block does not contain a string")
    return "\n".join(texts)


def skill_body(source):
    frontmatter, body = split_frontmatter(source)
    if source.startswith("---\n") and not frontmatter:
        raise ValueError("Skill frontmatter has no closing delimiter")
    return body.strip()


class _Audit:
    """Folds trace events into observed exposure facts for one pinned skill."""

    def __init__(self, snapshot, plugin_root, skill):
        self.skill, self.snapshot = skill, snapshot
        self.path = f"skills/{skill}/SKILL.md"
        self.body = skill_body(snapshot[self.path])
        if not self.body:
            raise ValueError("Skill body is empty")

        self.root = PurePosixPath(plugin_root)
        self.prefix = (
            f"Base directory for this skill: {self.root / 'skills' / skill}\n\n"
        )
        self.calls, self.awaiting = {}, None
        self.facts = {
            "registered_plugin_versions": [],
            "skill_advertised": False,
            "model": None,
            "client": None,
            "direct_command_parsed": False,
            "skill_invocations": [],
            "skill_expansions": [],
            "completed_read_results": [],
        }

    def _expand(self, content, index, call_id):
        if not content.startswith(self.prefix + self.body):
            return False

        suffix = content[len(self.prefix) + len(self.body) :]
        if suffix.strip() and not _ARGUMENTS.match(suffix):
            return False

        self.facts["skill_expansions"].append(
            {
                "event_index": index,
                "tool_use_id": call_id,
                "source_path": self.path,
                "source_body_sha256": sha256(self.body),
                "complete_source_body_matches": True,
            }
        )
        return True

    def _relative(self, path):
        if not isinstance(path, str):
            raise ValueError("Read path is not a string")
        try:
            relative = PurePosixPath(path).relative_to(self.root)
        except ValueError:
            return None
        return None if ".." in relative.parts else str(relative)

    def _read(self, arguments, content, successful):
        relative = self._relative(arguments.get("file_path", ""))
        expected = self.snapshot.get(relative)
        known = expected is not None

        self.facts["completed_read_results"].append(
            {
                "source_path": relative if known else None,
                "successful_result": successful,
                "complete_source_matches": bool(
                    successful
                    and known
                    and _LINE_NUMBER.sub("", content).strip() == expected.strip()
                ),
                "source_sha256": sha256(expected) if known else None,
            }
        )

    def _init(self, event):
        plugins = event.get("plugins", [])
        if not isinstance(plugins, list):
            raise ValueError("Unsupported plugin list")

        self.facts["registered_plugin_versions"] = [
            _object(plugin, "plugin list").get("version")
            for plugin in plugins
            if plugin.get("name") == "sopa"
        ]
        self.facts["skill_advertised"] = f"sopa:{self.skill}" in event.get("skills", [])
        self.facts["model"] = event.get("model")
        self.facts["client"] = event.get("claude_code_version")

    def _user(self, event, content, index):
        if event.get("isReplay"):
            command = (
                f"<command-message>sopa:{self.skill}</command-message>\n"
                f"<command-name>/sopa:{self.skill}</command-name>"
            )
            self.facts["direct_command_parsed"] |= content.startswith(command)
        elif content and self.awaiting:
            self._expand(content, index, self.awaiting)
            self.awaiting = None

    def _tool_result(self, block, index):
        call_id = block.get("tool_use_id")
        call = self.calls.get(call_id, {})
        arguments = _object(call.get("input", {}), "tool input")
        content = text_content(block.get("content"))
        successful = not block.get("is_error", False)

        if call.get("name") == "Skill" and arguments.get("skill") in (
            self.skill,
            f"sopa:{self.skill}",
        ):
            self.facts["skill_invocations"].append(
                {"tool_use_id": call_id, "successful_result": successful}
            )
            if successful and not self._expand(content, index, call_id):
                self.awaiting = call_id
        elif call.get("name") == "Read":
            self._read(arguments, content, successful)

    def consume(self, index, event):
        _object(event, f"event {index}")
        kind = event.get("type")

        if kind == "system" and event.get("subtype") == "init":
            self._init(event)

        content = _object(event.get("message", {}), "message object").get("content", [])
        if kind == "user":
            self._user(event, text_content(content), index)
        elif kind == "assistant":
            self.awaiting = None

        for block in content if isinstance(content, list) else []:
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_use":
                self.calls[block["id"]] = block
            elif block.get("type") == "tool_result":
                self._tool_result(block, index)

    def report(self):
        facts = self.facts
        return {
            "plugin_registered": bool(facts["registered_plugin_versions"]),
            **facts,
            "exposure_status": "complete_body_observed"
            if facts["skill_expansions"]
            else "not_observed",
            "limits": _LIMITS,
        }


def audit(events, snapshot, plugin_root, skill="sopa"):
    """Report observed exposure and completed reads; do not grade prose or readiness."""
    state = _Audit(snapshot, plugin_root, skill)
    for index, event in enumerate(events):
        state.consume(index, event)
    return state.report()


def load_events(path):
    events = []
    with Path(path).open() as stream:
        for number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                event = json.loads(line)
            except ValueError as error:
                raise ValueError(
                    f"Invalid JSON at line {number}; trace content omitted"
                ) from error
            if not isinstance(event, dict):
                raise ValueError(
                    f"Expected an event object at line {number}; content omitted"
                )
            events.append(event)
    return events


def _git(root, *args):
    return subprocess.check_output(
        ["git", "-C", str(root), *args], text=True, stderr=subprocess.PIPE
    )


def load_snapshot(root, source_ref):
    """Markdown files under skills/ at a pinned commit."""
    commit = _git(
        root, "rev-parse", "--verify", "--end-of-options", source_ref + "^{commit}"
    ).strip()
    paths = _git(
        root, "ls-tree", "-r", "--name-only", commit, "--", "skills"
    ).splitlines()
    return commit, {
        path: _git(root, "show", f"{commit}:{path}")
        for path in paths
        if path.endswith(".md")
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "trace", type=Path, help="Explicit JSONL file, kept outside the repository"
    )
    parser.add_argument("--source-ref", required=True, help="Pinned source commit")
    parser.add_argument("--source-root", type=Path, default=ROOT)
    parser.add_argument("--plugin-root", help="POSIX plugin path observed in the trace")
    parser.add_argument("--skill", choices=skill_names(), default="sopa")
    args = parser.parse_args()

    try:
        commit, snapshot = load_snapshot(args.source_root, args.source_ref)
        report = audit(
            load_events(args.trace),
            snapshot,
            args.plugin_root or str(args.source_root.resolve()),
            args.skill,
        )
        sys.stdout.write(dump_json({"source_commit": commit, **report}))
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError):
        print(
            "Trace audit failed; check the file, event schema, and source ref. "
            "Raw content was not printed.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
