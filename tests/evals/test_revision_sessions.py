"""Real-session protocol boundaries; provider output is mocked, not prose quality."""

import support  # noqa: F401

import json
from types import SimpleNamespace
from unittest.mock import patch

from support import ROOT, TempDirTestCase
from lib.evals.runtime import stage_runtime
from lib.common import read_json, sha256
import run_revision_sessions as sessions

SID = "12345678-1234-4234-8234-123456789abc"
OTHER = "22345678-1234-4234-8234-123456789abc"


def native(identity=SID, failed=False):
    events = [{"type": "thread.started", "thread_id": identity},
              {"type": "item.completed", "item": {"type": "agent_message", "text": "Copy."}},
              {"type": "turn.failed" if failed else "turn.completed"}]
    return SimpleNamespace(stdout="\n".join(map(json.dumps, events)), stderr="", returncode=0)


class RevisionSessionTests(TempDirTestCase):
    def setUp(self):
        super().setUp()
        self.enterContext(patch("builtins.print"))

    def case(self):
        return {"id": "example", "files": {"sources/a.txt": "Source."},
                "turns": [{"request": "Draft."}, {"request": "Revise."}]}

    def test_continuation_uses_exact_identity_and_preserves_execution_boundaries(self):
        runtime = stage_runtime(self.tmp / "runtime")
        commands = []

        def execute(command, prompt, workdir, timeout):
            commands.append((command, prompt))
            return native(), False

        with patch.object(sessions, "_execute", side_effect=execute):
            self.assertTrue(sessions.run_case(self.case(), self.tmp / "case", runtime,
                                             "selected-model", "codex", 3))
        first, second = [c for c, _ in commands]
        self.assertNotIn("resume", first)
        self.assertEqual(second[-3:], ["resume", SID, "-"])
        for command in (first, second):
            for flag in ("--ignore-user-config", "--ignore-rules", "read-only", "--json",
                         'web_search="disabled"', "agents.enabled=false"):
                self.assertIn(flag, command)
            self.assertNotIn("--ephemeral", command)
            self.assertNotIn("--last", command)
        self.assertEqual(commands[1][1], "Revise.")

    def test_changed_identity_or_provider_failure_preserves_trace_and_stops(self):
        runtime = stage_runtime(self.tmp / "runtime")
        for name, result in (("identity", native(OTHER)), ("provider", native(failed=True))):
            case = self.case()
            case["turns"].append({"request": "Never execute."})
            with self.subTest(name=name), patch.object(sessions, "_execute",
                    side_effect=[(native(), False), (result, False)]) as provider:
                self.assertFalse(sessions.run_case(case, self.tmp / name, runtime,
                                                  "selected-model", "codex", 3))
                self.assertEqual(provider.call_count, 2)
            saved = read_json(self.tmp / name / "turn-2.json")
            self.assertEqual(saved["raw_stdout"], result.stdout)
            self.assertFalse(saved["passed_execution"])

    def test_missing_identity_never_falls_back_to_last_session(self):
        runtime = stage_runtime(self.tmp / "runtime")
        result = native()
        result.stdout = "\n".join(result.stdout.splitlines()[1:])
        with patch.object(sessions, "_execute", return_value=(result, False)) as provider:
            self.assertFalse(sessions.run_case(self.case(), self.tmp / "case", runtime,
                                              "selected-model", "codex", 3))
        self.assertEqual(provider.call_count, 1)
        self.assertIn("identity_error", read_json(self.tmp / "case/turn-1.json"))

    def test_path_escape_and_skill_overwrite_are_rejected_before_execution(self):
        for name in ("/tmp/a", "sources/../a", "sources/a/../b", ".agents/skills/sopa/SKILL.md",
                     "sources//a", "sources/a\\b"):
            case = self.case()
            case["files"] = {name: "Cannot write here."}
            with self.subTest(name=name), self.assertRaises(ValueError):
                sessions.validate({"fixture_type": "synthetic", "sessions": [case]})
        packet = read_json(ROOT / "evals/fixtures/revision-session-workspace.json")
        sessions.validate(packet)

    def test_unrequested_workspace_change_stops_the_sequence(self):
        runtime = stage_runtime(self.tmp / "runtime")

        def execute(command, prompt, workdir, timeout):
            (workdir / "sources/a.txt").write_text("Modified source.")
            return native(), False

        with patch.object(sessions, "_execute", side_effect=execute) as provider:
            self.assertFalse(sessions.run_case(self.case(), self.tmp / "case", runtime,
                                              "selected-model", "codex", 3))
        self.assertEqual(provider.call_count, 1)
        record = read_json(self.tmp / "case/turn-1.json")
        self.assertFalse(record["workspace_unchanged"])
        self.assertEqual(record["result"], "Copy.")

    def test_existing_evidence_is_not_overwritten(self):
        out = self.tmp / "already-saved"
        out.mkdir()
        (out / "marker.txt").write_text("Retain this.")
        packet = ROOT / "evals/fixtures/revision-session-workspace.json"
        with patch.object(sessions.subprocess, "check_output") as provider:
            with self.assertRaises(ValueError):
                sessions.main([str(packet), "--out", str(out), "--model", "selected-model"])
        provider.assert_not_called()
        self.assertEqual((out / "marker.txt").read_text(), "Retain this.")

    def test_packet_snapshot_preserves_exact_original_bytes(self):
        runtime = stage_runtime(self.tmp / "runtime")
        packet = self.tmp / "packet.json"
        original = ('{\r\n "fixture_type":"synthetic", "sessions":'
                    + json.dumps([self.case()]) + '\r\n}\r\n').encode()
        packet.write_bytes(original)
        out = self.tmp / "run"
        with patch.object(sessions.subprocess, "check_output", return_value="test-cli"), \
                patch.object(sessions, "run_case", return_value=True):
            self.assertEqual(sessions.main([str(packet), "--out", str(out),
                "--runtime", str(runtime), "--model", "selected-model"]), 0)
        self.assertEqual((out / "packet.json").read_bytes(), original)
        self.assertEqual(read_json(out / "manifest.json")["packet_sha256"], sha256(original))
