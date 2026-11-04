"""Check installable catalog roots and reject incomplete or escaping entries."""

import json
import unittest

from support import TempDirTestCase
import validate_package

CATALOGS = {"claude": ".claude-plugin/marketplace.json", "codex": ".agents/plugins/marketplace.json"}


def local_source(host, path):
    return path if host == "claude" else {"source": "local", "path": path}


class MarketplaceTests(TempDirTestCase):
    def setUp(self):
        super().setUp()
        self.root = self.copy_repo()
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

    def test_both_hosts_install_source_without_generated_files(self):
        self.assertFalse((self.root / "dist").exists())
        self.assertEqual(self.errors(), [])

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


if __name__ == "__main__":
    unittest.main()
