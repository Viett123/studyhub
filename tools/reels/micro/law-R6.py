from dsl import *
V = Video("law-R6", topic="R6", title="A basis is not enough", next="Next: the right to be informed", poster=2)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

V.line("A recruiter buys a pile of CVs from a stranger. She writes to everybody on it and offers them jobs. Job seekers like offers, she thinks. So nobody will complain.",
       r"She buys CVs and *writes to everybody*",
       (0, ic("r", "user-round", 960, 430, 220, "cyan", "recruiter")), (.03, ic("s", "hat-glasses", 330, 430, 220, 4, "stranger")), (.12, ic("cv", "files", 560, 430, 150, "yellow")), (.2, move("cv", x=750)), (.38, ic("p", "users", 1530, 430, 220, 0, "candidates")), (.42, ic("m", "mail", 1130, 430, 120, 2)), (.5, move("m", x=1330)), (.65, tx("t", "“They want jobs anyway.”", 900, 760, 66)), (.02, pip("wave")), (.8, pip("nod")),
       head=("The question", "Can she use these CVs?"))
V.line("But where did he get them? He copied them from a portal behind a password. That's a crime. And she never asked.",
       r"Copied from a *protected portal*: a crime",
       (0, rm("p", "m", "t")), (.05, move("cv", x=560)), (.3, ic("po", "server", 1530, 430, 220, 1, "portal")), (.42, ic("lo", "lock", 1290, 430, 110, "yellow")), (.62, tx("c", "a crime", 330, 760, 72, 4)), (.82, tx("n", "never checked", 960, 760, 72, 4)), (.65, pip("worried")), gap=.9)

gates = lambda: [(.12, ic("g1", "fence", 600, 440, 260, 0)), (.3, tx("t1", "1.  a basis, Art. 6", 600, 740, 60, 0)), (.55, ic("g2", "fence", 1330, 440, 260, 1)), (.72, tx("t2", "2.  no other law broken", 1330, 740, 60, 1))]
V.line("The word lawful means two gates. Gate one: there's a basis from Article six. Gate two: no other law is broken. You need both. That's Article five, one, a.",
       r"*Lawful*, Art. 5(1)(a) = basis *and* no other law broken",
       (0, clear()), (.02, ic("cv", "files", 260, 440, 170, "yellow")), *gates(), (.8, pip("point")), (.85, tx("ar", "Art. 5(1)(a)", 950, 850, 56, "yellow")),
       head=("The idea", "Two gates, not one"), gap=.8)
V.line("Say she finds a nice basis for gate one. It doesn't help. Data from a crime stop at gate two.",
       r"Stolen data *stop at gate two*",
       (.05, move("cv", x=970)), (.55, add("x", "mark", kind="no", x=1330, y=440, size=200, over=True)), (.6, hl("t2", dur=1.6)), (.62, pip("worried")), gap=.9)

G = [("crime", "skull", 4), ("broken secret", "message-circle-warning", 2), ("copyright", "copyright", 0), ("contract", "file-signature", 1), ("beyond powers", "badge-alert", "yellow"), ("sector rules", "factory", 3), ("human rights", "scale", "cyan")]
P = [(350, 380), (750, 380), (1150, 380), (1550, 380), (550, 690), (950, 690), (1350, 690)]
cell = lambda i: ic(f"s{i}", G[i][1], *P[i], 180, G[i][2], G[i][0])
V.line("Seven things can close gate two. A crime. A broken secret, like a doctor who gossips about a patient. Copyright. A contract that forbids it.",
       r"Crime, *broken secret*, copyright, contract",
       (0, clear()), (.24, cell(0)), (.36, cell(1)), (.76, cell(2)), (.86, cell(3)), (.4, pip("write")),
       head=("The rule", "Seven ways to be unlawful"))
V.line("An official who goes beyond his powers. Special rules for one industry. And human rights, when the state watches everybody without a reason.",
       r"Beyond powers, sector rules, *human rights*",
       (.04, cell(4)), (.36, cell(5)), (.58, cell(6)), (.8, pip("nod")), gap=1)

line = lambda: [(.02, add("ln", "line", pts=[[260, 620], [1640, 620]], color="dim", width=9)), (.04, tx("a", "two years ago", 400, 710, 52, "dim")), (.06, tx("b", "today", 1250, 710, 52, "dim"))]
V.line("An exam case. For two years a shop sent newsletters to people whose box was already ticked. After a complaint it says: from today we use legitimate interests. So the past is fine too.",
       r"“From today: *legitimate interests*. So the past is fine.”",
       (0, clear()), *line(), *[(.16 + .05*i, ic(f"m{i}", "mail", 400 + 210*i, 530, 130, 0)) for i in range(4)], (.66, ic("st", "stamp", 1250, 480, 200, 3)), (.86, move("st", x=720, y=370, s=1)), (.9, pip("think")),
       head=("The example", "The stamp that comes too late"), gap=.8)
V.line("Look at the rule. Each mail is judged at the time it was sent. A box that's already ticked was never consent. So these mails were unlawful, and they stay unlawful.",
       r"Judged *at the time* of processing: unlawful",
       (.04, move("st", x=1250, y=480)), *[(.4 + .06*i, set_(f"m{i}", color=4)) for i in range(4)], (.66, tx("u", "unlawful", 715, 380, 80, 4)), (.7, pip("worried")))
V.line("A stamp from today can't travel back. And the shop can't simply swap its failed consent for a new basis.",
       r"*No cure* afterwards, no simple swap",
       (.05, add("w", "arrow", **{"from": [1130, 440], "to": [940, 370]}, color="yellow", width=8)), (.25, cross("w")), (.55, tx("sw", "consent → new basis", 960, 830, 64)), (.85, cross("sw")), (.88, pip("nod")), gap=1)

V.line("What can the subscribers do? Ask for erasure: delete my data. Article seventeen, one, d. Or for restriction: keep them, but don't use them. Article eighteen, one, b.",
       r"*Erasure* Art. 17(1)(d) or *restriction* Art. 18(1)(b)",
       (0, clear()), (.02, tx("q", "What can the subscribers do?", 855, 290, 56, "dim")), (.2, ic("e", "trash-2", 480, 430, 230, 4, "erasure")), (.38, tx("e2", "Art. 17(1)(d)", 480, 740, 68, "yellow")), (.56, ic("r", "snowflake", 1230, 430, 230, 0, "restriction")), (.8, tx("r2", "Art. 18(1)(b)", 1230, 740, 68, "yellow")), (.1, pip("point")),
       head=("The method", "Delete it, or freeze it"))
V.line("Why would anybody keep unlawful data? Because they're evidence. If you go to court, deleted data can't prove anything.",
       r"Freeze it when you need *evidence*",
       (.35, ic("g", "gavel", 1530, 430, 170, "yellow")), (.4, hl("r2", dur=2)), (.42, pip("nod")), gap=.9)
V.line("Don't promise them money too fast. Compensation isn't automatic. It needs real damage, and a link to the breach.",
       r"Compensation (Art. 82) is *not automatic*",
       (0, clear()), (.08, ic("c", "banknote", 480, 460, 260, 3)), (.45, tx("c1", "“automatic”", 480, 760, 68)), (.52, cross("c1")), (.68, bx("d", "damage", 1230, 400, 460, 120, 62, 2)), (.84, bx("l", "link to the breach", 1230, 590, 560, 120, 60, 1)), (.5, pip("worried")),
       head=("Watch out", "Money is not automatic", 4))
V.line("And the recruiter? She's stopped at gate two, and the candidates can have their CVs deleted. In the exam, check both gates, at the time of the processing.",
       r"*Both gates*, at the time of processing",
       (0, clear()), (.03, ic("cv", "files", 380, 480, 200, "yellow")), (.1, add("x", "mark", kind="no", x=640, y=480, size=130)), (.35, ic("tr", "trash-2", 380, 750, 130, 4)), (.62, tx("a", "1.  a basis, Art. 6?", 860, 440, 72, 0, "left")), (.68, tx("b", "2.  no other law broken?", 860, 580, 72, 1, "left")), (.85, tx("c", "at that time!", 860, 720, 72, "yellow", "left")), (.9, pip("cheer")),
       head=("Remember", "Check both gates", 3))
V.notes(understand="“Lawful” asks two questions: is there a basis from Art. 6, and is every other law respected? Both are answered for the moment when the data were processed.",
        remember=["Art. 5(1)(a): a basis and no breach of another law (crime, confidence, powers, copyright, contract, sector rules, human rights).", "A basis found later doesn't cure the past. The controller chooses its basis before it starts (Art. 5(2)).", "Unlawful processing: erasure, Art. 17(1)(d), or restriction, Art. 18(1)(b)."],
        trap="“We have a legitimate interest now, so everything is fine.” At most, a new basis covers the time from then on, and only if it really fits.",
        check=("A nurse tells her friends which singer was treated in her hospital. The hospital says: “We had a basis for treating the patient's data.” Is the disclosure lawful?", "**No.** The basis covers the treatment, not the gossip. Telling friends is a **breach of confidence**, so gate two is closed: Art. 5(1)(a) is violated. And there was no basis for this disclosure either."))
V.save()
