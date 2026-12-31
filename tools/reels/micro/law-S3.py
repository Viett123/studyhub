from dsl import *
V = Video("law-S3", topic="S3", title="Pause, take away, stop, human", next="Next: sensitive data", poster=1)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

V.line("You ask a bank for a loan. Two seconds later it says no. No human ever read your form. Pip bets: that's the end of it. I bet it isn't.",
       r"The computer says *no*. Is that the end?",
       (0, ic("u", "user", 380, 430, 220, "cyan", "you")), (.06, ic("f", "file-text", 620, 430, 140, "yellow")), (.12, move("f", x=1090)), (.05, ic("b", "bot", 1350, 430, 240, 1, "bank's algorithm")), (.32, tx("n", "NO", 1350, 780, 120, 4)), (.45, ic("h", "user-round-x", 700, 720, 130, "dim")), (.48, tx("h2", "no human", 960, 740, 60, "dim")), (.02, pip("wave")), (.7, pip("nod")),
       head=("The question", "Is a computer's no final?"))
B = [("pause", "pause", 0, "Art. 18"), ("take away", "luggage", 3, "Art. 20"), ("stop", "octagon-x", 4, "Art. 21"), ("a human, please", "user-round-check", "cyan", "Art. 22")]
btn = lambda i: ic(f"b{i}", B[i][1], 330 + 380*i, 440, 230, B[i][2], B[i][0])
V.line("The GDPR gives you four buttons. Pause. Take away. Stop. And: a human, please.",
       r"Four buttons: Arts. 18, 20, 21, 22",
       (0, clear()), (.4, btn(0)), (.5, btn(1)), (.66, btn(2)), (.8, btn(3)), *[(.88 + .02*i, tx(f"a{i}", B[i][3], 330 + 380*i, 740, 60, "yellow")) for i in range(4)], (.6, pip("point")),
       head=("The idea", "Four buttons for you"), gap=.9)

V.line("Pause is called restriction. The firm may store your data, but not use them. Say you think your bill is wrong. Until that's checked, the data wait.",
       r"*Restriction*, Art. 18: store, don't use",
       (0, clear()), (.02, ic("p", "pause", 400, 480, 260, 0, "restriction")), (.24, bx("s", "store", 850, 400, 340, 120, 64, 3)), (.38, bx("u", "use", 850, 580, 340, 120, 64, 4)), (.42, cross("u")), (.56, ic("r", "receipt", 1360, 480, 230, "yellow", "your bill")), (.88, pip("nod")),
       head=("The rule", "What each button does"))
V.line("Take away is portability. You get the data you gave them, if they had them by consent or contract. In a file that a machine can read. A scanned page isn't one.",
       r"*Portability*, Art. 20: a machine-readable file",
       (0, clear()), (.02, ic("p", "luggage", 400, 480, 260, 3, "portability")), (.32, tx("c", "consent or contract", 1130, 340, 66)), (.6, bx("f", "file.csv", 940, 560, 360, 150, 66, 3)), (.68, add("ok", "mark", kind="yes", x=940, y=720, size=90)), (.8, bx("g", "scan", 1360, 560, 360, 150, 66, 4)), (.9, cross("g")), (.92, pip("worried")))
V.line("Stop is the right to object. It works against legitimate interests and public tasks. The firm must stop, unless it has compelling grounds: really strong ones.",
       r"*Object*, Art. 21(1): stop, unless *compelling grounds*",
       (0, clear()), (.02, ic("p", "octagon-x", 400, 480, 260, 4, "object")), (.36, bx("a", "legitimate interests", 1130, 360, 700, 120, 60, 0)), (.48, bx("b", "public task", 1130, 530, 700, 120, 60, 0)), (.78, tx("u", "unless: compelling grounds", 1130, 740, 64, 2)), (.6, pip("point")))

V.line("An exam case. You unsubscribe from a newsletter. It keeps coming for three months. The shop says: our sales targets are compelling grounds.",
       r"“Sales targets are *compelling grounds*.”",
       (0, clear()), (.02, ic("s", "store", 1450, 440, 230, 2, "shop")), (.12, ic("u", "user", 380, 440, 220, "cyan", "you")), (.2, tx("x", "unsubscribe", 900, 330, 62, 4)), *[(.36 + .07*i, ic(f"m{i}", "mail", 1080 - 190*i, 460, 120, "yellow")) for i in range(3)], (.76, tx("q", "“compelling grounds”", 900, 760, 76)), (.9, pip("think")),
       head=("The example", "Two cases for the exam"), gap=.8)
V.line("Wrong. For direct marketing nobody weighs anything. You say stop, and it stops, at once. So it's a violation of Article twenty-one, three.",
       r"Direct marketing: *absolute*, Art. 21(3). Violation",
       (.02, cross("q")), (.04, pip("worried")), *[(.5 + .05*i, set_(f"m{i}", color=4)) for i in range(3)], (.72, tx("v", "violates Art. 21(3)", 900, 860, 64, "yellow")), gap=1)
V.line("Case two. A job platform rejects CVs by algorithm. No human reads them, and nobody can complain.",
       r"CVs rejected *by algorithm*, no human",
       (0, clear()), (.12, ic("b", "bot", 400, 440, 240, 1, "algorithm")), (.2, ic("f", "file-user", 640, 440, 130, "yellow")), (.36, move("f", x=400, y=720)), (.42, set_("f", color=4)), (.6, pip("worried")))
V.line("Ask two things. Did a machine decide alone? Yes. Does it matter a lot to the person? Yes, it's about a job.",
       r"Art. 22: *solely* automated? *Big effect?*",
       (.16, tx("q1", "machine alone?", 780, 390, 70, None, "left")), (.42, tx("a1", "yes", 1400, 390, 70, 4, "left")), (.52, tx("q2", "big effect?", 780, 540, 70, None, "left")), (.82, tx("a2", "yes", 1400, 540, 70, 4, "left")), (.9, pip("nod")))
V.line("Then it needs an exception: necessary for a contract, a law, or explicit consent. And always safeguards: a human checks, and you can contest the decision.",
       r"An *exception*, and always *safeguards*",
       (.08, tx("q3", "exception?", 780, 690, 70, None, "left")), (.6, tx("q4", "safeguards?", 780, 840, 70, None, "left")), (.8, pip("write")))
V.line("Here there's nothing of the kind. So it's a violation of Article twenty-two.",
       r"No exception, no safeguards: *violates Art. 22*",
       (.12, add("x3", "mark", kind="no", x=1450, y=665, size=90)), (.2, add("x4", "mark", kind="no", x=1450, y=815, size=90)), (.4, hl("b", dur=1.5)), gap=1)

V.line("Now a bank says: no machine here, we only looked at a score from a credit agency. But if the score really decides, it is the automated decision. That's the SCHUFA case.",
       r"*SCHUFA*, C-634/21: the score itself can be the decision",
       (0, clear()), (.02, ic("b", "landmark", 1430, 440, 220, 1, "bank")), (.3, ic("a", "building", 400, 440, 220, 2, "credit agency")), (.26, bx("s", "score", 660, 440, 240, 110, 60, "yellow")), (.36, move("s", x=1010)), (.42, pip("think")), (.6, tx("d", "determining role?", 900, 700, 68)), (.75, tx("e", "then the score decides: Art. 22", 900, 810, 64, 4)), (.78, pip("nod")),
       head=("Watch out", "Who really decides?", 4))
V.line("So the bank's no isn't the end. Ask for a human, say your view, contest it. And for the exam: find the button first. Marketing? Then stop means stop.",
       r"Find the *button*. Marketing: *stop means stop*",
       (0, clear()), *[(.02 + .02*i, btn(i)) for i in range(4)], (.2, hl("b3", dur=2)), (.72, hl("b2", dur=2)), (.86, tx("t", "marketing: stop means stop", 900, 770, 76, "yellow")), (.9, pip("cheer")),
       head=("Remember", "Which button is it?", 3))
V.notes(understand="People can freeze their data, take them along, say stop, or ask for a human instead of a machine. Each right has its own condition, and only one of them is absolute: stop to direct marketing.",
        remember=["Restriction, Art. 18: store only. Portability, Art. 20: data you provided, consent or contract, machine-readable.", "Objection, Art. 21: compelling grounds can beat it, but never for direct marketing.", "Art. 22: solely automated + legal or similarly significant effect. Exceptions: contract, law, explicit consent, always with safeguards."],
        trap="“Our system needs time” or “our sales need it”. Neither helps against an objection to direct marketing.",
        check=("An insurer sets prices online by algorithm. It explains the main factors and lets a person check the price if you ask. Compliant or not?", "**A compliant design.** The decision is automatic, but the safeguards of **Art. 22** are there: an explanation, a human review and a way to contest. Without the human review it would fail."))
V.save()
