from dsl import *
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=64, c="ink", al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, color=c, align=al, **k)
bx = lambda id, v, x, y, w, h=110, c=0, s=54, **k: add(id, "box", x=x, y=y, w=w, h=h, value=v, color=c, size=s, **k)
yes = lambda id, x, y, s=90: add(id, "mark", kind="yes", x=x, y=y, size=s)
no = lambda id, x, y, s=90: add(id, "mark", kind="no", x=x, y=y, size=s)
ar = lambda id, a, b, c="dim", **k: add(id, "arrow", **{"from": a, "to": b}, color=c, width=8, **k)
V = Video("law-W2", topic="W2", title="What law is like, and what it does", next="Next: law and the state", poster=3)
V.line("There's a new traffic sign: drive carefully enough. One driver goes thirty, another goes eighty. The police stop both. And both say: but I was careful enough!",
       r"A new sign: “*Drive carefully enough*”",
       (0, bx("s", "drive carefully enough", 560, 270, 800, 140, "yellow", 66)), (.02, pip("wave")), (.3, ic("c1", "car", 300, 580, 190, 0, "30")), (.34, move("c1", x=620, y=580)), (.42, ic("c2", "car", 1000, 580, 190, 4, "80")), (.46, move("c2", x=1480, y=580)), (.85, pip("think")),
       head=("The question", "What's wrong with this sign?"))
V.line("The rule falls apart. Nobody can know before the trip what's allowed. So change the sign to fifty. Now it's clear: thirty is fine, eighty isn't.",
       r"“50” is a rule that *everybody can check*",
       (.05, cross("s")), (.45, rm("s")), (.46, bx("n", "50", 860, 260, 200, 170, 4, 110)), (.68, yes("y", 620, 805, 110)), (.85, no("x", 1480, 805, 110)), (.7, pip("nod")), gap=.8)

V.line("That's one of four things that make law special. It has a difficult name: strict formal determinism. It only means: precise words, so you can plan.",
       r"*Strict formal determinism*: precise words, so you can plan",
       (0, clear()), (.3, tx("f", "strict formal determinism", 960, 420, 96, "yellow")), (.66, bx("a", "precise words", 330, 560, 540, 140, 0, 64)), (.74, ar("r", [890, 630], [1030, 630])), (.8, bx("b", "you can plan", 1050, 560, 540, 140, 3, 64)), (.7, pip("point")),
       head=("The idea", "Precise words"))
V.line("Here are all four. Universality: it applies to everyone, again and again, in the whole country.",
       r"*Universality*: for everyone, everywhere",
       (0, clear()), (.05, add("t", "table", rows=[["Characteristic", "It answers"], ["universality", "For whom? Everyone"], ["general obligation", "May I refuse? No"], ["formal determinism", "What exactly? See the text"], ["state guarantee", "Who backs it? The state"]], x=180, y=290, size=56, rowh=112, colw=[600, 820], n=1)), (.15, set_("t", n=2)), (.4, hl("t", row=1, dur=2)), (.4, pip("point")),
       head=("The rule", "Four characteristics"))
V.line("General obligation: it's compulsory. You can't say: no thanks, I'm not in the mood for taxes.",
       r"*General obligation*: compulsory, nobody can refuse",
       (.03, set_("t", n=3)), (.1, hl("t", row=2, dur=2)), (.6, pip("wow")))
V.line("Formal determinism: the text says exactly what you must do. And state guarantee: the state explains, persuades, and in the end it can force you.",
       r"*Formal*: exact text. *State guarantee*: up to force",
       (.03, set_("t", n=4)), (.08, hl("t", row=3, dur=1.8)), (.5, set_("t", n=5)), (.55, hl("t", row=4, dur=2)), (.7, pip("nod")), gap=.9)

V.line("That's what law is like. Now, what does it do? It has five jobs. It orders relations between people. It protects rights. It educates. It organises the state. And it settles disputes.",
       r"*Five roles*: adjust, protect, educate, organise, settle",
       (0, clear()), (.32, ic("i0", "users", 260, 480, 180, 0, "adjust relations")), (.48, ic("i1", "shield", 610, 480, 180, 3, "protect")), (.58, ic("i2", "graduation-cap", 960, 480, 180, 1, "educate")), (.68, ic("i3", "landmark", 1310, 480, 180, 2, "organise the state")), (.84, ic("i4", "gavel", 1650, 480, 180, 4, "settle disputes")), (.4, pip("write")),
       head=("The method", "Five jobs of law"), gap=.9)

V.line("The exam gives you a situation, and you name the job. One: a court ends a fight about a contract. Which icon? The hammer: dispute resolution.",
       r"A court ends a fight: *dispute resolution*",
       (.32, tx("c1", "court ends a contract fight", 860, 760, 70)), (.6, *[hl("i4", dur=1.8)]), (.7, move("i4", x=1650, y=400)), (.85, tx("r1", "dispute resolution", 860, 850, 64, "yellow")), (.75, pip("nod")),
       head=("The example", "Name the job"))
V.line("Two: a law guarantees that you may start a business. That's the shield, protection.",
       r"Freedom of business: *protection*",
       (0, rm("c1", "r1")), (.01, move("i4", x=1650, y=480)), (.1, tx("c2", "you may start a business", 860, 760, 70)), (.65, move("i1", x=610, y=400)), (.8, tx("r2", "protection", 860, 850, 64, "yellow")))
V.line("Three: a campaign explains a new traffic rule. Nobody is punished here, people learn something. Education.",
       r"A campaign explains a rule: *education*",
       (0, rm("c2", "r2")), (.01, move("i1", x=610, y=480)), (.1, tx("c3", "campaign explains a rule", 860, 760, 70)), (.7, move("i2", x=960, y=400)), (.85, tx("r3", "education", 860, 850, 64, "yellow")), (.8, pip("nod")))
V.line("Four: the Constitution sets up the Government. That builds the state itself: state organisation and administration.",
       r"Constitution sets up the Government: *state organisation*",
       (0, rm("c3", "r3")), (.01, move("i2", x=960, y=480)), (.08, tx("c4", "Constitution sets up the Government", 860, 760, 70)), (.5, move("i3", x=1310, y=400)), (.75, tx("r4", "state organisation, administration", 860, 850, 64, "yellow")), (.8, pip("write")), gap=1)

V.line("Don't mix up the two lists. A characteristic says what law is like. A role says what law does. Protection is something law does, so it's a role.",
       r"*Is like*: characteristic. *Does*: role",
       (0, clear()), (.2, bx("a", "characteristic", 200, 330, 620, 140, 0, 64)), (.28, tx("a1", "what law IS like", 510, 570, 66)), (.48, bx("b", "role", 1000, 330, 620, 140, 3, 64)), (.54, tx("b1", "what law DOES", 1310, 570, 66)), (.68, bx("p", "protection", 660, 680, 420, 110, "yellow", 56)), (.82, move("p", x=1100, y=640)), (.4, pip("worried")),
       head=("Watch out", "Two lists, two questions", 4))
V.line("So remember the traffic sign. It's for everyone, you must follow it, the number is exact, and the state stands behind it. Four characteristics in one little sign.",
       r"For *everyone*, *compulsory*, *exact*, backed by the *state*",
       (0, clear()), (.05, bx("n", "50", 230, 400, 300, 250, 4, 160)), (.22, tx("a", "universality", 760, 350, 76, "ink", "left")), (.38, tx("b", "general obligation", 760, 480, 76, "ink", "left")), (.52, tx("c", "strict formal determinism", 760, 610, 76, "ink", "left")), (.68, tx("d", "state guarantee", 760, 740, 76, "ink", "left")), (.85, pip("cheer")),
       head=("Remember", "One sign, four characteristics", 3))
V.notes(understand="Law applies to everyone, binds everyone, says exactly what it wants, and the state stands behind it. That is why people and firms can plan with it.",
        remember=["Four characteristics (U-G-F-S): universality, general obligation, strict formal determinism, state guarantee.", "Five roles: adjusting social relations, protection, education, state organisation and administration, dispute resolution.", "Strict formal determinism is about form: precise wording makes law predictable."],
        trap="Mixing the two lists. A characteristic says what law is like, a role says what law does.",
        check=("A new law says: “Every company must report a data breach within 72 hours.” Which characteristic do you see in “every company”, and which in “within 72 hours”?", "“Every company”: **universality**. “Within 72 hours”: **strict formal determinism**, because the exact number tells everybody what to do."))
V.save()
