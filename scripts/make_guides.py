#!/usr/bin/env python3
"""Generate static SEO/guide pages for Roots & Rules from existing card content.
First six pages transcribed/condensed from content/cards/*.js (checked 25 Dec 2026);
UK return/pension/property/FIG pages and the OCI/NRO-TDS/residency calculators
checked against GOV.UK/HMRC/Income Tax Department/OCI Services pages on 27 Dec 2026;
deadline-calendar and portfolio-snapshot tools added 28 Dec 2026 (user inputs only,
official links for every rule stated); ancestry-records page added 28 Dec 2026,
checked against CRS/ORGI, National Archives of India, British Library, FIBIS and
FamilySearch pages (routing only — no record searching). No unverified claims. Run once; output committed as static HTML under guides/."""
import html, json, pathlib, re
from datetime import date
ROOT = pathlib.Path.home()/"workspace/nri-app-deploy"
BASE = "https://nri.thepracticeroom.blog"
# Single entry: the checked date lives only in content/changelog.js
# (CONTENT_LAST_CHECKED); every guide page and the hub use it. No per-guide dates.
_m = re.search(r'CONTENT_LAST_CHECKED = "(\d{4})-(\d{2})-(\d{2})"',
               (ROOT/"content/changelog.js").read_text(encoding="utf-8"))
CHECKED_ISO = "-".join(_m.groups())
CHECKED = date(*map(int, _m.groups())).strftime("%-d %B %Y")

CSS = """
/* Same colours, fonts and chrome as the main site (index.html): warm paper
   background, petrol/amber nav, Georgia headings, system-ui body text.
   Keep these variables in step with index.html if the main theme changes. */
:root{
  color-scheme:light; --page-pad:clamp(16px,3vw,28px);
  --bg:#f7f1e3; --panel:#fffdf7; --ink:#16333d; --muted:#57665f; --line:#e0d3ba;
  --teal:#004d60; --teal-soft:#ddeae7; --marigold:#955c00; --marigold-soft:#faecd0;
  --chip:#f0e7d3; --shadow:0 1px 2px rgba(0,45,56,.07),0 10px 28px rgba(0,45,56,.08);
  --on-teal:#fff6e6; --amber:#e89d3d; --petrol:#004d60; --petrol-deep:#003847;
  --on-petrol:#fff6e6; --on-petrol-muted:rgba(255,246,230,.88); --bark:#7c4a21;
  --nav-bg:#003847; --nav-ink:#fff6e6; --nav-muted:#c9d8d2; --nav-chip:rgba(255,246,230,.15);
  --nav-active:#f7cd85;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    color-scheme:dark;
    --bg:#06222b; --panel:#0d303c; --ink:#f5ecd9; --muted:#b3c2ba; --line:#1e4756;
    --teal:#e89d3d; --teal-soft:#123c47; --marigold:#f0b45c; --marigold-soft:#3a2c10;
    --chip:#143845; --shadow:none; --on-teal:#07303c;
    --amber:#e89d3d; --petrol:#0e4659; --petrol-deep:#082f3d;
    --on-petrol:#fff6e6; --on-petrol-muted:rgba(255,246,230,.88); --bark:#d9a05f;
    --nav-bg:#042630; --nav-ink:#fff6e6; --nav-muted:#c9d8d2; --nav-chip:rgba(255,246,230,.15);
  }
}
:root[data-theme="dark"]{
  color-scheme:dark;
  --bg:#06222b; --panel:#0d303c; --ink:#f5ecd9; --muted:#b3c2ba; --line:#1e4756;
  --teal:#e89d3d; --teal-soft:#123c47; --marigold:#f0b45c; --marigold-soft:#3a2c10;
  --chip:#143845; --shadow:none; --on-teal:#07303c;
  --amber:#e89d3d; --petrol:#0e4659; --petrol-deep:#082f3d;
  --on-petrol:#fff6e6; --on-petrol-muted:rgba(255,246,230,.88); --bark:#d9a05f;
  --nav-bg:#042630; --nav-ink:#fff6e6; --nav-muted:#c9d8d2; --nav-chip:rgba(255,246,230,.15);
}
*{box-sizing:border-box}html{scrollbar-gutter:stable;scroll-behavior:smooth}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
::selection{background:var(--amber);color:#07303c}
body{margin:0;background:var(--bg);color:var(--ink);
  font:16px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif;
  padding-bottom:max(env(safe-area-inset-bottom,0px),0px)}
.wrap{width:100%;max-width:1220px;margin:0 auto;padding:22px var(--page-pad) 90px}
/* Top nav: identical to index.html .topnav (sticky petrol bar, amber rule,
   brand mark left, pill links, theme switch pinned right). */
.topnav{position:sticky;top:0;z-index:6;display:flex;flex-wrap:nowrap;gap:4px 6px;align-items:center;
  margin:-22px calc(-1 * var(--page-pad)) 20px;padding:10px 20px;
  background:var(--nav-bg);border-bottom:3px solid var(--amber)}
.topnav a{color:var(--nav-muted);text-decoration:none;font-weight:650;font-size:14px;
  padding:7px 11px;border-radius:999px;min-height:36px;display:inline-flex;align-items:center;white-space:nowrap}
.topnav a:hover{color:var(--nav-ink);background:var(--nav-chip)}
.topnav a:focus-visible{outline:3px solid var(--marigold);outline-offset:2px}
.topnav a.active{color:var(--nav-active);background:var(--nav-chip)}
.topnav .brand{color:var(--nav-ink);font-family:Georgia,"Iowan Old Style","Times New Roman",serif;
  font-size:16px;margin-right:auto;gap:9px;padding-left:11px}
.topnav .brand:hover{background:none;color:var(--nav-ink)}
.brand-mark{flex:none;width:24px;height:24px;display:block}
.topnav .home-link{display:none}
@media (min-width:1080px){.topnav .home-link{display:inline-flex}}
@media (min-width:761px) and (max-width:940px){.topnav .guides-link{display:none}}
@media (max-width:1180px){.topnav a{padding:6px 7px;font-size:13.5px}}
.theme-switch{display:inline-flex;align-items:center;gap:2px;margin-left:auto;flex:none;
  border:1px solid transparent;border-radius:999px;padding:3px;background:var(--nav-chip)}
.theme-switch .theme-label{color:var(--nav-muted);font-size:12.5px;font-weight:700;padding:0 4px 0 9px}
.theme-switch button{appearance:none;border:0;background:none;color:var(--nav-muted);
  border-radius:999px;padding:6px 11px;min-height:34px;cursor:pointer;
  font:650 13px system-ui,-apple-system,"Segoe UI",sans-serif}
.theme-switch button:hover{color:var(--nav-ink)}
.theme-switch button[aria-pressed="true"]{background:var(--amber);color:#07303c}
.theme-switch button:focus-visible{outline:3px solid var(--marigold);outline-offset:2px}
@media (max-width:1180px){.theme-switch .theme-label{display:none}.theme-switch button{padding:6px 9px}}
@media (max-width:760px){
  .theme-switch button{padding:6px 9px;font-size:12.5px}
  .wrap{padding-top:14px;padding-bottom:calc(104px + max(env(safe-area-inset-bottom,0px),0px))}
  .topnav{margin-top:-14px;margin-bottom:16px;padding:8px 14px}
  .topnav a:not(.brand){display:none}
}
@media (max-width:380px){.theme-switch button{padding:6px 7px}.topnav .brand{font-size:15px}}
/* Guide article sits in a panel like the main site's panels, narrower for reading. */
main{max-width:820px;margin:0 auto;background:var(--panel);border:1px solid var(--line);
  border-radius:18px;box-shadow:var(--shadow);padding:26px 28px 32px}
h1{font-family:Georgia,"Iowan Old Style","Times New Roman",serif;font-weight:650;
  font-size:clamp(30px,4.6vw,44px);line-height:1.12;margin:0 0 10px;letter-spacing:-.01em}
h1::after{content:"";display:block;width:76px;height:5px;border-radius:99px;background:var(--amber);margin-top:16px}
h2{font-family:Georgia,"Iowan Old Style","Times New Roman",serif;font-weight:650;font-size:24px;
  margin:28px 0 8px;background:linear-gradient(var(--amber),var(--amber)) left bottom/36px 3px no-repeat;padding-bottom:9px}
p{margin:0 0 12px}li{margin:.35em 0}ul,ol{margin:0 0 12px;padding-left:1.4em}
a{color:var(--teal);font-weight:650}a:focus-visible{outline:3px solid var(--marigold);outline-offset:2px}
.lede{color:var(--muted);max-width:68ch;font-size:17px}
.crumbs{font-size:13.5px;color:var(--muted);margin-bottom:14px}
.crumbs a{color:var(--muted)}
.callout{background:var(--marigold-soft);border-radius:12px;padding:14px 16px;margin:18px 0}
.callout p{margin:0}
.cta{display:inline-flex;align-items:center;justify-content:center;background:var(--teal);
  border:1px solid var(--teal);color:var(--on-teal);padding:10px 18px;min-height:44px;
  border-radius:999px;text-decoration:none;font-weight:600;font-size:14.5px;margin:8px 0}
.small{font-size:13.5px;color:var(--muted)}
table{border-collapse:collapse;width:100%;margin:12px 0}
th,td{border:1px solid var(--line);padding:10px;text-align:left;vertical-align:top}
th{background:var(--marigold-soft)}
/* Search styled like the main site's .find box. */
.find{margin:0 0 18px;max-width:760px;position:relative}
.find label{font-weight:700;font-size:15px}
.find input{width:100%;min-height:54px;border:2px solid var(--teal);border-radius:14px;
  background:var(--panel);color:var(--ink);padding:12px 16px;margin-top:8px;
  font:500 17px system-ui,-apple-system,"Segoe UI",sans-serif}
.find input::placeholder{color:var(--muted)}
.find input:focus-visible{outline:3px solid var(--marigold);outline-offset:2px}
.search-results{position:absolute;z-index:5;left:0;right:0;margin-top:10px;background:var(--panel);
  border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow);padding:6px}
.search-results a{display:block;padding:10px 12px;color:var(--ink);text-decoration:none;border-radius:10px}
.search-results a:hover{background:var(--teal-soft)}
.checklist{border:1px solid var(--line);border-radius:16px;padding:16px 18px;background:var(--marigold-soft)}
.checklist label{display:block;margin:.55em 0;cursor:pointer}
.checklist input{width:1.1em;height:1.1em;vertical-align:-.15em;accent-color:var(--teal)}
.actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.btn{appearance:none;border:1px solid var(--line);background:var(--panel);color:var(--ink);
  border-radius:999px;padding:10px 18px;min-height:44px;
  font:600 14.5px system-ui,-apple-system,"Segoe UI",sans-serif;cursor:pointer}
.btn:hover{border-color:var(--teal)}
.btn:focus-visible{outline:3px solid var(--marigold);outline-offset:2px}
.status{font-size:13.5px;color:var(--muted)}
/* Calculators: local-only, no storage, same panel language as checklists. */
.calc{border:1px solid var(--line);border-radius:16px;padding:16px 18px;background:var(--teal-soft);margin:18px 0}
.calc h3{font-family:Georgia,"Iowan Old Style","Times New Roman",serif;font-size:20px;margin:0 0 8px}
.calc label{display:block;font-weight:650;margin:.7em 0 .3em}
.calc input,.calc select{width:100%;max-width:360px;min-height:44px;border:2px solid var(--teal);
  border-radius:10px;background:var(--panel);color:var(--ink);padding:9px 12px;
  font:500 16px system-ui,-apple-system,"Segoe UI",sans-serif}
.calc input:focus-visible,.calc select:focus-visible{outline:3px solid var(--marigold);outline-offset:2px}
.calc-result{margin:14px 0 0;padding:12px 14px;border-radius:12px;background:var(--panel);
  border:1px solid var(--line);font-size:16px}
.calc-result:empty{display:none}
.calc .small{margin-top:10px}
.calc input[type="text"]{max-width:480px}
.alloc-row{display:grid;grid-template-columns:minmax(120px,1fr) 2fr auto;gap:10px;align-items:center;margin:8px 0}
.alloc-track{height:16px;border-radius:99px;background:var(--chip);overflow:hidden}
.alloc-bar{height:100%;border-radius:99px;background:var(--amber);min-width:2px}
.alloc-pct{font-weight:700;font-variant-numeric:tabular-nums}
@media (max-width:560px){.alloc-row{grid-template-columns:1fr auto}.alloc-track{grid-column:1/-1;order:3}}
/* Footer: same panel surface as the main site; the checked date lives here only. */
footer{max-width:820px;margin:16px auto 0;background:var(--panel);border:1px solid var(--line);
  border-radius:18px;box-shadow:var(--shadow);padding:20px 28px;color:var(--muted);font-size:14px}
footer p{margin:0 0 8px}
footer .rules-checked{font-size:12.5px;margin:10px 0 0}
/* Bottom tab bar: identical to index.html .tabbar on phones. */
.tabbar{display:none}
@media (max-width:760px){
  .tabbar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:20;
    background:var(--nav-bg);border-top:2px solid var(--amber);
    padding:6px 6px max(env(safe-area-inset-bottom,0px),0px)}
  .tabbar a{flex:1 1 0;min-width:0;display:flex;flex-direction:column;align-items:center;gap:2px;
    color:var(--nav-muted);text-decoration:none;font-size:11.5px;font-weight:650;line-height:1.2;
    padding:6px 2px 5px;border-radius:12px;min-height:54px;justify-content:center;white-space:nowrap}
  .tabbar a svg{width:22px;height:22px;flex:none}
  .tabbar a.active{color:var(--nav-active);background:var(--nav-chip)}
  .tabbar a:focus-visible{outline:3px solid var(--marigold);outline-offset:-3px}
  main{padding:20px 16px 26px;border-radius:16px}
  footer{padding:18px 16px;border-radius:16px}
  h1{font-size:32px}.lede{font-size:16px}
  .find input{font-size:16px}
}
@media print{
  .topnav,.tabbar,.find{display:none!important}
  .wrap{max-width:none;padding:0}main,footer{box-shadow:none;border:0;max-width:none}
}
"""


DISCLAIMER_TAIL = {
 "oci-update-new-passport": "Before you act, check the official OCI page linked below and your mission or consulate's current circulars — fees, photo rules and local practice can change.",
 "first-oci": "Before you apply, check the official OCI eligibility page linked below and your mission or consulate's current requirements — routes and documents can change.",
 "minor-child-oci": "Before you apply, check the official OCI page linked below and your mission or consulate's current requirements for children — consent and document rules can change.",
 "ancestry-records-india": "Records vary by era, place and community, and an index entry is a clue, not proof — check the repository's own catalogue, and take legal advice before relying on a record for citizenship, inheritance or other legal purposes.",
 "deadline-calendar": "This tool only does arithmetic on dates you enter; check each derived deadline against the official source linked for it before relying on it.",
 "portfolio-allocation-snapshot": "This tool only shows percentages of figures you enter; it does not recommend an allocation, and tax questions need a qualified CA (chartered accountant) or other adviser.",
}
DISCLAIMER_DEFAULT_TAIL = "Before you act, check the official page linked below. For tax on income, or tax in two countries, talk to a qualified CA (chartered accountant)."
def disclaimer_for(slug=None):
    tail = DISCLAIMER_TAIL.get(slug, DISCLAIMER_DEFAULT_TAIL)
    return ('<div class="callout"><p><strong>A guide, not advice.</strong> '
            'This page explains the general rules in plain words, from publicly '
            f'available information. {tail}</p></div>')
DISCLAIMER = disclaimer_for()

# slug, title, description, lede, body_html, sources[(label,url,note)], related[slugs]
PAGES = []

PAGES.append(dict(
 slug="oci-update-new-passport",
 title="OCI update with new passport: steps, deadline and fee",
 desc="Got a new passport? How OCI Passport Particulars Updation generally works, the 3-month free window, the US$25 late fee after that, and when personal-particulars update applies instead. General information, not advice.",
 lede="A new passport generally means updating your OCI record online — OCI itself does not expire, but the record points at a passport number, and that number has changed.",
 body="""
<h2>The short version</h2>
<p>OCI is a lifelong visa: the card has no expiry date and there is generally nothing to renew
every few years. What needs action is change — a new passport, turning 20, a legal name change,
or a lost or damaged card. Travel generally needs the OCI card plus a currently valid passport;
an expired passport can ground you even though the OCI itself is fine.</p>
<h2>Steps that generally apply</h2>
<ol>
<li><strong>Passport Particulars Updation online, within 3 months of the new passport being
issued.</strong> Under OCI Miscellaneous Services at ociservices.gov.in, upload the new passport
photo page and a recent photograph. It is free in that window, at any age — child, adult or
over 50. The old age-based re-issue rules (once after 20, once after 50) have been dispensed
with; the one age-linked step left may be biometrics after 20, at update or on first
entry/departure after it.</li>
<li><strong>If the free window has passed:</strong> a US$25 late penalty normally applies, but it
generally applies — a one-time waiver covered applications received by 31 December 2026, and no extension was found when checked on 1 January 2027. Check the current position on the official portal and
your consulate's circulars before paying.</li>
<li><strong>Keep the acknowledgement.</strong> Travel to and from India is officially not
restricted while a passport update is processing — carry the OCI card, your current passport and
the update acknowledgement.</li>
<li><strong>Once approved, download the updated e-OCI</strong> from the portal. New and corrected
records are issued as e-OCI (physical booklet printing was discontinued in July 2026; existing
booklets remain valid).</li>
<li><strong>Then finish the downstream records.</strong> Updating OCI fixes exactly one record.
Your old passport number may also sit in your PAN record, bank/broker/fund KYC, residence-status
records and bookings — each institution updates separately, and a stale number can stall re-KYC
or check-in. Keep the cancelled old passport as the proof chain linking old and new numbers.</li>
</ol>
<h2>On the portal, in short</h2>
<ol>
<li>Register or log in at <a href="https://ociservices.gov.in/onlineOCI/" target="_blank" rel="noopener noreferrer">ociservices.gov.in</a>.</li>
<li>Online Registration → OCI Miscellaneous Services → Apply Online.</li>
<li>Enter the old (currently linked) passport number, OCI number and date of birth.</li>
<li>Upload the new passport photo page, a square photograph (JPEG, 200–900px, max 200 KB, face inside the square) and a signature strip (JPEG, 1:3, e.g. 600×200, max 200 KB, inside the box; thumb impression for a minor who cannot sign). <a href="https://ociservices.gov.in/Photo-Spec-FINAL.pdf" target="_blank" rel="noopener noreferrer">Official photo/signature sizes (PDF)</a>.</li>
<li>Submit and save the acknowledgement. Normally faceless and paperless — no Mission visit, email confirmation follows.</li>
</ol>
<h2>Common questions</h2>
<h3>Do I need to update OCI with a new passport?</h3>
<p>Generally yes — each time a new passport is issued, at any age. OCI itself is lifelong, but the record points at your passport number.</p>
<h3>How long do I have, and what does it cost?</h3>
<p>Free within 3 months of receiving the new passport. After that a US$25 fee normally applies. A one-time waiver covered applications received by 31 December 2026; no extension was found when checked on 1 January 2027, so expect the fee on a late update and check the official portal before paying.</p>
<h3>Can I travel while the update is processing?</h3>
<p>Travel to and from India is officially not restricted during processing — carry your OCI card, current passport and acknowledgement.</p>
<h2>When it is not just a number update</h2>
<p>If your name, spelling, date or place of birth, gender, nationality, or parent/spouse details
changed on the new passport, that is generally <strong>Personal Particulars Updation</strong>
under Miscellaneous Services, with proof of the change — not the simple passport-number update.
If your OCI came through the spouse route, check whether your mission asks for evidence the
marriage is still subsisting with the update. A lost, stolen or damaged passport is a different
route again: report it to the issuing authority first, then run the same update cascade once the
replacement arrives.</p>
""",
 sources=[("OCI Services — Miscellaneous Services FAQs","https://ociservices.gov.in/onlineOCI/miscFAQs","passport updates and fees"),
          ("OCI Services — Guidelines for Photo & Signature (PDF)","https://ociservices.gov.in/Photo-Spec-FINAL.pdf","photo/signature sizes"),
          ("OCI Services — e-OCI FAQs","https://ociservices.gov.in/onlineOCI/eOCICardFAQs",""),
          ("Consulate General of India, Birmingham — recent circulars","https://www.cgibirmingham.gov.in/page/recent-circulars/","e-OCI")],
 related=["first-oci","minor-child-oci","pan-shows-resident"]))

PAGES.append(dict(
 slug="pan-shows-resident",
 title="Resident meaning in PAN card: what it shows and how NRIs fix it",
 desc="Your PAN card shows no residential status — the record behind it does. The two separate fixes (e-filing profile and PAN correction), checking operative status, and the non-resident Aadhaar-linking exemption. General information, not tax advice.",
 lede="If you live overseas but your PAN record still looks resident, there are generally two separate fixes — and neither one cascades to your bank or broker KYC.",
 body="""
<h2>The short version</h2>
<p>If you are searching for the resident meaning in a PAN card: the card itself shows no residential status or address; the record behind it does. Status
and address are generally corrected through different routes, and bank, broker and fund-house
KYC records are separate again — each institution holds its own copy.</p>
<h2>First, check what the record actually says</h2>
<ul>
<li>On the Income Tax e-filing portal, <strong>My Profile</strong> generally shows the residential
status held against your PAN.</li>
<li>The portal's <strong>Verify PAN Status</strong> check shows whether the PAN is operative or
inoperative. Type your PAN only on the official page itself.</li>
</ul>
<h2>The two fixes</h2>
<ol>
<li><strong>Residential status:</strong> generally, e-filing portal → My Profile → Residential Status,
where it can generally be changed to Non-Resident if that matches your position.</li>
<li><strong>Address on the PAN record:</strong> PAN correction (Form CR-01 via Protean/UTIITSL),
giving a foreign address for communication, your passport number (generally mandatory for NRIs)
and overseas address proof. e-PAN only was roughly ₹66–72, and a
physical card sent abroad roughly ₹1,011–1,017 — check current fees before applying.</li>
<li><strong>KYC generally needs updating separately</strong> with each bank, broker and fund house;
the PAN fix does not generally flow through to them.</li>
</ol>
<h2>If the PAN is inoperative</h2>
<p>PANs often go inoperative over Aadhaar linking — but non-residents are generally exempt from
that requirement if they meet the non-resident conditions. The usual fix may be evidencing
non-residence rather than linking: generally, updating the residential status to Non-Resident on
the e-filing portal, and if it stays inoperative, writing to your Jurisdictional Assessing Officer with a PAN
copy and proof of non-residence (passport, visa or foreign address proof). Check the current
official guidance for your status before acting — and if a bank or broker asks you to link, ask
which rule they say applies to your status.</p>
<h2>No PAN yet?</h2>
<p>You may need a PAN for much of financial life in India — property, demat, mutual funds, and
any inheritance you later sell. Applying in the non-resident category from the start, with your
foreign address, generally avoids the correction above. The forms were
Form 95 (foreign citizens, including OCI holders) or Form 93 (Indian citizens) via
Protean/UTIITSL — check the current form numbers on the Income Tax Department site.</p>
""",
 sources=[("Income Tax Department — how to use My e-Filing Profile","https://www.incometax.gov.in/iec/foportal/help/how-to-use-my-e-filing-profile","residential status on record"),
          ("Income Tax Department — Verify PAN Status","https://eportal.incometax.gov.in/iec/foservices/#/pre-login/verifyYourPAN","operative / inoperative"),
          ("Income Tax Department — Link Aadhaar","https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/link-aadhaar","non-resident exemption"),
          ("Income Tax Department — income-tax forms","https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-forms","current form numbers")],
 related=["nre-vs-nro","inheriting-in-india-from-uk","oci-update-new-passport"]))

PAGES.append(dict(
 slug="nre-vs-nro",
 title="NRE vs NRO accounts: which pot for which money",
 desc="NRE for foreign earnings, NRO for Indian-source income — repatriation, interest and TDS in general terms, Forms 145/146, and why mixing the two pots creates problems. General information, not tax advice.",
 lede="The general split is simple: foreign earnings to NRE, Indian-source income to NRO. Most of the trouble comes from mixing the two.",
 body="""
<h2>The short version</h2>
<table>
<tr><th></th><th>NRE</th><th>NRO</th></tr>
<tr><td><strong>Generally for</strong></td><td>Foreign earnings brought into India</td>
<td>Indian-source income — rent, dividends, sale proceeds, interest</td></tr>
<tr><td><strong>Repatriation</strong></td><td>Generally freely repatriable, subject to bank/FEMA checks</td>
<td>Generally capped at US$1 million per financial year, with paperwork</td></tr>
<tr><td><strong>Interest</strong></td><td>Generally described as exempt from Indian income tax for eligible non-residents — check how it is taxed where you live</td>
<td>May be taxable in India and subject to TDS</td></tr>
</table>
<p>Tax outcomes depend on your residence, citizenship, income type, treaty position and the tax
year, and on the rules where you live as well as in India — check the current position, and for
income and double-tax-treaty questions consult a qualified CA.</p>
<h2>Keeping the pots clean</h2>
<ul>
<li>Route Indian income (rent, dividends, sale proceeds) to NRO and foreign earnings to NRE.</li>
<li>For NRO repatriation, Form 145 (formerly 15CA) and, where required, Form 146 (formerly
15CB) with a chartered accountant's certificate may be needed — confirm the current requirements
with the bank before transferring.</li>
<li>TDS on NRI income is often deducted at flat rates that may not match the final liability.
Check whether filing a return is required, or whether filing may reconcile excess TDS or support
a treaty-relief claim, in your circumstances.</li>
<li>Holding an ordinary resident savings account once you are non-resident is generally not
permitted — resident accounts are generally converted to NRO. Check your status with each bank.</li>
</ul>
<h2>Moving money out</h2>
<p>The route generally depends on the pot: NRE balances are generally freely repatriable subject
to bank/FEMA checks, while NRO money — including inheritance proceeds — is generally capped and
may need Forms 145/146 plus evidence about tax paid or payable. Inherited assets have their own
documentation trail, so it may be worth building it before you need it, and keeping
source-of-funds evidence for anything you may move later.</p>
""",
 sources=[("Income Tax Department — is income earned in NRE and NRO accounts taxable?","https://wm.incometaxindia.gov.in/w/is-income-earned-in-nre-and-nro-accounts-taxable-in-the-hands-of-nris-","NRE exemption, NRO taxable"),
          ("Income Tax Department — TDS rate on NRI interest income from deposits","https://wm.incometaxindia.gov.in/w/what-is-the-applicable-tds-rate-for-nris-on-interest-income-earned-from-fixed-deposits-made-in-indian-banks-","30% under section 195, surcharge/cess, DTAA"),
          ("Income Tax Department — income-tax forms","https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-forms","current form numbers"),
          ("Reserve Bank of India — Master Direction: Deposits and Accounts (FEMA)","https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=10198&","NRE/NRO account rules"),
          ("Reserve Bank of India — Master Direction: Remittance of Assets (FEMA)","https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=10197&","repatriation of NRO balances and inherited assets")],
 related=["pan-shows-resident","inheriting-in-india-from-uk","returning-to-india-from-uk"],
 extra_sources_note="Check first with your bank: account and repatriation handling generally depends on the bank and the source of the money."))

PAGES.append(dict(
 slug="inheriting-in-india-from-uk",
 title="Inheriting property or money in India while living in the UK",
 desc="Transmission first, decisions second: wills, nominations, legal-heir/probate paperwork, mutation, later capital gains, repatriation caps and the UK reporting side — in general terms. Not tax or legal advice.",
 lede="Inheritance in India generally runs on paperwork, not tax: nominations, wills and clean titles decide how smoothly assets transmit to heirs — and the UK side has its own reporting to check.",
 body="""
<h2>The short version</h2>
<p>India does not currently have a separate inheritance or estate tax, but other taxes, reporting and paperwork may still apply. Capital gains tax may arise
later if you sell; how the original owner's purchase date and cost are treated needs checking for
that asset and year. On the UK side, inheritance-tax exposure now generally turns on long-term
UK residence (10 of the last 20 years) rather than domicile — check how that applies to your
years and assets, and take qualified advice on your own facts.</p>
<h2>Preparing, while there is still time</h2>
<ul>
<li>Ask (gently, early) whether wills exist and where they are kept; check nominations on bank
accounts, demat, mutual funds, insurance and property society records.</li>
<li>Make sure your own PAN, OCI and KYC are in order now — heirs with messy records can stall
everything.</li>
<li>Keep copies of parents' property documents and purchase deeds — the original cost may be
needed for capital gains later.</li>
<li>Your own wills: a UK will dealing with Indian assets can work but may need probate or an
ancillary process in India; a separate Indian will for Indian assets, coordinated so neither
revokes the other, is a common pattern to discuss with a solicitor.</li>
</ul>
<h2>When the time comes: transmission first</h2>
<ol>
<li>Assets generally pass by <strong>transmission, not transfer</strong> — each bank, depository
and registrar has its own checklist, and property generally needs mutation in revenue/society
records.</li>
<li>The usual sequence: death certificate → legal-heir/succession certificate or probate (rules
vary by state and religion) → transmission to heirs → then any sale or repatriation.</li>
<li>Gather: death certificate, will/probate or legal-heir certificate, your PAN/OCI/passport and
address proof. Transmitting financial assets first, with property mutation in parallel, is a
common order.</li>
<li>Decide hold, sell or repatriate only once title is in your name. Keep valuation and cost
records, and check the tax position before any later sale — a buyer may be required to deduct
TDS for an NRI seller, and a lower/nil-TDS certificate may be worth checking before completion
rather than assuming a refund later.</li>
</ol>
<h2>Moving inherited money to the UK</h2>
<p>Inheritance proceeds held in NRO are generally capped at US$1 million per financial year for
repatriation and may need Forms 145/146 (formerly 15CA/15CB) plus evidence about tax paid or
payable — confirm current requirements with the bank. UK-resident taxpayers may also need to
report Indian income (rent, interest, gains) on Self Assessment, with credit for Indian tax paid
where the rules allow — check your residence, the income type and any foreign income and gains
(FIG) claim. Keep Indian TDS certificates as evidence either way.</p>
<h2>If children may inherit</h2>
<p>Nominations generally cannot be made in favour of a minor without appointing a guardian for
the nomination, and inherited property in a minor's name can be hard to sell without court
permission. Wills that route assets via a trust, or hold them until a set age, are options to
discuss with a solicitor in both countries.</p>
""",
 sources=[("HMRC — inheritance tax long-term residence","https://www.gov.uk/hmrc-internal-manuals/inheritance-tax-manual/ihtm47020",""),
          ("HMRC — foreign income and gains (FIG) regime helpsheet","https://www.gov.uk/government/publications/foreign-income-and-gains-fig-regime-self-assessment-helpsheet-hs266/hs266-foreign-income-and-gains-fig-regime-2026",""),
          ("Income Tax Department — income-tax forms","https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-forms","current form numbers"),
          ("Reserve Bank of India — Master Direction: Remittance of Assets (FEMA)","https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=10197&","repatriating inherited assets / NRO balances")],
 related=["nre-vs-nro","pan-shows-resident","indian-income-uk-fig-relief"],
 extra_sources_note="Succession, probate and transmission are generally state-court, bank or depository matters; check first with the institution holding each asset."))

PAGES.append(dict(
 slug="first-oci",
 title="How to apply for OCI card: eligibility, documents and steps",
 desc="Who may be eligible for OCI (former citizen, descent, minor child, spouse), the exclusion to check early, applying online, and what OCI does and does not give you. General information, not advice.",
 lede="Eligibility first, documents second: gathering proof of Indian origin is generally the part that takes longest, so it is worth starting there rather than with the form.",
 body="""
<h2>What OCI generally gives you — and what it does not</h2>
<p>OCI generally gives lifelong visa-free travel to India and parity with NRIs on most economic
matters — accounts, investments, residential property. It is not citizenship: no voting, no
government jobs, no buying agricultural land.</p>
<h2>Work out your route first</h2>
<ul>
<li><strong>Former Indian citizen:</strong> your old Indian passport is generally the core proof.
If you took foreign citizenship and have not formally renounced/surrendered the Indian passport,
missions generally require that to be sorted before a first OCI.</li>
<li><strong>Descent:</strong> child, grandchild or great-grandchild of a former Indian citizen —
prove the chain, with each generation you claim through linked by a document to the next (for
example, your birth certificate naming your parent, plus your parent's or grandparent's Indian
passport, or other official proof of origin your mission accepts).</li>
<li><strong>Minor child</strong> of an Indian citizen, or of a person eligible for OCI — check
the exact category, and whose consent your mission requires.</li>
<li><strong>Spouse</strong> of an Indian citizen or OCI holder: registered marriage subsisting
continuously for at least 2 years immediately before applying; prior security clearance applies,
so expect extra checks and confirm your mission's current document list.</li>
</ul>
<p><strong>One exclusion to check early:</strong> a parent, grandparent or great-grandparent who
was a citizen of Pakistan, Bangladesh or another notified country generally rules OCI out.</p>
<h2>Applying, in short</h2>
<ol>
<li>Check eligibility and gather proof of Indian origin first.</li>
<li>Register at <a href="https://ociservices.gov.in/onlineOCI/" target="_blank" rel="noopener noreferrer">ociservices.gov.in</a> — name exactly as in your passport.</li>
<li>Online Registration → New OCI registration → your applicant type (Indian origin, minor, or foreign spouse) → Apply Online. Complete Part A (you and your passport) and Part B (family, origin, address, declarations).</li>
<li>Upload a square photograph (JPEG, 200–900px, max 200 KB), a signature strip (JPEG, 1:3, e.g. 600×200, max 200 KB; thumb impression for a minor who cannot sign) and your supporting documents. <a href="https://ociservices.gov.in/Photo-Spec-FINAL.pdf" target="_blank" rel="noopener noreferrer">Official photo/signature sizes (PDF)</a>. Note the reference number.</li>
<li>Print and sign the form, then follow your local route — Indian consulate, its service provider (such as VFS), or FRRO in India — with originals and copies, to pay the fee and give biometrics where required. Fees, appointments and processing times vary by country, so check your mission's page and avoid booking travel around an assumed issue date.</li>
<li>Track the application, then download your e-OCI once granted.</li>
<li>While you wait, use an e-Visa for any India trip — applying for OCI does not itself give you
entry.</li>
<li>If your passport is renewed while the application is pending, tell the mission/service
provider — the OCI record needs to end up linked to the passport you will travel on.</li>
<li>Once granted: travel on the OCI card with your current passport, update OCI online within
3 months of every future passport renewal, and then sort PAN, bank and broker records in your
new status.</li>
</ol>
<p><strong>Applying in the US?</strong> From 1 January 2027, first-time OCI applicants in the US generally must enrol biometrics and verify original documents in person (existing OCI holders are not affected), per the Embassy of India notice. Elsewhere, check your mission's current process. <a href="https://indianembassyusa.gov.in/pdf/news/Website_Notice_OCI_Biometrics_InPerson_Verification.pdf" target="_blank" rel="noopener noreferrer">Official Embassy of India notice (PDF)</a>.</p>
<p>Old PIO card? PIO cards stopped being valid for entry to or exit from India after
31 December 2025 and conversion has ended — the route now is a fresh
OCI application, with the PIO card as supporting evidence of origin.</p>
""",
 sources=[("Embassy of India — OCI eligibility and services","https://indianembassyusa.gov.in/consular-services/oci",""),
          ("OCI Services portal","https://ociservices.gov.in/onlineOCI/","fresh registration"),
          ("OCI Services — Guidelines for Photo & Signature (PDF)","https://ociservices.gov.in/Photo-Spec-FINAL.pdf","photo/signature sizes"),
          ("Consulate General of India, Birmingham — recent circulars","https://www.cgibirmingham.gov.in/page/recent-circulars/","PIO cards, e-OCI"),
          ("Embassy of India, Washington DC — fresh OCI biometrics notice, 1 January 2027 (PDF)","https://indianembassyusa.gov.in/pdf/news/Website_Notice_OCI_Biometrics_InPerson_Verification.pdf","US first-time applicants")],
 related=["oci-update-new-passport","minor-child-oci","nre-vs-nro"]))

PAGES.append(dict(
 slug="minor-child-oci",
 title="OCI for minor child: new passport update, renewal and validity",
 desc="When a minor child may be eligible for OCI, e-Visa vs OCI for occasional trips, updating a child's OCI at every passport renewal, and the minor-assets traps to check. General information, not advice.",
 lede="A minor child of an Indian citizen, or of a person eligible for OCI, may be eligible in their own right — and once they have OCI, every passport renewal generally means an OCI update too.",
 body="""
<h2>Visa or OCI?</h2>
<p>Check eligibility through either parent first, and the exact category. For occasional trips an
e-Visa may be simpler; for long stays, study, or future inheritance, OCI may remove friction —
including opening accounts and holding inherited assets later. Weigh trip frequency and any
long-stay plans.</p>
<h2>Documents that are generally involved</h2>
<ul>
<li>The child's birth certificate naming both parents, and the child's passport</li>
<li>Both parents' passports and OCI/citizenship proof</li>
<li>Parents' marriage certificate, and consent signed by both parents (court custody order if
separated or divorced) — check your mission's current formats</li>
<li>Child's surrender certificate, if the child held an Indian passport</li>
</ul>
<h2>Applying for a child, in short</h2>
<ol>
<li>Register at <a href="https://ociservices.gov.in/onlineOCI/" target="_blank" rel="noopener noreferrer">ociservices.gov.in</a> — child's name exactly as in their passport.</li>
<li>Online Registration → New OCI registration → Minor applicant → Apply Online. Complete Part A and Part B.</li>
<li>Upload a square photograph (JPEG, 200–900px, max 200 KB), a signature strip (JPEG, 1:3, e.g. 600×200, max 200 KB; thumb impression if the child cannot sign) and the documents above. <a href="https://ociservices.gov.in/Photo-Spec-FINAL.pdf" target="_blank" rel="noopener noreferrer">Official photo/signature sizes (PDF)</a>. Note the reference number.</li>
<li>Print and sign — a parent or legal guardian signs for the child, and missions generally want both parents' consent/signatures on the form and copies. Then follow your local consulate/service-provider route with originals and copies, to pay the fee. Biometrics are generally exempt below age 12 (and above 70); check your mission. Fees and processing times vary by country.</li>
<li>Track the application, then download the child's e-OCI once granted.</li>
</ol>
<h2>Every passport renewal means an OCI update</h2>
<p>Each new passport number generally must be updated on the child's OCI record online —
whatever their age. There is no physical re-issue cycle at 20 any more; after 20, biometrics may
be taken at update or on first entry/departure after it.</p>
<ol>
<li>At each child passport renewal, update within 3 months (free in that window; the US$25 late
penalty generally applies after that window — the one-time waiver ended 31 December 2026, with no extension found on 1 January 2027): log in, Online Registration → OCI
Miscellaneous Services → Apply Online, enter the old passport number, OCI number and date of
birth, upload the new passport photo page, square photograph and signature strip, submit and
save the acknowledgement. Normally faceless and paperless.</li>
<li>Name or other particulars changed on the child's new passport: Personal Particulars
Updation with the supporting certificate instead.</li>
<li>Travel while the update processes is generally allowed — carry the child's OCI card, current
passport and acknowledgement.</li>
<li>School, airline and residence-status records for the child may quote the old number too —
update those in the same pass, and diarise each child's passport expiry separately.</li>
</ol>
<h2>Common questions</h2>
<h3>Is OCI renewal needed for a minor?</h3>
<p>There is no renewal cycle. What is needed is an online update each time the child gets a new passport, within 3 months.</p>
<h3>What is OCI validity for minors?</h3>
<p>OCI is a lifelong visa, including for minors. Travel needs the OCI card plus a currently valid passport, with the record updated to the current passport number.</p>
<h3>Who signs a minor's OCI application?</h3>
<p>A parent or legal guardian signs for the child; missions generally want both parents' consent. A child who cannot sign uses a left-hand thumb impression.</p>
<h2>Minor-assets traps worth checking</h2>
<ul>
<li>A minor's income may be clubbed with a parent's for Indian tax, depending on the rules and
exceptions — check the clubbing rules for your circumstances, and consult a qualified CA for
income questions.</li>
<li>A minor can generally have a PAN (applied for by a guardian) and guardian-operated NRE/NRO
accounts; mutual-fund folios in a minor's name need guardian KYC and generally freeze for
re-KYC when the child turns 18.</li>
<li>Property inherited by a minor: a guardian generally needs court permission to sell or
mortgage it — plan who holds what, and consider whether a trust fits better, with a solicitor.</li>
<li>Nominations generally cannot be made in favour of a minor without appointing a guardian for
the nomination.</li>
</ul>
""",
 sources=[("Embassy of India — OCI eligibility and services","https://indianembassyusa.gov.in/consular-services/oci",""),
          ("OCI Services — Miscellaneous Services FAQs","https://ociservices.gov.in/onlineOCI/miscFAQs","passport updates and fees"),
          ("OCI Services — Guidelines for Photo & Signature (PDF)","https://ociservices.gov.in/Photo-Spec-FINAL.pdf","photo/signature sizes"),
          ("OCI Services — e-OCI FAQs","https://ociservices.gov.in/onlineOCI/eOCICardFAQs","")],
 related=["first-oci","oci-update-new-passport","inheriting-in-india-from-uk"]))

PAGES.append(dict(slug="returning-to-india-from-uk",
   title="Returning to India from the UK: the order to do things in",
   desc="Moving back to India from the UK — telling HMRC, split-year treatment, RNOR, converting NRE/NRO accounts and customs — in plain language. General information, not advice.",
   lede="A return touches two tax systems at once: the UK generally wants to know you have left, and India generally starts taxing you by its own residence tests. The order matters — check each step against your dates before you move money or sell anything.",
   body="""
<h2>Leaving the UK: tell HMRC</h2>
<p>GOV.UK says to tell HMRC if you leave the UK permanently or to work full-time abroad for at least one full tax year. If you do not usually send a Self Assessment return, that is generally form P85; if you do, you generally report it on the residence pages (SA109) with your return. Check which applies to you before you leave, because the leaving date can affect the tax year you are in.</p>
<h2>Split year and UK tax after you leave</h2>
<p>Depending on your circumstances, split-year treatment may mean you are treated as UK non-resident from the day after you leave for the rest of that tax year — it is not automatic, so check the conditions. Generally, a UK non-resident does not pay UK tax on foreign income or gains, but UK-source income such as rent from a UK property may still be taxed in the UK, and the UK–India double-taxation agreement may affect which country taxes what. Income and double-taxation questions are exactly where a qualified chartered accountant or tax adviser earns their fee.</p>
<h2>Arriving in India: residence and the RNOR window</h2>
<p>Indian tax residence is generally decided year by year by day counts. On a return after years abroad you may qualify for a period as Resident but Not Ordinarily Resident (RNOR), during which some foreign income may stay outside Indian tax depending on your residence history — check whether an RNOR window may apply to you before timing the move, or asset sales, around it.</p>
<h2>Accounts: NRE and NRO generally need redesignating</h2>
<p>When you return to India for good, NRE and NRO accounts generally need to be redesignated as resident accounts (or, in some cases, moved to a Resident Foreign Currency account) — the exact timing and options depend on your status, so confirm with your bank rather than assuming the accounts can stay as they are. Brokers and fund houses generally need telling about the status change too; KYC records do not generally update themselves.</p>
<h2>Belongings, health cover and the small print</h2>
<p>Household effects brought in on a transfer of residence may get customs concessions, but the allowances and conditions change — check the current Baggage Rules on the CBIC site before shipping anything. There is generally no reciprocal health agreement between the UK and India, so health cover for the move generally needs arranging yourself. Keeping travel dates, boarding passes and the HMRC correspondence may help: both countries may ask you to prove when you actually moved.</p>
""",
   sources=[("GOV.UK — tax when you leave the UK to live abroad","https://www.gov.uk/tax-right-retire-abroad-return-to-uk",""),
            ("GOV.UK — get your income tax right if you're leaving the UK (P85)","https://www.gov.uk/guidance/get-your-income-tax-right-if-youre-leaving-the-uk-p85",""),
            ("GOV.UK — living in India","https://www.gov.uk/guidance/living-in-india",""),
            ("Income Tax Department — provisions useful for non-residents (residence and RNOR)","https://wm.incometaxindia.gov.in/w/provisions-of-income-tax-law-and-fema-useful-for-non-residents",""),
            ("Reserve Bank of India — Master Direction: Deposits and Accounts (FEMA)","https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=10198&","returning-resident account redesignation"),
            ("CBIC — baggage and transfer-of-residence FAQs (official PDF)","https://www.cbic.gov.in/resources/htdocs-cbec/frequently_asked_questions_faqs.pdf?utm_source=https","check the current baggage rules before shipping")],
   extra_sources_note="Check first: confirm account redesignation with your bank, and the current CBIC baggage rules before shipping anything — allowances and conditions change.",
   related=["uk-pension-isa-moving-to-india","keeping-selling-uk-property","nre-vs-nro"]))
PAGES.append(dict(slug="uk-pension-isa-moving-to-india",
   title="UK pension and ISA when you move to India",
   desc="What generally happens to a UK State Pension, workplace or personal pension, and an ISA when you move to India — payments abroad, yearly increases, paying in, and pension transfers. General information, not advice.",
   lede="None of these accounts has to be closed just because you move — but paying in, yearly increases and tax treatment can all change. Check each one with the provider and HMRC/DWP guidance before you decide anything.",
   body="""
<h2>State Pension: it can generally be paid in India</h2>
<p>You can generally claim the UK State Pension while living in India if you have paid enough National Insurance, through the International Pension Centre, and choose the country it is paid into. Yearly increases are the catch: GOV.UK says your State Pension only increases each year if you live in the EEA, Gibraltar, Switzerland, or a country with a social security agreement with the UK that covers increases. The UK–India double contributions convention is about National Insurance contributions for detached workers and does not itself give benefit increases — so do not assume yearly increases in India; check the current DWP position for your case.</p>
<h2>Workplace and personal pensions</h2>
<p>A UK workplace or personal pension generally stays where it is when you move; whether the provider will pay it to an Indian bank account, and what identification they need, is a provider question — ask before you leave. Tax is a two-country question: you may be taxed by the country you live in and by the UK, and the UK–India double-taxation agreement may decide where pension income is taxed — check the treaty position and tell HMRC you have moved. Most UK government pensions (such as civil service) are generally only taxed in the UK.</p>
<h2>Transferring a pension out: take advice first</h2>
<p>Moving a UK pension to an overseas scheme generally means a recognised transfer to a qualifying recognised overseas pension scheme (QROPS). HMRC guidance says an overseas transfer charge of 25% may apply unless an exclusion covers you — for example, generally, being resident in the same country as the QROPS — and a transfer to a scheme that is not a QROPS may be an unauthorised payment with tax of at least 40%. This guide does not recommend transferring; check the scheme's status on HMRC's list and take regulated advice before signing anything.</p>
<h2>ISAs: keep it, but generally stop paying in</h2>
<p>If you opened an ISA while UK resident and then move abroad, GOV.UK says you can generally keep it open and keep the UK tax relief on money already in it, but you cannot pay in new money while non-resident (unless you are a Crown employee, or married to one) — and you must tell your provider when you stop being UK resident. You may be able to transfer between providers while abroad, and pay in again if you become UK resident again, subject to that year's allowance. UK tax relief does not decide how India taxes the income or gains, so check the Indian side, especially once any RNOR period ends. A Junior ISA is different: GOV.UK says cash can generally still be added if the child moves abroad, and the money is generally locked until 18.</p>
""",
   sources=[("GOV.UK — State Pension if you retire abroad","https://www.gov.uk/state-pension-if-you-retire-abroad",""),
            ("GOV.UK — tax when you get a pension and live abroad","https://www.gov.uk/tax-on-pension/tax-when-you-live-abroad",""),
            ("GOV.UK — ISAs if you move abroad","https://www.gov.uk/individual-savings-accounts/if-you-move-abroad",""),
            ("GOV.UK — overseas pensions: pension transfers (QROPS and the overseas transfer charge)","https://www.gov.uk/guidance/overseas-pensions-pension-transfers","")],
   extra_sources_note="",
   related=["returning-to-india-from-uk","keeping-selling-uk-property","indian-income-uk-fig-relief"]))
PAGES.append(dict(slug="keeping-selling-uk-property",
   title="Keeping or selling a UK property from India",
   desc="Renting out or selling a UK home while living in India — the Non-resident Landlord Scheme, Self Assessment, and the 60-day capital gains report. General information, not advice.",
   lede="UK property stays inside the UK tax system wherever you live. Renting it out and selling it each have their own reporting route — check both before you sign a tenancy or accept an offer.",
   body="""
<h2>Rent: UK tax generally still applies</h2>
<p>Rental income from a UK property is generally charged to UK tax even if you are non-resident. Under the Non-resident Landlord Scheme — which generally applies if your usual place of abode is outside the UK — a letting agent (or the tenant, if there is no agent) generally has to deduct basic-rate tax from the rent unless HMRC has approved you to receive it gross; individuals generally apply on form NRL1i. Deduction at source is not the end of it: you generally declare the rent on Self Assessment (property pages SA105, with residence pages SA109) unless HMRC tells you not to, and non-residents generally cannot use HMRC's own online filing, so check the paper deadline or use commercial software. India may also tax the rent once you are resident there, with treaty relief to check — a chartered accountant can line the two up.</p>
<h2>Selling: report within 60 days</h2>
<p>Non-residents generally must report a sale of UK property or land to HMRC even if no tax is due or you make a loss, and report and pay any capital gains tax within 60 days of completion. If you are already in Self Assessment, the sale generally also goes on your return. Rates, reliefs and which years count change, so check the current HMRC helpsheet for your completion date rather than relying on figures you remember.</p>
<h2>Before you decide</h2>
<p>Keeping the property means an agent, insurance that allows non-resident landlords, and a UK tax return most years; selling means the 60-day clock and possibly Indian tax on the gain depending on your residence status at the time. Either way, keep completion statements, valuations and improvement receipts — both countries may ask for the paperwork years later.</p>
""",
   sources=[("GOV.UK — tax on UK rental income if you live abroad","https://www.gov.uk/tax-uk-income-live-abroad/rent",""),
            ("HMRC Property Income Manual — Non-resident Landlord Scheme","https://www.gov.uk/hmrc-internal-manuals/property-income-manual/pim4810",""),
            ("GOV.UK — report and pay Capital Gains Tax","https://www.gov.uk/report-and-pay-your-capital-gains-tax",""),
            ("HMRC helpsheet HS307 — non-resident capital gains on UK land and property","https://www.gov.uk/government/publications/non-resident-capital-gains-for-land-and-property-in-the-uk-self-assessment-helpsheet-hs307/hs307-non-resident-capital-gains-on-direct-and-indirect-disposals-of-interest-in-uk-land-and-property-2026","")],
   extra_sources_note="",
   related=["returning-to-india-from-uk","uk-pension-isa-moving-to-india","indian-income-uk-fig-relief"]))
PAGES.append(dict(slug="indian-income-uk-fig-relief",
   title="Indian income while UK resident: reporting and FIG relief",
   desc="Rent, interest, dividends and gains from India while you live in the UK — Self Assessment foreign pages, foreign tax credit, and the 4-year foreign income and gains (FIG) regime. General information, not advice.",
   lede="If you are UK resident, Indian income generally belongs on your UK tax return as well as in India — unless the foreign income and gains (FIG) regime covers it. Which route applies depends on your arrival history, so check before you file, not after.",
   body="""
<h2>The general rule: worldwide income</h2>
<p>UK residents generally pay UK tax on worldwide income, including Indian rent, interest, dividends and gains, reported on the foreign pages of Self Assessment; non-residents generally do not pay UK tax on foreign income. If you need to register for Self Assessment, GOV.UK generally gives 5 October after the tax year as the deadline — check whether you need to register at all, and keep Indian TDS certificates either way.</p>
<h2>Credit for Indian tax</h2>
<p>Where the same income is taxed in India, foreign tax credit relief may reduce the UK tax on that item — generally only up to the UK tax on it, and only for foreign tax that was properly payable. Where the UK–India double-taxation agreement gives one country the exclusive right to tax an item, there may be no credit to claim because the other country should not have taxed it. Income and double-taxation questions are exactly where a qualified chartered accountant or tax adviser earns their fee.</p>
<h2>The FIG regime: four years for qualifying new arrivals</h2>
<p>From 6 April 2025 the old remittance basis was replaced by the foreign income and gains (FIG) regime. In outline, a qualifying new resident — generally someone in their first four tax years of UK residence after at least ten consecutive years of non-UK residence — may claim relief on chosen foreign income and gains for those years, and money relieved under FIG may generally be brought into the UK without further UK tax. It is a claim, made year by year: HMRC's helpsheet HS266 sets out the boxes (SA109 box 28 for income, box 29 for gains, with the foreign and capital gains pages) and a deadline of the anniversary of 31 January after the tax year. Claiming may affect allowances and foreign losses, so check HS266 for your years before claiming — or deciding not to.</p>
<h2>Split years and older years</h2>
<p>If you arrived or left part-way through a tax year, split-year treatment may change which income is UK-taxable for that year — check the conditions rather than assuming. Income from before 6 April 2025 may fall under the old remittance-basis rules if your permanent home was outside the UK; that is transitional territory, so take advice before bringing older money in.</p>
""",
   sources=[("GOV.UK — tax on foreign income","https://www.gov.uk/tax-foreign-income",""),
            ("HMRC helpsheet HS266 — foreign income and gains (FIG) regime","https://www.gov.uk/government/publications/foreign-income-and-gains-fig-regime-self-assessment-helpsheet-hs266/hs266-foreign-income-and-gains-fig-regime-2026",""),
            ("HMRC helpsheet HS263 — foreign tax credit relief on income","https://www.gov.uk/government/publications/calculating-foreign-tax-credit-relief-on-income-hs263-self-assessment-helpsheet/relief-for-foreign-tax-paid-2026-hs263",""),
            ("GOV.UK — UK tax residence guidance","https://www.gov.uk/government/collections/uk-tax-residence-guidance","")],
   extra_sources_note="",
   related=["nre-vs-nro","inheriting-in-india-from-uk","returning-to-india-from-uk"]))
PAGES.append(dict(slug="deadline-calendar",
   title="Deadline calendar: turn your dates into .ics reminders",
   desc="Enter dates you already know — a new passport received, a UK property sale completed, or your own deadline — and download a calendar (.ics) file with reminders. Derived dates link their official source. General information, not advice.",
   lede="Deadlines are easy to miss when they are worked out from another date. Enter the dates you know, check the list, and download a calendar file your phone or computer can import — nothing is sent or stored.",
   body="""
<h2>What this tool does — and does not do</h2>
<p>It does arithmetic on dates you enter and builds a standard calendar (.ics) file in your
browser. It does not know your circumstances, file anything for you, or decide whether a
deadline applies to you. Each worked-out date below names the official page behind the rule;
your own custom deadlines are exactly that — yours, with no rule claimed for them.</p>
<h2>The worked-out dates</h2>
<ul>
<li><strong>OCI passport update:</strong> the official OCI Miscellaneous Services FAQs say
passport updation is free if applied for within <strong>3 months of receipt of the new
passport</strong>, with a US$25 fee after that — so the tool adds 3 calendar months to the date
you received it. A one-time late-penalty waiver covered applications received by 31 December 2026; no extension was found when checked on 1 January 2027, so expect the US$25 fee on a late update.
<a href="https://ociservices.gov.in/onlineOCI/miscFAQs" target="_blank" rel="noopener noreferrer">Official source: OCI Miscellaneous Services FAQs</a>.</li>
<li><strong>UK property sale:</strong> GOV.UK says non-residents generally must report a sale of
UK property or land to HMRC even if no tax is due, and report and pay any capital gains tax
within <strong>60 days of completion</strong> — so the tool adds 60 days to your completion
date. Check the current HMRC guidance for your sale.
<a href="https://www.gov.uk/report-and-pay-your-capital-gains-tax" target="_blank" rel="noopener noreferrer">Official source: GOV.UK — report and pay Capital Gains Tax</a>.</li>
</ul>
<p>Anything else — a passport expiry, a filing date you have confirmed, a school or consulate
appointment — goes in as a custom deadline with your own label. If a date matters, confirm it
on the official page for that task before relying on the reminder.</p>
""",
   sources=[("OCI Services — Miscellaneous Services FAQs","https://ociservices.gov.in/onlineOCI/miscFAQs","3-month free passport update, US$25 after"),
            ("Consulate General of India, Birmingham — recent circulars","https://www.cgibirmingham.gov.in/page/recent-circulars/","late fee"),
            ("GOV.UK — report and pay Capital Gains Tax","https://www.gov.uk/report-and-pay-your-capital-gains-tax","60-day report for UK property sales")],
   extra_sources_note="",
   related=["oci-update-new-passport","keeping-selling-uk-property","returning-to-india-from-uk"]))
PAGES.append(dict(slug="portfolio-allocation-snapshot",
   title="Portfolio allocation snapshot: percentages of your own figures",
   desc="Enter balances in one currency and see what share each category is of the total you entered. Percentages only — no target allocation, no recommendation, no tax claim. Figures stay in your tab.",
   lede="A simple picture of where your money sits today, from figures you type in. There is no official or ideal percentage for any category here — the tool only divides each figure by your total.",
   body="""
<h2>What this snapshot is — and is not</h2>
<p>It is arithmetic: each amount you enter as a percentage of the total you entered, shown as
bars you can copy or download. It is <strong>not</strong> a recommendation, a target allocation,
a valuation, or a tax calculation, and it does not judge whether any share is too high or too
low. Only you — or a regulated adviser who knows your circumstances — can decide what, if
anything, to change.</p>
<h2>Before you type</h2>
<ul>
<li><strong>One currency only.</strong> The tool does not convert currencies, because an
exchange rate would be another figure to get wrong. If your money sits in two currencies, run
the snapshot once per currency, or convert the figures yourself first and note the rate you
used in your own records.</li>
<li><strong>Each asset once.</strong> Put every account or holding in exactly one category, so
nothing is counted twice. Leave a category blank if you do not hold it.</li>
<li><strong>Property is not cash.</strong> A property share can look large while being hard to
access quickly; the snapshot does not measure how available any money is.</li>
</ul>
<h2>Official pages for the categories</h2>
<p>The categories are labels for your figures, not tax treatments. For the rules that may apply
to them, check the official pages: NRE interest is generally described as exempt for eligible
holders while NRO interest may be taxable
(<a href="https://wm.incometaxindia.gov.in/w/is-income-earned-in-nre-and-nro-accounts-taxable-in-the-hands-of-nris-" target="_blank" rel="noopener noreferrer">Income Tax Department</a>);
an ISA can generally be kept after moving abroad but not paid into while non-resident
(<a href="https://www.gov.uk/individual-savings-accounts/if-you-move-abroad" target="_blank" rel="noopener noreferrer">GOV.UK</a>);
and pension tax when living abroad depends on the treaty position
(<a href="https://www.gov.uk/tax-on-pension/tax-when-you-live-abroad" target="_blank" rel="noopener noreferrer">GOV.UK</a>).
For income and double-taxation questions, consult a qualified CA.</p>
""",
   sources=[("Income Tax Department — is income earned in NRE and NRO accounts taxable?","https://wm.incometaxindia.gov.in/w/is-income-earned-in-nre-and-nro-accounts-taxable-in-the-hands-of-nris-","category labels only; not a tax calculation"),
            ("GOV.UK — ISAs if you move abroad","https://www.gov.uk/individual-savings-accounts/if-you-move-abroad",""),
            ("GOV.UK — tax when you get a pension and live abroad","https://www.gov.uk/tax-on-pension/tax-when-you-live-abroad","")],
   extra_sources_note="",
   related=["nre-vs-nro","uk-pension-isa-moving-to-india","inheriting-in-india-from-uk"]))

PAGES.append(dict(slug="ancestry-records-india",
   title="Finding old family records in India: where to look",
   desc="Old Indian birth, death, baptism and marriage records — civil registration and municipal registrars, church and community registers, state and national archives, and the India Office Records. Routing only; general information, not advice.",
   lede="There is no single searchable register of old Indian births and deaths. Where a record may sit depends on the era, the place, and the community that kept the register. This page routes you to those places — it does not search records for you, and it never asks for names.",
   body="""
<h2>Start with what is certain, and work backwards</h2>
<p>Begin with the most recent event you can document — a passport, a certificate, a dated
photograph — and step back one generation at a time. Each record you find supplies the names,
place and approximate dates for the search before it. Keep your own research log (names stay in
your log, not on this site): what you searched, what you found, and how sure you are. Expect
variant spellings and old place names — registers were written by hand, in several languages
and scripts — and record negative searches so you do not repeat them.</p>
<h2>Recent records: Civil Registration System and state portals</h2>
<p>For recent births and deaths, registration is generally through the Civil Registration System
(CRS), the national system run by the Registrar General of India, or the state/municipal system
for the place of the event; some states run their own portals, and some municipalities have put
certificates into DigiLocker. Downloads generally need the registration details, and access
rules vary — follow the official portal for your state, and beware lookalike sites: official
portals are on gov.in domains.</p>
<h2>1947–2014: the registrar for the place of the event</h2>
<p>Births and deaths are registered where the event happened — under the Registration of Births
and Deaths Act 1969 (in force from 1970) and the arrangements before it. For these decades the
record, if it was made and survives, generally sits with the local registrar, municipality or
panchayat for that place, or in the state system above them. Digitisation varies a lot by state
and city: some municipalities offer older certificates online, many do not, and manual registers
may need a written application to the registrar for a search or extract. Identify the town and
district as they were then — boundaries and names have changed.</p>
<h2>Before 1947: India Office, church and archive records</h2>
<p>For the British India period, the best-known route is the India Office Records at the British
Library in London, including ecclesiastical returns of baptisms, marriages and burials, with
indexes through the Families in British India Society (FIBIS) and selected FamilySearch
collections such as India births and baptisms (1786–1947) and deaths and burials (1719–1948).
Mind the bias: those church returns relate almost entirely to European, Eurasian and Christian
families, so absence there proves nothing for most Indian families. Princely states, and places
now in Pakistan, Bangladesh or Burma, kept their own records, and state archives in India and
the National Archives of India (whose digitised holdings are on its Abhilekh Patal portal) hold
much that was never sent to London.</p>
<h2>Faith and community records</h2>
<p>Church registers — parish and diocese — are often the richest surviving source for Christian
families, and FamilySearch holds selected India church collections, including Catholic records.
For most Hindu, Muslim, Sikh, Jain, Buddhist, Parsi, Jewish and other families there is no
central historical register: what may exist is local — temple, mosque, gurdwara or community
records, pilgrimage registers kept by priest families at places such as Haridwar (some indexed
on FamilySearch), and community marriage/death records — alongside civil registration, land,
school, service and newspaper clues. Survival varies enormously by place, so ask what the local
archive, municipality and community institutions actually hold before paying for searches.</p>
<h2>Starting with very little</h2>
<p>Archives reward a place and an approximate date. Without them, the cheapest progress is
usually family first: elders' memories (record them, with permission), old passports, letters and
photographs with writing on the back, and arrival or naturalisation records in the country the
family moved to, which may name the birthplace. Pin down one place and one decade, then use the
era routes above.</p>
<h2>Using a record as proof</h2>
<p>If a record must prove descent — for an OCI application, inheritance, or a legal heir
process — an index entry may not be enough. Check what the accepting authority requires (a
certified copy or extract from the holder of the original register, legalisation, a chain of
records linking each generation) before ordering copies. An index is a clue, not proof: verify
against the original entry where you can. For inheritance proof, a qualified lawyer in India
can confirm what will be accepted.</p>
""",
   sources=[("Civil Registration System (Registrar General of India) — birth/death registration portal","https://dc.crsorgi.gov.in/","recent registrations; some states run their own portals"),
            ("Office of the Registrar General — vital statistics / civil registration","https://censusindia.mha.gov.in/census.website/en/node/180","how CRS registration works"),
            ("National Archives of India — Abhilekh Patal portal","https://www.abhilekh-patal.in/","digitised archival holdings"),
            ("National Archives of India — reprographic services","https://nationalarchives.nic.in/en/research-and-references/reprographic-services-and-digital-photography","copies of archival records"),
            ("British Library — archives and manuscripts catalogue (India Office Records)","https://searcharchives.bl.uk/?per_page=100&q=India+Office+Records&search_field=all_fields&sort=date-desc","catalogue references before a visit or copy order"),
            ("FIBIS — birth, marriage and death records guide","https://wiki.fibis.org/w/Birth,_marriage_and_death_records","Families in British India Society indexes and routes"),
            ("FamilySearch — India, Births and Baptisms, 1786–1947","https://www.familysearch.org/en/search/collection/1584960","partial index; verify against the original"),
            ("FamilySearch — India, Catholic Church Records, 1751–2014","https://www.familysearch.org/en/search/collection/4491581","selected parish/diocese collections")],
   extra_sources_note="Municipal and state registrar routes vary by place and are named in the text without a single link; check the official gov.in portal for the state or municipality of the event.",
   related=["first-oci","inheriting-in-india-from-uk","minor-child-oci"]))

# Local-only calculators/deadline helpers. Every rule stated here links to its
# official source inline; results are arithmetic on the reader's own inputs,
# stored nowhere, and framed as general information, not advice.
OCI_CALC = """
<h2>Work out your OCI update deadline</h2>
<div class="calc" data-calc="oci">
<h3>OCI passport-update deadline calculator</h3>
<p>The official OCI Miscellaneous Services FAQs say passport updation is free if applied for
within <strong>3 months of receipt of the new passport</strong>; after that, a fee of
<strong>US$25</strong> is payable. Enter the date you received the new passport to see that
3-month date. (People often call this the “90-day” window — the official wording is 3 months,
so this calculator adds 3 calendar months.)
<a href="https://ociservices.gov.in/onlineOCI/miscFAQs" target="_blank" rel="noopener noreferrer">Official source: OCI Miscellaneous Services FAQs</a>.</p>
<label for="ociPassportDate">Date you received the new passport</label>
<input type="date" id="ociPassportDate" data-oci-date>
<div class="calc-result" data-oci-result aria-live="polite"></div>
<p class="small">A one-time late-penalty waiver covered applications received by 31 December 2026; no extension was found when checked on 1 January 2027, so expect the US$25 fee on a late update — check current circulars before paying: <a href="https://www.cgibirmingham.gov.in/page/recent-circulars/" target="_blank" rel="noopener noreferrer">Consulate General of India, Birmingham — recent circulars</a>.
Your date stays in this tab; nothing is sent or stored. This is a guide, not advice.</p>
</div>
"""

NRO_CALC = """
<h2>Estimate TDS on NRO interest</h2>
<div class="calc" data-calc="nro">
<h3>NRO interest TDS estimate calculator</h3>
<p>Interest in an NRO account is taxable in the hands of the NRI, while interest on NRE balances
is exempt under section 10(4)(ii) for eligible holders
(<a href="https://wm.incometaxindia.gov.in/w/is-income-earned-in-nre-and-nro-accounts-taxable-in-the-hands-of-nris-" target="_blank" rel="noopener noreferrer">official Income Tax Department page</a>).
For interest on deposits, the Income Tax Department says banks deduct tax at source at
<strong>30% under section 195</strong>, increased by applicable surcharge and Health and
Education cess; if a lower rate applies under a double-taxation agreement (DTAA), tax is
deducted at that lower rate
(<a href="https://wm.incometaxindia.gov.in/w/what-is-the-applicable-tds-rate-for-nris-on-interest-income-earned-from-fixed-deposits-made-in-indian-banks-" target="_blank" rel="noopener noreferrer">official Income Tax Department page</a>).
Use this to estimate the deduction on your own figures — it is not your final tax bill, which
may be reconciled when you file, and treaty relief may change it. For income and
double-taxation questions, consult a qualified CA.</p>
<label for="nroInterest">NRO interest for the year (₹)</label>
<input type="number" id="nroInterest" data-nro-interest min="0" step="any" inputmode="decimal" placeholder="e.g. 100000">
<label for="nroRate">TDS rate before surcharge/cess (%)</label>
<input type="number" id="nroRate" data-nro-rate min="0" max="100" step="any" inputmode="decimal" value="30">
<label for="nroExtra">Surcharge + cess on the tax, if applicable (%)</label>
<input type="number" id="nroExtra" data-nro-extra min="0" max="100" step="any" inputmode="decimal" value="0">
<div class="calc-result" data-nro-result aria-live="polite"></div>
<p class="small">Leave surcharge/cess at 0 if you do not know yours, and treat the result as a
floor estimate; your bank's TDS certificate shows what was actually deducted. Figures stay in
this tab; nothing is sent or stored. This is a guide, not tax advice.</p>
</div>
"""

RESIDENCY_CALC = """
<h2>Count your days: Indian tax residence in outline</h2>
<div class="calc" data-calc="residency">
<h3>Residency day-count checker</h3>
<p>The Income Tax Department's non-resident guidance states the basic tests: an individual is
resident in India for a year if they are in India for <strong>182 days or more</strong> in that
year, or for <strong>60 days or more</strong> in the year <strong>and 365 days or more</strong>
in the immediately preceding 4 years. For an Indian citizen or person of Indian origin visiting
India, the 60 days is generally replaced by 182 days — or by <strong>120 days</strong> if their
total income other than foreign-source income exceeds ₹15 lakh in the year
(<a href="https://wm.incometaxindia.gov.in/w/provisions-of-income-tax-law-and-fema-useful-for-non-residents" target="_blank" rel="noopener noreferrer">official Income Tax Department page</a>).
Enter your day counts to see how those basic tests come out. This does not decide your status:
deemed-residence rules, RNOR, FEMA residence and treaty tie-breakers can all change the answer,
so check the official page and consult a qualified CA before acting on it.</p>
<label for="resDaysYear">Days in India in the financial year (1 April–31 March)</label>
<input type="number" id="resDaysYear" data-res-year min="0" max="366" step="1" inputmode="numeric" placeholder="e.g. 90">
<label for="resDays4">Days in India in the preceding 4 financial years, in total</label>
<input type="number" id="resDays4" data-res-four min="0" max="1461" step="1" inputmode="numeric" placeholder="e.g. 200">
<label for="resCategory">Which description fits the year?</label>
<select id="resCategory" data-res-category>
<option value="general">General case (60-day test as stated)</option>
<option value="visit">Indian citizen / person of Indian origin visiting India, Indian income ₹15 lakh or less</option>
<option value="visit-high">Indian citizen / person of Indian origin visiting India, Indian income over ₹15 lakh</option>
</select>
<div class="calc-result" data-res-result aria-live="polite"></div>
<p class="small">Count part-days and travel days the way the official guidance and your adviser
direct — this checker only does the arithmetic on the numbers you enter. Figures stay in this
tab; nothing is sent or stored. This is a guide, not tax advice.</p>
</div>
"""

DEADLINE_TOOL = """
<h2>Build your deadline calendar</h2>
<div class="calc" data-calc="deadlines">
<h3>Deadline calendar (.ics) tool</h3>
<p>Fill in only the dates that apply to you. The preview lists every reminder that will go into
the file; download it and open it to add the events to your calendar. Dates stay in this tab;
nothing is sent or stored. This is a guide, not advice.</p>
<label for="dlPassportDate">Date you received the new passport (OCI update: +3 months)</label>
<input type="date" id="dlPassportDate" data-dl-passport>
<label for="dlSaleDate">UK property sale completion date (HMRC report: +60 days)</label>
<input type="date" id="dlSaleDate" data-dl-sale>
<label for="dlCustom1Label">Your own deadline — label</label>
<input type="text" id="dlCustom1Label" data-dl-custom1-label maxlength="80" placeholder="e.g. Passport expires">
<label for="dlCustom1Date">Your own deadline — date</label>
<input type="date" id="dlCustom1Date" data-dl-custom1-date>
<label for="dlCustom2Label">Another of your own deadlines — label</label>
<input type="text" id="dlCustom2Label" data-dl-custom2-label maxlength="80" placeholder="e.g. Filing date I confirmed">
<label for="dlCustom2Date">Another of your own deadlines — date</label>
<input type="date" id="dlCustom2Date" data-dl-custom2-date>
<label for="dlRemind">Remind me</label>
<select id="dlRemind" data-dl-remind>
<option value="both">7 days before and 1 day before</option>
<option value="7">7 days before</option>
<option value="1">1 day before</option>
<option value="none">No reminder — just the date</option>
</select>
<div class="calc-result" data-dl-result aria-live="polite"></div>
<div class="actions"><button class="btn" type="button" data-dl-download disabled>Download calendar (.ics)</button></div>
<p class="status" data-dl-status aria-live="polite"></p>
<p class="small">Official sources: <a href="https://ociservices.gov.in/onlineOCI/miscFAQs" target="_blank" rel="noopener noreferrer">OCI Miscellaneous Services FAQs</a> (3-month free window) ·
<a href="https://www.gov.uk/report-and-pay-your-capital-gains-tax" target="_blank" rel="noopener noreferrer">GOV.UK — report and pay Capital Gains Tax</a> (60 days).
Custom deadlines carry no rule claim — confirm those dates yourself.</p>
</div>
"""

PORTFOLIO_TOOL = """
<h2>See your allocation snapshot</h2>
<div class="calc" data-calc="portfolio">
<h3>Portfolio allocation snapshot tool</h3>
<p>Enter balances in <strong>one currency</strong> — this tool does not convert currencies.
Each category is shown as a percentage of the total you entered. There is no target or ideal
percentage, and nothing here is a recommendation or a tax calculation. Figures stay in this
tab; nothing is sent or stored.</p>
<label for="pfCurrency">Currency of every figure below</label>
<select id="pfCurrency" data-pf-currency>
<option value="₹">₹ Indian rupees (INR)</option>
<option value="£">£ Pounds (GBP)</option>
<option value="$">$ US dollars (USD)</option>
<option value="€">€ Euros (EUR)</option>
<option value="AED ">AED UAE dirhams</option>
<option value="">Other / no symbol</option>
</select>
<label for="pfNre">NRE accounts</label>
<input type="number" id="pfNre" data-pf-amount data-pf-label="NRE accounts" min="0" step="any" inputmode="decimal" placeholder="e.g. 500000">
<label for="pfNro">NRO accounts</label>
<input type="number" id="pfNro" data-pf-amount data-pf-label="NRO accounts" min="0" step="any" inputmode="decimal">
<label for="pfInvest">Mutual funds, shares or demat (India)</label>
<input type="number" id="pfInvest" data-pf-amount data-pf-label="Mutual funds, shares or demat (India)" min="0" step="any" inputmode="decimal">
<label for="pfEpf">EPF / PPF / NPS</label>
<input type="number" id="pfEpf" data-pf-amount data-pf-label="EPF / PPF / NPS" min="0" step="any" inputmode="decimal">
<label for="pfProperty">Property or land in India</label>
<input type="number" id="pfProperty" data-pf-amount data-pf-label="Property or land in India" min="0" step="any" inputmode="decimal">
<label for="pfPension">UK pension</label>
<input type="number" id="pfPension" data-pf-amount data-pf-label="UK pension" min="0" step="any" inputmode="decimal">
<label for="pfIsa">ISA</label>
<input type="number" id="pfIsa" data-pf-amount data-pf-label="ISA" min="0" step="any" inputmode="decimal">
<label for="pfCash">Cash or other savings</label>
<input type="number" id="pfCash" data-pf-amount data-pf-label="Cash or other savings" min="0" step="any" inputmode="decimal">
<label for="pfOther">Other assets</label>
<input type="number" id="pfOther" data-pf-amount data-pf-label="Other assets" min="0" step="any" inputmode="decimal">
<div class="calc-result" data-pf-result aria-live="polite"></div>
<div class="actions"><button class="btn" type="button" data-pf-copy disabled>Copy snapshot</button><button class="btn" type="button" data-pf-download disabled>Download snapshot</button></div>
<p class="status" data-pf-status aria-live="polite"></p>
<p class="small">Percentages of your entered total only — no official or ideal percentage exists
for these categories. Category rules: <a href="https://wm.incometaxindia.gov.in/w/is-income-earned-in-nre-and-nro-accounts-taxable-in-the-hands-of-nris-" target="_blank" rel="noopener noreferrer">Income Tax Department on NRE/NRO</a> ·
<a href="https://www.gov.uk/individual-savings-accounts/if-you-move-abroad" target="_blank" rel="noopener noreferrer">GOV.UK on ISAs abroad</a> ·
<a href="https://www.gov.uk/tax-on-pension/tax-when-you-live-abroad" target="_blank" rel="noopener noreferrer">GOV.UK on pension tax abroad</a>.
This is a guide, not financial or tax advice.</p>
</div>
"""

CALCULATORS = {
 "oci-update-new-passport": OCI_CALC,
 "minor-child-oci": OCI_CALC,
 "nre-vs-nro": NRO_CALC,
 "returning-to-india-from-uk": RESIDENCY_CALC,
 "deadline-calendar": DEADLINE_TOOL,
 "portfolio-allocation-snapshot": PORTFOLIO_TOOL,
}

BY_SLUG = {p["slug"]: p for p in PAGES}

TOPIC = {"oci-update-new-passport":"topic-passport","pan-shows-resident":"topic-pan",
 "nre-vs-nro":"topic-nre-nro","inheriting-in-india-from-uk":"topic-inheritance",
 "first-oci":"topic-first-oci","minor-child-oci":"topic-minor-oci",
 "returning-to-india-from-uk":"topic-returning","uk-pension-isa-moving-to-india":"topic-returning",
 "keeping-selling-uk-property":"topic-returning","indian-income-uk-fig-relief":"topic-tax",
 "deadline-calendar":"topic-passport","portfolio-allocation-snapshot":"topic-nre-nro",
 "ancestry-records-india":"topic-ancestry"}
CHECKLISTS = {
 "oci-update-new-passport":["OCI card and old (currently linked) passport number","New passport photo page scan","Square photograph JPEG 200–900px, max 200 KB, face inside the square","Signature JPEG strip 1:3 (e.g. 600×200), max 200 KB, inside the box — or thumb impression for a minor who cannot sign","Certificate for any detail change, if that applies","Old passport kept as the proof chain","List of PAN, bank, broker and booking records quoting the old number"],
 "pan-shows-resident":["Passport and overseas address proof","E-filing login, or PAN and date of birth to register","Check whether the PAN is operative on the official portal","List of banks and brokers whose KYC also needs updating"],
 "nre-vs-nro":["Statements for each account","Where each credit comes from (foreign earnings or Indian income)","TDS and bank interest certificates, if Indian income is involved","Confirm repatriation paperwork with the bank before transferring"],
 "inheriting-in-india-from-uk":["Wills and where they are kept","Nominations on accounts, demat, funds, insurance and property records","Parents' property documents and purchase deeds","Your PAN, OCI and KYC in order","Valuation and cost records for anything you may sell"],
 "first-oci":["Current passport and address proof","Proof of Indian origin for your route","Spouse route: registered marriage certificate and spouse passport/OCI","Check your mission's current document list and fees"],
 "returning-to-india-from-uk":["Your intended leaving date and whether you usually file Self Assessment (P85 vs SA109)",
   "UK residence position for the leaving year, including split-year conditions",
   "Indian day-count history and whether an RNOR window may apply",
   "List of NRE/NRO accounts, brokers and funds to redesignate or notify",
   "Current CBIC baggage/transfer-of-residence rules before shipping belongings",
   "Health cover for the move (no UK–India reciprocal agreement to rely on)",
   "Travel dates and HMRC correspondence kept as proof of the move"],
 "uk-pension-isa-moving-to-india":["State Pension: National Insurance record and International Pension Centre claim route",
   "Whether yearly State Pension increases apply in India — check, do not assume",
   "Each workplace/personal pension provider: will they pay to India, and what ID do they need?",
   "Treaty position for pension income, and telling HMRC you have moved",
   "Any pension transfer: QROPS status and overseas transfer charge checked, advice taken",
   "ISA provider told when you stop being UK resident; no new payments in while non-resident",
   "Indian tax treatment of ISA income/gains checked, especially after any RNOR period"],
 "keeping-selling-uk-property":["Letting agent's Non-resident Landlord Scheme position, or form NRL1i for gross rent",
   "Self Assessment route for rent (SA105 + SA109) and the paper/commercial-software deadline",
   "Indian tax and treaty relief on the rent once resident in India",
   "If selling: 60-day report-and-pay clock from completion, even if no tax is due",
   "Completion statements, valuations and improvement receipts kept for both countries",
   "Landlord insurance and agent terms that allow a non-resident owner"],
 "indian-income-uk-fig-relief":["Your UK residence history: arrival year and the ten years before it",
   "List of Indian income and gains by UK tax year, with TDS certificates",
   "Whether you need to register for Self Assessment, and the 5 October deadline",
   "FIG eligibility and HS266 claim boxes/deadline for each of the first four years",
   "Effect of a FIG claim on allowances and foreign losses, checked before claiming",
   "Foreign tax credit or treaty-exclusive treatment for each income item"],
 "minor-child-oci":["Child's birth certificate naming both parents","Child's passport","Square photograph JPEG 200–900px, max 200 KB","Signature strip JPEG 1:3 (e.g. 600×200), max 200 KB — or thumb impression","Both parents' passports and OCI/citizenship proof","Consent paperwork your mission requires","Diary note for the child's passport expiry"],
 "deadline-calendar":["Date the new passport was received, if that applies","UK property completion date, if that applies","Your own confirmed deadlines, with labels","Check each worked-out date against its official page","Open the downloaded .ics file to add the events"],
 "portfolio-allocation-snapshot":["Balances for each category, in one currency","Each asset counted in exactly one category","Note any currency conversion you did yourself, and the rate","Remember property is not quickly accessible cash","No target percentage — decide changes only with advice if needed"],
 "ancestry-records-india":["Most recent documented family event, and the documents behind it","Place of the event, with old spellings and district as they were then","Approximate dates and the era each search falls in","Faith/community institution or parish/diocese, if known","Your own research log — names and negative searches stay in it, not here","If proof is needed: the accepting authority's document list, checked first"],
}
RELATED_WHY = {
 "oci-update-new-passport":{"first-oci":"New to OCI altogether? Start with eligibility.","minor-child-oci":"Updating a child's OCI after their passport renewal.","pan-shows-resident":"Your passport changed — check the PAN record too."},
 "pan-shows-resident":{"nre-vs-nro":"Once records are right, which account for which money.","inheriting-in-india-from-uk":"A clean PAN helps if you may inherit.","oci-update-new-passport":"New passport as well? Update OCI in the same pass."},
 "nre-vs-nro":{"pan-shows-resident":"Fix the PAN record before accounts stall.","inheriting-in-india-from-uk":"Moving inherited money out of India.","returning-to-india-from-uk":"On return these accounts generally need redesignating — see the order of steps."},
 "inheriting-in-india-from-uk":{"nre-vs-nro":"Which account inherited money sits in.","pan-shows-resident":"Heirs with messy PAN records can stall transmission.","indian-income-uk-fig-relief":"Income from inherited assets may belong on your UK return — or under FIG."},
 "first-oci":{"oci-update-new-passport":"After grant: every future passport renewal.","minor-child-oci":"Applying for your child as well.","nre-vs-nro":"Accounts and money once OCI is sorted."},
 "returning-to-india-from-uk":{"uk-pension-isa-moving-to-india":"Pensions and ISAs change rules when you move — check them before you leave.","keeping-selling-uk-property":"A UK home stays in UK tax after the move, rented or sold.","nre-vs-nro":"Accounts generally need redesignating on return — know which is which first."},
 "uk-pension-isa-moving-to-india":{"returning-to-india-from-uk":"The move itself: HMRC, split year, RNOR and account conversion in order.","keeping-selling-uk-property":"The other UK asset that keeps UK tax and reporting after a move.","indian-income-uk-fig-relief":"Still UK resident? Indian income and FIG relief may apply first."},
 "keeping-selling-uk-property":{"returning-to-india-from-uk":"The wider return: HMRC, RNOR and converting accounts.","uk-pension-isa-moving-to-india":"Pensions and ISAs have their own move-abroad rules.","indian-income-uk-fig-relief":"UK resident with Indian income? Reporting and FIG relief explained."},
 "indian-income-uk-fig-relief":{"nre-vs-nro":"Which account the Indian income sits in changes its Indian tax treatment.","inheriting-in-india-from-uk":"Inheriting in India while UK resident brings its own reporting questions.","returning-to-india-from-uk":"Planning the move back: HMRC, split year and RNOR in order."},
 "minor-child-oci":{"first-oci":"Your own first OCI, if you do not have one.","oci-update-new-passport":"The update steps at each child passport renewal.","inheriting-in-india-from-uk":"If your child may inherit Indian assets."},
 "deadline-calendar":{"oci-update-new-passport":"The 3-month OCI update window behind the first date.","keeping-selling-uk-property":"The 60-day UK property report behind the second.","returning-to-india-from-uk":"Planning a return has its own order of dates."},
 "portfolio-allocation-snapshot":{"nre-vs-nro":"Which account each balance sits in, and why the pots differ.","uk-pension-isa-moving-to-india":"Pension and ISA rules if you move to India.","inheriting-in-india-from-uk":"Inherited assets change the picture — transmission first."},
 "ancestry-records-india":{"first-oci":"Proving descent for a first OCI application.","inheriting-in-india-from-uk":"Records may be needed to prove heirship — transmission first.","minor-child-oci":"Birth certificates and parentage proof for a child's OCI."},
}
SEARCH_ITEMS = [(p["title"], f"{BASE}/guides/{p['slug']}/") for p in PAGES] + [
 ("Calculator: OCI passport-update deadline (3-month free window)", f"{BASE}/guides/oci-update-new-passport/"),
 ("Calculator: NRO interest TDS estimate", f"{BASE}/guides/nre-vs-nro/"),
 ("Calculator: residency day-count checker", f"{BASE}/guides/returning-to-india-from-uk/"),
 ("Tool: deadline calendar — .ics reminders for your dates", f"{BASE}/guides/deadline-calendar/"),
 ("Tool: portfolio allocation snapshot — percentages of your figures", f"{BASE}/guides/portfolio-allocation-snapshot/"),
 ("My guide — what may apply to you", f"{BASE}/#myGuide"),
 ("PAN check", f"{BASE}/#panChecker"),
 ("Can I invest or buy?", f"{BASE}/#eligibilityPanel"),
 ("Feedback", f"{BASE}/#feedbackPanel"),
]
BRAND_MARK = """<svg class="brand-mark" viewBox="0 0 48 48" aria-hidden="true" focusable="false"><circle cx="24" cy="13" r="7.5" style="fill:var(--amber)"/><circle cx="15.5" cy="17.5" r="5" style="fill:var(--amber)"/><circle cx="32.5" cy="17.5" r="5" style="fill:var(--amber)"/><path d="M24 20v8M24 28c-2.5 2-5 3-8 3.5M24 28c2.5 2 5 3 8 3.5M24 28v4.5" fill="none" style="stroke:var(--amber)" stroke-width="2.6" stroke-linecap="round"/><path d="M8 34c5.5-1 11 .2 16 3.2 5-3 10.5-4.2 16-3.2v7.5c-5.5-1-11 .2-16 3.2-5-3-10.5-4.2-16-3.2Z" style="fill:var(--nav-ink)"/></svg>"""

def header_html():
    """Same top nav as index.html; on phones only the brand + theme switch
    show here and the bottom tab bar carries navigation, as on the main site."""
    return f"""<nav class="topnav" aria-label="Jump to a section">
    <a class="brand" href="{BASE}/">{BRAND_MARK}Roots &amp; Rules</a>
    <a class="home-link" href="{BASE}/">Home</a>
    <a href="{BASE}/#myGuide">My guide</a>
    <a class="guides-link active" href="{BASE}/guides/" aria-current="page">Guides</a>
    <a href="{BASE}/#panChecker">PAN check</a>
    <a href="{BASE}/#eligibilityPanel">Can I…?</a>
    <a href="{BASE}/#appDetails">Updates &amp; install</a>
    <a href="{BASE}/#feedbackPanel">Feedback</a>
    <span class="theme-switch" role="group" aria-label="Colour theme">
      <span class="theme-label" aria-hidden="true">Theme</span>
      <button type="button" data-theme-choice="system" aria-pressed="true" aria-label="System — follow your device's light/dark setting">System</button>
      <button type="button" data-theme-choice="light" aria-pressed="false">Light</button>
      <button type="button" data-theme-choice="dark" aria-pressed="false">Dark</button>
    </span>
  </nav>"""

def search_html():
    items = "".join(f'<a href="{u}" data-search="{html.escape(t.lower())}">{html.escape(t)}</a>' for t,u in SEARCH_ITEMS)
    return f"""<div class="find"><label for="guideSearch">Search these guides</label>
<input id="guideSearch" type="search" placeholder="Try OCI, PAN or inheritance…" autocomplete="off">
<div class="search-results" id="searchResults" hidden>{items}</div></div>"""

def tabbar_html():
    """Same phone tab bar (labels and icons) as index.html, Guides active."""
    return f"""<nav class="tabbar" aria-label="Sections">
  <a href="{BASE}/">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/></svg>
    Home</a>
  <a href="{BASE}/#myGuide">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5v14Z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/></svg>
    My guide</a>
  <a href="{BASE}/guides/" class="active" aria-current="page">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1.4" fill="currentColor" stroke="none"/><circle cx="4.5" cy="12" r="1.4" fill="currentColor" stroke="none"/><circle cx="4.5" cy="18" r="1.4" fill="currentColor" stroke="none"/></svg>
    Guides</a>
  <a href="{BASE}/#panChecker">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="M2.5 10h19M6 15h4"/></svg>
    PAN check</a>
  <a href="{BASE}/#appDetails">
    <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="5" cy="12" r="1.8"/><circle cx="12" cy="12" r="1.8"/><circle cx="19" cy="12" r="1.8"/></svg>
    More</a>
</nav>"""

def footer_html(guides_href):
    """Footer panel matching the main site; the checked date appears here only."""
    return f"""<footer>
<p><strong>Roots &amp; Rules</strong> — a plain-language guide to OCI, PAN, tax and inheritance
in India, from publicly available information. General information only: not tax, legal or
financial advice, and not advice on your own situation.</p>
<p><a href="{BASE}/">Home</a> · <a href="{guides_href}">All guides</a> ·
<a href="{BASE}/#myGuide">My guide</a> · <a href="{BASE}/#feedbackPanel">Feedback</a></p>
<p class="rules-checked">Rules checked {CHECKED}.</p>
</footer>"""

def footer_js(title=""):
    return """<script>
(function(){
 var root=document.documentElement;
 document.querySelectorAll("[data-theme-choice]").forEach(function(b){b.addEventListener("click",function(){
  root.dataset.theme=b.dataset.themeChoice;
  document.querySelectorAll("[data-theme-choice]").forEach(function(x){x.setAttribute("aria-pressed",String(x===b));});});});
 var input=document.getElementById("guideSearch"),box=document.getElementById("searchResults");
 if(input){input.addEventListener("input",function(){var q=input.value.trim().toLowerCase();var any=false;
  box.querySelectorAll("a").forEach(function(a){var show=q.length>1&&a.dataset.search.indexOf(q)>-1;a.hidden=!show;if(show)any=true;});
  box.hidden=!any;});}
 var boxes=[].slice.call(document.querySelectorAll(".checklist input[type=checkbox]"));
 var status=document.getElementById("checklistStatus");
 function ticks(){return boxes.map(function(b){return b.checked?"1":"0";}).join("");}
 function restore(){var m=location.hash.match(/checklist=([01]+)/);if(!m)return;
  boxes.forEach(function(b,i){b.checked=m[1][i]==="1";});}
 restore();
 function text(){var lines=[document.title,"Before you start",""];
  boxes.forEach(function(b){lines.push((b.checked?"[x] ":"[ ] ")+b.parentNode.textContent.trim());});
  lines.push("",location.origin+location.pathname);return lines.join("\\n");}
 function note(msg){if(status)status.textContent=msg;}
 function copy(t,msg){if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(function(){note(msg);},function(){note("Copy failed — select and copy manually.");});}else note("Copy unavailable in this browser.");}
 var c=document.getElementById("copyChecklist");if(c)c.addEventListener("click",function(){copy(text(),"Checklist copied.");});
 var d=document.getElementById("downloadChecklist");if(d)d.addEventListener("click",function(){
  var a=document.createElement("a");a.href=URL.createObjectURL(new Blob([text()],{type:"text/plain"}));
  a.download="before-you-start.txt";a.click();setTimeout(function(){URL.revokeObjectURL(a.href);},500);note("Checklist downloaded.");});
 var sh=document.getElementById("shareChecklist");if(sh)sh.addEventListener("click",function(){
  var url=location.origin+location.pathname+"#before-you-start&checklist="+ticks();
  if(navigator.share){navigator.share({title:document.title,url:url}).catch(function(){});}
  else copy(url,"Share link copied — it carries only your ticks.");});
 /* Calculators: arithmetic on the reader's inputs only; nothing stored/sent. */
 function fmtDate(d){return d.toLocaleDateString("en-GB",{day:"numeric",month:"long",year:"numeric"});}
 function inr(n){return "₹"+n.toLocaleString("en-IN",{maximumFractionDigits:0});}
 document.querySelectorAll("[data-calc='oci']").forEach(function(box){
  var input=box.querySelector("[data-oci-date]"),out=box.querySelector("[data-oci-result]");
  function run(){if(!input.value){out.textContent="";return;}
   var p=input.value.split("-"),start=new Date(+p[0],+p[1]-1,+p[2]);
   var due=new Date(start.getFullYear(),start.getMonth()+3,start.getDate());
   /* clamp month-end overflow, e.g. 30 Nov + 3 months */
   if(due.getDate()!==start.getDate())due=new Date(due.getFullYear(),due.getMonth(),0);
   var today=new Date();today.setHours(0,0,0,0);
   var days=Math.round((due-today)/86400000);
   var when=days>0?("That is "+days+" day"+(days===1?"":"s")+" from today.")
     :days===0?"That is today.":("That date passed "+(-days)+" day"+(days===-1?"":"s")+" ago.");
   out.innerHTML="<strong>3-month date: "+fmtDate(due)+".</strong> "+when+
    " Applying within 3 months of receipt is generally free; after that a US$25 fee may apply"+
    " (see the fee note below).";}
  input.addEventListener("input",run);input.addEventListener("change",run);});
 document.querySelectorAll("[data-calc='nro']").forEach(function(box){
  var interest=box.querySelector("[data-nro-interest]"),rate=box.querySelector("[data-nro-rate]"),
      extra=box.querySelector("[data-nro-extra]"),out=box.querySelector("[data-nro-result]");
  function run(){var i=parseFloat(interest.value),r=parseFloat(rate.value),e=parseFloat(extra.value);
   if(!(i>0)||!(r>=0)||!(e>=0)){out.textContent="";return;}
   var tds=i*r/100*(1+e/100);
   out.innerHTML="<strong>Estimated TDS: "+inr(tds)+"</strong> on "+inr(i)+
    " of interest, leaving "+inr(i-tds)+" credited. Estimate only — surcharge, cess, any lower"+
    " treaty rate and your final return can change the real figure.";}
  [interest,rate,extra].forEach(function(el){el.addEventListener("input",run);});});
 document.querySelectorAll("[data-calc='residency']").forEach(function(box){
  var year=box.querySelector("[data-res-year]"),four=box.querySelector("[data-res-four]"),
      cat=box.querySelector("[data-res-category]"),out=box.querySelector("[data-res-result]");
  function run(){var y=parseFloat(year.value),f=parseFloat(four.value);
   if(!(y>=0)||!(f>=0)){out.textContent="";return;}
   var threshold=cat.value==="visit"?182:cat.value==="visit-high"?120:60;
   var resident=y>=182||(y>=threshold&&f>=365);
   var why=y>=182?"182 days or more in the year"
     :(y>=threshold&&f>=365)?(threshold+" days or more in the year and 365 days or more in the preceding 4 years")
     :"neither basic test is met on these numbers";
   out.innerHTML="<strong>On these numbers, the basic tests point to "+
    (resident?"resident":"non-resident")+" in India for that year</strong> ("+why+")."+
    " Deemed-residence, RNOR and treaty rules are not covered here — check the official page"+
    " above and consult a qualified CA before acting.";}
  [year,four,cat].forEach(function(el){el.addEventListener("input",run);el.addEventListener("change",run);});});
 /* Deadline calendar: .ics built in the tab from the reader's dates only. */
 document.querySelectorAll("[data-calc='deadlines']").forEach(function(box){
  var passport=box.querySelector("[data-dl-passport]"),sale=box.querySelector("[data-dl-sale]"),
      c1l=box.querySelector("[data-dl-custom1-label]"),c1d=box.querySelector("[data-dl-custom1-date]"),
      c2l=box.querySelector("[data-dl-custom2-label]"),c2d=box.querySelector("[data-dl-custom2-date]"),
      remind=box.querySelector("[data-dl-remind]"),out=box.querySelector("[data-dl-result]"),
      btn=box.querySelector("[data-dl-download]"),status=box.querySelector("[data-dl-status]");
  function parse(v){if(!v)return null;var p=v.split("-");return new Date(+p[0],+p[1]-1,+p[2]);}
  function addMonths(d,n){var r=new Date(d.getFullYear(),d.getMonth()+n,d.getDate());
   if(r.getDate()!==d.getDate())r=new Date(r.getFullYear(),r.getMonth(),0);return r;}
  function events(){var ev=[],p=parse(passport.value),s=parse(sale.value);
   if(p)ev.push({date:addMonths(p,3),title:"OCI passport update — 3-month free window ends",
     desc:"Passport updation is generally free within 3 months of receipt of the new passport; a US$25 fee may apply after that; the one-time waiver ended 31 December 2026. Official source: https://ociservices.gov.in/onlineOCI/miscFAQs — Roots & Rules guide, not advice."});
   if(s){var due=new Date(s);due.setDate(due.getDate()+60);
     ev.push({date:due,title:"UK property sale — 60-day HMRC report due",
       desc:"Non-residents generally report a UK property sale to HMRC and pay any capital gains tax within 60 days of completion. Official source: https://www.gov.uk/report-and-pay-your-capital-gains-tax — Roots & Rules guide, not advice."});}
   [[c1l,c1d],[c2l,c2d]].forEach(function(pair){var d=parse(pair[1].value),label=pair[0].value.trim();
     if(d)ev.push({date:d,title:label||"My deadline",
       desc:"Your own deadline, entered in the Roots & Rules deadline calendar. No rule is claimed for this date — confirm it yourself."});});
   ev.sort(function(a,b){return a.date-b.date;});return ev;}
  function esc(t){return t.replace(/\\\\/g,"\\\\\\\\").replace(/;/g,"\\\\;").replace(/,/g,"\\\\,").replace(/\\\\n/g,"\\\\n");}
  function fold(line){var parts=[];while(line.length>73){parts.push(line.slice(0,73));line=" "+line.slice(73);}
   parts.push(line);return parts.join("\\r\\n");}
  function ymd(d){function pad(n){return (n<10?"0":"")+n;}
   return d.getFullYear()+pad(d.getMonth()+1)+pad(d.getDate());}
  function ics(ev){var now=new Date(),stamp=now.toISOString().replace(/[-:]/g,"").split(".")[0]+"Z";
   var alarms=remind.value==="both"?[7,1]:remind.value==="none"?[]:[+remind.value];
   var lines=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//Roots & Rules//Deadline calendar//EN","CALSCALE:GREGORIAN"];
   ev.forEach(function(e,i){var end=new Date(e.date);end.setDate(end.getDate()+1);
     lines.push("BEGIN:VEVENT","UID:roots-deadline-"+ymd(e.date)+"-"+i+"@nri.thepracticeroom.blog",
       "DTSTAMP:"+stamp,"DTSTART;VALUE=DATE:"+ymd(e.date),"DTEND;VALUE=DATE:"+ymd(end),
       fold("SUMMARY:"+esc(e.title)),fold("DESCRIPTION:"+esc(e.desc)));
     alarms.forEach(function(days){lines.push("BEGIN:VALARM","ACTION:DISPLAY",
       "TRIGGER:-P"+days+"D",fold("DESCRIPTION:"+esc(e.title)),"END:VALARM");});
     lines.push("END:VEVENT");});
   lines.push("END:VCALENDAR");return lines.join("\\r\\n")+"\\r\\n";}
  function run(){var ev=events();btn.disabled=!ev.length;
   if(!ev.length){out.textContent="";return;}
   out.innerHTML="<strong>"+ev.length+" reminder"+(ev.length===1?"":"s")+" ready:</strong><ul>"+
     ev.map(function(e){return "<li>"+fmtDate(e.date)+" — "+
       e.title.replace(/&/g,"&amp;").replace(/</g,"&lt;")+"</li>";}).join("")+"</ul>";}
  [passport,sale,c1l,c1d,c2l,c2d,remind].forEach(function(el){
   el.addEventListener("input",run);el.addEventListener("change",run);});
  btn.addEventListener("click",function(){var ev=events();if(!ev.length)return;
   var a=document.createElement("a");
   a.href=URL.createObjectURL(new Blob([ics(ev)],{type:"text/calendar"}));
   a.download="roots-and-rules-deadlines.ics";a.click();
   setTimeout(function(){URL.revokeObjectURL(a.href);},500);
   status.textContent="Calendar file downloaded — open it to add the events.";});
  run();});
 /* Portfolio snapshot: percentages of the reader's entered total only. */
 document.querySelectorAll("[data-calc='portfolio']").forEach(function(box){
  var currency=box.querySelector("[data-pf-currency]"),
      amounts=[].slice.call(box.querySelectorAll("[data-pf-amount]")),
      out=box.querySelector("[data-pf-result]"),copyBtn=box.querySelector("[data-pf-copy]"),
      dlBtn=box.querySelector("[data-pf-download]"),status=box.querySelector("[data-pf-status]");
  function rows(){var list=amounts.map(function(el){return {label:el.dataset.pfLabel,
      value:parseFloat(el.value)};}).filter(function(r){return r.value>0;});
   var total=list.reduce(function(s,r){return s+r.value;},0);
   list.forEach(function(r){r.pct=total?r.value/total*100:0;});
   list.sort(function(a,b){return b.value-a.value;});return {list:list,total:total};}
  function money(n){return currency.value+n.toLocaleString("en-GB",{maximumFractionDigits:0});}
  function snapshotText(){var r=rows();if(!r.total)return "";
   var lines=["Portfolio allocation snapshot — "+fmtDate(new Date()),
     "Percentages of the total entered ("+money(r.total)+"), one currency, no conversion.",
     "No target allocation, recommendation or tax claim. Roots & Rules guide, not advice.",""];
   r.list.forEach(function(row){lines.push(row.label+": "+money(row.value)+
     " ("+row.pct.toFixed(1)+"%)");});
   return lines.join("\\n");}
  function run(){var r=rows();copyBtn.disabled=dlBtn.disabled=!r.total;
   if(!r.total){out.textContent="";return;}
   out.innerHTML="<strong>Total entered: "+money(r.total)+"</strong> across "+
     r.list.length+" categor"+(r.list.length===1?"y":"ies")+
     ". Largest share: "+r.list[0].label+" at "+r.list[0].pct.toFixed(1)+"%."+
     r.list.map(function(row){return '<div class="alloc-row"><span>'+row.label+
       '</span><span class="alloc-track"><span class="alloc-bar" style="display:block;width:'+
       row.pct.toFixed(1)+'%"></span></span><span class="alloc-pct">'+
       row.pct.toFixed(1)+"%</span></div>";}).join("")+
     '<p class="small">Shares of your entered total only — no official or ideal percentage, '+
     "and property may not be quickly accessible cash.</p>";}
  amounts.concat([currency]).forEach(function(el){
   el.addEventListener("input",run);el.addEventListener("change",run);});
  copyBtn.addEventListener("click",function(){var t=snapshotText();if(!t)return;
   if(navigator.clipboard&&navigator.clipboard.writeText){
     navigator.clipboard.writeText(t).then(function(){status.textContent="Snapshot copied.";},
       function(){status.textContent="Copy failed — use Download instead.";});
   }else status.textContent="Copy unavailable in this browser — use Download instead.";});
  dlBtn.addEventListener("click",function(){var a=document.createElement("a");
   a.href=URL.createObjectURL(new Blob([snapshotText()],{type:"text/plain"}));
   a.download="portfolio-allocation-snapshot.txt";a.click();
   setTimeout(function(){URL.revokeObjectURL(a.href);},500);
   status.textContent="Snapshot downloaded.";});
  run();});
})();
</script>"""

def page_html(p):
    url = f"{BASE}/guides/{p['slug']}/"
    title = html.escape(p["title"]); desc = html.escape(p["desc"])
    src_items = "".join(
        f'<li><a href="{u}" target="_blank" rel="noopener noreferrer">{html.escape(l)}</a>'
        + (f" ({html.escape(n)})" if n else "") + "</li>" for l,u,n in p["sources"])
    extra = f'<p class="small">{html.escape(p["extra_sources_note"])}</p>' if p.get("extra_sources_note") else ""
    rel = "".join(f'<li><a href="../{r}/">{html.escape(BY_SLUG[r]["title"])}</a><br><span class="small">{html.escape(RELATED_WHY[p["slug"]].get(r,""))}</span></li>' for r in p["related"])
    checks = "".join(f'<label><input type="checkbox"> {html.escape(c)}</label>' for c in CHECKLISTS[p["slug"]])
    ld = json.dumps({"@context":"https://schema.org","@type":"Article","headline":p["title"],
        "description":p["desc"],"inLanguage":"en-GB","dateModified":CHECKED_ISO,
        "mainEntityOfPage":url,"author":{"@type":"Organization","name":"Roots & Rules"},
        "publisher":{"@type":"Organization","name":"Roots & Rules"}}, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="en-GB" data-theme="system">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="description" content="{desc}" />
<link rel="canonical" href="{url}" />
<meta property="og:type" content="article" />
<meta property="og:site_name" content="Roots &amp; Rules" />
<meta property="og:title" content="{title} — Roots &amp; Rules" />
<meta property="og:description" content="{desc}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{BASE}/og-cover.jpg" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="theme-color" content="#004d60" />
<link rel="icon" href="../../favicon-32.png" />
<link rel="apple-touch-icon" href="../../apple-touch-icon.png" />
<title>{title} — Roots &amp; Rules</title>
<script type="application/ld+json">{ld}</script>
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
{header_html()}
<main>
{search_html()}
<p class="crumbs"><a href="{BASE}/">Home</a> › <a href="../">Guides</a> › {title}</p>
<h1>{title}</h1>
<p class="lede">{html.escape(p["lede"])}</p>
{disclaimer_for(p['slug'])}
{p["body"]}
{CALCULATORS.get(p["slug"], "")}
<h2 id="before-you-start">Before you start</h2>
<p>Tick things off as you gather them. You can copy, download or share the list — nothing is
stored by this site, and you do not need to sign in.</p>
<div class="checklist">{checks}
<div class="actions"><button class="btn" type="button" id="copyChecklist">Copy checklist</button><button class="btn" type="button" id="downloadChecklist">Download</button><button class="btn" type="button" id="shareChecklist">Share link</button></div>
<p class="status" id="checklistStatus" aria-live="polite"></p></div>
<h2>See what may apply to you</h2>
<p>New here, or not sure where you fit? Answer a few simple questions — no names, no sign-in —
and see the general information that may apply to you.</p>
<p><a class="cta" href="{BASE}/#{TOPIC[p['slug']]}">Build my guide →</a></p>
<p class="small">Spotted an error or something missing? <a href="{BASE}/#feedbackPanel">Give feedback on this guide</a>.</p>
<h2>Official pages to check</h2>
<ul>{src_items}</ul>{extra}
<h2>Related guides</h2>
<ul>{rel}</ul>
</main>
{footer_html("../")}
</div>
{tabbar_html()}
{footer_js()}
</body>
</html>
"""

def hub_html():
    url = f"{BASE}/guides/"
    desc = "Plain-language Roots & Rules guides: OCI update after a new passport, PAN residential status, NRE vs NRO, inheriting in India from the UK, first OCI, OCI for a minor child, returning to India from the UK, UK pensions and ISAs, keeping or selling UK property, Indian income under the UK FIG regime, ancestry and old family records, a deadline calendar tool and a portfolio allocation snapshot tool. General information, not advice."
    items = "".join(f'<li><a href="{p["slug"]}/">{html.escape(p["title"])}</a><br><span class="small">{html.escape(p["lede"])}</span></li>' for p in PAGES)
    return f"""<!doctype html>
<html lang="en-GB" data-theme="system">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="description" content="{html.escape(desc)}" />
<link rel="canonical" href="{url}" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Roots &amp; Rules" />
<meta property="og:title" content="Guides — Roots &amp; Rules" />
<meta property="og:description" content="{html.escape(desc)}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{BASE}/og-cover.jpg" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="theme-color" content="#004d60" />
<link rel="icon" href="../favicon-32.png" />
<link rel="apple-touch-icon" href="../apple-touch-icon.png" />
<title>Guides — Roots &amp; Rules</title>
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
{header_html()}
<main>
{search_html()}
<p class="crumbs"><a href="{BASE}/">Home</a> › Guides</p>
<h1>NRI and OCI rules, in plain language</h1>
<p class="lede">Short guides to the questions that come up most, in plain words. New here?
Pick the guide that matches your question — or build your own guide below and we will point you
to the parts that may apply to you. No names, no sign-in.</p>
{DISCLAIMER}
<ul>{items}</ul>
<h2>Calculators and tools</h2>
<p>Local-only tools on the guide pages — figures and dates stay in your tab, nothing is sent or
stored, and each one links the official source behind its rule. They also appear as cards in
<a href="{BASE}/#myGuide">My guide</a> when your answers make them relevant.</p>
<ul>
<li><a href="oci-update-new-passport/">OCI passport-update deadline calculator</a><br><span class="small">Date the new passport was received → the 3-month free-update window and US$25 late fee position.</span></li>
<li><a href="nre-vs-nro/">NRO interest TDS estimate calculator</a><br><span class="small">Interest × 30% plus surcharge/cess, with the treaty-rate caveat.</span></li>
<li><a href="returning-to-india-from-uk/">Residency day-count checker</a><br><span class="small">Days this year and the preceding four against the 182/60/120-day basic tests.</span></li>
<li><a href="deadline-calendar/">Deadline calendar (.ics) tool</a><br><span class="small">Your dates → a calendar file with reminders: OCI 3-month window, UK property 60-day report, and your own deadlines.</span></li>
<li><a href="portfolio-allocation-snapshot/">Portfolio allocation snapshot tool</a><br><span class="small">Balances in one currency → percentages of your entered total. No target, no recommendation, no tax claim.</span></li>
</ul>
<p><a class="cta" href="{BASE}/#myGuide">Build my guide →</a></p>
<p class="small">Spotted an error or something missing? <a href="{BASE}/#feedbackPanel">Give feedback</a></p>
</main>
{footer_html("./")}
</div>
{tabbar_html()}
{footer_js()}
</body>
</html>
"""

for p in PAGES:
    d = ROOT/"guides"/p["slug"]; d.mkdir(parents=True, exist_ok=True)
    (d/"index.html").write_text(page_html(p), encoding="utf-8")
    print("wrote", d/"index.html")
(ROOT/"guides"/"index.html").write_text(hub_html(), encoding="utf-8")
print("wrote hub")

urls = [(f"{BASE}/","1.0"),(f"{BASE}/guides/","0.8")] + [(f"{BASE}/guides/{p['slug']}/","0.8") for p in PAGES]
sm = ['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u,pr in urls:
    sm.append(f"  <url><loc>{u}</loc><lastmod>{CHECKED_ISO}</lastmod><changefreq>monthly</changefreq><priority>{pr}</priority></url>")
sm.append("</urlset>")
(ROOT/"sitemap.xml").write_text("\n".join(sm)+"\n", encoding="utf-8")
print("wrote sitemap", len(urls), "urls")
