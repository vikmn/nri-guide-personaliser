#!/usr/bin/env python3
"""Recombine Roots & Rules content/ files into index.html.

src/template.html holds the page shell (markup, CSS, app logic) with
@@content/...@@ placeholders where guide content used to be embedded.
Each placeholder is replaced verbatim with that content file, so editing
one card/topic file and rebuilding changes only that content.

Usage:
  python3 build.py           # write index.html
  python3 build.py --check   # build in memory, verify, write nothing
"""
import datetime
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
PLACEHOLDER = re.compile(r"@@(content/[A-Za-z0-9_./-]+)@@")

# Things that must survive every build (SEO/meta, verification, PWA,
# feedback embed, guide-not-advice framing).
REQUIRED = [
    'rel="canonical" href="https://nri.thepracticeroom.blog/"',
    'property="og:image"',
    'name="google-site-verification"',
    'rel="icon" href="favicon-32.png"',
    'rel="apple-touch-icon"',
    "serviceWorker",
    "tally.so/embed/vX2vX0",
    "not tax, legal or financial advice",
    "How to use this site",
    "Before you start",
]
# The maintainer's email must never appear in the site.
FORBIDDEN = ["vmnadig"]


def build() -> str:
    template = (ROOT / "src/template.html").read_text(encoding="utf-8")
    missing = []

    def sub(m):
        path = ROOT / m.group(1)
        if not path.is_file():
            missing.append(m.group(1))
            return m.group(0)
        return path.read_text(encoding="utf-8")

    html = PLACEHOLDER.sub(sub, template)
    # Single entry: checked/next dates live only in content/changelog.js;
    # fill the (empty) spans in the template from there.
    changelog = (ROOT / "content/changelog.js").read_text(encoding="utf-8")
    for var, attr in [("CONTENT_LAST_CHECKED", "data-last-checked"),
                      ("CONTENT_NEXT_CHECK", "data-next-check")]:
        m = re.search(var + r' = "(\d{4})-(\d{2})-(\d{2})"', changelog)
        if not m:
            raise SystemExit(f"{var} not found in content/changelog.js")
        label = datetime.date(*map(int, m.groups())).strftime("%-d %B %Y")
        html = html.replace(f"<span {attr}></span>", f"<span {attr}>{label}</span>")
    if missing:
        raise SystemExit(f"Missing content files: {', '.join(sorted(set(missing)))}")
    if "@@content/" in html:
        raise SystemExit("Unresolved @@content/...@@ placeholder remains")
    for needle in REQUIRED:
        if needle not in html:
            raise SystemExit(f"Required marker missing from build: {needle}")
    for needle in FORBIDDEN:
        if needle in html:
            raise SystemExit(f"Forbidden string present in build: {needle}")
    return html


def main() -> int:
    html = build()
    digest = hashlib.sha256(html.encode("utf-8")).hexdigest()
    if "--check" in sys.argv[1:]:
        current = (ROOT / "index.html").read_text(encoding="utf-8")
        same = current == html
        print(f"build ok: {len(html.encode('utf-8'))} bytes, sha256 {digest}")
        print("index.html already matches the build" if same
              else "index.html DIFFERS from the build (run without --check to update)")
        return 0 if same else 1
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print(f"wrote index.html: {len(html.encode('utf-8'))} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
