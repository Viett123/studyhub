from dsl import *
V = Video("law-D2", topic="D2", title="Score the risk, twice", next="Next: is it a transfer?", poster=1)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

assert 3*4 == 12
V.line("You look out of the window. Dark clouds, and you're wearing your only good shoes. So you take an umbrella. You've just done a risk assessment.",
       r"Dark clouds, good shoes: *take an umbrella*",
       (0, ic("c", "cloud-rain", 420, 420, 240, 0)), (.25, ic("s", "footprints", 900, 420, 200, 2)), (.5, ic("u", "umbrella", 1380, 420, 240, 3)), (.8, tx("r", "a risk assessment", 900, 740, 80, "yellow")), (.02, pip("wave")), (.85, pip("nod")),
       head=("The question", "What did you just do?"))
V.line("You asked two things. How likely is the rain? And how bad would it be? Then you took a measure, and the risk went down. What's left is called the residual risk.",
       r"*Likely?* × *bad?* Then a measure. The rest: *residual risk*",
       (0, clear()), (.12, bx("a", "how likely?", 430, 360, 480, 130, 64, 0)), (.24, tx("x", "×", 750, 385, 90)), (.3, bx("b", "how bad?", 1070, 360, 480, 130, 64, 4)), (.5, ic("u", "umbrella", 430, 640, 200, 3, "measure")), (.6, add("ar", "arrow", **{"from": [580, 640], "to": [760, 640]}, color="dim", width=8)), (.78, tx("r", "residual risk", 1070, 660, 80, "yellow")), (.8, pip("point")),
       head=("The idea", "Likely, bad, umbrella"))

S = ["screening", "description", "necessity", "risk", "mitigation", "consultation", "documentation", "review"]
V.line("An impact assessment for data does the same, in eight steps. Today we need the heart of it: the risk, the measures, and what happens when the risk stays high.",
       r"Eight steps. The heart: *risk and measures*",
       (0, clear()), *[(.2 + .03*i, add(f"s{i}", "box", x=130 + 385*(i % 4), y=310 + 230*(i//4), w=350, h=150, value=f"{i+1} {S[i]}", size=42, color="dim")) for i in range(8)], (.62, set_("s3", color=4)), (.7, set_("s4", color=3)), (.86, set_("s5", color="yellow")), (.65, pip("write")),
       head=("The rule", "The eight steps of a DPIA"))
V.line("Write every risk as one sentence with three parts. What happens, the event. Who or what causes it, the source. And what it does to people, the impact.",
       r"*Event* + *source* $\to$ *impact*",
       (0, clear()), (.04, tx("t", "one risk = one sentence", 890, 300, 64, "dim")), (.32, bx("e", "event", 380, 500, 460, 160, 76, 4)), (.55, bx("s", "source", 890, 500, 460, 160, 76, 2)), (.8, bx("i", "impact", 1400, 500, 460, 160, 76, 1)), (.36, tx("e1", "what happens", 380, 680, 56)), (.6, tx("s1", "who or what", 890, 680, 56)), (.86, tx("i1", "harm to people", 1400, 680, 56)), (.85, pip("nod")),
       head=("The method", "One sentence, three parts"), gap=.9)

V.line("A running app shows every run on a public map. That's the event. Anyone can open it, that's the source. And the map shows where you live. A stalker could wait there.",
       r"Public map $\to$ home address $\to$ *stalking*",
       (0, clear()), (.02, ic("a", "smartphone", 330, 440, 210, "cyan", "running app")), (.14, ic("m", "map", 760, 440, 210, 4, "public map")), (.4, ic("g", "globe", 1130, 440, 180, 2, "anyone")), (.64, ic("h", "house", 1500, 440, 190, 1, "your home")), (.9, tx("st", "impact: stalking", 900, 770, 80, 4)), (.9, pip("worried")),
       head=("The example", "The running app"))
sc = [(1, 3, "low", 3), (4, 6, "medium", "yellow"), (8, 16, "high", 4)]
V.line("Now score it, from one to four. Likely? Three. Bad? Four, the worst. Three times four is twelve. From eight on, a risk is high.",
       r"$3\times4=12$: *high*",
       (0, clear()), (.22, tx("a", "likely: 3", 420, 360, 80, 0)), (.38, tx("b", "bad: 4", 1000, 360, 80, 4)), (.55, tx("p", "3 × 4 = 12", 700, 510, 110, "yellow")), *[(.7 + .05*i, add(f"z{i}", "box", x=140 + 500*i, y=640, w=470, h=120, value=f"{l}-{h} {n}", size=56, color=c)) for i, (l, h, n, c) in enumerate(sc)], (.92, hl("z2", dur=1.6)), (.93, pip("worried")), gap=.8)
V.line("Take the umbrella. Runs are private by default. And privacy zones hide the start and the end near your home. Score again: the risk falls to four. That's medium.",
       r"Private by default, privacy zones: *12 $\to$ 4*",
       (0, clear("z0", "z1", "z2")), (.02, ic("u", "umbrella", 300, 420, 170, 3)), (.2, bx("m1", "private by default", 780, 330, 600, 110, 56, 3)), (.42, bx("m2", "privacy zones", 780, 480, 600, 110, 56, 3)), (.6, tx("n", "12", 1370, 440, 130, 4)), (.78, set_("n", text="4", color=3)), (.88, hl("z1", dur=1.8)), (.9, pip("wow")))
V.line("Medium may stay. Accept it, write it down, and keep watching. The umbrella worked.",
       r"Medium: *accept, record, monitor*",
       (.1, tx("ok", "accept, record, monitor", 780, 610, 58, "yellow")), (.75, hl("u", dur=1.5)), (.8, pip("nod")), gap=1)

V.line("But sometimes the score stays at twelve, whatever you do. The boss says: we start anyway, and watch it closely.",
       r"Still high. “We *start anyway* and watch closely.”",
       (0, clear()), (.16, tx("n", "12", 420, 480, 220, 4)), (.24, tx("n2", "still high", 420, 620, 64, 4)), (.6, tx("q", "“Start anyway,", 1150, 420, 80)), (.78, tx("q2", "watch closely.”", 1150, 530, 80)), (.85, pip("think")),
       head=("Watch out", "When the risk stays high", 4))
V.line("No. First try more measures. If the risk still stays high, you must ask the authority before you start.",
       r"Still high? Ask the authority *before* the start",
       (.02, cross("q")), (.04, cross("q2")), (.05, pip("worried")), (.6, ic("a", "landmark", 860, 720, 150, 1)), (.8, tx("a1", "ask first, Art. 36", 1270, 700, 66, "yellow")))
V.line("That's prior consultation, Article thirty-six. The authority has eight weeks to answer, or six more if it's complex.",
       r"*Prior consultation*, Art. 36: 8 weeks, plus 6 if complex",
       (.2, hl("a1", dur=1.5)), (.6, tx("a2", "8 weeks (+ 6)", 1270, 800, 60)), (.7, pip("nod")), gap=.9)
V.line("Only then, though. If the rest is low or medium, nobody has to ask the authority. And who signs? The management. The data protection officer advises.",
       r"Low or medium: *no consultation*. Management signs",
       (0, clear()), (.12, bx("l", "low or medium: don't ask", 860, 360, 860, 130, 62, 3)), (.52, ic("s", "signature", 520, 620, 200, 0, "management signs")), (.8, ic("d", "message-square-text", 1200, 620, 190, 1, "DPO advises")), (.85, pip("nod")))
V.line("So score every risk twice, before and after the umbrella. Is the rest still high? Then don't start. Ask first.",
       r"Score *twice*. Still high? *Ask before you start*",
       (0, clear()), (.02, ic("u", "umbrella", 400, 500, 320, 3)), (.16, tx("a", "1.  score", 800, 370, 74, None, "left")), (.26, tx("b", "2.  measures", 800, 490, 74, 3, "left")), (.38, tx("c", "3.  score again", 800, 610, 74, None, "left")), (.6, tx("d", "still high: ask first, Art. 36", 800, 750, 66, 4, "left")), (.9, pip("cheer")),
       head=("Remember", "Score it twice", 3))
V.notes(understand="A risk is how likely something is, times how bad it would be for people. Measures push the number down, and what is left decides if you may start.",
        remember=["One sentence per risk: event + source, then impact on people. Likelihood × severity, each 1 to 4: 1-3 low, 4-6 medium, 8-16 high.", "Low or medium left: accept, record, monitor. High but reducible: more measures.", "High and not reducible: prior consultation before the start, Art. 36. Answer within 8 weeks, plus 6 if complex."],
        trap="Asking the authority after every DPIA, or starting although a high risk remains. Consultation is only for a high residual risk, and it comes before the start.",
        check=("A school app could leak pupils' reports: likelihood 2, severity 4. With encryption and access control, likelihood falls to 1. Must the school consult the authority?", "First score: 2 × 4 = **8, high**. After the measures: 1 × 4 = **4, medium**. **No consultation**: only a high residual risk leads to Art. 36. The school accepts, records and monitors it."))
V.save()
