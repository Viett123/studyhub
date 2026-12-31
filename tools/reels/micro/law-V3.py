from dsl import *
V = Video("law-V3", topic="V3", title="File it, even when you are small", next="Next: transfers and fines", poster=1)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

V.line("Three friends sell tea online in Da Nang. They store names and addresses, nothing special.",
       r"A small tea shop in *Da Nang*",
       (.02, ic("v", "store", 1320, 400, 210, 2, "Da Nang: 3 friends")), (.15, ic("c", "coffee", 1590, 400, 130, 2)), (.5, ic("d", "contact", 1050, 400, 130, "yellow")), (.7, tx("n", "names, addresses", 1230, 690, 60)), (.02, pip("wave")),
       head=("The question", "Do small shops owe paper?"), gap=.4)
V.line("A friend in Vienna does the same and says: my risk is low, so I owe no impact assessment. Is that true in Da Nang too?",
       r"Low risk, so *no paperwork?* In Vienna and in Da Nang",
       (.08, ic("e", "store", 400, 400, 210, 0, "Vienna")), (.25, ic("d2", "contact", 670, 400, 130, "yellow")), (.5, tx("t", "low risk: no assessment", 480, 690, 58, 0)), (.86, tx("t2", "and here?", 1320, 800, 72, 2)), (.9, pip("think")))
V.line("In the EU, an impact assessment is only for a high risk, and it stays in your drawer. In Vietnam, it's a general duty. And you hand it in.",
       r"EU: high risk, *drawer*. Vietnam: general duty, *hand it in*",
       (0, clear()), (.02, bx("e", "EU", 470, 300, 640, 100, 60, 0)), (.45, bx("v", "Vietnam", 1270, 300, 640, 100, 60, 2)), (.18, tx("e1", "only for a high risk", 470, 430, 58, 0)), (.32, ic("dr", "archive", 470, 580, 200, 0, "stays inside")), (.58, tx("v1", "general duty", 1270, 430, 58, 2)), (.72, ic("a", "landmark", 1420, 580, 200, 2, "authority")), (.74, ic("f", "folder", 1000, 580, 130, "yellow")), (.84, move("f", x=1220)), (.88, pip("nod")),
       head=("The idea", "Drawer or counter?"), gap=.9)

V.line("The clock: sixty days after the processing starts, the dossier must be with the authority. The authority looks at it, and you keep it up to date.",
       r"Dossier *filed within 60 days* (PDPL Art. 21)",
       (0, clear()), (.02, ic("c", "calendar-days", 420, 440, 260, 2)), (.12, tx("n", "60 days", 420, 720, 110, "yellow")), (.4, bx("a", "filed with the authority", 1160, 380, 780, 120, 60, 2)), (.65, bx("b", "authority looks at it", 1160, 550, 780, 120, 60, 2)), (.84, bx("d", "keep it up to date", 1160, 720, 780, 120, 60, 2)), (.3, pip("point")),
       head=("The rule", "Three duties"))
V.line("Second duty: data protection staff. In Vietnam every organisation needs a person, a team, or a service it hires. The EU asks for an officer only in listed cases.",
       r"Vietnam: *every* organisation. EU: only *listed cases*",
       (0, clear()), (.02, bx("e", "EU", 470, 300, 640, 100, 60, 0)), (.05, bx("v", "Vietnam", 1270, 300, 640, 100, 60, 2)), (.28, ic("p", "user-round-check", 1270, 500, 210, 2)), (.4, tx("p1", "every organisation", 1270, 710, 62, 2)), (.72, ic("o", "user-round-check", 470, 500, 210, 0)), (.84, tx("o1", "only listed cases", 470, 710, 62, 0)), (.88, pip("write")))
V.line("Third duty: a data breach. Here the clock is the same: seventy-two hours to the authority.",
       r"*72 hours* to the authority, in both systems",
       (0, clear("e", "v")), (.6, tx("h", "72 hours", 870, 450, 110, "yellow")), (.7, pip("nod")))
V.line("But the trigger isn't. The EU looks at the risk for people. Vietnam has a list: life, health, honour, property, or national security.",
       r"The *trigger* is different",
       (.25, tx("e2", "risk for people", 470, 600, 60, 0)), (.45, tx("v2", "harm to listed interests:", 1270, 600, 54, 2)), (.62, tx("v3", "life, health, property, security", 1230, 690, 50, 2)), (.5, pip("point")), gap=1)

V.line("Now the small ones. A household business or a micro-enterprise: no dossier, no staff. A small enterprise or a start-up may skip both until the first of January twenty thirty-one.",
       r"Micro: *no dossier, no staff*. Small: skip until *1 Jan 2031*",
       (0, clear()), (.12, bx("m", "household, micro", 480, 340, 640, 130, 62, 3)), (.32, tx("m1", "no dossier, no staff", 1230, 360, 62, 3)), (.52, bx("s", "small, start-up", 480, 560, 640, 130, 62, "yellow")), (.72, tx("s1", "may skip both", 1230, 540, 62, "yellow")), (.85, tx("s2", "until 1 January 2031", 1230, 630, 62, "yellow")), (.6, pip("write")),
       head=("The method", "How small are you?"))
V.line("But this gift is lost in three cases. You process sensitive data directly. You process data as a service for others. Or you've had the data of a hundred thousand people.",
       r"Lost with *sensitive data*, services, or *100,000 people*",
       (0, clear()), (.02, ic("g", "gift", 860, 340, 170, 3)), (.2, cross("g")), (.32, ic("a", "heart-pulse", 380, 640, 190, 4, "sensitive data")), (.56, ic("b", "server-cog", 860, 640, 190, 4, "service for others")), (.82, ic("c", "users", 1340, 640, 190, 4, "100,000 people")), (.35, pip("worried")), gap=.9)

V.line("Back to the tea shop. Say it counts as a micro-enterprise. Names and addresses are basic data. So no dossier and no staff. All other duties stay, like consent and the seventy-two hours.",
       r"Tea shop: *no dossier, no staff*, all other duties stay",
       (0, clear()), (.04, ic("s", "store", 380, 440, 230, 2, "tea shop, micro")), (.32, ic("d", "contact", 680, 440, 140, "yellow", "basic data")), (.52, tx("a", "dossier", 1180, 360, 68)), (.54, cross("a")), (.58, tx("b", "staff", 1180, 480, 68)), (.6, cross("b")), (.78, tx("c", "consent, 72 hours: stay", 1180, 640, 60, 2)), (.85, pip("nod")),
       head=("The example", "The tea shop grows"))
V.line("Then it offers health teas and stores the illnesses of five hundred customers. Pip says: five hundred is far below a hundred thousand, so relax.",
       r"500 customers with health data. “*Relax?*”",
       (0, clear("s")), (.1, ic("h", "heart-pulse", 680, 440, 170, 4, "illnesses")), (.35, tx("n", "500 people", 680, 740, 70, "yellow")), (.62, tx("q", "“500 < 100,000”", 1230, 460, 80)), (.65, pip("nod")), (.95, pip("think")))
V.line("Wrong. One of the three cases is enough. Health data are sensitive, so the gift is gone. Dossier within sixty days, and staff.",
       r"Sensitive data: *dossier in 60 days, and staff*",
       (.02, cross("q")), (.04, pip("worried")), (.25, hl("h", dur=1.6)), (.65, bx("a", "dossier: 60 days", 1230, 620, 640, 110, 60, 2)), (.88, bx("b", "+ staff", 1230, 760, 640, 110, 60, 2)), gap=1)

V.line("Another trap. A processor finds a leak. Whom does it call first? Not the newspaper. It informs the controller, promptly.",
       r"Processor finds a leak: *controller first*",
       (0, clear()), (.12, ic("p", "server-cog", 420, 460, 230, 1, "processor")), (.2, ic("l", "droplets", 420, 720, 120, 4)), (.5, ic("n", "newspaper", 1340, 340, 180, "dim")), (.56, cross("n")), (.68, ic("c", "building-2", 1340, 640, 210, 2, "controller")), (.72, add("a", "arrow", **{"from": [600, 480], "to": [1180, 630]}, color="yellow", width=10)), (.85, pip("nod")),
       head=("Watch out", "Who hears it first?", 4))
V.line("So in Vietnam, start with yes, we file it, within sixty days. Then ask: are we small enough, and are the data really harmless?",
       r"*File it*, unless small *and* no sensitive data",
       (0, clear()), (.02, ic("f", "folder-check", 400, 500, 300, 2)), (.25, tx("a", "1.  file it: 60 days", 760, 390, 76, 2, "left")), (.55, tx("b", "2.  small enough?", 760, 540, 76, None, "left")), (.78, tx("c", "3.  no sensitive data?", 760, 690, 76, 4, "left")), (.9, pip("cheer")),
       head=("Remember", "Yes first, then the exception", 3))
V.notes(understand="In the EU, an impact assessment is for risky projects and stays with the company. In Vietnam, handing in a dossier is the normal case, and only small firms with harmless data are let off.",
        remember=["Dossier, PDPL Art. 21: general duty for controllers, filed with the authority within 60 days after the start.", "Breach: 72 hours to the authority in both systems. EU: risk to individuals. Vietnam: harm to listed interests.", "Household and micro: no dossier, no staff. Small and start-up: may opt out until 1 January 2031. Not with sensitive data, processing services or 100,000 people."],
        trap="“We are far below 100,000 people, so we are free.” One of the three cases is enough. Sensitive data alone cancel the relief.",
        check=("A start-up in Can Tho with 12 employees runs an app that shows bus stops near you. It stores the location of 8,000 users. Can it skip the dossier until 2031?", "**No.** Location is **sensitive** data in Vietnam (Decree 356, Art. 4), and the start-up processes it directly. So the relief is lost: **dossier within 60 days** and data protection staff, although 8,000 is far below 100,000."))
V.save()
