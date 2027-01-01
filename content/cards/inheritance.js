  /* Inheritance */
  if(has("inheritance","expecting") || has("inheritance","unknown") || has("goals","inherit")){
    card("next","Inheritance","Preparing for a future inheritance in India",
      "India does not currently have a separate inheritance or estate tax in the sources checked for this guide, but other taxes, reporting and paperwork may still apply — nominations, wills and clean titles decide how smoothly transmission goes. Capital gains tax may arise later if you sell; how the original owner's purchase date and cost are treated needs checking for that asset and year.",
      ["Ask (gently, early) whether wills exist and where they're kept; check nominations on bank accounts, demat, mutual funds, insurance and property society records",
       "Make sure your own PAN, OCI and KYC are in order now — heirs with messy records stall everything",
       "Understand the sequence when the time comes: death certificate → legal-heir/succession certificate or probate (rules vary by state and religion) → transmission to heirs → then sale/repatriation",
       "Keep copies of parents' property documents and purchase deeds — you'll need the original cost for capital gains"],
      "What you know of: wills, nominations, property list, where documents live");
    watchItem("Succession, probate and transmission procedures","State courts / respective banks and depositories");
  }
  if(has("inheritance","recent")){
    card("now","Inheritance","Recently inherited: transmission first, decisions second",
      "Assets generally pass by transmission, not transfer — each bank, depository and registrar has its own checklist, and property needs mutation in revenue/society records. India does not currently have a separate inheritance tax in the sources checked, but keep valuation and cost records and check the tax position before any later sale.",
      ["Gather: death certificate, will/probate or legal-heir certificate, your PAN/OCI/passport, address proof",
       "Transmit financial assets first (fastest), property mutation in parallel",
       "Hold/sell/repatriate decisions generally come only once title is in your name"],
      "Death certificate, will or heirship documents, list of assets");
  }
  if(has("inheritance","ownwill") || has("childPlans","guardian")){
    card("next","Wills","Your own will(s): one per jurisdiction usually beats one worldwide",
      "A " + home + " will dealing with Indian assets can work but often needs probate/ancillary process in India; a separate Indian will for Indian assets, coordinated so neither revokes the other, is the common pattern. Guardianship wishes for minor children belong in the will where they live.",
      ["List assets by country before seeing a solicitor",
       "Name executors who can actually act in each country",
       "Review after any birth, marriage, divorce or property purchase"],
      "Asset list by country and who you'd want as executors/guardians");
  }

