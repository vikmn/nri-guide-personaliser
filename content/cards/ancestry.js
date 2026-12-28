  /* Ancestry / family records: routing only. This site never searches
     records, never asks for names, and sends the reader to the official
     or repository page that holds (or points to) the record. Coverage
     is patchy by era, place and community — every card says so. */
  var ancestryWanted = anyOf("ancestryGoal",["familyTree","descent","certificate","place"]) ||
    has("goals","ancestry");
  if(ancestryWanted){
    card("next","Ancestry","Ancestry records: where old Indian family records may be found",
      "There is no single searchable register of old Indian births and deaths. Where a record may sit depends mainly on the era, the place, and the community that kept the register — civil registration, a municipality, a faith register, a state or national archive, or the India Office Records in London. This guide routes you to those places; it does not search records for you, and it never asks for names. Coverage is patchy and an index entry is a clue, not proof — check the original record where you can. General information only.",
      ["Start with the most recent person you know about and work backwards, one generation at a time",
       "Use the era and place answers below to pick the first repository — the guide page links each one",
       "Keep your own research log (names stay in your log, not here): source, date, place, and how sure you are",
       "Try variant spellings and old place names — records were written by hand, in several languages and scripts"],
      "What you already know, kept in your own notes: approximate dates, places (with old spellings), and any family documents",
      { href:"https://nri.thepracticeroom.blog/guides/ancestry-records-india/",
        label:"Open the ancestry records guide" });
  }
  if(ancestryWanted && has("ancestryEra","before1947")){
    card("next","Ancestry","Before 1947: India Office, church and archive records",
      "For the British India period, the best-known route is the India Office Records at the British Library in London — including ecclesiastical returns of baptisms, marriages and burials — with indexes and transcriptions through the Families in British India Society (FIBIS) and selected collections on FamilySearch (for example India births and baptisms, 1786–1947, and deaths and burials, 1719–1948). Be aware of the bias: those church returns relate almost entirely to European, Eurasian and Christian families, so absence there proves nothing for most Indian families. Princely states, and places now in Pakistan, Bangladesh or Burma, kept their own records, and state archives in India hold much that was never sent to London. General information only.",
      ["Check the FIBIS database and wiki first for indexes and for which records exist for your place",
       "Check FamilySearch's India collections — partial indexes, so verify against the original record",
       "Use the British Library archives catalogue for India Office Records references before planning a visit or copy order",
       "For Indian families outside the church returns, ask the relevant state archive what survives for the district and period"],
      "Approximate dates, the place (with its presidency / princely state, if known), and any service, school or employer clue",
      { href:"https://nri.thepracticeroom.blog/guides/ancestry-records-india/",
        label:"Ancestry guide: pre-1947 routes and official links" });
  }
  if(ancestryWanted && anyOf("ancestryEra",["1947to1969","1970to2014"])){
    card("next","Ancestry","1947–2014: the registrar and municipality for the place of the event",
      "Births and deaths in India are registered where the event happened, under the Registration of Births and Deaths Act 1969 (in force from 1970) and the arrangements before it — so for these decades the record, if it was made and survives, generally sits with the local registrar, municipality or panchayat for that place, or in the state system above them. Digitisation varies a lot by state and city: some municipalities have put older certificates online or into DigiLocker, many have not, and older manual registers may need a written application to the registrar. The national Civil Registration System portal is the front door for states that use it, but it mainly holds newer registrations. General information only — check the state or municipal page for your place.",
      ["Identify the exact town or village and district as they were then — boundaries and names have changed",
       "Check whether that state or municipality offers old certificates online (state portal, municipal site, or DigiLocker)",
       "If not, apply to the local registrar for a search/extract, with approximate date and place and your relationship",
       "In parallel, check faith and community registers for the place — they often cover years civil registration missed"],
      "Place of the event, approximate date, parents' names as you know them (in your own application, not here), and proof of relationship if asked",
      { href:"https://nri.thepracticeroom.blog/guides/ancestry-records-india/",
        label:"Ancestry guide: registrar and municipal routes" });
  }
  if(ancestryWanted && has("ancestryEra","2015plus")){
    card("next","Ancestry","Recent records: Civil Registration System and state portals",
      "For recent births and deaths, registration is generally through the Civil Registration System (CRS) — the national portal run by the Registrar General of India — or the state/municipal system for the place of the event, and certificates may be downloadable or available in DigiLocker where the issuing authority has put them there. You generally need the registration details (or enough event details for the registrar to search), and access rules vary. General information only — follow the official portal for your state.",
      ["Start at the official CRS portal, or the state/municipal portal for the place of the event if that state runs its own",
       "Have the event date, place and registration number if you have it — downloads generally ask for these",
       "If the certificate was issued by a municipality that is on DigiLocker, check there too",
       "Beware lookalike sites: official portals are on gov.in domains"],
      "Event date and place, registration number if known, and your relationship to the person",
      { href:"https://nri.thepracticeroom.blog/guides/ancestry-records-india/",
        label:"Ancestry guide: CRS and state portal links" });
  }
  if(ancestryWanted && has("ancestryEra","mixed")){
    card("next","Ancestry","Era not pinned down yet: work backwards from what is certain",
      "Most family searches cross eras, and each era has a different home for its records. The reliable method is to start with the most recent event you can document — a passport, a certificate, a dated photograph — and step back one generation at a time, letting each record supply the names, place and approximate dates for the search before it. Jumping straight to the oldest ancestor usually fails because the place and spelling are not yet pinned down. General information only.",
      ["List what is certain, with dates, in your own notes — most recent first",
       "For each step back, note the era it falls in and use that era's route in the guide",
       "Expect the place name, district and spelling to change as you go back",
       "Record negative searches too, so you do not repeat them"],
      "Your most recent documented family event, and the documents behind it",
      { href:"https://nri.thepracticeroom.blog/guides/ancestry-records-india/",
        label:"Ancestry guide: era-by-era routes" });
  }
  if(ancestryWanted && has("ancestryFaith","christian")){
    card("next","Ancestry","Christian family records: parish, diocese and church returns",
      "Church registers are often the richest surviving source: baptisms, marriages and burials were recorded by parishes and dioceses, copies of many British India returns went to London (now the India Office Records), and FamilySearch holds selected India church collections, including Catholic records. Start with the parish or diocese for the place if you know it; indexes (FIBIS, FamilySearch) can point to the register, but check the original entry where possible — transcriptions contain errors. Access to recent registers may be restricted for privacy. General information only.",
      ["Identify the denomination and likely parish/diocese for the place and period",
       "Search FIBIS and FamilySearch indexes for a pointer, then view or order the original entry",
       "Ask the diocese/parish archive what registers survive and how copies are requested",
       "Note godparents and witnesses — they are often relatives and open the next step"],
      "Place, approximate dates, denomination if known, and any baptism/marriage certificate already in the family",
      { href:"https://nri.thepracticeroom.blog/guides/ancestry-records-india/",
        label:"Ancestry guide: church record routes" });
  }
  if(ancestryWanted && anyOf("ancestryFaith",["hindu","muslim","sikh","other"])){
    card("next","Ancestry","Faith and community records: local, not central",
      "For most Hindu, Muslim, Sikh, Jain, Buddhist, Parsi, Jewish and other families there is no central historical register to search. What may exist is local: temple, mosque, gurdwara or community records; pilgrimage registers kept by priest families at places such as Haridwar (some indexed on FamilySearch); marriage and death records kept by community bodies; and, alongside them, civil registration, land and property records, school and service records, and newspaper notices. Survival varies enormously by place, so the honest first step is asking what the local archive, municipality and community institutions actually hold. General information only.",
      ["Ask family elders which place, institution or priest/community record-keeper the family used",
       "Check whether pilgrimage or community registers for that place have been indexed (FamilySearch lists some)",
       "Run the civil route in parallel: local registrar/municipality for the place of the event",
       "Use land, school, service and newspaper clues to pin the place and dates before paying for searches"],
      "Ancestral place, community/institution names as the family remembers them, and approximate dates",
      { href:"https://nri.thepracticeroom.blog/guides/ancestry-records-india/",
        label:"Ancestry guide: community record routes" });
  }
  if(ancestryWanted && anyOf("ancestryGoal",["descent","certificate"])){
    card("next","Ancestry","Using a record as proof: index, copy, or certified copy?",
      "If the record must prove descent — for an OCI application, inheritance, or a legal heir process — an index entry or a screenshot may not be enough. Check first what the accepting authority (the Indian mission, a court, a bank) actually requires: a certified copy or extract from the registrar/archive that holds the register, legalisation/apostille, or supporting documents linking each generation. Ordering the wrong form wastes months, so confirm the requirement before paying for copies or searches. This is general information, not legal advice — for inheritance proof, a qualified lawyer in India can confirm what will be accepted.",
      ["Ask the accepting authority for its document list before ordering anything",
       "Order certified copies/extracts from the holder of the original register, not just an index printout",
       "Build the chain: each generation linked by a record naming the parents",
       "Keep originals safe and send copies unless originals are expressly required"],
      "The authority's document list, and the chain of records you already hold",
      { href:"https://nri.thepracticeroom.blog/guides/ancestry-records-india/",
        label:"Ancestry guide: proof and certified copies" });
  }
  if(ancestryWanted && (has("ancestryKnown","little") ||
     anyOf("ancestryPlace",["region","unknown"]))){
    card("next","Ancestry","Starting with very little: clues before archives",
      "Archives reward a place and an approximate date; without them, searches are guesswork. The cheapest progress usually comes first from family: elders' memories (record them, with permission), old passports and travel documents, letters and photographs with writing on the back, school/service papers, and the names of villages, districts and institutions as the family says them. Migration records in the country the family moved to may name the birthplace and next of kin. Pin down one place and one decade, then use the era routes. General information only.",
      ["Interview the oldest relatives you can, and write down places exactly as pronounced",
       "Gather family documents and photograph backs — dates, studios and postmarks are clues",
       "Check arrival/passenger and naturalisation records in the destination country for birthplace clues",
       "Pick the single most certain place + decade and start the archive route there"],
      "Family stories, documents and photographs you already hold — names stay in your own notes",
      { href:"https://nri.thepracticeroom.blog/guides/ancestry-records-india/",
        label:"Ancestry guide: starting points" });
  }
