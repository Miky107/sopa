"""Check installable catalog roots and reject incomplete or escaping entries."""

import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_package", ROOT / "scripts/validate_package.py")
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class MarketplaceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "sopa"
        # Copy source rather than generated archives: neither host needs a build.
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(
            ".git", "dist", "__pycache__", "*.pyc"))
        self.manifest = json.loads((self.root / "plugin.json").read_text())

    def mutate(self, host, change):
        name = ".claude-plugin/marketplace.json" if host == "claude" else ".agents/plugins/marketplace.json"
        path = self.root / name
        value = json.loads(path.read_text())
        change(value)
        path.write_text(json.dumps(value))

    def test_both_hosts_install_source_without_generated_files(self):
        self.assertFalse((self.root / "dist").exists())
        self.assertEqual(VALIDATOR.validate_marketplaces(self.root, self.manifest), [])

    def test_rejects_sources_outside_the_marketplace(self):
        for host in ("claude", "codex"):
            with self.subTest(host=host):
                source = "./../outside" if host == "claude" else {"source": "local", "path": "./../outside"}
                self.mutate(host, lambda c: c["plugins"][0].update(source=source))
                self.assertTrue(any("traversal" in e or "escapes root" in e for e in
                    VALIDATOR.validate_marketplaces(self.root, self.manifest)))
                original = "./" if host == "claude" else {"source": "local", "path": "./"}
                self.mutate(host, lambda c: c["plugins"][0].update(source=original))

    def test_rejects_a_mismatched_install_name(self):
        self.mutate("claude", lambda c: c["plugins"][0].update(name="different-plugin"))
        self.assertTrue(any("matching plugin" in e for e in
            VALIDATOR.validate_marketplaces(self.root, self.manifest)))

    def test_rejects_missing_shared_references(self):
        (self.root / "skills/sopa/references/review.md").unlink()
        self.assertTrue(any("Missing marketplace resource" in e for e in
            VALIDATOR.validate_marketplaces(self.root, self.manifest)))

    def test_rejects_an_unavailable_codex_entry(self):
        self.mutate("codex", lambda c: c["plugins"][0].update(
            policy={"installation": "NOT_AVAILABLE", "authentication": "ON_INSTALL"}))
        self.assertTrue(any("discovery policy" in e for e in
            VALIDATOR.validate_marketplaces(self.root, self.manifest)))


if __name__ == "__main__":
    unittest.main()
