from dsl import *
V = Video("law-E1", topic="E1", title="Complain or go to court", next="Next: who pays for the damage?", poster=1)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

V.line("A firm puts a woman's private data online by mistake. She complains to the data protection authority. One month passes. Two. Three. Four. No answer. Is she stuck?",
       r"*Four months* of silence. Is she stuck?",
       (0, ic("w", "user-round", 360, 420, 220, "cyan", "the woman")), (.24, ic("a", "landmark", 1450, 420, 230, 1, "authority")), (.26, ic("m", "mail", 600, 420, 130, "yellow")), (.34, move("m", x=1220)), *[(.46 + .08*i, ic(f"c{i}", "calendar", 480 + 280*i, 730, 150, [0, 0, 0, 4][i])) for i in range(4)], (.02, pip("wave")), (.85, pip("think")),
       head=("The question", "Nobody answers. What now?"))
road = lambda: [(.05, add("r0", "line", pts=[[180, 540], [560, 540]], color="dim", width=14)), (.3, add("r1", "line", pts=[[560, 540], [820, 360], [1180, 360]], color=1, width=14)), (.5, add("r2", "line", pts=[[560, 540], [820, 730], [1180, 730]], color=2, width=14))]
V.line("Think of a road that splits. One way leads to the authority. The other way leads to a court, against the firm itself. And she may walk both ways at the same time.",
       r"Two ways, *at the same time*",
       (0, clear()), (.02, ic("w", "user-round", 260, 420, 150, "cyan")), *road(), (.36, ic("a", "landmark", 1360, 360, 200, 1, "authority")), (.56, ic("k", "gavel", 1360, 720, 200, 2, "court, against the firm")), (.8, ic("w1", "footprints", 960, 290, 90, "cyan")), (.84, ic("w2", "footprints", 960, 660, 90, "cyan")), (.85, pip("point")),
       head=("The idea", "A road that splits"), gap=.9)

V.line("Way one: the complaint, Article seventy-seven. It's free. She chooses the place: where she lives, where she works, or where the breach happened.",
       r"*Complaint*, Art. 77: free, she chooses the place",
       (0, clear()), (.05, ic("a", "landmark", 380, 480, 250, 1, "complaint")), (.36, tx("f", "free", 380, 760, 72, 3)), (.62, bx("p1", "where she lives", 1130, 340, 660, 120, 60, 0)), (.74, bx("p2", "where she works", 1130, 510, 660, 120, 60, 0)), (.86, bx("p3", "where it happened", 1130, 680, 660, 120, 60, 0)), (.5, pip("nod")),
       head=("The rule", "Way one and way two"))
V.line("The authority has three months to deal with it, or at least to tell her something. After that, she can take the authority itself to court. Article seventy-eight, two.",
       r"Three months without news: *sue the authority*, Art. 78(2)",
       (0, clear()), *[(.1 + .06*i, ic(f"c{i}", "calendar", 330 + 260*i, 400, 170, 0)) for i in range(3)], (.42, ic("c3", "calendar-x-2", 1110, 400, 170, 4)), (.44, tx("s", "no news", 1110, 580, 60, 4)), (.62, ic("a", "landmark", 1480, 400, 200, 1, "authority")), (.68, ic("g", "gavel", 1480, 690, 150, 2)), (.85, tx("r", "Art. 78(2)", 720, 740, 84, "yellow")), (.7, pip("point")))
V.line("Way two: she sues the firm, Article seventy-nine. Either where the firm has an establishment, or where she lives.",
       r"*Court*, Art. 79: where the firm is, or where *she lives*",
       (0, clear()), (.05, ic("g", "gavel", 380, 480, 250, 2, "court")), (.55, bx("p1", "where the firm is", 1130, 400, 660, 130, 60, 2)), (.82, bx("p2", "where she lives", 1130, 600, 660, 130, 60, 2)), (.4, tx("r", "Art. 79", 380, 760, 72, "yellow")), (.88, pip("nod")), gap=.9)

V.line("Pip thinks there's an order: first the authority, then the court. So he puts up a barrier.",
       r"“*First* the authority, *then* the court”?",
       (0, clear()), (.02, ic("w", "user-round", 260, 420, 150, "cyan")), *[(f, a) for f, a in road()], (.35, ic("a", "landmark", 1360, 360, 200, 1, "authority")), (.55, ic("k", "gavel", 1360, 720, 200, 2, "court")), (.86, ic("bar", "construction", 1000, 730, 180, 4, over=True)), (.88, pip("nod")),
       head=("Watch out", "There is no order", 4))
V.line("The Court of Justice takes it away. Both ways are independent and open at the same time.",
       r"Independent and *in parallel*, C-132/21",
       (.12, cross("bar")), (.2, rm("bar")), (.22, pip("wow")), (.6, set_("r1", color=3)), (.65, set_("r2", color=3)))
V.line("So after four silent months she can sue the authority, and also the firm.",
       r"She can sue *the authority and the firm*",
       (.45, hl("a", dur=1.6)), (.55, tx("ea", "78(2)", 960, 330, 60, "yellow")), (.8, hl("k", dur=1.6)), (.85, tx("ek", "79", 960, 700, 60, "yellow")), (.9, pip("nod")), gap=1)

V.line("Now an exam case. A woman lives in Austria. The Italian tax authority makes a mistake with her data while it works out her Italian tax. Where can she sue it?",
       r"She lives in *Austria*, the tax authority is in *Italy*",
       (0, clear()), (.12, ic("w", "house", 400, 430, 220, "cyan", "Austria")), (.32, ic("i", "landmark", 1400, 430, 230, 1, "Italian tax authority")), (.5, ic("d", "file-warning", 1100, 430, 130, "yellow")), (.86, tx("q", "sue where?", 900, 760, 80, "yellow")), (.9, pip("think")),
       head=("The example", "Austria or Italy?"))
V.line("Where she lives, says way two. But here's an exception. The controller is a public authority, and it uses its public powers: it sets taxes. Then only its own courts decide.",
       r"Exception, Art. 79(2): a public authority using *public powers*",
       (.08, tx("a", "Austria?", 400, 700, 72, "cyan")), (.36, set_("q", text="public powers", color=1)), (.62, hl("i", dur=1.5)), (.82, cross("a")), (.86, tx("b", "only Italy", 1400, 700, 72, 3)), (.4, pip("write")))
V.line("So she must go to an Italian court. With a normal firm, she could have stayed at home.",
       r"Only *Italian* courts. A firm: also at home",
       (.3, hl("b", dur=1.8)), (.55, pip("nod")), (.7, tx("n", "a normal firm: also Austria", 900, 850, 58, "dim")), gap=1)

V.line("Does a complaint always end with a fine? No. If there's a breach, the authority must act, but it chooses the measure.",
       r"The authority must *act*, but it *chooses* how (C-768/21)",
       (0, clear()), (.02, ic("a", "landmark", 400, 470, 240, 1, "authority")), (.3, tx("f", "always a fine", 1130, 360, 72)), (.38, cross("f")), (.6, bx("m", "must act", 1130, 520, 560, 120, 62, 3)), (.84, bx("c", "chooses the measure", 1130, 690, 680, 120, 60, 0)), (.42, pip("worried")),
       head=("The method", "What the authority must do"))
V.line("Two ways, no order. For a case, write who she goes against, the article, and the place. And always check: is it a public authority with public powers?",
       r"*Against whom, which article, which place*",
       (0, clear()), (.02, ic("s", "signpost", 400, 500, 320, "yellow")), (.32, tx("a", "authority silent: 78(2)", 780, 420, 66, 1, "left")), (.24, tx("z", "complaint: 77", 780, 300, 66, 1, "left")), (.42, tx("b", "the firm: 79", 780, 540, 66, 2, "left")), (.78, tx("c", "public powers? its own courts", 780, 680, 62, 4, "left")), (.9, pip("cheer")),
       head=("Remember", "Two ways, no order", 3))
V.notes(understand="Somebody whose data were misused can complain to an authority and go to court. The two ways don't wait for each other.",
        remember=["Complaint, Art. 77: free, where you live, work, or where the breach happened. No news within three months: action against the authority, Art. 78(2).", "Court action against the controller, Art. 79: at its establishment or at your home. Exception: a public authority using public powers, only its own courts.", "Both ways in parallel: C-132/21. The authority must act but chooses the measure: C-768/21."],
        trap="“First complain, then sue.” There is no such order. Complaint and lawsuit are independent.",
        check=("A man lives in Spain and works in Portugal. A shop with its only establishment in France loses his data. Where can he complain, and where can he sue the shop?", "Complain, **Art. 77**: in **Spain** (home), **Portugal** (work) or **France** (place of the infringement). Sue the shop, **Art. 79**: in **France** (establishment) or **Spain** (home). Portugal is only possible for the complaint."))
V.save()
