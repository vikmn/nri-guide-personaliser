#!/usr/bin/env python3
"""Roots & Rules source watcher (outside Muse).

Detects change on official source pages. It NEVER edits guide content and
NEVER publishes: it writes a report + updated baseline hashes, which a
GitHub Action turns into a pull request for human review.

Why normalised text, not raw HTML hash: menus, banners, timestamps and
tracking scripts change constantly and would cry wolf weekly. We strip
script/style/nav/footer, collapse whitespace, and hash the visible text.
A changed hash means "a human should look", not "the rules changed".

Usage:
  python3 scripts/check_sources.py --init     # first run: record baseline
  python3 scripts/check_sources.py            # compare, write report
Exit code is always 0 on a completed check (changes are data, not failure);
non-zero only if the registry/baseline itself is unreadable.
"""
import argparse, difflib, hashlib, json, re, sys, urllib.request
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "content" / "sources-registry.json"
BASELINE = ROOT / "content" / "sources-baseline.json"
REPORT = ROOT / "source-change-report.md"
UA = {"User-Agent": "RootsAndRules-source-check/1.0 (+https://nri.thepracticeroom.blog/)"}
SKIP = {"script", "style", "noscript", "svg", "nav", "footer", "header"}


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.depth = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.depth += 1

    def handle_endtag(self, tag):
        if tag in SKIP and self.depth:
            self.depth -= 1

    def handle_data(self, data):
        if not self.depth and data.strip():
            self.parts.append(data.strip())


def visible_text(raw: bytes, url: str) -> str:
    if url.lower().endswith(".pdf"):
        # PDFs: hash bytes; text extraction is a human step in the PR.
        return "PDF:" + hashlib.sha256(raw).hexdigest()
    p = TextExtractor()
    p.feed(raw.decode("utf-8", "replace"))
    text = " ".join(p.parts)
    text = re.sub(r"\s+", " ", text)
    # Drop volatile bits that are not rules: dates/times, visitor counters.
    text = re.sub(r"\b\d{1,2}[:.]\d{2}(:\d{2})?\s*(am|pm)?\b", "", text, flags=re.I)
    text = re.sub(r"last updated[^.]{0,60}", "", text, flags=re.I)
    return text.strip()


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def snapshot(entry):
    text = visible_text(fetch(entry["url"]), entry["url"])
    return {"sha256": hashlib.sha256(text.encode()).hexdigest(),
            "chars": len(text), "text": text}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--init", action="store_true", help="record baseline, no report")
    args = ap.parse_args()
    registry = json.loads(REGISTRY.read_text())
    baseline = json.loads(BASELINE.read_text()) if BASELINE.exists() else {}
    today = date.today().isoformat()
    changed, errors, new_baseline = [], [], {}

    for entry in registry["sources"]:
        sid = entry["id"]
        try:
            snap = snapshot(entry)
        except Exception as e:  # 403 / redesign / downtime: flag, keep old hash
            errors.append((entry, f"{type(e).__name__}: {e}"))
            if sid in baseline:
                new_baseline[sid] = baseline[sid]
            continue
        old = baseline.get(sid)
        # Keep the old "checked" date when unchanged, so a no-change week
        # produces no diff and therefore no pull request.
        checked = today if (not old or old["sha256"] != snap["sha256"]) else old.get("checked", today)
        new_baseline[sid] = {"sha256": snap["sha256"], "chars": snap["chars"],
                             "checked": checked}
        if old and old["sha256"] != snap["sha256"] and not args.init:
            changed.append((entry, old, snap))

    BASELINE.write_text(json.dumps(new_baseline, indent=2) + "\n")
    if args.init:
        print(f"Baseline recorded for {len(new_baseline)} sources.")
        return 0

    lines = [f"# Source change report — {today}", ""]
    if not changed and not errors:
        REPORT.unlink(missing_ok=True)
        print("No official source changed. No report, no PR, and the site's "
              "checked date stays as it is.")
        return 0
    for entry, old, snap in changed:
        lines += [f"## Changed: {entry['title']}", f"- Source: {entry['url']}",
                  f"- Cards to re-check: {', '.join(entry['cards'])}",
                  f"- Watch for: {entry['watch']}",
                  f"- Text length {old['chars']} → {snap['chars']} chars", ""]
        # Keyword hits help a reviewer jump to the substantive part.
        hits = [k for k in entry.get("keywords", [])
                if k.lower() in snap["text"].lower()]
        if hits:
            lines.append(f"- Keywords present: {', '.join(hits)}")
        lines += ["", "Reviewer checklist: read the source diff, update only "
                  "claims you can verify against this page, remove anything "
                  "you cannot verify, add a changelog entry, run "
                  "`python3 build.py && python3 build.py --check`, "
                  "regenerate guides if a topic changed.", ""]
    for entry, err in errors:
        lines += [f"## Could not fetch: {entry['title']}",
                  f"- Source: {entry['url']}", f"- Error: {err}",
                  "- Old baseline kept. Check manually — a block or redesign "
                  "is not evidence the rules are unchanged.", ""]
    REPORT.write_text("\n".join(lines) + "\n")
    print(f"{len(changed)} changed, {len(errors)} fetch errors. Report: {REPORT.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
