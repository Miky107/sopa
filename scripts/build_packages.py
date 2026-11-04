#!/usr/bin/env python3
"""Build allowlisted, reproducible skill and plugin archives without network access.

The shipped set is derived, never listed: each skill entrypoint plus every file
reachable from it through local markdown links under ``skills/``.
"""

import argparse
import os
import zipfile
from pathlib import Path

from lib.common import ROOT, read_json, skill_names
from lib.markdown import local_links

PLUGIN_MANIFESTS = ("plugin.json", ".codex-plugin/plugin.json")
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

    for path in build(output=parser.parse_args().output):
        print(path)
