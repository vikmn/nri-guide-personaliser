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

  if(anyOf("passport",["recent","late","expiring"]) ||
     (has("childStatus","oci") && has("passportChange","child")) ||
     res === "returning" || has("goals","return")){
    card(anyOf("passport",["recent","late"]) ? "now" : "next","Deadlines",
      "Tool: deadline calendar — download .ics reminders for your dates",
      "Turn dates you already know into calendar reminders: the OCI passport-update window (generally free within 3 months of receipt of the new passport), the 60-day HMRC report after a UK property sale completes, and your own deadlines with your own labels. Each worked-out date links its official source on the tool page; custom deadlines carry no rule claim, so confirm those yourself. Dates stay in this tab and the .ics file is built in your browser. This is a guide, not advice.",
      ["Open the tool and enter only the dates that apply to you",
       "Check the preview list against the official pages linked there",
       "Download the .ics file and open it to add the events and reminders"],
      "The dates that apply to you (passport received, sale completion, your own deadlines)",
      { href:"https://nri.thepracticeroom.blog/guides/deadline-calendar/",
        label:"Open the deadline calendar tool" });
  }
  if(anyOf("assets",["nre","nro","property","invest","epf","business"]) ||
     anyOf("goals",["invest","repatriate"]) ||
     anyOf("income",["rent","interest","dividends","pension"])){
    card("next","Investments",
      "Tool: portfolio allocation snapshot — percentages of your own figures",
      "See where your money sits: enter balances in one currency and each category is shown as a percentage of the total you entered, as bars you can copy or download. There is no official or ideal percentage for any category, and the snapshot makes no recommendation and no tax claim — property, for example, may be a large share while not being quickly accessible cash. The tool page links the official pages for the category rules. Figures stay in this tab. This is a guide, not financial or tax advice.",
      ["Open the tool and pick the one currency every figure will be in",
       "Enter each asset once, in exactly one category; leave the rest blank",
       "Copy or download the snapshot if you want to keep or compare it later"],
      "Balances by category, all in one currency",
      { href:"https://nri.thepracticeroom.blog/guides/portfolio-allocation-snapshot/",
        label:"Open the portfolio snapshot tool" });
  }
