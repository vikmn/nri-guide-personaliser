# Source change report — 2026-12-28

## Changed: CGI Birmingham recent circulars
- Source: https://www.cgibirmingham.gov.in/page/recent-circulars/
- Cards to re-check: content/cards/oci.js, content/cards/passport.js
- Watch for: UK-specific OCI/passport circulars and amnesties
- Text length 8654 → 8654 chars

- Keywords present: amnesty, penalty, OCI

Reviewer checklist: read the source diff, update only claims you can verify against this page, remove anything you cannot verify, add a changelog entry, run `python3 build.py && python3 build.py --check`, regenerate guides if a topic changed.

## Could not fetch: DPIIT circular (PDF)
- Source: https://www.dpiit.gov.in/static/uploads/2025/07/9dfbe22368e88d1d6c20915de5334427.pdf
- Error: HTTPError: HTTP Error 403: Forbidden
- Old baseline kept. Check manually — a block or redesign is not evidence the rules are unchanged.

## Could not fetch: Civil Registration System (ORGI) — birth/death portal
- Source: https://dc.crsorgi.gov.in/
- Error: URLError: <urlopen error [Errno 111] Connection refused>
- Old baseline kept. Check manually — a block or redesign is not evidence the rules are unchanged.

## Could not fetch: Registrar General — vital statistics / civil registration
- Source: https://censusindia.mha.gov.in/census.website/en/node/180
- Error: URLError: <urlopen error [Errno 111] Connection refused>
- Old baseline kept. Check manually — a block or redesign is not evidence the rules are unchanged.

## Could not fetch: FamilySearch — India births and baptisms 1786-1947
- Source: https://www.familysearch.org/en/search/collection/1584960
- Error: HTTPError: HTTP Error 404: Not Found
- Old baseline kept. Check manually — a block or redesign is not evidence the rules are unchanged.

