"""Only returned source bytes and observed calls count as trace evidence."""

import support  # noqa: F401
import json
import unittest

from lib.common import sha256
from lib.exposure import agent_activity, source_coverage, reviewer_source_coverage, delegation, codex_visible_outputs, codex_calls


class ExposureTests(unittest.TestCase):
    def test_parent_reads_do_not_count_as_reviewer_source_exposure(self):
        sources = {"guide.md": "Complete evidence guidance for this task.\n"}
        calls = [{"id": "a", "name": "Agent", "input": {"subagent_type": "auditor"}},
                 {"id": "b", "name": "Task", "input": {"subagent_type": "reader"}},
                 {"id": "root-read", "name": "Read", "input": {}},
                 {"id": "a-read", "name": "Read", "input": {}, "parent_tool_use_id": "a"},
                 {"id": "b-read", "name": "Read", "input": {}, "parent_tool_use_id": "b"}]
        results = [{"tool_use_id": "root-read", "content": sources["guide.md"]},
                   {"tool_use_id": "b-read", "content": sources["guide.md"], "is_error": True}]
        report = reviewer_source_coverage(calls, results, sources)
        self.assertEqual([r["source_coverage"]["sources"][0]["coverage"]
                          for r in report["reviewers"]], ["not_observed", "not_observed"])
        results.append({"tool_use_id": "a-read", "content": sources["guide.md"]})
        report = reviewer_source_coverage(calls, results, sources)
        self.assertEqual([r["source_coverage"]["sources"][0]["coverage"]
                          for r in report["reviewers"]], ["full", "not_observed"])
        self.assertEqual(report["reviewers"][0]["parent_tool_use_id"], "a")
        self.assertEqual(report["reviewers"][0]["role"], "auditor")

    def test_inline_handoff_and_unlinked_reads_do_not_imply_child_tool_returns(self):
        source = "A complete supplied statement with its final qualification.\n"
        calls = [{"id": "a", "name": "Agent", "input": {
                    "subagent_type": "auditor", "prompt": source}},
                 {"id": "unlinked", "name": "Read", "input": {},
                  "parent_tool_use_id": "unknown-parent"}]
        report = reviewer_source_coverage(calls, [{"tool_use_id": "unlinked", "content": source}],
                                          {"draft": source})
        self.assertEqual(report["reviewers"][0]["source_coverage"]["sources"][0]["coverage"],
                         "not_observed")

    def test_child_activity_preserves_followups_without_inventing_fresh_reviews(self):
        start = {"type": "subAgentActivity", "id": "s", "kind": "started", "agentThreadId": "child"}
        followup = {**start, "id": "f", "kind": "interacted"}
        end = {**start, "id": "e", "kind": "completed"}
        events = [start, {"method": "item/completed", "params": {"item": start}},
                  followup, end, {"type": "agentMessage", "text": str(start)}]
        result = agent_activity(events)
        self.assertEqual([r["activity"] for r in result], ["started", "interacted", "completed"])
        self.assertTrue(all(r["context_freshness"] == "unverified" for r in result))
        self.assertTrue(all(r["review_verdict"] == "not_inferred" for r in result))

    path = "skills/sopa/references/writing.md"
    source = "# Writing\nA concrete reader.\nPreserve uncertainty.\n"

    def coverage(self, outputs):
        return source_coverage(outputs, {self.path: self.source})["sources"][0]["coverage"]

    def receipt(self, start, end):
        part = self.source[start:end]
        return json.dumps({"reference": "writing.md", "source_sha256": sha256(self.source),
                           "length": len(self.source), "offset": start, "end": end,
                           "text": part, "chunk_sha256": sha256(part)})

    def test_truncated_read_and_search_hit_do_not_establish_complete_exposure(self):
        self.assertEqual(self.coverage(["# Writing\n[11060 tokens omitted]"]), "not_observed")
        self.assertEqual(self.coverage(["writing.md:2:A concrete reader."]), "not_observed")
        self.assertEqual(self.coverage([]), "not_observed")

    def test_complete_visible_file_survives_warning_about_other_omitted_text(self):
        self.assertEqual(self.coverage([self.source + "\nWarning: truncated output"]), "full")
        numbered = "\n".join(f"{i}→ {line}" for i, line in enumerate(self.source.splitlines(), 1))
        self.assertEqual(self.coverage([numbered]), "full")

    def test_numbered_read_preserves_code_indentation(self):
        source = '# Example\n```json\n{\n  "nested": true\n}\n```\n'
        output = "\n".join(f"{i}\t{line}" for i, line in enumerate(source.splitlines(), 1))
        report = source_coverage([output], {self.path: source})
        self.assertEqual(report["sources"][0]["coverage"], "full")

    def test_exact_source_with_literal_number_prefixes_is_not_destroyed(self):
        source = '# Example\n```text\n1\tfirst item\n2→ second item\n```\n'
        for output in (source, json.dumps({"output": source})):
            with self.subTest(output=output):
                report = source_coverage([output], {self.path: source})
                self.assertEqual(report["sources"][0]["coverage"], "full")

    def test_numbered_blank_lines_and_literal_prefixes_survive_one_layer(self):
        source = '# Example\n\n```text\n1\tfirst item\n  indented\n```\n'
        for separator in ('\t', '→ '):
            output = '\n'.join(f'{i}{separator}{line}'
                               for i, line in enumerate(source.splitlines(), 1))
            report = source_coverage([output], {self.path: source})
            self.assertEqual(report["sources"][0]["coverage"], "full")
            missing = output.replace(f'2{separator}\n', '')
            report = source_coverage([missing], {self.path: source})
            self.assertEqual(report["sources"][0]["coverage"], "not_observed")

    def test_complete_json_wrapper_is_decoded_but_partial_json_is_not_repaired(self):
        self.assertEqual(self.coverage([json.dumps({"output": self.source})]), "full")
        self.assertEqual(self.coverage([json.dumps({"output": self.source})[:-4]]), "not_observed")

    def test_chunk_coverage_requires_no_gaps_and_matching_source_hash(self):
        self.assertEqual(self.coverage([self.receipt(0, 15)]), "partial")
        self.assertEqual(self.coverage([self.receipt(0, 15), self.receipt(16, len(self.source))]), "partial")
        self.assertEqual(self.coverage([self.receipt(0, 15), self.receipt(15, len(self.source))]), "full")
        altered = json.loads(self.receipt(0, 15))
        altered["source_sha256"] = "different revision"
        self.assertEqual(self.coverage([json.dumps(altered)]), "not_observed")

    def test_message_continuation_requires_correlated_lifecycle(self):
        call = {"id": "m", "name": "SendMessage", "input": {"to": "child"}}
        result = {"tool_use_id": "m", "content": "Message sent"}
        start = {"type": "system", "subtype": "task_started", "tool_use_id": "m",
                 "task_id": "child", "subagent_type": "reader"}
        done = {"type": "system", "subtype": "task_notification", "tool_use_id": "m",
                "task_id": "child", "status": "completed", "summary": "Rechecked."}
        self.assertEqual(delegation([call], [result]), [])
        pending = delegation([call], [result], [start])[0]
        self.assertEqual(pending["phase"], "followup")
        self.assertEqual(pending["agent_id"], "child")
        self.assertEqual(pending["status"], "started")
        self.assertFalse(pending["result_observed"])
        completed = delegation([call], [result], [start, done])[0]
        self.assertEqual(completed["status"], "completed")
        self.assertTrue(completed["result_observed"])
        self.assertEqual(completed["role"], "reader")
        self.assertEqual(delegation([call], [result], [{**start, "type": "user"}]), [])
        self.assertEqual(delegation([call], [result], [{**start, "tool_use_id": "other"}]), [])

    def test_role_definition_is_not_invocation_or_completion(self):
        self.assertEqual(delegation([], []), [])
        calls = [{"id": "a", "name": "Agent", "input": {"subagent_type": "sopa:reader"}}]
        self.assertEqual(delegation(calls, [])[0]["status"], "unknown")
        result = delegation(calls, [{"tool_use_id": "a", "is_error": True}])[0]
        self.assertEqual(result["status"], "failed")
        self.assertEqual(delegation(calls, [{"tool_use_id": "a"}])[0]["independence"], "unverified")

    def test_desktop_requests_and_private_reasoning_are_not_visible_tool_outputs(self):
        events = [{"type": "response_item", "payload": {"type": "function_call", "arguments": self.source}},
                  {"type": "event_msg", "payload": {"type": "agent_reasoning", "text": self.source}},
                  {"type": "response_item", "payload": {"type": "function_call_output", "output": "visible"}}]
        self.assertEqual(codex_visible_outputs(events), ["visible"])

    def test_exported_command_content_matches_pinned_source(self):
        item = {"type": "commandExecution", "status": "completed", "exitCode": 0,
                "command": "cat guide.md", "output": {"text": self.source, "truncated": False}}
        outputs = codex_visible_outputs([item])
        self.assertEqual(self.coverage(outputs), "full")
        self.assertEqual(self.coverage(codex_visible_outputs([
            {**item, "output": {"text": "a different revision", "truncated": False}}
        ])), "not_observed")

    def test_exported_command_requires_successful_completed_item(self):
        item = {"type": "commandExecution", "status": "completed", "exitCode": 0,
                "output": {"text": self.source, "truncated": False}}
        for override in ({"status": "inProgress"}, {"status": "failed"},
                         {"exitCode": 1}, {"exitCode": None}, {"exitCode": False},
                         {"type": "agentMessage"}, {"type": "userMessage"},
                         {"type": "reasoning"}, {"output": {"text": None}}):
            with self.subTest(override=override):
                self.assertEqual(codex_visible_outputs([{**item, **override}]), [])

    def test_export_truncation_is_retained_without_reconstructing_text(self):
        item = {"type": "commandExecution", "status": "completed", "exitCode": 0,
                "output": {"text": self.source[:5], "truncated": True}}
        report = source_coverage(codex_visible_outputs([item]), {self.path: self.source})
        self.assertTrue(report["outputs"][0]["truncated"])
        self.assertEqual(report["sources"][0]["coverage"], "not_observed")
        item["output"]["text"] = self.source
        report = source_coverage(codex_visible_outputs([item]), {self.path: self.source})
        self.assertTrue(report["outputs"][0]["truncated"])
        self.assertEqual(report["sources"][0]["coverage"], "full")

    def test_wait_only_is_not_evidence_that_reviewers_were_spawned(self):
        events = [{"type": "item.completed", "item": {"id": "w", "type": "collab_tool_call",
                  "tool": "wait", "status": "completed", "receiver_thread_ids": []}}]
        self.assertEqual(delegation([], [], events), [])

    def test_async_launch_is_not_a_completed_review(self):
        calls = [{"id": "a", "name": "Agent", "input": {"subagent_type": "reader"}}]
        results = [{"tool_use_id": "a", "content": "Async agent launched successfully"}]
        started = {"type": "system", "subtype": "task_started", "tool_use_id": "a"}
        notice = {"type": "system", "subtype": "task_notification", "tool_use_id": "a",
                  "status": "completed", "summary": "The opening postpones the useful evidence."}
        pending = delegation(calls, results, [started])[0]
        self.assertEqual(pending["status"], "started")
        self.assertFalse(pending["result_observed"])
        done = delegation(calls, results, [started, notice])[0]
        self.assertEqual(done["status"], "completed")
        self.assertTrue(done["result_observed"])
        for unrelated in ({**notice, "tool_use_id": "other"}, {**notice, "type": "user"}):
            self.assertEqual(delegation(calls, results, [started, unrelated])[0]["status"], "started")
        self.assertEqual(delegation(calls, results, [started, {**notice, "status": "failed"}])
                         [0]["status"], "failed")

    def test_raw_spawn_call_is_correlated_without_treating_quoted_tool_names_as_calls(self):
        events = [{"type": "response_item", "payload": {"type": "function_call", "call_id": "s",
                   "name": "collaboration.spawn_agent", "arguments": '{"task_name":"reader"}'}},
                  {"type": "response_item", "payload": {"type": "function_call_output", "call_id": "s",
                   "output": '{"agent_id":"a1"}'}}]
        calls, results = codex_calls(events)
        self.assertEqual(delegation(calls, results)[0]["status"], "returned")
        self.assertEqual(calls[0]["input"]["task_name"], "reader")


if __name__ == "__main__":
    unittest.main()
