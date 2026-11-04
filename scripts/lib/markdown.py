"""Markdown link extraction shared by the packager and the validator."""

import re

_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
_EXTERNAL = re.compile(r"[a-zA-Z][a-zA-Z0-9+.-]*:")


def local_links(text):
    """Relative link targets with fragments removed; anchors and URLs are skipped."""
    targets = (target.split("#", 1)[0] for target in _LINK.findall(text))
    return [target for target in targets if target and not _EXTERNAL.match(target)]
