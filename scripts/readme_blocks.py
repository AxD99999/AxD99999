"""Replace generated blocks in README.md between marker comments (stdlib only)."""

from __future__ import annotations

import sys


def replace_block(text: str, start: str, end: str, body: str, *, label: str) -> str:
    """Return `text` with everything from `start` to `end` (inclusive) replaced
    by `start`, `body` and `end`. Exits with a clear message if markers are missing."""
    i, j = text.find(start), text.find(end)
    if i == -1 or j == -1 or j < i:
        sys.exit(f"README.md: {label} markers not found ({start!r} … {end!r})")
    return text[:i] + f"{start}\n{body}\n{end}" + text[j + len(end):]
