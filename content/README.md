# Roots & Rules content store

Guide content lives here, split by topic, instead of inside `index.html`.
`../src/template.html` is the page shell (markup, CSS, app logic) with
`@@content/...@@` placeholders; `../build.py` replaces each placeholder
verbatim with the file below and writes `../index.html`.

## Files

- `cards/residence-tax.js`, `cards/oci.js`, `cards/passport.js`,
  `cards/pan-aadhaar.js`, `cards/documents.js`, `cards/assets-income.js`,
  `cards/inheritance.js`, `cards/children.js` — the guide cards for that
  topic. Each `card(priority, category, title, why, steps, needed)` call
  is one card; the surrounding `if (has(...))` conditions decide whose
  guide it appears in, so keep them intact when editing wording.
  `watchItem(title, source)` lines feed the monthly watchlist.
- `cards/eligibility.js` — the "Can I…?" rows (`row(...)` calls).
- `cards/watchlist.js` — watchlist defaults shown for every guide.
- `questions.js` — questionnaire sections, questions and the example answers.
- `changelog.js` — the SINGLE ENTRY for the site-wide checked date:
  `CONTENT_LAST_CHECKED` / `CONTENT_NEXT_CHECK` plus changelog entries.
  App (`build.py`) and guide pages (`scripts/make_guides.py`) both read
  it; there are no per-guide checked dates. Bump these on every update.
- `sources.html` — the "Official sources this guide is checked against" list.
- `search-index.js` — popular topics and section index that power search.
  When a card's title/keywords change materially, check this file too.

## Updating a card later

1. Edit the one topic file in `cards/` (wording, steps, needed-from-you).
   Keep the guide-not-advice framing (generally / may / check), no names,
   no maintainer email, and only claims verified against an official
   source — unverifiable material is removed, not displayed.
2. Add a changelog entry and bump the dates in `changelog.js` if the
   change is a rules/content update.
3. Rebuild and verify: `python3 build.py && python3 build.py --check`
   from the deploy root. The build fails if SEO/meta, Google verification,
   favicon, service-worker registration, the feedback embed or the
   not-advice wording go missing.
4. Deploy the rebuilt `index.html` as before (GitHub Pages). The
   `content/` and `src/` folders do not need to be hosted — they are the
   editable source; only the built `index.html` (plus `sw.js`, icons,
   `og-cover.jpg`, `robots.txt`, `sitemap.xml`) is served, so offline/PWA
   behaviour is unchanged.

No CMS is involved: files in git give reviewable diffs per topic, which
is the point. A CMS only becomes worth it if non-technical editors need
to publish without a build step.
