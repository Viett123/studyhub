from dsl import *
V = Video("law-V1", topic="V1", title="Vietnam's own data law", next="Next: consent and three clocks", poster=1)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

EU = lambda id="eu", y=300: bx(id, "EU: GDPR", 470, y, 700, 100, 56, 0)
VN = lambda id="vn", y=300: bx(id, "Vietnam: PDPL", 1270, y, 700, 100, 56, 2)
V.line("An online shop in Singapore sells phone cases. It has no office in Vietnam. But Vietnamese citizens order there, and the shop stores their data.",
       r"No office, but data of *Vietnamese citizens*",
       (0, ic("s", "store", 380, 420, 230, 1, "shop, Singapore")), (.12, ic("p", "smartphone", 640, 420, 130, "yellow")), (.5, ic("v", "users", 1440, 420, 230, 2, "Vietnamese citizens")), (.62, move("p", x=1200)), (.85, ic("d", "database", 380, 730, 140, "yellow")), (.02, pip("wave")),
       head=("The question", "Does a border protect the shop?"), gap=.4)
V.line("Does Vietnam's law apply? Pip bets: no office, no law.",
       r"*Does Vietnam's law apply?*",
       (.2, pip("think")), (.6, tx("n", "“no office, no law”", 950, 740, 76)), (.62, pip("nod")))
V.line("He uses the European question. The GDPR asks: where is the company, or whom does it target? This shop has no office here, and it never aimed at Vietnam.",
       r"The *EU* asks: where are you, or whom do you target?",
       (0, clear()), (.12, EU()), (.3, tx("e1", "where is the company?", 470, 450, 58, 0)), (.45, tx("e2", "whom does it target?", 470, 550, 58, 0)), (.65, tx("e3", "no office, no targeting", 470, 720, 54, "dim")), (.6, pip("think")),
       head=("The idea", "Two laws, two questions"))
V.line("But Vietnam asks something else. Whose data are they? They belong to Vietnamese citizens. That's enough. The law applies, and Pip loses.",
       r"*Vietnam* asks: whose data are they?",
       (.06, VN()), (.25, tx("v1", "whose data are they?", 1270, 450, 62, 2)), (.48, tx("v2", "Vietnamese citizens", 1270, 550, 58, None)), (.68, tx("v3", "the PDPL applies", 1270, 720, 68, 3)), (.85, pip("wow")), gap=1)

V.line("Its name is the Personal Data Protection Law, P D P L. It's been in force since the first of January twenty twenty-six. A decree, number three five six, adds the details.",
       r"PDPL + Decree 356/2025, in force since *1 January 2026*",
       (0, clear()), (.1, ic("b", "book-open-text", 400, 480, 260, 2, "PDPL, Law 91/2025")), (.4, tx("d", "1 January 2026", 1130, 420, 100, "yellow")), (.68, bx("de", "Decree 356: lists, deadlines, forms", 1130, 610, 940, 120, 54, 2)), (.5, pip("write")),
       head=("The rule", "One law, one decree"))
V.line("Can both laws apply together? Yes. A firm in Hanoi sells its app to people in Spain. Vietnam's law, because it sits there. And the GDPR, because it targets people in the EU.",
       r"Hanoi firm, customers in Spain: *both laws*",
       (0, clear()), (.24, ic("h", "building-2", 1340, 420, 220, 2, "firm in Hanoi")), (.34, ic("a", "app-window", 1080, 420, 130, "yellow")), (.42, move("a", x=680)), (.44, ic("s", "users", 400, 420, 220, 0, "people in Spain")), (.58, tx("v", "PDPL: it sits there", 1300, 730, 58, 2)), (.82, tx("e", "GDPR: it targets the EU", 470, 730, 58, 0)), (.9, pip("nod")), gap=.9)

V.line("Now the data. Both laws have a list of sensitive data. Health, beliefs, origin, genes, fingerprints for identification, sex life: they're on both lists.",
       r"On *both* lists: health, beliefs, origin, biometrics",
       (0, clear()), (.02, EU()), (.05, VN()), *[(.38 + .1*i, tx(f"b{i}", t, 870, 440 + 85*i, 56)) for i, t in enumerate(["health, genes", "beliefs, origin", "biometrics", "sex life"])], (.3, pip("point")),
       head=("The method", "Which list is it on?"))
V.line("But Vietnam's list is longer. Twelve categories. Also your location, your bank data, the picture of your ID card, and tracking of what you do online.",
       r"Only *Vietnam*: location, bank data, ID pictures, tracking",
       (0, rm("b0", "b1", "b2", "b3")), (.04, tx("s", "health, beliefs, ...", 470, 440, 54, 0)), (.05, tx("s2", "health, beliefs, ...", 1270, 440, 54, 2)), *[(f, tx(f"v{i}", t, 1270, 525 + 80*i, 56, "yellow")) for i, (f, t) in enumerate([(.36, "+ location"), (.48, "+ bank data"), (.6, "+ picture of the ID card"), (.8, "+ online tracking")])], (.85, pip("wow")))

V.line("Try a taxi app. It stores your phone number, your route and your card. The phone number is basic data in Vietnam, and ordinary in the EU.",
       r"Phone number: *ordinary* in the EU, *basic* in Vietnam",
       (0, clear()), (.08, add("t", "table", rows=[["taxi app", "EU", "Vietnam"], ["phone number", "ordinary", "basic"], ["route", "ordinary", "sensitive"], ["bank card", "ordinary", "sensitive"]], x=230, y=290, size=58, rowh=120, colw=[440, 420, 420], n=1)), (.5, set_("t", n=2)), (.7, pip("nod")),
       head=("The example", "The taxi app"))
V.line("Your route is location, and your card is bank data. Ordinary for the GDPR, but sensitive in Vietnam. There the app must tell you that they're sensitive.",
       r"Route and card: *sensitive in Vietnam*",
       (.02, set_("t", n=3)), (.2, set_("t", n=4)), (.4, hl("t", col=1, dur=1.4)), (.55, set_("t", mark=[[2, 2], [3, 2]], color=2)), (.75, tx("m", "tell the person: sensitive!", 870, 850, 60, 2)), (.8, pip("point")), gap=1)

V.line("A small trap. The number of your ID card is basic. A picture of the card is sensitive.",
       r"ID *number*: basic. ID *picture*: sensitive",
       (0, clear()), (.2, bx("n", "ID no. 1234 ...", 480, 450, 520, 150, 62, "cyan")), (.42, tx("n2", "basic", 480, 640, 76, 3)), (.55, ic("p", "id-card", 1240, 450, 260, 2)), (.8, tx("p2", "sensitive", 1240, 640, 76, 4)), (.82, pip("worried")),
       head=("Watch out", "Number or picture?", 4))
V.line("And encryption doesn't help you out. Encrypted data are still personal data, in Hanoi and in Berlin.",
       r"Encrypted data *stay personal*, in both laws",
       (.1, ic("l", "lock", 880, 740, 150, "yellow")), (.4, tx("e", "still personal", 1240, 780, 64, "yellow")), (.7, pip("nod")), gap=.9)
V.line("So for Vietnam, don't look for an office. Ask whose data they are. Then ask if they're on the longer list.",
       r"*Whose data?* Then: on the *longer list*?",
       (0, clear()), (.02, ic("s", "store", 380, 480, 240, 1)), (.3, tx("a", "office?", 380, 730, 70, "dim")), (.32, cross("a")), (.5, tx("b", "1.  whose data?", 760, 420, 84, 2, "left")), (.75, tx("c", "2.  on the longer list?", 760, 590, 84, "yellow", "left")), (.88, pip("cheer")),
       head=("Remember", "Whose data are they?", 3))
V.notes(understand="Vietnam's law follows the data of its citizens, wherever the company sits. And it treats more kinds of data as sensitive than the GDPR does.",
        remember=["PDPL (Law 91/2025) and Decree 356/2025, in force since 1 January 2026.", "Art. 1(2): everybody in Vietnam, and foreign companies directly involved in processing data of Vietnamese citizens. No targeting test.", "Sensitive only in Vietnam: location, bank and credit data, images of ID cards, e-ID login data, online tracking. Trade union membership is named only in the GDPR."],
        trap="Using the GDPR's targeting test for Vietnam, or the GDPR's list of special categories for Vietnamese data.",
        check=("A sports app from Sydney without an office in Vietnam records the location of its users. Many of them are Vietnamese citizens. Does the PDPL apply, and what kind of data is the location in both systems?", "**Yes**, because the app processes data of **Vietnamese citizens**, Art. 1(2)(c). Location is **sensitive** in Vietnam (Decree 356, Art. 4) and usually **ordinary** personal data under the GDPR."))
V.save()
