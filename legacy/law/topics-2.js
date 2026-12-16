/* Law and Data Protection: personal data (Ch. 2) and the principles and lawful bases (Ch. 3) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"G1", part:"Personal data", title:"Personal data: the Article 4(1) definition and identifiability",
  nutshell:"**Personal data** means **any information relating to an identified or identifiable natural person** (Art. 4(1)). Three components: **any kind of information** (facts, opinions, images, sound — any format), **relating to** (by its **content, purpose or result**), an **identified or identifiable natural person** (a living individual, singled out **directly** or **indirectly** by combining information). Test: can anyone, **by any reasonable means**, single the person out?",
  explain:[
    {h:"Identifiers listed in Art. 4(1) (non-exhaustive)"},
    {table:{head:["Identifier","Examples"],rows:[["Name","\"Nguyen Thi Lan\" on a class list"],["Identification number","national ID, social security number"],["Location data","home address, GPS coordinates"],["Online identifier","e-mail, screen name, IP address, device ID"],["Genetic","DNA sample"],["Biometric","fingerprint template, face-recognition template"],["Factors specific to physical, physiological, genetic, mental, economic, cultural or social identity","a unique combination: \"the only female surgeon in this small hospital\""]]}},
    {h:"Identified, identifiable, not identifiable"},
    {ul:["**Identified (direct)**: named or recognisable in the data itself (a payroll file with names; a clear face on CCTV).","**Identifiable (indirect)**: can be singled out by combining with other information available to the controller **or anyone else** (customer numbers when another team holds the key list; age + gender + postcode for a rare disease in a small commune).","**Not identifiable**: aggregate statistics with raw data destroyed; a visitor counter. **GDPR does not apply.**"]},
    {h:"\"Relates to\": three factors"},
    "**Content** (is it about the person or their activities?), **purpose** (is it used to evaluate, treat or influence the person?), **result** (does it affect their rights or interests?). A car's mileage log is about a car, but used to assess the driver's work, it relates to the driver.",
    {h:"Forms of storage"},
    "Written and spoken communications, images, CCTV footage and sound, paper files in a structured filing system, electronic records — the format does not matter.",
    {note:"Do not confuse **sensitive personal data** (Art. 9 special categories) with **sensitive business information** (trade secrets), which is protected by trade-secret, contract and competition law, not the GDPR."}
  ],
  example:[
    "A ride-hailing log lists phone numbers and pick-up addresses: phone number = online/contact identifier, address = location data → **identified/identifiable**, personal data. A museum counter recording visitors per hour → **not identifiable**, outside the GDPR."
  ],
  exercises:[
    {q:"Which type of identifier (name, ID number, location, online identifier, genetic, biometric)? (a) IP address logged by a website; (b) GPS from a delivery motorbike every minute; (c) DNA sample in a lab; (d) face template used to unlock a phone; (e) screen name \"MinhPham2003\".",a:["(a) online identifier; (b) location data; (c) genetic data; (d) biometric data; (e) online identifier."]},
    {q:"Identified (D), identifiable (I) or not identifiable (N)? (a) \"62% of 5,000 respondents were satisfied\", raw answers destroyed; (b) a customer table keyed by customer number, the name list kept by another team; (c) a clear face on shop CCTV.",a:["(a) **N**; (b) **I** (the controller can combine the data); (c) **D**."]},
    {q:"Is information about a deceased person or about a company personal data under the GDPR?",a:["**No** in both cases: the GDPR protects living natural persons. (Data about a one-person business or a company director can still be personal data of that individual.)"]},
    {q:"Explain the three factors that decide whether data \"relates to\" a person, with an example.",a:["Content (about the person), purpose (used to evaluate or influence them), result (affects their rights or interests). Example: a machine's error log used to rate the operator's performance relates to the operator by purpose and result."]}
  ],
  real:"Advertising IDs and cookies look anonymous but single out a device and its user, which is why they count as personal data and need consent banners."
},

{ id:"G2", part:"Personal data", title:"Anonymisation, pseudonymisation, authentication, and what is outside the GDPR",
  nutshell:"**Anonymised** data (truly and **irreversibly**: no one can re-identify by reasonable means) is **not personal data** → the GDPR no longer applies. **Pseudonymised** data (identity replaced by a code, **reversible with a key**) is **still personal data** → the GDPR applies fully. **Authentication** proves a person has an identity or authorisation: something you **are** (biometrics), **know** (PIN, password), **have** (chip card, key), and **electronic signatures**.",
  explain:[
    {table:{head:["","Pseudonymised","Anonymised"],rows:[["Example","John → q0fdGL (key kept)","John → xxxxx (no way back)"],["Reversible?","yes, with the key","no"],["Personal data?","**yes**","**no**"],["GDPR applies?","fully","no"]]}},
    "Anonymisation techniques: suppression and masking field by field, generalisation (age 34 → 30–39), aggregation, removing identifiers from free text. The decisive question is **not** \"have the names been removed?\" but \"**can any person, by any reasonable means, single this individual out again?**\"",
    "Data must be erased or anonymised once it no longer serves its purpose, if the controller wants to keep it (storage limitation).",
    {h:"Still personal data / outside the GDPR"},
    {table:{head:["Still personal data (GDPR applies)","Outside the GDPR"],rows:[["pseudonymised data (re-identification possible)","truly, irreversibly anonymised data"],["encrypted data where the controller or a third party holds the key","information about a deceased person"],["","information about companies or public authorities as such"]]}},
    {note:"Encryption and pseudonymisation are **security measures**, not exits from the GDPR. Saying \"we encrypted it, so the GDPR does not apply\" is a classic wrong answer."}
  ],
  example:[
    "A hospital replaces patient names with codes before sending data to a research team; the hospital keeps the code list. For the hospital, and in principle for the researchers too, this is **pseudonymised, still personal data**: the GDPR applies, though the pseudonymisation lowers the risk."
  ],
  exercises:[
    {q:"Anonymised or pseudonymised? (a) names replaced by random IDs, key in a locked file; (b) survey results published only as percentages, raw answers deleted; (c) e-mail addresses hashed but the company can recompute the hash.",a:["(a) **pseudonymised**; (b) **anonymised**; (c) **pseudonymised** (re-identification possible), still personal data."]},
    {q:"Name the four ways authentication can be achieved, with an example each.",a:["Something you are (fingerprint at border control); something you know (PIN, password); something you have (chip card, safe key); electronic signatures."]},
    {q:"A start-up says: \"Our data is encrypted, so the GDPR doesn't apply.\" Correct it.",a:["Encrypted data remains personal data while the controller (or a third party) holds the key. Encryption is a security measure (Art. 32) that reduces risk; the GDPR still applies."]}
  ],
  real:"Netflix released \"anonymised\" viewing data in 2006; researchers re-identified users by matching it with public movie reviews — proof that removing names is not anonymisation."
},

{ id:"R1", part:"Principles and lawful bases", title:"The seven principles of Article 5, and principle 1: lawfulness, fairness, transparency",
  nutshell:"**Article 5** sets seven principles: (a) **lawfulness, fairness and transparency**; (b) **purpose limitation**; (c) **data minimisation**; (d) **accuracy**; (e) **storage limitation**; (f) **integrity and confidentiality**; and Art. 5(2) **accountability**. Principle 1 has three elements: **lawful** (a lawful basis in Art. 6, and no breach of other law), **fair** (no unjustified detriment, no deception), **transparent** (people are told, clearly, what happens to their data).",
  explain:[
    {table:{head:["#","Principle","Article","In one line"],rows:[["1","Lawfulness, fairness, transparency","5(1)(a)","a lawful basis, no unjustified detriment, openness"],["2","Purpose limitation","5(1)(b)","specified, explicit, legitimate purposes only"],["3","Data minimisation","5(1)(c)","adequate, relevant, limited to what is necessary"],["4","Accuracy","5(1)(d)","accurate and, where necessary, up to date"],["5","Storage limitation","5(1)(e)","identifiable form no longer than necessary"],["6","Integrity and confidentiality","5(1)(f)","appropriate technical and organisational security"],["7","Accountability","5(2)","responsible for, and able to demonstrate, compliance"]]}},
    {h:"Fairness: three tests from the slides"},
    {ul:["Does the processing **violate reasonable expectations** of the person?","Does it have **unjustified adverse effects** on them?","Are the **risks hidden** or clearly communicated?"]},
    {h:"Transparency"},
    "Information must be **concise, transparent, intelligible, easily accessible, in clear and plain language** (Art. 12), especially for children. Real case: **WhatsApp fined €225 million (Ireland, 2021)** for transparency failings.",
    {note:"Lawful is not enough. Processing with a valid legal basis can still be **unfair** (hidden profiling) or **non-transparent** (a vague privacy notice)."}
  ],
  example:[
    "A free flashlight app collects contacts and location \"to improve the app\" and sells them to advertisers, mentioned only on page 30 of its terms. Lawful? No valid basis (consent buried in terms is not informed or specific). Fair? No: unexpected and harmful. Transparent? No: hidden. **Three failures at once.**"
  ],
  exercises:[
    {q:"List the seven principles with their article references.",a:["Lawfulness, fairness, transparency 5(1)(a); purpose limitation 5(1)(b); data minimisation 5(1)(c); accuracy 5(1)(d); storage limitation 5(1)(e); integrity and confidentiality 5(1)(f); accountability 5(2)."]},
    {q:"A supermarket uses loyalty-card purchases to infer pregnancy and sends baby-product ads to a teenager. Which element of principle 1 is most at stake, and why?",a:["**Fairness**: it violates reasonable expectations and can have unjustified adverse effects (revealing a pregnancy). Transparency is also weak if customers were not told about such profiling."]},
    {q:"Which principle: \"a company must be able to show records proving it complies\"?",a:["**Accountability**, Art. 5(2)."]}
  ],
  real:"Regulators often fine for transparency rather than security: unclear privacy notices are easy to prove and affect every user."
},

{ id:"R2", part:"Principles and lawful bases", title:"Purpose limitation and compatible further processing",
  nutshell:"Personal data must be **collected for specified, explicit and legitimate purposes** and **not further processed in a manner incompatible** with them (Art. 5(1)(b)). New purposes are allowed if **compatible** (Art. 6(4) test), if based on **fresh consent** or **a legal provision**. Further processing for **archiving in the public interest, scientific or historical research or statistics** is **deemed compatible** (with Art. 89(1) safeguards).",
  explain:[
    {h:"The compatibility test (Art. 6(4))"},
    {ol:["The **link** between the original and the new purpose.","The **context** of collection, especially the relationship between controller and data subject (what they would reasonably expect).","The **nature of the data** (special categories or criminal data weigh heavily).","The possible **consequences** for the data subjects.","**Safeguards** such as encryption or pseudonymisation."]},
    {table:{head:["Scenario","Verdict"],rows:[["Hotel uses booking e-mails for a loyalty newsletter with a separate opt-in and easy unsubscribe","compliant (separate consent)"],["Running app shares GPS and heart rate with advertisers without telling users","**non-compliant**"],["Insurer uses medical records from underwriting to advertise supplements","**non-compliant** (health data, unexpected purpose)"],["Pharmacy joins clinical research with separate consent and anonymised data","compliant"],["Telecom sells movement data from network signals to real-estate firms, no notice","**non-compliant**"]]}},
    {note:"Specified and explicit means **stated precisely before collection**. \"To improve our services\" or \"for business purposes\" is too vague."}
  ],
  example:[
    "A bank collects transactions to run accounts and fight money laundering. Later it wants to design personalised credit products. It sends a clear notice, asks for **explicit consent**, and lets customers refuse without losing their account → **compliant** (new purpose on a fresh basis)."
  ],
  exercises:[
    {q:"State the purpose limitation principle in your own words, with its article.",a:["Art. 5(1)(b): collect data only for specified, explicit and legitimate purposes, and do not use it later in ways incompatible with those purposes."]},
    {q:"List the five Art. 6(4) factors for compatibility.",a:["Link between purposes; context and relationship; nature of the data; possible consequences; existence of safeguards (encryption, pseudonymisation)."]},
    {q:"Compliant or not: an online supermarket uses shopping history (collected to process orders and recommend products) in an AI tool that studies aggregate consumption trends, using pseudonymised data, and tells customers in its notice.",a:["Likely **compliant**: closely linked purpose, within reasonable expectations, aggregate statistical use, pseudonymisation as a safeguard, transparent notice."]},
    {q:"Which further purposes are \"deemed compatible\"?",a:["Archiving in the public interest, scientific or historical research, and statistical purposes — with Art. 89(1) safeguards."]}
  ],
  real:"\"Function creep\" — data collected for one feature quietly reused for advertising — is the most common pattern behind purpose-limitation fines."
},

{ id:"R3", part:"Principles and lawful bases", title:"Data minimisation, accuracy and storage limitation",
  nutshell:"**Data minimisation** (5(1)(c)): data must be **adequate, relevant and limited to what is necessary** — neither too much nor too little. **Accuracy** (5(1)(d)): accurate and, where necessary, **kept up to date**; every reasonable step to **erase or rectify** inaccurate data without delay. **Storage limitation** (5(1)(e)): kept **in identifiable form no longer than necessary**; **retention is a decision, not a default**.",
  explain:[
    {h:"Minimisation: too much and too little"},
    {ul:["**Too much**: a pizza delivery app asking for date of birth and ID number; a job application form asking about religion.","**Too little**: a bank that keeps too little information to verify identity, causing wrong decisions — inadequate data can also breach the principle."]},
    {h:"Accuracy"},
    "The duty to keep data current applies **where necessary** for the purpose: a historical record (\"address in 2020\") is accurate as a record of the past. Opinions recorded as opinions are accurate if it is clear they are opinions. Mistakes must be corrected promptly once known.",
    {h:"Storage limitation"},
    {ol:["Decide retention periods per category of data and purpose.","Document them (a retention schedule).","Review regularly; erase or anonymise when the period ends.","Longer storage only for archiving, research or statistics, with safeguards (Art. 89(1))."]},
    {note:"\"We might need it one day\" is not a purpose. Keeping CVs of rejected candidates for years \"just in case\" breaches storage limitation unless they agreed to a talent pool."}
  ],
  example:[
    "A gym stores members' full medical histories to let them use treadmills. Too much (minimisation), and health data needs an Art. 9 exception. A short health-and-safety questionnaire (\"any condition we should know about for training?\") kept only while the membership lasts would be adequate and time-limited."
  ],
  exercises:[
    {q:"A shop asks for a customer's national ID number to issue a loyalty card. Which principle? What should it do?",a:["**Data minimisation**: the ID number is not necessary for a loyalty card. Ask only for a name and contact detail (or none at all for an anonymous card)."]},
    {q:"A bank sends a loan refusal based on an old, wrong salary figure the customer had corrected a year earlier. Which principle failed?",a:["**Accuracy**: inaccurate data was not rectified, and it harmed the person."]},
    {q:"Name three steps of a good storage-limitation practice.",a:["Set retention periods per purpose; document a retention schedule; review and erase or anonymise when periods end (longer only for archiving/research/statistics with safeguards)."]}
  ],
  real:"Many breach fines are bigger because the leaked database contained data that should have been deleted years earlier: storage limitation turns a small breach into a large one."
},

{ id:"R4", part:"Principles and lawful bases", title:"Integrity and confidentiality (security) and accountability",
  nutshell:"**Integrity and confidentiality** (5(1)(f), detailed in **Art. 32**): appropriate **technical and organisational measures** against unauthorised or unlawful processing, accidental loss, destruction or damage. **Accountability** (5(2), **Art. 24**): the **controller** is responsible for compliance **and must be able to demonstrate it** — two obligations in one sentence.",
  explain:[
    {table:{head:["Technical measures","Organisational measures"],rows:[["encryption, pseudonymisation","access policies, need-to-know roles"],["access control, multi-factor authentication","staff training, confidentiality clauses"],["backups and the ability to restore availability","incident response plan"],["regular testing and evaluation (Art. 32(1)(d))","contracts with processors (Art. 28)"]]}},
    "Art. 32 aims at **confidentiality, integrity, availability and resilience** of systems, chosen according to the risk, the state of the art and the costs.",
    {h:"What accountability requires"},
    {ul:["**Records of processing activities** (Art. 30).","**Data protection by design and by default** (Art. 25).","**Data protection impact assessment (DPIA)** for high-risk processing (Art. 35).","**Data protection officer (DPO)** where required (Art. 37).","**Breach notification** to the authority **within 72 hours** (Art. 33) and to data subjects when the risk is high (Art. 34).","Policies, training, audits, processor contracts."]},
    {note:"Accountability falls on the **controller** (who decides purposes and means). A **processor** acts on the controller's instructions but has its own security and breach-notice duties (Arts. 28–33)."}
  ],
  example:[
    "An online shop stores card numbers unencrypted; hackers steal them. Breach of integrity and confidentiality (no encryption, Art. 32). If the shop cannot show any risk assessment or security policy, accountability fails too: it cannot **demonstrate** compliance."
  ],
  exercises:[
    {q:"Give three technical and three organisational security measures.",a:["Technical: encryption, MFA/access control, backups. Organisational: staff training, access policies, incident response plan (any equivalents)."]},
    {q:"What are the \"two obligations in one sentence\" of Art. 5(2)?",a:["The controller must **be responsible for** compliance with the principles **and be able to demonstrate** that compliance."]},
    {q:"Within what time must a personal data breach be notified to the supervisory authority?",a:["**Without undue delay and, where feasible, within 72 hours** of becoming aware of it (Art. 33), unless it is unlikely to result in a risk."]}
  ],
  real:"\"Privacy by design\" in software means defaults such as private-by-default profiles, minimal logging and encryption at rest — built in, not bolted on."
},

{ id:"R5", part:"Principles and lawful bases", title:"The six lawful bases (Art. 6) and valid consent",
  nutshell:"Processing is lawful only if **at least one** basis in **Art. 6(1)** applies: **(a) consent**, **(b) contract**, **(c) legal obligation**, **(d) vital interests**, **(e) public task**, **(f) legitimate interests** (balanced against the person's rights; **not** available to public authorities for their tasks). Valid **consent** must be **freely given, specific, informed and unambiguous** (Art. 4(11)), shown by a **clear affirmative act**, and **as easy to withdraw as to give** (Art. 7(3)).",
  explain:[
    {table:{head:["Basis","When it fits","Example"],rows:[["(a) Consent","a real choice","newsletter opt-in box"],["(b) Contract","necessary to perform a contract with the person, or pre-contract steps they asked for","delivery address for an online order"],["(c) Legal obligation","a law requires it","keeping invoices for tax law"],["(d) Vital interests","to protect someone's life, when no other basis fits","an unconscious patient in an emergency"],["(e) Public task","official authority or task in the public interest, laid down by law","a university issuing degrees"],["(f) Legitimate interests","necessary for a legitimate interest, not overridden by the person's rights","fraud prevention; CCTV in a shop (proportionate)"]]}},
    {h:"Consent checklist"},
    {ul:["**Freely given**: no imbalance of power (employer–employee rarely works), no \"consent or no service\" for unrelated data.","**Specific**: separate consent for separate purposes (granularity).","**Informed**: who, what, why, the right to withdraw.","**Unambiguous**: an affirmative act; **no pre-ticked boxes, no silence, no inactivity** (Planet49, C-673/17).","**Demonstrable**: the controller proves it (Art. 7(1)).","**Children** online: parental consent below 16 (member states may lower to 13) (Art. 8)."]},
    {h:"Legitimate interests: three-part test"},
    {ol:["Purpose test: is there a legitimate interest?","Necessity test: is the processing necessary for it?","Balancing test: do the person's interests and rights override it (reasonable expectations, impact)?"]},
    {note:"Do not reach for consent by reflex. If the processing is **necessary for the contract** or **required by law**, use that basis; asking for consent you would ignore if refused is unfair."}
  ],
  example:[
    "An employer asks staff to \"consent\" to share health data with a wellness app; those who refuse lose their bonus. Consent is **not freely given** (power imbalance plus a penalty), so it is invalid — and health data also needs an Art. 9 exception."
  ],
  exercises:[
    {q:"Which lawful basis? (a) a payroll provider processes salaries because tax law requires reporting; (b) an online shop uses the delivery address to ship an order; (c) a hospital treats an unconscious accident victim; (d) a bank uses transaction patterns to detect fraud.",a:["(a) **legal obligation**; (b) **contract**; (c) **vital interests**; (d) **legitimate interests** (fraud prevention; often also a legal obligation)."]},
    {q:"Is consent valid when a website shows a pre-ticked box \"I agree to marketing e-mails\"?",a:["**No**: a pre-ticked box is not an unambiguous affirmative act (Planet49)."]},
    {q:"Why can a public authority not rely on legitimate interests for its official tasks?",a:["Art. 6(1) final sentence: basis (f) does not apply to processing by public authorities in performing their tasks. They need a legal basis in law (public task or legal obligation) — the rule-of-law principle."]},
    {q:"List the four conditions for valid consent and one extra rule about withdrawal.",a:["Freely given, specific, informed, unambiguous (affirmative act). Withdrawal must be possible at any time and as easy as giving consent (Art. 7(3))."]}
  ],
  real:"Cookie banners must offer \"Reject all\" as easily as \"Accept all\"; regulators have fined sites where rejecting took more clicks."
}
);
