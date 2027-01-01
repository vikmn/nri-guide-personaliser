  /* PAN & Aadhaar */
  if(has("pan","resident")){
    card("now","PAN","Your PAN record still looks resident — two separate fixes",
      "The PAN card itself shows no residential status or address; the record behind it does. Status and address are corrected through different routes, and neither cascades to your bank or broker KYC.",
      ["Generally: e-filing portal → My Profile → Residential Status, where it can generally be changed to Non-Resident if that matches your position",
       "PAN correction (Form CR-01 via Protean/UTIITSL): foreign address for communication, passport number (mandatory for NRIs), overseas address proof",
       "e-PAN only is roughly ₹66–72; a physical card sent abroad roughly ₹1,011–1,017",
       "KYC generally needs updating separately with each bank and broker"],
      "Passport, overseas address proof, and your e-filing login");
  }
  if(has("pan","inoperative")){
    card("now","PAN","Bring your inoperative PAN back to life",
      "PANs often go inoperative over Aadhaar linking — but non-residents are generally exempt from that requirement if they meet the non-resident conditions. The usual fix is evidencing non-residence rather than linking; check the current official guidance for your status.",
      ["Generally, updating residential status to Non-Resident on the e-filing portal",
       "If it stays inoperative, generally writing to your Jurisdictional Assessing Officer with PAN copy and proof of non-residence (passport/visa/foreign address proof)"],
      "PAN copy, passport with entry/exit stamps or residence proof");
  }
  if(has("pan","none")){
    card("next","PAN","Apply for a PAN as a non-resident",
      "You'll need a PAN for almost everything financial in India — property, demat, mutual funds, and any inheritance you later sell. Apply in the non-resident category from the start, with your foreign address.",
      ["Form 95 (foreign citizens, including OCI holders) or Form 93 (Indian citizens), via Protean/UTIITSL — the old 49A/49AA forms stopped being accepted in April 2026",
       "Passport is the key identity/address document for NRIs"],
      "Passport and overseas address proof");
  }
  if(has("pan","unsure")){
    card("next","PAN","Check what your PAN record actually says",
      "Five minutes on the e-filing portal tells you your recorded residential status and whether the PAN is operative — worth knowing before any transaction forces the question.",
      ["incometax.gov.in → My Profile → check residential status",
       "Verify PAN status (operative/inoperative) on the same portal"],
      "Your e-filing login (or PAN + date of birth to register)");
  }
  if(has("aadhaar","no") || has("aadhaar","unsure")){
    if(res && res !== "returning"){
      card("watch","Aadhaar","No Aadhaar is fine while you're non-resident",
        "Non-residents and non-citizens are generally exempt from PAN–Aadhaar linking, subject to meeting the conditions for that exemption. Enrolment depends on status: an NRI with a valid Indian passport can enrol on arrival in India without a 182-day wait, while OCI holders and other foreign nationals generally need 182 days or more in India in the preceding 12 months (and an OCI holder's Aadhaar is valid for ten years). If a bank or broker asks you to link, ask which rule they say applies to your status and check the current official guidance before acting.",
        ["If a bank or broker demands linking, ask them to confirm the rule for your status, and share the official non-resident exemption guidance and your updated PAN status"],
        "Nothing now — just keep your non-resident status on record");
    }
  }
  if(has("pan","resident") || has("pan","inoperative") || has("pan","none") || has("pan","unsure")){
    watchItem("PAN correction process and fees","incometax.gov.in and Protean/UTIITSL");
  }

