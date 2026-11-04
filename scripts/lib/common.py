"""Helpers shared by every script: hashing, JSON I/O, frontmatter, no-overwrite writes."""

import hashlib
import gzip
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

_FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def sha256(value):
    """Hex digest of text or bytes."""
    return hashlib.sha256(value.encode() if isinstance(value, str) else value).hexdigest()


def read_json(path):
    path = Path(path)
    raw = gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes()
    return json.loads(raw.decode("utf-8"))


def dump_json(value):
    return json.dumps(value, indent=2, ensure_ascii=False) + "\n"


def write_new(path, text):
    """Write a file, refusing to overwrite preserved evidence."""
    path = Path(path)
    if path.exists():
        raise FileExistsError(f"{path} exists; preserve it and choose another filename")
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = text.encode("utf-8")
    if path.suffix == ".gz":
        payload = gzip.compress(payload, mtime=0)
    with path.open("xb") as stream:
        stream.write(payload)


def split_frontmatter(text):
    """Return (frontmatter, body); frontmatter is '' when the file has none."""
    match = _FRONTMATTER.match(text)
    return (match[1], text[match.end():]) if match else ("", text)


def skill_names(root=ROOT):
    """Skill directory names, discovered rather than listed."""
    return sorted(path.parent.name for path in (root / "skills").glob("*/SKILL.md"))
