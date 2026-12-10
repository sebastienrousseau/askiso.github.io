#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Point the message reference's table of business areas at its headings.

askiso's gen-message-pages links each business area in the table at the
top of messages/index.md by its code (`[Payments Clearing and
Settlement](#pacs)`), but the section it means is the heading
`## Payments Clearing and Settlement`, whose id anchor_headings.py
derives from the heading text. No element has the id `pacs`, so every
link in that table went nowhere (askiso.io had the same 24 dead
anchors). This rewrites each link to the id the heading gets, and fails
if a heading the table names does not exist.

Remove it once the generator emits matching anchors itself.

Usage: message-anchors.py <content/messages/index.md>
"""

from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

ROW = re.compile(r"^\| \[([^\]]+)\]\(#([a-z]+)\) \|", re.MULTILINE)
HEADING = re.compile(r"^## (.+)$", re.MULTILINE)


def slug(text: str) -> str:
    """The id anchor_headings.py gives a heading with this text."""
    text = text.replace("&", "and")
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return re.sub(r"-{2,}", "-", text).strip("-")


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    page = Path(argv[1])
    text = page.read_text(encoding="utf-8")
    headings = set(HEADING.findall(text))
    missing = sorted({name for name, _ in ROW.findall(text)} - headings)
    if missing:
        print(f"message-anchors: no heading for {', '.join(missing)}", file=sys.stderr)
        return 1
    text, count = ROW.subn(lambda m: f"| [{m.group(1)}](#{slug(m.group(1))}) |", text)
    page.write_text(text, encoding="utf-8")
    print(f"message-anchors: {count} business-area link(s) pointed at their headings")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
