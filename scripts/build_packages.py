#!/usr/bin/env python3
"""Build allowlisted, reproducible skill and plugin archives without network access."""

import argparse
from pathlib import Path
import zipfile


ROOT = Path(__file__).resolve().parents[1]
REFERENCE_FILES = (
    "academic-writing.md", "audience.md", "delegation.md", "document-types.md",
    "doctoral-applications.md", "evidence.md",
    "feedback.md", "genres.md", "patterns.md", "requirements.md", "review.md",
    "revision-evidence.md", "state.md", "writing.md",
)


def skill_files(root, name, standalone):
    entry = (root / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
    if standalone:
        entry = entry.replace("../sopa/references/", "references/")
    files = {"SKILL.md": entry.encode("utf-8")}
    if standalone or name == "sopa":
        for filename in REFERENCE_FILES:
            path = root / "skills/sopa/references" / filename
            files[f"references/{filename}"] = path.read_bytes()
    return files


def write_archive(destination, files):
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
    results = []
    for name in ("sopa", "sopa-review"):
        destination = output / f"{name}-skill.zip"
        files = {f"{name}/{key}": value for key, value in skill_files(root, name, True).items()}
        write_archive(destination, files)
        results.append(destination)

    files = {name: (root / name).read_bytes() for name in (
        "plugin.json", ".codex-plugin/plugin.json",
    )}
    icon = root / "assets/sopa.svg"
    if icon.exists():
        files["assets/sopa.svg"] = icon.read_bytes()
    for name in ("sopa", "sopa-review"):
        files.update({f"skills/{name}/{key}": value
                      for key, value in skill_files(root, name, False).items()})
    destination = output / "sopa-plugin.zip"
    write_archive(destination, files)
    results.append(destination)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Output directory; defaults to dist/")
    args = parser.parse_args()
    for path in build(output=args.output):
        print(path)
