"""Exercise optional helpers against stale revisions and constrained paths."""

import support  # noqa: F401
import importlib.util
import hashlib
import json
import subprocess
import sys
import io
from unittest import mock

from support import ROOT, TempDirTestCase


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "skills/sopa/scripts" / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


reader = load("read_reference")
handoff = load("check_handoff")


class HelperTests(TempDirTestCase):
    def test_checked_output_withholds_short_field_and_accepts_inclusive_range(self):
        source = self.tmp / "draft.txt"
        limits = self.tmp / "limits.json"
        limits.write_text(json.dumps([{"unit": "words", "min": 2, "max": 3,
                                      "scope": "between", "start": "<body>", "end": "</body>"}]))
        command = [sys.executable, str(ROOT / "skills/sopa/scripts/check_handoff.py"),
                   "--text", str(source), "--limits", str(limits), "--emit-checked-text"]
        for body, passes in (("", False), ("one", False), ("one two", True),
                             ("one two three", True), ("one two three four", False)):
            payload = ("<body>" + body + "</body>\r\nSeparate note.").encode()
            source.write_bytes(payload)
            result = subprocess.run(command, capture_output=True)
            with self.subTest(body=body):
                self.assertEqual(result.returncode, 0 if passes else 1)
                self.assertEqual(result.stdout, payload if passes else b"")
                self.assertEqual(json.loads(result.stderr)["status"], "pass" if passes else "fail")
                self.assertEqual(source.read_bytes(), payload)

    def test_declared_minimum_uses_selected_unicode_counting_unit(self):
        text = "é𝑥\r\n"
        for unit, count in (("words", 1), ("characters", 4), ("utf8_bytes", 8), ("utf16_units", 5)):
            with self.subTest(unit=unit):
                exact = {"unit": unit, "min": count, "max": count}
                self.assertEqual(handoff.measure_limits([exact], text)[0]["status"], "pass")
                too_short = {"unit": unit, "min": count + 1, "max": count + 2}
                self.assertEqual(handoff.measure_limits([too_short], text)[0]["status"], "fail")

    def test_invalid_minima_and_ignored_fields_cannot_pass(self):
        for minimum in (-1, True, "2", 1.5, 4, None):
            with self.subTest(minimum=minimum), self.assertRaises(ValueError):
                handoff.measure_limits([{"unit": "words", "min": minimum, "max": 3}], "one")
        for extra in ({"minimum": 3}, {"start": "ignored"}, {"max_words": 2}):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                handoff.measure_limits([{"unit": "words", "max": 5, **extra}], "one")
        self.assertEqual(handoff.measure_limits([{"unit": "words", "min": 0, "max": 0}], "")[0]
                         ["status"], "pass")

    def record(self):
        return {"draft": {"path": "draft.md", "sha256": "current"},
                "checks": {name: {"status": "passed", "sha256": "current",
                                  **({"mode": "self"} if name in handoff.REVIEWER_CHECKS else {})}
                           for name in handoff.CHECKS},
                "independent_required": [], "blockers": []}

    def test_checked_output_preserves_exact_bytes_and_withholds_overlong_text(self):
        source = self.tmp / "draft.txt"
        payload = "é𝑥\r\nsecond word  ".encode("utf-8")
        source.write_bytes(payload)
        command = [sys.executable, str(ROOT / "skills/sopa/scripts/check_handoff.py"),
                   "--text", str(source), "--emit-checked-text"]
        accepted = subprocess.run(command + ["--max-words", "3"], capture_output=True)
        self.assertEqual(accepted.returncode, 0)
        self.assertEqual(accepted.stdout, payload)
        report = json.loads(accepted.stderr)
        self.assertEqual(report["sha256"], hashlib.sha256(accepted.stdout).hexdigest())
        self.assertEqual(report["status"], "pass")
        rejected = subprocess.run(command + ["--max-words", "2"], capture_output=True)
        self.assertEqual(rejected.returncode, 1)
        self.assertEqual(rejected.stdout, b"")
        self.assertEqual(json.loads(rejected.stderr)["status"], "fail")
        self.assertEqual(source.read_bytes(), payload)

    def test_checked_output_emits_measured_snapshot_if_source_changes(self):
        source = self.tmp / "draft.txt"
        source.write_bytes(b"reviewed text")
        measure = handoff.measure_limits
        def mutate_after_read(limits, text):
            source.write_bytes(b"changed after the read and over the cap")
            return measure(limits, text)
        output = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
        with mock.patch.object(sys, "argv", ["check_handoff.py", "--text", str(source),
                                            "--max-words", "2", "--emit-checked-text"]), \
                mock.patch.object(sys, "stdout", output), \
                mock.patch.object(sys, "stderr", io.StringIO()), \
                mock.patch.object(handoff, "measure_limits", side_effect=mutate_after_read):
            status = handoff.main()
        self.assertEqual(status, 0)
        self.assertEqual(output.buffer.getvalue(), b"reviewed text")
        self.assertNotEqual(output.buffer.getvalue(), source.read_bytes())

    def test_checked_output_withholds_unverified_fields_and_invalid_inputs(self):
        source = self.tmp / "draft.txt"
        source.write_text("<body>one</body><body>two</body>")
        limits = self.tmp / "limits.json"
        limits.write_text(json.dumps([{"unit": "words", "max": 10,
                                      "scope": "between", "start": "<body>",
                                      "end": "</body>"}]))
        command = [sys.executable, str(ROOT / "skills/sopa/scripts/check_handoff.py"),
                   "--text", str(source), "--emit-checked-text"]
        result = subprocess.run(command + ["--limits", str(limits)], capture_output=True)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, b"")
        self.assertEqual(json.loads(result.stderr)["status"], "unverified")
        source.write_bytes(b"\xff")
        invalid = subprocess.run(command + ["--max-words", "5"], capture_output=True)
        self.assertEqual(invalid.returncode, 1)
        self.assertEqual(invalid.stdout, b"")
        misuse = subprocess.run(command[:2] + ["handoff.json", "--emit-checked-text"],
                                capture_output=True)
        self.assertEqual(misuse.returncode, 2)
        self.assertEqual(misuse.stdout, b"")

    def test_text_cli_counts_exact_bytes_and_never_claims_editorial_readiness(self):
        source = self.tmp / "draft.txt"
        source.write_bytes("é𝑥\r\n".encode("utf-8"))
        command = [sys.executable, str(ROOT / "skills/sopa/scripts/check_handoff.py"),
                   "--text", str(source)]
        passed = subprocess.run(command + ["--max-words", "1"], capture_output=True, text=True)
        self.assertEqual(passed.returncode, 0)
        report = json.loads(passed.stdout)
        self.assertEqual(report["status"], "pass")
        self.assertEqual(report["sha256"], hashlib.sha256(source.read_bytes()).hexdigest())
        limits = self.tmp / "limits.json"
        limits.write_text(json.dumps([{"unit": "words", "max": 1},
                                     {"unit": "utf8_bytes", "max": 7}]))
        failed = subprocess.run(command + ["--limits", str(limits)], capture_output=True, text=True)
        self.assertEqual(failed.returncode, 1)
        self.assertEqual([r["count"] for r in json.loads(failed.stdout)["length_checks"]], [1, 8])
        for value in ([], [{"unit": "words", "max": -1}],
                      [{"unit": "words", "max": 1, "scope": "after", "start": "missing"}]):
            limits.write_text(json.dumps(value))
            result = subprocess.run(command + ["--limits", str(limits)], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
        for extra in ([], ["--max-words", "-1"], [str(self.tmp / "record.json"), "--max-words", "1"]):
            result = subprocess.run(command + extra, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
        source.write_bytes(b"\xff")
        result = subprocess.run(command + ["--max-words", "1"], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)

    def test_changed_draft_invalidates_prior_reviews(self):
        record = self.record()
        self.assertEqual(handoff.evaluate(record, {"draft": "current"})["status"], "ready_for_author_review")
        result = handoff.evaluate(record, {"draft": "changed"})
        self.assertEqual(result["status"], "pending")
        self.assertTrue(any("current draft" in issue for issue in result["issues"]))

    def tracked_source_record(self):
        record = self.record()
        draft = self.tmp / "draft.md"
        draft.write_text("A supported statement.")
        digest = hashlib.sha256(draft.read_bytes()).hexdigest()
        record["draft"]["sha256"] = digest
        for check in record["checks"].values():
            check.update(sha256=digest, source_sha256={})
        record["sources"] = {}
        for name, text in (("brief", b"Limit: 200 words."),
                           ("account", b"Original evidence.\xff")):
            path = self.tmp / (name + ".txt")
            path.write_bytes(text)
            record["sources"][name] = {
                "path": path.name, "sha256": hashlib.sha256(text).hexdigest()}
        record["checks"]["evidence"]["source_sha256"] = {
            "account": record["sources"]["account"]["sha256"]}
        record["checks"]["requirements"]["source_sha256"] = {
            "brief": record["sources"]["brief"]["sha256"]}
        return record

    def test_source_only_change_and_registry_refresh_leave_reviews_stale(self):
        record = self.tracked_source_record()
        path = self.tmp / "handoff.json"
        def inspect():
            path.write_text(json.dumps(record))
            return handoff.inspect_record(path)
        self.assertEqual(inspect()["status"], "ready_for_author_review")
        (self.tmp / "account.txt").write_bytes(b"Corrected evidence.")
        report = inspect()
        self.assertEqual(report["status"], "pending")
        self.assertIn("source account: missing or stale file hash", report["issues"])
        digest = report["source_hashes"]["account"]
        record["sources"]["account"]["sha256"] = digest
        report = inspect()
        self.assertEqual(report["issues"],
                         ["evidence: review does not cover current source account"])
        record["checks"]["evidence"]["source_sha256"]["account"] = digest
        self.assertEqual(inspect()["status"], "ready_for_author_review")
        self.assertEqual(inspect()["source_tracking"], "declared")

    def test_changed_call_keeps_export_check_stale_after_text_reviews_refresh(self):
        record = self.tracked_source_record()
        artifact = self.tmp / "export.pdf"
        artifact.write_bytes(b"Synthetic export bytes")
        digest = hashlib.sha256(artifact.read_bytes()).hexdigest()
        record["artifact"] = {"path": artifact.name, "sha256": digest,
                              "draft_sha256": record["draft"]["sha256"]}
        record["checks"]["artifact"] = {
            "status": "passed", "sha256": digest,
            "source_sha256": dict(record["checks"]["requirements"]["source_sha256"])}
        path = self.tmp / "handoff.json"
        path.write_text(json.dumps(record))
        self.assertEqual(handoff.inspect_record(path)["status"], "ready_for_author_review")
        (self.tmp / "brief.txt").write_bytes(b"Revised layout requirement.")
        digest = hashlib.sha256((self.tmp / "brief.txt").read_bytes()).hexdigest()
        record["sources"]["brief"]["sha256"] = digest
        record["checks"]["requirements"]["source_sha256"]["brief"] = digest
        path.write_text(json.dumps(record))
        self.assertEqual(handoff.inspect_record(path)["issues"],
                         ["artifact: review does not cover current source brief"])
        record["checks"]["artifact"]["source_sha256"]["brief"] = digest
        path.write_text(json.dumps(record))
        self.assertEqual(handoff.inspect_record(path)["status"], "ready_for_author_review")

    def test_source_declarations_cannot_silently_drop_review_dependencies(self):
        record = self.tracked_source_record()
        current = {"draft": record["draft"]["sha256"], "sources": {
            name: item["sha256"] for name, item in record["sources"].items()}}
        del record["sources"]["account"]
        self.assertEqual(handoff.evaluate(record, current)["status"], "pending")
        for bad in (None, [], "account"):
            record = self.tracked_source_record()
            record["checks"]["evidence"]["source_sha256"] = bad
            with self.subTest(bad=bad):
                self.assertIn("evidence: source dependencies are not recorded",
                              handoff.evaluate(record, current)["issues"])
        del record["checks"]["evidence"]["source_sha256"]
        self.assertEqual(handoff.evaluate(record, current)["status"], "pending")
        self.assertEqual(handoff.evaluate(self.record(), {"draft": "current"})
                         ["source_tracking"], "not_declared")

    def test_source_paths_and_missing_files_fail_closed_through_cli(self):
        folder = self.tmp / "case"
        folder.mkdir()
        (folder / "draft.md").write_text("draft")
        outside = self.tmp / "outside.txt"
        outside.write_text("outside")
        (folder / "link.txt").symlink_to(outside)
        path = folder / "handoff.json"
        command = [sys.executable, str(ROOT / "skills/sopa/scripts/check_handoff.py"), str(path)]
        for target in ("../outside.txt", "link.txt", str(outside), "missing.txt"):
            record = self.record()
            record["sources"] = {"account": {"path": target, "sha256": "old"}}
            path.write_text(json.dumps(record))
            result = subprocess.run(command, capture_output=True, text=True)
            with self.subTest(target=target):
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
                self.assertIn("Handoff check failed", result.stderr)

    def test_file_handoff_checks_each_cap_even_after_reviews_are_refreshed(self):
        source = self.tmp / "draft.md"
        record_path = self.tmp / "handoff.json"
        record = self.record()
        record["length_limits"] = [
            {"unit": "words", "min": 1, "max": 2, "scope": "between", "start": "<body>", "end": "</body>"},
            {"unit": "characters", "max": 2, "scope": "after", "start": "<note>"}]
        def write(text):
            source.write_text(text, encoding="utf-8")
            digest = hashlib.sha256(source.read_bytes()).hexdigest()
            record["draft"]["sha256"] = digest
            for check in record["checks"].values():
                check["sha256"] = digest
            record_path.write_text(json.dumps(record))
            return handoff.inspect_record(record_path)
        self.assertEqual(write("<body>one two</body><note>sí")["status"], "ready_for_author_review")
        self.assertEqual(write("<body></body><note>sí")["status"], "pending")
        report = write("<body>one two three</body><note>sí ")
        self.assertEqual(report["status"], "pending")
        self.assertEqual([c["count"] for c in report["length_checks"]], [3, 3])
        self.assertEqual([c["status"] for c in report["length_checks"]], ["fail", "fail"])
        self.assertEqual(write("<body>one</body><body>two</body><note>sí")["length_checks"][0]
                         ["status"], "unverified")
        self.assertEqual(handoff.evaluate(record, {"draft": record["draft"]["sha256"]})
                         ["status"], "pending")

    def test_malformed_length_declarations_cannot_pass(self):
        for limits in ({}, [{"max": True, "unit": "words"}], [{"max": -1, "unit": "words"}],
                       [{"max": 3, "unit": "tokens"}],
                       [{"max": 3, "unit": []}],
                       [{"max": 3, "unit": "words", "scope": "after", "start": ""}]):
            with self.subTest(limits=limits), self.assertRaises(ValueError):
                handoff.measure_limits(limits, "text")

    def test_file_handoff_distinguishes_unicode_units_and_preserves_crlf(self):
        record = self.record()
        source = self.tmp / "draft.md"
        source.write_bytes("<body>é𝑥\r\n</body>".encode("utf-8"))
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        record["draft"]["sha256"] = digest
        for check in record["checks"].values():
            check["sha256"] = digest
        record["length_limits"] = [
            {"unit": unit, "max": maximum, "scope": "between",
             "start": "<body>", "end": "</body>"}
            for unit, maximum in [("words", 1), ("characters", 4),
                                  ("utf16_units", 4), ("utf8_bytes", 7)]]
        record_path = self.tmp / "handoff.json"
        record_path.write_text(json.dumps(record))
        report = handoff.inspect_record(record_path)
        self.assertEqual(report["status"], "pending")
        self.assertEqual([r["count"] for r in report["length_checks"]], [1, 4, 5, 8])
        self.assertEqual([r["status"] for r in report["length_checks"]],
                         ["pass", "pass", "fail", "fail"])
        record["length_limits"][2]["max"] = 5
        record["length_limits"][3]["max"] = 8
        record_path.write_text(json.dumps(record))
        self.assertEqual(handoff.inspect_record(record_path)["status"], "ready_for_author_review")

    def test_unicode_counting_does_not_normalize_combining_marks_or_guess_bytes(self):
        limits = [{"unit": unit, "max": 10}
                  for unit in ("characters", "utf16_units", "utf8_bytes")]
        self.assertEqual([r["count"] for r in handoff.measure_limits(limits, "é")], [1, 1, 2])
        self.assertEqual([r["count"] for r in handoff.measure_limits(limits, "e\u0301")], [2, 2, 3])
        with self.assertRaises(ValueError):
            handoff.measure_limits([{"unit": "bytes", "max": 10}], "é")

    def test_ambiguous_or_overlapping_field_boundaries_keep_handoff_pending(self):
        record = self.record()
        record_path = self.tmp / "handoff.json"
        source = self.tmp / "draft.md"
        cases = [
            ("ABC", "between", "AB", "BC"),
            ("ababaXEND", "between", "aba", "END"),
            ("STARTXababa", "between", "START", "aba"),
            ("ababaX", "after", "aba", None),
        ]
        for text, scope, start, end in cases:
            with self.subTest(text=text, scope=scope):
                source.write_text(text, encoding="utf-8")
                digest = hashlib.sha256(source.read_bytes()).hexdigest()
                record["draft"]["sha256"] = digest
                for check in record["checks"].values():
                    check["sha256"] = digest
                record["length_limits"] = [{"unit": "words", "max": 100,
                                            "scope": scope, "start": start,
                                            **({"end": end} if end else {})}]
                record_path.write_text(json.dumps(record))
                report = handoff.inspect_record(record_path)
                self.assertEqual(report["status"], "pending")
                self.assertEqual(report["length_checks"][0]["status"], "unverified")
                self.assertIsNone(report["length_checks"][0]["count"])

    def test_adjacent_boundaries_select_an_empty_field_without_losing_whitespace(self):
        limit = {"unit": "characters", "max": 0, "scope": "between",
                 "start": "<body>", "end": "</body>"}
        self.assertEqual(handoff.measure_limits([limit], "<body></body>")[0]["count"], 0)
        self.assertEqual(handoff.measure_limits([limit], "<body></body>")[0]["status"], "pass")
        reading = handoff.measure_limits([limit], "<body> </body>")[0]
        self.assertEqual(reading["count"], 1)
        self.assertEqual(reading["status"], "fail")

    def test_mandatory_independence_requires_delegated_mode_and_identifier(self):
        record = self.record()
        record["independent_required"] = ["audience"]
        self.assertEqual(handoff.evaluate(record, {"draft": "current"})["status"], "pending")
        record["checks"]["audience"]["mode"] = "delegated"
        self.assertEqual(handoff.evaluate(record, {"draft": "current"})["status"], "pending")
        record["checks"]["audience"]["reviewer_id"] = "observed-call-1"
        self.assertEqual(handoff.evaluate(record, {"draft": "current"})["status"], "ready_for_author_review")

    def test_refreshed_text_reviews_do_not_refresh_an_old_export(self):
        record = self.record()
        record["artifact"] = {"path": "out.pdf", "sha256": "same-pdf",
                              "draft_sha256": "current"}
        record["checks"]["artifact"] = {"status": "passed", "sha256": "same-pdf"}
        self.assertEqual(handoff.evaluate(record, {"draft": "current", "artifact": "same-pdf"})
                         ["status"], "ready_for_author_review")
        record["draft"]["sha256"] = "revised"
        for name in handoff.CHECKS:
            record["checks"][name]["sha256"] = "revised"
        current = {"draft": "revised", "artifact": "same-pdf"}
        result = handoff.evaluate(record, current)
        self.assertEqual(result["status"], "pending")
        self.assertTrue(any("source" in issue for issue in result["issues"]))
        del record["artifact"]["draft_sha256"]
        self.assertEqual(handoff.evaluate(record, current)["status"], "pending")
        record["artifact"].update(sha256="new-pdf", draft_sha256="revised")
        record["checks"]["artifact"]["sha256"] = "new-pdf"
        self.assertEqual(handoff.evaluate(record, {"draft": "revised", "artifact": "new-pdf"})
                         ["status"], "ready_for_author_review")

    def test_stale_export_unresolved_blockers_and_unexplained_skips_stay_pending(self):
        for change in ("export", "blocker", "skip", "malformed"):
            record = self.record()
            if change == "export":
                record["artifact"] = {"path": "out.pdf", "sha256": "old"}
                record["checks"]["artifact"] = {"status": "passed", "sha256": "old"}
            elif change == "blocker":
                record["blockers"] = ["Unsupported result"]
            elif change == "skip":
                record["checks"]["requirements"]["status"] = "not_applicable"
            else:
                record["draft"] = 3
            with self.subTest(change=change):
                result = handoff.evaluate(record, {"draft": "current", "artifact": "new"})
                self.assertEqual(result["status"], "pending")

    def test_handoff_cannot_hash_a_parent_or_symlink_escape(self):
        folder = self.tmp / "case"
        folder.mkdir()
        outside = self.tmp / "private.txt"
        outside.write_text("private")
        (folder / "link.md").symlink_to(outside)
        for target in ("../private.txt", "link.md", str(outside)):
            record = self.record()
            record["draft"]["path"] = target
            path = folder / "handoff.json"
            path.write_text(json.dumps(record))
            with self.subTest(target=target), self.assertRaises(ValueError):
                handoff.inspect_record(path)

    def test_bounded_unicode_chunks_cover_the_source_and_detect_revision_changes(self):
        path = self.tmp / "writing.md"
        path.write_text("A reader: café.\n" * 600)
        offset, chunks = 0, []
        while offset is not None:
            part = reader.chunk("writing.md", offset, 1000, self.tmp)
            chunks.append(part)
            self.assertLessEqual(len(part["text"]), 1000)
            offset = part["next_offset"]
        self.assertEqual("".join(c["text"] for c in chunks), path.read_text())
        path.write_text("changed")
        self.assertNotEqual(chunks[0]["source_sha256"], reader.chunk("writing.md", root=self.tmp)["source_sha256"])

    def test_reference_reader_rejects_escape_and_unbounded_or_invalid_ranges(self):
        (self.tmp / "writing.md").write_text("source")
        for name, offset, limit in (("../outside.md", 0, 5), ("writing.md", 0, 3501),
                                    ("writing.md", -1, 5), ("writing.md", 20, 5)):
            with self.subTest(name=name, offset=offset, limit=limit), self.assertRaises(ValueError):
                reader.chunk(name, offset, limit, self.tmp)
