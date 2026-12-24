from dsl import *
V = Video("algebra-D2", topic="D2", title="Cramer's rule", next="Next: vector spaces", poster=7)
A = [[1, 2, 1], [-2, 1, -2], [2, 5, -1]]

# ---- hook
V.line("Three equations, three unknowns. But the question only asks for X two. Do you have to solve everything?",
       r"Three unknowns, but you only want *$x_2$*.",
       (0, add("sys", "steps", lines=[r"x_1+2x_2+x_3&=-3", r"-2x_1+x_2-2x_3&=6", r"2x_1+5x_2-x_3&=3"], n=3, x=300, y=440, size=92, lh=.5)), (.55, add("w", "tex", tex=r"x_2=\;?", x=1290, y=570, size=120, color="cyan")), (.6, hl("w", dur=2)), (0, pip("wave")), (.8, pip("think")),
       head=("The question", "Can you get just one unknown?"))
V.line("No. Cramer's rule gives you one unknown as one fraction: a determinant over a determinant.",
       r"*Cramer's rule*: one unknown, one fraction.",
       (.1, clear()), (.12, add("fr", "tex", tex=r"\text{one unknown}\;=\;\frac{\cssId{a}{\det(\ldots)}}{\cssId{b}{\det A}}", x=960, y=580, size=120, align="center")), (.7, hl("fr", part="a", dur=1.3)), (.85, hl("fr", part="b", dur=1.5)), (.5, pip("nod")), gap=.9)

# ---- why it is true: areas
O = [0, 0]
V.line("Let's see why, on a tiny system. Read it by columns: X times column one, plus Y times column two, gives B.",
       r"By columns: *$x\,a_1+y\,a_2=b$*",
       (0, clear()), (.08, add("s", "steps", lines=[r"2x+y&=5", r"x+2y&=4"], n=2, x=1010, y=350, size=92)), (.25, add("p", "plane", x=200, y=810, unit=90, xr=[0, 7], yr=[0, 6], ticks=False)), (.27, add("box", "poly", on="p", pts=[O, O, O, O], color=0, fill=.35)),
       (.52, add("a1", "vec", on="p", to=[2, 1], label="$a_1$", color="cyan", ld=45)), (.7, add("a2", "vec", on="p", to=[1, 2], label="$a_2$", color="yellow", ld=45)), (.92, add("b", "vec", on="p", to=[5, 4], label="$b$", color=2, dash=True, ld=45)),
       (.5, add("eq", "tex", tex=r"x\,\binom21+y\,\binom12=\binom54", x=1010, y=660, size=76)), head=("Why it works", "Compare two areas"))
V.line("The two columns span a box. Its area is the determinant of A: four minus one, three.",
       r"Area of the box: $\det A=2\cdot 2-1\cdot 1=$ *3*",
       (.15, set_("box", flat=[0, 0, 2, 1, 3, 3, 1, 2])), (.2, set_("b", fade=.35)), (.3, hl("box", dur=2.5)), (0, rm("eq")), (.55, add("e", "steps", lines=[r"\text{area}&=\det A=3", r"\text{area}&=x\cdot\det A"], n=1, x=1010, y=620, size=84)))
V.line("Now make the first side X times as long. Then the area is X times as big.",
       r"First side *times $x$*: the area is *times $x$*.",
       (.2, set_("a1", to=[4, 2], label=r"$x\,a_1$")), (.2, set_("box", flat=[0, 0, 4, 2, 5, 4, 1, 2])), (.6, hl("box", dur=2)), (.7, set_("e", n=2)), (.75, hl("e", line=1, dur=2)))
V.line("Then slide that side, in the direction of column two. It lands exactly on B. And sliding doesn't change the area.",
       r"Add $y\,a_2$: the side *slides* onto $b$. Same area!",
       (.05, hl("a2", dur=1.8)), (.15, add("rail", "line", pts=[[545, 660], [755, 240]], color="yellow", dash=True, width=4)),
       (.3, set_("a1", to=[5, 4], label="$b$")), (.3, set_("box", flat=[0, 0, 5, 4, 6, 6, 1, 2])), (.31, rm("b")), (.65, hl("box", dur=2.5)), (.4, pip("wow")), gap=.8)
V.line("So the box made of B and column two has area X times the determinant of A. Divide, and you have X.",
       r"$\det(b,a_2)=x\cdot\det A$. *Divide* to get $x$.",
       (0, rm("e", "rail")), (.1, hl("a1", dur=1.5)), (.2, hl("a2", dur=1.5)), (.12, add("d1", "matrix", rows=[[5, 1], [4, 2]], bracket="|", x=1010, y=530, size=88)), (.5, add("d2", "tex", tex=r"=x\cdot 3", x=1330, y=686, size=88)), (.6, hl("d2", dur=2)), (.85, pip("nod")))
V.line("In numbers: five times two, minus one times four, is six. Six over three is two. So X is two.",
       r"$5\cdot 2-1\cdot 4=6$, so *$x=\frac63=2$*",
       (.1, hl("d1", diag=True, dur=1.5)), (.32, hl("d1", cells=[[0, 1], [1, 0]], color=2, dur=1.5)), (.5, set_("d2", tex=r"=6")), (.65, set_("d2", tex=r"=6,\;\;x=\tfrac{6}{3}")), (.85, add("d3", "tex", tex=r"x=2", x=1330, y=850, size=100, color="cyan")), (.9, pip("cheer")), gap=1)

# ---- the rule
V.line("That's the whole rule. For the first unknown, replace column one by B. For the second unknown, replace column two.",
       r"Unknown number $i$: *replace column $i$ by $b$*.",
       (0, clear()), (.08, add("R", "tex", tex=r"x_i=\frac{\cssId{t}{\det A_i}}{\cssId{u}{\det A}}", x=150, y=590, size=120)), (.3, hl("R", part="t", dur=2)),
       (.28, add("m1", "matrix", rows=[[5, 1], [4, 2]], label="$A_1=$", x=1000, y=290, size=90)), (.45, hl("m1", col=0, dur=2)), (.68, add("m2", "matrix", rows=[[2, 5], [1, 4]], label="$A_2=$", x=1000, y=590, size=90)), (.85, hl("m2", col=1, dur=2)),
       head=("The rule", "Replace one column by b"))
V.line("We divide by the determinant of A. So it must not be zero. Then there is exactly one solution.",
       r"*$\det A\neq 0$*: exactly one solution.",
       (.1, hl("R", part="u", dur=2.5)), (.35, rm("m1", "m2")), (.45, add("c1", "text", text=r"$\det A\neq 0$ :  *one solution*", x=880, y=500, size=57)))
V.line("If it is zero, there's no solution or infinitely many. Then use elimination.",
       r"$\det A=0$: *none or infinitely many*. Use elimination.",
       (.05, add("c2", "text", text=r"$\det A=0$ :  none or infinitely many", x=880, y=640, size=57)), (.3, hl("c2", dur=2)), (.5, pip("worried")), gap=.9)

# ---- exam
V.line("Back to the exam question. First, the determinant of A. Go along row one.",
       r"First $\det A$, along *row 1*.",
       (0, clear()), (.1, add("A", "matrix", rows=A, label="$A=$", x=90, y=310, size=80)), (.4, add("bb", "matrix", rows=[[-3], [6], [3]], label="$b=$", x=720, y=310, size=80)), (.8, hl("A", row=0, dur=2)),
       head=("Practice test, question 2", "Find only the second unknown"))
V.line("One times nine, minus two times six, plus one times minus twelve. That's minus fifteen. Not zero, so there's exactly one solution.",
       r"$1\cdot 9-2\cdot 6+1\cdot(-12)=$ *$-15$* $\neq 0$",
       (0, set_("A", dim={"row": 0, "col": 0})), (.04, add("q", "tex", tex=r"\det A=\cssId{a}{9}\cssId{b}{\,-\,12}\cssId{c}{\,-\,12}\cssId{d}{\,=-15}", hide=["b", "c", "d"], x=330, y=830, size=92)), (.18, set_("A", dim={"row": 0, "col": 1})), (.22, set_("q", show="b")), (.36, set_("A", dim={"row": 0, "col": 2})), (.44, set_("q", show="c")), (.6, set_("A", dim=None)), (.62, set_("q", show="d")), (.8, pip("nod")), gap=.8)
V.line("We want X two. So B moves into column two. The other columns stay.",
       r"$x_2$: put $b$ into *column 2*.",
       (0, rm("q")), (.2, hl("A", col=1, dur=2)), (.35, hl("bb", dur=1.8)), (.4, add("A2", "matrix", rows=A, label="$A_2=$", x=1120, y=310, size=80)), (.62, set_("A2", rows=[[1, -3, 1], [-2, 6, -2], [2, 3, -1]])), (.6, pip("point", look=[1450, 480])))
V.line("Now look before you calculate. Row two is minus two times row one. The box is flat, so this determinant is zero.",
       r"$R_2=-2R_1$: the box is *flat*, $\det A_2=$ *0*",
       (.25, hl("A2", row=1, dur=3)), (.45, hl("A2", row=0, dur=2.5, color="yellow")), (.75, add("z", "tex", tex=r"\det A_2=0", x=330, y=830, size=92)), (.8, hl("z", dur=2)))
V.line("So X two is zero over minus fifteen. That's zero. And we never needed X one or X three.",
       r"$x_2=\frac{0}{-15}=$ *0*. Done.",
       (.05, set_("z", tex=r"x_2=\frac{0}{-15}=0")), (.4, hl("z", dur=2.5)), (.5, pip("cheer")), gap=1)

# ---- trap + takeaway
V.line("Careful: the determinant of A always goes at the bottom. And B replaces a column, never a row.",
       r"*$\det A$ at the bottom*. $b$ replaces a *column*.",
       (0, clear()), (.1, add("bad", "tex", tex=r"x_i=\frac{\det A}{\det A_i}", x=520, y=570, size=120, align="center")), (.25, cross("bad")), (.15, pip("worried")), (.4, add("ok", "tex", tex=r"x_i=\frac{\det A_i}{\det A}", x=1300, y=570, size=120, align="center", color=3)), (.6, hl("ok", dur=2)), head=("Watch out", "Don't turn it upside down", 4), gap=.8)
V.line("Use Cramer when you want one unknown, or when there's a letter in the matrix.",
       r"Cramer: *one unknown* wanted, or a *letter* in the matrix.",
       (0, clear()), (.15, add("r1", "text", text=r"one unknown wanted, or a letter: *Cramer*", x=230, y=430, size=68)), (.5, hl("r1", dur=2)), head=("Remember", "When and how", 3))
V.line("For all unknowns, elimination is faster. And always check first that the determinant isn't zero.",
       r"First check *$\det A\neq 0$*.",
       (.05, add("r2", "text", text=r"all unknowns: *elimination*", x=230, y=570, size=68)), (.55, add("r3", "text", text=r"first check: $\det A\neq 0$", x=230, y=710, size=68)), (.85, pip("cheer")))

V.notes(understand="Replacing column i by b gives a box whose area is xᵢ times the area of the original box. So xᵢ is the ratio of the two determinants.",
        remember=["det A ≠ 0 ⇔ exactly one solution for every b.", "xᵢ = det Aᵢ / det A, where Aᵢ is A with column i replaced by b.", "Best for one unknown or a parameter. For everything, elimination is faster."],
        trap="Using Cramer when det A = 0. Then the system has no solution or infinitely many, and only elimination decides which.",
        check=("Solve 3x + 2y = 7, x + 4y = 9 with Cramer's rule.", "det A = 12 − 2 = 10. x = (7·4 − 2·9)/10 = 10/10 = 1. y = (3·9 − 7·1)/10 = 20/10 = 2. Check: 3 + 4 = 7 and 1 + 8 = 9."))
V.save()
