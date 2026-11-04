#!/usr/bin/env python3
"""Re-runnable comparison of Sopa against the same model without Sopa.

Each synthetic case from ``evals/fixtures/*.json`` is sent to a fresh, restricted model session
twice: with the local plugin and a Sopa entry command, and without it. A separate judge session
then compares the two anonymised responses in both presentation orders. A side wins a case only
when both orders agree; disagreement is separate from a tie. The judge is a model: its verdicts
are diagnostic, not human assessment. Outputs go to ``--out`` (default: outside this repository);
nothing edits the source tree. Client read restrictions are documented in evals/README.md.

Implementation lives in ``scripts/lib/evals/`` (cases, records, judge, clients, runtime, run,
report, archive).

    python3 scripts/run_evals.py list
    python3 scripts/run_evals.py run    --out /tmp/sopa-evals/r1 --jobs 4
    python3 scripts/run_evals.py judge  --out /tmp/sopa-evals/r1 --jobs 4
    python3 scripts/run_evals.py report --out /tmp/sopa-evals/r1
    python3 scripts/run_evals.py check-counts --out /tmp/sopa-evals/r1 --conditions sopa
    python3 scripts/run_evals.py archive --full --output /tmp/sopa-evals/archive.json RUN...
"""

import argparse
import sys
import subprocess
import tempfile
from pathlib import Path

from lib.evals.archive import archive
from lib.evals.cases import FIXTURES, entry_skill, load_cases
from lib.evals.clients import CLIENTS
from lib.evals.count_gate import count_gate
from lib.evals.records import CONDITIONS
from lib.evals.report import report
from lib.evals.run import run_judges, run_subjects

_EFFORTS = ("low", "medium", "high", "xhigh", "max")


def list_cases(_args):
    for item in load_cases(FIXTURES):
        print(f"{item['key']:<50} {entry_skill(item)}")
    return True


def _parser():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    out = str(Path(tempfile.gettempdir()) / "sopa-evals" / "latest")

    def add(name, handler, **kwargs):
        command = sub.add_parser(name, **kwargs)
        command.set_defaults(handler=handler)
        return command

    def evaluation(command, model):
        command.add_argument("--out", default=out)
        command.add_argument("--model", default=model)
        command.add_argument("--jobs", type=int, default=3)
        command.add_argument(
            "--budget", type=float, default=1.0, help="USD cap for Claude; metadata only for Codex"
        )
        command.add_argument(
            "--force", action="store_true", help="Redo existing outputs"
        )
        command.add_argument("cases", nargs="*", help="Case keys or packet names")

    add("list", list_cases, help="List case keys and entry skills")
    run = add("run", run_subjects)
    evaluation(run, "sonnet")
    run.add_argument("--client", choices=CLIENTS, default="claude")
    run.add_argument("--allow-subagents", action="store_true",
                     help="Enable native delegation in this isolated subject run; frozen in manifest")
    run.add_argument("--allow-execution", action="store_true",
                     help="Claude subjects only: allow Bash for local text checks; not a filesystem sandbox")
    run.add_argument("--persist-codex-session", action="store_true",
                     help="Codex subjects only: retain session files for trace inspection; "
                          "default is ephemeral. Does not copy logs into the run archive.")
    run.add_argument("--persist-claude-session", action="store_true",
                     help="Claude subjects only: retain native session transcripts for reviewer "
                          "continuation; default is ephemeral. Does not copy logs into the archive.")
    run.add_argument(
        "--effort",
        choices=_EFFORTS,
        help="Subject effort level (Claude client); recorded in the manifest",
    )
    run.add_argument(
        "--binary", default="codex", help="Codex executable when --client codex"
    )
    run.add_argument(
        "--baseline-from",
        type=Path,
        help="Reuse only provenance-compatible frozen baseline responses",
    )
    run.add_argument(
        "--ref", help="Stage this git revision instead of the working tree"
    )
    run.add_argument(
        "--conditions",
        nargs="+",
        choices=CONDITIONS,
        default=list(CONDITIONS),
        help="Arms to run; use --baseline-from for compatible baseline reuse",
    )
    judge = add("judge", run_judges)
    evaluation(judge, "opus")
    judge.add_argument("--client", dest="judge_client", choices=CLIENTS, default="claude")
    judge.add_argument("--binary", default="codex", help="Codex judge executable")
    add("report", report).add_argument("--out", default=out)
    counts = add("check-counts", count_gate,
                 help="Fail unless every selected response passes its declared count limits")
    counts.add_argument("--out", required=True)
    counts.add_argument("--conditions", nargs="+", choices=CONDITIONS,
                        default=list(CONDITIONS))
    counts.add_argument("cases", nargs="*", help="Frozen case keys or packet names")
    store = add("archive", archive, help="Preserve run evidence in one new file")
    store.add_argument("sources", nargs="+", type=Path)
    store.add_argument("--full", action="store_true")
    store.add_argument("--output", type=Path, required=True)
    return parser


def main(argv=None):
    args = _parser().parse_args(argv)
    if args.command == "run":
        binary = args.binary if args.client == "codex" else "claude"
        try:
            args.client_version = subprocess.check_output(
                [binary, "--version"], text=True, stderr=subprocess.DEVNULL, timeout=10).strip()
        except (OSError, subprocess.SubprocessError):
            args.client_version = None
    return 0 if args.handler(args) else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
