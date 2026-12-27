  /* OCI */
  if(has("status","oci") || has("childStatus","oci")){
    if(has("status","oci")){
      card("watch","OCI","OCI doesn't expire — no renewal cycle, but there are trigger events",
        "OCI is a lifelong visa: the card has no expiry date and there is nothing to renew every few years, unlike a normal visa. What does need action is change — a new passport, turning 20, a legal name change, or a lost/damaged card. Travel always needs the OCI card plus a currently valid passport; an expired passport grounds you even though the OCI itself is fine.",
        ["New passport, same details (any age — child, adult, over 50): Passport Particulars Updation online within 3 months, uploading the new passport photo page and a recent photo. Free in that window; the US$25 late penalty is currently waived until 31 December 2026",
         "After age 20 you may also have to give biometrics to the mission/FRRO at update, or on first entry/departure after it — that replaces the old age-20/age-50 re-issue triggers",
         "Name, date/place of birth, gender, nationality or parent/spouse details changed: that's Personal Particulars Updation under Miscellaneous Services, with proof of the change — not the simple passport-number update",
         "Travel while a passport update is processing: officially no restriction — travel on the OCI card plus your current passport, and keep the update acknowledgement handy",
         "Once approved, download the updated e-OCI from the portal; card lost, stolen or damaged is also a Miscellaneous Services case — new and corrected records are issued as e-OCI (physical booklet printing was discontinued in July 2026; existing booklets remain valid), and use an e-Visa for a trip in the meantime if you can't evidence OCI",
         "Old OCI visa sticker in an expired passport instead of a card/e-OCI record: check your mission's current guidance before travelling — don't assume the sticker alone is accepted",
         "OCI can be cancelled in circumstances set out in law and must be surrendered if you take Indian citizenship — neither is a 'renewal', but both end it"],
        "Your passport expiry date — that's the date that actually drives OCI action");
    }
    if(has("age","near50") || has("age","50plus")){
      card("next","OCI","Reaching 50 — or 20 — no longer means a new OCI card",
        "The old age-based re-issue rules (once after 20, once after 50) have been dispensed with. At every passport renewal, whatever your age, you update the OCI record online instead, then download the updated e-OCI once approved. The one age-linked step left is biometrics after 20, at update or on first entry/departure after it.",
        ["On each new passport: Passport Particulars Updation under OCI Miscellaneous Services (ociservices.gov.in) — new passport photo page plus a recent photo",
         "Do it within 3 months of the new passport being issued — it's free; the US$25 late penalty is waived until 31 December 2026, so a backlog is worth clearing now",
         "Travel on your existing OCI card plus your current passport in the meantime — no restriction while the update processes"],
        "Your current passport expiry date — that sets your real deadline");
    }
    if(has("passport","recent") && has("status","oci")){
      card("now","OCI","Update your OCI with your new passport — free window open",
        "You renewed within the last 3 months, so the online OCI passport update is free. If any personal detail on the new passport differs from your OCI record, use Personal Particulars Updation instead — see the passport-scenarios card in your guide.",
        ["OCI Miscellaneous Services → Passport Particulars Updation → upload new passport photo page + recent photograph",
         "If your OCI came through the spouse route, check whether your mission asks for evidence the marriage is still subsisting (such as your spouse's passport/OCI details) with the update",
         "Keep the acknowledgement — travel to/from India is allowed while the update processes; download the updated e-OCI once approved"],
        "New passport photo page scan and a recent passport-style photo");
    }
    if(has("passport","late") && has("status","oci")){
      card("now","OCI","Your OCI still points at your old passport",
        "The free 3-month window has passed and a US$25 late penalty normally applies — but it is currently waived until 31 December 2026, so clear the backlog now rather than paying later. Travel on your OCI plus current passport in the meantime.",
        ["Complete Passport Particulars Updation under OCI Miscellaneous Services while the waiver runs",
         "Changed name/nationality/other particulars as well? That's Personal Particulars Updation with proof of the change",
         "Keep the acknowledgement until the updated e-OCI is downloadable"],
        "New passport photo page scan and a recent passport-style photo");
    }
    watchItem("OCI miscellaneous-services rules, fees and amnesties","ociservices.gov.in and your Indian consulate");
  }
  if(has("status","pio")){
    card("now","OCI","PIO card? Apply afresh for OCI — conversion has ended",
      "PIO cards stopped being valid for entry to or exit from India after 31 December 2025, and the PIO-to-OCI conversion service was discontinued at the same time. The route now is a fresh New OCI Registration application; your old PIO card can support proof of Indian origin, but it is not a travel document or a shortcut.",
      ["Apply for fresh OCI registration via ociservices.gov.in / your consulate — there is no conversion route any more",
       "Use an e-Visa for any India trip until OCI is granted",
       "Keep the old PIO card as supporting evidence of Indian origin"],
      "PIO card, current passport, proof of Indian origin");
  }
  if(has("status","considering") || has("status","none") ||
     (has("goals","getoci") && !has("status","oci") && !has("status","nri") && !has("status","pio"))){
    var ociRoute = state.ociRoute;
    var routeStep = ociRoute === "former"
      ? "Former-citizen route: your old Indian passport is the core proof. If you took foreign citizenship and haven't formally renounced/surrendered the Indian passport, sort that first — missions generally require it before a first OCI"
      : ociRoute === "descent"
      ? "Descent route: prove the chain — your birth certificate naming your parent, plus your parent's/grandparent's Indian passport, or other official proof of origin your mission accepts if no passport survives. Each generation you claim through needs a document linking it to the next"
      : ociRoute === "spouse"
      ? "Spouse route: registered marriage certificate showing the marriage has subsisted continuously for at least 2 years immediately before applying, your spouse's Indian passport or OCI card — prior security clearance applies, so expect extra checks and confirm your mission's current document list"
      : ociRoute === "minor"
      ? "Minor route: the child's birth certificate naming both parents, parents' passports and OCI/citizenship proof, and consent paperwork — check whose consent your mission requires"
      : "First work out your route: former Indian citizen, descent from one (child / grandchild / great-grandchild), minor child of an Indian citizen or of a person eligible for OCI, or spouse of an Indian citizen/OCI holder (registered marriage subsisting 2+ years). One exclusion to check early: a parent, grandparent or great-grandparent who was a citizen of Pakistan, Bangladesh or another notified country rules OCI out";
    card(has("status","considering") ? "now" : "next","OCI","Getting your first OCI: eligibility first, then documents",
      "OCI gives lifelong visa-free travel to India and parity with NRIs on most economic matters — accounts, investments, residential property — but it is not citizenship: no voting, no government jobs, no buying agricultural land. Gather the proof-of-origin documents before you start the form — they are the part that takes longest to assemble.",
      [routeStep,
       "Apply online at ociservices.gov.in (fresh OCI registration): personal and passport details, photo and signature to the stated sizes, and uploads of your supporting documents",
       "Then follow your local route — Indian consulate, its service provider (such as VFS), or FRRO in India — to submit, show originals and give biometrics where required. Fees and processing times vary by country, so check your mission's page and don't book travel around an assumed issue date",
       "While you wait, use an e-Visa for any India trip — applying for OCI doesn't itself give you entry",
       "If your passport is renewed while the application is pending, tell the mission/service provider — the OCI record must end up linked to the passport you'll travel on, not the cancelled one",
       "Once granted: travel on the OCI card with your current passport, update OCI online within 3 months of every future passport renewal, and then sort PAN, bank and broker records in your new status"],
      ociRoute === "spouse" ? "Registered marriage certificate, spouse's passport/OCI card, your current passport and address proof"
        : ociRoute === "minor" ? "Child's birth certificate and passport, both parents' passports and status proof"
        : "Your current passport and address proof, plus proof of Indian origin — old Indian passport(s) in the family, or other official origin/birth records your mission accepts");
    watchItem("OCI eligibility, fees and application process","ociservices.gov.in and your Indian consulate / its service provider");
  }
  if(has("status","nri")){
    card("watch","Status","Indian passport abroad: renewal and the records behind it",
      "As an NRI citizen you keep full property and investment rights, but your accounts and tax status must reflect non-residence — and an Indian passport renewal abroad changes your passport number, which other records still point at.",
      ["Renew/re-issue through the Indian mission covering where you live (usually via its service provider): apply before expiry where you can, and check whether the mission requires police verification",
       "Name, address or spouse-name change on the new passport needs its supporting proof at application — a spelling that then differs from PAN/bank records creates KYC mismatches",
       "After issue: update residence status/visa records where you live, PAN record passport number, and bank/broker KYC — see the passport cascade card in your guide",
       "Visas in the cancelled old passport: check each issuing country's rule — some stay valid if you carry both passports, some need transfer or re-issue",
       "Convert any resident savings accounts to NRO — holding a resident account as an NRI breaches FEMA",
       "If you take foreign citizenship you cannot renew the Indian passport: surrender it, get the surrender certificate, then OCI is the route"],
      "Passport expiry date and list of any Indian accounts still in resident form");
  }

