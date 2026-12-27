  /* Children & minors */
  if(hasKids){
    var ages = (state.childAges || []).map(function(a){ return label("childAges", a); }).join(", ");
    card("next","Children","Minors and India: the rules that apply to your " +
        (has("children","one") ? "child" : "children") + (ages ? " (age band " + ages + ")" : ""),
      "Children sit in a different rulebook in both countries — status documents renew more often, their income may be clubbed with a parent's for Indian tax, depending on the rules and exceptions, and assets in their name can't simply be sold by a parent.",
      ["Income clubbing: a minor's income is generally clubbed with the higher-earning parent's in India (section 99(1)(c) of the Income-tax Act, 2025), with a small ₹1,500-per-child exemption — gifts from parents do not by themselves create a separate tax-free pot — check the clubbing rules for your circumstances",
       "A minor can have a PAN (applied for by a guardian) and NRE/NRO accounts operated by a guardian; mutual fund folios in a minor's name need guardian KYC and freeze for re-KYC when the child turns 18",
       "Check how deposits into a minor's PPF count against annual deposit limits before funding it heavily",
       "Property inherited by a minor: a guardian generally needs court permission to sell or mortgage it (Hindu Minority and Guardianship Act / Guardians and Wards Act) — plan who holds what, and consider whether a trust fits better"],
      "Children's age bands and status (already captured) — no names needed");
    if(has("childStatus","oci")){
      card(has("passportChange","child") ? "now" : "next","Children · OCI",
        has("passportChange","child") ? "Child's passport renewed: update their OCI record every time"
          : "Child with OCI: update their record at every passport renewal",
        "Each new passport number must be updated on the child's OCI record online — whatever their age. There's no physical re-issue cycle at 20 any more; after 20, biometrics may be taken at update or on first entry/departure after it.",
        ["At each child passport renewal: OCI Passport Particulars Updation within 3 months (free; late penalty waived until 31 December 2026), with new passport photo page and recent photo",
         "Name or other particulars changed on the child's new passport: Personal Particulars Updation with the supporting certificate instead",
         "Travel while the update processes is allowed — carry the child's OCI card, current passport and acknowledgement",
         "School, airline and residence-status records for the child quote the old number too — update those in the same pass"],
        "Each child's passport expiry date");
      watchItem("OCI passport-update rules for minors and e-OCI","ociservices.gov.in and your consulate");
    }
    if(has("childStatus","none") || has("childStatus","mixed")){
      card("next","Children · OCI","Children without OCI: visa or OCI?",
        "A minor child of an Indian citizen, or of a person eligible for OCI, may be eligible in their own right — check the exact category. For occasional trips an e-Visa may be simpler; for long stays, study, or future inheritance, OCI removes friction — including opening accounts and holding inherited assets later.",
        ["Check eligibility through either parent",
         "Weigh trip frequency and any long-stay plans"],
        "How often they travel to India and for how long");
    }
    if(has("childStatus","indian")){
      card("watch","Children","Indian-citizen children abroad",
        "Keep their passport renewals, and any registration requirements in " + home + ", on the same diary as your own documents. If they later take another citizenship, OCI becomes the route back — with its own timelines.",
        ["Track each passport expiry date",
         "Note the OCI option if citizenship changes"],
        "Passport expiry dates");
    }
    if(has("childPlans","accounts")){
      card("next","Children · money","Accounts and investments in a child's name",
        "Possible in India (guardian-operated NRE/NRO, minor mutual-fund folios) and in " + home +
        (res === "uk" ? " (Junior ISA — generally tax-advantaged under current UK rules for eligible children, and generally locked until 18; check eligibility and limits)" : "") +
        " — but remember clubbing in India and that the money becomes legally theirs at 18 in most structures. Decide whether that's the intent before funding heavily.",
        ["Compare: your name earmarked for them vs their name vs a trust",
         "If using minor folios, set a reminder for the 18th-birthday re-KYC"],
        "Rough amounts and what the money is for (education, first home, general)");
    }
    if(has("childPlans","inherit")){
      card("next","Children · inheritance","If Indian assets may pass to your children",
        "Nominations can't be made in favour of a minor without appointing a guardian for the nomination, and inherited property in a minor's name is hard to sell without court permission. Wills that route assets via a trust, or hold them until a set age, avoid both traps.",
        ["Check nominations where a minor is named — is a guardian appointed?",
         "Ask a solicitor about trust/age-staged provisions in both countries' wills",
         (res === "uk" ? "UK side: check HMRC's gift and inheritance-tax rules before making large gifts — timing and exemptions matter" : "Check gift/inheritance allowances in " + home)],
        "Which assets might go to the children, and at what age you'd want them to control them");
    }
    if(has("childPlans","study")){
      card("watch","Children · study","Study or long stays in India",
        "Admission categories, quotas and fees for NRI/OCI children vary by institution and course, and medical admissions have their own rules — check the exact category your child would apply under. Long stays also affect the child's own tax residence and account status.",
        ["Check the institution's NRI/OCI category rules early — categories fill and fees differ",
         "Keep OCI and passport validity covering the whole course"],
        "Likely stage (school / undergraduate / postgraduate) and timing");
    }
    if(has("childPlans","guardian")){
      card("next","Children · guardianship","Guardianship: write it down where it counts",
        "If both parents died, who raises the children is decided by your will in " + home +
        " — and Indian assets for the children need a guardian/trustee who can act in India too. The two appointments don't have to be the same person.",
        ["Name guardians (and backups) in your " + home + " will",
         "Decide who would manage any Indian assets for them",
         "Tell the people named — and where the documents are"],
        "Who you'd choose, and whether they've agreed");
    }
    watchItem("Minor accounts, clubbing and guardian rules","Income Tax Department, RBI, SEBI");
  }

