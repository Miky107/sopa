"""Shared test scaffolding: puts scripts/ on the import path and provides temp-dir helpers."""

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


class TempDirTestCase(unittest.TestCase):
    """Gives each test a fresh `self.tmp` directory that is removed afterwards."""

    def setUp(self):
        self.tmp = Path(self.enterContext(tempfile.TemporaryDirectory()))

    def write_json(self, relative, value):
        path = self.tmp / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value))
        return path

    def copy_repo(self, name="sopa"):
        """Copy the source tree (no build output) so tests may mutate it freely."""
        destination = self.tmp / name
        shutil.copytree(ROOT, destination, ignore=shutil.ignore_patterns(
            ".git", "dist", "__pycache__", "*.pyc"))
        return destination
