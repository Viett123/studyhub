from dsl import *
V = Video("law-R5", topic="R5", title="Six keys: the lawful bases", next="Next: when a basis is not enough", poster=2)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

V.line("You buy a laptop online. The shop needs your address. One manager says: always ask for consent. Another one bets: here you don't ask at all. Who's right?",
       r"The shop needs your address. *Ask for consent, or not?*",
       (0, ic("u", "user", 380, 420, 220, "cyan", "you")), (.04, ic("lap", "laptop", 1440, 420, 240, 2, "laptop")), (.14, bx("ad", "address", 640, 420, 250, 90, 46, "yellow")), (.2, move("ad", x=1010)), (.36, bx("m1", "“Always ask!”", 560, 740, 500, 110, 54, 0)), (.66, bx("m2", "“Don't ask here.”", 1170, 740, 560, 110, 54, 2)), (.02, pip("wave")), (.92, pip("think")),
       head=("The question", "Is consent always the best?"))
V.line("Try it. The shop asks: may we use your address? You say no. Now nobody can deliver your laptop. The question made no sense.",
       r"You say no, and *nothing can be delivered*",
       (0, rm("m1", "m2", "ad")), (.15, bx("q", "May we?", 900, 340, 300, 100, 52, 0)), (.38, bx("no", "No.", 900, 500, 300, 100, 56, 4)), (.5, ic("tr", "truck", 900, 730, 190, "dim")), (.62, cross("tr")), (.66, pip("worried")), gap=.9)

V.line("Think of your data behind a locked door. The law has six keys. A company needs at least one that fits. Otherwise the door stays shut.",
       r"Six keys. *At least one* must fit",
       (0, clear()), (.08, ic("d", "door-closed-locked", 420, 540, 380, "cyan")), *[(.26 + .03*i, ic(f"k{i}", "key-round", 890 + 300*(i % 3), 420 + 230*(i//3), 170, c)) for i, c in enumerate([0, 2, 1, 4, 3, "yellow"])], (.6, move("k1", x=700, y=560, s=.7)), (.62, pip("nod")), (.72, set_("d", color=3)),
       head=("The idea", "One key must fit"))

rows = [["Art. 6(1)", "The key fits when ..."], ["(a) consent", "you have a real choice"], ["(b) contract", "the deal can't work without it"], ["(c) legal obligation", "a law says: you must"], ["(d) vital interests", "a life is in danger"], ["(e) public task", "the law gives this job, often to the state"], ["(f) legitimate interests", "a good reason, weighed against rights"]]
V.line("They're in Article six, one. Consent: you have a real choice. Contract: the deal can't work without the data. Legal obligation: a law says, you must.",
       r"Consent, contract, *legal obligation*",
       (0, clear()), (.06, add("t", "table", rows=rows, x=130, y=250, size=46, rowh=84, colw=[560, 940], n=1)), (.2, set_("t", n=2)), (.44, set_("t", n=3)), (.74, set_("t", n=4)), (.1, pip("write")),
       head=("The rule", "Article 6(1), six bases"))
V.line("Vital interests: a life is in danger. Public task: the law gives this job. And legitimate interests: a good reason, weighed against your rights.",
       r"Vital interests, public task, *legitimate interests*",
       (.02, set_("t", n=5)), (.34, set_("t", n=6)), (.62, set_("t", n=7)), (.85, hl("t", row=6, dur=1.6)), (.9, pip("nod")), gap=1)

V.line("In the exam, one word gives the key away. A runner has collapsed. Paramedics read his medical card. The clue is: collapsed. His life is in danger. Vital interests.",
       r"“Collapsed” $\to$ *vital interests*, Art. 6(1)(d)",
       (0, clear()), (.22, ic("r", "heart-pulse", 420, 470, 240, 4, "runner")), (.36, ic("c", "id-card", 800, 470, 190, "cyan", "medical card")), (.02, ic("L", "lock", 1310, 470, 240, "dim")), (.54, tx("w", "“collapsed”", 610, 760, 76, "yellow")), (.86, set_("L", name="lock-open", color=3)), (.88, tx("v", "vital interests", 1310, 760, 72, 3)), (.56, pip("point")),
       head=("The example", "Find the clue word"), gap=.9)
V.line("A city council handles parking permits under a city ordinance, a local law. A public body with a job from the law: public task.",
       r"“Council” + “ordinance” $\to$ *public task*, Art. 6(1)(e)",
       (0, clear()), (.08, ic("r", "landmark", 420, 470, 240, 1, "city council")), (.02, ic("L", "lock", 1310, 470, 240, "dim")), (.24, ic("c", "square-parking", 800, 470, 190, "cyan", "permits")), (.36, tx("w", "“city ordinance”", 610, 760, 76, "yellow")), (.9, set_("L", color=3)), (.9, tx("v", "public task", 1310, 760, 72, 3)), (.92, pip("nod")), gap=.9)
V.line("A supermarket puts cameras at the tills. It weighs the privacy of its staff and limits the angles. Pip says: just ask the staff!",
       r"Cameras at the tills: just *ask the staff?*",
       (0, clear()), (.12, ic("r", "cctv", 420, 450, 240, 0, "supermarket")), (.36, ic("c", "users", 840, 450, 210, "cyan", "staff")), (.44, tx("w", "“weighs”, “limits”", 610, 770, 76, "yellow")), (.78, bx("q", "consent?", 1310, 450, 420, 120, 64, 0)), (.8, pip("point")), gap=.8)
V.line("But who says no to the boss? A yes under pressure isn't free, so it doesn't count. The clue words are weighs and limits: legitimate interests.",
       r"Not free. “Weighs” $\to$ *legitimate interests*, Art. 6(1)(f)",
       (.3, cross("q")), (.32, pip("worried")), (.66, hl("w", dur=1.8)), (.86, tx("v", "legitimate interests", 1320, 745, 70, 3)), (.88, pip("nod")), gap=1)

V.line("Valid consent is freely given, specific, informed and unambiguous. So: you can say no, it's for one purpose, you know what happens, and you did something to say yes.",
       r"Art. 4(11): *free, specific, informed, unambiguous*",
       (0, clear()), *[(f, add(f"b{i}", "box", x=230, y=250 + 145*i, w=560, h=115, value=v, size=56, color=c)) for i, (f, v, c) in enumerate([(.18, "freely given", 0), (.24, "specific", 1), (.28, "informed", 2), (.34, "unambiguous", 3)])],
       *[(f, tx(f"e{i}", v, 850, 327 + 145*i, 54, None, "left")) for i, (f, v) in enumerate([(.5, "you can say no"), (.6, "one purpose"), (.68, "you know what happens"), (.8, "you do something")])], (.5, pip("write")),
       head=("The method", "Four tests for a real yes"))
V.line("A box that's already ticked? Not valid, you did nothing. That's the case Planet forty-nine. And taking your yes back must be as easy as giving it.",
       r"Pre-ticked box: *invalid* (Planet49, C-673/17)",
       (0, clear()), (.02, ic("b", "square-check", 540, 460, 250, "yellow")), (.27, cross("b")), (.3, pip("worried")), (.45, tx("p", "Planet49", 540, 760, 70, "yellow")), (.6, ic("y", "toggle-right", 1100, 460, 220, 3, "yes")), (.72, ic("n", "toggle-left", 1430, 460, 220, 0, "no")), (.82, tx("eq", "equally easy, Art. 7(3)", 1265, 760, 60)), gap=.9)

V.line("Public authorities can't use legitimate interests for their tasks. And a private firm can't take public task just because its project sounds nice. The law must give the task.",
       r"Authority: *no (f)*. Private firm without a mandate: *no (e)*",
       (0, clear()), (.12, ic("a", "landmark", 420, 380, 200, 1, "public authority")), (.26, tx("a2", "legitimate interests", 1060, 400, 76)), (.36, cross("a2")), (.52, ic("f", "building-2", 420, 700, 200, 2, "private firm")), (.6, tx("f2", "public task", 1060, 720, 76)), (.72, cross("f2")), (.75, pip("worried")),
       head=("Watch out", "Keys for special hands", 4))
V.line("And the laptop? No address, no delivery, so the key is contract. Find the clue word, then choose the key. Take consent only if a no would really be okay.",
       r"*Clue word first*, then the key",
       (0, clear()), (.04, ic("l", "laptop", 420, 420, 230, 2, "laptop")), (.24, ic("k", "key-round", 800, 420, 150, 2)), (.3, tx("c", "contract, Art. 6(1)(b)", 1260, 440, 64, 3)), (.5, tx("s1", "1.  find the clue word", 330, 690, 70, None, "left")), (.62, tx("s2", "2.  choose the key", 330, 810, 70, None, "left")), (.88, pip("cheer")),
       head=("Remember", "Clue word, then key", 3))
V.notes(understand="Nobody may use personal data without a reason that the law accepts. There are six such reasons, and the facts of the case show which one fits.",
        remember=["Art. 6(1): consent (a), contract (b), legal obligation (c), vital interests (d), public task (e), legitimate interests (f). At least one must apply.", "Valid consent: freely given, specific, informed, unambiguous (Art. 4(11)). Withdrawing is as easy as giving (Art. 7(3)).", "Legitimate interests: a real interest, necessary, and balanced against the person's rights. Not for public authorities performing their tasks."],
        trap="Choosing consent because the case says “nobody was asked”. First check whether a law, a contract, an emergency, a public task or a balanced interest already covers it.",
        check=("A company must send its employees' wage data to the tax office because tax law requires it. One employee says: “I never agreed.” Is the company acting lawfully?", "**Yes.** The basis is **legal obligation, Art. 6(1)(c)**. The clue words are “tax law requires”. Consent isn't needed, so the missing agreement changes nothing."))
V.save()
