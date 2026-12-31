from dsl import *
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=64, c="ink", al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, color=c, align=al, **k)
bx = lambda id, v, x, y, w, h=110, c=0, s=54, **k: add(id, "box", x=x, y=y, w=w, h=h, value=v, color=c, size=s, **k)
yes = lambda id, x, y, s=90: add(id, "mark", kind="yes", x=x, y=y, size=s)
no = lambda id, x, y, s=90: add(id, "mark", kind="no", x=x, y=y, size=s)
ar = lambda id, a, b, c="dim", **k: add(id, "arrow", **{"from": a, "to": b}, color=c, width=8, **k)
V = Video("law-W3", topic="W3", title="What may the state do?", next="Next: law for technology firms", poster=3)
V.line("A ministry wants to put everybody's tax data on the internet. It searches all the laws, and it finds none that forbids this. So may it press the button?",
       r"No law forbids it. *May the ministry publish your tax data?*",
       (0, ic("m", "landmark", 380, 440, 240, 0, "ministry")), (.02, pip("wave")), (.12, bx("d", "tax data", 215, 660, 330, 110, "yellow", 56)), (.25, ic("w", "globe", 1500, 440, 240, 4, "internet")), (.45, ic("s", "search", 940, 420, 190, "dim")), (.65, tx("n", "nothing forbids it", 940, 610, 64)), (.9, pip("think")),
       head=("The question", "Not forbidden, so allowed?"))
V.line("For you, this argument works. No law forbids a crown on the bus, so you can wear one. But a ministry isn't you. It has power over millions of people.",
       r"For *you*, “not forbidden” is enough",
       (0, clear()), (.08, ic("u", "user", 420, 520, 270, 3, "you")), (.25, ic("h", "crown", 420, 325, 150, "yellow", over=True)), (.42, yes("y", 740, 500, 130)), (.6, ic("m", "landmark", 1320, 520, 290, 4, "ministry")), (.72, pip("worried")), gap=.8)

V.line("Think of two gates. Your gate stands open. It only closes when a law says: this is forbidden.",
       r"Your gate is *open*",
       (0, clear()), (.12, ic("g1", "door-open", 480, 460, 330, 3, "you")), (.55, tx("a", "closed only by a prohibition", 480, 754, 54)), (.6, pip("point")),
       head=("The idea", "Two gates"))
V.line("The gate of the state is closed. It only opens when a law says: this is permitted.",
       r"The state's gate is *closed*",
       (.08, ic("g2", "door-closed", 1290, 460, 330, 4, "the state")), (.5, tx("b", "opened only by a permission", 1290, 754, 54)), (.7, pip("nod")))
V.line("In the words of the exam: state agencies may do only what the law permits. Citizens may do everything the law does not prohibit. Learn this sentence by heart.",
       r"State: only what law *permits*. Citizens: all it does *not prohibit*",
       (0, rm("a", "b")), (.18, hl("g2", dur=2)), (.3, tx("b", "only what is permitted", 1290, 754, 60, "yellow")), (.52, hl("g1", dur=2)), (.6, tx("a", "all that isn't prohibited", 480, 754, 60, "yellow")), (.8, pip("write")),
       head=("The rule", "The sentence for the exam"), gap=1)
V.line("Why so strict? The state makes the law and enforces it. In return, the law builds the state, gives it powers, and sets limits. That's called the rule of law.",
       r"The state makes law, and *law limits the state*",
       (0, clear()), (.1, ic("s", "landmark", 400, 510, 270, 0, "state")), (.12, ic("l", "scale", 1420, 510, 270, "yellow", "law")), (.18, ar("r1", [610, 420], [1210, 420])), (.22, tx("t1", "makes and enforces", 910, 380, 56)), (.5, ar("r2", [1210, 600], [610, 600], "yellow")), (.6, tx("t2", "powers and limits", 910, 700, 56, "yellow")), (.8, pip("nod")))
V.line("Vietnam's Constitution of twenty thirteen says it in Article two: a socialist rule-of-law state of the People, by the People and for the People.",
       r"Constitution 2013, Art. 2: *socialist rule-of-law state*",
       (0, clear()), (.08, ic("b", "book-open", 960, 350, 220, "yellow", "Constitution 2013, Art. 2")), (.55, bx("p1", "of the People", 180, 600, 460, 130, 0, 58)), (.7, bx("p2", "by the People", 700, 600, 460, 130, 1, 58)), (.85, bx("p3", "for the People", 1220, 600, 410, 130, 3, 50)), (.5, pip("point")), gap=.9)

V.line("In a case, take two steps. First: who acts? A state body or a private person?",
       r"Step 1: *Who acts?*",
       (0, clear()), (.35, bx("q", "Who acts?", 660, 270, 600, 130, "yellow", 68)), (.55, ar("a", [800, 420], [520, 520])), (.58, bx("s", "state", 280, 530, 460, 120, 4, 60)), (.78, ar("b", [1120, 420], [1330, 520])), (.8, bx("p", "private", 1140, 530, 460, 120, 3, 60)), (.85, pip("write")),
       head=("The method", "Who acts?"))
V.line("Second: for the state, search for a permission. For a private person, search for a prohibition.",
       r"Step 2: search for a *permission* or a *prohibition*",
       (.15, hl("s", dur=1.4)), (.38, tx("s1", "a permission?", 510, 760, 70)), (.6, hl("p", dur=1.4)), (.85, tx("p1", "a prohibition?", 1370, 745, 70)), (.88, pip("nod")), gap=.9)

V.line("Back to the ministry. Who acts? A state body. So its gate is closed. Now search for a law that permits publishing tax data.",
       r"The ministry is a *state body*: gate closed",
       (0, clear()), (.05, ic("m", "landmark", 330, 440, 230, 0, "ministry")), (.2, tx("k", "state body", 330, 720, 64, 4)), (.42, ic("g", "door-closed", 960, 460, 330, 4)), (.02, ic("w", "globe", 1560, 440, 230, "dim", "internet")), (.7, ic("s", "search", 960, 770, 130, "yellow")), (.75, pip("think")),
       head=("The example", "The ministry and the tax data"))
V.line("There's none. Nobody forbids it, but nobody permits it either. So the gate stays closed. The ministry may not publish the data.",
       r"No permission: the ministry *may not publish*",
       (.05, no("n", 960, 770, 120)), (.05, rm("s", "k")), (.25, bx("d", "tax data", 180, 700, 300, 90, "yellow", 48)), (.4, move("d", x=560, y=640)), (.6, move("d", x=400, y=700)), (.8, tx("v", "may not publish", 1330, 780, 64, "yellow")), (.85, pip("write")), gap=1)

V.line("And a private gym that wants your fingerprint? Its gate is open at first. But look for a prohibition. Data protection law restricts this. So open doesn't mean no rules.",
       r"Private gym: open gate, but *data protection law* restricts it",
       (0, clear()), (.05, ic("g", "dumbbell", 330, 450, 230, 2, "private gym")), (.25, ic("d", "door-open", 940, 460, 320, 3)), (.52, ic("s", "search", 940, 760, 130, "yellow")), (.68, ic("l", "shield-alert", 1500, 450, 230, 4, "data protection law")), (.8, set_("d", color="yellow")), (.75, pip("worried")),
       head=("Watch out", "Open doesn't mean no rules", 4))
V.line("So never write for a public authority: it isn't forbidden, so it's allowed. Ask who acts. The state needs a permission. You need no permission, only no prohibition.",
       r"State: *permission* needed. You: *no prohibition* is enough",
       (0, clear()), (.05, ic("g2", "door-closed", 480, 420, 270, 4, "the state")), (.5, tx("a", "needs a permission", 480, 730, 68, "yellow")), (.1, ic("g1", "door-open", 1340, 420, 270, 3, "you")), (.8, tx("b", "no prohibition is enough", 1280, 730, 68, "yellow")), (.85, pip("cheer")),
       head=("Remember", "Two gates", 3))
V.notes(understand="The state has power over people, so it needs a law for each step. Citizens are free, so only a law can stop them.",
        remember=["Agencies may do only what the law permits; citizens may do everything the law does not prohibit.", "Constitution 2013, Art. 2: a socialist rule-of-law state of the People, by the People and for the People.", "Four principles: constitutional supremacy; separation, coordination and control of powers; human rights; independent judiciary."],
        trap="Using the citizens' rule for an authority: “No law forbids it, so the ministry may do it.”",
        check=("A city wants to follow all phones in the centre to plan its buses. No law permits it and no law forbids it. May the city do it? May you go to the centre and count the buses?", "**The city: no.** It is a state body and needs a law that permits it. **You: yes.** You are a citizen, and no law prohibits counting buses."))
V.save()
