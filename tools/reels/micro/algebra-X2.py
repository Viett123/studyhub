from dsl import *
V = Video("algebra-X2", topic="X2", title="The inverse of a matrix", next="Next: determinants", poster=13)
F = lambda a, b: r"$\tfrac{%s}{%s}$" % (a, b)
N = lambda a, b: r"$-\tfrac{%s}{%s}$" % (a, b)

# ---- hook
V.line("A secret X goes into a machine. The machine multiplies it by A, and out comes B. How do you get X back?",
       r"In goes $x$, out comes $b=Ax$. *How do you get $x$ back?*",
       (.02, add("x", "box", value="$x$", x=300, y=450, w=220, h=190, size=100, color=2)), (.3, add("a1", "arrow", **{"from": [540, 545], "to": [810, 545]}, color="ink", width=8)),
       (.3, add("mA", "box", value="$A$", x=830, y=430, w=260, h=230, size=110, color=0)), (.6, add("a2", "arrow", **{"from": [1110, 545], "to": [1380, 545]}, color="ink", width=8)),
       (.65, add("b", "box", value="$b$", x=1400, y=450, w=220, h=190, size=100, color=3)), (.8, hl("x", dur=2)), (0, pip("wave")), (.85, pip("think")),
       head=("The question", "How do you get x back?"))
V.line("With numbers, you'd divide. Three X is twelve, so X is four. And dividing by three means multiplying by one third.",
       r"With numbers: multiply by *$\tfrac13$* to undo the 3.",
       (0, clear()), (.15, add("n", "steps", lines=[r"3\,x&=12", r"{\color{cyan}{\tfrac13}}\cdot 3\,x&={\color{cyan}{\tfrac13}}\cdot 12", r"x&=4"], x=620, y=400, size=100)), (.6, set_("n", n=2)), (.92, set_("n", n=3)))
V.line("You can't divide by a matrix. But often there is a matrix that runs A backwards. It's called A inverse.",
       r"*$A^{-1}$* is the matrix that *undoes* $A$.",
       (0, clear()), (.05, add("x", "box", value="$x$", x=300, y=450, w=220, h=190, size=100, color=2)), (.05, add("b", "box", value="$b$", x=1400, y=450, w=220, h=190, size=100, color=3)),
       (.15, add("f", "arrow", **{"from": [540, 480], "to": [1380, 480]}, via=[[660, 420], [800, 390], [960, 380], [1120, 390], [1260, 420]], color=0, width=8)), (.2, add("fA", "tex", tex="A", x=960, y=350, size=92, align="center", color="ink")),
       (.55, add("g", "arrow", **{"from": [1380, 610], "to": [540, 610]}, via=[[1260, 670], [1120, 700], [960, 710], [800, 700], [660, 670]], color="cyan", width=8)), (.88, add("gA", "tex", tex="A^{-1}", x=960, y=815, size=92, align="center", color="cyan")), (.9, pip("point", look=[960, 760])),
       head=("The idea", "A matrix that runs backwards"))
V.line("Go forward with A, then back with A inverse, and nothing has changed. The matrix that changes nothing is the identity, I.",
       r"There and back changes nothing: $A^{-1}A=$ *$I$*, the identity.",
       (.08, pulse("f")), (.25, pulse("g")), (.42, hl("x", dur=1.2)), (.44, clear()), (.45, add("id", "tex", tex=r"A^{-1}A\;=\;I\;=", x=330, y=598, size=120)), (.75, add("I", "matrix", rows=[[1, 0], [0, 1]], x=1130, y=420, size=100)), (.85, hl("I", diag=True, dur=2)), (.85, pip("nod")), gap=.9)

# ---- does it exist
V.line("Can you always go back? No. Look at this matrix. Two different inputs land on the same output.",
       r"Not always! *Two inputs*, one output.",
       (0, clear()), (.2, add("S", "matrix", rows=[[1, 2], [2, 4]], x=170, y=420, size=100)), (.6, add("g", "graph", nodes={"p": [900, 420], "q": [900, 690], "r": [1420, 555]}, names={"p": "$(2,0)$", "q": "$(0,1)$", "r": "$(2,4)$"}, r=95, size=56, edges=[])),
       (.72, set_("g", addEdge="p>r")), (.82, set_("g", addEdge="q>r")), (.9, set_("g", node="r", color=4)), (.15, pip("think")),
       head=("The test", "Can you always go back?"))
V.line("If you only see two four, you can't tell which one it was. So there's no inverse.",
       r"From $(2,4)$ you can't tell where you started: *no inverse*.",
       (.15, hl("g", node="r", dur=2)), (.35, hl("g", node=["p", "q"], dur=2)), (.5, pip("worried")), (.75, cross("S")))
V.line("The test is the determinant. For two by two, it's [a] d minus b c. Here, that's four minus four, so zero.",
       r"$ad-bc=1\cdot 4-2\cdot 2=0$: *no inverse*.",
       (.1, rm("g")), (.25, add("d", "steps", lines=[r"\det A&=ad-bc", r"&=1\cdot 4-2\cdot 2", r"&=0"], x=850, y=450, size=92)), (.55, set_("d", n=2)), (.55, hl("S", cells=[[0, 0], [1, 1]], dur=1.2)), (.65, hl("S", cells=[[0, 1], [1, 0]], color=2, dur=1.2)), (.75, set_("d", n=3)))
V.line("Zero means no inverse. Anything else means there is one.",
       r"For a square matrix: *$\det A\neq 0$* means the inverse exists.",
       (.05, clear()), (.15, add("e", "tex", tex=r"\det A\neq 0\;\Longleftrightarrow\;A^{-1}\text{ exists}", x=960, y=580, size=112, align="center")), (.6, pip("nod")), gap=.9)

# ---- why Gauss-Jordan works
V.line("How do we find it? Write A on the left and I on the right. Use row steps until the left side becomes I.",
       r"Start with $(A\mid I)$. Row steps, until the *left side is $I$*.",
       (0, clear()), (.2, add("p1", "tex", tex=r"(\,\cssId{l}{A}\;\mid\;\cssId{r}{I}\,)", x=390, y=580, size=130, align="center")), (.5, add("ar", "arrow", **{"from": [690, 540], "to": [1130, 540]}, color="cyan", width=8)), (.53, add("rt", "text", text="row steps", x=905, y=490, size=54, align="center")),
       (.8, add("p2", "tex", tex=r"(\,\cssId{l}{I}\;\mid\;\cssId{r}{{\color{cyan}{A^{-1}}}}\,)", hide=["r"], x=1480, y=580, size=130, align="center")), head=("The method", "Let the row steps build it"))
V.line("Why does that work? Together, the steps turn A into I. So together, they are the undo matrix.",
       r"The steps turn $A$ into $I$: together they *are* the undo matrix.",
       (.05, pip("think")), (.35, hl("p1", part="l", dur=2.5)), (.48, hl("p2", part="l", dur=2.5)), (.6, pulse("ar")), (.75, set_("rt", text=r"steps = *undo $A$*")))
V.line("The same steps also hit I on the right. Undo, times I, is just undo. So the right side becomes A inverse.",
       r"On the right: $A^{-1}\cdot I=$ *$A^{-1}$*. The steps write it down for you.",
       (.15, hl("p1", part="r", dur=2.5)), (.35, pulse("ar")), (.4, add("u", "tex", tex=r"{\color{cyan}{A^{-1}}}\cdot I={\color{cyan}{A^{-1}}}", x=905, y=780, size=96, align="center")), (.85, set_("p2", show="r")), (.9, hl("p2", part="r", dur=2)), (.92, pip("nod")), gap=1)

# ---- example
V.line("Let's do one. The determinant is five minus eight, minus three. Not zero, so go.",
       r"$\det A=1\cdot 5-2\cdot 4=-3\neq 0$. *Go!*",
       (0, clear()), (.05, add("M", "matrix", rows=[[1, 2, 1, 0], [4, 5, 0, 1]], aug=2, x=430, y=400, size=120)), (.35, hl("M", cells=[[0, 0], [1, 1]], dur=1.2)), (.5, hl("M", cells=[[0, 1], [1, 0]], color=2, dur=1.2)),
       head=("Example from the lecture", "Turn the left side into I"))
V.line("Row two starts with four, so take away four times row one. All four columns.",
       r"*$R_2-4R_1$*, all four columns.", (.2, set_("M", op=[1, "$R_2-4R_1$"])), (.7, set_("M", row=1, vals=[0, -3, -4, 1])), (.1, pip("write")))
V.line("We need a one in the corner. So divide row two by minus three.",
       r"Make this a 1: *$R_2:(-3)$*",
       (.1, set_("M", op=[])), (.15, hl("M", cell=[1, 1], color=4, dur=1.8)), (.5, set_("M", op=[1, "$R_2:(-3)$"])), (.85, set_("M", row=1, vals=[0, 1, F(4, 3), N(1, 3)])))
V.line("And clear the two above it. Row one, minus two times row two.",
       r"Clear the 2: *$R_1-2R_2$*",
       (.05, set_("M", op=[])), (.15, hl("M", cell=[0, 1], color=4, dur=1.8)), (.5, set_("M", op=[0, "$R_1-2R_2$"])), (.88, set_("M", row=0, vals=[1, 0, N(5, 3), F(2, 3)])), gap=.8)
V.line("The left side is I. So the right side is A inverse.",
       r"Left side $I$, so the right side is *$A^{-1}$*.",
       (.02, set_("M", op=[])), (.15, hl("M", cells=[[0, 0], [0, 1], [1, 0], [1, 1]], dur=1.4)), (.6, hl("M", cells=[[0, 2], [0, 3], [1, 2], [1, 3]], color=3, dur=2.5)), (.7, pip("cheer")), gap=.9)

# ---- shortcut + use
V.line("Only for two by two, there's a shortcut. Swap [a] and d, put a minus on b and c, and divide by the determinant.",
       r"Only $2\times 2$: *swap* $a,d$, *minus* on $b,c$, *divide* by $\det A$.",
       (0, clear()), (.05, add("K", "matrix", rows=[[1, 2], [4, 5]], label="$A=$", x=170, y=410, size=100)), (.35, add("L", "matrix", rows=[[5, "$\\cdot$"], ["$\\cdot$", 1]], label=r"$A^{-1}=\frac{1}{-3}$", x=890, y=410, size=100)), (.37, hl("L", diag=True, dur=1.6)), (.37, hl("K", diag=True, dur=1.6)),
       (.6, set_("L", cell=[0, 1], val=-2)), (.62, set_("L", cell=[1, 0], val=-4)), (.62, hl("K", cells=[[0, 1], [1, 0]], color=2, dur=1.6)), (.9, pip("nod")), head=("Shortcut", "The two by two trick"))
V.line("Now X comes back: it is A inverse times B. Say B is three, six. Row times column gives minus one, and two.",
       r"$x=A^{-1}b$. For $b=(3,6)$: *$x=(-1,2)$*.",
       (0, clear()), (.1, add("s", "tex", tex=r"x=A^{-1}\,b", x=960, y=370, size=110, align="center")), (.25, add("I2", "matrix", rows=[[N(5, 3), F(2, 3)], [F(4, 3), N(1, 3)]], label="$x=$", x=250, y=490, size=100)), (.45, add("bv", "matrix", rows=[[3], [6]], x=965, y=490, size=100)), (.68, hl("I2", row=0, dur=1.2)), (.82, hl("I2", row=1, dur=1.4)), (.68, hl("bv", dur=2.6)), (.62, add("xv", "matrix", rows=[["$\\cdot$"], ["$\\cdot$"]], label="$=$", x=1190, y=490, size=100)), (.8, set_("xv", cell=[0, 0], val=-1)), (.95, set_("xv", cell=[1, 0], val=2)),
       head=("Use it", "Solve Ax = b"), gap=.8)

# ---- trap + takeaway
V.line("The trap: the side matters. A inverse goes on the left of B, because A stood on the left of X.",
       r"$A$ stood on the *left*, so $A^{-1}$ goes on the *left* too.",
       (0, clear()), (.12, add("bad", "tex", tex=r"x=b\,A^{-1}", x=560, y=560, size=120, align="center")), (.25, cross("bad")), (.2, pip("worried")), (.45, add("ok", "tex", tex=r"x=A^{-1}\,b", x=1330, y=560, size=120, align="center", color=3)), head=("Watch out", "Left stays left", 4), gap=.8)
V.line("So: determinant first. Then turn A I into I A inverse. And multiply back to check that you get I.",
       r"*$\det\neq 0$*, then $(A\mid I)\to(I\mid A^{-1})$, then *check*.",
       (0, clear()), (.05, add("r1", "text", text=r"1.  $\det A\neq 0$ ?", x=300, y=400, size=80)), (.3, add("r2", "text", text=r"2.  $(A\mid I)\;\to\;(I\mid A^{-1})$", x=300, y=550, size=80)), (.65, add("r3", "text", text=r"3.  check: $A\cdot A^{-1}=I$", x=300, y=700, size=80)), (.85, pip("cheer")), head=("Remember", "Test, reduce, check", 3))

V.notes(understand="A⁻¹ is the matrix that undoes A. It exists exactly when A never sends two different inputs to the same output, and the determinant tests that: det A ≠ 0.",
        remember=["For a square matrix A: A⁻¹ exists ⇔ det A ≠ 0.", "Any size: row-reduce (A | I) to (I | A⁻¹). Only 2 × 2: 1/(ad − bc) · [d −b; −c a].", "Ax = b has the one solution x = A⁻¹b. Check by multiplying A·A⁻¹ = I."],
        trap="Writing the factors in the wrong order: x = A⁻¹b (not bA⁻¹), and (AB)⁻¹ = B⁻¹A⁻¹ (the order flips).",
        check=("Find the inverse of [1 1 0; 0 1 2; 0 0 1] with (A | I).", "R₂ − 2R₃ gives the right-hand row (0, 1, −2). Then R₁ − R₂ gives (1, −1, 2). So A⁻¹ = [1 −1 2; 0 1 −2; 0 0 1]."))
V.save()
