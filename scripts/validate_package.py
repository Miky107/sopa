#!/usr/bin/env python3
"""Offline structural checks. No applicant files or external services are read."""

import re
import sys
import tempfile
from pathlib import Path

import tomllib
from lib.common import ROOT, read_json, split_frontmatter
from lib.markdown import local_links
from build_packages import (
    CLAUDE_CATALOG,
    CLAUDE_MANIFEST,
    CODEX_CATALOG,
    CODEX_POLICY,
    PLUGIN_MANIFESTS,
    RELEASE_BRANCH,
    build_release_tree,
    plugin_paths,
)

MANIFESTS = (*PLUGIN_MANIFESTS, CLAUDE_MANIFEST)
MANIFEST_FIELDS = ("name", "version", "description", "author", "repository")
MARKETPLACES = ((CLAUDE_CATALOG, "claude"), (CODEX_CATALOG, "codex"))
GITHUB = "https://github.com/"
AGENT_FIELDS = ("name", "description", "developer_instructions")

_FIELD = re.compile(r"^(\w+): (.*)$", re.M)
_AGENT_PATH = re.compile(r"`([\w.-]+/[^`\s]+\.(?:md|toml))`")


def _rel(path):
    return path.relative_to(ROOT)


def _fields(frontmatter):
    return {
        key: value.strip().strip("\"'") for key, value in _FIELD.findall(frontmatter)
    }


# -- Marketplaces -----------------------------------------------------------


def _marketplace_errors(root, relative, host, manifest):
    catalog = read_json(root / relative)
    errors = (
        [f"Marketplace name differs: {relative}"]
        if catalog.get("name") != manifest["name"]
        else []
    )
    entries = catalog.get("plugins", [])

    if len(entries) != 1 or entries[0].get("name") != manifest["name"]:
        return [*errors, f"Expected one matching plugin entry: {relative}"]

    entry = entries[0]
    source = entry.get("source")
    path = (
        source.get("path")
        if isinstance(source, dict) and source.get("source") == "local"
        else source
    )

    if not isinstance(path, str) or not path.startswith("./"):
        return [*errors, f"Expected a bundled local plugin source: {relative}"]
    if ".." in Path(path).parts:
        return [*errors, f"Marketplace source contains parent traversal: {relative}"]

    destination = (root / path).resolve()

    if not destination.is_relative_to(root.resolve()):
        return [*errors, f"Marketplace source escapes root: {relative}"]
    if destination != root.resolve():
        errors.append(f"Marketplace must install the repository root: {relative}")

    errors += [
        f"Missing marketplace resource: {relative} -> {target}"
        for target in sorted({CLAUDE_MANIFEST, *plugin_paths(destination)})
        if not (destination / target).is_file()
    ]

    if host == "codex" and (
        entry.get("category") != "Productivity" or entry.get("policy") != CODEX_POLICY
    ):
        errors.append(f"Invalid Codex discovery policy: {relative}")
    if host == "claude" and catalog.get("owner") != manifest["author"]:
        errors.append(f"Marketplace publisher differs: {relative}")

    return errors


def validate_marketplaces(root, manifest):
    """Check that both catalogs of a release tree install the complete plugin."""
    errors = []

    for relative, host in MARKETPLACES:
        try:
            errors += _marketplace_errors(root, relative, host, manifest)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            errors.append(f"{relative}: {exc}")

    return errors


def validate_source_catalog(root, manifest):
    """The default branch only points at the release branch; it installs nothing itself."""
    errors = []

    if (root / CODEX_CATALOG).exists():
        errors.append(f"Generated catalog must not be committed: {CODEX_CATALOG}")

    try:
        catalog = read_json(root / CLAUDE_CATALOG)
    except (OSError, ValueError) as exc:
        return [*errors, f"{CLAUDE_CATALOG}: {exc}"]

    entries = catalog.get("plugins", [])
    released = {
        "source": "github",
        "repo": manifest["repository"].removeprefix(GITHUB),
        "ref": RELEASE_BRANCH,
    }

    if catalog.get("name") != manifest["name"]:
        errors.append(f"Marketplace name differs: {CLAUDE_CATALOG}")
    if catalog.get("owner") != manifest["author"]:
        errors.append(f"Marketplace publisher differs: {CLAUDE_CATALOG}")
    if len(entries) != 1 or entries[0].get("name") != manifest["name"]:
        errors.append(f"Expected one matching plugin entry: {CLAUDE_CATALOG}")
    elif entries[0].get("source") != released:
        errors.append(
            f"Catalog must install the {RELEASE_BRANCH} branch: {CLAUDE_CATALOG}"
        )
    elif entries[0].get("version") != manifest["version"]:
        errors.append(f"Catalog version differs from the manifests: {CLAUDE_CATALOG}")

    return errors


def _validate_release_tree(manifest):
    with tempfile.TemporaryDirectory() as output:
        try:
            tree = build_release_tree(ROOT, output)
        except (OSError, ValueError, KeyError) as exc:
            return [f"Release tree: {exc}"]

        return validate_marketplaces(tree, manifest)


# -- Manifests --------------------------------------------------------------


def _validate_manifests():
    manifests, errors = {}, []

    for relative in MANIFESTS:
        try:
            manifests[relative] = read_json(ROOT / relative)
        except (OSError, ValueError) as exc:
            errors.append(f"{relative}: {exc}")

    if len(manifests) < len(MANIFESTS):
        return errors

    first = manifests[MANIFESTS[0]]

    for field in MANIFEST_FIELDS:
        if not all(manifest.get(field) for manifest in manifests.values()):
            errors.append(f"Missing manifest metadata: {field}")
        elif any(manifest[field] != first[field] for manifest in manifests.values()):
            errors.append(f"Manifest metadata differs: {field}")

    if manifests[PLUGIN_MANIFESTS[1]].get("skills") != "./skills/":
        errors.append("Codex manifest must point to shared skills")

    return [
        *errors,
        *validate_source_catalog(ROOT, first),
        *_validate_release_tree(first),
    ]


# -- Skills and links -------------------------------------------------------


def _validate_skills():
    paths = sorted((ROOT / "skills").glob("*/SKILL.md"))
    errors = [] if paths else ["No skills found"]

    for path in paths:
        frontmatter, _ = split_frontmatter(path.read_text())
        fields = _fields(frontmatter)

        if not frontmatter:
            errors.append(f"Missing frontmatter: {_rel(path)}")
        elif fields.get("name") != path.parent.name or not fields.get("description"):
            errors.append(f"Invalid skill identity: {_rel(path)}")

    return errors


def _validate_markdown_links():
    return [
        f"Broken/escaping link: {_rel(path)} -> {target}"
        for path in ROOT.rglob("*.md")
        if ".git" not in path.parts
        for target in local_links(path.read_text())
        if not (
            (destination := (path.parent / target).resolve()).is_relative_to(ROOT)
            and destination.exists()
        )
    ]


# -- Native agents ----------------------------------------------------------


def _agent_errors(path, adapters):
    content = path.read_text()
    frontmatter, body = split_frontmatter(content)
    fields = _fields(frontmatter)
    errors = []

    if fields.get("name") != path.stem or "tools" not in fields:
        errors.append(f"Invalid Claude agent metadata: {_rel(path)}")

    if path.stem in adapters:
        adapter = adapters[path.stem]

        if body.strip() != adapter.get("developer_instructions", "").strip():
            errors.append(f"Agent instructions drift: {path.stem} (md vs toml)")
        if fields.get("description") != adapter.get("description"):
            errors.append(f"Agent description drift: {path.stem} (md vs toml)")

    return errors + [
        f"Missing path in {_rel(path)}: {reference}"
        for reference in _AGENT_PATH.findall(content)
        if (ROOT / reference.split("/")[0]).is_dir() and not (ROOT / reference).exists()
    ]


def _validate_agents():
    adapters, errors = {}, []

    for path in sorted((ROOT / "adapters/codex/agents").glob("*.toml")):
        try:
            data = tomllib.loads(path.read_text())
        except (OSError, ValueError) as exc:
            errors.append(f"{_rel(path)}: {exc}")
            continue

        adapters[path.stem] = data

        if any(not data.get(field) for field in AGENT_FIELDS):
            errors.append(f"Missing agent fields: {_rel(path)}")
        if set(data) - set(AGENT_FIELDS):
            errors.append(f"Unexpected agent settings: {_rel(path)}")

    agents = sorted((ROOT / "agents").glob("*.md"))

    if {path.stem for path in agents} != {
        data.get("name") for data in adapters.values()
    }:
        errors.append("Claude agents and Codex adapters do not match")

    for path in agents:
        errors += _agent_errors(path, adapters)

    return errors


def validate():
    return [
        *_validate_manifests(),
        *_validate_skills(),
        *_validate_markdown_links(),
        *_validate_agents(),
    ]


if __name__ == "__main__":
    if findings := validate():
        print("\n".join(findings), file=sys.stderr)
        sys.exit(1)

    print("Package structure OK: catalogs, release tree, manifests, skills, links, agents.")
