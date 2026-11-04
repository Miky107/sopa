"""Client adapters (provider calls mocked), tool-exposure reading, and probe CLI behavior."""

import support  # noqa: F401  (puts scripts/ on sys.path before script imports)

import contextlib
import io
import json
import subprocess
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from lib.evals import clients as evals_clients
from lib.evals import run as evals_run
from evals.helpers import item
from support import ROOT
import probes


def completed(*events, stderr="", returncode=0):
    return SimpleNamespace(stdout="\n".join(map(json.dumps, events)), stderr=stderr, returncode=returncode)


class ClientTests(unittest.TestCase):
    def test_count_failure_keeps_response_cost_and_raw_evidence(self):
        result = {"result": "Preserved response.", "_seconds": 1, "_plugins": ["sopa"],
                  "_tool_calls": [], "_tool_results": [], "_returncode": 0,
                  "_stderr": "", "raw_stdout": "provider stream", "events": [],
                  "is_error": False, "subtype": "success", "total_cost_usd": 0.12}
        with patch.object(evals_run, "count_checks", side_effect=KeyError("max")):
            fields = evals_run._subject_fields(result, item("Edit."), "sopa")
        self.assertEqual(fields["response"], "Preserved response.")
        self.assertEqual(fields["raw_stdout"], "provider stream")
        self.assertEqual(fields["incurred_cost_usd"], 0.12)
        self.assertEqual(fields["count_error"]["status"], "unverified")
        self.assertEqual(fields["count_checks"], [])
        self.assertIn("raw provider evidence retained", fields["error"])
        self.assertFalse(fields["is_error"])

    def test_explicit_allow_rules_keep_restricted_mode_and_default_has_no_grant(self):
        process = completed({"type": "result", "subtype": "success", "result": "Done"})
        rules = "WebSearch,WebFetch(domain:example.edu)"
        for allowance in (None, rules):
            with patch.object(evals_clients.subprocess, "run", return_value=process) as run:
                evals_clients.claude("task", model="test", tools="WebSearch,WebFetch",
                                    allowed_tools=allowance)
            command = run.call_args.args[0]
            self.assertIn("--restricted", command)
            self.assertNotIn("--dangerously-skip-permissions", command)
            self.assertNotIn("--permission-mode", command)
            self.assertEqual("--allowedTools" in command, allowance is not None)
            if allowance:
                self.assertEqual(command[command.index("--allowedTools") + 1], rules)

    def test_claude_activation_preserves_the_whole_review_request(self):
        task = ('Review the critique, not its quotation. Keep the 80-word cap.\n'
                '## Critique\nLa frase «no existe» no está respaldada.\n'
                '## Evidence\nNo earlier draft was provided.\n')
        args = SimpleNamespace(model="test", budget=1, effort=None,
                               allow_subagents=False)
        with patch.object(evals_clients, "claude", return_value={}) as provider:
            result = evals_clients._claude_subject("/sopa:sopa-review\n" + task, args, ROOT)
        wire = provider.call_args.args[0]
        self.assertEqual(wire.split("\n", 1)[1], task)
        self.assertEqual(wire.count(task), 1)
        self.assertIn('skill="sopa:sopa-review"', wire.split("\n", 1)[0])
        self.assertIn("omit args", wire.split("\n", 1)[0])
        self.assertEqual(result["wire_prompt"], wire)
        with patch.object(evals_clients, "claude", return_value={}) as provider:
            evals_clients._claude_subject(task, args, None)
        self.assertEqual(provider.call_args.args[0], task)

    def test_claude_delegation_exposes_launch_and_continuation_together(self):
        for enabled in (False, True):
            for runtime in (None, ROOT):
                args = SimpleNamespace(model="test", budget=1, effort=None,
                                       allow_subagents=enabled)
                with patch.object(evals_clients, "claude", return_value={}) as provider:
                    evals_clients._claude_subject("/sopa:sopa\nTask", args, runtime)
                exposed = set(provider.call_args.kwargs["tools"].split(","))
                self.assertEqual("Agent" in exposed, enabled)
                self.assertEqual("SendMessage" in exposed, enabled)
                self.assertEqual("Skill" in exposed, runtime is not None)
                self.assertNotIn("Bash", exposed)
                self.assertNotIn("allowed_tools", provider.call_args.kwargs)

    def test_claude_text_error_message_retains_raw_stream(self):
        process = completed({"type": "error", "message": "request unavailable"}, returncode=1)
        with patch.object(evals_clients.subprocess, "run", return_value=process):
            result = evals_clients.claude("task", model="selected-model")
        self.assertTrue(result["is_error"])
        self.assertEqual(result["raw_stdout"], process.stdout)
        self.assertEqual(result["events"][0]["message"], "request unavailable")

    def test_claude_execution_is_opt_in_and_symmetric_across_arms(self):
        for enabled in (False, True):
            for runtime in (None, ROOT):
                args = SimpleNamespace(model="test", budget=1, effort=None,
                                       allow_subagents=False, allow_execution=enabled)
                with patch.object(evals_clients, "claude", return_value={}) as provider:
                    evals_clients._claude_subject("/sopa:sopa-review\nTask", args, runtime)
                supplied = provider.call_args.kwargs
                self.assertEqual("Bash" in supplied["tools"].split(","), enabled)
                self.assertEqual(supplied.get("allowed_tools"), "Bash" if enabled else None)
                self.assertNotIn("Agent", supplied["tools"].split(","))

    def test_observer_failure_does_not_erase_provider_evidence(self):
        result = {"result": "Draft", "_seconds": 1, "_plugins": ["sopa"],
                  "_tool_calls": [], "_tool_results": [], "_returncode": 0,
                  "_stderr": "", "raw_stdout": "original stream", "events": [],
                  "is_error": False, "subtype": "success"}
        with patch.object(evals_run, "audit_claude", side_effect=ValueError("unsupported schema")):
            fields = evals_run._subject_fields(result, item("Edit."), "sopa", ROOT)
        self.assertEqual(fields["response"], "Draft")
        self.assertEqual(fields["raw_stdout"], "original stream")
        self.assertEqual(fields["observation_error"]["status"], "unverified")

    def test_partial_trace_survives_timeout_without_retry(self):
        partial = json.dumps({"type": "item.completed", "item": {
            "type": "command_execution", "command": "cat file", "aggregated_output": "partial"}})
        error = subprocess.TimeoutExpired("codex", 1, output=partial.encode(), stderr=b"timeout")
        with patch.object(evals_clients.subprocess, "run", side_effect=error) as run:
            result = evals_clients.codex("task", model="test")
        self.assertEqual(run.call_count, 1)
        self.assertTrue(result["is_error"])
        self.assertTrue(result["timed_out"])
        self.assertEqual(result["events"][0]["item"]["aggregated_output"], "partial")
        self.assertEqual(result["raw_stdout"], partial)

    def test_malformed_stream_keeps_valid_events_and_cannot_pass(self):
        process = completed({"type": "turn.completed"})
        process.stdout += "\n{truncated"
        with patch.object(evals_clients.subprocess, "run", return_value=process):
            result = evals_clients.codex("task", model="test")
        self.assertTrue(result["is_error"])
        self.assertEqual(len(result["events"]), 1)
        self.assertEqual(result["protocol_errors"][0]["line"], 2)

    def test_missing_claude_result_preserves_tool_trace(self):
        process = completed({"type": "assistant", "message": {"content": [
            {"type": "tool_use", "id": "a", "name": "Agent", "input": {"subagent_type": "reader"}}]}})
        with patch.object(evals_clients.subprocess, "run", return_value=process):
            result = evals_clients.claude("task", model="test")
        self.assertTrue(result["is_error"])
        self.assertEqual(result["_tool_calls"][0]["input"]["subagent_type"], "reader")

    def test_codex_persistence_is_explicit_and_keeps_other_boundaries(self):
        default = evals_clients._codex_command("codex", "test")
        retained = evals_clients._codex_command("codex", "test", persist_session=True)
        self.assertIn("--ephemeral", default)
        self.assertEqual([arg for arg in default if arg != "--ephemeral"], retained)
        for arg in ("--ignore-user-config", "--ignore-rules", "read-only"):
            self.assertIn(arg, retained)

    def test_claude_persistence_changes_only_the_retention_flag(self):
        process = completed({"type": "result", "subtype": "success", "result": "Done"})
        commands = []
        for enabled in (False, True):
            with patch.object(evals_clients.subprocess, "run", return_value=process) as run:
                evals_clients.claude("task", model="test", tools="Agent,SendMessage",
                                    persist_session=enabled)
            commands.append(run.call_args.args[0])
        self.assertIn("--no-session-persistence", commands[0])
        self.assertEqual([arg for arg in commands[0] if arg != "--no-session-persistence"],
                         commands[1])
        for arg in ("--restricted", "--strict-mcp-config", "--max-budget-usd"):
            self.assertIn(arg, commands[1])

    def test_claude_persistence_is_symmetric_across_subject_arms(self):
        for enabled in (False, True):
            for runtime in (None, ROOT):
                args = SimpleNamespace(model="test", budget=1, effort=None,
                                       allow_subagents=True, persist_claude_session=enabled)
                with patch.object(evals_clients, "claude", return_value={}) as provider:
                    evals_clients._claude_subject("/sopa:sopa\nTask", args, runtime)
                self.assertEqual(provider.call_args.kwargs["persist_session"], enabled)

    def test_codex_uses_current_explicit_agent_toggle(self):
        for enabled in (False, True):
            command = evals_clients._codex_command("codex", "test", allow_subagents=enabled)
            self.assertIn(f"agents.enabled={str(enabled).lower()}", command)
            self.assertFalse(any("features.multi_agent" in arg for arg in command))

    def test_claude_records_failed_reads_and_restriction_flags(self):
        process = completed(
            {"type": "system", "subtype": "init", "plugins": [{"name": "sopa"}]},
            {"type": "assistant", "message": {"content": [
                {"type": "tool_use", "id": "read1", "name": "Read", "input": {"file_path": "/denied"}}]}},
            {"type": "user", "message": {"content": [
                {"type": "tool_result", "tool_use_id": "read1", "is_error": True, "content": "denied"}]}},
            {"type": "result", "subtype": "success", "result": "Answer", "is_error": False})
        with patch.object(evals_clients.subprocess, "run", return_value=process) as run:
            result = evals_clients.claude("task", model="sonnet", plugin_dir="/runtime", tools="Read")
        for flag in ("--restricted", "--strict-mcp-config", "--no-session-persistence"):
            self.assertIn(flag, run.call_args.args[0])
        self.assertEqual(result["_plugins"], ["sopa"])
        exposure = evals_clients.reference_exposure(
            {"tool_calls": result["_tool_calls"], "tool_results": result["_tool_results"]})
        self.assertEqual(exposure[0]["status"], "failed")

    def test_codex_provider_error_does_not_become_success_or_fallback(self):
        process = completed({"type": "error", "message": "model_not_found"}, stderr="unavailable", returncode=1)
        with patch.object(evals_clients.subprocess, "run", return_value=process) as run:
            result = evals_clients.codex("task", model="unavailable-model", binary="/codex")
        self.assertTrue(result["is_error"])
        self.assertEqual(run.call_count, 1)
        for expected in ("unavailable-model", "read-only"):
            self.assertIn(expected, run.call_args.args[0])

    def test_exposure_requires_correlated_completed_result(self):
        call = {"id": "one", "name": "Read", "target": "file"}
        for results, status in (([{"tool_use_id": "one", "is_error": True}], "failed"),
                                ([{"tool_use_id": "one", "is_error": False}], "completed"),
                                ([], "unknown")):
            exposure = evals_clients.reference_exposure({"tool_calls": [call], "tool_results": results})
            self.assertEqual(exposure[0]["status"], status)

    def test_workspace_skills_are_not_reported_as_observed_plugins(self):
        process = completed(
            {"type": "item.completed", "item": {"type": "agent_message", "text": "Answer"}},
            {"type": "turn.completed"})
        with patch.object(evals_clients.subprocess, "run", return_value=process) as run:
            result = evals_clients.codex("/sopa:sopa\nTask", model="test", plugin_dir=ROOT)
        self.assertEqual(result["wire_prompt"], run.call_args.kwargs["input"])
        self.assertEqual(result["_plugins"], [])
        self.assertIn("sopa", result["_workspace_skills"])
        fields = evals_run._subject_fields(result, item("Edit."), "sopa")
        self.assertNotIn("error", fields)
        self.assertFalse(fields["plugin_inventory_observed"])
        self.assertEqual(fields["exposure"], [])
        missing = evals_run._subject_fields(
            {**result, "_workspace_skills": []}, item("Edit."), "sopa")
        self.assertIn("error", missing)

    def test_codex_keeps_host_environment_and_does_not_copy_authentication(self):
        process = completed({"type": "turn.completed", "usage": {"output_tokens": 3}})
        with patch.object(evals_clients.subprocess, "run", return_value=process) as run:
            result = evals_clients.codex("Task", model="test-model")
        self.assertNotIn("env", run.call_args.kwargs)
        self.assertIn("--ignore-user-config", run.call_args.args[0])
        self.assertEqual(result["usage"], {"output_tokens": 3})

    def test_codex_judge_receives_schema_and_preserves_provider_failure(self):
        process = completed({"type": "error", "message": "unavailable"}, returncode=1)
        def inspect(command, **kwargs):
            from pathlib import Path
            schema = Path(command[command.index("--output-schema") + 1])
            self.assertEqual(json.loads(schema.read_text()), {"type": "object"})
            self.assertIn("test-model", command)
            return process
        with patch.object(evals_clients.subprocess, "run", side_effect=inspect) as run:
            result = evals_clients.codex("Judge", model="test-model", schema={"type": "object"})
        self.assertEqual(run.call_count, 1)
        self.assertTrue(result["is_error"])


class ProbeTests(unittest.TestCase):
    def test_counting_probe_preserves_cap_failure_after_provider_success(self):
        result = {"is_error": False, "_returncode": 0, "result": "word " * 200}
        with patch.object(probes, "claude", return_value=result) as provider:
            report = probes.counting("selected-model")
        self.assertTrue(report["provider_success"])
        self.assertEqual(provider.call_count, 2)
        for call in provider.call_args_list:
            self.assertEqual(call.kwargs["allowed_tools"], "Bash(wc -w)")
            self.assertNotIn("Agent", call.kwargs["tools"])
        self.assertTrue(all(row["counts"][0]["status"] == "fail"
                            for row in report["observations"]))

    def test_missing_counting_fixture_fails_before_provider_call(self):
        with patch.object(probes, "load_cases", return_value=[]), \
                patch.object(probes, "claude") as provider:
            with self.assertRaisesRegex(ValueError, "Missing counting"):
                probes.counting("selected-model")
            provider.assert_not_called()

    def test_public_web_opt_in_is_limited_to_fixed_source_hosts(self):
        result = {"is_error": False, "_returncode": 0}
        with patch.object(probes, "claude", return_value=result) as provider:
            report = probes.requirements("selected-model", allow_public_web=True)
        rules = report["web_permission_rules"]
        self.assertEqual(set(rules), {"WebSearch",
            "WebFetch(domain:www.cse.iitk.ac.in)", "WebFetch(domain:apply.iiserkol.ac.in)",
            "WebFetch(domain:www.hss.iitb.ac.in)"})
        self.assertEqual(provider.call_args.kwargs["allowed_tools"], ",".join(rules))
        with patch.object(probes, "claude", return_value=result) as provider:
            report = probes.requirements("selected-model")
        self.assertEqual(report["web_permission_rules"], [])
        self.assertIsNone(provider.call_args.kwargs["allowed_tools"])

    def test_web_opt_in_cannot_change_other_probes(self):
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            probes.main(["reader", "--allow-public-web"])

    def test_requirements_provider_failure_exits_unsuccessfully(self):
        with patch.dict(probes.PROBES, {"requirements": lambda model: {"provider_success": False}}), \
                patch("builtins.print"):
            self.assertEqual(probes.main(["requirements"]), 1)

    def test_requirements_probe_keeps_failed_retrieval_evidence_and_web_access(self):
        result = {"is_error": True, "_returncode": 1, "result": "Source unavailable",
                  "_tool_results": [{"is_error": True, "content": "403"}]}
        with patch.object(probes, "claude", return_value=result) as provider:
            report = probes.requirements("selected-model")
        self.assertFalse(report["provider_success"])
        self.assertEqual(report["native_result"], result)
        prompt = provider.call_args.args[0]
        self.assertIn("live web tools", prompt)
        self.assertNotIn("do not browse", prompt)
        self.assertIn("WebFetch", provider.call_args.kwargs["tools"])
        self.assertEqual(provider.call_args.kwargs["model"], "selected-model")

    def test_probe_can_print_without_an_output_path(self):
        with patch.dict(probes.PROBES, {"isolation": lambda model: {"passed": True, "model": model}}), \
                patch("builtins.print") as shown:
            self.assertEqual(probes.main(["isolation"]), 0)
        self.assertIn('"model": "sonnet"', shown.call_args.args[0])

    def test_probe_refuses_to_overwrite_an_existing_output(self):
        with patch.dict(probes.PROBES, {"reader": lambda model: self.fail("probe ran")}), \
                self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            probes.main(["reader", "--output", __file__])


if __name__ == "__main__":
    unittest.main()
