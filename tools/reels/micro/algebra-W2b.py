from dsl import *
V = Video("algebra-W2b", topic="W2", title="Linear independence", part="Part 2 of 2", next="Next: basis and dimension", poster=3)
F = lambda a: {"from": a}
# own 3-D view (x to the front right, y to the back right, z up): in the built-in one these three arrows fall on one line
def S(x, y, z): return [round(.80 * x + .75 * y, 3), round(-.45 * x + .42 * y + z, 3)]
def space(f=0): return [(f, add("q", "plane", x=430, y=648, unit=245, xr=[0, -.4], yr=[0, 1], grid=False, ticks=False, axes=False)), (f, set_("q", fade=0.001)),
    *[(f, add("ax" + n, "vec", on="q", to=S(*[1.55 * (n == m) for m in "xyz"]), color="dim", width=4, label=f"${n}$", size=38, ld=30)) for n in "xyz"]]

# ---- hook
V.line("Here are three arrows from the practice test. One, zero, zero. Zero, one, one. And one, one, one.",
       r"$u=(1,0,0)\quad v=(0,1,1)\quad w=(1,1,1)$",
       *space(), (.3, add("u", "vec", on="q", to=S(1, 0, 0), color=2, label="$u$", lpos=.6, ld=-46, width=11)),
       (.52, add("v", "vec", on="q", to=S(0, 1, 1), color=3, label="$v$", width=11)), (.78, add("w", "vec", on="q", to=S(1, 1, 1), color=4, label="$w$", width=11, lx=14)), (.15, pip("wave")),
       (.3, add("tu", "tex", tex=r"u=(1,0,0)", x=1180, y=400, size=80, color=2)), (.52, add("tv", "tex", tex=r"v=(0,1,1)", x=1180, y=520, size=80, color=3)), (.78, add("tw", "tex", tex=r"w=(1,1,1)", x=1180, y=640, size=80, color=4)),
       head=("The question", "Do we need all three arrows?"))
V.line("Look closely. Walk along u, then along v. You end up exactly at the tip of w.",
       r"Walk $u$, then $v$: you're at the tip of *$w$*.",
       (.25, hl("u", dur=1.5)), (.5, add("v2", "vec", on="q", **F(S(1, 0, 0)), to=S(1, 1, 1), color=3, dash=True, width=9)), (.8, hl("w", dur=2)), (.85, pip("wow")))
V.line("So w is wasted. It takes us nowhere new, because u and v already get there.",
       r"$w=u+v$: *wasted*, nothing new.",
       (.1, set_("w", fade=.35)), (.3, set_("tw", tex=r"w=u+v")), (.6, add("P", "poly", on="q", pts=[S(0, 0, 0), S(1, 0, 0), S(1, 1, 1), S(0, 1, 1)], color=0)), (.8, pip("nod")), gap=.9)

# ---- idea
V.line("That's the whole idea. Dependent means: at least one arrow is wasted. The others can build it.",
       r"*Dependent*: one vector can be built from the others.",
       (0, clear()), (.05, add("a0", "plane", x=490, y=610, unit=96, xr=[-1, 3], yr=[-1, 2.6], ticks=False, axes=False)),
       (.15, add("a1", "vec", on="a0", to=[2, 0], color=2, width=11)), (.25, add("a2", "vec", on="a0", to=[0, 2], color=3, width=11)), (.45, add("a3", "vec", on="a0", to=[2, 2], color=4, width=11)),
       (.7, add("a4", "vec", on="a0", **F([2, 0]), to=[2, 2], color=3, width=8, dash=True)),
       (.3, add("ta", "text", text="*dependent*", x=590, y=800, size=62, align="center")),
       head=("The idea", "Is any arrow wasted?"))
V.line("Independent means: nobody is wasted. Every arrow opens a new direction.",
       r"*Independent*: every vector opens a *new direction*.",
       (.05, add("b0", "plane", three=True, x=1190, y=610, unit=120, xr=[0, 2], yr=[0, 2.5], zr=[0, 2.3], grid=False)),
       (.3, add("b1", "vec", on="b0", to=[1.6, 0, 0], color=2, width=11)), (.45, add("b2", "vec", on="b0", to=[0, 2, 0], color=3, width=11)), (.6, add("b3", "vec", on="b0", to=[0, 0, 2], color=4, width=11)),
       (.15, add("tb", "text", text="*independent*", x=1260, y=800, size=62, align="center")), (.9, pip("nod")), gap=.9)

# ---- test
V.line("How do you test that without a picture? Try to walk back home. Go along u, along v, then backwards along w.",
       r"Test: can you walk a loop *back to 0*?",
       (0, clear()), *space(.1), (.55, add("u", "vec", on="q", to=S(1, 0, 0), color=2, label="$u$", lpos=.6, ld=-46, width=11)),
       (.68, add("v", "vec", on="q", **F(S(1, 0, 0)), to=S(1, 1, 1), color=3, label="$v$", lpos=.5, ld=-44, width=11)), (.86, add("w", "vec", on="q", **F(S(1, 1, 1)), to=S(0, 0, 0), color=4, label="$-w$", lpos=.5, ld=-52, width=11)),
       (.92, add("eq", "tex", tex=r"u+v-w=0", x=1330, y=390, size=92, align="center")),
       head=("The test", "Can you walk home?"))
V.line("We're back at zero. A loop like that means one arrow undoes the others, so it was wasted.",
       r"A loop back to 0 means: *dependent*.",
       (.1, add("o", "pt", on="q", at=S(0, 0, 0), r=17)), (.25, hl("eq", dur=2.5)), (.8, add("dd", "text", text="a loop: *dependent*", x=1330, y=500, size=60, align="center")))
V.line("Not moving at all also gives zero, but that doesn't count. So here's the definition.",
       r"All coefficients zero always works. That *doesn't count*.",
       (.05, add("tr", "tex", tex=r"0u+0v+0w=0", x=1330, y=640, size=80, align="center")), (.5, cross("tr")), (.7, pip("think")))
V.line("Independent means: you only get zero when every number in front is zero. These numbers are called coefficients.",
       r"Independent: only *coefficients* $c_1=c_2=c_3=0$ give zero.",
       (0, clear()), (.1, add("d1", "tex", tex=r"c_1u+c_2v+c_3w=0", x=960, y=450, size=104, align="center")), (.48, add("d2", "tex", tex=r"\text{only for}\;\; c_1=c_2=c_3=0", x=960, y=630, size=92, align="center", color="cyan")), gap=.9)

# ---- example
V.line("So we solve a system again. The arrows are the columns, and the right side is all zeros, so we leave it out.",
       r"$u,v,w$ are the *columns*. The right side is all 0.",
       (0, clear()), (.25, add("M", "matrix", rows=[[1, 0, 1], [0, 1, 1], [0, 1, 1]], x=170, y=340, size=110)), (.35, hl("M", col=0, color=2, dur=1)), (.48, hl("M", col=1, color=3, dur=1)), (.6, hl("M", col=2, color=4, dur=1)), (.2, pip("write")),
       head=("In the exam", "Count the pivots"))
V.line("Row three minus row two: everything cancels. A row of zeros.",
       r"$R_3-R_2$ gives a row of zeros.",
       (.05, set_("M", op=[2, r"$R_3-R_2$"])), (.45, set_("M", row=2, vals=[0, 0, 0])))
V.line("Now circle the pivots, the first non-zero number in each row. Column one has one. Column two has one. Column three has none.",
       r"Pivots in columns 1 and 2. Column 3 has *none*.",
       (0, set_("M", op=[])), (.45, set_("M", mark=[[0, 0]])), (.65, set_("M", mark=[[1, 1]])), (.85, hl("M", col=2, color=4, dur=3)), (.9, pip("think")))
V.line("No pivot means a free coefficient. We can pick it, say one, and get a loop. So they're dependent.",
       r"No pivot: a *free* coefficient, so a loop exists: *dependent*.",
       (.1, add("f1", "text", text=r"$c_3$ is free", x=1250, y=430, size=68, align="center")), (.45, add("f2", "tex", tex=r"c_3=1:\;-u-v+w=0", x=1250, y=560, size=72, align="center")), (.8, add("f3", "text", text="*dependent*", x=1250, y=690, size=72, align="center")), gap=.9)
V.line("And a pivot in every column would mean: independent. That's the test.",
       r"*A pivot in every column* $\Leftrightarrow$ independent",
       (0, rm("f1", "f2", "f3")), (.05, set_("M", unmark=True)), (.08, set_("M", rows=[[1, 0, 1], [0, 1, 1], [0, 0, 5]])), (.3, set_("M", mark=[[0, 0], [1, 1], [2, 2]])), (.55, add("f4", "text", text="*independent*", x=1250, y=560, size=80, align="center")), (.9, pip("nod")), gap=.9)

# ---- shortcuts
V.line("Three vectors in space make a square matrix. Then use the determinant. Not zero means a pivot in every column, so independent.",
       r"Square matrix: $\det\neq 0$ $\Leftrightarrow$ *independent*",
       (0, clear()), (.45, add("s1", "text", text=r"square:  $\det\neq 0$, so *independent*", x=200, y=390, size=66)),
       head=("Shortcuts", "Save time in the exam"))
V.line("The zero vector in the list? Dependent, it takes you nowhere new. More vectors than rows? Dependent, because you run out of pivots.",
       r"Contains 0, or more vectors than rows: *dependent*.",
       (.1, add("s2", "text", text=r"zero vector in the list: *dependent*", x=200, y=520, size=66)), (.5, add("s3", "text", text=r"more vectors than rows: *dependent*", x=200, y=650, size=66)), gap=.8)
V.line("Here's the trap. No two of our arrows are multiples of each other. And still, all three together were dependent.",
       r"No two are multiples, yet *all three* are dependent.",
       (0, clear()), (.15, add("x1", "tex", tex=r"{\color{orange}(1,0,0)}\quad{\color{green}(0,1,1)}\quad{\color{red}(1,1,1)}", x=960, y=420, size=88, align="center")),
       (.3, add("x2", "text", text="no multiples, so independent?", x=960, y=590, size=66, align="center")), (.65, cross("x2")), (.6, pip("worried")), (.8, add("x3", "tex", tex=r"w=u+v", x=960, y=740, size=92, align="center", color="cyan")),
       head=("Watch out", "Checking pairs isn't enough", 4), gap=.9)
V.line("So: vectors as columns, reduce, count pivots. A pivot in every column means nobody is wasted.",
       r"*Columns*, reduce, count: a pivot in every column = independent.",
       (0, clear()), (.08, add("r1", "text", text="1.  vectors as columns", x=230, y=420, size=70)), (.28, add("r2", "text", text="2.  reduce and count the pivots", x=230, y=560, size=70)), (.55, add("r3", "text", text="3.  every column has one: *independent*", x=230, y=700, size=70)), (.8, pip("cheer")),
       head=("Remember", "A pivot in every column", 3))

V.notes(understand="Vectors are independent when none of them can be built from the others. Then the only way to combine them to 0 is with all coefficients 0.",
        remember=["Vectors as columns, row-reduce: a pivot in every column ⇔ independent.",
                  "n vectors in Rⁿ: independent ⇔ det ≠ 0.",
                  "Dependent at once: the list contains 0, one is a multiple of another, or there are more than n vectors in Rⁿ."],
        trap="Checking only pairs. (1,0,0), (0,1,1), (1,1,1) contain no multiples, but w = u + v makes them dependent.",
        check=("For which h are (1, −1, 4), (3, −5, 7), (−1, 5, h) dependent?",
               "Put them as columns. The determinant is 12 − 2h, and dependent means det = 0. So h = 6."))
V.save()
