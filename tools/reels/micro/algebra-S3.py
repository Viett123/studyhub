from dsl import *
V = Video("algebra-S3", topic="S3", title="The null space", next="Next: matrix operations", poster=13)

# ---- hook
V.line("Think of a matrix as a machine. A vector goes in, and a vector comes out. Which inputs come out as zero?",
       r"A matrix is a machine. Which inputs come out as *zero*?",
       (0, add("b1", "box", x=220, y=430, w=300, h=200, value="$x=\\;?$", size=80, color=2, label="in")), (.15, add("a1", "arrow", **{"from": [540, 530], "to": [750, 530]}, color="cyan", width=8)),
       (.2, add("b2", "box", x=770, y=400, w=380, h=260, value="$A$", size=130, color=0)), (.45, add("a2", "arrow", **{"from": [1170, 530], "to": [1380, 530]}, color="cyan", width=8)),
       (.5, add("b3", "box", x=1400, y=430, w=300, h=200, value="", size=90, color=3, label="out")), (.9, set_("b3", value="$0$")), (.05, pip("wave")), (.75, pip("think")),
       head=("The question", "Which inputs become zero?"))
V.line("As an equation, that's A x equals zero. All its solutions together are called the null space of A.",
       r"All solutions of $Ax=0$: the *null space* $\text{Nul}(A)$.",
       (.05, pulse("a1")), (.2, pulse("a2")), (.35, clear()), (.4, add("q", "tex", tex=r"Ax=0", x=960, y=490, size=150, align="center")), (.75, add("n", "text", text=r"all solutions = *null space*", x=960, y=680, size=76, align="center")), gap=.9)

# ---- intuition: the squash
V.line("Here's what that looks like. This matrix takes the whole plane, and squashes it flat onto a line.",
       r"This matrix *squashes* the plane onto a line.",
       (0, clear()), (.05, add("p", "plane", x=610, y=560, unit=92, xr=[-2, 2], yr=[-2, 2], ticks=False)), (.12, add("A", "matrix", rows=[[1, 2], [0, 0]], x=1300, y=270, size=92, label="$A=$")),
       (.2, add("w", "vec", on="p", to=[1, 1], tf=True, color="cyan", width=9)), (.27, add("z", "vec", on="p", to=[-2, 1], tf=True, color=2, width=10)),
       (.65, set_("p", m=[1, 2, 0, 0], dur=1.6)),
       head=("The idea", "Some arrows get crushed"))
V.line("The blue arrow survived. But the orange one is gone. It was minus two, one, and it landed exactly on zero.",
       r"The orange arrow $(-2,1)$ landed exactly on *zero*.",
       (.05, hl("w", dur=2)), (.3, add("o", "pt", on="p", at=[0, 0], r=18, color=2)), (.55, add("k", "steps", lines=[r"-2+2\cdot 1&=0"], n=1, x=1160, y=650, size=84)), (.35, pip("wow")))
V.line("Let's undo that. Every multiple of the orange arrow gets crushed too. So here the null space is this whole line through zero.",
       r"Every *multiple* is crushed too: a whole *line through 0*.",
       (.02, rm("o")), (.05, set_("p", m=[1, 0, 0, 1], dur=1.2)), (.4, hl("z", dur=2)), (.45, add("ln", "vec", on="p", **{"from": [2.5, -1.25]}, to=[-2.5, 1.25], color=2, head=False, width=5)),
       (.75, add("nl", "text", text=r"*null space*", x=1160, y=780, size=64)), gap=.8)
V.line("And zero itself is always in there, because A times zero is zero. So this kind of system always has a solution.",
       r"*$x=0$ always works*: $Ax=0$ is never inconsistent.",
       (.1, add("o", "pt", on="p", at=[0, 0], r=18, color="yellow")), (.12, hl("o", dur=2)), (.7, pip("nod")), gap=.9)

# ---- exam example
V.line("Now an exam question. Find a basis: the few vectors that build every solution. And the dimension: how many there are.",
       r"Exam 2022: a *basis* and the *dimension* of $\text{Nul}(A)$.",
       (0, clear()), (.1, add("M", "matrix", rows=[[1, 0, 2, 0, -1], [0, 1, 3, 0, 2], [0, 0, 0, 3, 9], [1, 0, 2, 0, -1]], x=150, y=300, size=88)), (.5, pip("think")),
       head=("Exam 2022", "Step 1: find the free variables"))
V.line("Row four is a copy of row one. Subtract, and it's gone. And divide row three by three.",
       r"$R_4-R_1$, then $\frac13R_3$.",
       (.02, hl("M", row=0, dur=1.6)), (.02, hl("M", row=3, dur=1.6)), (.3, set_("M", op=[3, r"$R_4-R_1$"])), (.45, set_("M", row=3, vals=[0, 0, 0, 0, 0])), (.62, set_("M", op=[2, r"$\frac13R_3$"])), (.85, set_("M", row=2, vals=[0, 0, 0, 1, 3])))
V.line("Mark the pivots: columns one, two and four. Columns three and five have none. So x three and x five are free. You choose them.",
       r"Pivots: columns 1, 2, 4. So *$x_3$ and $x_5$ are free*.",
       (0, set_("M", op=[])), (.12, set_("M", mark=[[0, 0]])), (.18, set_("M", mark=[[1, 1]])), (.24, set_("M", mark=[[2, 3]])), (.4, hl("M", col=2, color=2, dur=3.5)), (.45, hl("M", col=4, color=2, dur=3.5)),
       (.7, add("fr", "text", text=r"$x_3,\,x_5$ *free*", x=1230, y=480, size=84)), (.9, pip("nod")), gap=.9)
V.line("Each row says: this adds up to zero. So row one gives x one equals minus two x three, plus x five.",
       r"Row 1: $x_1+2x_3-x_5=0$, so $x_1=-2x_3+x_5$.",
       (.05, hl("M", row=0, dur=3)), (.4, rm("fr")), (.45, add("e", "steps", lines=[r"x_1&=-2x_3+x_5", r"x_2&=-3x_3-2x_5", r"x_4&=-3x_5"], n=1, x=1120, y=400, size=76, lh=.75)),
       head=("Exam 2022", "Step 2: solve for the others"))
V.line("Row two and row three work the same way. Everything else moves to the other side and changes its sign.",
       r"Move to the other side, *change the sign*.",
       (.02, hl("M", row=1, dur=1.8)), (.15, set_("e", n=2)), (.3, hl("M", row=2, dur=1.8)), (.42, set_("e", n=3)), (.8, pip("write")))
V.line("Now treat the free variables like two switches. First: x three on, x five off. One and zero.",
       r"Switch $x_3$ *on*, $x_5$ *off*: $x_3=1,\;x_5=0$.",
       (0, rm("M")), (.02, move("e", x=130, y=440)), (.35, add("v1", "matrix", rows=[["$\\cdot$"], ["$\\cdot$"], ["1"], ["$\\cdot$"], ["0"]], x=960, y=330, size=70, mark=[[2, 0], [4, 0]], markColor="yellow")), (.45, add("h1", "text", text="$x_3$ on", x=1020, y=295, size=52, align="center", color=2)),
       head=("Exam 2022", "Step 3: one switch at a time"))
V.line("Then x one is minus two, x two is minus three, and x four is zero. That's our first vector.",
       r"$x_1=-2,\;x_2=-3,\;x_4=0$: the *first vector*.",
       (.05, hl("e", line=0, dur=1.5)), (.12, set_("v1", cell=[0, 0], val="−2")), (.3, hl("e", line=1, dur=1.5)), (.38, set_("v1", cell=[1, 0], val="−3")), (.55, hl("e", line=2, dur=1.5)), (.62, set_("v1", cell=[3, 0], val="0")), (.9, pip("nod")))
V.line("Now the other way round. x three off, x five on. We get one, minus two, zero, minus three, one.",
       r"Now $x_3=0,\;x_5=1$: the *second vector*.",
       (.25, add("v2", "matrix", rows=[["$\\cdot$"], ["$\\cdot$"], ["0"], ["$\\cdot$"], ["1"]], x=1300, y=330, size=70, mark=[[2, 0], [4, 0]], markColor="yellow")), (.3, add("h2", "text", text="$x_5$ on", x=1360, y=295, size=52, align="center", color=2)),
       (.55, set_("v2", cell=[0, 0], val="1")), (.65, set_("v2", cell=[1, 0], val="−2")), (.82, set_("v2", cell=[3, 0], val="−3")), gap=.8)
V.line("Why are two enough? Any solution is x three times the first, plus x five times the second. Neither one is wasted. That's a basis.",
       r"Every solution is $x_3v_1+x_5v_2$: that's a *basis*.",
       (.02, rm("e")), (.05, add("b", "tex", tex=r"x=x_3\,v_1+x_5\,v_2", x=130, y=500, size=84)), (.1, set_("h1", text="$v_1$")), (.1, set_("h2", text="$v_2$")), (.3, hl("v1", dur=2)), (.45, hl("v2", dur=2)), (.85, pip("cheer")))
V.line("And the dimension is the number of free variables. Two.",
       r"Dimension = number of *free variables* = *2*.",
       (.15, add("d", "tex", tex=r"\dim\,\text{Nul}(A)=2", x=130, y=660, size=84, color=3)), (.6, hl("d", dur=2)), gap=1.1)

# ---- trap + takeaway
V.line("The trap: counting the pivots. Three is the rank. Five columns minus three pivots leaves two.",
       r"Trap: 3 pivots is the *rank*. The dimension is $5-3=2$.",
       (0, clear()), (.1, add("bad", "tex", tex=r"\dim\,\text{Nul}(A)=3", x=960, y=450, size=100, align="center")), (.15, pip("worried")), (.35, cross("bad")), (.6, add("ok", "tex", tex=r"\dim\,\text{Nul}(A)=5-3=2", x=960, y=680, size=100, align="center", color=3)),
       head=("Watch out", "Count the free ones", 4), gap=.9)
V.line("So: find the free variables. Switch them on one at a time. Each switch gives one basis vector.",
       r"One *switch* per free variable, one *basis vector* per switch.",
       (0, clear()), (.08, add("f1", "text", text="1.  find the free variables", x=200, y=430, size=72)), (.35, add("f2", "text", text="2.  switch them on, one at a time", x=200, y=560, size=72)), (.7, add("f3", "text", text="3.  each switch = one basis vector", x=200, y=690, size=72)), (.9, pip("cheer")), head=("Remember", "One switch, one vector", 3))

V.notes(understand="The null space collects every input that the matrix crushes to zero. It always contains 0. Every free variable is one direction in which you can move without leaving it, so the free variables count its dimension.",
        remember=["Reduce A, mark the pivots, solve the pivot variables in terms of the free ones.",
                  "Basis: set one free variable to 1 and the others to 0, once for each free variable.",
                  "dim Nul(A) = number of columns − number of pivots (rank)."],
        trap="Giving the number of pivots as the dimension, or losing a sign when you move a term to the other side. Check: A times each basis vector must be 0.",
        check=("Find a basis and the dimension of the solution space of x + 2y − z + 2t = 0, 2x + 4y + z − 2t = 0, 3x + 6y + 2z − 6t = 0 (exam 2020).",
               "Reducing gives x + 2y = 0, z = 0, t = 0. Only y is free. With y = 1 we get the basis **{(−2, 1, 0, 0)}**, dimension **1**."))
V.save()
