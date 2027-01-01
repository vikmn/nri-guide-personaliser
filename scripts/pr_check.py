#!/usr/bin/env python3
"""Lightweight PR check for Roots & Rules.

Purpose: give the 'Protect main' ruleset a real status check to require,
so 'branches must be up to date before merging' (the rebased-PR rule)
actually bites. Deliberately checks only things that should always pass
on a good PR: every sitemap URL has a page on disk, every guide page is
in the sitemap, and the single CONTENT_LAST_CHECKED date parses and
matches the sitemap lastmod dates. No network, no secrets.
Run from the repo root: python3 scripts/pr_check.py
"""
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

root = Path.cwd()
errors = []

sitemap = root / "sitemap.xml"
if not sitemap.exists():
    sys.exit("sitemap.xml missing")
locs = re.findall(r"<loc>([^<]+)</loc>", sitemap.read_text())
lastmods = re.findall(r"<lastmod>([^<]+)</lastmod>", sitemap.read_text())

for loc in locs:
    path = urlparse(loc).path.strip("/")
    page = root / path / "index.html" if path else root / "index.html"
    if not page.exists():
        errors.append(f"Sitemap URL has no page: {loc} -> {page.relative_to(root)}")

guide_pages = sorted(p.parent.name for p in (root / "guides").glob("*/index.html"))
for slug in guide_pages:
    if not any(f"/guides/{slug}/" in loc for loc in locs):
        errors.append(f"Guide page missing from sitemap: guides/{slug}/")

changelog = (root / "content" / "changelog.js").read_text()
m = re.search(r'CONTENT_LAST_CHECKED = "(\d{4}-\d{2}-\d{2})"', changelog)
if not m:
    errors.append("CONTENT_LAST_CHECKED not found in content/changelog.js")
else:
    try:
        date.fromisoformat(m.group(1))
    except ValueError:
        errors.append(f"CONTENT_LAST_CHECKED is not a real date: {m.group(1)}")
    stale = sorted({d for d in lastmods if d != m.group(1)})
    if stale:
        errors.append(
            f"Sitemap lastmod {stale} != CONTENT_LAST_CHECKED {m.group(1)} "
            "(regenerate guides/sitemap after changing the checked date)"
        )

if errors:
    print("PR check FAILED:")
    for e in errors:
        print(f" - {e}")
    sys.exit(1)
print(f"PR check passed: {len(locs)} sitemap URLs, {len(guide_pages)} guides, "
      f"checked date {m.group(1)} consistent.")
