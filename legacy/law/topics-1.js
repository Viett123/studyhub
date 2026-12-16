/* Law and Data Protection: Chapter 1 (law, the state, business and technology, background of data protection law) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"W1", part:"Law and the state", title:"What law is, where it comes from, and how it differs from morality and custom",
  nutshell:"**Law** is a system of **general rules of conduct issued or recognised by the state**, **enforced by the state through coercion**, aimed at **regulating social relations**. Four elements: the **issuing entity** (only the state), the **form** (written legal documents in a defined hierarchy), the **guarantee** (education, persuasion and ultimately coercion), and the **purpose** (regulating social relations and keeping order).",
  explain:[
    {h:"Theories of the origin of law"},
    {table:{head:["Theory","Law comes from…"],rows:[["**Theocracy**","divine will"],["**Social contract** (Rousseau, Locke)","the consent of the governed"],["**Natural law** (Aquinas, Grotius)","reason and nature"],["**Economic / socio-political causes** (the slides' explanation)","the emergence of **private property** and **class differentiation** in society"]]}},
    {h:"Law vs morality vs custom"},
    {table:{head:["","Law","Morality and custom"],rows:[["Issuing authority","the **state**","society, belief, conscience, tradition"],["Form","codified in **formal documents**","largely **unwritten**"],["Implementation","backed by **state coercion**","conscience and **social pressure**"]]}},
    "Technology link from the slides: AI ethics principles (transparency, impartiality, accountability) began as morality and are now becoming law — the **EU AI Act 2024** and Vietnam's draft AI law.",
    {note:"Exam trap: a rule is not law because it is good or widely followed. It is law because the **state issued or recognised it** and **enforces** it."}
  ],
  example:[
    "Is \"do not lie to your friends\" law? No: it is a moral rule (unwritten, enforced by conscience and social pressure). Is \"a company must notify a data breach\" law? Yes: written in a legal document issued by the state and enforced with penalties."
  ],
  exercises:[
    {q:"Define law and name its four constituent elements.",a:["A system of general rules of conduct issued or recognised by the state, enforced by the state through coercion, to regulate social relations. Elements: issuing entity (the state), form (written legal documents with a hierarchy), guarantee (education, persuasion, coercion), purpose (regulating social relations, maintaining order)."]},
    {q:"Match each thinker to a theory: Rousseau, Aquinas, Locke, Grotius.",a:["Rousseau and Locke: **social contract**. Aquinas and Grotius: **natural law**."]},
    {q:"Give three differences between law and morality.",a:["Source: the state vs society/conscience. Form: written formal documents vs largely unwritten. Enforcement: state coercion vs conscience and social pressure."]},
    {q:"An online community bans members who post spam. Is the ban \"law\"? Explain.",a:["No. The rule comes from a private community, not the state, and it is enforced by the community, not state coercion. It is a private rule (like custom or contract terms)."]}
  ],
  real:"The EU AI Act shows the path from ethics to law in real time: voluntary AI principles became binding rules with fines."
},

{ id:"W2", part:"Law and the state", title:"Characteristics and roles of law",
  nutshell:"Four **characteristics**: **universality** (applies to everyone, repeatedly, across the territory), **general obligation** (compulsory, no one exempt), **strict formal determinism** (precise form and wording → transparency and predictability), **state guarantee** (education, persuasion, coercion). Five **roles**: **adjusting social relations, protection, education, state organisation and administration, dispute resolution**.",
  explain:[
    {table:{head:["Role","What it means"],rows:[["Adjusting social relations","sets the rules for social and economic relations"],["Protection","human rights, civil rights, property rights, freedom of business"],["Education","forms legal awareness and a culture of compliance"],["State organisation and administration","structures public power and how authority is exercised"],["Dispute resolution","peaceful, institutional ways to settle conflicts (courts, arbitration)"]]}},
    "Memory hook for the characteristics: **U-G-F-S** — Universal, General obligation, Formal, State-guaranteed.",
    {note:"\"Strict formal determinism\" is about **form**: the precise wording of legal documents. It is what makes law predictable, which matters for business planning."}
  ],
  example:[
    "A data protection law requires every company processing personal data to appoint a responsible person. Universality: applies to all companies across the country. General obligation: no company can opt out. Formal determinism: the exact duties are written in the articles. State guarantee: inspections and fines."
  ],
  exercises:[
    {q:"List the four characteristics of law.",a:["Universality; general obligation; strict formal determinism; state guarantee."]},
    {q:"Which role of law is at work: (a) a court settles a contract dispute; (b) a law protects freedom of business; (c) a campaign explains a new traffic rule; (d) the Constitution sets up the Government.",a:["(a) dispute resolution; (b) protection; (c) education; (d) state organisation and administration."]},
    {q:"Why does strict formal determinism matter to a technology start-up?",a:["Precise written rules make the law predictable: the start-up can read exactly what is required, plan compliance and estimate risk before launching a product."]}
  ],
  real:"When a regulator publishes exact retention periods or breach deadlines (\"within 72 hours\"), that precision is formal determinism at work: engineers can build it into systems."
},

{ id:"W3", part:"Law and the state", title:"Law and the state; the socialist rule-of-law state in Vietnam",
  nutshell:"State and law shape each other: **the state enacts law and guarantees its enforcement**; **law sets the structure, authority and limits of public power** (rule of law). **Article 2, Constitution 2013**: Vietnam is \"a socialist rule-of-law state of the People, by the People and for the People\". Core asymmetry: **state agencies may do only what the law permits; citizens may do everything the law does not prohibit**.",
  explain:[
    {h:"Principles of the socialist rule of law in Vietnam (slides)"},
    {ul:["**Constitutional supremacy**: the Constitution stands above all other legal documents.","**Separation, coordination and control** among the legislative, executive and judicial branches.","**Human rights** are respected, protected and guaranteed by the state.","**Independent judiciary**: courts adjudicate independently and obey only the law."]},
    {h:"The legal framework named in Chapter 1"},
    "Constitution 2013; **Law on Promulgation of Legal Documents 2015 (amended 2020)**, which sets the types and hierarchy of legal documents; Personal Data Protection Law 2025; Law on E-commerce 2025.",
    {note:"The asymmetry is the most testable sentence in this topic. Public bodies need a legal basis to act; private persons need a legal prohibition to be stopped."}
  ],
  example:[
    "A city office wants to collect citizens' fingerprints \"to improve services\". Under the rule of law it may do so only if a law gives it that power. A private gym, by contrast, may do anything not prohibited — but data protection law prohibits or restricts such processing, so it is limited too."
  ],
  exercises:[
    {q:"Quote the core of Article 2 of the Constitution 2013.",a:["\"The Socialist Republic of Vietnam is a socialist rule-of-law state of the People, by the People and for the People.\""]},
    {q:"Explain the two directions of the relationship between law and the state.",a:["State → law: the state makes legal rules and enforces them. Law → state: law establishes the structure, authority and limits of public power (the rule of law)."]},
    {q:"List four principles of the socialist rule of law from the slides.",a:["Constitutional supremacy; separation, coordination and control of powers; human rights guaranteed; independent judiciary."]},
    {q:"State the \"core asymmetry\" and apply it: may a ministry publish citizens' tax data without a legal basis?",a:["Agencies may do only what the law permits; citizens may do whatever the law does not prohibit. **No**: without a legal provision allowing it, the ministry may not."]}
  ],
  real:"Data protection law relies on this principle: public authorities cannot use \"legitimate interests\" for their tasks; they need a legal basis in law (public task or legal obligation)."
},

{ id:"B1", part:"Law, business and technology", title:"Business law, why law matters to tech firms, and the five legal risks",
  nutshell:"**Business law** is a **composite** area (civil, commercial, corporate, competition, investment, tax, labour, IP law) governing four groups of relationships: **business relationships, contracts and transactions, market relations, relations with the state**. For technology firms law is **infrastructure for innovation** (property, contracts, dispute resolution, competitive markets). Managers face **five levels of legal risk: compliance, contractual, IP, reputation, strategic**.",
  explain:[
    {table:{head:["Group of relationships","Key laws (slides)"],rows:[["Business relationships","Enterprise Law 2020 (amended 2025); Investment Law 2020"],["Contracts and transactions","Civil Code 2015; Commercial Law 2005; Law on Electronic Transactions 2023; Law on E-commerce 2025"],["Market relations","Competition Law 2018; Consumer Protection Law 2023"],["Relations with the state","registration, taxation, inspection, administrative penalties"]]}},
    {h:"Law as infrastructure (four kinds)"},
    {ul:["**Property**: defines what can be owned, including intangible assets, software and data.","**Contractual**: makes promises enforceable, so firms can deal with strangers at scale.","**Dispute resolution**: courts and arbitration when cooperation breaks down.","**Competitive and market**: keeps markets open for new entrants."]},
    {h:"Five levels of legal risk"},
    {table:{head:["Risk","Example from the slides"],rows:[["Compliance","penalties up to 5% of revenue under the Personal Data Protection Law 2025"],["Contractual","ownership and use of customer data"],["Intellectual property","NYT v. OpenAI (2023): training data and copyright"],["Reputation","Cambridge Analytica (2018): Facebook lost over USD 100 billion in market value"],["Strategic","GDPR (2018) and the DMA (2022) reshaping whole business models"]]}},
    "Law as **competitive advantage**: B2B trust, access to demanding markets (EU, Japan, US), lower cost of capital, talent attraction.",
    {note:"\"Law does not sit against innovation — it is the platform on which innovation is built\" (slides). Expect an essay question built on this sentence."}
  ],
  example:[
    "A Vietnamese app starts selling to EU users. Strategic risk: the GDPR applies extraterritorially (fines up to €20 million or 4% of global turnover). Contractual risk: its cloud contracts must say who controls the customer data. Reputation risk: one breach can destroy user trust."
  ],
  exercises:[
    {q:"Name the five levels of legal risk and give one example of each.",a:["Compliance (PDPL fines up to 5% of revenue); contractual (who owns customer data); IP (NYT v. OpenAI); reputation (Cambridge Analytica); strategic (GDPR, DMA changing business models)."]},
    {q:"Which law governs: (a) a dispute over an online sales contract; (b) a merger that may reduce competition; (c) misleading app-store descriptions harming consumers?",a:["(a) Civil Code 2015 / Commercial Law 2005 / Law on E-commerce 2025; (b) Competition Law 2018; (c) Consumer Protection Law 2023."]},
    {q:"Give three ways strong legal compliance becomes a competitive advantage.",a:["Trust with B2B customers who audit suppliers; access to demanding markets; lower cost of capital; easier talent attraction (any three)."]}
  ],
  real:"Large customers send security and privacy questionnaires before signing with a software supplier; answering them well wins contracts."
},

{ id:"B2", part:"Law, business and technology", title:"The seven core legal areas for technology firms",
  nutshell:"The minimum legal map (A–G): **A. Intellectual property**, **B. Personal data protection**, **C. Electronic transactions and e-commerce**, **D. Competition**, **E. Cybersecurity**, **F. Consumer protection**, **G. Labour and AI**. No technology company touches only one; the manager's task is to know which currently carries the **highest residual risk** for the business model.",
  explain:[
    {table:{head:["Area","Vietnamese laws","Open questions (slides)"],rows:[
      ["A. Intellectual property","IP Law 2005 (amended 2009, 2019, 2022); Berne, TRIPS, WIPO","patents for algorithms, protection of AI-created works, fair use in AI training"],
      ["B. Personal data protection","**Personal Data Protection Law 2025 (in force 1 Jan 2026)**; Decree 13/2023; Cybersecurity Law 2018; references: GDPR, CCPA/CPRA, PIPL","—"],
      ["C. Electronic transactions and e-commerce","Law on Electronic Transactions 2023; **Law on E-commerce 2025 (No. 122/2025/QH15)**","cross-border e-commerce, platform responsibility, algorithmic transparency"],
      ["D. Competition","Competition Law 2018; Decree 35/2020","algorithmic pricing and tacit collusion, gatekeepers (DMA 2022), killer acquisitions"],
      ["E. Cybersecurity","Cybersecurity Law 2018; Law on Information Security 2015; Decree 53/2022","data localisation (Art. 26)"],
      ["F. Consumer protection","Consumer Protection Law 2023; Decree 55/2024","liability of third parties in online transactions (Art. 39)"],
      ["G. Labour and AI","Labour Code 2019","gig workers between employment and independent contracting"]]}},
    "Strategic note from the slides: **Vietnamese firms serving EU users fall under the GDPR extraterritorially** — fines up to EUR 20 million or 4% of global turnover.",
    {note:"Learn one law and one open question per area. A short-answer question like \"which legal areas does a ride-hailing app touch?\" is answered by walking down A–G."}
  ],
  example:[
    "A food-delivery platform: B (customer and rider data), C (online orders), D (pricing algorithms, dominance), E (security, data localisation), F (consumer complaints), G (riders as gig workers), A (its app and brand). The highest residual risk is probably G (worker status) or B (location tracking)."
  ],
  exercises:[
    {q:"Name the seven core legal areas.",a:["IP; personal data protection; electronic transactions and e-commerce; competition; cybersecurity; consumer protection; labour and AI."]},
    {q:"When did Vietnam's Personal Data Protection Law 2025 enter into force, and which earlier decree on personal data does the map list next to it?",a:["**1 January 2026**; **Decree 13/2023**."]},
    {q:"Which area raises the issue of \"tacit collusion by pricing algorithms\"? Which raises \"data localisation\"?",a:["Competition (Competition Law 2018). Cybersecurity (Cybersecurity Law 2018, Art. 26)."]},
    {q:"Map an AI writing-assistant start-up onto the seven areas: which two carry the highest risk and why?",a:["Likely A (IP: training data and ownership of outputs) and B (personal data in prompts and training sets). Other areas apply too (C, E, F), but these two are the most uncertain and most costly if wrong."]}
  ],
  real:"Investors run this map as legal due diligence before funding a tech start-up."
},

{ id:"P1", part:"Data protection foundations", title:"Privacy, data protection and why they matter",
  nutshell:"**Data protection** is the practice of safeguarding personal and sensitive information from **unauthorised access, use, disclosure or destruction**. Under the GDPR it means safeguarding **individuals' privacy rights concerning the processing of personal data**, by giving **rights** to data subjects and imposing **responsibilities** on controllers and processors. The **right to privacy** covers access control, freedom from surveillance, data governance, personal boundaries, autonomy and digital privacy.",
  explain:[
    {h:"What privacy rights let you do (slides)"},
    {ul:["control collection (consent before collection)","restrict processing","know and access the data about you, and have it removed","control transfer (where it goes, no systematic monitoring)","demand anonymisation","challenge improper handling"]},
    {h:"Six reasons organisations should care"},
    {table:{head:["Reason","Scenario from the class quiz"],rows:[["Protecting individual privacy","a customer database with addresses and card numbers leaks"],["Enhancing customer trust","customers share data because it is handled responsibly"],["Mitigating financial risks","a breach causes direct financial losses"],["Enhancing business reputation","a privacy scandal drives customers away"],["Preventing cyber threats","weak protection lets ransomware in"],["Ensuring legal compliance","failing GDPR or CCPA brings fines and lawsuits"]]}},
    "Data protection interacts with **law** (a framework and accountability), **human rights** (privacy, free expression, non-discrimination), **business** (trust, risk, competitive advantage) and **technology** (massive data collection must be used ethically)."
  ],
  example:[
    "A company is caught selling location data and loses customers → reputation. The same company is fined → legal compliance. Its leaked data enables phishing → cyber threats. One event usually touches several of the six reasons; name the main one the question points at."
  ],
  exercises:[
    {q:"Define data protection (general and GDPR sense).",a:["General: safeguarding personal and sensitive information from unauthorised access, use, disclosure or destruction. GDPR: safeguarding individuals' privacy rights concerning the processing of personal data, through rights for data subjects and responsibilities for controllers and processors."]},
    {q:"Match: \"customers share data more willingly with a responsible company\" — which of the six reasons?",a:["Enhancing customer trust."]},
    {q:"Name four things the right to privacy covers.",a:["Any four: access control, freedom from surveillance, data governance, personal boundaries, autonomy, digital privacy."]}
  ],
  real:"Apple's privacy advertising campaigns turned data protection into a selling point: the trust and reputation reasons in action."
},

{ id:"P2", part:"Data protection foundations", title:"The legal framework: from the UDHR to the GDPR, and the GDPR's scope",
  nutshell:"Privacy is protected by the **UDHR (Art. 12)** and the **ICCPR**, but the UN framework does **not** recognise data protection as a separate fundamental right. In Europe: **ECHR 1950 (Art. 8)**, the **European Court of Human Rights (1959)**, **Council of Europe Convention 108**, **Directive 95/46/EC (1995–2018)**, the **EU Charter of Fundamental Rights** (2000, binding from **1 December 2009**), and the **GDPR** — adopted **April 2016**, applicable from **25 May 2018**, directly applicable in all member states.",
  explain:[
    {table:{head:["Year","Instrument","Key point"],rows:[["1948","UDHR Art. 12","respect for private and family life"],["1950 (in force 1953)","European Convention on Human Rights","Art. 8: right to respect for private life, which includes data protection"],["1959","European Court of Human Rights (Strasbourg)","interprets and enforces the ECHR, including Art. 8"],["1966","ICCPR (Art. 17)","no arbitrary or unlawful interference with privacy, home, correspondence"],["1981 (slides' timeline: 1980)","Council of Europe Convention 108","first binding international treaty on automatic processing of personal data"],["1995–2018","Directive 95/46/EC","the main EU instrument before the GDPR; ineffective, so reformed"],["2000 / 2009","EU Charter of Fundamental Rights","data protection a fundamental right (Art. 8 Charter), binding from 1 Dec 2009"],["2013–","UN resolutions","\"The Right to Privacy in the Digital Age\""],["2016 / 2018","GDPR","adopted April 2016, applicable 25 May 2018; a global model (Japan, Brazil, South Korea, Chile, Argentina, Kenya)"]]}},
    {h:"Who the GDPR applies to"},
    {ul:["Organisations **established in the EU** that process personal data (wherever the processing happens).","Organisations **outside the EU** that **offer goods or services** to people in the EU or **monitor their behaviour** in the EU (extraterritorial reach)."]},
    {h:"Where it does not apply"},
    {ul:["Processing covered by the **Law Enforcement Directive** (police, criminal justice).","**National security**.","Individuals' **purely personal or household** activities (your own phone contacts, a family photo album)."]},
    {note:"The ECHR (Council of Europe, Strasbourg court) is **not** the EU Charter (EU, Luxembourg court). Exams like to test that difference."}
  ],
  example:[
    "A Ho Chi Minh City company with no EU office sells online courses in euros to students in Germany. The GDPR **applies**: it offers services to people in the EU. If it only served Vietnamese students and an EU tourist happened to sign up once, it would not be targeting the EU."
  ],
  exercises:[
    {q:"When was the GDPR adopted and when did it become applicable?",a:["Adopted in **April 2016**; applicable from **25 May 2018**."]},
    {q:"What did the GDPR replace, and why?",a:["Directive 95/46/EC (1995). It was ineffective (fragmented national implementations), so the EU reformed the law with a directly applicable regulation."]},
    {q:"Does the GDPR apply? (a) a French bakery's customer list; (b) a US app that tracks the location of users in Spain; (c) a person's private WhatsApp contacts; (d) a police database used for criminal investigations.",a:["(a) **yes** (established in the EU); (b) **yes** (monitoring behaviour in the EU); (c) **no** (household exemption); (d) **no** (Law Enforcement Directive)."]},
    {q:"Which article of the ECHR protects private life, and which court enforces it?",a:["**Article 8**; the **European Court of Human Rights** in Strasbourg (set up 1959)."]}
  ],
  real:"Because of the targeting rule, many non-EU websites show cookie banners and GDPR privacy notices to European visitors."
}
);
