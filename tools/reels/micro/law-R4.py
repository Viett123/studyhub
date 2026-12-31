from dsl import *
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=64, c="ink", al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, color=c, align=al, **k)
bx = lambda id, v, x, y, w, h=110, c=0, s=54, **k: add(id, "box", x=x, y=y, w=w, h=h, value=v, color=c, size=s, **k)
yes = lambda id, x, y, s=90: add(id, "mark", kind="yes", x=x, y=y, size=s)
no = lambda id, x, y, s=90: add(id, "mark", kind="no", x=x, y=y, size=s)
ar = lambda id, a, b, c="dim", **k: add(id, "arrow", **{"from": a, "to": b}, color=c, width=8, **k)
V = Video("law-R4", topic="R4", title="Keep data safe, and prove it", next="Next: the six legal bases", poster=2)
V.line("A trainer at a gym exports the member list, with names and injuries. The file goes to a private drive, with an open link. One day, that link turns up in a public forum.",
       r"The member list, open to *everybody*",
       (0, ic("g", "dumbbell", 330, 410, 210, 2, "gym")), (.02, pip("wave")), (.16, bx("f", "names + injuries", 160, 620, 400, 100, "yellow", 46)), (.4, ic("c", "cloud", 930, 410, 230, 0, "private drive")), (.44, move("f", x=735, y=620)), (.7, ic("w", "globe", 1500, 410, 230, 4, "public forum")), (.78, move("f", x=1300, y=620)), (.88, pip("worried")),
       head=("The question", "Nobody was hacked. So what?"))
V.line("Nobody broke in. There was no lock. And when the authority asks, the gym can't show a single rule or training. So two things failed.",
       r"*No lock*, and *no proof*",
       (0, clear()), (.1, ic("lo", "lock-open", 560, 470, 300, 4)), (.25, tx("lt", "no lock", 560, 740, 84, 4)), (.55, ic("fo", "folder-x", 1290, 470, 300, 4)), (.68, tx("ft", "no proof", 1290, 740, 84, 4)), (.7, pip("think")), gap=.9)

V.line("Two objects: a lock and a folder. The lock keeps the data safe. The folder proves it. The GDPR wants both.",
       r"A *lock* for the data, a *folder* for the proof",
       (0, clear()), (.18, ic("lo", "lock", 560, 470, 300, "cyan")), (.38, tx("lt", "keep it safe", 560, 740, 76)), (.28, ic("fo", "folder-check", 1290, 470, 300, "yellow")), (.6, tx("ft", "prove it", 1290, 740, 76)), (.82, hl("lt")), (.86, hl("ft")), (.88, pip("nod")),
       head=("The idea", "A lock and a folder"))

V.line("First the lock. Its name is integrity and confidentiality, Article five, one, f. Article thirty-two gives the details: technical and organisational measures.",
       r"*Integrity and confidentiality*, Art. 5(1)(f) and Art. 32",
       (0, clear()), (.05, ic("lo", "lock", 1610, 400, 190, "cyan")), (.3, add("t", "table", rows=[["technical", "organisational"], ["encryption", "staff training"], ["access control", "access rules"], ["backups", "emergency plan"]], x=200, y=290, size=58, rowh=120, colw=[560, 600], n=1)), (.5, pip("point")),
       head=("The rule", "The lock: Art. 5(1)(f)"))
V.line("Technical: encryption, access control, backups. Organisational: training, clear rules about who sees what, and a plan for emergencies.",
       r"Technical: *systems*. Organisational: *people*",
       (.12, set_("t", n=2)), (.24, set_("t", n=3)), (.33, set_("t", n=4)), (.05, hl("t", col=0, dur=2)), (.48, hl("t", col=1, dur=2.4)), (.7, pip("nod")), gap=.9)
V.line("Then the folder: accountability, Article five, two. The controller, so whoever decides why and how data are used, is responsible, and must be able to prove it. Two duties in one sentence.",
       r"*Accountability*, Art. 5(2): responsible *and* able to prove it",
       (0, clear()), (.05, ic("fo", "folder", 430, 490, 330, "yellow")), (.14, tx("ar", "Art. 5(2)", 430, 780, 76, "yellow")), (.5, tx("a", "1.  responsible", 820, 430, 84, "ink", "left")), (.68, tx("b", "2.  able to prove it", 820, 580, 84, "ink", "left")), (.72, pip("write")),
       head=("The rule", "The folder: Art. 5(2)"))
V.line("What's inside the folder? Records of what you do with data. Contracts with your suppliers. And for risky projects, an impact assessment.",
       r"In the folder: *records*, *contracts*, *impact assessment*",
       (0, clear("fo")), (.22, bx("p1", "records, Art. 30", 820, 300, 860, 120, 0, 58)), (.48, bx("p2", "contracts, Art. 28", 820, 455, 860, 120, 1, 58)), (.72, bx("p3", "impact assessment, Art. 35", 820, 610, 860, 120, 2, 56)), (.85, pip("nod")), gap=1)

V.line("Now an exam text. LotusFit runs eight gyms. It has no records, no training, no contract with its agency. Its answer: our app supplier is responsible. Which principle?",
       r"“Our app supplier is *responsible*”",
       (0, clear()), (.08, ic("l", "dumbbell", 380, 430, 220, 2, "LotusFit")), (.26, tx("n1", "no records", 900, 340, 64, 4)), (.36, tx("n2", "no training", 900, 440, 64, 4)), (.44, tx("n3", "no contract", 900, 540, 64, 4)), (.62, ic("s", "smartphone", 1480, 430, 220, 0, "app supplier")), (.66, bx("r", "responsible", 200, 720, 380, 110, "yellow", 54)), (.76, move("r", x=1200, y=720)), (.92, pip("think")),
       head=("The example", "LotusFit points at others"))
V.line("Sounds logical, because the supplier built the app. But who decided why and how the members' data are used? LotusFit. So LotusFit is the controller, and the duty comes back.",
       r"LotusFit decides why and how: it is the *controller*",
       (.45, hl("l", dur=1.8)), (.62, tx("co", "controller", 380, 660, 60, "cyan")), (.8, move("r", x=200, y=720)), (.88, pip("wow")))
V.line("Write: LotusFit is the controller. It can't show records, training or contracts. So it infringes accountability, Article five, two.",
       r"No proof: *infringes Art. 5(2)*",
       (.28, hl("n1")), (.36, hl("n2")), (.44, hl("n3")), (.75, tx("v", "Art. 5(2) infringed", 1110, 790, 84, "yellow")), (.8, pip("write")), gap=1)

V.line("And the open link? That's the missing lock, Article five, one, f. And as soon as the gym knows about it, a clock starts.",
       r"The open link: *Art. 5(1)(f)*, and a clock starts",
       (0, clear()), (.05, ic("lk", "lock-open", 330, 450, 220, 4, "Art. 5(1)(f)")), (.8, ic("cl", "timer", 880, 450, 260, "yellow")), (.4, pip("worried")),
       head=("Watch out", "A breach starts a clock", 4))
V.line("The gym must tell the authority without undue delay, and where feasible within seventy-two hours. That's Article thirty-three.",
       r"Tell the authority *within 72 hours*, Art. 33",
       (.1, ic("au", "landmark", 1470, 450, 220, 0, "authority")), (.12, bx("m", "breach", 170, 700, 320, 110, 4, 54)), (.25, move("m", x=1250, y=670)), (.6, tx("h", "72 hours", 880, 700, 90, "yellow")), (.75, pip("write")))
V.line("Two limits. If a risk is unlikely, there's no duty to report. If the risk is high, the people themselves must hear about it as well, Article thirty-four.",
       r"High risk: tell the *people* too, Art. 34",
       (0, clear()), (.1, tx("a", "risk unlikely", 380, 400, 72, 3, "left")), (.24, tx("a2", "no report", 1130, 400, 72, "ink", "left")), (.45, tx("b", "risk", 380, 560, 72, "yellow", "left")), (.47, tx("b2", "authority, Art. 33", 1130, 560, 72, "ink", "left")), (.58, tx("c", "high risk", 380, 720, 72, 4, "left")), (.72, tx("c2", "+ people, Art. 34", 1130, 720, 72, "ink", "left")), (.74, pip("point")), gap=.9)

V.line("So look for the lock, and look for the folder. Data not protected: five, one, f. Nothing to show: five, two. And blaming the supplier never helps the controller.",
       r"No lock: *5(1)(f)*. No folder: *5(2)*",
       (0, clear()), (.05, ic("lo", "lock", 560, 430, 270, "cyan")), (.12, ic("fo", "folder-check", 1290, 430, 270, "yellow")), (.38, tx("l1", "Art. 5(1)(f) + 32", 560, 690, 76)), (.58, tx("l2", "Art. 5(2)", 1290, 690, 76)), (.88, pip("cheer")),
       head=("Remember", "Lock and folder", 3))
V.notes(understand="Security means that the data are protected. Accountability means that the controller can show it. One can fail without the other.",
        remember=["Integrity and confidentiality: Art. 5(1)(f), details in Art. 32, technical and organisational measures.", "Accountability: Art. 5(2). The controller is responsible and must be able to demonstrate compliance.", "Breach: authority without undue delay, where feasible within 72 hours (Art. 33); people too if the risk is high (Art. 34)."],
        trap="“Our supplier is responsible.” The controller decides why and how, so the controller must prove compliance. (A processor also has security duties of its own.)",
        check=("A clinic loses an unencrypted laptop with patient files on Monday morning and notices it at once. The boss says: “We'll report it at the end of next week.” What is wrong?", "The files were not protected: **Art. 5(1)(f) and Art. 32**. The breach must go to the authority without undue delay, where feasible within **72 hours**, so by Thursday morning (Art. 33). Patient files can mean a high risk, then the patients must be told too (Art. 34)."))
V.save()
