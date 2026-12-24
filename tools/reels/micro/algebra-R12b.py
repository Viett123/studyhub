from dsl import *
V = Video("algebra-R12b", topic="R12", title="Antisymmetric and transitive", part="Part 2 of 2", next="Next: equivalence relations", poster=6)
N = dict(nodes={"1": [420, 380], "2": [230, 700], "3": [610, 700]}, r=62, size=64)
def mat(id, rows, x=1010, **k): return add(id, "table", rows=[["$M_R$", "1", "2", "3"]] + [[str(i + 1)] + [str(v) for v in r] for i, r in enumerate(rows)], x=x, y=340, size=62, rowh=112, colw=[130, 120, 120, 120], vline=1, **k)
LO = ["1>1", "2>2", "3>3"]

V.line("Say x is at most y. And y is at most x. What do you know? They must be the same number.",
       r"$x\leq y$ and $y\leq x$: then *$x=y$*.",
       (.02, add("a", "tex", tex=r"x\leq y", x=500, y=470, size=130, align="center")), (.32, add("b", "tex", tex=r"y\leq x", x=1100, y=470, size=130, align="center")), (.5, pip("think")), (.02, pip("wave")),
       (.75, add("c", "tex", tex=r"\Rightarrow\ x=y", x=800, y=700, size=140, align="center", color="cyan")),
       head=("The question", "Can both ways be true?"))
V.line("That's called antisymmetric. Two different points never have arrows both ways.",
       r"*Antisymmetric*: both ways only if $x=y$",
       (0, clear()), (.05, add("g", "graph", **N)), (.35, set_("g", addEdge=["1>2", "2>1"], color=4)), (.65, set_("g", rmEdge="2>1")), (.68, set_("g", edgeColor="1>2", color="ink")), (.75, add("d", "tex", tex=r"(x,y),(y,x)\in R\ \Rightarrow\ x=y", x=1260, y=560, size=76, align="center")), gap=.8,
       head=("Antisymmetric", "No two-way arrows"))
V.line("Take at most on one, two, three. One goes to two and three, two goes to three. Nothing goes back.",
       r"$x\leq y$ on $\{1,2,3\}$: *no arrow goes back*.",
       (0, rm("d")), (.02, mat("m", [[1, " ", " "], [" ", 1, " "], [" ", " ", 1]])), (.02, set_("g", addEdge=LO)),
       (.35, hl("g", edge="1>2", dur=1.6)), (.35, set_("m", cell=[1, 2], val="1")), (.48, set_("g", addEdge="1>3")), (.5, hl("g", edge="1>3", dur=1.4)), (.48, set_("m", cell=[1, 3], val="1")),
       (.65, set_("g", addEdge="2>3")), (.67, hl("g", edge="2>3", dur=1.4)), (.65, set_("m", cell=[2, 3], val="1")), (.88, set_("m", cell=[2, 1], val="0")), (.9, set_("m", cell=[3, 1], val="0")), (.92, set_("m", cell=[3, 2], val="0")))
V.line("In the matrix: off the diagonal, a one never has a one as its mirror partner. Loops don't matter here.",
       r"Off the diagonal: *no 1 with a mirrored 1*",
       (.3, hl("m", row=1, col=2, dur=1.2)), (.3, hl("m", row=2, col=1, dur=1.2)), (.45, hl("m", row=1, col=3, dur=1.2)), (.45, hl("m", row=3, col=1, dur=1.2)), (.6, hl("m", row=2, col=3, dur=1.2)), (.6, hl("m", row=3, col=2, dur=1.2)),
       (.82, hl("g", edge=LO, dur=1.6)), (.95, pip("nod")), gap=.9)
V.line("The name is a trap. Antisymmetric isn't the opposite of symmetric. Equality has only loops, and it's both.",
       r"$x=y$: only loops, so symmetric *and* antisymmetric",
       (0, clear()), (.1, add("t", "table", rows=[["Relation", "sym.", "antisym."], ["$x=y$", " ", " "], [r"$\{(1,2),(2,1),(2,3)\}$", " ", " "]], x=760, y=350, size=54, rowh=130, colw=[560, 210, 260], vline=1, n=1, tf=False)),
       (.05, pip("worried")), (.55, add("h", "graph", edges=LO, nodes={"1": [420, 420], "2": [230, 700], "3": [610, 700]}, r=62, size=64)), (.6, set_("t", n=2)), (.85, set_("t", cell=[1, 1], val="yes")), (.9, set_("t", cell=[1, 2], val="yes")),
       head=("Watch out", "Not the opposite of symmetric", 4))
V.line("And this one is neither. One and two go both ways. But two to three has no way back.",
       r"Two-way *and* one-way arrows: *neither*",
       (.02, set_("h", rmEdge=LO)), (.05, set_("h", addEdge=["1>2", "2>1", "2>3"])), (.1, set_("t", n=3)), (.35, hl("h", edge=["1>2", "2>1"], dur=1.8)), (.5, set_("t", cell=[2, 2], val="no")), (.7, hl("h", edge="2>3", dur=2)), (.88, set_("t", cell=[2, 1], val="no")), gap=.9)

# ---- transitive
V.line("Now transitive. If x goes to y, and y goes to z, then x goes straight to z. Every two-step path has a shortcut.",
       r"*Transitive*: every two-step path has a *shortcut*.",
       (0, clear()), (.05, add("k", "graph", nodes={"x": [440, 620], "y": [960, 620], "z": [1480, 620]}, names={k: f"${k}$" for k in "xyz"}, bend={"x>z": -.22}, r=80, size=76)),
       (.2, set_("k", addEdge="x>y")), (.35, set_("k", addEdge="y>z")), (.55, set_("k", addEdge="x>z", color="cyan")), (.82, hl("k", edge=["x>y", "y>z"], dur=1.6)), (.95, hl("k", edge="x>z", dur=1.6)),
       head=("Transitive", "Every detour has a shortcut"))
V.line("At most is transitive. One to two, two to three, and yes: one to three is there.",
       r"$1\leq 2$, $2\leq 3$ and *$1\leq 3$*",
       (0, clear()), (.02, add("g", "graph", edges=LO + ["1>2", "2>3", "1>3"], **N)), (.02, mat("m", [[1, 1, 1], [0, 1, 1], [0, 0, 1]])),
       (.3, hl("g", edge="1>2", dur=3)), (.3, hl("m", row=1, col=2, dur=3)), (.48, hl("g", edge="2>3", dur=2.6)), (.48, hl("m", row=2, col=3, dur=2.6)), (.78, set_("g", edgeColor="1>3", color="yellow")), (.78, set_("m", mark=[[1, 3]], color="yellow")), (.9, pip("nod")))
V.line("With matrices: the Boolean product of M with itself lists all two-step paths. It may not have a one where M has a zero.",
       r"$M\odot M\leq M$: *no new 1s* in two steps",
       (.15, set_("m", mark=[[1, 3]], color="ink")), (.25, add("mm", "tex", tex=r"M\odot M\leq M", x=1255, y=870, size=66, align="center", color="cyan")), (.8, hl("m", row=2, col=1, dur=2)), (.8, hl("m", row=3, col=1, dur=2)), (.8, hl("m", row=3, col=2, dur=2)), gap=.9)

# ---- exam F22 Q7
V.line("From a real final exam: two people are related if they speak a common language. Is that transitive?",
       r"Final WS22/23: *speak a common language*. Transitive?",
       (0, clear()), (.1, add("l", "graph", nodes={"a": [360, 560], "b": [960, 560], "c": [1560, 560]}, names={k: f"${k}$" for k in "abc"}, bend={"a-c": -.22}, r=84, size=80)), (.7, pip("think")),
       head=("Exam question", "Find a missing shortcut"))
V.line("Say [a] and b share German, b and c share English. But [a] and c share nothing. The shortcut is missing, so it's not transitive.",
       r"No common language for $a$ and $c$: *not transitive*.",
       (.02, add("la", "text", text="Vietnamese, German", x=360, y=730, size=48, align="center")), (.05, add("lb", "text", text="German, English", x=960, y=730, size=48, align="center")), (.35, add("lc", "text", text="English", x=1560, y=730, size=48, align="center")),
       (.14, set_("l", addEdge="a-b", color="cyan")), (.38, set_("l", addEdge="b-c", color="cyan")), (.58, set_("l", addEdge="a-c", color=4, dash=True)), (.75, add("nx", "mark", kind="no", x=960, y=330, size=90)), (.9, pip("nod")), gap=.9)

# ---- practice test Q7
V.line("Here's one people miss, from the practice test. [A] goes to C, and C goes back to [a]. That's a two-step path too.",
       r"$A\to C\to A$ is a *two-step path* too.",
       (0, clear()), (.03, add("w", "graph", nodes={"A": [240, 390], "B": [640, 390], "C": [240, 720], "D": [640, 720]}, edges=["A>C", "B>D", "C>A", "D>B"], r=64, size=64)),
       (.12, add("e", "table", rows=[["$M_R$", "A", "B", "C", "D"], ["A", "0", "0", "1", "0"], ["B", "0", "0", "0", "1"], ["C", "1", "0", "0", "0"], ["D", "0", "1", "0", "0"]], x=850, y=320, size=54, rowh=94, colw=[120, 96, 96, 96, 96], vline=1)),
       (.42, hl("w", edge="A>C", dur=3.2)), (.42, hl("e", row=1, col=3, dur=3.2)), (.6, hl("w", edge="C>A", dur=2.4)), (.6, hl("e", row=3, col=1, dur=2.4)), (.3, pip("think")),
       head=("Watch out", "The start may equal the end", 4))
V.line("Its shortcut is the loop from [a] to [a]. That loop is missing, so it's not transitive. X and z may be the same point.",
       r"$(A,A)\notin R$, so *not transitive*.",
       (.2, set_("w", addEdge="A>A", dash=True, color=4)), (.42, set_("e", mark=[[1, 1]], color=4)), (.42, hl("e", row=1, col=1, dur=1.5)), (.45, add("n1", "tex", tex=r"(A,A)\notin R", x=1610, y=500, size=76, align="center", color=4)), (.58, add("n2", "text", text="not transitive", x=1610, y=630, size=54, align="center")), (.6, pip("worried")), gap=.9)

# ---- empty case
V.line("Last surprise: a relation with one single arrow. Is it transitive? Look for a two-step path. There is none.",
       r"$R=\{(1,2)\}$: *no two-step path* at all",
       (0, clear()), (.15, add("o", "graph", nodes={"1": [330, 540], "2": [780, 540]}, r=80, size=80)), (.28, set_("o", addEdge="1>2")), (.42, add("o1", "text", text="transitive ?", x=1330, y=480, size=76, align="center")), (.65, hl("o", node="2", dur=2.5)), (.5, pip("think")),
       head=("The empty case", "Nothing to check"))
V.line("Then yes, it's transitive. The rule says: if there's a path, there's a shortcut. No path, so nothing can break the rule.",
       r"Nothing breaks the *if*, so the answer is *yes*.",
       (.08, set_("o1", text="transitive")), (.1, add("oy", "mark", kind="yes", x=1330, y=610, size=120)), (.35, hl("o1", dur=2)), (.9, pip("nod")), gap=.9)
V.line("So: antisymmetric means no two-way arrows. Transitive means no missing shortcut.",
       r"*No two-way arrows*. *No missing shortcut*.",
       (0, clear()), (.08, add("z1", "graph", nodes={"p": [250, 520], "q": [650, 520]}, names={"p": "$x$", "q": "$y$"}, edges=["p>q"], r=66, size=66)), (.12, add("z2", "text", text="*antisymmetric*", x=450, y=700, size=58, align="center")),
       (.55, add("z3", "graph", nodes={"p": [960, 520], "q": [1290, 520], "r": [1620, 520]}, names={"p": "$x$", "q": "$y$", "r": "$z$"}, edges=["p>q", "q>r"], bend={"p>r": -.24}, r=66, size=66)), (.6, add("z4", "text", text="*transitive*", x=1290, y=700, size=58, align="center")), (.8, set_("z3", addEdge="p>r", color="cyan")),
       head=("Remember", "Hunt for the one that breaks it", 3))
V.line("Hunt for one arrow pattern that breaks the rule. If you can't find any, the property holds.",
       r"Hunt for *one that breaks it*. None? Then it holds.",
       (.3, hl("z1", edge="p>q", dur=1.5)), (.6, hl("z3", edge="p>r", dur=2)), (.75, pip("cheer")))
V.notes(understand="Antisymmetric: two different points never have arrows in both directions. Transitive: whenever you can go x → y → z in two steps, the direct arrow x → z is there too.",
        remember=["Antisymmetric: (x,y) and (y,x) in R ⇒ x = y. Matrix: off the diagonal no 1 has a 1 as mirror partner.",
                  "Transitive: (x,y) and (y,z) in R ⇒ (x,z) in R. Matrix: M ⊙ M ≤ M, that is R² ⊆ R. Also test paths that come back, like x → y → x.",
                  "If the \"if\" part never happens, the property holds."],
        trap="Reading antisymmetric as \"not symmetric\". Equality is both, and {(1,2), (2,1), (2,3)} is neither.",
        check=("R = {(1,2), (2,3), (3,1), (4,4)} on {1, 2, 3, 4}. Is R antisymmetric? Is it transitive?",
               "Antisymmetric: yes, no two different points have arrows both ways. Transitive: no, (1,2) and (2,3) are in R but (1,3) is not."))
V.save()
