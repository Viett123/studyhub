from dsl import *
V = Video("algebra-D1b", topic="D1", title="Determinant shortcuts", part="Part 2 of 2", next="Next: Cramer's rule", poster=4)
FP = [[.25, .15], [.25, .85], [.75, .85], [.75, .7], [.42, .7], [.42, .57], [.65, .57], [.65, .42], [.42, .42], [.42, .15]]
def stage(f=0, m=(3, 1, 0, 2)):
    return [(f, add("bg", "plane", x=230, y=790, unit=105, xr=[0, 8], yr=[0, 5], ticks=False)),
            (f, add("p", "plane", x=230, y=790, unit=105, xr=[8, 8], yr=[5, 5], ticks=False, axes=False, grid=False, m=list(m))),
            (f, add("sq", "poly", on="p", pts=[[0, 0], [1, 0], [1, 1], [0, 1]], tf=True, color=0)),
            (f, add("F", "poly", on="p", pts=FP, tf=True, color=2, fill=.75, stroke=False))]
MX = dict(x=1190, y=245, size=98)

# ---- hook
V.line("An exam question: M is five by five, its determinant is two. Find the determinant of minus two M squared. No calculator.",
       r"$M$ is $5\times 5$, $\det M=2$. Find *$\det(-2M^2)$*.",
       (.03, add("h1", "tex", tex=r"M:\;5\times 5,\qquad \det M=2", x=960, y=450, size=100, align="center")), (.6, add("h2", "tex", tex=r"\det(-2M^2)=\;?", x=960, y=640, size=120, align="center", color="cyan")), (.85, hl("h2", dur=2)), (0, pip("wave")), (.88, pip("worried")),
       head=("The question", "You don't even know M!"))
V.line("You don't need M. You need a few shortcuts, and one picture explains them. Take the rows of a matrix as two sides of a box.",
       r"One picture: the *rows* are the two sides of a box.",
       (0, clear()), (.35, stage()[0][1]), (.35, stage()[1][1]), (.65, stage()[2][1]), (.65, stage()[3][1]), (.5, add("M", "matrix", rows=[[3, 0], [1, 2]], **MX)), (.68, add("e1", "vec", on="p", to=[1, 0], tf=True, color="cyan")), (.68, hl("M", row=0, dur=1.4)), (.8, add("e2", "vec", on="p", to=[0, 1], tf=True, color="yellow")), (.82, hl("M", row=1, dur=1.4, color="yellow")),
       head=("The picture", "Rows are sides of a box"))
V.line("The determinant is the area. Three times two, minus zero times one. Six.",
       r"$\det=3\cdot 2-0\cdot 1=$ *6*, the area.",
       (.1, hl("sq", dur=2)), (.25, hl("M", diag=True, dur=1.4)), (.85, add("d", "tex", tex=r"\det = 6", x=1200, y=665, size=88, color="cyan")), (.9, pip("nod")), gap=.8)

# ---- three row moves
V.line("Now change the rows. Swap them. It's the same box, but seen in a mirror. So only the sign flips.",
       r"*Swap* two rows: same box, mirrored. The *sign flips*.",
       (.25, set_("M", swap=[0, 1])), (.27, set_("p", m=[1, 3, 2, 0])), (.55, hl("F", dur=2)), (.88, set_("d", tex=r"\det = -6")), (.6, pip("wow")), head=("Move 1", "Swap two rows"))
V.line("Next, go back and multiply one row by two. One side is twice as long, so the area doubles.",
       r"One row *times 2*: the area is *times 2*.",
       (0, set_("M", rows=[[3, 0], [1, 2]])), (0, set_("p", m=[3, 1, 0, 2])), (0, set_("d", tex=r"\det = 6")), (.38, set_("M", row=0, vals=[6, 0])), (.4, set_("p", m=[6, 1, 0, 2])), (.6, hl("e1", dur=2)), (.88, set_("d", tex=r"\det = 2\cdot 6=12")), head=("Move 2", "Multiply one row"))
V.line("And the best one. Add a multiple of one row to another. Watch: the top just slides sideways.",
       r"*Add a multiple* of another row: the top only slides.",
       (0, set_("M", rows=[[3, 0], [1, 2]])), (0, set_("p", m=[3, 1, 0, 2])), (0, set_("d", tex=r"\det = 6")), (.3, add("ln", "line", pts=[[230, 580], [1070, 580]], color="yellow", width=4, dash=True)), (.35, set_("M", op=[1, "$R_2+R_1$"])), (.65, set_("M", row=1, vals=[4, 2])), (.65, set_("p", m=[3, 4, 0, 2])), (.7, pip("point", look=[700, 580])),
       head=("Move 3", "Add a multiple of a row"))
V.line("Same base, same height. So the area stays the same. This move is free.",
       r"Same base, same height: *nothing changes*.",
       (.02, hl("e1", dur=1.5)), (.2, hl("ln", dur=1.5)), (.45, hl("sq", dur=2)), (.5, hl("d", dur=2)), (.7, set_("p", m=[3, 1, 0, 2])), (.7, set_("M", row=1, vals=[1, 2])), (.7, set_("M", op=[])), (.85, pip("nod")), gap=1)

# ---- triangular
V.line("So use the free move to make zeros below the diagonal. Here: rows two and three, minus row one.",
       r"Use the *free move*: $R_2-R_1$ and $R_3-R_1$.",
       (0, clear()), (.08, add("T", "matrix", rows=[[1, 1, 1], [1, 3, 1], [1, 1, 4]], bracket="|", x=260, y=310, size=112)), (.3, hl("T", cells=[[1, 0], [2, 0]], color=4, dur=1.8)), (.6, set_("T", op=[1, "$R_2-R_1$"])), (.62, set_("T", op=[2, "$R_3-R_1$"])), (.8, set_("T", row=1, vals=[0, 2, 0])), (.92, set_("T", row=2, vals=[0, 0, 3])), (.1, pip("write")),
       head=("The method", "Make it a triangle"))
V.line("Now it's triangular: only zeros below the diagonal. Then the determinant is the diagonal, multiplied. One times two times three, six.",
       r"*Triangular*: multiply the diagonal, $1\cdot 2\cdot 3=$ *6*.",
       (.05, set_("T", op=[])), (.3, hl("T", diag=True, dur=3)), (.5, add("t", "tex", tex=r"\det=1\cdot 2\cdot 3=6", x=930, y=570, size=100, color="cyan")), (.9, pip("cheer")), gap=.9)
V.line("Why? It's the box again. The other numbers only make it lean. Leaning doesn't change the area.",
       r"The other numbers only make it *lean*. Area stays.",
       (.2, hl("T", diag=True, dur=2)), (.45, hl("T", cells=[[0, 1], [0, 2], [1, 2]], color=2, dur=2.5)), (.75, hl("t", dur=1.8)), (.8, pip("nod")), gap=.9)

# ---- det(AB), det(A^T), det(cA)
V.line("What about A times B? First B scales the area, then A scales it again. So the determinants multiply.",
       r"First $B$ scales, then $A$: *$\det(AB)=\det A\cdot\det B$*",
       (0, clear()), (.2, add("k1", "tex", tex=r"\det(AB)=\det A\cdot\det B", x=280, y=430, size=104)), (.75, hl("k1", dur=2)), head=("Whole matrices", "Products and flips"))
V.line("And the transpose changes nothing. Rows or columns as sides, you get the same area.",
       r"*$\det A^T=\det A$*",
       (.1, add("k2", "tex", tex=r"\det(A^T)=\det A", x=280, y=620, size=104)), (.55, hl("k2", dur=2)), gap=.8)
V.line("Now the one everybody gets wrong. Multiply the whole matrix by two. Both sides double, so the area is four times as big.",
       r"The *whole matrix* times 2: both sides double, area *times 4*.",
       (0, clear()), (.05, stage()[0][1]), (.05, stage()[1][1]), (.05, stage()[2][1]), (.05, stage()[3][1]), (.06, add("e1", "vec", on="p", to=[1, 0], tf=True, color="cyan")), (.06, add("e2", "vec", on="p", to=[0, 1], tf=True, color="yellow")), (.1, add("M", "matrix", rows=[[3, 0], [1, 2]], **MX)), (.1, add("d", "tex", tex=r"\det = 6", x=1200, y=665, size=88, color="cyan")),
       (.48, set_("M", rows=[[6, 0], [2, 4]])), (.5, set_("p", m=[6, 2, 0, 4])), (.68, hl("M", row=0, dur=1.2)), (.74, hl("M", row=1, dur=1.2, color="yellow")), (.9, set_("d", tex=r"2\cdot 2\cdot 6=24")), (.55, pip("wow")),
       head=("Watch out", "A number times the whole matrix", 4))
V.line("Every row brings its own factor. With n rows, you get c to the power n.",
       r"One factor $c$ *per row*: $\det(cA)=c^n\det A$",
       (0, clear()), (.15, add("k3", "tex", tex=r"\det(cA)=\cssId{c}{c^{\,n}}\cdot\det A", x=960, y=520, size=120, align="center")), (.6, hl("k3", part="c", dur=2.5)), (.7, add("k4", "text", text=r"$n$ = number of rows", x=960, y=690, size=64, align="center", color="cyan")), (.85, pip("nod")), gap=.9)

# ---- exam example
V.line("Back to the exam. M squared is M times M. So its determinant is two times two, four.",
       r"$\det(M^2)=\det M\cdot\det M=$ *4*",
       (0, clear()), (.02, add("q", "tex", tex=r"\det(\cssId{a}{-2}\,\cssId{b}{M^2})", x=310, y=350, size=110)), (.25, hl("q", part="b", dur=2.5)), (.45, add("s", "steps", lines=[r"\det(M^2)&=2\cdot 2=4", r"(-2)^5&=-32", r"\det(-2M^2)&=-32\cdot 4=-128"], n=1, x=310, y=520, size=96, lh=.5)), (.1, pip("write")),
       head=("Practice test, question 1", "Now it's two short steps"))
V.line("The minus two hits all five rows. Minus two to the power five is minus thirty-two.",
       r"Five rows: $(-2)^5=$ *$-32$*",
       (.05, hl("q", part="a", dur=2.5)), (.5, set_("s", n=2)))
V.line("Together: minus thirty-two times four, minus one hundred twenty-eight. And we never saw M.",
       r"$-32\cdot 4=$ *$-128$*",
       (.15, set_("s", n=3)), (.4, hl("s", line=2, dur=2.5)), (.6, pip("cheer")), gap=.9)

V.line("The usual mistake is minus two times four, minus eight. That multiplies only one row, and forgets the other four.",
       r"$-2\cdot 4$ counts only *one row*. There are five.",
       (0, clear("q")), (.2, add("bad", "tex", tex=r"-2\cdot 4=-8", x=470, y=620, size=104, align="center")), (.38, cross("bad")), (.4, pip("worried")), (.65, add("ok", "tex", tex=r"(-2)^5\cdot 4=-128", x=1300, y=620, size=104, align="center", color=3)), (.7, hl("ok", dur=2)), head=("Watch out", "All five rows", 4), gap=.9)

# ---- takeaway
V.line("So: a swap flips the sign. One row times c, times c. Adding a multiple is free.",
       r"Swap: *minus*. One row: *times $c$*. Add a multiple: *free*.",
       (0, clear()), (.08, add("r1", "text", text=r"swap two rows:  *sign flips*", x=280, y=380, size=68)), (.36, add("r2", "text", text=r"one row $\cdot\, c$ :  det $\cdot\, c$", x=280, y=510, size=68)), (.68, add("r3", "text", text=r"add a multiple of a row:  *no change*", x=280, y=640, size=68)), head=("Remember", "What each move costs", 3))
V.line("And a number in front of the matrix? Count the rows, and take that power.",
       r"$\det(cA)$: *count the rows*, $c^n$.",
       (.15, add("r4", "text", text=r"whole matrix $\cdot\, c$ :  det $\cdot\, c^n$", x=280, y=770, size=68)), (.6, hl("r4", dur=2)), (.7, pip("cheer")))

V.notes(understand="Think of the rows as sides of a box. Swapping mirrors it, stretching one side stretches the area, and sliding the top along changes nothing. All the determinant shortcuts come from that.",
        remember=["Swap: sign flips. One row times c: det times c. Add a multiple of another row: no change. Triangular: multiply the diagonal.", "det(AB) = det A · det B and det Aᵀ = det A.", "det(cA) = cⁿ · det A for an n × n matrix, one c per row."],
        trap="Writing det(−2M²) = −2 · 4 = −8. The −2 multiplies all 5 rows, so it is (−2)⁵ · 4 = −128.",
        check=("A is 3 × 3 with det A = 5. Find det(2A) and det(−AᵀA).", "det(2A) = 2³ · 5 = 40. det(−AᵀA) = (−1)³ · 5 · 5 = −25."))
V.save()
