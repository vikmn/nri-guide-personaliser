  /* Updated-passport scenarios.
     A new passport is never one update: the number (and sometimes
     the name/nationality on it) is copied into OCI, PAN, KYC,
     visa/residence and booking records, each owned by a different
     institution. Same-details renewal, changed particulars, lost
     passport and travel-linked old passport are different routes. */
  var passportScenario = anyOf("passport",["recent","late","done","expiring"]) ||
    anyOf("passportChange",["same","details","nationality","lost","family","travel","child","unsure"]);
  if(passportScenario){
    var ppUrgent = anyOf("passport",["recent","late","expiring"]) ||
      anyOf("passportChange",["details","nationality","lost","travel"]);
    if(has("passportChange","unsure")){
      card("next","Passport","Updated passport scenarios: which route is yours?",
        "The right update depends on what actually changed, not just that the booklet is new. Match your case below, then change your answer above and your guide will narrow to that route.",
        ["Same name/details, new number only: OCI Passport Particulars Updation within 3 months (free; late penalty waived to 31 Dec 2026), then PAN/KYC/bookings cascade",
         "Name, spelling, date/place of birth or gender changed: OCI Personal Particulars Updation with proof — plus PAN name correction and bank/broker KYC name change, in that order",
         "Nationality changed / second passport: OCI personal-particulars update with citizenship certificate; travel on the passport your OCI is linked to, or get it re-linked",
         "Lost, stolen or damaged: report it to the issuing authority (police report where required), replacement gets a new number, then the same OCI/KYC cascade — visas in the old passport may not survive",
         "Address, marital status, spouse/parent details changed: OCI miscellaneous update with proof; check nominations and wills still tell the same story",
         "Travel/visa linked to old passport: OCI update pending doesn't stop India travel; an Indian e-Visa ETA issued on the old passport — carry both passports if you still hold the old one, as online ETA transfer is limited to certain 1-/5-year e-Tourist/e-Business authorisations where the old passport is lost, stolen or not returned; residence eVisa/UKVI-type records must show the new passport before you travel",
         "Child's passport renewed: update the child's OCI record every renewal, whatever their age — no physical re-issue cycle any more",
         "Passport expiring/expired: OCI itself never expires, but travel needs a currently valid passport — renew first, then run the cascade"],
        "Which of these changed — pick it in the passport question above");
    }
    var cascadeSteps = [];
    if(has("status","oci") || has("childStatus","oci"))
      cascadeSteps.push("OCI first: Passport Particulars Updation online within 3 months of issue (free; US$25 late penalty waived until 31 December 2026), then download the updated e-OCI once approved");
    cascadeSteps.push("PAN record: the passport number on your PAN correction/profile record should be the current one — updating OCI does not touch it");
    cascadeSteps.push("Every bank, broker, fund house, insurer and EPF/PPF record: give the new passport copy for KYC/CKYC; each institution updates separately and a stale passport number can stall re-KYC, transmission or repatriation");
    cascadeSteps.push("Property/society records, power-of-attorney copies and wills that quote your old passport number: refresh the copies so a future transaction doesn't start with an identity mismatch");
    if(res === "uk")
      cascadeSteps.push("UK residence status: if you live in the UK on a visa/eVisa, add the new passport to your UKVI account before travelling (you can add more than one passport if you hold two nationalities); if the new passport is British, there's no UKVI step");
    else
      cascadeSteps.push("Residence status where you live: transfer or re-link your residence permit/visa record to the new passport number before you travel — Gulf residence visas and similar permits are commonly tied to the passport");
    cascadeSteps.push("Bookings and travel authorisations: airline passenger details, ESTA/eTA-type authorisations and frequent-flyer profiles still hold the old number — check each authorisation's rules for a new passport and re-apply where required");
    cascadeSteps.push("Keep the cancelled old passport and clear scans of old + new photo pages permanently: it's the proof chain linking you to visas, OCI history, property deeds and inheritance paperwork in the old number/name");
    cascadeSteps.push("Any application already pending on the old number (OCI, visa, PAN, account opening): tell that authority/mission now, so the decision isn't issued against a cancelled passport");
    card(ppUrgent ? "now" : "next","Passport",
      has("passport","done") && !anyOf("passportChange",["details","nationality","lost","travel"])
        ? "OCI updated — now finish the downstream records"
        : "New passport, new number: the update cascade beyond OCI",
      "Updating OCI (or getting the new passport) fixes exactly one record. Your old passport number is copied into PAN, KYC, residence and booking systems, and each one goes stale silently until a transaction, re-KYC or check-in forces the question.",
      cascadeSteps,
      "List of Indian banks/brokers/fund houses, upcoming bookings, and where your residence status is recorded");
    if(anyOf("passportChange",["details","family"])){
      card("now","Passport","Details changed on the new passport: not just a number update",
        "If the name, spelling, date/place of birth, gender, marital status or spouse/parent details on the new passport differ from your OCI record, the simple passport-number update won't fix it — and a passport name that doesn't match bookings or bank records is where check-in and KYC problems start.",
        ["OCI: Personal Particulars Updation under Miscellaneous Services, with the certificate behind the change (marriage/divorce certificate, deed poll/name-change proof, birth record correction, supporting evidence for a gender change where required)",
         "Spouse-route OCI holders: check whether your mission asks for evidence the marriage is still subsisting, with your spouse's passport/OCI details",
         "Then PAN name correction, then bank/broker/fund KYC name change — passport first, so every later record can copy it",
         "Rebook or amend travel in the exact new passport name; tickets in the old name plus a name-change certificate is a gamble at check-in",
         "Check nominations, wills and property records still identify the same person — keep the old passport and change certificate as the linking proof"],
        "The certificate behind the change, plus old and new passport copies");
    }
    if(has("passportChange","nationality")){
      card("now","Passport","Nationality changed or second passport: re-link OCI deliberately",
        "OCI is recorded against a particular foreign nationality and passport. Naturalising elsewhere, or acquiring a second passport, doesn't move it automatically — and which passport you travel on decides which record must match.",
        ["OCI: Personal Particulars Updation for change of nationality, with your citizenship/naturalisation certificate and both passports where you hold two (a new nationality of Pakistan or Bangladesh is not permitted for OCI)",
         "Travel to India on the passport your OCI record is linked to until the update is approved; keep the other passport's details added to residence/travel-authorisation records where you use it",
         "Indian citizen who has taken foreign citizenship: the Indian passport must be surrendered (surrender certificate kept for life) and OCI applied for — you cannot renew or travel on the Indian passport",
         "OCI holder taking Indian citizenship: OCI must be surrendered — it ends, it doesn't convert",
         "Update FATCA/CRS declarations if your tax residence or citizenships on bank/broker records have changed"],
        "Citizenship certificate and copies of both passports, if you hold two");
    }
    if(has("passportChange","lost")){
      card("now","Passport","Lost, stolen or damaged passport: replacement changes the number",
        "A replacement passport is a new number with the old one cancelled — so every record linked to the old passport (OCI, visas, residence status, bookings) needs the cascade, and anything physically in the old booklet may be gone with it.",
        ["Report it to the issuing authority straight away (and police where required) so the old passport is cancelled and can't be misused; keep the report/reference",
         "Once the replacement arrives: OCI Passport Particulars Updation within 3 months, then PAN/KYC/residence/bookings cascade",
         "Visas or residence permits that were in the lost passport: ask each issuing authority about transfer/re-issue — don't assume they survive; an Indian e-Visa ETA on the lost passport may be transferable online only for certain 1-/5-year e-Tourist/e-Business authorisations — check eligibility, otherwise apply afresh",
         "If the OCI card went with it: Miscellaneous Services for the card/e-OCI record, and travel on an e-Visa meanwhile if you can't evidence OCI",
         "Emergency travel before replacement: emergency travel document from your mission/issuing authority, plus an Indian e-Visa if OCI can't be evidenced — check airline acceptance before booking"],
        "Police/issuing-authority report reference and replacement passport when issued");
    }
    if(has("passportChange","travel") || has("passport","expiring")){
      card("now","Passport","Travel booked on the old passport — or passport expiring",
        "Three different clocks run here: OCI validity (lifelong), passport validity (must be current), and whatever visa/booking record still quotes the old number. Most airport problems come from mixing them up.",
        ["OCI passport update still processing: officially no restriction on travel to/from India — carry OCI card plus current passport and the update acknowledgement",
         "Indian e-Visa ETA issued on the old passport: if you still hold the old passport, carry both — entry on the new passport is allowed that way. Online ETA transfer is limited to certain 1-/5-year e-Tourist/e-Business authorisations where the old passport is lost, stolen or not returned (30-day e-Visas are not eligible), so check eligibility on indianvisaonline.gov.in; e-Visa entry needs 6+ months' passport validity and two blank pages",
         "Other visas in the old passport: validity after renewal is the issuing country's call — many accept old + new passport together, some require transfer; check before you fly, not at check-in",
         "Residence eVisa/UKVI-type status: the passport you travel on must be added to the account first, or expect delays returning home",
         "Airline booking: name must match the passport you carry exactly, and API passport number/expiry must be the new one — update the booking, don't rely on check-in staff fixing it",
         "Passport expiring within 6 months or expired: renew before booking where you can; an expired passport grounds you even though OCI itself is fine — renew before travel, and check your immigration position with the authorities if you're already in India"],
        "Travel dates, which passport each booking/visa was made on, and passport expiry date");
    }
    if(has("passport","expiring") && !has("passportChange","travel")){
      card("next","Passport","Passport expiring or expired: renew first, then cascade",
        "OCI never expires, but it is only a lifelong visa — the passport is the travel document, and it must be valid. Renewal also starts the 3-month free OCI-update clock, so plan the two together.",
        [has("status","nri")
          ? "Indian passport: renew/re-issue via the Indian mission covering where you live (usually via its service provider; check whether police verification is required) — start well before expiry or travel"
          : "Foreign passport: renew with your issuing authority; diarise children's passports separately too",
         "Don't book travel that depends on the new passport until it's in hand — processing times and appointment backlogs vary by country",
         "On issue: OCI update within 3 months, then the PAN/KYC/residence/bookings cascade in your guide",
         "Keep the cancelled old passport — visas and records in the old number may still need it as proof"],
        "Passport expiry date and any travel already booked");
    }
    watchItem("OCI passport/personal-particulars update rules, e-OCI and late-fee waiver","ociservices.gov.in and your Indian consulate");
  }

