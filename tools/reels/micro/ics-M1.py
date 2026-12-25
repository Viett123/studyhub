from dsl import *
V = Video("ics-M1", topic="M1", title="What AI is, and why now", next="Next: machine learning", poster=9)

def ic(id, name, x, y, size=170, **k): return add(id, "icon", name=name, x=x, y=y, size=size, **k)
def bx(id, v, cx, y, w=240, h=110, size=54, **k): return add(id, "box", x=cx - w / 2, y=y, w=w, h=h, value=v, size=size, **k)
def ar(id, a, b, **k): return add(id, "arrow", **{"from": a, "to": b}, **{"color": "dim", "width": 7, **k})
def tx(id, s, x, y, size=60, **k): return add(id, "text", text=s, x=x, y=y, size=size, **{"align": "center", **k})
# the chart: one bar per task, dashed line = a human
T = ["chess", "tea", "translate", "drive", "write"]; TX = [270, 510, 750, 990, 1230]; BY, HU = 775, 190
def pts(i, h): x = TX[i]; return [[x - 75, BY - h], [x + 75, BY - h], [x + 75, BY], [x - 75, BY]]
def bar(i, h, c): return add(f"b{i}", "poly", pts=pts(i, h), color=c, fill=.5)
def grow(i, h): return set_(f"b{i}", flat=[v for p in pts(i, h) for v in p])

# ---- hook
V.line("No human can beat this program at chess. Now ask it for a cup of tea. It can't even start. So is it intelligent?",
       r"Unbeatable at chess, helpless with tea. *Is that intelligent?*",
       (0, ic("ch", "chess-king", 560, 460, 280, color="cyan")), (.1, pip("wave")), (.22, add("m1", "mark", kind="yes", x=560, y=720, size=100)), (.4, ic("te", "coffee", 1200, 460, 280, color=2)), (.62, add("m2", "mark", kind="no", x=1200, y=720, size=90)), (.85, pip("think")),
       head=("The question", "Smart, or just good at chess?"))

# ---- definition
V.line("First, the definition. Artificial intelligence is the simulation of human intelligence processes by machines.",
       r"*AI*: the simulation of human intelligence processes by machines.",
       (0, clear()), (.25, ic("hu", "brain", 380, 400, 230, color=2)), (.3, tx("hut", "human", 380, 590)), (.45, ar("a", [560, 400], [1160, 400], color="cyan")), (.5, tx("at", "simulate", 860, 365, 64, color="cyan")), (.8, ic("ma", "cpu", 1340, 400, 230, color=0)), (.85, tx("mat", "machine", 1340, 590)),
       head=("The idea", "Machines that act intelligent"))
V.line("Simulation means it acts as if it could think. It sees, learns and decides. Inside, it can work very differently from a brain.",
       r"*Simulation*: it acts as if it could think.",
       (.1, pulse("a")), (.4, bx("k0", "see", 460, 690, 280, color=0)), (.48, bx("k1", "learn", 860, 690, 280, color=1)), (.56, bx("k2", "decide", 1260, 690, 280, color=3)), (.75, hl("ma", dur=1.8)), (.9, hl("hu", dur=1.2)))
V.line("The name is old. John McCarthy coined it in nineteen fifty-five: the science and engineering of making intelligent machines.",
       r"John *McCarthy*, *1955*: “the science and engineering of making intelligent machines”",
       (0, clear()), (.05, add("tl", "line", pts=[[200, 560], [1650, 560]], color="dim", width=8)), (.3, add("d1", "shape", r=18, x=340, y=560, color="cyan", fill=1, over=True)), (.35, tx("y1", "1955", 340, 490, 84, color="cyan")), (.4, tx("y1t", "McCarthy: the name AI", 420, 660, 54)), (.85, add("d2", "shape", r=18, x=1500, y=560, color=2, fill=1, over=True)), (.88, tx("y2", "today", 1500, 490, 84, color=2)), gap=.8)

# ---- why now
F = [("algorithms", "workflow", 1), ("data", "database", 0), ("hardware", "cpu", 2)]
V.line("So why is AI everywhere only now? Because it needs three things at once.",
       r"An old idea. Why only *now*? It needs *three things at once*.",
       (0, clear()), (.1, pip("think")), (.1, ic("lb", "lightbulb", 1380, 500, 300, color="dim")), *[(.6 + .1 * i, ic(f"f{i}", F[i][1], 330, 330 + 200 * i, 130, color="dim")) for i in range(3)],
       head=("Why now?", "Three things came together"))
V.line("Algorithms: methods that can learn. Data: huge amounts of examples to learn from. And hardware: computers fast enough for all of it.",
       r"*Algorithms* + *data* + *hardware*",
       *[e for i, f in enumerate([.02, .28, .68]) for e in [(f, set_(f"f{i}", color=F[i][2])), (f + .02, tx(f"n{i}", F[i][0], 460, 350 + 200 * i, 66, align="left", color=F[i][2])), (f + .1, ar(f"w{i}", [860, 330 + 200 * i], [1190, 430 + 70 * i], color=F[i][2]))]], (.92, set_("lb", color="yellow")), (.95, pip("wow")))
V.line("Take one away, and the light goes out. Methods without data have nothing to learn. Data without fast hardware takes forever.",
       r"Without one of them, *it stalls*.",
       (.1, set_("f1", fade=.2)), (.1, set_("n1", fade=.2)), (.1, set_("w1", fade=.1)), (.14, set_("lb", color="dim")), (.35, hl("n0", dur=1.6)), (.58, set_("f1", fade=1)), (.58, set_("n1", fade=1)), (.58, set_("w1", fade=1)), (.65, set_("f2", fade=.2)), (.65, set_("n2", fade=.2)), (.65, set_("w2", fade=.1)), (.7, hl("n1", dur=1.6)),
       (.95, set_("f2", fade=1)), (.95, set_("n2", fade=1)), (.95, set_("w2", fade=1)), (.97, set_("lb", color="yellow")), gap=.9)

# ---- three kinds
V.line("Now back to the chess program. Compare it with a human, task by task. At chess it's far better. At everything else, it's at zero.",
       r"Compare with a *human*, task by task.",
       (0, clear()), (.1, add("bl", "line", pts=[[170, BY], [1340, BY]], color="dim", width=5)), *[(.12 + .03 * i, tx(f"t{i}", T[i], TX[i], 845, 48)) for i in range(5)], (.25, add("hl", "line", pts=[[170, BY - HU], [1340, BY - HU]], color="yellow", width=6, over=True)), (.28, tx("hlt", "human", 1440, BY - HU + 16, 54, color="yellow")),
       (.5, bar(0, 6, "cyan")), (.55, grow(0, 330)), *[(.8 + .03 * i, bar(i, 6, "cyan")) for i in range(1, 5)],
       head=("Three kinds", "How many tasks can it do?"))
V.line("That's artificial narrow intelligence: one task, done well. Translators, smart speakers, self-driving cars. Every AI that exists today is narrow.",
       r"*ANI*, narrow: one task, done well. *All AI today.*",
       (.15, tx("k", "ANI", 1590, 330, 110, color="cyan")), (.3, hl("k", dur=1.2)), (.35, hl("t0", dur=1.2)), (.5, grow(0, 6)), (.5, grow(2, 260)), (.65, grow(2, 6)), (.65, grow(3, 170)), (.85, tx("ks", "exists", 1590, 420, 60, color=3)), (.9, pip("nod")), gap=.9)
V.line("The second kind could do anything a human can. Chess, tea, and any new job. That's artificial general intelligence. It doesn't exist yet.",
       r"*AGI*, general: anything a human can do. *Not yet.*",
       (.05, rm("ks")), *[(.12 + .05 * i, grow(i, HU)) for i in range(5)], (.6, set_("k", text="AGI")), (.88, tx("ks", "not yet", 1590, 420, 60, color=2)))
V.line("The third would be far above the brightest human minds. Artificial superhuman intelligence. That's only an idea.",
       r"*ASI*, superhuman: far above the best human minds. *Only an idea.*",
       (.05, rm("ks")), *[(.15 + .05 * i, grow(i, 470)) for i in range(5)], (.55, set_("k", text="ASI")), (.88, tx("ks", "only an idea", 1590, 420, 56, color=4)), gap=.9)

# ---- abilities
V.line("What can narrow AI do? Learning: it gets better over time. Perception: it understands pictures and speech. Cognition: it uses knowledge to answer questions.",
       r"*Learning*, *perception*, *cognition*",
       (0, clear()), *[e for i, (f, n, t, u, c) in enumerate([(.17, "trending-up", "learning", "gets better", 1), (.4, "eye", "perception", "images, speech", 3), (.68, "brain", "cognition", "uses knowledge", 2)]) for e in
                       [(f, ic(f"i{i}", n, 380 + 540 * i, 420, 220, color=c)), (f + .02, tx(f"u{i}", t, 380 + 540 * i, 630, 72, color=c)), (f + .1, tx(f"v{i}", u, 380 + 540 * i, 710, 52))]],
       head=("Narrow AI", "Three abilities"), gap=.8)

# ---- example
V.line("An exam example: an app finds your friends' faces in photos. One task, so it's narrow. And its ability is perception: it understands images.",
       r"One task: *ANI*. It understands images: *perception*.",
       (0, clear()), (.1, ic("sf", "scan-face", 380, 510, 300, color="cyan")), (.45, ar("e1", [580, 460], [820, 390])), (.5, bx("x1", "narrow: ANI", 1130, 330, 580, 130, 64, color=0)), (.68, ar("e2", [580, 560], [820, 640])), (.72, bx("x2", "perception", 1130, 580, 580, 130, 64, color=3)), (.9, pip("nod")),
       head=("Exam example", "Which kind is it?"))

# ---- trap, takeaway
V.line("The trap: a chatbot talks about everything, so it looks general. But it can't do everything a human can. So it's still narrow.",
       r"A chatbot *looks* general. It is still *narrow*.",
       (0, clear()), (.02, pip("worried")), (.1, ic("cb", "message-circle", 380, 520, 280, color="cyan")), (.35, bx("w1", "general: AGI", 1130, 340, 580, 130, 64, color=4)), (.6, cross("w1")), (.85, bx("w2", "narrow: ANI", 1130, 590, 580, 130, 64, color=3)),
       head=("Watch out", "It talks about everything", 4), gap=.9)
V.line("So AI simulates human intelligence. Algorithms, data and hardware made it possible. And today, it's always narrow.",
       r"Simulates intelligence. Three ingredients. Today: *always narrow*.",
       (0, clear()), (.08, tx("r1", "simulates human intelligence", 200, 390, 72, align="left", color="cyan")), (.4, tx("r2", "algorithms + data + hardware", 200, 550, 72, align="left", color="yellow")), (.8, tx("r3", "today: only ANI", 200, 710, 72, align="left", color=3)), (.92, pip("cheer")),
       head=("Remember", "Three things to write", 3))

V.notes(understand="AI means that machines simulate human intelligence. The idea is from the 1950s, but it needed algorithms, a lot of data and fast hardware together. Everything we have today is narrow AI: good at specific tasks.",
        remember=["Definition: **the simulation of human intelligence processes by machines**. Term coined by **John McCarthy, 1955**.",
                  "**ANI** narrow (specific tasks, exists), **AGI** general (anything a human can do, does not exist yet), **ASI** superhuman (far above the best minds, hypothetical).",
                  "Narrow AI can do: **learning** (improves over time), **perception** (images, speech), **cognition** (uses knowledge, answers questions)."],
        trap="Calling a chatbot AGI because it can talk about any topic. It still can't do everything a human can. Also: if asked “why now?”, don't only write “computers got faster”. Name data and algorithms too.",
        check=("A phone turns your speech into text. (a) ANI, AGI or ASI? (b) Learning, perception or cognition? (c) Name the three factors that made it possible.",
               "(a) **ANI**: one specific task. (b) **Perception**: it understands speech. (c) **Data** (many recordings), **hardware** (fast processors) and **algorithms** (deep learning)."))
V.save()
