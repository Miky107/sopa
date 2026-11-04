#!/usr/bin/env python3
"""Read one bundled reference in bounded, verifiable character ranges."""

import argparse
import hashlib
import json
from pathlib import Path

MAX_CHARS = 3500


def chunk(name, offset=0, limit=MAX_CHARS, root=None):
    root = Path(root) if root is not None else Path(__file__).resolve().parents[1] / "references"
    root = root.resolve()
    path = (root / name).resolve()
    if not path.is_relative_to(root) or path.suffix != ".md":
        raise ValueError("Choose a Markdown reference inside the bundled references folder")
    if not 1 <= limit <= MAX_CHARS or offset < 0:
        raise ValueError("Invalid range or chunk limit")
    data = path.read_text(encoding="utf-8")
    if offset > len(data):
        raise ValueError("Offset exceeds reference length")
    end = min(len(data), offset + limit)
    text = data[offset:end]
    digest = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
    return {"reference": path.relative_to(root).as_posix(),
            "source_sha256": digest(data), "length": len(data),
            "offset": offset, "end": end, "chunk_sha256": digest(text),
            "text": text, "next_offset": end if end < len(data) else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference")
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("--limit", type=int, default=MAX_CHARS)
    args = parser.parse_args()
    try:
        print(json.dumps(chunk(args.reference, args.offset, args.limit), ensure_ascii=False))
    except (OSError, ValueError) as exc:
        parser.exit(1, str(exc) + "\n")


if __name__ == "__main__":
    main()
