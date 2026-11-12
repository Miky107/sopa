#!/usr/bin/env python3
"""Decide whether this commit is a new release, an existing one, or version drift.

A version is released once: its tag marks the commit whose runtime files were
published. A later commit may change documentation and evaluations freely, but
changed runtime files need a new version. Prints ``tag=`` and ``release=`` lines
that the release workflow reads; exits 1 on drift.
"""

import subprocess
import sys

from lib.common import ROOT, read_json
from build_packages import PLUGIN_MANIFESTS

RUNTIME_PATHS = (
    "skills",
    "agents",
    "adapters",
    "assets",
    "plugin.json",
    ".claude-plugin/plugin.json",
    ".codex-plugin",
)


def _git(root, *arguments):
    return subprocess.run(["git", "-C", str(root), *arguments], capture_output=True)


def release_tag(root=ROOT):
    return f"v{read_json(root / PLUGIN_MANIFESTS[0])['version']}"


def tag_exists(root, tag):
    return _git(root, "rev-parse", "--quiet", "--verify", f"refs/tags/{tag}").returncode == 0


def runtime_changed(root, tag):
    """True when tracked or working-tree runtime files differ from the tag."""
    result = _git(root, "diff", "--quiet", tag, "--", *RUNTIME_PATHS)

    if result.returncode not in (0, 1):
        raise RuntimeError(result.stderr.decode().strip())

    return result.returncode == 1


def decide(tagged, changed):
    """'release' for an untagged version, 'released' for an unchanged one, else 'drift'."""
    if not tagged:
        return "release"

    return "drift" if changed else "released"


def plan(root=ROOT):
    tag = release_tag(root)
    tagged = tag_exists(root, tag)

    return tag, decide(tagged, tagged and runtime_changed(root, tag))


if __name__ == "__main__":
    tag, state = plan()

    if state == "drift":
        print(
            f"Runtime files differ from {tag}. Bump the version in every plugin "
            "manifest; a released version must not change.",
            file=sys.stderr,
        )
        sys.exit(1)

    print(f"tag={tag}")
    print(f"release={'true' if state == 'release' else 'false'}")
