"""The lecturer's class sheets, word for word (chapters 1, 2, in-class exercise 2, purpose limitation, Art. 9). Answers and reasons are ours unless a key was given."""
from dsl import *
def rows(t): return [[c.strip() for c in l.split('|')] for l in t.strip().split('\n')]
def table(src, lesson, q, codes, items, n=4, b=0, law=None, note=''):
    """A table of the sheet: item | right code | reason. codes: {code: text shown}. n rows per question."""
    at(lesson); R = rows(items); names = list(codes.values()); cut = [R[i:i + n] for i in range(0, len(R), n)]
    if len(cut) > 1 and len(cut[-1]) < 3: cut[-2] += cut.pop()
    for k, c in enumerate(cut):
        lab = lambda r: names[list(codes).index(r[1])]
        add('tab', q + (f'\n\n(Part {k + 1} of {len(cut)})' if len(cut) > 1 else ''), '\n'.join(f'- {r[0]} **{lab(r)}**' for r in c), ['\n'.join(f'- **{lab(r)}:** {r[2]}' for r in c)] + ([note] if note else []), [{'x': r[0], 's': {'t': 'pick', 'o': names, 'v': list(codes).index(r[1])}} for r in c], s=src, law=law, t=22 * len(c), b=b)
def single(src, lesson, q, opts, items, law=None, col=0, **k):
    """One question per row: text | right option (its first letters or number) | reason | law"""
    at(lesson)
    for r in rows(items):
        v = next(i for i, o in enumerate(opts) if o.lower().startswith(r[1].lower())); add('one', f'{q}\n\n{r[0]}', f'**{opts[v]}**', r[2], [{'s': {'t': 'pick', 'o': opts, 'v': v, **({'col': 1} if col else {})}}], s=src, law=(r[3] if len(r) > 3 else law), **{'t': 35, **k})
def abcd(src, lesson, items, **k):
    """question | A | B | C | D | right letter | reason. The order stays as on the sheet."""
    at(lesson)
    for r in rows(items): o = [x for x in r[1:5] if x]; v = 'ABCD'.index(r[5]); add('mcq', r[0], f'**{o[v]}**', r[6], [{'s': {'t': 'pick', 'o': o, 'v': v, 'col': 1}}], s=src, **{'t': 30, **k})
def ch1():
    S = 'Chapter 1 class exercise'
    abcd(S + ', Activity 1', 'W1', '''
What makes a rule a "law" rather than just a habit or custom?|It is written down on paper|It is issued by the State and enforced by State power|Most people in society agree with it|It is very old and traditional|B|The state issues it and stands behind it. Paper, agreement and age are not enough.
A traffic fine for riding without a helmet is enforced by which power?|Family disapproval|Social embarrassment|The State (police/government)|A sports referee|C|Coercion by the state is the guarantee of law.
Which of these is a MORAL or CUSTOM rule, NOT a law?|Paying income tax every year|Greeting elders before eating dinner|Registering a company before trading|Not stealing customer data|B|Nobody is fined for it. Tradition and social pressure stand behind it.''', b=1)
    abcd(S + ', Activity 1', 'W3', '''
"Government agencies may do only what the law permits; citizens may do anything the law does not prohibit." This idea is called:|The free market|The rule of law|Company policy|Natural selection|B|It is the core asymmetry of the rule of law.
Which document stands ABOVE all other laws in Vietnam?|A company's internal policy|The Personal Data Protection Law 2025|The Constitution 2013|A university's dormitory rules|C|Constitutional supremacy: every other document must agree with it.''', b=1)
    table(S + ', Activity 2', 'W1', 'Law or not law? For each situation, say whether it is a **law** or **not a law** (custom, morality, private rule).', {'L': 'LAW', 'N': 'NOT LAW'}, '''
A software company is fined for leaking customer data.|L|A fine comes from the state.
You feel guilty for not replying to a friend's message.|N|Morality: your conscience.
A driver is stopped by police for speeding.|L|Police enforce a traffic law.
Employees cannot use Facebook during working hours (company rule).|N|A private rule. The company enforces it.
A person must not access someone else's account without permission.|L|The state prohibits and punishes this.
Students should stand up to greet the teacher.|N|A custom. Society expects it.''', n=6, b=1)
    add('tab', 'Who enforces it?', '- Leaking customer data, fined by law: **the State**\n- Company “no Facebook at work” rule: **the company**\n- Greeting the teacher (a custom): **society**', 'Law has the state behind it, a private rule the organisation, a custom the people around you.', [{'x': x, 's': {'t': 'pick', 'o': ['the State', 'the company', 'society'], 'v': v}} for x, v in [('Leaking customer data → fined by law', 0), ('Company "no Facebook at work" rule', 1), ('Greeting the teacher (a custom)', 2)]], s=S + ', Activity 2', b=1, t=40)
    abcd(S + ', Activity 3', 'W1', '''
Who is the ONLY body that can make or officially recognise binding law?|Any large company|The State|A university|A religious group|B|The issuing entity is the state.
Which is a key feature of law but NOT of custom or morality?|It is written and enforced by State power|People feel it is right|It is passed down by families|It changes every year|A|Form and guarantee: written, and backed by the state.
Which statement about morality vs law is correct?|Morality is always written in official documents|Breaking a moral rule always leads to a State fine|Law is backed by State coercion; morality relies on conscience|Law and morality are exactly the same thing|C|The difference in enforcement is the one asked most.
According to Marxist–Leninist theory, law appeared mainly because of:|Advances in technology|Private property and class differences|Religious teaching|Popular vote|B|Economic cause: private property. Socio-political cause: classes.
The idea that "law comes from the consent of the governed" belongs to which doctrine?|Theocracy|Social contract (Rousseau, Locke)|Data protection|Competition law|B|People agree to give up some freedom in exchange for order.
In the technology sector, AI ethical principles (transparency, accountability) are now being turned into:|Company slogans|Binding law such as the EU AI Act 2024|Family customs|Optional advice only|B|An example of ethics that became law.''')
    abcd(S + ', Activity 3', 'W2', '''
"Universality" of law means the law:|Applies only to citizens who agree|Applies to everyone, repeatedly, across the whole territory|Is the same in every country|Only applies to companies|B|Everyone, again and again, in the whole territory.
Which role of law is shown when a court peacefully settles a business conflict?|Education|Dispute resolution|Protection of property|State organisation|B|Courts settle disputes.
Why does "strict formal determinism" (precise wording) matter for law?|It makes law longer|It creates transparency and predictability|It makes law secret|It removes the need for courts|B|Exact wording lets people plan.''', b=1)
    abcd(S + ', Activity 3', 'W3', '''
In a rule-of-law state, government agencies may:|Do anything they want|Do only what the law permits|Ignore the Constitution|Make citizens do anything|B|The agency needs a permission in law.''', b=1)
    at('B1'); add('multi', 'You are the manager of a small IT startup. Read each situation and tick every box that is a real LEGAL RISK for your company.', 'Risks: 1, 3, 5, 6, 8.', ['- Phone numbers without permission: personal data\n- Copied code and images: intellectual property\n- Ransomware because of weak security: cybersecurity\n- Ignoring the GDPR: compliance\n- A new purpose nobody was told about: purpose limitation', 'Backups, clear contracts and easy deletion **lower** the risk.'], [{'s': {'t': 'many', 'o': ["Your app collects users' phone numbers without asking their permission.", 'You back up all files and update passwords every month.', 'Your team copies code and images from another website without a licence.', 'You sign a clear contract before sharing data with a partner.', 'A hacker installs ransomware because your security is weak.', "You store EU users' data but ignore the GDPR completely.", 'You give users an easy way to delete their account and data.', "You use a customer's personal data for a new purpose you never told them about."], 'v': [0, 2, 4, 5, 7]}}], s=S + ', Activity 4', t=80)
    A = {'IP': 'Intellectual Property', 'DP': 'Data Protection', 'EC': 'E-commerce', 'CO': 'Competition', 'CY': 'Cybersecurity', 'CP': 'Consumer Protection', 'LB': 'Labour & AI'}
    table(S + ', Activity 5', 'B2', 'Each situation fits **one** of the seven core legal areas for technology firms. Which one?', A, '''
Your startup copies another company's logo and source code without a licence.|IP|A logo and code are protected works and marks.
You collect users' names and phone numbers and must ask for their consent.|DP|Names, numbers, consent: personal data.
You must confirm an online order and issue an e-invoice to a customer.|EC|Orders and e-invoices are electronic transactions.
Two big platforms secretly agree to fix the same high price using algorithms.|CO|Price fixing between rivals.
The law requires you to store certain user data on servers inside Vietnam.|CY|Data localisation, Cybersecurity Law.
A customer is misled by a fake discount shown on your shopping app.|CP|The customer is misled as a consumer.
A gig delivery driver is unsure whether he is an employee or a contractor.|LB|Status of a worker.
A hacker breaks in because your servers had no security updates.|CY|Security of systems.
You want to patent a new algorithm your team invented.|IP|A patent is an IP right.
A dominant app store blocks small developers from reaching users (a 'gatekeeper').|CO|Abuse of a dominant position.''', n=5, b=1)
    table(S + ', Activity 6', 'B1', 'You advise a tech company. Which **one** type of legal risk does each case show most?', {'C': 'Compliance', 'K': 'Contractual', 'I': 'Intellectual Property', 'R': 'Reputation', 'S': 'Strategic'}, '''
A firm is fined up to 5% of revenue for breaking the Personal Data Protection Law 2025.|C|A rule is broken, a fine follows.
Two companies disagree over who owns the customer data they shared.|K|The agreement was unclear.
A news publisher sues an AI company for training on its articles (NYT v. OpenAI).|I|Protected works.
After a data scandal, a company loses over USD 100 billion in market value.|R|Trust is lost.
A new law like the GDPR forces a company to redesign its whole business model.|S|The model itself must change.
A vendor breaks a signed service contract and refuses to deliver on time.|K|A broken contract.
A startup uses photos from the internet without permission in its app.|I|Copyright in the photos.
A company ignores GDPR rules for its EU users and faces investigation.|C|An authority checks a broken rule.
Customers leave after negative news about how the app handles their data.|R|Trust again.
The EU's Digital Markets Act changes how large platforms must operate.|S|A new law changes the business.''', n=5, b=1)
    at('P1'); match('Match each term with the correct description.', [('Personal data', 'Information that can identify a person (name, phone number, email…)'), ('Data protection', 'Keeping personal information safe from misuse, loss or theft'), ('Right to privacy', 'The right to be left alone and to control who sees your information'), ('Consent', "The user's clear agreement before their data is collected or used"), ('GDPR', 'The EU law that protects personal data across Europe'), ('Data breach', 'An event where personal data is leaked, lost or accessed by mistake'), ('Right to be forgotten', 'The right to ask a company to delete your personal data'), ('Anonymisation', 'Removing identifying details so data can no longer point to a person')], s=S + ', Activity 7', t=120, law='pr 4(1) 4(11)')
    table(S + ', last activity', 'P1', 'Why does data protection matter? Choose the **one** reason each scenario shows best.', {'P': 'Privacy', 'T': 'Trust', 'M': 'Money risk', 'R': 'Reputation', 'C': 'Cyber threat', 'L': 'Legal rule'}, '''
A company database is leaked, exposing customers' addresses and card numbers.|P|People's private details are exposed.
Customers happily share data because they know it is handled safely.|T|They trust the company.
A firm is hit by ransomware because its security was too weak.|C|An attack through weak security.
A company ignores the GDPR and receives a very large fine.|L|A legal duty was broken.
After a privacy scandal, customers stop using the company's app.|R|The name of the company is damaged.
Hackers steal financial data, causing direct money losses.|M|Money is lost directly.''', n=6, b=1)
    S = 'Chapter 1 exercise pack, Part III'
    table(S + ', A', 'P1', 'Which dimension of the right to privacy is each situation **most** about?\n\n- **Access control**: who can access your data, activities and private spaces\n- **Freedom from surveillance**: no unwanted observation or intrusion\n- **Data governance**: how your data is collected, stored and used\n- **Personal boundaries**: secure personal spaces\n- **Autonomy**: personal choices without interference\n- **Digital privacy**: online activities and communications kept from others', {'AC': 'Access control', 'FS': 'Surveillance', 'DG': 'Data governance', 'PB': 'Boundaries', 'AU': 'Autonomy', 'DI': 'Digital privacy'}, '''
A shopping mall uses facial-recognition cameras to follow individual shoppers as they move from store to store.|FS|Unwanted observation.
Linh sets her Instagram account so that only followers she has approved can see her posts.|AC|She decides who gets access.
A landlord uses a spare key to enter a tenant's room while the tenant is away, without giving notice.|PB|A private room is a personal space.
Thu opens her Google account settings, deletes her search history and switches off personalised ads.|DG|She controls how her data is stored and used.
Hackers intercept messages sent through a chat app and read users' private conversations.|DI|Unauthorised access to communications.
A company tells employees they must obtain their manager's approval before getting married.|AU|Interference with a personal choice.
A customer allows a shop to use her phone number for delivery updates, but not for advertising.|DG|She limits the use.
An employee decides which colleagues may open the Google Drive folder she created.|AC|She decides who may open it.''')
    table(S + ', B1', 'P1', 'Value, rules or tools?', {'PR': 'Privacy (value)', 'DP': 'Data protection (rules)', 'DS': 'Data security (tools)'}, '''
Using two-factor authentication for all staff e-mail accounts.|DS|A technical measure.
"The right to be let alone."|PR|The classic words for privacy.
A law requiring a company to have a valid reason before it collects personal data.|DP|A legal rule.
Not wanting your neighbours to know about your family's health problems.|PR|What a person wants to keep private.
Backing up company files every day so they can be restored after a ransomware attack.|DS|A technical measure.
Article 8 of the EU Charter of Fundamental Rights: everyone has the right to the protection of personal data concerning him or her.|DP|A legal rule with its own right.
Protection against undue government intrusion into fundamental personal decisions.|PR|Personal life, free from the state.
Installing a firewall and encrypting the hard drives of company laptops.|DS|Technical measures.
A rule giving customers the right to obtain a copy of the data a company holds about them.|DP|A right given by a rule: access.''', n=5, b=1)
    table(S + ', B2', 'P1', 'Personal data as part of privacy rights. Which power is each person using?', {'CO': 'Control collection', 'RP': 'Restrict processing', 'KA': 'Know and access', 'CT': 'Control transfer', 'AN': 'Anonymisation', 'CH': 'Challenge handling'}, '''
Before installing a fitness app, Hung refuses to let it read his contact list.|CO|He decides what is gathered.
Duc e-mails an online shop asking for a copy of all the personal data it holds about him.|KA|He wants to know what exists.
A research team receives survey results only after all names, student IDs and phone numbers have been removed.|AN|Identifying elements are removed.
Chi lets her bank use her address to send monthly statements, but tells the bank it may not use her address for loan advertising.|RP|She limits how the data is used.
Lan objects when her insurance company plans to send her medical file to a partner company abroad.|CT|She controls where it goes.
Minh files a complaint with the data protection authority because a shop kept using his data after he had objected.|CH|He challenges improper handling.
Thu clicks "Reject all" when a website asks for her consent to place tracking cookies.|CO|She stops the collection.
After cancelling her gym membership, Mai asks the gym to remove her profile from its system.|KA|The sheet puts “having it removed” here.''')
    at('P1'); add('tab', '**SafeBox Storage** (a fictional company) protects its customer database with strong encryption, firewalls and 24/7 monitoring. However, when customers rent a storage unit, SafeBox also copies their ID cards, records their home addresses and the phone numbers of their family members, and keeps everything forever — without ever telling customers why.\n\nExplain your answers in 2–3 sentences, using the difference between data security and data protection.', '(a) **Yes.** (b) **No.**', ['**Security (tools):** encryption, firewalls and monitoring are good.', '**Protection (rules):** too much data is collected, it is kept forever, and nobody is told why. So minimisation, storage limitation and transparency are missing.'], [{'x': "(a) Is SafeBox's data security good?", 's': {'t': 'pick', 'o': ['Yes', 'No'], 'v': 0}}, {'x': '(b) Is SafeBox respecting privacy and data protection?', 's': {'t': 'pick', 'o': ['Yes', 'No'], 'v': 1}}], w=['Security: encryption, firewalls and monitoring are **tools**, and they are good.', 'Data protection asks about **rules**: purpose, amount, time, information.', 'SafeBox collects too much, keeps it forever and tells nobody why.'], s=S + ', B3', t=120, law='pr 5(1)(a) 5(1)(c) 5(1)(e)')
    DO = {'S': 'Should do', 'M': 'Must not do'}
    table(S + ', C', 'P1', 'SenVang is a fictional Vietnamese company that also sells to customers in the EU. Should it do this, or must it not?', DO, '''
Tell customers, before they create an account, what data will be collected and why.|S|Transparency, Art. 13.
Decide that the GDPR does not apply because SenVang has no office in the EU.|M|It sells to people in the EU: Art. 3(2).
Keep customers' passwords in plain text in a spreadsheet shared by all staff.|M|No security, Art. 32.
Sell the list of German customers' e-mail addresses to an advertising agency without telling the customers.|M|New purpose, no consent, no information.
Train staff to recognise phishing e-mails and report them immediately.|S|An organisational security measure.
Give customers a simple way to see the data SenVang holds about them and to ask for it to be deleted.|S|Arts. 15 and 17.
Track customers' location through the SenVang app even when the app is closed, "to plan future deliveries".|M|Not necessary and hidden.
Encrypt customers' payment data and allow access only to the staff who need it.|S|Art. 32.
Remove names, addresses and phone numbers from sales data before sharing it with a university for a market study.|S|Less data, less risk.
Keep a ransomware attack that exposed customer data secret from customers and the authorities, to protect the brand.|M|Arts. 33 and 34.
Appoint a staff member to follow changes in the GDPR and in Vietnam's Personal Data Protection Law 2025.|S|Both laws can apply.
Ignore a French customer's complaint that her data was misused, because "complaints are bad for our image".|M|Requests must be answered, Art. 12.''', law='3 5(1)(a) 32')
    match('Match each term with its definition. (One definition of the sheet, “technical tools such as firewalls”, is not used.)', [('Privacy', "A person's ability to control access to their personal life and the information about them"), ('Secrecy', 'Deliberately hiding information from others, whatever the information is about'), ('Confidentiality', 'A duty not to disclose information that someone has entrusted to you'), ('Anonymity', 'Acting or communicating without your identity being known'), ('Trade secret', 'Business information that is valuable because competitors do not know it'), ('Public information', 'Information that is lawfully made available to everyone')], s=S + ', D', t=100)
    table(S + ', E', 'P1', 'Privacy matter or not? A “privacy matter” involves a person\'s private life or information about an identifiable individual.', {'P': 'Privacy matter', 'N': 'Not a privacy matter'}, '''
A university posts all students' exam scores, with their full names, on a public Facebook page.|P|Identifiable students.
A food company keeps the recipe of its best-selling sauce secret from competitors.|N|A trade secret.
A government statistics office publishes the national inflation rate for the year.|N|A statistic without people.
A neighbour flies a drone over your backyard and films your family.|P|Private life at home.
The HR department tells co-workers why an employee took medical leave.|P|Health data.
A minister gives a speech in the National Assembly that is broadcast live on television.|N|A public duty.
A food-delivery app stores your home address and the times you usually order.|P|It shows your habits.
Vinamilk publishes its annual report showing the company's revenue and profit.|N|Company data.
A survey report states that "40% of respondents drink coffee every day", with no way to identify anyone.|N|Anonymous.
A shop assistant reads your bank balance aloud when your card payment fails.|P|Private information about you.
A factory records the temperature of its machines every minute.|N|Machines, not people.
A journalist publishes the home address of a well-known CEO and the name of her children's school.|P|Well-known people have a private life too.''', n=6, b=0)
    abcd(S + ', F', 'P1', '''
Which statement best describes privacy?|Keeping all information hidden from everyone|A person's ability to control who can access their personal life and information about them|The technical protection of computer systems against hackers|A company's right to keep its business plans secret|B|Privacy is about **control**, not about hiding everything.
Who is protected by the right to privacy?|Only famous people and politicians|Only people who have something to hide|Every individual, whatever their status|Only companies and public authorities|C|It is a human right, so it belongs to everyone.
A friend says: "I have nothing to hide, so I don't need privacy." Which reply is most accurate?|You are right — privacy only matters for people who do wrong|Privacy is about controlling your personal life and preventing misuse of your information, not about hiding wrongdoing|Privacy only matters when you use the internet|Privacy is a technical issue for IT staff, not for ordinary people|B|Control and protection from misuse matter to everyone.
Which of the following is information about a person's private life?|The average temperature in Hanoi in July|The secret recipe of a sauce owned by a food company|A person's mobile phone number and home address|The total number of cars sold in Vietnam last year|C|Only this one is about an individual.
Privacy also protects people against undue government intrusion. Which situation raises this concern most clearly?|A state authority reads citizens' private messages without any legal basis|The government publishes the national budget|Parliament passes a new tax law|The city builds a new highway|A|The state may do only what the law permits.
Why is privacy harder to protect in the digital age?|People use fewer devices than before|Huge amounts of personal data are collected, stored and shared automatically|Digital data can no longer be copied|All data collection has been banned by law|B|Collecting and copying is cheap and automatic.
Which of the following is NOT a harm caused by a privacy violation?|Identity theft and fraud|Discrimination, e.g. in hiring|Embarrassment and damage to reputation|Receiving an order you placed faster than expected|D|The other three are typical harms.
How is personal data protection recognised in the European Union?|As a fundamental right|As a business preference with no legal force|As a rule that applies only to banks|As a voluntary guideline for large companies|A|EU Charter, Art. 8.
Which company practice shows the greatest respect for privacy?|Collecting as much data as possible "just in case"|Sharing customer lists with partners without telling customers|Telling customers what data it collects and letting them say no|Keeping all customer data forever|C|Transparency and choice.
Why is the right to privacy described as "not absolute"?|It can be limited by law to protect other people's rights or public interests, e.g. a lawful criminal investigation|It never applies online|Only adults have a right to privacy|Companies can ignore it if they pay a fee|A|Limits are possible, but they need a law.
Why do customers care whether a company protects their privacy?|They prefer to have fewer choices|Privacy has no effect on customer decisions|Protecting privacy only creates costs for customers|They share data more willingly with organisations they trust|D|Customer trust is one of the six reasons.
Which piece of information is LEAST connected to an individual's privacy?|A patient's health record|A person's private text messages|An employee's home address|The published price list of a coffee shop|D|A price list is about a business and is public.''')
    abcd(S + ', G', 'P1', '''
**Marriott International (2018–2020).** In November 2018, the hotel group Marriott announced that attackers had accessed the guest reservation database of its Starwood hotels, affecting records of hundreds of millions of guests. In 2020, the UK Information Commissioner's Office **fined Marriott £18.4 million — on top of the company's own investigation and customer-support costs.** Which reason does the sentence in bold show?|Enhancing customer trust|Mitigating financial risks|Preventing cyber threats|Protecting individual privacy|B|The bold sentence is about costs.
**Facebook and Cambridge Analytica (2018).** In 2018 it emerged that the consulting firm Cambridge Analytica had obtained data from up to 87 million Facebook users through a personality-quiz app. **The hashtag #DeleteFacebook spread worldwide, and the company's name became a symbol of the misuse of user data.** Which reason?|Preventing cyber threats|Ensuring legal compliance|Mitigating financial risks|Enhancing business reputation|D|The bold sentence is about the company's name.
**Apple — "Privacy. That's iPhone." (2019 onwards).** Since 2019, Apple has run advertising campaigns built around the slogan "Privacy. That's iPhone." **The message to buyers is that they can confidently share their data with Apple's devices and services because it will be handled responsibly.** Which reason?|Enhancing customer trust|Ensuring legal compliance|Mitigating financial risks|Preventing cyber threats|A|“Confidently share” means trust.
**VNDirect Securities, Vietnam (2024).** In late March 2024, VNDirect, one of Vietnam's largest securities companies, was hit by a ransomware attack that encrypted its data; the Ho Chi Minh City and Hanoi stock exchanges disconnected the firm for about a week. **The incident showed that weak protection of systems and data can open the door to attacks such as ransomware.** Which reason?|Enhancing customer trust|Enhancing business reputation|Preventing cyber threats|Ensuring legal compliance|C|The bold sentence is about attacks.
**Amazon, Luxembourg (2021).** In July 2021, Luxembourg's data protection authority (CNPD) fined Amazon €746 million over the way it processed personal data for targeted advertising. **The case shows that the GDPR imposes binding obligations, and that breaking them leads to formal legal proceedings.** Which reason?|Protecting individual privacy|Enhancing customer trust|Preventing cyber threats|Ensuring legal compliance|D|Binding obligations: compliance. Don't be misled by the amount of money.
**British Airways (2018).** In 2018, attackers diverted users of the British Airways website to a fraudulent site. **The names, addresses and payment card details of around 400,000 customers and staff were exposed to criminals.** Which reason?|Protecting individual privacy|Enhancing business reputation|Ensuring legal compliance|Enhancing customer trust|A|The bold sentence is about what happened to the people.
**TikTok, Ireland (2023).** In September 2023, Ireland's Data Protection Commission fined TikTok €345 million. **The regulator found that accounts of users aged 13–17 had been set to "public" by default, so their videos could be seen by anyone on the internet.** Which reason?|Preventing cyber threats|Enhancing customer trust|Protecting individual privacy|Mitigating financial risks|C|Young people were exposed to strangers.
**A typical B2B tender (illustrative).** A software outsourcing company in Da Nang is competing for a contract with a German bank. Before signing, the bank sends a detailed questionnaire about how suppliers handle personal data. **The bank chooses the supplier that can show clear data protection policies, trained staff and no history of data incidents.** Which reason?|Preventing cyber threats|Enhancing customer trust|Ensuring legal compliance|Protecting individual privacy|B|The bank is a customer and must be able to trust the supplier.''', t=45)
    at('P1')
    for q, v, w in [('Protecting privacy helps prevent identity theft and fraud.', 1, 'Less exposed data, less misuse.'), ('Only people who have done something wrong need privacy.', 0, 'Everyone has the right.'), ('Once personal information is posted online, it is always easy to remove it completely.', 0, 'Copies spread quickly.'), ('A data leak can harm both the people affected and the organisation that lost the data.', 1, 'People lose privacy, the organisation loses money and trust.'), ('Protecting privacy also supports other rights, such as freedom of expression and freedom from discrimination.', 1, 'People speak more freely when nobody watches.'), ('Privacy only matters for information stored on computers, not for information on paper.', 0, 'A paper file can expose people too. The GDPR covers paper in a filing system.'), ('Small companies do not need to protect privacy, because attackers only target large companies.', 0, 'Small companies are attacked too, and the law applies to them.'), ("Combining many small pieces of personal data can reveal a person's habits, location or preferences.", 1, 'That is why “identifiable” also covers combinations.'), ('If a person shares data for one purpose, an organisation may freely use it for any other purpose.', 0, 'Purpose limitation, Art. 5(1)(b).'), ('Customers are more willing to share personal data with organisations they trust.', 1, 'Customer trust is one of the six reasons.')]: tf('True or false? ' + q, v, w, s=S + ', H', b=0)
    O = ['Applies: established in the EU', 'Applies: offers goods or services to people in the EU', 'Applies: monitors behaviour in the EU', 'Does not apply: no EU link', 'Does not apply: personal or household activity', 'Does not apply: national security', 'Does not apply: police, Law Enforcement Directive']
    at('P2')
    for q, v, w in [('A fashion brand based in Ho Chi Minh City, with no office in Europe, runs an online shop in French and German, shows prices in euros and ships orders to Paris and Berlin.', 1, 'Language, currency and delivery show **targeting**, Art. 3(2)(a).'), ("Anna, who lives in Vienna, keeps her friends' names, birthdays and home addresses on her phone so she can send them birthday cards.", 4, 'Purely personal use, Art. 2(2)(c).'), ('The Italian State Police in Milan analyse CCTV footage to identify the suspects in a bank robbery.', 6, 'Police work on crime falls under Directive 2016/680.'), ('A software company headquartered in Munich, Germany, processes the payroll data of its employees.', 0, 'Establishment in the EU, Art. 3(1).'), ('Carlos, a Spanish citizen who has lived in Hanoi for six years, orders food through a Vietnamese delivery app that operates only in Vietnam.', 3, '**Nationality does not matter.** He is in Hanoi, and the app has no link with the EU.'), ('Clearview AI, a US company with no office in the EU, collected photos of people in the Netherlands from the internet and turned them into a searchable facial-recognition database.', 2, 'Monitoring people in the EU, Art. 3(2)(b).'), ("Anna (from Scenario 2) now publishes her neighbours' names, photos and complaints about them on a public blog that anyone can read.", 0, 'A public blog is no longer a household activity. Anna processes the data in the EU.'), ("France's domestic intelligence service (DGSI) collects information about suspected foreign spies to protect national security.", 5, 'National security is outside EU law.'), ('A Vietnamese IT company opens a sales office in Warsaw, Poland. The Warsaw office collects the contact details of Polish clients, but all the data is stored on servers in Hanoi.', 0, 'The office is an establishment. Where the servers are does not matter.'), ('A travel agency in Da Nang has a Vietnamese-language website with prices in VND. A French tourist who is already in Da Nang books a boat tour through the website.', 3, 'Nobody in the EU is targeted, and the tourist is in Vietnam.'), ('A Vietnamese start-up offers a free language-learning app and runs Spanish-language Facebook ads aimed at users in Spain.', 1, 'Free services count too, Art. 3(2)(a).'), ('A family in Lyon installs a doorbell camera that records only their own front door and private garden.', 4, 'Only their own private space. A camera that films the street would be different.')]:
        add('one', 'Does the GDPR apply, and why?\n\n' + q, f'**{O[v]}**', w, [{'s': {'t': 'pick', 'o': O, 'v': v, 'col': 1}}], s=S + ', I', law='3 2', t=40)
def ch2():
    S = 'Chapter 2 exercise pack'
    table(S + ', A1', 'G1', 'Which type of identifier (Art. 4(1))?', {'NM': 'Name', 'IDN': 'ID number', 'LOC': 'Location', 'ONL': 'Online identifier', 'GEN': 'Genetic', 'BIO': 'Biometric'}, '''
A fingerprint template stored in a phone so that the owner can unlock it.|BIO|The body is measured to recognise a person.
The IP address logged by a website each time a visitor opens a page.|ONL|An address on the internet.
The GPS coordinates sent every minute by a delivery motorbike.|LOC|They show where the driver is.
The national ID card number written on a hotel registration form.|IDN|A number given to one person.
A DNA sample taken from a patient in a hospital laboratory.|GEN|Genes. Not biometric: that is the usual mix-up.
The screen name "MinhPham2003" used in an online game.|ONL|The sheet lists screen names as online identifiers.
"Nguyen Thi Lan" written on a class list.|NM|The most direct identifier.
The home address printed on a parcel label.|LOC|The sheet counts a home address as location data.''', b=1, law='4(1)')
    table(S + ', A2', 'G1', 'Identified, identifiable or not identifiable?', {'D': 'Identified', 'I': 'Identifiable', 'N': 'Not identifiable'}, '''
A payroll file listing employees by full name and bank account number.|D|The names are there.
A customer database in which each row carries a customer number; the list linking numbers to names is kept by the sales team.|I|With the list, each person can be found.
A report stating that "62% of the 5,000 respondents were satisfied"; the raw answers were destroyed, and nothing else was kept.|N|Only a total is left.
CCTV footage showing a clearly recognisable face at a shop entrance.|D|The person can be recognised at once.
A hospital dataset giving age, gender and postcode for each case of a rare disease in a small commune.|I|Rare disease + small place: one person can be singled out.
A counter that records how many visitors enter a museum each hour.|N|Just a number.
A ride-hailing log listing each passenger's phone number and pick-up address.|I|No name, but a phone number leads to the person.
A national statistic showing electricity consumption per province.|N|Millions of people in one number.''', law='4(1)')
    table(S + ', B', 'G1', 'Personal data or not?', {'P': 'Personal data', 'N': 'Not personal data'}, '''
A video recording of an employee working at the reception desk.|P|An image of a person.
The registered business address and tax code of Vinamilk as a company.|N|Data about a company.
A research file in which each participant's name has been replaced by a code; the code list is kept in the researcher's safe.|P|Pseudonymised.
Traffic counts at a junction, aggregated and irreversibly anonymised, from which no individual can be singled out.|N|Anonymous.
An encrypted customer list; the company that holds the list also holds the decryption key.|P|Readable with the key.
The details recorded about a person who died in 2018.|N|Deceased person, Recital 27.
A doctor's handwritten paper note about a patient's treatment.|P|Paper counts if it is part of a filing system.
A voicemail message left by a named client on a company answering machine.|P|Voice and name.
The monthly revenue figures of a supermarket branch.|N|Company data.
A log recording the temperature of the servers in a data centre every minute.|N|Machines.
A photograph of a customer holding her ID card, stored in a staff chat group.|P|Face and ID.
The shared company e-mail address info@bakery.vn, which is not linked to any individual.|N|No individual behind it.''', b=1, law='4(1) 4(5)')
    table(S + ', C', 'G2', 'Anonymisation, pseudonymisation, encryption or authentication?', {'AN': 'Anonymisation', 'PS': 'Pseudonymisation', 'EN': 'Encryption', 'AU': 'Authentication'}, '''
A bank asks for a PIN before it allows a withdrawal.|AU|You prove that you may act.
In a published court judgment, every name is replaced by [NAME] and every date by [DATE].|AN|No list exists that leads back. For a real judgment, check the facts too.
A hospital replaces each patient's name with a code and keeps the list of codes.|PS|The list brings the names back.
At immigration control, the photograph in a passport is compared with the face of the traveller.|AU|An identity is proved.
A customer file is scrambled with a key that is stored on the company server.|EN|Scrambled, readable with the key.
Survey answers are aggregated so that nobody can be singled out, and the raw answers are deleted.|AN|Nobody can go back.
A chip card must be presented before the door of the server room opens.|AU|Something you have.
A file is scrambled before it is sent, and the recipient unscrambles it with a shared key.|EN|Scrambled for the journey.''', b=1, law='4(5) 32')
    table(S + ', D', 'K1', 'Which type of data is it?', {'ORD': 'Ordinary personal data', 'S9': 'Special category, Art. 9', 'S10': 'Criminal, Art. 10', 'BUS': 'Business information', 'NPD': 'Not personal data'}, '''
The blood test results of an employee, kept by the company clinic.|S9|Health.
The recipe and production process of a beverage company.|BUS|A trade secret.
The trade union membership card of a job applicant, copied into her file.|S9|Trade union membership.
A customer's delivery address and order history.|ORD|Personal, but not on the list.
A court judgment showing that an individual was convicted of fraud, stored by a private recruitment firm.|S10|A conviction.
A photograph of a staff member displayed at reception to show who is on duty; no recognition system is used.|ORD|No recognition system, so not biometric.
A fingerprint template used by an access control system to recognise each employee.|S9|Biometric data for unique identification.
A supermarket chain's five-year acquisition plan.|BUS|A business plan.
A dataset of rainfall levels measured in each district.|NPD|Weather.
A record of a member's regular donations to a church, which reveals her religious belief.|S9|It reveals religion.
The mobile phone number of an employee in the staff directory.|ORD|An ordinary contact detail.
A police file on a suspect awaiting prosecution, held by the police.|S10|Offences. For the police, the Law Enforcement Directive applies instead of the GDPR.''', law='9(1) 10')
    table(S + ', E', 'G2', '**MekongCare Clinic** (a fictional company) is a private clinic in Ho Chi Minh City with a branch in Munich. Its managers have drafted the plan below. Should do or must not do?', {'S': 'Should do', 'M': 'Must not do'}, '''
Allow only the treating staff to open a patient's diagnosis records.|S|Need to know, Art. 32.
Ask every job applicant for a criminal record certificate and keep copies in the HR drive.|M|Art. 10: only when a law allows it.
Publish a "fully anonymised" table of rare-disease cases per commune, although several communes have only one or two patients.|M|With one or two patients, people can be singled out.
Replace patients' names with codes for a research project and keep the code list in a locked, restricted system.|S|Good pseudonymisation. The data stay personal.
Require staff to log in with a password and a fingerprint before opening the patient system.|S|Strong authentication. Remember: fingerprints are Art. 9 data themselves.
Treat a file as outside the GDPR once the names have been deleted, although each row still carries the patient's ID card number.|M|An ID number identifies a person.
Delete recordings of patient consultations once they are no longer needed for the purpose announced to patients.|S|Storage limitation.
Post photographs of patients with visible faces on the clinic's Facebook page to advertise its services, without asking them.|M|No consent, and it shows that they are patients.
Send a patient's HIV test result to her employer when the employer asks for it, without her consent.|M|Health data, no exception in Art. 9(2).
Treat the list of the clinic's suppliers and their prices as confidential business information protected by contract.|S|Business information.
Store paper patient files in a locked cabinet with the same care as the electronic records.|S|Paper files are covered too.
Sell the pseudonymised patient database to a pharmaceutical company, explaining that "it is anonymous, so no rules apply".|M|Pseudonymised is not anonymous.''', law='4(5) 9(1) 10')
    at('E3'); YN = ['Yes', 'No']; F = ['4 %', '2 %', 'none']
    def inc(q, a, why, n=None, i=None, f=None):
        add('tab', 'Consequences of a breach. What follows from this incident?\n\n' + q, a, why, [{'x': x, 's': {'t': 'pick', 'o': o, 'v': v}} for x, o, v in [('Notify the authority?', YN, n), ('Inform the individuals?', YN, i), ('Fine tier', F, f)] if v is not None], s=S + ', F', t=60, law='33 34 83(4) 83(5)')
    inc('Attackers break into a hospital server and copy the records of 5,000 patients, including names and diagnoses.', 'Notify: **yes**. Inform: **yes**. Tier: **2 %**.', ['Health data of 5,000 people: a high risk, so Arts. 33 **and** 34.', 'The broken duty is security (Art. 32): lower tier. The sensitivity raises the amount, not the tier.'], 0, 0, 1)
    X = 'The sheet also asks about notification. This is a wrong **decision**, not a failure of security, so the tier is the point here.'
    inc('A company decides to publish a list of employees who are trade union members on its intranet, as part of a "transparency campaign". It has no legal basis for doing so.', 'Tier: **4 %**.', ['No legal basis and no exception in Art. 9(2): higher tier, Art. 83(5)(a).', X], f=0)
    inc('A laptop is stolen. It contains only irreversibly anonymised traffic counts.', 'Notify: **no**. Inform: **no**. Tier: **none**.', 'No personal data, no GDPR.', 1, 1, 2)
    inc('A marketing agency loses a USB stick holding a pseudonymised customer list. The key that links the codes to names is on a separate, secure server.', 'Inform: **no**. Tier: **2 %**.', ['The codes are still personal data, so losing them is a breach.', 'Without the key nobody can read the names: no high risk, so the people need not be told. The authority is notified unless the agency can show that a risk is unlikely. Argue it in your answer.', 'Security duty: lower tier.'], i=1, f=1)
    inc("A private recruitment firm builds its own database of applicants' criminal records, without any official authority.", 'Tier: **4 %**.', ['Art. 10 allows this only under official authority or by law. The processing has no lawful ground: principles, Art. 5(1)(a), so the higher tier.', X], f=0)
    inc('An employee e-mails a spreadsheet with the names, phone numbers and home addresses of 300 customers to the wrong external address. The recipient refuses to delete it.', 'Notify: **yes**. Inform: **yes**. Tier: **2 %**.', ['The data are out of control, and the stranger keeps them: tell the authority and the people.', 'Security duty: lower tier.'], 0, 0, 1)
    inc('A laptop is stolen. The customer list on it is strongly encrypted and the key was never exposed.', 'Notify: **no**. Inform: **no**.', ['Nobody can read the data: a risk is unlikely (Art. 33(1)), and Art. 34(3)(a) applies.', 'The breach must still be documented, Art. 33(5). With strong encryption the security duty was met, so no fine is to be expected.'], 1, 1)
    inc("A gym sells its members' health and fitness assessments to an insurance company, without asking the members.", 'Tier: **4 %**.', ['Health data, no consent, new purpose: Arts. 5, 6 and 9, higher tier.', X], f=0)
    P = ['Lawfulness, fairness and transparency', 'Purpose limitation', 'Data minimisation', 'Accuracy', 'Storage limitation', 'Integrity and confidentiality', 'Accountability']; L7 = '5(1)(a) 5(1)(b) 5(1)(c) 5(1)(d) 5(1)(e) 5(1)(f) 5(2)'
    S = 'In-Class Exercise 2'
    single(S + ', Part A', 'R1', 'Select the **one** principle most clearly at stake.', P, '''
A city library uses the CCTV footage it records for security purposes to check how long its staff take for lunch breaks.|Purpose|Security footage for a new, unexpected purpose.
A recruitment agency keeps the CVs of unsuccessful job applicants indefinitely in an archive that nobody ever reviews.|Storage|No time limit at all.
A café's free Wi-Fi asks users to tap "Connect", which also signs them up, without telling them, for a partner company's SMS marketing.|Lawfulness|A hidden sign-up: not transparent, and no valid consent.
An online shoe store requires customers to state their marital status and number of children before they can check out.|Data min|Not needed to buy shoes.
After a complaint, an online bank says it "probably" assessed the risks of its new customer-profiling tool, but cannot find any record of having done so.|Account|It can't demonstrate anything.
A telecom operator keeps issuing bills in a customer's former name after she has submitted proof of her legal name change.|Accuracy|Wrong data are not corrected.
An accounting firm stores clients' tax files on a shared laptop with no password, which interns often take home.|Integrity|No protection against access or loss.''', law=L7)
    at('R1')
    tf('True or false? Personal data may be stored for longer periods if it is processed solely for archiving in the public interest, scientific or historical research, or statistical purposes, subject to appropriate safeguards.', 1, 'Art. 5(1)(e) with Art. 89(1).', s=S + ', true or false', law='5(1)(e)')
    tf('True or false? Pseudonymised data, such as records in which names are replaced by codes while the firm keeps the key, is no longer personal data under the GDPR.', 0, 'The key leads back to the people. Recital 26, Art. 4(5).', s=S + ', true or false', law='4(5)')
    tf('True or false? The data minimisation principle is satisfied as long as the data subject has consented to provide the data.', 0, 'Consent is a basis in Art. 6. The data must **still** be limited to what is necessary.', s=S + ', true or false', law='5(1)(c) 6(1)')
    single(S + ', Part B (LotusFit)', 'R4', '**LotusFit B.V.**, Amsterdam, runs eight gyms with 60 employees and about 25,000 members. Members use the “LotusFit” app to enter with a QR code, book classes and log workouts. Several local companies pay part of their employees\' fees.\n\nSelect the principle most clearly infringed, or “No infringement”.', P + ['No infringement'], '''
LotusFit keeps CCTV footage from all its gyms for three years. It also keeps the full profiles, workout logs and check-in histories of former members, including those who left in 2019, "in case they come back one day".|Storage|“In case they come back” is no purpose that lasts for years.
Each month, LotusFit sends every participating employer a report listing which of its employees checked in, on which days and at what times. One employer uses these reports in annual performance reviews to assess employees' "self-discipline". When joining, members were told that check-in data would be used only to control gym access and to produce attendance statistics.|Purpose|Access data are used to judge employees.
After an error in its payment system, the app marked 300 members as "payment overdue" although they had paid, and their names were passed to a debt collection agency. Mr Tran Minh Duc sent a bank statement proving his payment. LotusFit replied that its records would be corrected only at the next annual audit; until then, his QR code stayed blocked at the gym entrance.|Accuracy|Wrong data must be corrected **without delay**.
To join, members must provide their full name, email address, phone number, date of birth and bank account details for the monthly direct debit. They must also upload a scan of their passport and state their employer, job title and monthly income "so that we can offer suitable membership packages". All fields are mandatory.|Data min|Passport, job and income are not necessary for a gym membership.
Members receive class booking confirmations and reminders by SMS. Invoices are kept for the period required by Dutch tax law. Screens at the front desk show the number of visitors per hour at each gym, not linked to any individual member, to help managers plan staff rosters.|No inf|SMS: contract, 6(1)(b). Invoices: legal obligation, 6(1)(c). Screens: totals, no personal data. This is also the answer to question 2 of the sheet.
When the Dutch data protection authority opened an inquiry, LotusFit could not say which legal basis it relied on for the employer reports, had no records of processing activities, had never trained its staff on data protection, and had no written contract with the marketing agency that manages its member mailing list. The CEO said: "Our app supplier set everything up, so compliance is their responsibility."|Account|The controller is responsible and must show it. It can't pass this on.
LotusFit's privacy notice states that location data is used "only when you check in at a gym". In fact, the app records members' GPS location every 15 minutes in the background, even when the app is closed, to "analyse members' daily routines". Members are not told about this anywhere.|Lawfulness|The notice is untrue.
Personal trainers regularly export member lists containing names, phone numbers, body weight and injury notes to their personal Google Drive accounts, and share them as "anyone with the link" links in a trainers' group chat. In September 2026, one of these links was posted on a public online forum. After a member reported it, LotusFit deleted the link but neither investigated nor notified anyone.|Integrity|Open links with health data. The breach should also have been notified, Arts. 33 and 34.''', law=L7, t=60)
