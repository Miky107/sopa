#!/usr/bin/env python3
"""Offline structural checks. No applicant files or external services are read."""

import json
from pathlib import Path
import re
import sys
import tomllib


ROOT = Path(__file__).resolve().parents[1]


def validate_marketplaces(root, manifest):
    """Check that both host catalogs install the complete plugin from this repo."""
    errors = []
    for relative, host in (
        (".claude-plugin/marketplace.json", "claude"),
        (".agents/plugins/marketplace.json", "codex"),
    ):
        try:
            catalog = json.loads((root / relative).read_text())
            if catalog.get("name") != manifest["name"]:
                errors.append(f"Marketplace name differs: {relative}")
            entries = catalog.get("plugins", [])
            if len(entries) != 1 or entries[0].get("name") != manifest["name"]:
                errors.append(f"Expected one matching plugin entry: {relative}")
                continue
            entry = entries[0]
            source = entry.get("source")
            path = source if isinstance(source, str) else source.get("path") if isinstance(source, dict) and source.get("source") == "local" else None
            if not isinstance(path, str) or not path.startswith("./"):
                errors.append(f"Expected a bundled local plugin source: {relative}")
                continue
            if ".." in Path(path).parts:
                errors.append(f"Marketplace source contains parent traversal: {relative}")
                continue
            destination = (root / path).resolve()
            if not destination.is_relative_to(root.resolve()):
                errors.append(f"Marketplace source escapes root: {relative}")
                continue
            # Both catalogs should reuse the source tree, without another build.
            if destination != root.resolve():
                errors.append(f"Marketplace must install the repository root: {relative}")
            required = ("plugin.json", ".codex-plugin/plugin.json",
                        ".claude-plugin/plugin.json", "assets/sopa.svg",
                        "skills/sopa/SKILL.md", "skills/sopa-review/SKILL.md",
                        "skills/sopa/references/review.md")
            for target in required:
                if not (destination / target).is_file():
                    errors.append(f"Missing marketplace resource: {relative} -> {target}")
            if host == "codex" and (entry.get("category") != "Productivity" or
                    entry.get("policy") != {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}):
                errors.append(f"Invalid Codex discovery policy: {relative}")
            if host == "claude" and catalog.get("owner") != manifest["author"]:
                errors.append(f"Marketplace publisher differs: {relative}")
        except (OSError, ValueError, KeyError, TypeError) as exc:
            errors.append(f"{relative}: {exc}")
    return errors


def validate():
    errors = []
    manifests = []
    for relative in ("plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
        try:
            manifests.append(json.loads((ROOT / relative).read_text()))
        except (OSError, ValueError) as exc:
            errors.append(f"{relative}: {exc}")
    if len(manifests) == 3:
        for key in ("name", "version", "description", "author", "repository"):
            if any(not m.get(key) for m in manifests):
                errors.append(f"Missing manifest metadata: {key}")
        for key in ("name", "version", "author", "repository"):
            if any(m.get(key) != manifests[0].get(key) for m in manifests[1:]):
                errors.append(f"Manifest metadata differs: {key}")
        if manifests[2].get("skills") != "./skills/":
            errors.append("Codex manifest must point to shared skills")
        errors.extend(validate_marketplaces(ROOT, manifests[0]))

    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
    if len(skills) != 2:
        errors.append("Expected both sopa and sopa-review skills")
    for path in skills:
        content = path.read_text()
        match = re.match(r"\A---\n(.*?)\n---\n", content, re.S)
        if not match:
            errors.append(f"Missing frontmatter: {path.relative_to(ROOT)}")
            continue
        fields = dict(re.findall(r"^(name|description): (.+)$", match[1], re.M))
        if fields.get("name") != path.parent.name or not fields.get("description"):
            errors.append(f"Invalid skill identity: {path.relative_to(ROOT)}")

    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", path.read_text()):
            if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                continue
            destination = (path.parent / target.split("#", 1)[0]).resolve()
            if not destination.is_relative_to(ROOT) or not destination.exists():
                errors.append(f"Broken/escaping link: {path.relative_to(ROOT)} -> {target}")

    claude_agents = {p.stem for p in (ROOT / "agents").glob("*.md")}
    codex_agents = set()
    for path in (ROOT / "adapters/codex/agents").glob("*.toml"):
        try:
            data = tomllib.loads(path.read_text())
            if not all(data.get(k) for k in ("name", "description", "developer_instructions")):
                errors.append(f"Missing agent fields: {path.relative_to(ROOT)}")
            if set(data) - {"name", "description", "developer_instructions"}:
                errors.append(f"Unexpected agent settings: {path.relative_to(ROOT)}")
            codex_agents.add(data.get("name"))
        except (OSError, ValueError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
    if claude_agents != codex_agents or len(claude_agents) != 3:
        errors.append("Expected matching sets of three native-agent adapters")
    for path in (ROOT / "agents").glob("*.md"):
        content = path.read_text()
        if not content.startswith(f"---\nname: {path.stem}\n") or "\ntools: " not in content:
            errors.append(f"Invalid Claude agent metadata: {path.relative_to(ROOT)}")

    return errors


if __name__ == "__main__":
    findings = validate()
    if findings:
        print("\n".join(findings), file=sys.stderr)
        sys.exit(1)
    print("Package structure OK: both marketplaces, manifests, skills, links, agents.")
