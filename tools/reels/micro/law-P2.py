from dsl import *
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=64, c="ink", al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, color=c, align=al, **k)
bx = lambda id, v, x, y, w, h=110, c=0, s=54, **k: add(id, "box", x=x, y=y, w=w, h=h, value=v, color=c, size=s, **k)
yes = lambda id, x, y, s=90: add(id, "mark", kind="yes", x=x, y=y, size=s)
no = lambda id, x, y, s=90: add(id, "mark", kind="no", x=x, y=y, size=s)
ar = lambda id, a, b, c="dim", **k: add(id, "arrow", **{"from": a, "to": b}, color=c, width=8, **k)
V = Video("law-P2", topic="P2", title="Who must follow the GDPR?", next="Next: what is personal data?", poster=2)
eu = lambda t=0: [(t, add("eu", "shape", kind="rect", x=1310, y=530, w=760, h=520, fill=.08, dash=True, color=0)), (t + .01, tx("eul", "EU", 1000, 345, 64, 0))]
V.line("A running app from the United States. It has no office in Europe, and no server in Europe. A user in Spain starts it, and the app follows every step. Does European law care?",
       r"A US app, *no office in the EU*, a user in Spain",
       *eu(0), (.04, ic("us", "building-2", 420, 480, 240, 2, "US company")), (.02, pip("wave")), (.52, ic("u", "person-running", 1320, 500, 230, "cyan", "user in Spain")), (.66, bx("d", "every step", 1160, 670, 320, 100, "yellow", 48)), (.74, move("d", x=260, y=670)), (.9, pip("think")),
       head=("The question", "Does EU law reach this far?"))
V.line("Many people look at the office. It's in America, so the pin goes there, and the GDPR doesn't apply. That's the classic mistake.",
       r"“No office in the EU, *so no GDPR*”",
       (.0, rm("d")), (.2, ic("pin", "map-pin", 420, 290, 130, "yellow")), (.5, tx("w", "“no GDPR”", 420, 740, 76)), (.75, cross("w")), (.78, pip("worried")), gap=.7)
V.line("Look at the person instead. The person is in the EU, so the pin goes here. The GDPR follows people in the EU, not the address of the company.",
       r"The GDPR follows *people in the EU*",
       (0, rm("w")), (.25, move("pin", x=1320, y=310)), (.45, hl("u", dur=2)), (.6, set_("u", color=3)), (.75, pip("nod")),
       head=("The idea", "Put the pin on the person"), gap=.9)

V.line("There are two ways into the GDPR. Way one: the organisation is established in the EU. Then it applies, even if the data sit on a server in Singapore.",
       r"Way 1: *established in the EU*, wherever the data are",
       (0, clear()), *eu(.01), (.35, ic("o", "building-2", 1310, 480, 230, 3, "firm in the EU")), (.66, ic("s", "server", 420, 480, 210, "dim", "server in Singapore")), (.72, ar("a", [1130, 480], [590, 480], "yellow")), (.85, tx("y", "GDPR applies", 1310, 730, 72, "yellow")), (.4, pip("point")),
       head=("The rule", "Two ways into the GDPR"))
V.line("Way two, Article three, two: the organisation is outside. But it offers goods or services to people in the EU, or it monitors their behaviour there.",
       r"Way 2, Art. 3(2): *offers* to people in the EU, or *monitors* them",
       (0, clear()), *eu(.01), (.06, ic("o", "building-2", 420, 440, 210, 2, "firm outside")), (.2, ic("u", "users", 1420, 480, 230, "cyan", "people in the EU")), (.45, ic("sh", "shopping-cart", 420, 720, 140, 3)), (.52, move("sh", x=1130, y=460)), (.55, tx("t1", "offers", 1130, 585, 48, 3)), (.72, ic("ey", "eye", 420, 720, 140, 4)), (.78, move("ey", x=1130, y=670)), (.82, tx("t2", "monitors", 1130, 775, 48, 4)), (.6, pip("write")))
V.line("Notice the words: in the EU. Nobody asks for a passport. A tourist from Japan who is in Spain counts too.",
       r"*In* the EU. The passport doesn't matter",
       (0, rm("sh", "ey", "t1", "t2")), (.1, hl("eul", dur=1.6)), (.35, ic("p", "id-card", 1090, 490, 150, "dim")), (.46, no("px", 1090, 490, 150)), (.85, pip("nod")), gap=.9)

V.line("Now an exam question with four cases. One: a French bakery and its customer list. Established in the EU, so yes.",
       r"French bakery: *yes*, established in the EU",
       (0, clear()), (.1, add("t", "table", rows=[["Case", "GDPR?", "Why"], ["French bakery, customers", "yes", "established in the EU"], ["US app, users in Spain", "yes", "monitors behaviour"], ["private phone contacts", "no", "household"], ["police investigation", "no", "Law Enforcement Directive"]], x=110, y=290, size=50, rowh=112, colw=[650, 190, 680], n=1)), (.4, set_("t", n=2)), (.85, hl("t", cell=[1, 1], dur=1.6)), (.4, pip("point")),
       head=("The example", "Four cases, yes or no?"))
V.line("Two: our American app that tracks users in Spain. It monitors their behaviour in the EU, so yes again.",
       r"US app: *yes*, it monitors behaviour in the EU",
       (.1, set_("t", n=3)), (.82, hl("t", cell=[2, 1], dur=1.6)), (.85, pip("nod")))
V.line("Three: a woman in Berlin has private contacts in her phone. She's in the EU, so yes? No. Purely personal things, like your contacts or a family album, are outside. That's the household exemption.",
       r"Private contacts: *no*, household exemption",
       (.08, set_("t", n=4)), (.42, hl("t", row=3, dur=2)), (.45, pip("worried")), (.88, hl("t", cell=[3, 2], dur=1.6)))
V.line("Four: a police database for criminal investigations. No. The police have their own rules, the Law Enforcement Directive. National security is outside too.",
       r"Police: *no*, they have the Law Enforcement Directive",
       (.08, set_("t", n=5)), (.4, hl("t", cell=[4, 1], dur=1.4)), (.65, hl("t", cell=[4, 2], dur=1.8)), (.7, pip("write")), gap=1)

V.line("One trap is left. A school in Ho Chi Minh City sells online courses, in euros, to students in Germany. That's an offer to people in the EU, so yes.",
       r"Courses in euros for Germany: *GDPR applies*",
       (0, clear()), *eu(.01), (.12, ic("sc", "school", 420, 480, 230, 2, "Ho Chi Minh City")), (.35, bx("c", "course, in euros", 180, 700, 480, 100, "yellow", 48)), (.55, move("c", x=1070, y=660)), (.5, ic("st", "graduation-cap", 1310, 450, 210, "cyan", "students in Germany")), (.9, hl("c", dur=1.5)), (.6, pip("point")),
       head=("Watch out", "Is the EU really the target?", 4))
V.line("But if it only serves students in Vietnam, and one European signs up by chance? Then it isn't targeting the EU. So no.",
       r"One European by chance: *not targeting* the EU",
       (.1, rm("c", "st")), (.12, ic("vn", "users", 420, 740, 170, 3)), (.4, ic("on", "user", 1310, 480, 200, "dim", "one, by chance")), (.72, tx("n", "not targeting", 1310, 720, 72, 4)), (.8, pip("nod")), gap=1)

V.line("Is the firm in the EU? If not, does it offer something to people in the EU, or monitor them? Then the GDPR applies, unless it's household, police or national security.",
       r"In the EU? *Offers? Monitors?* Then the GDPR applies",
       (0, clear()), (.02, ic("pin", "map-pin", 330, 480, 280, "yellow")), (.05, tx("q1", "1.  firm in the EU?", 640, 340, 76, "ink", "left")), (.32, tx("q2", "2.  offers to people in the EU?", 640, 470, 76, "ink", "left")), (.5, tx("q3", "3.  monitors them?", 640, 600, 76, "ink", "left")), (.75, tx("q4", "not: household, police, security", 640, 750, 64, 4, "left")), (.92, pip("cheer")),
       head=("Remember", "Look for the people", 3))
V.notes(understand="The GDPR protects people in the EU. So a company far away must follow it too, if it aims at them or watches what they do.",
        remember=["Established in the EU: the GDPR applies, wherever the processing happens.", "Not established: Art. 3(2), offering goods or services to people in the EU, or monitoring their behaviour there.", "Outside: purely personal or household activity, police and criminal justice (Law Enforcement Directive), national security."],
        trap="“The company has no office and no server in the EU, so the GDPR doesn't apply.” Ask where the people are and whether the company targets or monitors them.",
        check=("A shop in Canada has a website in French with prices in euros and delivery to Lyon and Lille. It has no office in Europe. Does the GDPR apply?", "**Yes, Art. 3(2).** Prices in euros and delivery to French cities show that it offers goods to people in the EU. The missing office doesn't matter."))
V.save()
