from dsl import *
V = Video("algebra-R15", topic="R15", title="Warshall's algorithm", next="Next: partial orders", poster=9)
MX, MY, S = 230, 345, 84; CW = S * .9 + S * .62; RH = S * 1.42
def labels(at, pre=""):
    out = []
    for i, v in enumerate("abcd"):
        out += [(at, add(f"{pre}h{i}", "text", text=f"${v}$", x=MX + 18 + CW * (i + .5), y=MY - 22, size=60, align="center", color="dim")),
                (at, add(f"{pre}v{i}", "text", text=f"${v}$", x=MX - 50, y=MY + RH * (i + .5) + 20, size=60, align="center", color="dim"))]
    return out
GN = {"a": [1400, 380], "b": [1210, 600], "c": [1590, 600], "d": [1720, 380]}; NM = {k: f"${k}$" for k in GN}

# ---- hook
V.line("Four points and four arrows. Who can reach whom? You could hunt for trips by hand, but it's easy to miss one.",
       r"Who can reach whom? By hand you easily *miss a trip*.",
       (0, add("g0", "graph", nodes={"a": [800, 400], "b": [560, 700], "c": [1040, 700], "d": [1280, 400]}, names=NM, r=66, size=74)),
       (.08, set_("g0", addEdge="a>c")), (.14, set_("g0", addEdge="a>d")), (.2, set_("g0", addEdge="b>a")), (.26, set_("g0", addEdge="c>b")),
       (.1, pip("wave")), (.45, pip("think")), (.85, pip("worried")),
       head=("The question", "Who can reach whom?"))
V.line("Warshall's algorithm finds the transitive closure, all possible trips, and never misses one. The trick: allow one more middle stop at a time.",
       r"*Warshall*: allow *one more middle stop* at a time.",
       (.1, hl("g0", edge="b>a")), (.2, hl("g0", edge="a>d")), (.75, set_("g0", node="a", color="cyan")), (.75, hl("g0", node="a")), (.6, pip("point", look=[800, 400])), gap=.8)

# ---- intuition: a as the middle stop
V.line("First, only [a] may be a middle stop. Who goes into [a]? b does. Where can you go from [a]? To c and d.",
       r"Middle stop $a$. Into $a$: *$b$*. Out of $a$: *$c$ and $d$*.",
       (.28, hl("g0", edge="b>a", dur=2.5)), (.7, hl("g0", edge="a>c", dur=2.5)), (.82, hl("g0", edge="a>d", dur=2.5)),
       head=("The idea", "Use a as a middle stop"))
V.line("So through [a], b reaches c and d. Two new arrows.",
       r"Through $a$: $b\to c$ and $b\to d$.",
       (.35, set_("g0", addEdge="b>c", color="cyan", dash=True)), (.55, set_("g0", addEdge="b>d", color="cyan", dash=True)), (.8, pip("nod")), gap=.8)

# ---- the same in the matrix
V.line("Now the same step in the matrix. A one in row b, column [a], means an arrow from b to [a].",
       r"In the matrix: $1$ in row $b$, column $a$ means $b\to a$.",
       (0, clear()), (.02, add("M", "matrix", rows=[[0, 0, 1, 1], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0]], x=MX, y=MY, size=S)), *labels(.05),
       (.1, add("g", "graph", nodes=GN, names=NM, edges=["a>c", "a>d", "b>a", "c>b"], stagger=.05, r=50, size=58)),
       (.6, set_("M", mark=[[1, 0]])), (.65, hl("g", edge="b>a")),
       head=("Step a", "The same move in the matrix"))
V.line("Who goes into [a]? Look down column [a]. Where can you go from [a]? Look along row [a].",
       r"Into $a$: *column $a$*. Out of $a$: *row $a$*.",
       (.15, hl("M", col=0, dur=2.5)), (.65, hl("M", row=0, dur=2.5, color=2)))
V.line("So here is the rule. Every row with a one in column [a] gets row [a] joined in with or. A one in either row gives a one.",
       r"Rule: a $1$ in column $a$? Then *or* row $a$ into that row.",
       (.3, set_("M", op=[1, r"or row $a$"])), (.4, hl("M", row=0, dur=2.5, color=2)), (.88, set_("M", row=1, vals=[1, 0, 1, 1])), (.1, pip("write")))
V.line("Row b had a one there. Now it also has ones at c and d. Those are our two new arrows.",
       r"Row $b$: $(1,0,0,0)$ or $(0,0,1,1)=$ *$(1,0,1,1)$*.",
       (.35, hl("M", cells=[[1, 2], [1, 3]], dur=3)), (.4, set_("g", addEdge=["b>c", "b>d"], color="cyan", dash=True)), (.8, pip("nod")), gap=.85)

# ---- b, c, d
V.line("Next middle stop: b. Look down column b. Only row c has a one.",
       r"Column $b$: only *row $c$* has a $1$.",
       (0, set_("M", op=[])), (.02, set_("M", unmark=True)), (.4, hl("M", col=1, dur=2.5)), (.75, set_("M", mark=[[2, 1]])),
       head=("Step b", "Repeat with the next point"))
V.line("So row c gets row b: one, zero, one, one. Together with its own one, row c is full.",
       r"Row $c$: $(0,1,0,0)$ or $(1,0,1,1)=$ *$(1,1,1,1)$*.",
       (.05, set_("M", op=[2, r"or row $b$"])), (.2, hl("M", row=1, color=2, dur=2.5)), (.7, set_("M", row=2, vals=[1, 1, 1, 1])),
       (.75, set_("g", addEdge=["c>a", "c>d", "c>c"], color="cyan", dash=True)), (.85, pip("wow")), gap=.85)
V.line("Next: c. Column c has ones in rows [a], b and c. All of them get row c, and row c is all ones.",
       r"Column $c$: rows $a,\ b,\ c$ get row $c=(1,1,1,1)$.",
       (0, set_("M", op=[])), (.02, set_("M", unmark=True)), (.12, hl("M", col=2, dur=2.5)), (.3, set_("M", mark=[[0, 2], [1, 2], [2, 2]])),
       (.65, hl("M", row=2, color=2, dur=2.5)), (.75, set_("M", row=0, vals=[1, 1, 1, 1])), (.85, set_("M", row=1, vals=[1, 1, 1, 1])),
       (.88, set_("g", addEdge=["a>a", "a>b", "b>b"], color="cyan", dash=True)),
       head=("Step c", "Repeat with the next point"), gap=.85)
V.line("Last: d. Rows [a], b and c have a one there. But row d is all zeros. Nothing goes out of d, so nothing changes.",
       r"Row $d$ is all $0$: *nothing changes*.",
       (0, set_("M", unmark=True)), (.08, hl("M", col=3, dur=2.5)), (.45, hl("M", row=3, color=2, dur=3)), (.9, pip("nod")),
       head=("Step d", "The last point"))
V.line("Every point has had its turn as a middle stop, so every trip is in. This is the matrix of R star.",
       r"All stops used: this is *$M_{R^*}$*.",
       (.1, hl("M", diag=True)), (.3, hl("g", node="a")), (.4, hl("g", node="b")), (.5, hl("g", node="c")), (.55, add("res", "tex", tex=r"=M_{R^*}", x=MX + 4 * CW + 70, y=MY + 2 * RH + 25, size=84, color=3)), (.85, pip("cheer")))
V.line("Read it: [a], b and c reach every point. d reaches nobody.",
       r"$a,b,c$ reach *every* point, $d$ reaches *nobody*.",
       (.1, hl("M", cells=[[i, j] for i in range(3) for j in range(4)], dur=2.5)), (.7, hl("M", row=3, color=4, dur=2.5)), gap=.95)

# ---- trap + takeaway
V.line("The trap: going back to the first matrix. In step b, row b was already updated. Always use the newest row.",
       r"The trap: using the *old* row $b$. Always take the *newest* one.",
       (0, clear()), (.1, add("b1", "tex", tex=r"\text{row }c\text{ or old row }b:\;(0,1,0,0)\lor(1,0,0,0)=(1,1,0,0)", x=960, y=420, size=74, align="center")),
       (.4, cross("b1")), (.4, pip("worried")),
       (.6, add("b2", "tex", tex=r"\text{row }c\text{ or new row }b:\;(0,1,0,0)\lor(1,0,1,1)=(1,1,1,1)", x=960, y=620, size=74, align="center", color=3)),
       head=("Watch out", "Always use the newest matrix", 4), gap=.9)
V.line("So remember. For each point in order: look down its column. Every row with a one there gets the point's row.",
       r"Look down its *column*. Every row with a $1$ gets its *row*.",
       (0, clear()), (.12, add("r1", "text", text=r"for $k=a,\ b,\ c,\ d$ in order:", x=200, y=390, size=68)), (.42, add("r2", "text", text=r"1.  look down *column $k$*", x=200, y=520, size=68)),
       (.62, add("r3", "text", text=r"2.  each row with a $1$ there: or in *row $k$*", x=200, y=650, size=68)),
       head=("Remember", "Column asks, row answers", 3))
V.line("And write the matrix after every step. That way small slips cost little.",
       r"Write *$W_1,W_2,W_3,W_4$*: the matrix after each step.",
       (.1, add("r4", "text", text=r"3.  write the matrix $W_k$ after each step", x=200, y=780, size=68)), (.75, pip("cheer")))

V.notes(understand="Warshall finds the transitive closure by allowing one more middle stop at a time. If i reaches k and k reaches j, then i reaches j through k.",
        remember=["Start with W₀ = M_R. In step k: every row with a 1 in column k gets row k or-ed in. The last matrix is the matrix of R*.",
                  "A 1 never turns back into a 0. A column or row k full of zeros changes nothing.",
                  "It costs about n³ steps; multiplying matrices the naive way costs about n⁴."],
        trap="Using the original matrix in a later step. Always read column k and row k from the newest matrix.",
        check=("Use Warshall for R = {(1, 2), (2, 1), (2, 3)} on {1, 2, 3}.",
               "W₀ = [0 1 0; 1 0 1; 0 0 0]. k = 1: row 2 gets row 1: [0 1 0; 1 1 1; 0 0 0]. k = 2: rows 1 and 2 get row 2: [1 1 1; 1 1 1; 0 0 0]. k = 3: row 3 is zero, no change. So 1 and 2 reach everything, 3 reaches nothing."))
V.save()
