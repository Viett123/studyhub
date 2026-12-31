from dsl import *
V = Video("law-T3", topic="T3", title="The emergency exit", next="Next: Vietnam's own law", poster=1)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

V.line("Two companies send data to a country without protection. A travel agency sends your booking to a hotel in Bangkok.",
       r"One *booking* for a hotel in Bangkok",
       (.3, ic("t", "plane", 330, 340, 170, 0, "travel agency")), (.5, ic("b", "ticket", 560, 340, 110, "yellow")), (.7, move("b", x=1080)), (.6, ic("h", "hotel", 1320, 340, 170, 3, "hotel in Bangkok")), (.02, ic("g0", "globe", 820, 700, 170, "dim")), (.02, pip("wave")),
       head=("The question", "Both say: it's necessary"), gap=.4)
V.line("And a firm sends the pay of all its staff to a provider abroad, every month.",
       r"One *payroll*, every month",
       (0, rm("g0")), (.08, ic("f", "building-2", 330, 690, 170, 1, "firm")), (.25, ic("p", "banknote", 560, 690, 110, "yellow")), (.6, ic("v", "server", 1320, 690, 170, 4, "provider abroad")), (.62, move("p", x=1080)), (.8, pip("point")))
V.line("Both say: we need this for a contract. Only one of them is right. Which one?",
       r"“*Necessary* for the contract.” Who is right?",
       (.1, tx("q1", "“necessary”", 720, 360, 56)), (.15, tx("q2", "“necessary”", 720, 710, 56)), (.7, pip("think")), gap=.8)

V.line("Think of an emergency exit. It's there when something special happens. But nobody uses it every day to go to work.",
       r"An *emergency exit*, not a daily door",
       (0, clear()), (.12, ic("d", "door-open", 480, 500, 330, 3)), (.2, tx("e", "EXIT", 480, 790, 84, 3)), (.4, ic("s", "siren", 940, 400, 170, 4)), (.45, tx("s1", "something special", 1330, 420, 60, None)), (.7, ic("k", "calendar-days", 940, 660, 170, "dim")), (.75, tx("k1", "every day", 1330, 680, 60, None)), (.88, cross("k1")), (.8, pip("nod")),
       head=("The idea", "Not a daily door"))
V.line("The law calls it a derogation, Article forty-nine. It comes last. First adequacy, then a safeguard. Only if both are missing, look at this exit.",
       r"*Art. 49*: the last step, after Arts. 45 and 46",
       (0, clear()), (.4, bx("a", "1  adequacy, Art. 45", 860, 340, 960, 120, 62, "dim")), (.52, bx("b", "2  safeguard, Art. 46", 860, 520, 960, 120, 62, "dim")), (.12, bx("c", "3  derogation, Art. 49", 860, 700, 960, 120, 62, 3)), (.85, hl("c", dur=1.6)), (.6, pip("point")),
       head=("The rule", "The last of three steps"))
X = [("explicit consent", "pen-line", 0), ("contract", "file-text", 1), ("public interest", "landmark", "cyan"), ("legal claims", "gavel", 2), ("life in danger", "heart-pulse", 4), ("public register", "book-open", "yellow")]
V.line("There are only a few reasons. Explicit consent, after a warning about the risks. A contract. An important public interest. Legal claims. A life in danger. Or a public register.",
       r"Consent, contract, public interest, *claims*, life, register",
       (0, clear()), *[(f, ic(f"x{i}", X[i][1], 400 + 460*(i % 3), 370 + 300*(i//3), 170, X[i][2], X[i][0])) for i, f in enumerate([.2, .46, .54, .7, .78, .9])], (.3, pip("write")))
V.line("Two questions solve most cases. Is this transfer really necessary? And is it occasional, or does it happen again and again?",
       r"*Necessary? Occasional?*",
       (0, clear()), (.42, bx("a", "really necessary?", 860, 400, 900, 170, 90, 0)), (.65, bx("b", "only occasional?", 860, 640, 900, 170, 90, 2)), (.7, pip("point")),
       head=("The method", "Two questions"), gap=.9)

row = lambda: [(.02, add("t", "table", rows=[["", "necessary?", "occasional?"], ["hotel booking", "", ""], ["monthly payroll", "", ""]], x=230, y=320, size=62, rowh=140, colw=[480, 420, 420], n=2))]
V.line("The booking. Without your name, the hotel can't keep a room for you. So it's necessary. And it's one client, one trip. The exit is open.",
       r"Booking: necessary and occasional. *Open*",
       (0, clear()), *row(), (.4, add("a1", "mark", kind="yes", x=920, y=530, size=90, over=True)), (.7, add("a2", "mark", kind="yes", x=1340, y=530, size=90, over=True)), (.88, tx("r1", "Art. 49(1)(b): open", 890, 850, 66, 3)), (.9, pip("nod")),
       head=("The example", "The booking and the payroll"))
V.line("The payroll. People must be paid, yes. But not by a provider over there. The firm only wants to save money. That's a business choice, not a necessity.",
       r"Outsourcing is a *business choice*, not a necessity",
       (0, rm("r1")), (.02, set_("t", n=3)), (.6, add("b1", "mark", kind="no", x=920, y=670, size=90, over=True)), (.8, tx("r2", "a business choice", 890, 850, 66, 4)), (.62, pip("worried")))
V.line("And it happens every month, for all the staff. The exit stays closed. The firm needs a safeguard, such as standard clauses, or a provider in the EEA.",
       r"Every month, all staff: *closed*. Use a safeguard",
       (.2, add("b2", "mark", kind="no", x=1340, y=670, size=90, over=True)), (.45, set_("r2", text="closed: use a safeguard", color=4)), (.9, pip("nod")), gap=1)

V.line("Pip has a trick: let the staff sign a consent. But can they say no to their boss? Hardly. Consent at work is rarely free.",
       r"Consent of the staff? *Rarely free*",
       (0, clear()), (.12, ic("s", "users", 420, 470, 240, "cyan", "staff")), (.2, ic("c", "pen-line", 900, 470, 200, 0, "consent")), (.4, ic("b", "user-round-cog", 1380, 470, 220, 1, "boss")), (.7, cross("c")), (.1, pip("point")), (.72, pip("worried")), (.85, tx("t", "rarely free", 900, 770, 76, 4)),
       head=("Watch out", "Two false exits", 4))
V.line("And if a foreign court orders the data? Don't obey at once. Its order counts only with an international agreement, or if another ground of the transfer rules fits. Article forty-eight.",
       r"Foreign court order: needs an *international agreement*, Art. 48",
       (0, clear()), (.08, ic("g", "gavel", 400, 440, 240, 4, "foreign court")), (.3, tx("o", "“Send the data!”", 1100, 350, 74)), (.36, cross("o")), (.5, bx("a", "international agreement", 1100, 520, 820, 120, 62, 3)), (.72, bx("b", "or another ground", 1100, 690, 820, 120, 62, 0)), (.9, tx("n", "Art. 48", 400, 740, 72, "yellow")), (.4, pip("think")), gap=.9)
V.line("So before you use the exit, ask: is it necessary, and is it occasional? If it happens every month, take the normal door.",
       r"*Every month?* Then take the normal door",
       (0, clear()), (.05, ic("d", "door-open", 420, 480, 300, 3)), (.32, tx("a", "necessary?", 820, 420, 84, 0, "left")), (.48, tx("b", "occasional?", 820, 560, 84, 2, "left")), (.75, tx("c", "every month: SCCs + TIA", 820, 700, 64, 4, "left")), (.9, pip("cheer")),
       head=("Remember", "Not for every month", 3))
V.notes(understand="Derogations help in special situations when nothing else protects the data abroad. Whoever sends data regularly needs a real safeguard.",
        remember=["Order: adequacy (45), safeguards (46-47), derogations (49).", "Art. 49 is read narrowly: necessary and occasional. Outsourcing is a business choice, not a necessity.", "Art. 48: a foreign court order alone is no ground. It needs an international agreement, such as an MLAT, or another ground of Chapter V."],
        trap="Using the contract derogation for a monthly transfer, because “the employment contract needs it”. The payment is necessary, the provider abroad is not.",
        check=("A Spanish tourist is unconscious in a hospital in Thailand. Her doctor in Madrid sends the most important facts of her medical history. Is that allowed without SCCs?", "**Yes.** It protects her life and she can't consent: derogation **(f), vital interests, Art. 49(1)**. It is necessary and happens once. Sending her complete file from twenty years would go too far."))
V.save()
