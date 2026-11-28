"""Test distribution boundaries and independent skill portability, not prose quality."""

import json
import posixpath
import subprocess
import shutil
import sys
import unittest
import zipfile
from pathlib import PurePosixPath

from support import ROOT, TempDirTestCase
import build_packages
from lib.markdown import local_links

MARKER = "SYNTHETIC_PRIVATE_CONTENT_DO_NOT_PACKAGE"


def contents(path):
    with zipfile.ZipFile(path) as archive:
        return {name: archive.read(name) for name in archive.namelist()}


class DistributionTests(TempDirTestCase):
    def setUp(self):
        super().setUp()
        self.output = self.tmp / "dist"
        *self.skills, self.plugin = build_packages.build(ROOT, self.output)

    def test_standalone_skills_are_self_contained(self):
        for path in self.skills:
            files = contents(path)
            with self.subTest(archive=path.name):
                self.assertEqual(sum(name.endswith("/SKILL.md") for name in files), 1)
                for name, data in files.items():
                    self.assertNotIn("..", PurePosixPath(name).parts)
                    self.assertFalse(name.startswith("/"))
                    if name.endswith(".md"):
                        for target in local_links(data.decode()):
                            resolved = posixpath.normpath(str(PurePosixPath(name).parent / target))
                            self.assertTrue(resolved in files, (name, target))

    def test_standalone_readers_run_without_sibling_skill(self):
        for archive in self.skills:
            destination = self.tmp / archive.stem
            with zipfile.ZipFile(archive) as bundle:
                bundle.extractall(destination)
            script = next(destination.glob("*/scripts/read_reference.py"))
            result = subprocess.run(["python3", str(script), "workflow.md", "--limit", "80"],
                                    check=True, capture_output=True, text=True)
            record = json.loads(result.stdout)
            self.assertEqual(record["offset"], 0)
            self.assertEqual(record["next_offset"], 80)

    def test_plugin_ships_the_shared_core_and_every_reference(self):
        files = contents(self.plugin)
        manifest = json.loads(files[".codex-plugin/plugin.json"])
        expected = {"plugin.json", manifest["interface"]["composerIcon"].removeprefix("./")}
        expected |= {path.relative_to(ROOT).as_posix()
                     for path in (ROOT / "skills").rglob("*.md") if path.name != "private.md"}
        self.assertLessEqual(expected, set(files))
        self.assertFalse(any(name.startswith(("agents/", "adapters/", "hooks/", "docs/")) for name in files))

    def test_editorial_cli_runs_from_every_distribution_without_dependencies(self):
        requests = {
            "constraints": {"text": "Approval pending.", "limits": [{"unit": "words", "max": 2}]},
            "compare": {"original": "Pending.", "revision": "Pending."},
            "leads": {"text": "Pending.", "destination": "plain"},
            "anchors": {"texts": {"draft": "Pending."},
                        "anchors": [{"id": "a", "text": "draft", "quote": "Pending."}]},
            "coverage": {"texts": {"draft": "Pending."},
                         "anchors": [{"id": "a", "text": "draft", "quote": "Pending."}],
                         "subjects": [{"id": "s", "description": "State status"}],
                         "assessments": [{"subject": "s", "status": "addressed",
                                          "reason": "Names status", "anchor_ids": ["a"]}]},
        }
        distributions = []
        for archive in (*self.skills, self.plugin):
            destination = self.tmp / (archive.stem + "-editorial")
            with zipfile.ZipFile(archive) as bundle:
                bundle.extractall(destination)
            distributions.extend(destination.rglob("editorial.py"))
        distributions.extend(build_packages.build_release_tree(ROOT, self.output).rglob("editorial.py"))
        self.assertEqual(len(distributions), 4)
        for script in distributions:
            before = {str(p): p.read_bytes() for p in script.parent.rglob("*") if p.is_file()}
            for command, request in requests.items():
                process = subprocess.run([sys.executable, "-S", "-B", str(script), command],
                                         input=json.dumps(request), capture_output=True,
                                         text=True, cwd=self.tmp)
                with self.subTest(script=script, command=command):
                    self.assertEqual(process.returncode, 0, process.stderr)
                    self.assertEqual(json.loads(process.stdout)["status"], "complete")
                    self.assertEqual(before, {str(p): p.read_bytes() for p in script.parent.rglob("*") if p.is_file()})

    def test_archives_are_reproducible(self):
        first = {path.name: path.read_bytes() for path in (*self.skills, self.plugin)}
        for path in build_packages.build(ROOT, self.output):
            self.assertEqual(first[path.name], path.read_bytes())

    def test_unlinked_and_private_files_are_excluded(self):
        source = self.tmp / "source"
        for relative in ("skills", "assets", "plugin.json", ".codex-plugin"):
            origin = ROOT / relative
            (shutil.copytree if origin.is_dir() else shutil.copy)(origin, source / relative)
        for relative in ("private-case.md", "skills/sopa/private.md", "skills/sopa/references/private.md"):
            (source / relative).write_text(MARKER)
        for path in build_packages.build(source, self.tmp / "private-test"):
            self.assertFalse(any(MARKER.encode() in data for data in contents(path).values()))


if __name__ == "__main__":
    unittest.main()
