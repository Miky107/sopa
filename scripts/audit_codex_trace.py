#!/usr/bin/env python3
"""Audit an explicitly supplied Codex trace against pinned skills, without printing prose."""

import argparse
import subprocess
import sys
from pathlib import Path

from audit_claude_trace import load_events, load_snapshot
from lib.common import ROOT, dump_json
from lib.exposure import agent_activity, codex_calls, codex_visible_outputs, delegation, source_coverage


def audit(events, sources):
    calls, results = codex_calls(events)
    return {"source_coverage": source_coverage(codex_visible_outputs(events), sources),
            "reviewer_invocations": delegation(calls, results, events),
            "agent_activity": agent_activity(events),
            "limits": "Missing events do not establish absence of internal activity. Some exec "
                      "versions omit spawn events; wait or final prose is not proof of a review. "
                      "No prose bodies, reader-benefit judgment or privacy certification."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("--source-ref", required=True)
    parser.add_argument("--source-root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        commit, sources = load_snapshot(args.source_root, args.source_ref)
        report = audit(load_events(args.trace), sources)
        sys.stdout.write(dump_json({"source_commit": commit, **report}))
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError):
        print("Trace audit failed; check the event schema, file and source ref. Raw content omitted.",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
