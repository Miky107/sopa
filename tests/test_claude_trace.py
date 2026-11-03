import importlib.util
from pathlib import Path
import tempfile
import unittest


SPEC = importlib.util.spec_from_file_location(
    "audit_claude_trace", Path(__file__).resolve().parents[1] / "scripts/audit_claude_trace.py")
trace = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(trace)

ROOT = "/synthetic/plugin"
BODY = "# Example\n\nPreserve the claim.\nRead the relevant reference."
SNAPSHOT = {
    "skills/sopa/SKILL.md": "---\nname: sopa\n---\n\n" + BODY + "\n",
    "skills/sopa/references/writing.md": "# Writing\n\nKeep useful context.\n",
}


def message(role, content, **extra):
    return {"type": role, "message": {"role": role, "content": content}, **extra}


def invocation(error=False, skill="sopa:sopa"):
    return [message("assistant", [{"type": "tool_use", "id": "skill-1",
                                   "name": "Skill", "input": {"skill": skill}}]),
            message("user", [{"type": "tool_result", "tool_use_id": "skill-1",
                              "content": "Launching skill: " + skill, "is_error": error}])]


def expansion(body=BODY, **extra):
    text = f"Base directory for this skill: {ROOT}/skills/sopa\n\n{body}\n\nARGUMENTS: A task."
    return message("user", [{"type": "text", "text": text}], **extra)


def read_result(content, error=False, path=ROOT + "/skills/sopa/references/writing.md"):
    return [message("assistant", [{"type": "tool_use", "id": "read-1", "name": "Read",
                                   "input": {"file_path": path}}]),
            message("user", [{"type": "tool_result", "tool_use_id": "read-1",
                              "content": content, "is_error": error}])]


class ClaudeTraceTests(unittest.TestCase):
    def audit(self, events):
        return trace.audit(events, SNAPSHOT, ROOT)

    def test_registration_and_command_parsing_do_not_establish_exposure(self):
        report = self.audit([
            {"type": "system", "subtype": "init", "plugins": [{"name": "sopa", "version": "0.test"}],
             "skills": ["sopa:sopa"]},
            message("user", "<command-message>sopa:sopa</command-message>\n"
                    "<command-name>/sopa:sopa</command-name>\nA task.", isReplay=True)])
        self.assertTrue(report["plugin_registered"])
        self.assertEqual(report["registered_plugin_versions"], ["0.test"])
        self.assertTrue(report["direct_command_parsed"])
        self.assertEqual(report["exposure_status"], "not_observed")

    def test_successful_tool_status_alone_is_insufficient(self):
        report = self.audit(invocation())
        self.assertTrue(report["skill_invocations"][0]["successful_result"])
        self.assertEqual(report["exposure_status"], "not_observed")

    def test_complete_expansion_after_success_is_observed_without_reference_reads(self):
        report = self.audit(invocation() + [expansion()])
        self.assertEqual(report["exposure_status"], "complete_body_observed")
        self.assertTrue(report["skill_expansions"][0]["complete_source_body_matches"])
        self.assertEqual(report["completed_read_results"], [])

    def test_replayed_or_unassociated_text_cannot_masquerade_as_expansion(self):
        for events in ([expansion()], invocation() + [expansion(isReplay=True)]):
            with self.subTest(events=events):
                self.assertEqual(self.audit(events)["exposure_status"], "not_observed")

    def test_changed_body_failed_result_and_wrong_skill_do_not_establish_exposure(self):
        for events in (invocation() + [expansion(BODY.replace("Preserve", "Change"))],
                       invocation(error=True) + [expansion()],
                       invocation(skill="other:skill") + [expansion()]):
            with self.subTest(events=events):
                self.assertEqual(self.audit(events)["exposure_status"], "not_observed")

    def test_complete_prefixed_read_matches_but_partial_and_failed_reads_do_not(self):
        complete = "     1\t# Writing\n     2\t\n     3\tKeep useful context.\n"
        for content, error, expected in ((complete, False, True),
                                          ("1\t# Writing", False, False),
                                          (complete, True, False)):
            with self.subTest(content=content, error=error):
                report = self.audit(read_result(content, error))
                self.assertEqual(report["completed_read_results"][0]["complete_source_matches"], expected)

    def test_outside_and_parent_traversal_paths_are_not_reported_as_runtime_reads(self):
        for path in ("/outside/private.txt", ROOT + "/skills/../secret.txt"):
            with self.subTest(path=path):
                report = self.audit(read_result("Example", path=path))
                read = report["completed_read_results"][0]
                self.assertIsNone(read["source_path"])
                self.assertFalse(read["complete_source_matches"])
                self.assertNotIn(path, str(report))

    def test_incomplete_call_is_not_a_completed_read(self):
        self.assertEqual(self.audit(read_result("text")[:1])["completed_read_results"], [])

    def test_malformed_json_does_not_echo_raw_content(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "events.jsonl"
            path.write_text('{"synthetic-private-marker":')
            with self.assertRaises(ValueError) as caught:
                trace.load_events(path)
            self.assertNotIn("synthetic-private-marker", str(caught.exception))

    def test_malformed_tool_input_is_rejected(self):
        events = read_result("text", path=None)
        with self.assertRaises(ValueError):
            self.audit(events)


if __name__ == "__main__":
    unittest.main()
