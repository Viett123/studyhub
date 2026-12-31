from dsl import *
V = Video("law-K2", topic="K2", title="What data reveal", next="Next: complain or go to court", poster=1)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

V.line("Three harmless things. You like a post by a political party. You order a cream from an online pharmacy. And a list shows the name of an official's husband. What do they really tell?",
       r"A *Like*, an *order*, a *name*: harmless?",
       (0, ic("a", "thumbs-up", 380, 420, 200, 0, "a Like")), (.34, ic("b", "shopping-bag", 900, 420, 200, 3, "a pharmacy order")), (.62, ic("c", "id-card", 1420, 420, 200, 2, "a partner's name")), (.02, pip("wave")), (.9, pip("think")),
       head=("The question", "What do three small things tell?"))
V.line("Hold each one in front of a lamp and look at its shadow. The Like shows a political opinion. The cream shows a health problem. The name can show sexual orientation.",
       r"Small object, *big shadow*",
       (.02, ic("l", "lamp", 1700, 330, 130, "yellow")), *[(f, add(f"s{i}", "shape", kind="ellipse", x=380 + 520*i, y=700, rx=225, ry=85, fill=.14, color="dim")) for i, f in enumerate([.34, .55, .76])], *[(f, tx(f"t{i}", v, 380 + 520*i, 720, 54, c, over=True)) for i, (f, v, c) in enumerate([(.42, "politics", 0), (.62, "health", 3), (.88, "orientation", 2)])], (.3, pip("point")),
       head=("The idea", "Small object, big shadow"), gap=.9)

V.line("The Court of Justice looks at the shadow. If data can reveal a special category indirectly, they count as special category data. Then Article nine applies.",
       r"*Indirectly* revealing is enough: Art. 9 (C-184/20)",
       (0, clear()), (.05, ic("j", "gavel", 380, 480, 240, "yellow", "Court of Justice")), (.3, bx("a", "data", 860, 360, 380, 120, 64, 0)), (.42, add("ar", "arrow", **{"from": [860, 440], "to": [860, 590]}, color="dim", width=8)), (.44, tx("ar2", "can reveal", 890, 535, 52, "dim", "left")), (.52, bx("b", "special category", 860, 660, 520, 120, 60, 4)), (.84, tx("c", "Art. 9", 1370, 685, 90, "yellow")), (.8, pip("nod")),
       head=("The rule", "The shadow counts"))
V.line("A bank guesses your ethnic origin from your surname and your birthplace, and lowers your score. It never asked for your origin. But it used the shadow.",
       r"Inferred *ethnic origin*: special category",
       (0, clear()), (.02, ic("b", "landmark", 1440, 440, 220, 1, "bank")), (.18, bx("n", "surname", 380, 360, 420, 110, 58, 0)), (.36, bx("p", "birthplace", 380, 540, 420, 110, 58, 0)), (.42, add("ar", "arrow", **{"from": [620, 450], "to": [760, 450]}, color="dim", width=8)), (.12, bx("e", "origin", 950, 450, 340, 130, 66, 4)), (.55, tx("s", "score ↓", 1440, 740, 70, 4)), (.88, hl("e", dur=1.6)), (.8, pip("worried")), gap=.9)

V.line("Now the famous case. Meta collected which other websites its users visit, for example political sites. You went there yourself, one could say. So you made it public.",
       r"“You *made it public* yourself.” Meta, C-252/21",
       (0, clear()), (.02, ic("u", "user", 380, 440, 220, "cyan", "user")), (.36, ic("w", "globe", 900, 440, 220, 0, "political site")), (.4, ic("m", "mouse-pointer-click", 580, 440, 110, "yellow")), (.45, move("m", x=730)), (.14, ic("me", "eye", 1440, 440, 220, 1, "Meta")), (.86, tx("q", "“made public”", 900, 760, 80)), (.9, pip("think")),
       head=("The example", "The visit and the medicine"))
V.line("Exception e in Article nine, two, really says that: data the person has manifestly made public.",
       r"Art. 9(2)(e): *manifestly* made public",
       (0, clear()), (.02, tx("q", "“made public”?", 880, 620, 100)), (.4, tx("t", "Art. 9(2)(e): manifestly made public", 900, 320, 66, "yellow")), (.7, pip("think")))
V.line("But did you stand on a stage and tell everybody? No. You only clicked.",
       r"On a stage, or *only a click*?",
       (0, rm("q")), (.2, ic("s", "mic-vocal", 520, 520, 220, 3, "tells everybody")), (.55, add("ok", "mark", kind="yes", x=520, y=770, size=110)), (.76, ic("c", "mouse-pointer-click", 1250, 520, 220, 4, "only clicks")), (.95, add("no", "mark", kind="no", x=1250, y=770, size=110)), (.9, pip("worried")))
V.line("So the Court said: visiting a site doesn't make your data public. It needs a deliberate choice, like an actor who tells her religion in a TV interview.",
       r"Needs a *deliberate choice* to make it public",
       (.1, hl("c", dur=1.5)), (.45, tx("d", "deliberate choice", 880, 545, 56, "yellow")), (.6, hl("s", dur=1.8)), (.75, pip("nod")), gap=1)
V.line("Next, the pharmacy. It sells medicine online that only pharmacies may sell, but without a prescription. No prescription, so no health data?",
       r"No prescription, so *no health data*?",
       (0, clear()), (.06, ic("p", "pill", 380, 450, 240, 3, "online pharmacy")), (.24, add("o", "table", rows=[["order", ""], ["name", "customer 7"], ["address", "Oak Street 3"], ["medicine", "skin cream"]], x=720, y=310, size=50, rowh=88, colw=[330, 430], n=4)), (.72, tx("q", "just a shopping list?", 1090, 780, 66)), (.8, pip("think")))
V.line("Wrong again. The order can reveal something about the customer's health. So it's health data, and the pharmacy needs an exception, for example explicit consent.",
       r"Order data are *health data*, C-21/23",
       (.02, cross("q")), (.04, pip("worried")), (.2, set_("o", mark=[[3, 1]], color=4)), (.48, tx("h", "health data, Art. 9", 380, 780, 58, 4)), (.85, pip("nod")), gap=1)

V.line("One case is different. Penalty points for bad driving. They aren't in the eight drawers. They're data about criminal offences, so Article ten.",
       r"Penalty points: *Art. 10*, C-439/19",
       (0, clear()), (.1, ic("c", "car", 400, 460, 250, 0, "driver")), (.2, tx("p", "+ 3 points", 830, 480, 84, "yellow")), (.45, tx("n", "Art. 9", 1370, 400, 84)), (.5, cross("n")), (.88, tx("t", "Art. 10", 1370, 580, 100, 3)), (.6, pip("point")),
       head=("Watch out", "Traffic points are not Art. 9", 4))
V.line("So don't ask what the data are called. Ask what somebody can conclude from them.",
       r"Ask: what can somebody *conclude* from it?",
       (0, clear()), (.03, ic("a", "thumbs-up", 420, 380, 200, 0)), (.1, add("s", "shape", kind="ellipse", x=420, y=640, rx=260, ry=100, fill=.14, color="dim")), (.14, tx("sp", "politics", 420, 660, 60, 0, over=True)), (.6, tx("q1", "what can I conclude?", 800, 400, 68, None, "left")), (.7, pip("point")),
       head=("Remember", "Look at the shadow", 3))
V.line("If the shadow falls into one of the eight drawers, Article nine applies. Then look for an exception.",
       r"In one of the *eight drawers*? Then Art. 9",
       (.3, tx("q2", "one of the eight?", 800, 550, 68, 4, "left")), (.85, tx("q3", "which exception?", 800, 700, 68, 2, "left")), (.9, pip("cheer")))
V.notes(understand="It doesn't matter what a piece of data is called. If somebody can conclude health, politics, religion or orientation from it, the strict rules of Art. 9 apply.",
        remember=["C-184/20: data that indirectly reveal a special category are special category data.", "C-252/21, Meta: visiting a site or clicking does not make data manifestly public, Art. 9(2)(e). It needs a deliberate choice.", "C-21/23: online orders of pharmacy-only medicines are health data. C-439/19: penalty points fall under Art. 10."],
        trap="“You clicked on it yourself, so it's public.” Using a website isn't a statement to the public.",
        check=("A music app sees that a user listens to prayers every Friday. It puts the user into the group “religious” and sells the group to advertisers. Allowed?", "**No.** The app **infers a religious belief**, a special category (C-184/20). Listening isn't a deliberate choice to make it public (C-252/21), and no other exception of Art. 9(2) fits. It would need explicit consent."))
V.save()
