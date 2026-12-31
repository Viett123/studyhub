from dsl import *
V = Video("law-D1", topic="D1", title="Stop before you start: the DPIA", next="Next: how to score a risk", poster=2)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

V.line("A supermarket launches an app that follows you through the store. A week later the data leak. Now a woman's boss knows how long she stood at the medicine shelf.",
       r"The app follows shoppers. Then *her boss knows*",
       (0, ic("s", "store", 340, 420, 220, 2, "supermarket")), (.1, ic("p", "smartphone", 740, 420, 170, 0, "app")), (.26, add("r", "line", pts=[[560, 760], [760, 700], [950, 790], [1180, 700]], color="yellow", width=8)), (.88, ic("m", "pill", 1290, 700, 130, 4)), (.62, ic("b", "user-round-search", 1440, 420, 210, 4, "her boss")), (.02, pip("wave")), (.7, pip("worried")),
       head=("The question", "Could they have known before?"))
V.line("Now they want to rebuild everything. For her, that's too late.",
       r"After the launch it's *too late*",
       (.1, ic("w", "hammer", 1040, 420, 150, "dim")), (.6, cross("w")), (.65, tx("t", "too late", 1040, 620, 80, 4)), gap=.8)

V.line("That's why the law puts a traffic light before the start. You stop and ask three things. What do we record? Do we really need it? And how could it hurt somebody?",
       r"Before the start: *stop and ask*",
       (0, clear()), (.16, add("post", "shape", kind="rect", x=400, y=530, w=230, h=560, fill=.12, color="dim", over=True)), *[(.18 + .02*i, add(f"l{i}", "shape", x=400, y=345 + 185*i, r=75, fill=[.85, .12, .12][i], color=[4, "yellow", 3][i], over=True)) for i in range(3)], (.46, tx("q1", "What do we record?", 740, 380, 72, None, "left")), (.6, tx("q2", "Do we really need it?", 740, 540, 72, None, "left")), (.8, tx("q3", "How could it hurt somebody?", 740, 700, 72, 4, "left")), (.4, pip("point")),
       head=("The idea", "A traffic light before the start"))
V.line("Written down, that's a data protection impact assessment, a D P I A. And it's about harm to people. Bad press for the company isn't the question.",
       r"*DPIA*: harm to *people*, not to the company",
       (0, clear()), (.1, tx("d", "DPIA, Art. 35", 900, 330, 92, "yellow")), (.45, ic("p", "users", 520, 560, 230, 3, "harm to people")), (.6, add("y", "mark", kind="yes", x=520, y=825, size=110)), (.72, ic("c", "building-2", 1260, 560, 230, "dim", "harm to the company")), (.88, add("n", "mark", kind="no", x=1260, y=825, size=110)), (.6, pip("nod")), gap=.9)

V.line("When do you need one? When a high risk for people is likely. And in three cases, always.",
       r"When a *high risk* is likely, Art. 35(1)",
       (0, clear()), (.3, tx("h", "high risk likely, Art. 35(1)", 860, 310, 68, "yellow")), (.8, tx("h3", "3 cases: always", 860, 580, 100, "ink")), (.5, pip("write")),
       head=("The rule", "When is it a must?"))
V.line("A machine decides about people. Sensitive data on a large scale. Or watching a public place on a large scale.",
       r"Art. 35(3): *three cases* always need a DPIA",
       (0, rm("h3")), (.02, ic("a", "bot", 380, 540, 210, 1, "machine decides")), (.3, ic("b", "folder-heart", 860, 540, 210, 4, "sensitive, large scale")), (.62, ic("c", "cctv", 1340, 540, 210, 0, "public place, large scale")), (.8, pip("nod")), gap=.8)
C = [("scoring", 1), ("machine decision", 1), ("monitoring", 0), ("sensitive data", 4), ("large scale", 0), ("combined datasets", 0), ("vulnerable people", 2), ("new technology", 3), ("blocks a service", 4)]
V.line("In all other cases, count. There are nine criteria on a list. Two or more? Then you usually need one.",
       r"Nine EDPB criteria: *two or more* usually mean yes",
       (0, clear()), *[(.2 + .05*i, add(f"c{i}", "box", x=110 + 530*(i % 3), y=250 + 150*(i//3), w=500, h=120, value=C[i][0], size=50, color=C[i][1])) for i in range(9)], (.8, tx("t", "2 or more = DPIA", 890, 810, 84, "yellow")), (.82, pip("nod")),
       head=("The method", "Count to two"), gap=1)

V.line("An exam case. A university wants software for online exams. It turns on the webcam and records every key you press. Does it need a D P I A?",
       r"Webcam and keystrokes in an *online exam*",
       (0, clear()), (.14, ic("u", "university", 380, 430, 220, 1, "university")), (.34, ic("l", "laptop", 900, 430, 240, "cyan", "online exam")), (.54, ic("w", "webcam", 1330, 330, 150, 4, "webcam")), (.7, ic("k", "keyboard", 1330, 590, 150, 4, "every key")), (.9, pip("think")),
       head=("The example", "The exam software"))
V.line("One of the three cases? Not clearly. So count. Students are watched: monitoring. They depend on the university: vulnerable people. And the technology is new. That's three.",
       r"Monitoring, *vulnerable*, new technology: *3 criteria*",
       (0, clear("w", "k")), (.05, tx("a", "one of the three cases?", 180, 330, 56, "dim", "left")), (.16, tx("a2", "not clearly", 880, 330, 56, "dim", "left")), (.36, bx("c1", "monitoring", 480, 450, 600, 115, 58, 0)), (.6, bx("c2", "vulnerable people", 480, 595, 600, 115, 58, 2)), (.78, bx("c3", "new technology", 480, 740, 600, 115, 58, 3)), (.92, tx("n", "3", 980, 660, 200, "yellow")), (.94, pip("nod")))
V.line("Three is more than two, so yes. The university must do it, because it's the controller. Its data protection officer gives advice, but doesn't decide.",
       r"DPIA required. The *controller* does it, the DPO advises",
       (0, clear()), (.02, tx("n", "3 criteria", 900, 590, 76, "yellow")), (.2, tx("y", "DPIA required", 900, 330, 76, 3)), (.4, ic("u", "university", 420, 470, 230, 1, "controller: does it")), (.62, ic("d", "message-square-text", 1430, 550, 190, 0, "DPO: advises")), (.7, pip("point")), gap=.9)

V.line("The boss says: let's start now and do the paper later, when we have real data. No! It must be finished before the processing starts. Red light means stop.",
       r"“Start now, *paper later*.” No: before the start",
       (0, clear()), (.02, ic("r", "rocket", 420, 460, 240, 2, "start now")), (.12, tx("q", "“Start now, paper later.”", 1080, 400, 74)), (.44, cross("q")), (.46, pip("worried")), (.48, cross("r")), (.62, tx("b", "first the DPIA, then the start", 1080, 580, 66, 3)), (.85, hl("b", dur=1.5)),
       head=("Watch out", "Too late and too much", 4))
V.line("And it isn't always needed. A single doctor has health data, but only of her own patients. That's not a large scale. She writes down why she needs none.",
       r"One doctor: *not on a large scale*, no DPIA",
       (0, clear()), (.18, ic("d", "stethoscope", 420, 480, 240, 3, "a single doctor")), (.3, ic("f", "folder-heart", 860, 480, 180, 4, "her patients")), (.6, tx("n", "not a large scale", 1320, 460, 66, "yellow")), (.82, tx("w", "but record the decision", 1330, 640, 54)), (.85, pip("nod")))
V.line("So before you start: is it one of the three cases? If not, count to two. And think of the people, not of the company.",
       r"*Three cases*, then *count to two*, before the start",
       (0, clear()), (.02, add("post", "shape", kind="rect", x=400, y=530, w=230, h=560, fill=.12, color="dim", over=True)), *[(.03 + .02*i, add(f"l{i}", "shape", x=400, y=345 + 185*i, r=75, fill=[.85, .12, .12][i], color=[4, "yellow", 3][i], over=True)) for i in range(3)], (.25, tx("a", "1.  one of the three cases?", 720, 400, 70, None, "left")), (.5, tx("b", "2.  two or more criteria?", 720, 550, 70, None, "left")), (.72, tx("c", "3.  harm to people", 720, 700, 70, 4, "left")), (.86, rm("l0")), (.88, add("l3", "shape", x=400, y=715, r=75, fill=.85, color=3, over=True)), (.9, pip("cheer")),
       head=("Remember", "Before the light turns green", 3))
V.notes(understand="A DPIA is a written check before a project starts: what happens to the data, is it needed, and how could it hurt people. If a high risk is likely, it is a duty.",
        remember=["Art. 35(1): before the processing, when a high risk to people is likely. The controller is responsible, the DPO advises.", "Art. 35(3): (a) automated evaluation with significant effects, (b) special or criminal data on a large scale, (c) systematic monitoring of a public area on a large scale.", "Otherwise the nine EDPB criteria: two or more usually mean a DPIA. Record the decision either way."],
        trap="“We'll do it when real data are available.” The DPIA must be finished before the first data are processed.",
        check=("A delivery company wants to track the location of all its 4,000 drivers all day and to score them. Is a DPIA needed?", "**Yes.** Count the criteria: evaluation or **scoring** (C1), systematic **monitoring** (C3), **large scale** (C5), and **vulnerable people**, because employees depend on their employer (C7). That's more than two, so a DPIA is needed before the tracking starts."))
V.save()
