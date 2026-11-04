"""Evidence retention tests independent of any provider."""

import support  # noqa: F401  (puts scripts/ on sys.path before script imports)

import contextlib
import io
import unittest

from lib.evals import archive as evals_archive
from lib.common import read_json
import run_evals
from lib.evals.records import digest_json
from support import TempDirTestCase


class ArchiveTests(TempDirTestCase):
    def test_full_archive_preserves_invalid_evidence_and_source_bytes(self):
        self.write_json("manifest.json", {"cases": ["packet:X1"]})
        target = self.write_json("responses/sopa/packet_X1.json",
                                 {"key": "packet:X1", "is_error": True, "response": "limit"})
        before = target.read_bytes()
        record = evals_archive.archive_run(self.tmp, full=True)
        self.assertEqual(record["audit"]["coverage"]["subject_error"], 1)
        self.assertEqual(record["audit"]["rows"][0]["subjects"]["baseline"], "not_run")
        saved = record["files"]["responses/sopa/packet_X1.json"]
        self.assertTrue(saved["record"]["is_error"])
        self.assertEqual(len(saved["sha256"]), 64)
        self.assertEqual(target.read_bytes(), before)
        self.assertFalse((self.tmp / "summary.json").exists())

    def test_absent_manifest_is_not_an_empty_success(self):
        with self.assertRaises(ValueError):
            evals_archive.archive_run(self.tmp)

    def test_full_archive_rejects_tampered_runtime(self):
        (self.tmp / "runtime").mkdir()
        (self.tmp / "runtime" / "SKILL.md").write_text("changed")
        self.write_json("cases.json", {"items": []})
        self.write_json("manifest.json", {"schema_version": 2, "cases": [],
                                          "cases_sha256": digest_json([]), "runtime_sha256": "old"})
        with self.assertRaisesRegex(ValueError, "Runtime snapshot"):
            evals_archive.archive_run(self.tmp, full=True)

    def test_archive_subcommand_writes_once_and_never_overwrites(self):
        source = self.tmp / "run"
        self.write_json("run/manifest.json", {"cases": []})
        command = ["archive", str(source), "--output", str(self.tmp / "archive.json")]
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(run_evals.main(command), 0)
        self.assertEqual(read_json(self.tmp / "archive.json")["runs"][0]["run"], "run")
        with self.assertRaises(FileExistsError):
            run_evals.main(command)

    def test_compressed_archive_is_lossless_and_cannot_overwrite_evidence(self):
        import gzip
        source = self.tmp / "run"
        self.write_json("run/manifest.json", {"cases": []})
        target = self.tmp / "archive.json.gz"
        command = ["archive", str(source), "--output", str(target)]
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(run_evals.main(command), 0)
        self.assertEqual(read_json(target)["runs"][0]["run"], "run")
        self.assertTrue(gzip.decompress(target.read_bytes()).endswith(b"\n"))
        with self.assertRaises(FileExistsError):
            run_evals.main(command)


if __name__ == "__main__":
    unittest.main()
