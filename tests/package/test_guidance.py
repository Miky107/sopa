"""Guard the AI-writing-sign guidance that drafting and review rely on."""

import support  # noqa: F401
import unittest

from support import ROOT


def read(path):
    return " ".join((ROOT / path).read_text(encoding="utf-8").split())


class AiSignGuidanceTests(unittest.TestCase):
    def test_patterns_cover_current_wikipedia_signs_without_a_blacklist(self):
        text = read("skills/sopa/references/patterns.md")
        for marker in ("serves as", "associated with", "not widely documented",
                       "rather than", "featured in", "Despite these challenges",
                       "bold", "synonym", "preserved", "Never flag"):
            with self.subTest(marker=marker):
                self.assertIn(marker.lower(), text.lower())
        self.assertIn("phrase blacklist", text)

    def test_drafting_and_review_apply_the_check_to_sopas_own_output(self):
        for path, marker in (
                ("skills/sopa/SKILL.md", "stock phrasing"),
                ("skills/sopa/references/writing.md", "stock phrasing"),
                ("agents/sopa-skeptical-reader.md", "any subject"),
                ("adapters/codex/agents/sopa-skeptical-reader.toml", "any subject"),
                ("skills/sopa-review/SKILL.md", "stock phrasing"),
                ("skills/sopa/references/editorial-tools.md", "## leads")):
            with self.subTest(path=path):
                self.assertIn(marker, read(path))
