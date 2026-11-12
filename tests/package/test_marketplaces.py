"""Check the release tree's catalogs, the default-branch pointer and release decisions."""

import json
import unittest

from support import ROOT, TempDirTestCase
import build_packages
import check_release
import validate_package

CATALOGS = {"claude": build_packages.CLAUDE_CATALOG, "codex": build_packages.CODEX_CATALOG}
MARKER = "SYNTHETIC_PRIVATE_CONTENT_DO_NOT_PACKAGE"


def local_source(host, path):
    return path if host == "claude" else {"source": "local", "path": path}


def files(tree):
    return {path.relative_to(tree).as_posix() for path in tree.rglob("*") if path.is_file()}


class ReleaseTreeTests(TempDirTestCase):
    def setUp(self):
        super().setUp()
        self.root = build_packages.build_release_tree(ROOT, self.tmp)
        self.manifest = json.loads((self.root / "plugin.json").read_text())

    def errors(self, host=None, **entry):
        """Validate after overriding fields of one host's plugin entry."""
        path = self.root / CATALOGS.get(host, CATALOGS["claude"])
        original = path.read_text()
        catalog = json.loads(original)
        catalog["plugins"][0].update(entry)
        path.write_text(json.dumps(catalog))
        try:
            return validate_package.validate_marketplaces(self.root, self.manifest)
        finally:
            path.write_text(original)

    def test_both_hosts_install_the_tree_root(self):
        self.assertEqual(self.errors(), [])

    def test_tree_holds_the_runtime_and_nothing_else(self):
        shipped = files(self.root)
        self.assertLessEqual(
            {"plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json",
             "skills/sopa/SKILL.md", "skills/sopa-review/SKILL.md", *CATALOGS.values()},
            shipped,
        )
        for pattern in build_packages.NATIVE_AGENTS:
            self.assertLessEqual({path.relative_to(ROOT).as_posix() for path in ROOT.glob(pattern)}, shipped)
        self.assertFalse(any(
            name.startswith(("docs/", "evals/", "tests/", "scripts/", ".github/")) or "__pycache__" in name
            for name in shipped
        ))

    def test_tree_is_rebuilt_from_scratch(self):
        (self.root / "stale.md").write_text(MARKER)
        before = {name: (self.root / name).read_bytes() for name in files(self.root) - {"stale.md"}}
        rebuilt = build_packages.build_release_tree(ROOT, self.tmp)
        self.assertEqual(before, {name: (rebuilt / name).read_bytes() for name in files(rebuilt)})

    def test_rejects_invalid_catalog_entries(self):
        unavailable = {"installation": "NOT_AVAILABLE", "authentication": "ON_INSTALL"}
        cases = (
            ("claude", {"source": local_source("claude", "./../outside")}, "traversal"),
            ("codex", {"source": local_source("codex", "./../outside")}, "traversal"),
            ("claude", {"name": "different-plugin"}, "matching plugin"),
            ("codex", {"policy": unavailable}, "discovery policy"),
        )
        for host, entry, expected in cases:
            with self.subTest(host=host, entry=entry):
                self.assertTrue(any(expected in error for error in self.errors(host, **entry)))

    def test_rejects_missing_shared_references(self):
        next((self.root / "skills/sopa/references").glob("*.md")).unlink()
        self.assertTrue(any("Missing marketplace resource" in error for error in self.errors()))


class SourceCatalogTests(TempDirTestCase):
    def setUp(self):
        super().setUp()
        self.root = self.copy_repo()
        self.manifest = json.loads((self.root / "plugin.json").read_text())

    def errors(self):
        return validate_package.validate_source_catalog(self.root, self.manifest)

    def test_default_branch_points_at_the_release_branch(self):
        self.assertEqual(self.errors(), [])

    def test_rejects_installing_the_default_branch(self):
        path = self.root / CATALOGS["claude"]
        catalog = json.loads(path.read_text())
        for source in ("./", {"source": "github", "repo": "Miky107/sopa"},
                       {"source": "github", "repo": "Miky107/sopa", "ref": "main"}):
            with self.subTest(source=source):
                catalog["plugins"][0]["source"] = source
                path.write_text(json.dumps(catalog))
                self.assertTrue(any("marketplace branch" in error for error in self.errors()))

    def test_rejects_a_catalog_version_behind_the_manifests(self):
        path = self.root / CATALOGS["claude"]
        catalog = json.loads(path.read_text())
        catalog["plugins"][0]["version"] = "0.0.1"
        path.write_text(json.dumps(catalog))
        self.assertTrue(any("version differs" in error for error in self.errors()))

    def test_rejects_a_committed_generated_catalog(self):
        self.write_json(f"sopa/{CATALOGS['codex']}", {})
        self.assertTrue(any("must not be committed" in error for error in self.errors()))


class ReleaseDecisionTests(unittest.TestCase):
    def test_untagged_version_is_released_once(self):
        self.assertEqual(check_release.decide(tagged=False, changed=False), "release")
        self.assertEqual(check_release.decide(tagged=True, changed=False), "released")

    def test_runtime_change_under_a_tagged_version_is_drift(self):
        self.assertEqual(check_release.decide(tagged=True, changed=True), "drift")

    def test_tag_follows_the_manifest_version(self):
        version = json.loads((ROOT / "plugin.json").read_text())["version"]
        self.assertEqual(check_release.release_tag(ROOT), f"v{version}")

    def test_runtime_paths_cover_the_release_tree(self):
        tree = build_packages.release_files(ROOT)
        generated = set(CATALOGS.values())
        uncovered = [
            name for name in tree
            if name not in generated
            and not any(name == path or name.startswith(path + "/") for path in check_release.RUNTIME_PATHS)
        ]
        self.assertEqual(uncovered, [])


if __name__ == "__main__":
    unittest.main()
