/* ---------- "Can I…?" eligibility ----------
   Identifies, from status + country of residence, what an overseas
   Indian can generally do in India. General information with the
   conditions named — product terms and FEMA sector rules vary. */
function buildEligibility(){
  var rows = [];
  function row(verdict, label, title, detail){
    rows.push({ verdict:verdict, label:label, title:title, detail:detail });
  }
  var status = state.status;
  var overseasIndian = status === "oci" || status === "nri";
  var who = status === "oci" ? "an OCI holder"
    : status === "nri" ? "an Indian citizen living abroad"
    : status === "pio" ? "a former PIO cardholder (PIO cards stopped being valid for travel after 31 December 2025 — a fresh OCI application is the route, and most routes below assume OCI)"
    : status === "considering" ? "someone applying for their first OCI"
    : status === "none" ? "a foreign citizen without OCI yet"
    : "an overseas Indian";
  var northAmerica = state.residence === "us" || state.residence === "ca";

  if(overseasIndian || status === "pio"){
    row(northAmerica ? "check" : "conditional", northAmerica ? "Check first" : "Yes, with conditions",
      "Invest in Indian mutual funds",
      "As " + who + " you generally can, with NRI KYC, PAN, overseas address and FATCA/CRS declarations, paying from an NRE (repatriable) or NRO (non-repatriable) account. " +
      (state.residence === "us"
        ? "Living in the US is the hard case: some fund houses may not accept US residents — check first — and Indian mutual funds can be PFICs for US tax, so take advice before investing."
        : state.residence === "ca"
        ? "Living in Canada, some fund houses may not accept Canadian residents — check the AMC accepts you before applying."
        : "Some fund houses restrict particular countries of residence, so confirm yours is accepted. Capital gains may have tax deducted at source (TDS); whether a return is needed, and whether any excess deduction is refundable, depends on your circumstances — check before you invest or sell."));
    row("conditional", "Yes, with conditions", "Buy shares — demat and trading account",
      "Yes, through a PIS-linked demat and trading account with a designated bank branch, funded from NRE/NRO. It's delivery-based investing in listed shares; certain sectors and instruments are capped or closed to non-residents, and sales may have TDS and reporting attached — check the current rate and filing position for your circumstances.");
    row("yes", "Yes", "NRE / NRO / FCNR accounts and fixed deposits",
      "NRE for foreign earnings — generally freely repatriable, and interest is generally described as exempt from Indian income tax for eligible non-residents; that does not decide how it is taxed where you live. NRO for Indian income — interest may be taxable in India and subject to TDS, and repatriation is generally capped with paperwork. FCNR holds foreign currency. An ordinary resident savings account generally cannot be kept once you are non-resident — check your bank's current rules.");
    row("conditional", "Mixed", "PPF, NPS and other government schemes",
      "NPS: yes — " + who + " can generally open a Tier-I NPS account. New PPF: no — non-residents can't open one, and an existing PPF opened while resident can generally continue to its original maturity (deposits allowed until then) but can't be extended. Some products are resident-only (Sovereign Gold Bonds, for example), so check each scheme's terms rather than assuming.");
    row("conditional", "Yes, with limits", "Buy property in India",
      "Residential and commercial property: yes, paying through banking channels from NRE/NRO. Agricultural land, plantation property and farmhouses: you cannot buy them, though you can inherit them.");
    row("conditional", "Yes, with conditions", "Start or invest in a business",
      "Generally yes — shares in Indian companies, LLP/partnership interests and startups — under FEMA sector rules. Some sectors are capped or closed (for example chit funds, nidhi companies, specified agricultural/plantation activities and real-estate business), and repatriation depends on whether the investment was made on a repatriable basis.");
    row("check", "Check first", "Home loans and insurance in India",
      "Whether a lender or insurer will take you depends on the provider: check that it accepts " +
      (status === "oci" ? "OCI-holder" : "NRI") +
      " applicants, what documentation and underwriting it requires, how premiums or loan payments must be made (NRE/NRO), and the tax treatment in your country of residence — don't assume resident terms apply.");
    if(status === "oci"){
      row("no", "No", "Vote, government jobs, agricultural land purchase",
        "OCI is not citizenship: no voting, no government posts, and no buying agricultural land. What it does give is lifelong visa-free travel and broad parity with NRIs on economic matters like the investments above.");
    } else {
      row("conditional", "Citizen rights", "Vote and other citizen rights",
        "As an Indian citizen you keep citizen rights — overseas electors can vote in person in their constituency — alongside the NRI investment routes above. Account and tax status must still reflect non-residence.");
    }
  } else if(status === "none" || status === "considering"){
    row("conditional", "Yes, if eligible", "Apply for your first OCI",
      "Eligibility runs through having been an Indian citizen, descent from one (child, grandchild or great-grandchild), being a minor child of an Indian citizen or of a person eligible for OCI, or a registered marriage to an Indian citizen/OCI holder that has subsisted for at least 2 years immediately before applying (prior security clearance applies). People whose parent, grandparent or great-grandparent was a citizen of Pakistan, Bangladesh or another notified country are excluded. Your guide's first-OCI card lists the documents for your route — granting OCI is what unlocks the investment, account and property rows an OCI holder sees here.");
    row("no", "Generally no", "Invest in Indian mutual funds or shares as a retail investor",
      "As " + who + ", the retail NRI routes (mutual funds with NRI KYC, PIS demat) are generally not open to you. The routes that exist are regulated foreign-portfolio/FDI channels, or becoming eligible for OCI" +
      (status === "considering" ? " — which is exactly what would unlock the rows an OCI holder sees here." : "."));
    row("check", "Check", "Bank accounts in India",
      "A foreign citizen resident outside India can in some circumstances hold an NRO account for legitimate Indian receipts, but not NRE. Banks apply this narrowly — ask before assuming.");
    row("no", "Generally no", "Buy property in India",
      "Foreign citizens without OCI generally cannot buy immovable property in India (short leases and inheritance are the main exceptions, with rules attached). OCI changes this for residential and commercial property.");
    row("check", "Check", "Invest through FDI / business routes",
      "Investing in an Indian company as a foreign investor is possible under FDI rules, with sector caps, pricing and reporting requirements — a different, heavier route than NRI investing, and one to take advice on.");
  } else {
    row("check", "Depends on status", "Invest in Indian mutual funds and shares",
      "OCI holders and Indian citizens abroad generally can — mutual funds with NRI KYC, shares through a PIS-linked demat, funded from NRE/NRO. Foreign citizens without OCI generally cannot use those retail routes. Answer the status question above and this list becomes specific to you.");
    row("check", "Depends on status", "Accounts, property, PPF/NPS and business",
      "The same split runs through everything: NRE/NRO accounts, residential property and NPS are generally open to OCI holders and NRIs with conditions; new PPF and buying agricultural land are not; voting and government jobs need citizenship. Your answers above pin down which side of each line you're on.");
  }

  if(has("children","one") || has("children","more")){
    row("conditional", "Yes, with conditions", "Accounts and investments for your children",
      "A minor can have a PAN and guardian-operated NRE/NRO accounts, and mutual-fund folios in their name with guardian KYC — but a minor's Indian income is generally clubbed with the higher-earning parent's, and folios need re-KYC at 18. Status matters too: an OCI child follows the OCI routes above.");
  }
  return { who:who, known:!!status, rows:rows };
}

