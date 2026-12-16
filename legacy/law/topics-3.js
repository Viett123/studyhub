/* Law and Data Protection: data subject's rights (Ch. 4), special categories (Ch. 5), remedies, liability and penalties (Ch. 6), exam method */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"S1", part:"Data subject's rights", title:"The rights map and the right to be informed (Arts. 12–14)",
  nutshell:"Eight rights: **informed (Arts. 12–14), access (15), rectification (16), erasure (17), restriction (18), portability (20), object (21), automated decisions (22)**. Art. 12 sets the ground rules: answer **without undue delay and within one month** (extendable by **two further months** for complex or numerous requests, telling the person why), **free of charge** (a reasonable fee or refusal only for manifestly unfounded or excessive requests), information **concise, transparent, intelligible, in plain language**.",
  explain:[
    {table:{head:["Right","Article","Core idea"],rows:[["Be informed","12–14","know what is done with your data"],["Access","15","get confirmation and a copy"],["Rectification","16","fix inaccurate or incomplete data"],["Erasure","17","\"right to be forgotten\""],["Restriction","18","freeze processing (store only)"],["Portability","20","receive and move your data"],["Object","21","stop processing based on public task or legitimate interests; absolute for direct marketing"],["Automated decisions","22","no solely automated decisions with legal or similarly significant effects"]]}},
    {h:"Right to be informed: what, when, how"},
    {table:{head:["","Data collected from the person (Art. 13)","Data obtained elsewhere (Art. 14)"],rows:[["When","**at the time of collection**","within a **reasonable period, at the latest one month**; or at the first communication; or before first disclosure to another recipient"],["What (key items)","controller identity and contact, DPO, purposes and **legal basis**, legitimate interests, recipients, transfers abroad, retention period, the rights, right to withdraw consent, right to complain, whether providing data is required, automated decisions","the same, plus the **categories of data** and the **source**"],["Exemptions","the person **already has** the information","already has it; impossible or **disproportionate effort**; obtaining is required by law; professional secrecy"]]}},
    "How: a **layered** notice (short summary + \"learn more\"), just-in-time notices at the point of collection, icons, dashboards. Real case: **WhatsApp €225 million (Irish DPC, 2021)** for transparency failings.",
    {note:"Timing trap: a data broker that buys an e-mail address on 1 March and first informs the person on 15 June is **late** (more than one month, Art. 14(3)(a))."}
  ],
  example:[
    "A clothing website shows a two-line privacy summary with a \"Learn more\" link right above the \"Create account\" button. That is a compliant **layered notice** given **at the time of collection** (Art. 13)."
  ],
  exercises:[
    {q:"Name all eight data subject rights with their articles.",a:["Informed 12–14, access 15, rectification 16, erasure 17, restriction 18, portability 20, object 21, automated decision-making 22."]},
    {q:"An online shop charges €25 for the first copy of a customer's data. Complies or violates? Which right?",a:["**Violates**: the first copy must be free (Arts. 12(5), 15(3)). Right of **access**."]},
    {q:"A bank receives an access request on 3 March and sends a full free copy on 25 March. Complies?",a:["**Complies**: within one month, free of charge."]},
    {q:"When must the information under Art. 14 be given if the data is used to contact the person?",a:["At the latest at the time of the **first communication** with the person (and in any case within one month of obtaining the data)."]}
  ],
  real:"The \"Download your data\" buttons in Google and Facebook exist because of the access and portability rights."
},

{ id:"S2", part:"Data subject's rights", title:"Access, rectification and erasure (Arts. 15–17)",
  nutshell:"**Access (15)**: confirmation, a **copy** of the data (first copy free) and information (purposes, recipients, retention, source, rights). **Rectification (16)**: correct inaccurate data and complete incomplete data **without undue delay**. **Erasure (17)**, the \"right to be forgotten\": delete when one of the **grounds** applies, unless an **exception** applies.",
  explain:[
    {h:"Erasure: when it applies (Art. 17(1))"},
    {ol:["Data **no longer necessary** for the purpose.","Consent **withdrawn** and no other basis.","The person **objects** (Art. 21) and there are no overriding grounds (or direct marketing).","Processed **unlawfully**.","Erasure required by a **legal obligation**.","Data of a **child** collected for online services."]},
    {h:"Exceptions (Art. 17(3))"},
    {ul:["freedom of expression and information (e.g. journalism)","compliance with a legal obligation or a public task","public health","archiving, research, statistics (if erasure would seriously impair them)","establishment, exercise or defence of legal claims"]},
    {h:"Case: Google Spain (C-131/12, 2014)"},
    "A Spanish man asked Google to delist old newspaper links about his debts. The CJEU held that a search engine is a **controller** and must delist results that are inadequate, irrelevant or no longer relevant, balancing privacy against the public's interest in the information. The newspaper archive itself could stay.",
    {note:"Rectification is not erasure: a customer who says \"my address is wrong\" wants **rectification (16)**. A bank that fixes it after four months, without reason, **violates** Art. 12(3) (one month)."}
  ],
  example:[
    "A former customer withdraws consent for marketing and asks a shop to delete her data. Ground: consent withdrawn (17(1)(b)). But the shop must keep invoices for tax law: exception **legal obligation** (17(3)(b)). Answer: delete the marketing data, keep the invoices only as long as the law requires, and tell her why."
  ],
  exercises:[
    {q:"What must a controller give in response to an access request (three items)?",a:["Confirmation that it processes the data; a copy of the data; information such as purposes, recipients, retention period, source, and the person's rights."]},
    {q:"Erasure request: a patient asks a hospital to delete her medical record from three years ago. Outcome?",a:["Likely **refused in part**: medical records must be kept for a legally required period and for public health/care (exceptions in 17(3)(b) and (c)). The hospital must explain the reason."]},
    {q:"Give four of the six grounds for erasure.",a:["No longer necessary; consent withdrawn; successful objection; unlawful processing; legal obligation to erase; child's data for online services (any four)."]},
    {q:"What did the CJEU decide in Google Spain (C-131/12)?",a:["A search engine is a controller and must, on request, delist links to information that is inadequate, irrelevant or no longer relevant, after balancing the person's rights against the public interest."]}
  ],
  real:"Google publishes a transparency report with hundreds of thousands of delisting requests from Europeans every year."
},

{ id:"S3", part:"Data subject's rights", title:"Restriction, portability, objection and automated decisions (Arts. 18, 20–22)",
  nutshell:"**Restriction (18)**: data is **only stored**, not otherwise used, while an issue is resolved. **Portability (20)**: data the person **provided**, processed by **consent or contract** and by **automated means**, in a **structured, commonly used, machine-readable** format, and transmitted directly to another controller where feasible. **Object (21)**: stop processing based on **public task or legitimate interests** unless compelling grounds; **always** for **direct marketing**. **Art. 22**: no **solely automated** decision with **legal or similarly significant effects**, except contract necessity, law, or explicit consent — with safeguards (human intervention, the right to express one's view and contest).",
  explain:[
    {h:"Restriction: four grounds (Art. 18(1))"},
    {ol:["Accuracy **contested** — while it is checked.","Processing **unlawful** but the person prefers restriction to erasure.","Controller no longer needs the data but the person needs it for **legal claims**.","Person has **objected** — while the balance is checked."]},
    "Restricted data may still be stored and used only with consent, for legal claims, to protect another person, or for important public interest. A social network that restricts data during a complaint but **keeps using it for targeted ads violates** Art. 18. The controller must tell the person before lifting a restriction.",
    {h:"Portability"},
    "A CSV or JSON file of call history sent within two weeks to a customer switching providers: **complies**. A scanned PDF of printed screenshots: **violates** (not machine-readable).",
    {h:"Object"},
    {ul:["Legitimate interests / public task: the controller must stop unless it shows **compelling legitimate grounds** overriding the person's interests, or needs it for legal claims.","**Direct marketing: absolute** — stop immediately (\"our system needs time\" for three months is a violation).","Research and statistics: may be refused if the processing is necessary for a task in the public interest."]},
    {h:"SCHUFA (C-634/21, 2023)"},
    "A credit agency computes a score; banks base loan decisions on it. The CJEU held that producing the score is itself an **automated individual decision** under Art. 22 when the score **plays a determining role** in the bank's decision.",
    {note:"Art. 22 needs **solely** automated and a **legal or similarly significant effect**. An insurer pricing online automatically but explaining the main factors and offering human review on request is a compliant design."}
  ],
  example:[
    "A customer disputes his electricity bill and asks the company not to use the meter data until it is checked. The company pauses debt collection until the check ends → **complies** with restriction (accuracy contested)."
  ],
  exercises:[
    {q:"A user unsubscribes from a newsletter; the company keeps e-mailing for three months, saying its system needs time. Which right, and is it a violation?",a:["Right to **object** to direct marketing (Art. 21(2)–(3)): absolute, must stop — **violation** (and consent withdrawn too)."]},
    {q:"Which data does the portability right cover?",a:["Personal data the person **provided** (including observed data from their use), processed on the basis of **consent or contract**, by **automated means**."]},
    {q:"A recruitment platform rejects applicants automatically by CV-scanning AI, with no human involved. Which right? What must the company offer?",a:["**Art. 22**: a solely automated decision with significant effects. It needs an exception (e.g. necessary for the contract or explicit consent) **and** safeguards: human intervention, the right to express a view and contest the decision."]},
    {q:"Give the four grounds for restriction of processing.",a:["Accuracy contested; unlawful processing but the person opposes erasure; needed by the person for legal claims; objection pending verification."]}
  ],
  real:"Number portability between phone companies inspired data portability: switching should not mean losing your history."
},

{ id:"K1", part:"Special categories", title:"Special categories of personal data (Art. 9) and criminal data (Art. 10)",
  nutshell:"Processing the **eight special categories** is **prohibited** unless one of the **ten exceptions** in **Art. 9(2)** applies — **and** a lawful basis under **Art. 6** is still needed. The categories: **racial or ethnic origin, political opinions, religious or philosophical beliefs, trade union membership, genetic data, biometric data (for unique identification), health data, sex life or sexual orientation**. Criminal convictions and offences (**Art. 10**) are separate: processing only **under official authority** or when authorised by law with safeguards; a private company may not keep its own criminal-records register.",
  explain:[
    {h:"Three questions for any case"},
    {ol:["**Special category?** One of the eight (or criminal data, Art. 10).","**Lawful basis?** Always one under Art. 6.","**Exception?** One of the ten in Art. 9(2) — otherwise prohibited."]},
    {h:"The ten exceptions (Art. 9(2))"},
    {table:{head:["","Exception","Example"],rows:[["(a)","**explicit consent**","separate, unticked box in a health app"],["(b)","employment, social security and social protection law","recording a workplace injury for the legally required insurance report"],["(c)","**vital interests** when the person cannot consent","rescuer reads an unconscious climber's allergy card"],["(d)","not-for-profit body with a political, philosophical, religious or trade-union aim — members only, not disclosed outside without consent","a church's member list for meeting notices"],["(e)","data **manifestly made public** by the person","a politician's own public statement of her party"],["(f)","legal claims, courts","evidence in a discrimination lawsuit"],["(g)","substantial public interest, based on law","anti-doping rules"],["(h)","health or social care, preventive or occupational medicine (professional secrecy)","a doctor's patient file"],["(i)","public health","epidemic monitoring"],["(j)","archiving, research, statistics","a medical research study with safeguards"]]}},
    {h:"Biometric data"},
    "A photo is biometric data **only when processed through specific technical means for unique identification** (Rec. 51). A staff photo on a website is personal data, not a special category; a face-recognition template is.",
    {note:"\"Vital interests\" only covers situations where the person **cannot** consent. A hospital that keeps relying on vital interests for routine check-ups once the patient is awake is **wrong**: it should rely on health care (9(2)(h))."}
  ],
  example:[
    "A gym replaces access cards with iris scanners and offers no alternative. Iris templates are **biometric data for unique identification** (special category). The only realistic exception is explicit consent, but with no alternative it is **not freely given** → **incorrect**. Offer a card as an alternative."
  ],
  exercises:[
    {q:"List the eight special categories.",a:["Racial or ethnic origin; political opinions; religious or philosophical beliefs; trade union membership; genetic data; biometric data for unique identification; health data; sex life or sexual orientation."]},
    {q:"Correct or incorrect? A canteen records halal and vegetarian meal orders only to count portions, without linking them to named employees.",a:["**Correct**: not linked to identifiable people, so no personal data (and no religious-belief data) is processed."]},
    {q:"Correct or incorrect? HR notes \"joined strike on 12 March\" and uses it in promotion decisions.",a:["**Incorrect**: reveals trade-union activity (special category) with no exception, and it is discriminatory/unfair use."]},
    {q:"A religious association sells its member list to a marketing firm. Correct?",a:["**Incorrect**: exception 9(2)(d) only covers members and contacts within the association's aims and **no disclosure outside without consent**."]},
    {q:"Why is consent \"hardly free\" when an employer asks for health data?",a:["The employment relationship creates an imbalance of power; refusing may have consequences (lost bonus), so consent is not freely given."]}
  ],
  real:"Biometric face-recognition services have been fined by several EU authorities for scraping photos to build identification databases without any Art. 9 exception."
},

{ id:"K2", part:"Special categories", title:"Special categories in the case law: inferred data, \"made public\", online pharmacy orders, traffic offences",
  nutshell:"The CJEU reads Art. 9 **broadly**: data that can **indirectly reveal** a special category is covered (**C-184/20**); visiting a website or app is **not** \"manifestly making public\" (**C-252/21, Meta**); customer data from **online orders of pharmacy-only medicines** is **health data** (**C-21/23**); **road-traffic penalty points** are **criminal-offence data** under Art. 10 (**C-439/19**).",
  explain:[
    {table:{head:["Case","Facts","Rule"],rows:[
      ["**C-184/20** OT (2022)","a law required officials to publish declarations including their spouse's or partner's name","names that can **indirectly reveal** sexual orientation are special-category data; inference counts"],
      ["**C-252/21** Meta v Bundeskartellamt (2023)","Meta collected data on users' visits to third-party sites and apps (e.g. political or health sites)","such data can reveal special categories; **visiting a site or clicking does not make data \"manifestly public\"** — that needs a deliberate choice to make it public"],
      ["**C-21/23** Lindenapotheke (2024)","a pharmacy sold pharmacy-only medicines online; a competitor sued","order data (name, address, medicine) is **health data**, even without a prescription, because it can reveal health"],
      ["**C-439/19** Latvian penalty points (2021)","a public register disclosed drivers' penalty points","penalty points for traffic offences are **criminal-offence data** under Art. 10; publishing them is not justified"]]}},
    {h:"The inference rule in practice"},
    {ul:["A bank infers ethnicity from surname and birthplace and lowers credit scores → special-category data **and** discrimination: **incorrect**.","A news app tags users \"left-leaning\" from reading habits and sells the segment → political opinions inferred, no exception: **incorrect**.","A social platform suggests an \"LGBT+ community\" group from browsing and friends → inferred sexual orientation: needs explicit consent."]},
    {note:"\"Manifestly made public\" is narrow: an actor who **announces** her religion in a public interview has made it public; a user who simply **visits** a religious website has not."}
  ],
  example:[
    "A period-tracking app asks for a separate opt-in to share reproductive-health data with research partners, and users can withdraw in settings. Health data (special category), exception **explicit consent (9(2)(a))**, separate and withdrawable → **correct**."
  ],
  exercises:[
    {q:"What did the CJEU decide in C-184/20 about indirectly revealing data?",a:["Data that can **indirectly** reveal a special category (e.g. a partner's name revealing sexual orientation) falls under Art. 9."]},
    {q:"Meta argues that users who visit a political party's website have \"manifestly made public\" their political opinions. Correct? (C-252/21)",a:["**No**. Visiting a site or using an app is not a deliberate act of making the data public; the exception does not apply."]},
    {q:"Are road-traffic penalty points special-category data, criminal data, or ordinary data?",a:["**Criminal-offence data** under Art. 10 (C-439/19)."]},
    {q:"An online pharmacy says order data for non-prescription pharmacy medicines is not health data. Correct? (C-21/23)",a:["**No**: such order data can reveal information about health, so it is health data under Art. 9."]}
  ],
  real:"Ad-tech segments like \"interested in diabetes\" or \"pregnant\" are inferred health data: this case law is why such targeting is so risky in the EU."
},

{ id:"E1", part:"Remedies, liability and penalties", title:"Complaints and judicial remedies (Arts. 77–80)",
  nutshell:"Two routes, usable **in parallel** (C-132/21): a **free complaint to a supervisory authority** (Art. 77) and a **court action** against the controller or processor (Art. 79). The authority must handle the complaint and inform the person **within 3 months**, or the person can sue the **authority** (Art. 78(2)); its binding decisions can be **challenged in court** (Art. 78(1)), in the courts of its own member state. A **not-for-profit body** can represent people (Art. 80(1)), and act **without a mandate** only where national law allows (Art. 80(2)).",
  explain:[
    {table:{head:["Question","Answer"],rows:[["Where to complain? (Art. 77)","member state of **habitual residence, place of work, or alleged infringement** — the person chooses"],["Cost?","**free**; authorities must make it easy (e.g. an electronic form, Art. 57(2))"],["Cross-border?","**one-stop-shop**: the authority of the main EU establishment leads (e.g. Ireland), the local one keeps the person informed"],["Where to sue the controller? (Art. 79(2))","where the controller or processor has an **establishment**, or where the person **habitually resides** — except a public authority using public powers: only its own courts"],["Is a complaint decision binding?","yes; courts review it fully (SCHUFA C-26/22, C-64/22)"],["Must the authority fine?","it must **act** when needed but **chooses the measure** (Land Hessen C-768/21)"]]}},
    "Preliminary rulings (Art. 267 TFEU): a national court asks the CJEU how to interpret EU law or whether an EU act is valid. Schrems II (**C-311/18**, 2020) invalidated the EU–US **Privacy Shield** through this route. EU institutions follow **Regulation 2018/1725**, supervised by the **EDPS**.",
    "Representation without a mandate: a German consumer association could sue Meta without users' mandates because German law allows it (**C-319/20**); a failure to inform users properly can ground such an action (**C-757/22**).",
    {note:"Complaint and lawsuit are **not either–or**. A person whose complaint gets no answer after four months can sue the authority (78(2)) **and** sue the controller (79)."}
  ],
  example:[
    "A French resident working in Belgium has her data mishandled by a social network whose EU establishment is in Ireland. She may complain in France, Belgium or Ireland; Ireland leads under the one-stop-shop. She may also sue in France (habitual residence) or Ireland (establishment)."
  ],
  exercises:[
    {q:"Where can a data subject lodge a complaint under Art. 77?",a:["In the member state of habitual residence, place of work, or the alleged infringement — their choice."]},
    {q:"An authority has not handled a complaint or given any information after four months. What can the person do?",a:["Take the **authority** to court (Art. 78(2)), and independently sue the controller (Art. 79)."]},
    {q:"The Italian tax authority processes data of someone living in Austria while assessing Italian tax. Where can she sue?",a:["Only in **Italian** courts: the controller is a public authority acting in the exercise of its public powers (Art. 79(2) exception)."]},
    {q:"Can a consumer association sue without being mandated by any user?",a:["Only if **national law** provides for it (Art. 80(2)), as in Germany (C-319/20). Such actions cannot claim compensation on users' behalf."]}
  ],
  real:"Max Schrems's NGO noyb files representative complaints across the EU; its cases led to Schrems I and II and many cookie-banner decisions."
},

{ id:"E2", part:"Remedies, liability and penalties", title:"Liability and compensation (Art. 82)",
  nutshell:"Anyone who suffers **material or non-material damage** from a GDPR infringement can claim compensation (Art. 82(1)). Three conditions (**C-300/21 Österreichische Post**): **infringement + damage + causal link**. Non-material damage has **no seriousness threshold** but must be **real and proven** (C-300/21, C-687/21); **well-founded fear of misuse** after a breach can count (**C-340/21**). Compensation is **full and compensatory, not punitive** (**C-741/21**).",
  explain:[
    {table:{head:["Material damage","Non-material damage"],rows:[["out-of-pocket loss, measurable","emotional harm from the illegal processing"],["lost job after unlawful disclosure; loan refused on wrong data; higher price from profiling; €900 fraudulent payments after a breach","distress, embarrassment, loss of control over one's data (Rec. 85), well-founded fear of misuse (C-340/21)"]]}},
    {h:"Who pays?"},
    {ul:["**Controller**: liable for damage from processing that infringes the GDPR (82(2)).","**Processor**: liable only if it **broke its own processor duties** or acted **outside or contrary to lawful instructions**.","**Several parties**: each liable for the **entire** damage so the victim is fully paid (82(4)); the payer recovers the others' shares (82(5)).","**Exemption**: only by proving it is **not in any way responsible** (82(3)). After a hack, the controller must prove its security was appropriate (C-340/21)."]},
    {note:"No damage, no compensation: an infringement alone (data kept too long) is not enough if the person cannot show harm (C-300/21). The authority can still fine the company."}
  ],
  example:[
    "A hospital's IT processor leaves a server unpatched; patient files leak. A patient claims €10,000. She can claim the **full** amount from the hospital (controller); the hospital then recovers, say, 70% from the processor (82(4)–(5)). If the hospital had told the processor to delete the files and it did not, the **processor** is directly liable for acting contrary to instructions."
  ],
  exercises:[
    {q:"State the three conditions for compensation under Art. 82.",a:["An infringement of the GDPR; damage actually suffered (material or non-material); a causal link between them (C-300/21)."]},
    {q:"Hackers publish a tax agency's files. A taxpayer has no financial loss but fears identity fraud. Can she get compensation?",a:["Possibly: a **well-founded** fear of misuse can be non-material damage (C-340/21); the court checks it is real, not hypothetical."]},
    {q:"A mailing firm sent a retailer's newsletters exactly as instructed; the retailer had no consent for the list. Who is liable?",a:["The **retailer** (controller): the missing legal basis is its responsibility. The processor followed lawful instructions and its own duties, so it is not liable."]},
    {q:"Can a court raise compensation because the breach was intentional and serious?",a:["**No**: compensation repairs the harm; it is not a punishment (C-741/21). Gravity matters for fines, not damages."]}
  ],
  real:"Mass claims after data breaches (for example against airlines and banks) rely on Art. 82; their size depends on how many people can prove real damage."
},

{ id:"E3", part:"Remedies, liability and penalties", title:"Sanctions: corrective powers and administrative fines (Arts. 58, 83–84)",
  nutshell:"Authorities have **corrective powers** (Art. 58(2)): **warnings, reprimands, orders** to comply or erase or inform, **temporary or definitive limitation including a ban**, and **suspension of data flows** to third countries. **Fines** (Art. 83) must be **effective, proportionate and dissuasive**. Two tiers: **lower — up to €10 million or 2%**, **higher — up to €20 million or 4%** of **total worldwide annual turnover of the preceding year, whichever is higher**. Member states add other penalties, even criminal ones (Art. 84).",
  explain:[
    {table:{head:["Tier","Maximum","Infringements"],rows:[["Lower (83(4))","€10 m or **2%**","controller/processor duties: security, breach notification, DPIA, DPO, records, by design (Arts. 8, 11, 25–39); certification and monitoring bodies"],["Higher (83(5))","€20 m or **4%**","**basic principles**, legal basis, **consent**, special categories (Arts. 5–7, 9); **data subjects' rights** (12–22); **international transfers** (44–49)"]]}},
    {h:"Computing the maximum"},
    "Group with €2 billion turnover, invalid consent (higher tier): 4% of €2 bn = **€80 million** > €20 m → max **€80 million**. Start-up with €5 million turnover, no DPIA (lower tier): 2% of €5 m = €100,000 < €10 m → max **€10 million**. \"Undertaking\" = the whole economic unit, often the **group** (Rec. 150; **ILVA C-383/23**, 2025).",
    {h:"Setting the actual fine: Art. 83(2) factors"},
    {ul:["nature, gravity, **duration**, number of people affected","**intent or negligence** (Deutsche Wohnen **C-807/21**: a company can be fined directly, but only for an **intentional or negligent** infringement)","**categories of data** (health weighs more)","**mitigation** (warning victims, resetting passwords), **cooperation**, previous infringements","**how it came to light**: self-reported vs found through a complaint"]},
    {h:"Real cases"},
    {ul:["**Italy, March 2023**: temporary limitation on **ChatGPT**'s processing of Italian users' data (Art. 58(2)(f)); service resumed about a month later after transparency and age-check measures.","**Ireland, May 2023**: **Meta fined €1.2 billion** for transfers of Facebook users' data to the US, plus an order to **suspend the transfers** (Art. 58(2)(j)) — a record GDPR fine.","EU institutions: the **EDPS** can fine them up to **€50,000 per infringement** (Reg. 2018/1725, Art. 66); staff face disciplinary action (Art. 69)."]},
    {note:"Self-reporting within 72 hours, warning customers and resetting passwords → a **lower** fine is likely. Hiding a health-data breach until a complaint reveals it a year later → every factor points **higher**."}
  ],
  example:[
    "A retailer with €400 million worldwide turnover ignores access requests for a year (data subjects' rights → higher tier). Maximum: 4% of €400 m = €16 m, lower than €20 m, so the cap is **€20 million**. The actual fine follows the Art. 83(2) factors."
  ],
  exercises:[
    {q:"Which tier, and what maximum? A company with €1 billion turnover processes health data with no Art. 9 exception.",a:["Higher tier (special categories, Art. 9 → 83(5)). 4% of €1 bn = €40 m > €20 m → **€40 million**."]},
    {q:"Which tier? A firm fails to notify a breach within 72 hours.",a:["**Lower tier** (Art. 33, controller duties → 83(4)): up to €10 m or 2%."]},
    {q:"What did Deutsche Wohnen (C-807/21) decide?",a:["A legal person can be fined directly without identifying a specific natural person who committed the infringement, but only if the infringement was **intentional or negligent**."]},
    {q:"Name four corrective powers under Art. 58(2).",a:["Warnings; reprimands; orders to comply, erase or inform; temporary or definitive limitation/ban; suspension of data flows to third countries (any four)."]},
    {q:"List four factors from Art. 83(2) that affect the amount of a fine.",a:["Nature, gravity and duration; intent or negligence; categories of data; mitigation; cooperation; how the authority learned of it; previous infringements (any four)."]}
  ],
  real:"The biggest GDPR fines (Meta €1.2 bn, Amazon €746 m in Luxembourg, WhatsApp €225 m) were set by the percentage of group turnover — the reason large groups fear the 4%."
},

{ id:"X1", part:"Exam prep", title:"How to answer: the four-step scenario method and the article map",
  nutshell:"Answer every scenario in **four steps**: **Issue** (which question of data protection law?), **Rule** (the article, quoted or paraphrased, and any case), **Apply** (go through the facts element by element), **Conclusion** (complies or violates, and what the organisation should do). Precise article numbers and named cases are where marks are won.",
  explain:[
    {h:"The four steps on one example"},
    {table:{head:["Step","Example: a gym requires iris scans to enter"],rows:[["Issue","Is processing iris templates lawful?"],["Rule","Art. 9(1): biometric data for unique identification is a special category, prohibited unless Art. 9(2) applies; Art. 6 basis also needed; consent must be freely given (Art. 4(11), 7)."],["Apply","Iris template = biometric for unique identification. No law requires it; the only option is explicit consent, but members have no alternative, so consent is not free."],["Conclusion","Violates Art. 9. Fix: offer an access card as a real alternative; then explicit consent can be valid. Possible fine in the higher tier (Art. 83(5))."]]}},
    {h:"Article map"},
    {table:{head:["Topic","Articles"],rows:[["Definitions (personal data, processing, controller, consent)","Art. 4"],["Scope","Arts. 2–3"],["Principles","Art. 5"],["Lawful bases; compatibility","Art. 6(1); 6(4)"],["Consent conditions; children","Arts. 7–8"],["Special categories; criminal data","Arts. 9; 10"],["Rights","Arts. 12–22"],["Accountability, by design, processors, records, security, breaches, DPIA, DPO","Arts. 24, 25, 28, 30, 32, 33–34, 35, 37"],["Transfers","Arts. 44–49"],["Remedies; liability; fines","Arts. 77–80; 82; 58, 83–84"]]}},
    {h:"Cases to name"},
    "Google Spain C-131/12 (erasure/delisting) · Planet49 C-673/17 (pre-ticked boxes) · SCHUFA C-634/21 (automated decisions) · C-184/20 (inferred special data) · Meta C-252/21 (\"made public\") · C-21/23 (pharmacy orders = health) · C-439/19 (penalty points = criminal data) · Schrems II C-311/18 (transfers) · Österreichische Post C-300/21 (damage) · C-340/21 (fear) · C-741/21 (not punitive) · Deutsche Wohnen C-807/21 (fault) · ILVA C-383/23 (group turnover) · C-319/20 (associations) · C-132/21 (parallel remedies) · Land Hessen C-768/21 (authority must act).",
    {note:"These exercises are for practice only. Your Law assignments must be your own work: the course forbids AI tools for them, so this guide does not help with assignment tasks."}
  ],
  example:[
    "Time plan for a 90-minute paper: skim every question (3 min), do the classification items quickly (they reward speed), spend most time on the longest scenario with the four steps, and leave 5 minutes to add article numbers you skipped."
  ],
  exercises:[
    {q:"Use the four steps: an employer installs software that screenshots employees' screens every 5 minutes \"for productivity\".",a:["Issue: lawful basis, minimisation, fairness, transparency of employee monitoring. Rule: Arts. 5(1)(a), (c), 6(1)(f), 13; consent rarely free for employees. Apply: constant screenshots capture private messages and far more than needed; employees' expectations and the power imbalance weigh heavily; a less intrusive means (task tracking) exists. Conclusion: likely **violates** minimisation and fails the legitimate-interests balance; use targeted, transparent, proportionate measures, possibly after a DPIA."]},
    {q:"Use the four steps: a school publishes exam results with full names on its public website.",a:["Issue: lawful basis and minimisation for publishing pupils' results. Rule: Arts. 5(1)(c), 6(1)(e)/(f). Apply: publication to the whole internet is not necessary to inform pupils; candidate numbers or a private portal would do. Conclusion: **violates** minimisation (and likely lacks a basis); publish anonymously or individually."]}
  ],
  real:"Data protection officers write exactly this way in internal memos: issue, rule, application, recommendation."
}
);
