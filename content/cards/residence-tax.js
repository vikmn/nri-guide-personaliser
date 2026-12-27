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
      "On return you may qualify for a period as Resident but Not Ordinarily Resident (RNOR), during which some foreign income may stay outside Indian tax depending on your residence history — check your position before timing a move or asset sales around it. NRE/NRO accounts generally need to be redesignated; confirm the timing with your bank.",
      ["Check whether an RNOR window may apply to you before timing the move or asset sales around it",
       "Convert NRE/NRO to resident accounts and inform banks/brokers of the status change",
       "Decide what to bring in under transfer-of-residence customs rules"],
      "Intended return date and a list of overseas assets");
    watchItem("RNOR, FEMA returning-resident and customs rules","RBI (rbi.org.in) and CBIC");
  }

