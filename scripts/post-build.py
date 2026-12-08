#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Finish the site that `ssg build` wrote, using the values in ssg.toml.

- Copies in the askiso engine built by scripts/engine.sh (askiso.wasm and
  wasm_exec.js), robots.txt, security.txt, .well-known/ and static/
  (the fonts).
- Stamps the askiso release the site reflects (ASKISO_VERSION) where the
  layouts print ASKISO_RELEASE.
- Points og:url and the hreflang alternates at each page's own canonical
  URL, replaces the dev-server origin ssg leaves in some links with
  base_url, and dates each page by the last commit to its source.
- Marks the form confirmation page noindex and leaves it, and the 404
  page, out of one sitemap.xml for the whole site.
- Writes llms.txt and the root 404.html.
- Fails the build on a dangling #fragment, an SRI hash that does not match
  its file, or anything short of 10/10 in ssg's own quality gate.

Usage: ASKISO_VERSION=0.0.8 post-build.py
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

CONFIG = tomllib.loads(Path("ssg.toml").read_text(encoding="utf-8"))
BASE = CONFIG["base_url"].rstrip("/")
OUT = Path(CONFIG["output_dir"])
CONTENT = Path(CONFIG["content_dir"])
ENGINE = Path(".engine")
NOINDEX = ("thanks",)
SKIP_IN_SITEMAP = {"404", *NOINDEX}
CANONICAL = re.compile(r'<link rel="canonical" href="([^"]+)"\s*/?>')
ROBOTS_META = re.compile(r'<meta name="robots" content="[^"]*"\s*/?>')
DEV_HOSTS = ("http://127.0.0.1:8000", "http://localhost:8000", "http://localhost:3000")


def commit_dates() -> dict[str, str]:
    """Last commit date of every tracked file, from one `git log` pass."""
    out = subprocess.run(
        ["git", "log", "--format=%x00%cs", "--name-only", "--", str(CONTENT)],
        capture_output=True,
        text=True,
        check=False,
    ).stdout
    dates: dict[str, str] = {}
    for chunk in out.split("\x00")[1:]:
        lines = chunk.strip().splitlines()
        for name in lines[1:]:
            dates.setdefault(name, lines[0])
    return dates


def last_commit_date() -> str:
    date = os.environ.get("SITE_DATE")
    if date:
        return date
    out = subprocess.run(
        ["git", "log", "-1", "--format=%cs"],
        capture_output=True,
        text=True,
        check=False,
    )
    return out.stdout.strip() or "1970-01-01"


def source_of(page: Path) -> str:
    rel = page.parent.relative_to(OUT)
    return str(CONTENT / (f"{rel}.md" if str(rel) != "." else "index.md"))


def fix_page(page: Path, version: str, modified: str) -> str | None:
    text = page.read_text(encoding="utf-8")
    for dev in DEV_HOSTS:
        text = text.replace(dev, BASE)
    text = text.replace("ASKISO_RELEASE", f"v{version}")
    m = CANONICAL.search(text)
    url = m.group(1) if m else None
    if url:
        text = re.sub(
            r'(<meta property="og:url" content=")[^"]*(")', rf"\g<1>{url}\g<2>", text
        )
        text = re.sub(
            r'(<link rel="alternate" hreflang="[^"]+" href=")[^"]*(")',
            rf"\g<1>{url}\g<2>",
            text,
        )
    # Skipped when present, so a second run leaves the page unchanged.
    text = re.sub(
        r'("datePublished": "[^"]*")(?!,\s*"dateModified")',
        rf'\1,\n            "dateModified": "{modified}"',
        text,
        count=1,
    )
    if page.relative_to(OUT).parts[0] in NOINDEX:
        text = ROBOTS_META.sub("", text)
        text = text.replace(
            "</head>", '<meta name="robots" content="noindex, follow"></head>', 1
        )
    page.write_text(text, encoding="utf-8")
    return url


def title_of(page: Path) -> str:
    m = re.search(
        r"<title>(.*?)</title>", page.read_text(encoding="utf-8"), flags=re.DOTALL
    )
    return m.group(1).strip() if m else page.parent.name


def write_sitemap(version: str, date: str) -> list[tuple[str, str]]:
    """Fix every page and write sitemap.xml; return (url, title) pairs."""
    dates = commit_dates()
    entries, rows = [], []
    for page in sorted(OUT.rglob("*.html")):
        modified = dates.get(source_of(page), date)
        url = fix_page(page, version, modified)
        top = Path(page.relative_to(OUT).parts[0]).stem  # 404/ or 404.html
        if url and top not in SKIP_IN_SITEMAP:
            entries.append((url, title_of(page)))
            rows.append(
                f"  <url>\n    <loc>{url}</loc>\n    <lastmod>{modified}</lastmod>\n  </url>\n"
            )
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{"".join(rows)}</urlset>\n',
        encoding="utf-8",
    )
    return entries


def copy_engine() -> None:
    for name in ("askiso.wasm", "wasm_exec.js"):
        if not (ENGINE / name).is_file():
            sys.exit(f"post-build: {ENGINE / name} is missing; run make engine")
        shutil.copy2(ENGINE / name, OUT / name)


def copy_site_files() -> None:
    copy_engine()
    shutil.copy2("robots.txt", OUT / "robots.txt")
    shutil.copy2("security.txt", OUT / "security.txt")
    shutil.copytree(".well-known", OUT / ".well-known", dirs_exist_ok=True)
    shutil.copytree("static", OUT, dirs_exist_ok=True)
    # The Worker serves /404.html for a missing page (not_found_handling
    # in wrangler.jsonc); every link in it is root-relative, so a copy of
    # the built 404 page works at any depth.
    if (OUT / "404" / "index.html").is_file():
        shutil.copy2(OUT / "404" / "index.html", OUT / "404.html")


def sri_mismatch(page: Path, tag: str, integrity: str) -> str | None:
    """The problem with one <script>/<link> integrity hash, or None."""
    ref = re.search(r'\b(?:src|href)="(/[^"]+)"', tag)
    if not ref:
        return None
    algo, _, want = integrity.partition("-")
    asset = OUT / ref.group(1).lstrip("/")
    if not asset.is_file():
        return f"{page.relative_to(OUT)}: {ref.group(1)} (missing)"
    got = base64.b64encode(hashlib.new(algo, asset.read_bytes()).digest()).decode()
    return (
        None
        if got == want
        else f"{page.relative_to(OUT)}: {ref.group(1)} (hash differs)"
    )


def check_sri() -> list[str]:
    """Each local <script>/<link> with integrity= must match its file."""
    tag = re.compile(r'<(?:script|link)\b[^>]*\bintegrity="([^"]+)"[^>]*>')
    bad = []
    for page in sorted(OUT.rglob("*.html")):
        for m in tag.finditer(page.read_text(encoding="utf-8")):
            problem = sri_mismatch(page, m.group(0), m.group(1))
            if problem:
                bad.append(problem)
    return bad


def page_ids() -> dict[str, set[str]]:
    ids = {}
    for page in OUT.rglob("index.html"):
        rel = page.parent.relative_to(OUT).as_posix()
        url = "/" if rel == "." else f"/{rel}/"
        ids[url] = set(re.findall(r'\bid="([^"]+)"', page.read_text(encoding="utf-8")))
    return ids


def check_fragments() -> list[str]:
    """Every link to /page/#id on this site must land on an existing id."""
    ids = page_ids()
    bad = []
    for page in sorted(OUT.rglob("*.html")):
        for path, frag in re.findall(
            r'href="(/[^"#?]*)#([^"]+)"', page.read_text(encoding="utf-8")
        ):
            target = path if path.endswith("/") else path + "/"
            if frag not in ids.get(target, set()):
                bad.append(f"{page.relative_to(OUT)}: {path}#{frag}")
    return sorted(set(bad))


def fail_on(problems: list[str], heading: str) -> None:
    if problems:
        print(f"{heading}:\n  " + "\n  ".join(problems[:50]), file=sys.stderr)
        sys.exit(1)


def check_quality_gate() -> None:
    report = json.loads((OUT / "quality-gate-report.json").read_text(encoding="utf-8"))
    issues = [
        f"{name}: {issue}"
        for name, p in report["pillars"].items()
        for issue in p["issues"]
    ]
    if not issues and report["passed_pillars"] != report["total_pillars"]:
        issues = [
            f"{report['passed_pillars']}/{report['total_pillars']} pillars passed"
        ]
    fail_on(issues, "quality gate failed")
    print(
        f"quality gate: {report['passed_pillars']}/{report['total_pillars']} pillars, 0 issues"
    )


def write_llms(entries: list[tuple[str, str]]) -> None:
    # The message reference is 2,845 generated pages; llms.txt names the
    # pages somebody wrote, and the reference by its index.
    main = [
        (u, t) for u, t in entries if "/messages/" not in u or u.endswith("/messages/")
    ]
    pages = "".join(f"- [{t}]({u})\n" for u, t in main)
    (OUT / "llms.txt").write_text(
        f"# {CONFIG['site_name']}\n\n> {CONFIG['site_description']}\n\n## Pages\n\n{pages}",
        encoding="utf-8",
    )


def main() -> None:
    version = os.environ.get("ASKISO_VERSION")
    if not version:
        sys.exit(
            "post-build: set ASKISO_VERSION (the askiso release the site reflects)"
        )
    date = last_commit_date()
    entries = write_sitemap(version, date)
    copy_site_files()
    write_llms(entries)
    print(f"post-build: {len(entries)} pages in sitemap.xml, askiso v{version}")
    fail_on(check_fragments(), "broken #fragment links")
    fail_on(check_sri(), "SRI check failed")
    check_quality_gate()


if __name__ == "__main__":
    main()
