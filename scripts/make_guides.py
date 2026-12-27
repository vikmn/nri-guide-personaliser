#!/usr/bin/env python3
"""Generate static SEO/guide pages for Roots & Rules from existing card content.
Content is transcribed/condensed only from content/cards/*.js (checked 25 Dec 2026).
No new claims. Run once; output committed as static HTML under guides/."""
import html, json, pathlib
ROOT = pathlib.Path.home()/"workspace/nri-app-deploy"
BASE = "https://nri.thepracticeroom.blog"
CHECKED = "25 December 2026"

CSS = """
:root{--petrol:#004d60;--deep:#06222b;--amber:#e89d3d;--cream:#fff6e6;--paper:#fffdf7;--ink:#16333d;--muted:#4c6470;--line:#e8dcc3}
*{box-sizing:border-box}body{margin:0;font-family:Georgia,'Times New Roman',serif;color:var(--ink);background:var(--cream);line-height:1.65}
header{background:var(--petrol);color:#fff;padding:14px 20px}header a{color:#fff;text-decoration:none;font-weight:bold}
header .tag{display:block;font-size:.85rem;font-weight:normal;opacity:.85}
main{max-width:760px;margin:0 auto;padding:28px 20px 48px;background:var(--paper)}
h1{font-size:2rem;line-height:1.2;margin:.2em 0 .4em;color:var(--deep)}
h2{font-size:1.3rem;margin:1.6em 0 .4em;color:var(--petrol);border-bottom:2px solid var(--amber);padding-bottom:.2em}
a{color:var(--petrol)}li{margin:.35em 0}
.lede{font-size:1.12rem}.crumbs{font-size:.9rem;color:var(--muted)}
.callout{background:var(--cream);border-left:4px solid var(--amber);padding:14px 18px;margin:20px 0}
.cta{display:inline-block;background:var(--petrol);color:#fff;padding:12px 20px;border-radius:8px;text-decoration:none;font-weight:bold;margin:8px 0}
.small{font-size:.9rem;color:var(--muted)}footer{max-width:760px;margin:0 auto;padding:20px;font-size:.9rem;color:var(--muted)}
table{border-collapse:collapse;width:100%;margin:12px 0}th,td{border:1px solid var(--line);padding:10px;text-align:left;vertical-align:top}th{background:var(--cream)}
@media (prefers-color-scheme:dark){body{background:var(--deep);color:#e8f0f2}main{background:#07303c}h1{color:#fff}h2{color:var(--amber)}a{color:#9fd8e8}.callout{background:#0a3d4d}th{background:#0a3d4d}th,td{border-color:#14505f}.small,footer,.crumbs{color:#b7cdd4}.cta{background:var(--amber);color:var(--deep)}}
"""

DISCLAIMER = f"""<div class="callout"><strong>A guide, not advice.</strong> Roots &amp; Rules is a
plain-language guide drawn from publicly available information. It shows general information that
may be relevant and what to check — it is not tax, legal or financial advice about your own
circumstances, and a guide cannot know your full situation. Rules were last checked against
official sources on {CHECKED}, but they can change between checks, so confirm the official source
named below before acting. For income and double-tax-treaty questions in particular, consult a
qualified chartered accountant (CA) or other qualified adviser on your own facts.</div>"""

# slug, title, description, lede, body_html, sources[(label,url,note)], related[slugs]
PAGES = []

PAGES.append(dict(
 slug="oci-update-new-passport",
 title="OCI update after a new passport: what to do, and by when",
 desc="Got a new passport? How OCI Passport Particulars Updation generally works, the 3-month free window, the late-penalty waiver to 31 December 2026, and when personal-particulars update applies instead. General information, not advice.",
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
is currently waived for applications received by <strong>31 December 2026</strong> — so a backlog
may be worth clearing before that date. Check the current position on the official portal and
your consulate's circulars.</li>
<li><strong>Keep the acknowledgement.</strong> Travel to and from India is officially not
restricted while a passport update is processing — carry the OCI card, your current passport and
the update acknowledgement.</li>
<li><strong>Once approved, download the updated e-OCI</strong> from the portal. New and corrected
records are issued as e-OCI (physical booklet printing was discontinued in July 2026; existing
booklets remain valid, per the sources checked).</li>
<li><strong>Then finish the downstream records.</strong> Updating OCI fixes exactly one record.
Your old passport number may also sit in your PAN record, bank/broker/fund KYC, residence-status
records and bookings — each institution updates separately, and a stale number can stall re-KYC
or check-in. Keep the cancelled old passport as the proof chain linking old and new numbers.</li>
</ol>
<h2>When it is not just a number update</h2>
<p>If your name, spelling, date or place of birth, gender, nationality, or parent/spouse details
changed on the new passport, that is generally <strong>Personal Particulars Updation</strong>
under Miscellaneous Services, with proof of the change — not the simple passport-number update.
If your OCI came through the spouse route, check whether your mission asks for evidence the
marriage is still subsisting with the update. A lost, stolen or damaged passport is a different
route again: report it to the issuing authority first, then run the same update cascade once the
replacement arrives.</p>
<h2>What to gather before you start</h2>
<ul><li>New passport photo page scan</li><li>A recent passport-style photograph</li>
<li>The certificate behind any detail change (marriage/divorce certificate, name-change proof,
birth-record correction), where that applies</li></ul>
""",
 sources=[("OCI Services — Miscellaneous Services FAQs","https://ociservices.gov.in/onlineOCI/miscFAQs","passport updates, fees, waiver"),
          ("OCI Services — e-OCI FAQs","https://ociservices.gov.in/onlineOCI/eOCICardFAQs",""),
          ("Consulate General of India, Birmingham — recent circulars","https://www.cgibirmingham.gov.in/page/recent-circulars/","e-OCI, fee waiver")],
 related=["first-oci","minor-child-oci","pan-shows-resident"]))

PAGES.append(dict(
 slug="pan-shows-resident",
 title="PAN record shows you as resident in India? How non-residents generally fix it",
 desc="Your PAN card shows no residential status — the record behind it does. The two separate fixes (e-filing profile and PAN correction), checking operative status, and the non-resident Aadhaar-linking exemption. General information, not tax advice.",
 lede="If you live overseas but your PAN record still looks resident, there are generally two separate fixes — and neither one cascades to your bank or broker KYC.",
 body="""
<h2>The short version</h2>
<p>The PAN card itself shows no residential status or address; the record behind it does. Status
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
<li><strong>Residential status:</strong> e-filing portal → My Profile → set Residential Status to
Non-Resident.</li>
<li><strong>Address on the PAN record:</strong> PAN correction (Form CR-01 via Protean/UTIITSL),
giving a foreign address for communication, your passport number (generally mandatory for NRIs)
and overseas address proof. In the sources checked, e-PAN only was roughly ₹66–72, and a
physical card sent abroad roughly ₹1,011–1,017 — check current fees before applying.</li>
<li><strong>Then update KYC separately</strong> with each bank, broker and fund house; the PAN
fix does not flow through to them.</li>
</ol>
<h2>If the PAN is inoperative</h2>
<p>PANs often go inoperative over Aadhaar linking — but non-residents are generally exempt from
that requirement if they meet the non-resident conditions. The usual fix may be evidencing
non-residence rather than linking: set the residential status to Non-Resident on the e-filing
portal, and if it stays inoperative, write to your Jurisdictional Assessing Officer with a PAN
copy and proof of non-residence (passport, visa or foreign address proof). Check the current
official guidance for your status before acting — and if a bank or broker asks you to link, ask
which rule they say applies to your status.</p>
<h2>No PAN yet?</h2>
<p>You may need a PAN for much of financial life in India — property, demat, mutual funds, and
any inheritance you later sell. Applying in the non-resident category from the start, with your
foreign address, generally avoids the correction above. In the sources checked, the forms were
Form 95 (foreign citizens, including OCI holders) or Form 93 (Indian citizens) via
Protean/UTIITSL — check the current form numbers on the Income Tax Department site.</p>
<h2>What to gather before you start</h2>
<ul><li>Passport and overseas address proof</li><li>Your e-filing login (or PAN and date of
birth to register)</li><li>A list of banks/brokers whose KYC also needs updating</li></ul>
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
<h2>What to gather before you start</h2>
<ul><li>Statements for each account, and where each credit comes from</li>
<li>TDS certificates and bank interest certificates, if Indian income is involved</li></ul>
""",
 sources=[("Income Tax Department — income-tax forms","https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-forms","current form numbers")],
 related=["pan-shows-resident","inheriting-in-india-from-uk","first-oci"],
 extra_sources_note="Also checked against RBI Master Directions (FEMA accounts and repatriation), named in the guide."))

PAGES.append(dict(
 slug="inheriting-in-india-from-uk",
 title="Inheriting property or money in India while living in the UK",
 desc="Transmission first, decisions second: wills, nominations, legal-heir/probate paperwork, mutation, later capital gains, repatriation caps and the UK reporting side — in general terms. Not tax or legal advice.",
 lede="Inheritance in India generally runs on paperwork, not tax: nominations, wills and clean titles decide how smoothly assets transmit to heirs — and the UK side has its own reporting to check.",
 body="""
<h2>The short version</h2>
<p>India does not currently have a separate inheritance or estate tax in the sources checked for
this guide, but other taxes, reporting and paperwork may still apply. Capital gains tax may arise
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
          ("Income Tax Department — income-tax forms","https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-forms","current form numbers")],
 related=["nre-vs-nro","pan-shows-resident","minor-child-oci"],
 extra_sources_note="Succession, probate and transmission procedures are generally state-court / bank / depository matters; repatriation was also checked against RBI Master Directions (FEMA)."))

PAGES.append(dict(
 slug="first-oci",
 title="Getting your first OCI: eligibility first, then documents",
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
<h2>Applying, in outline</h2>
<ol>
<li>Apply online at ociservices.gov.in (fresh OCI registration): personal and passport details,
photo and signature to the stated sizes, and uploads of supporting documents.</li>
<li>Then follow your local route — Indian consulate, its service provider (such as VFS), or FRRO
in India — to submit, show originals and give biometrics where required. Fees and processing
times vary by country, so check your mission's page and avoid booking travel around an assumed
issue date.</li>
<li>While you wait, use an e-Visa for any India trip — applying for OCI does not itself give you
entry.</li>
<li>If your passport is renewed while the application is pending, tell the mission/service
provider — the OCI record needs to end up linked to the passport you will travel on.</li>
<li>Once granted: travel on the OCI card with your current passport, update OCI online within
3 months of every future passport renewal, and then sort PAN, bank and broker records in your
new status.</li>
</ol>
<p>Old PIO card? PIO cards stopped being valid for entry to or exit from India after
31 December 2025 and conversion has ended, per the sources checked — the route now is a fresh
OCI application, with the PIO card as supporting evidence of origin.</p>
<h2>What to gather before you start</h2>
<ul><li>Current passport and address proof</li>
<li>Proof of Indian origin — old Indian passport(s) in the family, or other official origin/birth
records your mission accepts</li>
<li>Spouse route: registered marriage certificate and your spouse's passport/OCI card</li></ul>
""",
 sources=[("Embassy of India — OCI eligibility and services","https://indianembassyusa.gov.in/consular-services/oci",""),
          ("OCI Services portal","https://ociservices.gov.in/onlineOCI/","fresh registration"),
          ("Consulate General of India, Birmingham — recent circulars","https://www.cgibirmingham.gov.in/page/recent-circulars/","PIO cards, e-OCI")],
 related=["oci-update-new-passport","minor-child-oci","nre-vs-nro"]))

PAGES.append(dict(
 slug="minor-child-oci",
 title="OCI for a minor child: eligibility, documents and passport renewals",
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
<li>Consent paperwork — check whose consent your mission requires, and its current document
list, before applying</li>
</ul>
<p>Applying generally follows the same outline as a first OCI: online registration at
ociservices.gov.in, then your local consulate/service-provider route to submit, show originals
and give biometrics where required. Fees and processing times vary by country.</p>
<h2>Every passport renewal means an OCI update</h2>
<p>Each new passport number generally must be updated on the child's OCI record online —
whatever their age. There is no physical re-issue cycle at 20 any more; after 20, biometrics may
be taken at update or on first entry/departure after it.</p>
<ol>
<li>At each child passport renewal: OCI Passport Particulars Updation within 3 months (free in
that window; the US$25 late penalty is currently waived until 31 December 2026), with the new
passport photo page and a recent photo.</li>
<li>Name or other particulars changed on the child's new passport: Personal Particulars
Updation with the supporting certificate instead.</li>
<li>Travel while the update processes is generally allowed — carry the child's OCI card, current
passport and acknowledgement.</li>
<li>School, airline and residence-status records for the child may quote the old number too —
update those in the same pass, and diarise each child's passport expiry separately.</li>
</ol>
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
          ("OCI Services — Miscellaneous Services FAQs","https://ociservices.gov.in/onlineOCI/miscFAQs","passport updates, fees, waiver"),
          ("OCI Services — e-OCI FAQs","https://ociservices.gov.in/onlineOCI/eOCICardFAQs","")],
 related=["first-oci","oci-update-new-passport","inheriting-in-india-from-uk"]))

BY_SLUG = {p["slug"]: p for p in PAGES}

def page_html(p):
    url = f"{BASE}/guides/{p['slug']}/"
    title = html.escape(p["title"]); desc = html.escape(p["desc"])
    src_items = "".join(
        f'<li><a href="{u}" target="_blank" rel="noopener noreferrer">{html.escape(l)}</a>'
        + (f" ({html.escape(n)})" if n else "") + "</li>" for l,u,n in p["sources"])
    extra = f'<p class="small">{html.escape(p["extra_sources_note"])}</p>' if p.get("extra_sources_note") else ""
    rel = "".join(f'<li><a href="../{s}/">{html.escape(BY_SLUG[s]["title"])}</a></li>' for s in p["related"])
    ld = json.dumps({"@context":"https://schema.org","@type":"Article","headline":p["title"],
        "description":p["desc"],"inLanguage":"en-GB","dateModified":"2026-12-27",
        "mainEntityOfPage":url,"author":{"@type":"Organization","name":"Roots & Rules"},
        "publisher":{"@type":"Organization","name":"Roots & Rules"}}, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="en-GB">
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
<header><a href="{BASE}/">Roots &amp; Rules<span class="tag">OCI, PAN, tax &amp; inheritance guide for NRIs — a guide, not advice</span></a></header>
<main>
<p class="crumbs"><a href="{BASE}/">Home</a> › <a href="../">Guides</a> › {title}</p>
<h1>{title}</h1>
<p class="lede">{html.escape(p["lede"])}</p>
{DISCLAIMER}
{p["body"]}
<h2>See what may apply to you</h2>
<p>This page is general information. The Roots &amp; Rules guide asks a few questions (no names,
no sign-in, answers stay in your tab) and shows the general information relevant to your answers,
with a “Before you start” checklist you can copy, download or share as a link.</p>
<p><a class="cta" href="{BASE}/">Build my guide →</a></p>
<h2>Official sources to check</h2>
<ul>{src_items}</ul>{extra}
<p class="small">Rules last checked against official sources on {CHECKED}; next monthly check
due 1 January 2027. Anything that could not be verified is left out or written as a check-first
prompt naming where to confirm it.</p>
<h2>Related guides</h2>
<ul>{rel}</ul>
</main>
<footer>Roots &amp; Rules — plain-language guide to OCI, PAN, tax and inheritance in India, drawn
from publicly available information. General information only — not tax, legal or financial
advice. <a href="{BASE}/">Open the guide</a> · <a href="../">All guides</a></footer>
</body>
</html>
"""

def hub_html():
    url = f"{BASE}/guides/"
    desc = "Plain-language Roots & Rules guides: OCI update after a new passport, PAN residential status, NRE vs NRO, inheriting in India from the UK, first OCI, and OCI for a minor child. General information, not advice."
    items = "".join(f'<li><a href="{p["slug"]}/">{html.escape(p["title"])}</a><br><span class="small">{html.escape(p["lede"])}</span></li>' for p in PAGES)
    return f"""<!doctype html>
<html lang="en-GB">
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
<header><a href="{BASE}/">Roots &amp; Rules<span class="tag">OCI, PAN, tax &amp; inheritance guide for NRIs — a guide, not advice</span></a></header>
<main>
<p class="crumbs"><a href="{BASE}/">Home</a> › Guides</p>
<h1>NRI and OCI rules, in plain language</h1>
<p class="lede">Short guides to the questions that come up most — each one drawn from publicly
available information, checked against official sources, and linked into the full guide where you
can see what may apply to your answers.</p>
{DISCLAIMER}
<ul>{items}</ul>
<p><a class="cta" href="{BASE}/">Build my guide →</a></p>
<p class="small">Rules last checked against official sources on {CHECKED}.</p>
</main>
<footer>Roots &amp; Rules — general information only, not tax, legal or financial advice.
<a href="{BASE}/">Open the guide</a></footer>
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
    sm.append(f"  <url><loc>{u}</loc><lastmod>2026-12-27</lastmod><changefreq>monthly</changefreq><priority>{pr}</priority></url>")
sm.append("</urlset>")
(ROOT/"sitemap.xml").write_text("\n".join(sm)+"\n", encoding="utf-8")
print("wrote sitemap", len(urls), "urls")
