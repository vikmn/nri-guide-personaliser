  /* Documents & records beyond PAN and Aadhaar.
     Most of these are specifically NRI records — KYC/FATCA status,
     treaty paperwork, POA execution abroad, surrender certificates —
     rather than general identity documents. Voter/driving-licence
     records are the citizen-only exceptions. */
  if(has("documents","unsure")){
    card("next","Documents","Beyond PAN and Aadhaar: the NRI records checklist",
      "Yes — most of what's missing from a PAN-and-Aadhaar view is specifically NRI paperwork. Living abroad creates records a resident never thinks about, and each one sits with a different institution, so none updates when another does. Work down this list once and tick off what you find.",
      ["KYC status at every bank, broker and fund house: does it show non-resident, your overseas address, and a current FATCA/CRS tax-residence declaration? (There is also a central CKYC record behind them.)",
       "Nominations on bank accounts, demat, mutual funds, insurance, EPF/PPF and property society records — present, current, and with a guardian appointed where a nominee is a minor?",
       "Power of attorney: do you have a current, specific one for anything that must be signed in India, executed and attested in a form Indian institutions accept?",
       "Treaty paperwork: a Tax Residency Certificate from " + home + " and Form 41, ready before someone deducts TDS at full rate?",
       "Access: are accounts and the e-filing portal tied to a mobile number and email you still control, so OTPs reach you abroad?",
       "If you were once an Indian citizen: your passport surrender / renunciation certificate — missions ask for it for OCI, and you keep it for life",
       "OCI card itself: it never expires and has no renewal cycle — but every new passport (any age), a name/nationality/marital change, or a lost/damaged card triggers an online update or miscellaneous-services case, and the new passport number then cascades to PAN/KYC/residence/bookings separately",
       "Citizen documents (the non-NRI exceptions): voter registration if you're still an Indian citizen, and driving-licence validity for trips home"],
      "A list of every Indian institution you deal with — that's the audit trail");
    watchItem("KYC/CKYC, FATCA/CRS and nomination rules","RBI, SEBI and CERSAI (CKYC)");
  }
  if(has("documents","kyc")){
    card("now","Documents","KYC still resident? Fix it at every institution, not just the PAN record",
      "This is an NRI record through and through: your residential status, overseas address and FATCA/CRS tax-residence declaration are held separately by each bank, broker and fund house (with a central CKYC record behind them). A resident-looking KYC can freeze folios, block transactions and get tax deducted on the wrong basis — and correcting PAN fixes none of it.",
      ["Write to each bank/broker/AMC: confirm status shows non-resident, address is your overseas address, and account type is right (NRE/NRO, PIS demat)",
       "Give a fresh FATCA/CRS self-declaration naming " + home + " as your tax residence, with your tax ID there if asked",
       "Expect passport, OCI card (or visa/residence proof) and overseas address proof; some providers want video or in-person verification — ask what they accept from abroad",
       "Re-check after any move, passport renewal or change of tax residence — KYC goes stale silently"],
      "List of banks, brokers and fund houses, with account/folio references");
  }
  if(has("documents","nominations")){
    card("next","Documents","Nominations: the cheapest inheritance insurance there is",
      "A nomination tells an institution who to hand assets to on death, so transmission can proceed without waiting for probate in many cases. It applies to everyone, but it bites NRIs hardest — heirs are abroad, documents cross borders, and a missing nomination can seriously delay transmission. A nominee generally holds assets for the legal heirs (life-insurance beneficial nominees are an exception), so nominations and wills must tell the same story.",
      ["Check every bank account, demat account, mutual-fund folio, insurance policy, EPF/PPF account and property society record",
       "Where a nominee is a minor, appoint a guardian for the nomination",
       "Review after marriage, divorce, a birth or a death — and tell the nominee they are one"],
      "Where nominations are missing or name someone out of date");
  }
  if(has("documents","poa")){
    card("next","Documents","Power of attorney: how anything gets signed in India without you",
      "Purely an NRI problem: property registration, bank formalities and society paperwork often need a signature in India. A power of attorney (POA) executed abroad has to be notarised and apostilled (or attested by the Indian consulate) and then stamped/adjudicated in India within three months of receipt before most institutions accept it — check whether the institution insists on its own format.",
      ["Prefer a specific POA (this property, this transaction) over a general one, with an expiry or clear limits",
       "Execute it properly abroad: notary plus apostille, or Indian consulate attestation where apostille isn't available",
       "On arrival in India it usually needs stamp-duty adjudication — and registration if it authorises selling property; state rules vary",
       "Revoke old POAs in writing and tell the institutions; never sign blank papers or hand over originals casually"],
      "What needs signing in India, and who you'd trust to sign it");
  }
  if(has("documents","treaty")){
    card("next","Documents","Treaty relief paperwork: TRC and Form 41, before TDS is deducted",
      "Another NRI-only record. Treaty relief is not automatic: to be considered for India–" + home.replace("the ","") +
      " treaty rates, where treaty relief is available for that income and its conditions are met, instead of full domestic TDS on interest, rent or gains, payers may ask for a Tax Residency Certificate (TRC) from your home tax authority and Form 41 (formerly Form 10F) filed electronically on the e-filing portal — plus your PAN. For income from transferring an investment made before 1 April 2017, Form 41A may be the relevant form instead, so check which applies. Handed over after deduction, claiming any relief may mean filing a return and waiting for a refund, if one is due.",
      ["Get the TRC from the tax authority in " + home + " for the relevant year (certificates of residence are usually year-specific)",
       "File Form 41 (or Form 41A where it applies) electronically on incometax.gov.in where the TRC doesn't carry all the required details",
       "Give TRC, Form 41 acknowledgement and PAN to each payer (bank, tenant, buyer) before the payment, and renew yearly"],
      "Which Indian payments have TDS deducted, and by whom");
  }
  if(has("documents","access")){
    card("now","Documents","Locked out by OTP: the registered-mobile problem",
      "Very NRI: Indian banks, brokers and portals send one-time codes to the mobile number on record, which is often an old Indian SIM you no longer hold. Support for overseas numbers varies by institution, and some changes can only be made in person — so fix access before a transaction or deadline forces it.",
      ["Check the registered mobile and email on the e-filing portal, each bank, broker and fund house",
       "Ask each institution whether an overseas number or email OTP works for you, and what they need to change the number from abroad",
       "Keep statements and alerts flowing to an email you control; dormant accounts need fresh KYC to reactivate",
       "Never share an OTP with anyone — no official will ask for one"],
      "Which accounts still point at a number you can't receive codes on");
  }
  if(has("documents","surrender")){
    card(has("status","considering") || has("status","none") ? "now" : "next","Documents",
      "Passport surrender / renunciation certificate: keep it for life",
      "For former Indian citizens this is a core NRI/OCI document: taking another citizenship ends Indian citizenship, the Indian passport must be surrendered to the mission, and the surrender (renunciation) certificate is what OCI applications ask for. The paper trail matters — check the mission's current fee and penalty position if the Indian passport was used after naturalisation.",
      ["If you never surrendered it, apply via your Indian consulate / its service provider before a first OCI application",
       "Keep the certificate (and copies) permanently — it may be asked for decades later, including for children's OCI",
       "Check the mission's current fee and penalty position rather than relying on old guidance"],
      "Your old Indian passport details and when you took foreign citizenship");
  }
  if(has("documents","citizen")){
    if(has("status","nri")){
      card("watch","Documents","Voter registration and driving licence: citizen documents, NRI logistics",
        "These two aren't NRI records as such — they're citizen documents with an overseas twist. As an Indian citizen abroad you can register as an overseas elector and vote in person in your constituency; and your Indian driving licence has its own renewal validity to keep an eye on for trips home.",
        ["Overseas elector registration is via Form 6A on the electoral roll of your Indian address; voting is in person, so it only helps if you're in India at election time",
         "Check driving-licence expiry and whether renewal can be done online or needs a visit; check whether an International Driving Permit from " + home + " is accepted for your trips"],
        "Your Indian address for the electoral roll, and licence expiry date");
    } else {
      card("watch","Documents","Voter and driving records after giving up Indian citizenship",
        "These are citizen documents, not NRI ones — which is exactly the point. OCI holders cannot vote in India, and a name left on the electoral roll after taking foreign citizenship should be deleted. For driving in India, check the current rules for driving on your " + home + " licence, with an International Driving Permit if required.",
        ["If your name is still on an Indian electoral roll, apply to have it deleted — voting as a foreign citizen is an offence",
         "For trips home, check whether you need an International Driving Permit from " + home + " alongside your licence",
         "An old Indian driving licence doesn't revive citizenship rights — don't rely on it as status proof"],
        "Whether you're still on an electoral roll, and licence details");
    }
  }
  if(has("documents","ociCard")){
    card("now","OCI","Lost, damaged or out-of-date OCI card: Miscellaneous Services + e-OCI",
      "The OCI status itself is lifelong, so this isn't a renewal — it's replacing the card or correcting the record behind it. Until it's sorted, travel on an e-Visa rather than hoping check-in staff accept a damaged card or a name that no longer matches your passport.",
      ["Lost or stolen: report it (police report where your consulate asks for one), then apply under Miscellaneous Services at ociservices.gov.in / your consulate or its service provider; download the e-OCI once the record is corrected",
       "Damaged card: same route — keep the damaged card to surrender/show with the application; new and corrected records are e-OCI (physical booklet printing was discontinued in July 2026; existing booklets remain valid)",
       "Legal name change, marriage/divorce, nationality or other personal-particulars change: Personal Particulars Updation via Miscellaneous Services with the supporting certificate",
       "Address or occupation change: check the portal/mission route for updating it, so the record matches the passport you travel on",
       "Fees and processing times vary by country and by service; don't book travel that depends on the corrected record until it's granted"],
      "Current passport, old OCI card details if you have them, and the certificate behind any name/marital change");
  }
  if(anyOf("documents",["kyc","nominations","poa","treaty","access","surrender","citizen"])){
    watchItem("KYC/CKYC, FATCA/CRS, nomination and POA requirements","RBI, SEBI, CERSAI and state registration authorities");
  }

