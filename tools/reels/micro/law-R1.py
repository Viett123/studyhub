from dsl import *
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=64, c="ink", al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, color=c, align=al, **k)
bx = lambda id, v, x, y, w, h=110, c=0, s=54, **k: add(id, "box", x=x, y=y, w=w, h=h, value=v, color=c, size=s, **k)
yes = lambda id, x, y, s=90: add(id, "mark", kind="yes", x=x, y=y, size=s)
no = lambda id, x, y, s=90: add(id, "mark", kind="no", x=x, y=y, size=s)
ar = lambda id, a, b, c="dim", **k: add(id, "arrow", **{"from": a, "to": b}, color=c, width=8, **k)
V = Video("law-R1", topic="R1", title="The seven principles of Article 5", next="Next: purpose limitation", poster=5)
SIG = ["told?", "new use?", "too much?", "wrong?", "for ever?", "not safe?", "proof?"]; ART = ["5(1)(a)", "5(1)(b)", "5(1)(c)", "5(1)(d)", "5(1)(e)", "5(1)(f)", "5(2)"]
LX = [250 + 237*i for i in range(7)]
def lamp(i, t, name=True): return [(t, set_(f"l{i}", color="yellow")), *([(t + .02, tx(f"s{i}", SIG[i], LX[i], 495, 44, "yellow")), (t + .04, tx(f"a{i}", ART[i], LX[i], 555, 40, "dim"))] if name else [])]
KEEP = [f"{k}{i}" for i in range(7) for k in "lsa"]
def case(n, icon, col, l): return [(0, clear(*KEEP)), *[(0, set_(f"l{i}", color="dim")) for i in range(7)], (.04, ic(f"c{n}", icon, 330, 700, 160, col, l))]

V.line("You install the app of your new gym. It wants to know your income. It keeps your data for ever. It reports your visits to your boss. And its member list has no password.",
       r"One gym app, *four problems*",
       (0, ic("ph", "smartphone", 420, 530, 330, "cyan", "gym app")), (.02, pip("wave")), (.26, bx("a", "your income?", 800, 270, 560, 120, 0, 58)), (.42, bx("b", "kept for ever", 800, 415, 560, 120, 1, 58)), (.6, bx("c", "visits sent to your boss", 800, 560, 760, 120, 2, 58)), (.82, bx("d", "no password", 800, 705, 560, 120, 4, 58)), (.85, pip("worried")),
       head=("The question", "What exactly is wrong here?"))
V.line("You feel that this is wrong. But a feeling gets no points in the exam. You need the name of the principle, and its article.",
       r"Name the *principle* and its *article*",
       (.45, set_("a", value="?")), (.5, set_("b", value="?")), (.55, set_("c", value="?")), (.6, set_("d", value="?")), (.75, pip("think")), gap=.8)

V.line("Article five gives you seven principles. Imagine seven lamps. Each lamp goes on when you hear its signal word.",
       r"Seven principles, *seven signal words*",
       (0, clear()), *[(.18 + .05*i, ic(f"l{i}", "lightbulb", LX[i], 360, 150, "dim")) for i in range(7)], (.2, pip("point")), (.75, set_("l3", color="yellow")), (.92, set_("l3", color="dim")),
       head=("The idea", "Seven lamps"))
V.line("Lamp one: lawful, fair and transparent. Is there a legal basis, is it fair, and were people told?",
       r"*Lawful, fair and transparent*",
       *lamp(0, .1), (.8, hl("s0", dur=1.5)), (.5, pip("point")),
       head=("The rule", "Article 5, one lamp each"))
V.line("Lamp two, purpose limitation: is there a new use? Lamp three, data minimisation: is it too much?",
       r"*Purpose limitation* and *data minimisation*",
       *lamp(1, .1), *lamp(2, .55), (.7, pip("nod")))
V.line("Lamp four, accuracy: is it wrong? Lamp five, storage limitation: is it for ever? Lamp six, integrity and confidentiality: is it unprotected?",
       r"*Accuracy*, *storage limitation*, *integrity and confidentiality*",
       *lamp(3, .1), *lamp(4, .4), *lamp(5, .8))
V.line("And lamp seven, accountability: can you prove all this? The first six stand in Article five, one, a to f. Accountability has its own place: Article five, two.",
       r"*Accountability* is Art. 5(2): can you prove it?",
       *lamp(6, .08), (.42, tx("r1", "Art. 5(1)(a) to (f)", 840, 740, 76)), (.72, tx("r2", "accountability: Art. 5(2)", 840, 840, 64, "yellow")), (.9, hl("s6", dur=1.5)), (.92, pip("write")), gap=1)

V.line("Let's try it. A recruitment agency keeps the CVs of unsuccessful applicants for ever. For ever: that's lamp five, storage limitation.",
       r"“For ever” $\rightarrow$ *storage limitation*, Art. 5(1)(e)",
       *case(1, "archive", 1, "old CVs"), (.6, set_("l4", color="yellow")), (.62, hl("s4", dur=1.6)), (.78, tx("v1", "storage limitation, 5(1)(e)", 520, 725, 72, "yellow", "left")), (.85, pip("nod")),
       head=("The example", "Four short cases"))
V.line("A café has a Wi-Fi button. One click also signs you up for a partner's adverts, and nobody tells you. Not told: lamp one.",
       r"“Nobody tells you” $\rightarrow$ *transparency*, Art. 5(1)(a)",
       *case(2, "wifi", 0, "café Wi-Fi"), (.76, set_("l0", color="yellow")), (.78, hl("s0", dur=1.6)), (.86, tx("v2", "transparency, 5(1)(a)", 520, 725, 72, "yellow", "left")))
V.line("A bank says it probably checked the risks of a new tool. But it has no record. No proof: lamp seven, accountability.",
       r"“No record” $\rightarrow$ *accountability*, Art. 5(2)",
       *case(3, "landmark", 3, "bank"), (.72, set_("l6", color="yellow")), (.74, hl("s6", dur=1.6)), (.84, tx("v3", "accountability, 5(2)", 520, 725, 72, "yellow", "left")), (.9, pip("nod")), gap=.9)

V.line("Now the case where most points get lost. A shoe shop wants to know if you're married and how many children you have, before you can pay. Is that purpose limitation?",
       r"Married? Children? Is it *purpose limitation*?",
       *case(4, "shopping-bag", 2, "shoe shop"), (.45, bx("q1", "married?", 520, 650, 330, 110, 0, 52)), (.6, bx("q2", "children?", 890, 650, 330, 110, 0, 52)), (.85, set_("l1", color=4)), (.9, pip("think")),
       head=("Watch out", "New use, or too much?", 4))
V.line("No. Purpose limitation needs old data with a new job. Here nothing is used again. The shop just asks for too much. So it's data minimisation, five, one, c.",
       r"Too many questions $\rightarrow$ *data minimisation*, Art. 5(1)(c)",
       (.02, cross("s1")), (.05, set_("l1", color="dim")), (.62, set_("l2", color="yellow")), (.64, hl("s2", dur=1.6)), (.8, tx("v4", "data minimisation, 5(1)(c)", 520, 850, 64, "yellow", "left")), (.82, pip("nod")))
V.line("Compare it with a library that uses its security cameras to check how long the staff take for lunch. That's old data with a new job: purpose limitation.",
       r"Security video, used to check staff $\rightarrow$ *purpose limitation*, Art. 5(1)(b)",
       *case(5, "cctv", 4, "library camera"), (0, rm("s1")), (.02, tx("z1", "new use?", LX[1], 495, 44, "yellow")), (.35, ar("x", [450, 700], [640, 700])), (.42, ic("lu", "utensils", 750, 700, 150, 2, "staff at lunch")), (.72, set_("l1", color="yellow")), (.74, hl("z1", dur=1.6)), (.85, tx("v5", "purpose limitation", 1240, 725, 72, "yellow")), gap=1)

V.line("Back to the gym app. Income: too much. For ever: storage. Your boss: a new use. No password: security. Find the signal word, name the principle, write the article.",
       r"Signal word $\rightarrow$ principle $\rightarrow$ *article*",
       (0, clear()), (.02, add("t", "table", rows=[["Signal word", "Principle", "Article"], ["income: too much", "data minimisation", "5(1)(c)"], ["for ever", "storage limitation", "5(1)(e)"], ["boss: a new use", "purpose limitation", "5(1)(b)"], ["no password", "integrity, confidentiality", "5(1)(f)"]], x=180, y=280, size=52, rowh=110, colw=[480, 640, 260], n=1)), (.12, set_("t", n=2)), (.24, set_("t", n=3)), (.36, set_("t", n=4)), (.5, set_("t", n=5)), (.68, hl("t", col=0, dur=1)), (.8, hl("t", col=1, dur=1)), (.92, hl("t", col=2, dur=1.4)), (.94, pip("cheer")),
       head=("Remember", "Word, principle, article", 3))
V.notes(understand="Article 5 is a checklist of seven principles for every use of personal data. In a case, one signal word usually tells you which principle is meant.",
        remember=["Art. 5(1)(a) to (f): lawfulness, fairness and transparency; purpose limitation; data minimisation; accuracy; storage limitation; integrity and confidentiality.", "Art. 5(2): accountability. The controller must be able to prove compliance.", "Lawful, fair and transparent must all three be true at the same time."],
        trap="Mixing up two neighbours. **Purpose limitation**: old data, new use. **Data minimisation**: too many data from the start.",
        check=("An online shop proves nothing, but says: “We are sure that we follow the GDPR.” And its form asks for your religion before you can order. Which two principles are infringed?", "**Accountability**, Art. 5(2): the shop must be able to demonstrate compliance, being sure isn't enough. **Data minimisation**, Art. 5(1)(c): religion isn't necessary for an order."))
V.save()
