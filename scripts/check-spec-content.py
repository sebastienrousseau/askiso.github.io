#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Fail the build if ISO 20022 specification content reaches the site.

AskISO redistributes no schemas, message definition reports or samples:
the home page says a CI gate fails the build if an .xsd, .pdf or .docx
ever reaches this site. This is that gate, as the library's Pages
workflow ran it before the site moved here.

Usage: check-spec-content.py <output-dir>
"""

from __future__ import annotations

import sys
from pathlib import Path

FORBIDDEN = (".xsd", ".pdf", ".docx")


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    out = Path(argv[1])
    found = sorted(p for p in out.rglob("*") if p.suffix.lower() in FORBIDDEN)
    for path in found:
        print(f"check-spec-content: {path} must not be published", file=sys.stderr)
    if found:
        return 1
    print(f"check-spec-content: no {', '.join(FORBIDDEN)} files in {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
