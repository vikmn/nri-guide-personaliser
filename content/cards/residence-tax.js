  /* Residence & tax status */
  if(res && res !== "returning"){
    card("watch","Tax residence","Indian tax residence is generally decided year by year — check yours",
      "Living in " + home + ", if you are non-resident for Indian tax purposes you are generally taxed in India on Indian-source (and certain India-received) income rather than worldwide income — but your status, the source of each income item and any treaty position need checking each year, and " + home + " may tax the same income under its own rules. " +
      "In outline, the day-count tests generally look at 182+ days in the tax year, or 60+ days plus 365+ days in the previous four years — but for Indian citizens and people of Indian origin visiting India, generally only the 182-day test applies. Two exceptions catch people out: if your income other than foreign-source income exceeds ₹15 lakh, 120+ days (with the 365-day look-back) may make you resident but not ordinarily resident; and an Indian citizen with such income over ₹15 lakh who is not liable to tax in any other country may be deemed resident however few days they spend in India. Treat this as a prompt to check your own day count and income, not as a determination of your status. " +
      (has("days","182plus") ? "At 182+ days in India you may cross into resident status — that changes everything below, so get the day-count checked first."
        : has("days","60to181") ? "At 60–181 days, check the 120-day/₹15-lakh exception before assuming you're non-resident — it is exactly the band it applies to."
        : "Under 60 days you're outside the day-count tests, but the deemed-residence rule can still apply to an Indian citizen with high Indian income and no tax residence elsewhere."),
      ["Keep a simple log of India entry/exit dates each year",
       "Check both exceptions each year: 120 days plus ₹15 lakh of non-foreign-source income, and deemed residence if you're an Indian citizen not taxed anywhere else",
       "If you ever return, check whether RNOR status may apply — some foreign income may stay outside Indian tax for a transition period, depending on your history"],
      "Your India travel dates for the last 4 years");
    watchItem("Residential-status and day-count rules","Income Tax Department — incometax.gov.in");
  }
  if(res === "returning" || has("goals","return")){
    card("next","Returning","Plan the return around RNOR and account conversion",
      "Leaving the UK for good generally means telling HMRC — form P85 if you do not usually file Self Assessment, or the residence pages (SA109) if you do — and split-year treatment may make you UK non-resident from the day after you leave, depending on your circumstances, so check the conditions. On return to India you may qualify for a period as Resident but Not Ordinarily Resident (RNOR), during which some foreign income may stay outside Indian tax depending on your residence history — check your position before timing a move or asset sales around it. NRE/NRO accounts generally need to be redesignated as resident accounts; confirm the timing and options with your bank.",
      ["Generally, telling HMRC you are leaving (P85 or SA109, whichever applies) and checking split-year conditions",
       "Check whether an RNOR window may apply to you before timing the move or asset sales around it",
       "NRE/NRO accounts generally need redesignating as resident accounts, and banks/brokers generally need telling of the status change — confirm timing with your bank",
       "Checking the current CBIC baggage/transfer-of-residence rules before shipping belongings",
       "Health cover for the move generally needs arranging yourself — there is generally no UK–India reciprocal agreement"],
      "Intended return date and a list of overseas assets");
    card("next","Returning","UK pension and ISA if you return to India",
      "A UK State Pension can generally be claimed and paid while living in India if you have enough National Insurance, but yearly increases generally only apply in the EEA, Gibraltar, Switzerland or countries whose social security agreement covers increases — the UK–India double contributions convention covers contributions, not benefit increases, so check rather than assume. Workplace/personal pensions generally stay put; whether the provider pays to India is their call, and which country taxes the pension may turn on the UK–India double-taxation agreement. An ISA opened while UK resident can generally stay open with its UK tax relief, but you generally cannot pay in while non-resident and must tell the provider when you stop being UK resident; UK relief does not decide Indian tax on it.",
      ["Check State Pension claim route (International Pension Centre) and whether yearly increases apply in India",
       "Ask each pension provider whether they will pay to an Indian bank account, and what ID they need",
       "Before any pension transfer, check QROPS status and the 25% overseas transfer charge — take regulated advice",
       "Tell your ISA provider when you stop being UK resident; no new payments in while non-resident",
       "Check Indian tax on pension and ISA income, especially once any RNOR period ends"],
      "List of UK pensions and ISAs, and providers");
    card("next","Returning","Keeping or selling a UK home after you return",
      "Rent from a UK property is generally taxed in the UK even if you are non-resident: under the Non-resident Landlord Scheme an agent (or tenant) generally deducts basic-rate tax unless HMRC approves gross payment (individuals generally apply on form NRL1i), and the rent generally still goes on Self Assessment (SA105 with SA109) unless HMRC says otherwise. Selling is its own route: non-residents generally must report a UK property sale even if no tax is due, and report and pay any capital gains tax within 60 days of completion. India may also tax the rent or gain once you are resident there, with treaty relief to check.",
      ["Decide keep or sell before the move; if keeping, sort the agent and Non-resident Landlord Scheme position",
       "If renting, plan the Self Assessment route and deadline (non-residents generally cannot use HMRC online filing)",
       "If selling, diarise the 60-day report-and-pay clock from completion",
       "Keep completion statements, valuations and improvement receipts for both countries"],
      "UK property details and whether you plan to keep or sell");
    watchItem("RNOR, FEMA returning-resident, customs, UK pension/ISA and UK property rules","RBI (rbi.org.in), CBIC and GOV.UK/HMRC");
  }

