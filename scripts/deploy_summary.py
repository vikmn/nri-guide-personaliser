#!/usr/bin/env python3
"""Plain-English summary of content changes, for GitHub Actions summary.
Usage: deploy_summary.py [base_ref]  (default HEAD^) ; appends to $GITHUB_STEP_SUMMARY if set."""
import os, re, subprocess, sys
base = sys.argv[1] if len(sys.argv) > 1 else "HEAD^"
def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout
files = [f for f in git("diff", "--name-only", base, "HEAD").splitlines() if f]
diff = git("diff", "-U0", base, "HEAD")
added = [l[1:].strip() for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++")]
def plain(html):
    t = re.sub(r"<[^>]+>", " ", html); return re.sub(r"\s+", " ", t).strip()
pages = sorted({f for f in files if f.endswith(".html")})
seo = [plain(l)[:160] for l in added if re.search(r"<title>|meta name=\"description\"|canonical|og:|application/ld\+json", l)]
wording = []
for l in added:
    t = plain(l)
    if 40 < len(t) < 300 and not any(x in t for x in ("{", "}", "function", "var ", "class=")):
        if t not in wording: wording.append(t)
out = ["## What is about to go live (plain English)", ""]
out.append(f"- **{len(files)} file(s) changed**, {len(pages)} page(s): " + (", ".join(pages) or "none") )
if wording:
    out += ["", "### Wording / rules changed (sample)"] + [f"- {w}" for w in wording[:15]]
if seo:
    out += ["", "### SEO / sharing changes"] + [f"- {s}" for s in seo[:10]]
if not wording and not seo:
    out.append("- No visible wording or SEO changes detected (code/assets only).")
out += ["", "_Guide, not advice wording preserved check: review above before deploy completes._"]
text = "\n".join(out) + "\n"
print(text)
if os.environ.get("GITHUB_STEP_SUMMARY"):
    open(os.environ["GITHUB_STEP_SUMMARY"], "a").write(text)
