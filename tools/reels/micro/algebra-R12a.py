from dsl import *
V = Video("algebra-R12a", topic="R12", title="Reflexive and symmetric", part="Part 1 of 2", next="Next: antisymmetric and transitive", poster=8)

# ---- hook: practice test WS19/20 Q7
W = dict(nodes={"A": [240, 390], "B": [640, 390], "C": [240, 720], "D": [640, 720]}, r=64, size=64)
V.line("Four websites, and an arrow when one links to another. The practice test asks: is this relation reflexive? Is it symmetric?",
       r"Practice test: *reflexive? symmetric?*",
       (0, add("w", "graph", **W)), (.1, set_("w", addEdge="A>C")), (.17, set_("w", addEdge="B>D")), (.24, set_("w", addEdge="C>A")), (.31, set_("w", addEdge="D>B")), (.02, pip("wave")),
       (.72, add("q1", "text", text="reflexive ?", x=1250, y=480, size=84, align="center")), (.9, add("q2", "text", text="symmetric ?", x=1250, y=640, size=84, align="center")),
       head=("The question", "Which properties does it have?"))
V.line("These are just names for patterns in the arrows. Learn the picture, and you can see the answer.",
       r"Each property is a *pattern* in the arrows.",
       (.15, hl("w", edge=["A>C", "C>A", "B>D", "D>B"], dur=2)), (.6, pip("think")), gap=.9)

# ---- reflexive
N = dict(nodes={"1": [420, 380], "2": [230, 700], "3": [610, 700]}, r=62, size=64)
def mat(id, rows, x=1010, **k): return add(id, "table", rows=[["$M_R$", "1", "2", "3"]] + [[str(i + 1)] + [str(v) for v in r] for i, r in enumerate(rows)], x=x, y=340, size=62, rowh=112, colw=[130, 120, 120, 120], vline=1, **k)
V.line("Reflexive means everyone is related to themselves. Think of same age: you always have the same age as yourself.",
       r"*Reflexive*: everyone is related to *themselves*.",
       (0, clear()), (.05, add("g", "graph", **N)), (.45, set_("g", addEdge="1>1")), (.55, set_("g", addEdge="2>2")), (.65, set_("g", addEdge="3>3")),
       (.75, add("d", "tex", tex=r"(x,x)\in R\ \text{ for all }x", x=1290, y=560, size=88, align="center")),
       head=("Reflexive", "A loop at every point"))
V.line("In the picture that's a loop at every point. In the matrix, one to one is row one, column one. So all the loops sit on the diagonal.",
       r"Matrix: *all 1s on the diagonal*",
       (0, rm("d")), (.08, mat("m", [[" ", 0, 0], [0, " ", 0], [0, 0, " "]])), (.2, hl("g", edge=["1>1", "2>2", "3>3"], dur=2)),
       (.55, set_("m", cell=[1, 1], val="1")), (.55, hl("g", edge="1>1", dur=1.5)), (.72, set_("m", cell=[2, 2], val="1")), (.72, hl("g", edge="2>2", dur=1.5)), (.86, set_("m", cell=[3, 3], val="1")), (.86, hl("g", edge="3>3", dur=1.5)), gap=.8)
V.line("All of them. Take away one loop, say at three, and the relation is not reflexive any more. The word is every.",
       r"One loop missing: *not reflexive*.",
       (.25, set_("g", rmEdge="3>3")), (.28, set_("m", cell=[3, 3], val="0")), (.4, set_("m", mark=[[3, 3]], color=4)), (.4, set_("g", node="3", color=4)), (.5, add("no", "mark", kind="no", x=1640, y=564, size=110)), (.5, pip("worried")), gap=.9)

# ---- symmetric
V.line("Symmetric means if x is related to y, then y is also related to x. Like friends on Facebook: if I'm your friend, you're mine.",
       r"*Symmetric*: if $(x,y)\in R$, then $(y,x)\in R$.",
       (0, clear()), (.02, add("s", "graph", edges=["1>1", "2>2", "3>3"], **N)), (.2, set_("s", addEdge="1>2")), (.42, set_("s", addEdge="2>1", color="cyan")),
       (.5, add("ic", "icon", name="users", x=1290, y=540, size=260, color="cyan")),
       head=("Symmetric", "Every arrow has a way back"))
V.line("So every arrow has a return arrow. Here one goes to two, and two goes back to one.",
       r"$(1,2)$ and $(2,1)$: *both* there",
       (0, rm("ic")), (.05, mat("k", [[1, " ", 0], [" ", 1, 0], [0, 0, 1]])), (.5, set_("k", cell=[1, 2], val="1")), (.5, hl("s", edge="1>2", dur=2)), (.75, set_("k", cell=[2, 1], val="1")), (.75, hl("s", edge="2>1", dur=2)), (.95, pip("nod")))
V.line("In the matrix those two ones are mirror images. Fold it along the diagonal: every place must match its partner. So M equals M transpose.",
       r"Mirror at the diagonal: *$M=M^T$*",
       (.05, set_("k", mark=[[1, 2], [2, 1]], color="yellow")), (.3, set_("k", mark=[[1, 1], [2, 2], [3, 3]], color="cyan")),
       (.5, hl("k", row=1, col=2, dur=1.2)), (.5, hl("k", row=2, col=1, dur=1.2)), (.62, hl("k", row=1, col=3, dur=1.2)), (.62, hl("k", row=3, col=1, dur=1.2)), (.74, hl("k", row=2, col=3, dur=1.2)), (.74, hl("k", row=3, col=2, dur=1.2)),
       (.85, add("mt", "tex", tex=r"M=M^T", x=1255, y=860, size=60, align="center", color="cyan")), gap=.8)
V.line("And three? It has no arrow to one or two, so there's nothing to return. That's fine. Symmetric only says: if there's an arrow, there's one back.",
       r"No arrow, nothing to return: *that's fine*.",
       (.05, set_("s", node="3", color="cyan")), (.3, hl("k", row=3, dur=2.5)), (.45, pip("think")), (.75, hl("s", edge=["1>2", "2>1"], dur=2.5)), gap=.9)

V.line("And a loop? It's its own way back. So loops never break symmetry.",
       r"A loop is *its own way back*.",
       (.05, hl("s", edge=["1>1", "2>2", "3>3"], dur=3)), (.05, hl("k", row=1, col=1, dur=3)), (.05, hl("k", row=2, col=2, dur=3)), (.05, hl("k", row=3, col=3, dur=3)), (.7, pip("nod")), gap=.9)

# ---- the exam question
V.line("Back to the websites. Reflexive? No website links to itself. No loops, so the diagonal is zero. Not reflexive.",
       r"$(A,A)\notin R$, so *not reflexive*.",
       (0, clear()), (.03, add("w", "graph", edges=["A>C", "B>D", "C>A", "D>B"], **W)), (.1, add("e", "table", rows=[["$M_R$", "A", "B", "C", "D"], ["A", "0", "0", "1", "0"], ["B", "0", "0", "0", "1"], ["C", "1", "0", "0", "0"], ["D", "0", "1", "0", "0"]], x=850, y=320, size=54, rowh=94, colw=[120, 96, 96, 96, 96], vline=1)),
       (.35, hl("w", node=["A", "B", "C", "D"], dur=2)), (.65, set_("e", mark=[[1, 1], [2, 2], [3, 3], [4, 4]], color=4)), (.88, add("a1", "text", text="reflexive", x=1405, y=430, size=54)), (.9, add("x1", "mark", kind="no", x=1785, y=412, size=70)),
       head=("Exam question", "Now answer it"))
V.line("Symmetric? [A] links to C, and C links back. B links to D, and D links back. No other arrows. So yes, symmetric.",
       r"*Every* arrow has its way back: *symmetric*.",
       (.1, hl("w", edge="A>C", dur=2.4)), (.1, hl("e", row=1, col=3, dur=2.4)), (.28, hl("w", edge="C>A", dur=1.8)), (.28, hl("e", row=3, col=1, dur=1.8)),
       (.45, hl("w", edge="B>D", dur=2.4)), (.45, hl("e", row=2, col=4, dur=2.4)), (.62, hl("w", edge="D>B", dur=1.8)), (.62, hl("e", row=4, col=2, dur=1.8)),
       (.88, add("a2", "text", text="symmetric", x=1405, y=560, size=54)), (.9, add("x2", "mark", kind="yes", x=1785, y=542, size=70)), (.9, pip("cheer")), gap=.9)
V.line("Notice how the answers are written. For no, one counterexample is enough. For yes, you must check every arrow.",
       r"*No*: one counterexample. *Yes*: check every case.",
       (0, clear()), (.35, add("b1", "text", text=r"no:  *one* counterexample, like $(A,A)\notin R$", x=230, y=430, size=68)), (.75, add("b2", "text", text=r"yes:  check *every* arrow", x=230, y=570, size=68)), (.5, pip("nod")),
       head=("Remember", "Loops and return arrows", 3))
V.line("Reflexive: a loop at every point. Symmetric: every arrow has a way back.",
       r"Reflexive: *all loops*. Symmetric: *all return arrows*.",
       (0, rm("b1", "b2")), (.05, add("z1", "graph", nodes={"p": [450, 520]}, names={"p": "$x$"}, edges=["p>p"], r=70, size=70)), (.05, add("z2", "text", text="*reflexive*: full diagonal", x=450, y=700, size=54, align="center")),
       (.5, add("z3", "graph", nodes={"p": [1090, 520], "q": [1470, 520]}, names={"p": "$x$", "q": "$y$"}, edges=["p>q", "q>p"], r=70, size=70)), (.5, add("z4", "text", text="*symmetric*: $M=M^T$", x=1280, y=700, size=54, align="center")), (.8, pip("cheer")))
V.notes(understand="Reflexive and symmetric are patterns in the arrows. Reflexive: every point has a loop. Symmetric: every arrow has a return arrow.",
        remember=["Reflexive: (x, x) ∈ R for all x. Matrix: all 1s on the main diagonal.",
                  "Symmetric: (x, y) ∈ R ⇒ (y, x) ∈ R. Matrix: M = Mᵀ.",
                  "To say no, give one counterexample. To say yes, argue for every case."],
        trap="Calling a relation reflexive because some loops are there. One missing loop is enough to make it not reflexive.",
        check=("R = {(1,1), (2,2), (1,3), (3,1)} on {1, 2, 3}. Is R reflexive? Is it symmetric?",
               "Not reflexive: (3,3) is missing. Symmetric: (1,3) has (3,1), and loops are their own way back."))
V.save()
