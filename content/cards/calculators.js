  /* Calculators: the same local-only tools that sit on the guide
     pages, surfaced as cards here when the answers make them
     relevant — otherwise they are only findable by browsing guides. */
  if((has("status","oci") && anyOf("passport",["recent","late"])) ||
     (has("childStatus","oci") && has("passportChange","child"))){
    card("now","OCI","Calculator: OCI passport-update deadline — your 3-month free window",
      "Passport updation is generally free if applied for within 3 months of receipt of the new passport; after that a US$25 fee is generally payable (check whether any late-penalty waiver covers you). The calculator adds 3 calendar months to the date you received the passport — people call it the 90-day window, but the official wording is 3 months. Your date stays in this tab; nothing is sent or stored. This is a guide, not advice.",
      ["Open the calculator and enter the date the new passport was received",
       "Or press Before you start on this card and enter the date there — the deadline is worked out in My guide too",
       "Submit the online update before that date, then keep the acknowledgement"],
      "The date you received the new passport",
      { href:"https://nri.thepracticeroom.blog/guides/oci-update-new-passport/",
        label:"Open the OCI deadline calculator" });
  }
  if(has("assets","nro") || (has("income","interest") && anyOf("assets",["nre","nro","invest"]))){
    card("next","Banking","Calculator: estimate TDS on NRO interest",
      "NRO interest may be taxable in India and subject to TDS — generally 30% under section 195 for deposit interest, plus applicable surcharge and cess, with a lower treaty rate where it applies — while NRE interest is generally exempt for eligible holders. Estimate the deduction on your own figures; it is not your final tax bill, which may be reconciled when you file. For income and double-taxation questions, consult a qualified CA. Figures stay in this tab.",
      ["Open the calculator and enter the year's NRO interest",
       "Leave surcharge/cess at 0 if you do not know yours and treat the result as a floor estimate",
       "Compare with the bank's TDS certificate — that shows what was actually deducted"],
      "NRO interest for the year and any TDS certificate",
      { href:"https://nri.thepracticeroom.blog/guides/nre-vs-nro/",
        label:"Open the NRO TDS calculator" });
  }
  if(anyOf("days",["60to181","182plus","varies"]) || res === "returning" || has("goals","return")){
    card("watch","Tax residence","Calculator: residency day-count checker",
      "Indian tax residence generally turns first on day counts — 182 days or more in the year, or 60 days or more plus 365 days or more in the preceding four years, with 182/120-day variants for visiting citizens and people of Indian origin depending on Indian income. Enter your counts to see how those basic tests come out; deemed residence, RNOR, FEMA and treaty tie-breakers can change the answer, so check the official page and consult a qualified CA. Figures stay in this tab.",
      ["Open the checker and enter days in India this financial year and in the preceding four",
       "Pick the description that fits the year — general, visiting, or visiting with Indian income over ₹15 lakh",
       "Keep the entry/exit log behind the numbers so the count stays provable"],
      "India entry/exit dates for this year and the preceding four",
      { href:"https://nri.thepracticeroom.blog/guides/returning-to-india-from-uk/",
        label:"Open the residency day-count checker" });
  }

