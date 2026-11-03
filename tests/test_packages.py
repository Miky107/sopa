"""Test distribution boundaries and independent skill portability, not prose quality."""

import importlib.util
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import tempfile
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_packages", ROOT / "scripts/build_packages.py")
BUILDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BUILDER)


class DistributionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.output = Path(self.temp.name) / "dist"
        self.archives = BUILDER.build(ROOT, self.output)

    def test_standalone_skills_are_self_contained(self):
        for path in self.archives[:2]:
            with self.subTest(path=path.name), zipfile.ZipFile(path) as archive:
                names = set(archive.namelist())
                for filename in names:
                    self.assertFalse(filename.startswith("/"))
                    self.assertNotIn("..", PurePosixPath(filename).parts)
                    text = archive.read(filename).decode("utf-8")
                    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
                        if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                            continue
                        destination = str(PurePosixPath(filename).parent / target.split("#", 1)[0])
                        self.assertIn(destination, names, (filename, target))
                self.assertEqual(sum(n.endswith("/SKILL.md") for n in names), 1)
                self.assertFalse(any("agents/" in n or "hooks/" in n for n in names))

    def test_archives_are_reproducible(self):
        first = {p.name: p.read_bytes() for p in self.archives}
        for path in BUILDER.build(ROOT, self.output):
            self.assertEqual(first[path.name], path.read_bytes())

    def test_unrelated_and_private_files_are_excluded(self):
        source = Path(self.temp.name) / "source"
        shutil.copytree(ROOT / "skills", source / "skills")
        (source / ".codex-plugin").mkdir()
        for name in ("plugin.json", ".codex-plugin/plugin.json"):
            shutil.copyfile(ROOT / name, source / name)
        shutil.copytree(ROOT / "assets", source / "assets")
        marker = "SYNTHETIC_PRIVATE_CONTENT_DO_NOT_PACKAGE"
        for relative in ("private-case.md", "skills/sopa/private.md", "skills/sopa/references/private.md"):
            (source / relative).write_text(marker)
        for path in BUILDER.build(source, Path(self.temp.name) / "private-test"):
            with zipfile.ZipFile(path) as archive:
                self.assertFalse(any(marker.encode() in archive.read(n) for n in archive.namelist()))

    def test_plugin_contains_shared_core_without_native_hooks_or_agents(self):
        with zipfile.ZipFile(self.archives[-1]) as archive:
            names = set(archive.namelist())
            self.assertIn("plugin.json", names)
            self.assertIn("skills/sopa/SKILL.md", names)
            self.assertIn("skills/sopa-review/SKILL.md", names)
            self.assertIn("skills/sopa/references/academic-writing.md", names)
            manifest = json.loads(archive.read(".codex-plugin/plugin.json"))
            icon = manifest["interface"]["composerIcon"].removeprefix("./")
            self.assertIn(icon, names)
            self.assertFalse(any(n.startswith(("agents/", "adapters/", "hooks/", "docs/")) for n in names))


if __name__ == "__main__":
    unittest.main()
