#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Keep the site-wide front matter keys in every page.

The layouts are the anonymous "workspace" theme: the brand, origins,
images, navigation panel, footer and legal line all come from front
matter, because ssg passes no config keys to templates. site-keys.toml is
the one place they are set; this writes them into every page under the
given directories (--write) or fails when a page is missing one or
carries a different value (--check).

    python3 scripts/site-keys.py --check content
    python3 scripts/site-keys.py --write content/messages
"""

from __future__ import annotations

import json
import sys
import tomllib
from pathlib import Path

KEYS = Path("site-keys.toml")


def line(key: str, value: str) -> str:
    """A front matter line; JSON string quoting is valid YAML."""
    return f"{key}: {json.dumps(value, ensure_ascii=False)}"


def sync(path: Path, keys: dict[str, str], write: bool) -> list[str]:
    """Returns the drift in one page, rewriting it when asked."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return [f"{path}: no front matter"]
    end = text.index("\n---\n", 4)
    lines = text[4:end].split("\n")
    drift = []
    for key, value in keys.items():
        want = line(key, value)
        found = [i for i, l in enumerate(lines) if l.startswith(f"{key}:")]
        if not found:
            drift.append(f"{path}: missing {key}")
            lines.append(want)
        elif lines[found[0]] != want:
            drift.append(f"{path}: {key} differs")
            lines[found[0]] = want
    if write and drift:
        path.write_text("---\n" + "\n".join(lines) + text[end:], encoding="utf-8")
    return drift


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[0] not in ("--check", "--write"):
        print(__doc__.strip().splitlines()[-1], file=sys.stderr)
        return 2
    write = argv[0] == "--write"
    keys = {
        k: str(v) for k, v in tomllib.loads(KEYS.read_text(encoding="utf-8")).items()
    }
    pages = sorted(p for d in argv[1:] for p in Path(d).rglob("*.md"))
    drift = [d for page in pages for d in sync(page, keys, write)]
    if drift and not write:
        print(
            "site-keys: pages differ from site-keys.toml "
            "(run python3 scripts/site-keys.py --write content):",
            file=sys.stderr,
        )
        print("  " + "\n  ".join(drift[:40]), file=sys.stderr)
        return 1
    print(
        f"site-keys: {len(keys)} keys in {len(pages)} pages"
        + (f" ({len(drift)} written)" if drift else "")
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
