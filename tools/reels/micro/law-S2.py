from dsl import *
V = Video("law-S2", topic="S2", title="See it, correct it, delete it", next="Next: freeze, move, say stop", poster=1)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

V.line("Three years ago, a woman was in hospital. Now she writes: please delete my whole file. They're her data and it's her body. Must the hospital press delete?",
       r"“Please *delete* my hospital file.”",
       (0, ic("w", "user-round", 380, 450, 230, "cyan", "patient")), (.1, ic("h", "hospital", 1420, 450, 260, 0, "hospital")), (.14, ic("f", "folder-heart", 1080, 450, 180, "yellow")), (.32, ic("m", "mail", 620, 450, 130, 2)), (.4, move("m", x=860)), (.62, tx("q", "delete everything?", 900, 760, 72, 4)), (.02, pip("wave")), (.9, pip("think")),
       head=("The question", "Must they delete her file?"))

V.line("Think of a folder with your name on it. Every organisation that has your data has one. You may do three things: look inside, correct it, and ask them to delete it.",
       r"Look inside, *correct*, delete",
       (0, clear()), (.08, ic("f", "folder", 480, 520, 420, "yellow")), (.14, tx("n", "your name", 480, 560, 54, over=True)), (.6, ic("e", "eye", 1000, 330, 140, 0)), (.62, tx("e1", "Art. 15  access", 1130, 350, 62, 0, "left")), (.72, ic("p", "pencil", 1000, 530, 140, 1)), (.74, tx("p1", "Art. 16  rectification", 1130, 550, 62, 1, "left")), (.86, ic("d", "trash-2", 1000, 730, 140, 4)), (.88, tx("d1", "Art. 17  erasure", 1130, 750, 62, 4, "left")), (.4, pip("point")),
       head=("The idea", "A folder with your name"))

V.line("Looking inside means access. They must say if they have your data, give you a copy, and explain it. What for? Who gets it? How long? Where from?",
       r"*Access*, Art. 15: yes or no, a copy, an explanation",
       (0, clear()), (.08, ic("f", "folder-open", 400, 500, 300, "yellow")), (.3, bx("a", "“Yes, we have data.”", 1130, 340, 700, 120, 58, 0)), (.46, bx("b", "a copy", 1130, 510, 700, 120, 58, 0)), (.58, bx("c", "why, who, how long, source", 1130, 680, 760, 120, 54, 0)), (.75, pip("nod")),
       head=("The rule", "Art. 15 and 16: see and correct"))
V.line("A shop wants twenty-five euros for the first copy. Not allowed. The first copy is free.",
       r"€25 for the first copy? *Violates* Arts. 12(5), 15(3)",
       (0, clear("f")), (.1, ic("s", "store", 1450, 470, 230, 2, "shop")), (.2, bx("e", "€25", 960, 470, 300, 140, 90, 2)), (.5, cross("e")), (.52, pip("worried")), (.7, tx("z", "first copy: free", 960, 740, 76, 3)), gap=.8)
V.line("Correcting is called rectification. A bank has your old address and needs four months to change it, without a reason. Too slow. It has one month.",
       r"Four months for an address? *Too slow*, Art. 12(3)",
       (0, clear()), (.12, ic("b", "landmark", 400, 460, 240, 1, "bank")), (.26, bx("o", "old address", 860, 380, 440, 110, 56, "dim")), (.34, bx("n", "new address", 860, 560, 440, 110, 56, 3)), (.44, ic("c", "calendar-x-2", 1430, 460, 220, 4)), (.48, tx("m", "4 months", 1430, 740, 70, 4)), (.68, cross("m")), (.85, tx("m2", "max. 1 month", 860, 760, 70, "yellow")), (.7, pip("worried")), gap=.9)

V.line("Now deleting. It isn't a magic button. You check two things.",
       r"Deleting: *two checks*",
       (0, clear()), (.1, ic("b", "circle-power", 880, 510, 330, 4)), (.4, cross("b")), (.42, pip("worried")), (.8, tx("t2", "two checks", 880, 800, 72, "yellow")),
       head=("The method", "A ground, and no exception"))
V.line("First: is there a ground? For example, the data aren't needed any more, or you took back your consent, or the use was unlawful.",
       r"First: is there a *ground*? Art. 17(1)",
       (0, clear()), (.03, tx("h1", "1.  a ground?", 480, 310, 72, 3)), *[(f, bx(f"g{i}", v, 480, 420 + 105*i, 640, 88, 46, 3)) for i, (f, v) in enumerate([(.34, "no longer needed"), (.58, "consent withdrawn"), (.82, "used unlawfully")])], (.9, tx("mo", "+ objection, law, child online", 480, 770, 48, "dim")), (.2, pip("write")))
V.line("Second: is there an exception that protects the data? A law says they must stay. Or they're needed for public health, research, free speech, or a court case.",
       r"Second: is there an *exception*? Art. 17(3)",
       (.03, tx("h2", "2.  an exception?", 1290, 310, 72, 2)), *[(f, bx(f"x{i}", v, 1290, 420 + 105*i, 640, 88, 46, 2)) for i, (f, v) in enumerate([(.4, "a law or public task"), (.62, "public health"), (.72, "research, free speech"), (.9, "legal claims")])], (.92, pip("nod")), gap=1)

V.line("Back to the hospital. Is there a ground? She says: the treatment is over, nobody needs the file. That could be a ground.",
       r"Ground: “*no longer needed*”?",
       (0, clear()), (.03, ic("f", "folder-heart", 400, 440, 250, "yellow", "her file")), (.2, tx("a", "1.  a ground?", 760, 370, 72, None, "left")), (.75, tx("a2", "perhaps", 1300, 370, 72, 3, "left")), (.1, ic("t", "trash-2", 400, 740, 150, "dim")), (.78, pip("think")),
       head=("The example", "The hospital file"))
V.line("An exception? Yes. By law, hospitals must keep medical records for a certain time. And public health needs them. So the medical file stays.",
       r"Exception: the *law* says keep it, Art. 17(3)(b), (c)",
       (.06, tx("b", "2.  an exception?", 760, 520, 72, None, "left")), (.15, tx("b2", "yes!", 1420, 520, 72, 2, "left")), (.3, tx("b3", "law: keep records", 760, 650, 60, 2, "left")), (.62, tx("b4", "public health", 1330, 650, 60, 2, "left")), (.86, set_("t", fade=.25)), (.88, ic("l", "lock", 620, 740, 120, 2)), (.9, pip("nod")))
V.line("But they can't just stay silent. They delete what has no reason to stay, and they tell her why the rest is kept.",
       r"Refused *in part*, and they must say *why*",
       (0, clear("f")), (.4, bx("k1", "no reason to stay", 960, 380, 540, 120, 56, 4)), (.5, ic("t", "trash-2", 1430, 380, 150, 4)), (.68, bx("k2", "the law says: keep", 960, 600, 540, 120, 56, 2)), (.72, ic("l", "lock", 1430, 600, 150, 2)), (.85, tx("w", "+ they tell her why", 960, 790, 56, "yellow")), (.75, pip("point")), gap=1)

V.line("One famous case. A Spanish man wanted old news about his debts to disappear from Google. The Court of Justice said: Google must remove the link. But the newspaper could keep its article.",
       r"*Google Spain*, C-131/12: the link goes, the article stays",
       (0, clear()), (.2, ic("n", "newspaper", 1380, 450, 260, 0, "newspaper")), (.42, ic("g", "search", 420, 450, 240, 2, "search engine")), (.44, add("a", "arrow", **{"from": [600, 450], "to": [1190, 450]}, color="yellow", width=10)), (.7, cross("a")), (.72, tx("x", "link removed", 895, 360, 60, 4)), (.9, tx("s", "article stays", 1380, 760, 66, 3)), (.72, pip("wow")),
       head=("Watch out", "The link, not the article", 4))
V.line("So nobody can promise you: we always delete. For every request to delete, write three things: the ground, the exception, and the reason they give.",
       r"*Ground, exception, reason*",
       (0, clear()), (.03, ic("f", "folder-check", 420, 520, 330, "yellow")), (.62, tx("a", "1.  the ground, 17(1)", 800, 400, 72, 3, "left")), (.72, tx("b", "2.  the exception, 17(3)", 800, 550, 72, 2, "left")), (.84, tx("c", "3.  tell the person why", 800, 700, 72, "yellow", "left")), (.9, pip("cheer")),
       head=("Remember", "No magic delete button", 3))
V.notes(understand="People may look into their data, have mistakes corrected, and ask for deletion. Deletion needs a ground from the list, and it fails where an exception protects the data.",
        remember=["Access, Art. 15: confirmation, a copy (the first one is free), and information. Rectification, Art. 16: without undue delay.", "Erasure, Art. 17(1): a ground such as no longer necessary, consent withdrawn, objection, unlawful processing.", "Exceptions, Art. 17(3): free expression, legal obligation or public task, public health, archiving and research, legal claims."],
        trap="“I want it deleted, so it must be deleted.” Without a ground there's no erasure, and with an exception the data stay, even if there is a ground.",
        check=("A former customer withdraws her consent to marketing and wants all her data deleted. The shop must keep invoices for tax law. What must it do?", "Delete the **marketing data** (consent withdrawn, Art. 17(1)(b)), **keep the invoices** only as long as the law requires (Art. 17(3)(b)), and tell her why."))
V.save()
