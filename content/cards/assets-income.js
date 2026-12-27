  /* Assets & income */
  if(has("assets","nre") || has("assets","nro")){
    card("next","Banking","NRE vs NRO: keep the two pots clean",
      (has("assets","nre") && has("assets","nro") ? "You hold both: " : has("assets","nre") ? "Your NRE account: " : "Your NRO account: ") +
      "NRE money is generally freely repatriable and its interest is generally described as exempt from Indian income tax for eligible non-residents — check how it is taxed where you live. NRO holds Indian-source income; interest may be taxable in India and subject to TDS, and repatriation is generally capped (US$1 million per financial year, with paperwork). Mixing the two creates the messes.",
      ["Route Indian income (rent, dividends, sale proceeds) to NRO, foreign earnings to NRE",
       "For NRO repatriation: Form 145 (formerly 15CA) and, where required, Form 146 (formerly 15CB) with a chartered accountant's certificate",
       "Check whether filing a return is required or may reclaim any excess TDS on NRO interest"],
      "Statements for each account and where each credit comes from");
    watchItem("FEMA repatriation limits and Form 145/146 procedure","RBI Master Directions");
  }
  if(has("assets","property") || has("goals","buy")){
    card("next","Property","Property rules for " + (has("status","oci") ? "OCI holders" : "non-residents"),
      "Residential and commercial property: yes. Agricultural land, plantation property and farmhouses: no (inheritance is the exception — you can inherit them, just not buy). Payment must come through banking channels/NRE/NRO, and rent paid to a non-resident landlord may be subject to TDS — often quoted at 31.2% (30% plus cess, plus surcharge where applicable) from the first rupee, unless a lower/nil-deduction certificate is obtained. Rates and surcharge depend on the year and income, so confirm the current rate and certificate position before rent is paid.",
      ["Keep the full paper trail: sale deed, payment proofs, TDS certificates (Form 131 for current years; Form 16A for earlier years)",
       "On a future sale, a buyer may be required to deduct TDS for an NRI seller, generally by reference to the sale consideration — check whether a lower/nil-TDS certificate under section 395 (Form 128) may apply before completion, rather than assuming a refund later",
       "Check state stamp duty and registration rules where the property sits"],
      "Property documents you hold, and whether it's let out");
    watchItem("Property TDS rates, section 395/Form 128 certificates, state registration rules","Income Tax Department and state registration portals");
  }
  if(has("assets","invest")){
    card("next","Investments","Investments: PIS, KYC status and TDS",
      "Shares for NRIs generally run through a PIS-linked demat; mutual funds need NRI KYC with overseas address and FATCA/CRS declarations. Capital gains may have TDS deducted at source, sometimes above the final liability — check whether a return is required, or may reconcile any excess, in your circumstances.",
      ["Confirm broker/AMC records show non-resident status and your foreign address",
       "Check nominee details on every folio and demat account",
       "Some fund houses may restrict investors resident in particular countries (including the US) — check acceptance first"],
      "Demat/folio list and current nominee details");
    watchItem("SEBI NRI investment rules and capital-gains TDS","SEBI and Income Tax Department");
  }
  if(!has("assets","invest") && (has("status","oci") || has("status","nri") ||
      has("status","considering") || has("status","none") || has("goals","invest"))){
    var canInvest = has("status","oci") || has("status","nri");
    var statusKnown = !!state.status;
    card(has("goals","invest") ? "next" : "watch","Investments",
      canInvest ? "Yes — you can invest in India as an overseas Indian"
        : statusKnown ? "Investing in India without OCI/NRI status is limited"
        : "Can you invest in India? Your status decides",
      canInvest
        ? "Mutual funds, listed shares, NRE/NRO deposits and NPS are generally open to you; new PPF and buying agricultural land are not. The “Can I…?” list in your guide identifies each route and its conditions for someone in your position."
        : statusKnown
        ? "The retail routes — mutual funds with NRI KYC, PIS demat for shares, NRE accounts — generally need OCI or Indian citizenship. The “Can I…?” list in your guide shows what is and isn't open, and what OCI would change."
        : "OCI holders and Indian citizens abroad generally can use the retail routes — mutual funds, PIS demat shares, NRE/NRO deposits, NPS. Foreign citizens without OCI generally cannot. Answer the status question and the “Can I…?” list in your guide becomes specific to you.",
      !statusKnown ? [
        "Answer “What is your status in relation to India?” in the questions",
        "Add your country of residence too — some fund houses may restrict particular countries, and Indian funds can be PFICs for US tax"
      ] : canInvest ? [
        "Mutual funds: NRI KYC + PAN, pay from NRE (repatriable) or NRO (non-repatriable); check the fund house accepts your country of residence" +
          (res === "us" ? " — check the fund house accepts US residents, and Indian funds can be PFICs for US tax, so take advice first" : ""),
        "Shares: PIS-linked demat/trading account via a designated bank branch, delivery-based",
        "Deposits: NRE interest is generally described as exempt from Indian income tax for eligible non-residents and generally freely repatriable (check tax where you live); NRO interest may be taxable in India and repatriation is generally capped",
        "NPS generally yes; new PPF generally no. TDS may apply to gains/interest — check whether a return is required or may reconcile it"
      ] : [
        "Check OCI eligibility first — it unlocks the NRI investment routes",
        "Otherwise, investing runs through regulated FDI/foreign-portfolio channels with sector caps and reporting",
        "Don't open accounts or folios claiming a status you don't hold"
      ],
      "Your country of residence, and whether the money is already in India or would come from abroad");
    watchItem("SEBI/RBI rules on NRI/OCI investing and which countries fund houses accept","SEBI, RBI and AMC disclosures");
  }
  if(has("assets","epf")){
    card("watch","EPF / PPF","Old EPF/PPF: interest and status rules",
      "EPF can stay invested after leaving India (interest may become taxable after employment ends, depending on the circumstances, and inoperative-account rules bite eventually). A PPF opened while resident can generally continue to its original maturity — deposits are allowed until maturity within the scheme limits — but it can't be extended once you're non-resident.",
      ["Check UAN access and nominee details for EPF",
       "Note your PPF maturity date: deposits can continue until maturity, but plan withdrawal/repatriation for then — no extension as a non-resident"],
      "UAN / PPF account details and maturity dates");
  }
  if(anyOf("income",["rent","interest","dividends","pension"])){
    card("next","Tax filing","Indian income may mean an Indian return — check if a refund is due",
      "TDS on NRI income is often deducted at flat rates that may not match the final liability. Where a return is required — or where filing may reconcile excess TDS or support a treaty-relief claim — the form for individuals without business income has been ITR-2 in recent years; check the current form, thresholds and deadlines for your year. A filed return can also help evidence income for repatriation later.",
      ["Check Form 168 on the e-filing portal against your own records before filing (AIS/TIS/26AS for earlier years)",
       "Check whether double-tax relief may be available under the India–" + home.replace("the ","") + " treaty, and whether a Tax Residency Certificate is needed",
       "Mind the filing deadline — for most salaried/investor filers without business income it is 31 July, later for business/audit cases; confirm the current year's dates and any extension"],
      "Form 131 TDS certificates, bank interest certificates, rent receipts");
    watchItem("ITR forms, deadlines and Form 168 reporting","incometax.gov.in");
  }
  if(has("filing","neither") || has("filing","unsure")){
    card("now","Tax filing","Work out what you're required to file — in both countries",
      "Even with no Indian tax due, filing can be compulsory depending on your income and the current filing thresholds, and " + home +
      " may want your Indian income declared there too. 'Neither' is the answer most likely to cause trouble later, especially when you need a clean paper trail for inheritance or repatriation.",
      ["List every Indian income source for the last 3 years",
       "Check the filing threshold and treaty position before deciding"],
      "A rough list of Indian income by year");
  }
  if(res === "uk"){
    card("next","UK reporting","The UK side: foreign income, and the post-non-dom world",
      "UK-resident taxpayers may need to report Indian income (rent, interest, gains) on Self Assessment, with credit for Indian tax paid where the rules allow it — check your residence, the income type and any FIG claim. The old remittance basis ended in April 2025, replaced by a 4-year foreign income and gains (FIG) regime for qualifying new arrivals (generally after at least 10 consecutive years of non-UK residence) — and inheritance tax exposure now generally turns on long-term UK residence (10 of the last 20 years) rather than domicile — check how that applies to your years and assets.",
      ["Check whether Indian income belongs on the foreign pages of your return; keep Indian TDS certificates as evidence either way",
       "If you arrived in the UK recently, check FIG eligibility before bringing money in — it is a year-by-year claim (HS266), and claiming may affect allowances and foreign losses",
       "Where Indian tax was paid, check foreign tax credit vs treaty-exclusive treatment for each item",
       "Long-term UK residents: Indian assets can fall inside UK inheritance tax — factor that into wills"],
      "Your UK arrival year and whether you file Self Assessment");
    watchItem("HMRC foreign-income rules, FIG regime, IHT long-term-residence test","gov.uk / HMRC manuals");
  }
  if(res === "us"){
    card("next","US reporting","The US side: FBAR, FATCA and PFIC traps",
      "Indian accounts may trigger FBAR (FinCEN 114) if the aggregate maximum balances exceed US$10,000 at any point in the year, subject to the current rules and exemptions; Form 8938 may also apply at its own thresholds. Indian mutual funds can be PFICs, with complex US tax treatment — check the current IRS guidance or take advice on what you hold.",
      ["List every Indian account's peak balance each year",
       "Take advice before adding to Indian mutual funds"],
      "Peak balances of Indian accounts for the last year");
    watchItem("FBAR/FATCA thresholds and PFIC guidance","IRS and FinCEN");
  }
  if(has("goals","repatriate")){
    card("next","Repatriation","Moving money out: the route depends on the pot",
      "NRE balances are generally freely repatriable, subject to bank/FEMA checks. NRO money — including inheritance proceeds — is generally capped at US$1 million per financial year and may need Forms 145/146 (formerly 15CA/15CB) plus evidence about tax paid or payable; confirm the current requirements with the bank before transferring. Inherited assets have their own documentation trail, so build it before you need it.",
      ["Separate 'freely repatriable' from 'capped' money now",
       "Keep source-of-funds evidence for anything you may move later"],
      "Rough amounts, and which accounts they sit in");
  }

