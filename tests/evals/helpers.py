"""Builders shared by the eval-harness tests: cases, verdicts, stored records, prepared runs."""

import support  # noqa: F401  (puts scripts/ on sys.path before script imports)

from pathlib import Path
from types import SimpleNamespace

from lib.evals import cases as evals_cases
from lib.evals import records as evals_records
from support import TempDirTestCase

KEY = "packet:X1"


def item(request, **case):
    return {"key": KEY, "packet": "packet.json",
            "shared": {"shared_brief": "Use only the supplied material."},
            "case": {"id": "X1", "request": request, **case},
            "plan": {"checks": ["X1: secret assessor note"]}}


def valid_verdict(**changes):
    return {**{dimension: "tie" for dimension in evals_records.DIMENSIONS},
            "severe_failures_A": [], "severe_failures_B": [], "rationale": "Equal.", **changes}


def put(out, section, record):
    """Store a record under `<out>/<section>/` with the file name the harness derives from its key."""
    evals_records.save_record(Path(out) / section / evals_records.record_name(record["key"]), record)


class RunTestCase(TempDirTestCase):
    """A frozen run directory (`self.out`) with its case, arguments and manifest."""

    def setUp(self):
        from lib.evals import runtime as evals_runtime

        super().setUp()
        self.out = self.tmp / "run"
        self.out.mkdir()
        self.staged = evals_runtime.stage_runtime(self.tmp / "staged")
        self.case = item("Edit this.", draft="Text.")
        self.args = SimpleNamespace(ref=None, model="test-model", budget=0.5, client="claude", effort=None)
        self.manifest = evals_runtime.snapshot_run(self.out, [self.case], self.args, self.staged)

    def subject(self, condition, **extra):
        """A successful stored response that matches this run's configuration."""
        return {"key": KEY, "condition": condition, "is_error": False, "response": "Text.",
                "prompt": evals_cases.subject_prompt(self.case, condition),
                "model": self.args.model, "client": self.args.client, "budget_usd": self.args.budget,
                "case_sha256": evals_records.digest_json(self.case),
                "delegation_enabled": self.manifest.get("delegation_enabled", False),
                "runner_sha256": self.manifest.get("runner_sha256"), **extra}
