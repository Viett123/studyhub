from dsl import *
V = Video("law-T2", topic="T2", title="Signed, but not finished", next="Next: the emergency exit", poster=1)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

V.line("Two companies sign a perfect contract. Your data will be safe with us, it says. A week later, the secret service of that country knocks at the door and copies everything.",
       r"A perfect contract. Then the *secret service* comes",
       (0, ic("a", "building-2", 340, 420, 210, 0, "company in the EU")), (.05, ic("b", "building", 1180, 420, 210, 2, "company abroad")), (.12, ic("c", "file-signature", 760, 420, 190, 3, "contract")), (.5, ic("s", "hat-glasses", 1540, 420, 180, 4, "secret service")), (.8, ic("d", "database", 1180, 730, 130, "yellow")), (.84, move("d", x=1500)), (.02, pip("wave")), (.86, pip("worried")),
       head=("The question", "What can a contract stop?"))
V.line("And the contract? It can't stop that. A contract binds only those who signed it. The state never signed.",
       r"It binds *the two firms*, not the state",
       (.02, set_("c", color="dim")), (.3, bx("x", "bound", 760, 730, 300, 100, 58, 3)), (.45, hl("a", dur=1.4)), (.5, hl("b", dur=1.4)), (.75, tx("n", "not bound", 1500, 640, 56, 4)), (.78, pip("nod")), gap=.9)

V.line("Think of a contract as a fence with a hole. The hole is the law of the other country. So you need the fence, but you also check the hole.",
       r"The fence has a hole: the *law of the country*",
       (0, clear()), *[(.1 + .04*i, ic(f"f{i}", "fence", 330 + 250*i + (260 if i > 1 else 0), 480, 230, 0)) for i in range(4)], (.38, add("h", "shape", kind="ellipse", x=835, y=480, rx=135, ry=130, fill=.12, dash=True, color=4)), (.45, tx("h1", "law of the country", 835, 740, 66, 4)), (.85, ic("m", "search", 835, 480, 130, "yellow", over=True)), (.6, pip("point")),
       head=("The idea", "A fence with a hole"))

V.line("The fence is called standard contractual clauses. The European Commission wrote them, for countries without adequacy. Both sides sign, and no authority has to approve.",
       r"*SCCs*, Art. 46(2)(c): written by the Commission",
       (0, clear()), (.12, ic("c", "file-signature", 420, 480, 270, 0, "SCCs")), (.32, bx("a", "written by the Commission", 1160, 340, 860, 120, 60, 0)), (.65, bx("b", "both parties sign", 1160, 510, 860, 120, 60, 0)), (.82, bx("d", "no permit needed", 1160, 680, 860, 120, 60, 3)), (.4, pip("write")),
       head=("The rule", "Fence plus check"))
V.line("There are four modules. You choose by the roles. Controller to controller, controller to processor, processor to processor, or processor to controller.",
       r"Four modules: only the *roles* decide",
       (0, clear()), (.02, add("t", "table", rows=[["Module", "From", "To"], ["1", "controller", "controller"], ["2", "controller", "processor"], ["3", "processor", "processor"], ["4", "processor", "controller"]], x=300, y=270, size=56, rowh=105, colw=[260, 460, 460], n=1)), (.38, set_("t", n=2)), (.54, set_("t", n=3)), (.7, set_("t", n=4)), (.86, set_("t", n=5)), (.88, pip("nod")))
V.line("Then you check the hole. That's the transfer impact assessment, T I A. Does the law over there let the company keep its promises?",
       r"*TIA*: check law and practice abroad",
       (0, clear()), (.12, tx("t", "TIA (Schrems II, C-311/18)", 860, 310, 72, "yellow")), (.36, ic("s", "search", 380, 540, 220, "yellow", "check law and practice")), (.5, pip("point")))
V.line("If not, add protection, like encryption. If nothing helps, you must stop.",
       r"Add *measures*, or stop the transfer",
       (.15, ic("e", "lock-keyhole", 900, 540, 220, 3, "add protection")), (.7, ic("x", "octagon-x", 1400, 540, 220, 4, "or stop")), (.8, pip("nod")), gap=.9)

V.line("An exam case. A parent company in Hamburg sends the payroll of its staff to its subsidiary in Hanoi, every month. Is that a transfer? Yes. One group is no exception.",
       r"Hamburg to Hanoi, *every month*: a transfer",
       (0, clear()), (.14, ic("a", "building-2", 360, 400, 220, 0, "parent, Hamburg")), (.4, ic("b", "building", 1360, 400, 220, 2, "subsidiary, Hanoi")), (.28, ic("p", "banknote", 580, 400, 130, "yellow", "payroll")), (.46, move("p", x=1110)), (.76, tx("q", "transfer?  yes", 940, 690, 72, 3)), (.8, pip("nod")),
       head=("The example", "The payroll for Hanoi"))
V.line("Does Vietnam have an adequacy decision? No. So they sign the clauses. Pip puts a stamp on it: finished! Is it?",
       r"No adequacy, so *SCCs*. “Finished!”",
       (.1, tx("q2", "adequacy?  no", 940, 780, 72, 4)), (.5, ic("c", "file-signature", 300, 740, 170, 0)), (.75, ic("st", "stamp", 560, 740, 150, 3)), (.76, pip("cheer")), (.95, pip("think")))
V.line("Not yet. The company must first check the law and practice in Vietnam. Only clauses plus check, and measures if needed, are enough.",
       r"Not finished: SCCs *plus TIA*",
       (.02, cross("st")), (.04, pip("worried")), (.3, rm("q", "q2")), (.35, ic("s", "search", 860, 740, 170, "yellow")), (.4, tx("s1", "law and practice", 1230, 760, 62, "yellow")), (.75, hl("c", dur=1.4)), (.8, hl("s", dur=1.4)), gap=1)

V.line("A real case shows the price. TikTok's staff in China could open European data. The company hadn't checked Chinese law properly. The fine: five hundred and thirty million euros.",
       r"TikTok, Irish DPC 2025: *€530 million*",
       (0, clear()), (.14, ic("s", "users", 380, 440, 220, 2, "staff in China")), (.3, ic("e", "database", 1060, 440, 200, 0, "European data")), (.34, add("l", "arrow", **{"from": [540, 440], "to": [920, 440]}, color="yellow", width=9)), (.6, tx("n", "law not checked properly", 720, 700, 62, 4)), (.82, tx("f", "€530 million", 1400, 700, 80, "yellow")), (.85, pip("wow")),
       head=("Watch out", "Signing is not checking", 4))
V.line("And don't cut new holes. A company adds: we protect the data only if it's commercially reasonable. That contradicts the clauses.",
       r"Extra terms must not *contradict* the clauses",
       (0, clear()), (.02, ic("c", "file-signature", 380, 500, 260, 0)), (.18, ic("sc", "scissors", 640, 500, 150, 4)), (.4, tx("a", "“only if commercially", 1150, 440, 68)), (.5, tx("b", "reasonable”", 1150, 540, 68)), (.85, cross("a")), (.88, cross("b")), (.88, pip("worried")))
V.line("So a signature is only half of the job. Clauses bind the companies, the check looks at the state. In the exam, always write both.",
       r"*SCCs + TIA*: always write both",
       (0, clear()), (.1, ic("c", "file-signature", 420, 430, 240, 0, "binds the companies")), (.3, tx("p", "+", 840, 460, 140)), (.42, ic("s", "search", 1260, 430, 240, "yellow", "looks at the state")), (.75, tx("t", "SCCs + TIA", 840, 770, 100, 3)), (.88, pip("cheer")),
       head=("Remember", "Always write both", 3))
V.notes(understand="A contract protects data against the people who signed it. The foreign state didn't sign, so the exporter has to look at its laws too, and add protection where needed.",
        remember=["SCCs, Art. 46(2)(c): text of the Commission, four modules by role, signed by both, no permit. Extra terms must not contradict them.", "Since Schrems II (C-311/18): SCCs plus a transfer impact assessment, plus measures if needed. If nothing helps, suspend the transfer.", "BCRs, Art. 47: rules for transfers inside one group, approved by the lead authority."],
        trap="“We signed the clauses, so we are safe.” The clauses don't bind the foreign state. The check of its law and practice is missing.",
        check=("A French firm hires a call centre in India. Which module of the SCCs, and what else is needed?", "**Module 2**: controller to processor. India has no adequacy decision, so the firm also needs a **transfer impact assessment** of Indian law and practice, and extra **measures** such as encryption if the check shows a problem."))
V.save()
