#!/usr/bin/env python3
"""Build allowlisted, reproducible archives and the release tree without network access.

The shipped set is derived, never listed: each skill entrypoint plus every file
reachable from it through local markdown links under ``skills/``. The release
tree adds the host manifests, the native agents and both install catalogs; the
release workflow publishes it as the ``marketplace`` branch.
"""

import argparse
import os
import shutil
import zipfile
from pathlib import Path

from lib.common import ROOT, dump_json, read_json, skill_names
from lib.markdown import local_links

PLUGIN_MANIFESTS = ("plugin.json", ".codex-plugin/plugin.json")
CLAUDE_MANIFEST = ".claude-plugin/plugin.json"
CLAUDE_CATALOG = ".claude-plugin/marketplace.json"
CODEX_CATALOG = ".agents/plugins/marketplace.json"
CODEX_POLICY = {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}
NATIVE_AGENTS = ("agents/*.md", "adapters/codex/agents/*.toml")
RELEASE_BRANCH = "marketplace"
RELEASE_TREE = "marketplace"
SKILLS = Path("skills")


def _linked_files(root, entries):
    """Entries plus files they link to under skills/; missing targets are kept so callers can report them."""
    seen, todo = set(), list(entries)

    while todo:
        path = todo.pop()
        if path in seen:
            continue
        seen.add(path)
        if path.suffix == ".md" and (root / path).is_file():
            for target in local_links((root / path).read_text(encoding="utf-8")):
                linked = Path(os.path.normpath(path.parent / target))
                if linked.is_relative_to(SKILLS):
                    todo.append(linked)

    return seen


def _skill_entries(root):
    return [SKILLS / name / "SKILL.md" for name in skill_names(root)]


def plugin_paths(root):
    """Repository-relative paths (as strings) that make up the plugin."""
    icon = (
        read_json(root / PLUGIN_MANIFESTS[1]).get("interface", {}).get("composerIcon")
    )
    extra = [Path(os.path.normpath(icon))] if icon else []
    paths = [
        *map(Path, PLUGIN_MANIFESTS),
        *extra,
        *_linked_files(root, _skill_entries(root)),
    ]

    return sorted({path.as_posix() for path in paths})


def _standalone_files(root, name):
    """One skill with the shared references beside it, links rewritten to match."""
    entries = _skill_entries(root)
    shared = sorted(_linked_files(root, entries).difference(entries))
    owners = {path.parts[1] for path in shared}
    if len(owners) != 1:
        raise ValueError("Shared resources must belong to one core skill")
    base = SKILLS / owners.pop()
    entry = (root / SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
    for folder in ("references", "scripts"):
        prefix = os.path.relpath(base / folder, SKILLS / name) + "/"
        entry = entry.replace(prefix, folder + "/")

    return {
        "SKILL.md": entry.encode(),
        **{
            str(path.relative_to(base)): (root / path).read_bytes()
            for path in shared
        },
    }


def release_catalogs(root):
    """Both install catalogs of the release tree; each installs the tree root."""
    manifest = read_json(root / PLUGIN_MANIFESTS[0])
    name, description = manifest["name"], manifest["description"]
    interface = read_json(root / PLUGIN_MANIFESTS[1]).get("interface", {})

    return {
        CLAUDE_CATALOG: {
            "name": name,
            "description": description,
            "owner": manifest["author"],
            "plugins": [
                {
                    "name": name,
                    "source": "./",
                    "version": manifest["version"],
                    "description": description,
                    "category": "productivity",
                }
            ],
        },
        CODEX_CATALOG: {
            "name": name,
            "interface": {"displayName": interface.get("displayName", name)},
            "plugins": [
                {
                    "name": name,
                    "source": {"source": "local", "path": "./"},
                    "policy": CODEX_POLICY,
                    "category": "Productivity",
                }
            ],
        },
    }


def release_files(root):
    """Path -> bytes of the release tree: the plugin, native agents and catalogs."""
    agents = (
        path.relative_to(root).as_posix()
        for pattern in NATIVE_AGENTS
        for path in root.glob(pattern)
    )
    paths = sorted({*plugin_paths(root), CLAUDE_MANIFEST, *agents})

    return {
        **{path: (root / path).read_bytes() for path in paths},
        **{
            path: dump_json(catalog).encode()
            for path, catalog in release_catalogs(root).items()
        },
    }


def build_release_tree(root=ROOT, output=None):
    """Write the release tree, replacing any earlier one, and return its path."""
    root = Path(root).resolve()
    tree = (Path(output).resolve() if output else root / "dist") / RELEASE_TREE
    files = release_files(root)
    shutil.rmtree(tree, ignore_errors=True)

    for relative, content in files.items():
        destination = tree / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(content)

    return tree


def write_archive(destination, files):
    """Byte-reproducible zip: sorted names, fixed timestamp and permissions."""
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, content in sorted(files.items()):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, content)


def build(root=ROOT, output=None):
    root = Path(root).resolve()
    output = Path(output).resolve() if output else root / "dist"
    output.mkdir(parents=True, exist_ok=True)

    archives = {
        f"{name}-skill.zip": {
            f"{name}/{path}": data
            for path, data in _standalone_files(root, name).items()
        }
        for name in skill_names(root)
    }
    archives["sopa-plugin.zip"] = {
        path: (root / path).read_bytes() for path in plugin_paths(root)
    }

    for filename, files in archives.items():
        write_archive(output / filename, files)

    return [output / filename for filename in archives]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, help="Output directory; defaults to dist/"
    )

    output = parser.parse_args().output

    for path in (*build(output=output), build_release_tree(output=output)):
        print(path)
