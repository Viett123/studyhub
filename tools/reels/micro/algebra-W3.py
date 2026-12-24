from dsl import *
V = Video("algebra-W3", topic="W3", title="Basis and dimension", next="Next: linear maps", poster=7)
F = lambda a: {"from": a}
PL = lambda x: dict(x=x, y=520, unit=98, xr=[-2, 2], yr=[-2, 2.3], ticks=False, axes=False)

# ---- hook
V.line("Your screen makes every colour you see from just three lights: red, green, and blue.",
       r"Three lights make *every colour* on your screen.",
       (.5, add("r", "shape", x=480, y=520, r=135, color="#E5484D", fill=.62, size=50, label="red")), (.7, add("g", "shape", x=880, y=520, r=135, color="#3FA66A", fill=.62, size=50, label="green")),
       (.85, add("b", "shape", x=1280, y=520, r=135, color="#3E63DD", fill=.62, size=50, label="blue")), (0, add("t0", "text", text="one screen pixel", x=880, y=290, size=56, align="center")), (.1, pip("wave")),
       head=("The question", "How many do you really need?"))
V.line("Take blue away, and many colours are gone. Three is just enough.",
       r"Without blue, colours are *missing*.",
       (.05, set_("b", fade=.12)), (.3, pip("worried", dur=1.5)), (.75, set_("b", fade=1)), (.95, pip("nod")))
V.line("Add a yellow light, and you gain nothing. Red and green together already make yellow.",
       r"Yellow $=$ red $+$ green: *nothing new*.",
       (0, rm("t0")), (.05, move("r", x=300)), (.05, move("g", x=650)), (.05, move("b", x=1000)), (.15, add("y", "shape", x=1420, y=520, r=135, color="#D9B52B", fill=.62, size=50, label="yellow")),
       (.5, hl("r", dur=1.8)), (.5, hl("g", dur=1.8)), (.85, cross("y")), gap=.8)

# ---- idea
V.line("Vectors work the same way. One arrow in the plane is too few. You only reach a line.",
       r"1 vector in $\R^2$: *too few*, only a line.",
       (0, clear()), (.1, add("p1", "plane", **PL(330))), (.35, add("l1", "vec", on="p1", **F([-2, -1]), to=[2, 1], head=False, color=0, width=6)), (.3, add("a1", "vec", on="p1", to=[1.5, .75], color=2, width=11)),
       (.55, add("t1", "text", text="too few", x=330, y=815, size=60, align="center")),
       head=("The idea", "Enough, but nothing wasted"))
V.line("Three arrows are too many. You reach everything, but one is always wasted.",
       r"3 vectors: *too many*, one is wasted.",
       (.02, add("p3", "plane", **PL(1350))), (.05, add("P3", "poly", on="p3", pts=[[-2, -2], [2, -2], [2, 2], [-2, 2]], color=3, fill=.16)), (.1, add("c1", "vec", on="p3", to=[1.5, .5], color=2, width=11)), (.16, add("c2", "vec", on="p3", to=[-.5, 1.3], color=3, width=11)), (.22, add("c3", "vec", on="p3", to=[1, 1.8], color=4, width=11)),
       (.35, add("t3", "text", text="too many", x=1350, y=815, size=60, align="center")), (.75, set_("c3", fade=.3)))
V.line("Two arrows in different directions are just right. They reach everything, and none is wasted.",
       r"2 independent vectors: *just right*.",
       (.02, add("p2", "plane", **PL(840))), (.1, add("P", "poly", on="p2", pts=[[-2, -2], [2, -2], [2, 2], [-2, 2]], color=3, fill=.16)), (.15, add("b1", "vec", on="p2", to=[1.5, .5], color=2, width=11)), (.22, add("b2", "vec", on="p2", to=[-.5, 1.3], color=3, width=11)),
       (.4, add("t2", "text", text="*just right*", x=840, y=815, size=60, align="center")), (.8, pip("nod")), gap=.8)
V.line("That's called a basis. It spans the space, so it reaches everything. And it's independent, so nothing is wasted.",
       r"*Basis* = spans the space + independent",
       (0, clear()), (.1, add("d0", "text", text="*basis*", x=960, y=360, size=110, align="center")), (.35, add("d1", "text", text="spans the space: *reaches everything*", x=960, y=530, size=70, align="center")), (.7, add("d2", "text", text="independent: *nothing wasted*", x=960, y=670, size=70, align="center")))
V.line("Fewer is too few, more is too many. So every basis of a space has the same number of vectors. That number is the dimension.",
       r"*Dimension* = number of vectors in a basis",
       (0, rm("d1", "d2")), (.15, move("d0", y=300, s=.8)), (.65, add("e", "text", text="*dimension* = how many vectors in a basis", x=960, y=430, size=66, align="center")), (.75, pip("point", look=[960, 420])))
V.line("So a line through zero has dimension one. A plane through zero, two. And space itself has dimension three.",
       r"line: 1, plane: 2, $\R^3$: 3, and $\dim\R^n=n$",
       (.15, add("f1", "text", text=r"line through 0:  $\dim=1$", x=960, y=570, size=66, align="center")), (.45, add("f2", "text", text=r"plane through 0:  $\dim=2$", x=960, y=690, size=66, align="center")), (.75, add("f3", "text", text=r"$\dim\R^3=3$", x=960, y=810, size=66, align="center")), gap=.9)

# ---- example
V.line("Here's the exam job. Four vectors span a set. Find a basis of it. So we have to throw out the wasted ones.",
       r"Find a *basis* of Span$\{v_1,v_2,v_3,v_4\}$: throw out the wasted ones.",
       (0, clear()), (.15, add("M", "matrix", rows=[[1, 2, 0, -1], [2, 4, 1, 1], [3, 6, 1, 0]], x=130, y=400, size=92)), (.18, add("h", "tex", tex=r"v_1\quad\; v_2\quad\; v_3\quad\; v_4", x=170, y=350, size=62, color="dim")), (.7, pip("write")),
       head=("In the exam", "Find a basis from a list"))
V.line("The vectors are the columns. Now make zeros below the first pivot.",
       r"Vectors as *columns*. $\;R_2-2R_1,\;\; R_3-3R_1$",
       (.05, hl("M", col=0, dur=1.5)), (.5, set_("M", op=[1, r"$R_2-2R_1$"])), (.65, set_("M", row=1, vals=[0, 0, 1, 3])), (.78, set_("M", op=[2, r"$R_3-3R_1$"])), (.92, set_("M", row=2, vals=[0, 0, 1, 3])))
V.line("Rows two and three are equal now. Subtract, and the last row is all zeros.",
       r"$R_3-R_2$: the last row is all zeros.",
       (0, set_("M", op=[])), (.05, hl("M", row=1, dur=1.6)), (.05, hl("M", row=2, dur=1.6)), (.5, set_("M", op=[2, r"$R_3-R_2$"])), (.75, set_("M", row=2, vals=[0, 0, 0, 0])))
V.line("Circle the pivots. They sit in column one and column three. So keep vectors one and three.",
       r"Pivots in columns 1 and 3: *keep $v_1$ and $v_3$*.",
       (0, set_("M", op=[])), (.1, set_("M", mark=[[0, 0]])), (.22, set_("M", mark=[[1, 2]])), (.7, set_("h", tex=r"{\color{cyan}v_1}\quad\; v_2\quad\; {\color{cyan}v_3}\quad\; v_4")), (.8, pip("nod")))
V.line("Go back to the original list and copy them. One two three, and zero one one. Two vectors, so dimension two.",
       r"Basis: *$\{(1,2,3),\,(0,1,1)\}$*, dimension *2*",
       (.25, add("B", "tex", tex=r"\begin{pmatrix}1\\2\\3\end{pmatrix},\;\begin{pmatrix}0\\1\\1\end{pmatrix}", x=1370, y=530, size=84, align="center", color="cyan")), (.8, add("dm", "tex", tex=r"\dim=2", x=1370, y=780, size=84, align="center")), gap=.9)
V.line("Were the other two really wasted? Vector two is just twice vector one. And vector four is minus vector one, plus three times vector three.",
       r"$v_2=2v_1\qquad v_4=-v_1+3v_3$",
       (0, clear()), (.3, add("w2", "tex", tex=r"(2,4,6)=2\cdot{\color{orange}(1,2,3)}", x=300, y=430, size=88)),
       (.6, add("w4", "tex", tex=r"(-1,1,0)=-{\color{orange}(1,2,3)}+3\cdot{\color{green}(0,1,1)}", x=300, y=620, size=88)), (.95, pip("nod", say="yes")), gap=.9)

# ---- trap
V.line("The big mistake: copying the pivot columns from the reduced matrix. Row operations change the columns.",
       r"The trap: copying columns from the *reduced* matrix.",
       (0, clear()), (.1, add("bt", "text", text="from the reduced matrix", x=520, y=315, size=58, align="center")), (.2, add("bad", "tex", tex=r"\begin{pmatrix}1\\0\\0\end{pmatrix},\;\begin{pmatrix}0\\1\\0\end{pmatrix}", x=520, y=560, size=88, align="center")), (.55, cross("bad")), (.5, pip("worried")),
       head=("Watch out", "Take the original columns", 4))
V.line("These two always have a zero at the bottom. They can't even build one two three. So take the originals.",
       r"Bottom entry always 0: they never reach $(1,2,3)$.",
       (.1, add("why", "text", text="last entry is always 0", x=520, y=825, size=58, align="center")), (.65, add("gt", "text", text="from the original list", x=1280, y=315, size=58, align="center")), (.7, add("good", "tex", tex=r"\begin{pmatrix}1\\2\\3\end{pmatrix},\;\begin{pmatrix}0\\1\\1\end{pmatrix}", x=1280, y=560, size=88, align="center", color="cyan")), gap=.9)
V.line("So: columns, reduce, find the pivots, and copy the original vectors.",
       r"Pivots tell you *which*. The *original list* gives the vectors.",
       (0, clear()), (.1, add("r1", "text", text="1.  vectors as columns, reduce", x=170, y=430, size=68)), (.45, add("r2", "text", text="2.  pivot columns: keep the *original* vectors", x=170, y=570, size=68)),
       head=("Remember", "Pivots pick the basis", 3))
V.line("Count them, and you have the dimension.",
       r"How many you keep = the *dimension*.",
       (.1, add("r3", "text", text="3.  number of pivots = *dimension* of the span", x=170, y=710, size=68)), (.7, pip("cheer")))

V.notes(understand="A basis reaches the whole space and wastes no vector: it spans and it is independent. The dimension is the number of vectors in a basis, and it is the same for every basis.",
        remember=["Basis of a span: vectors as columns, reduce, keep the ORIGINAL vectors in the pivot columns. dim = number of pivots.",
                  "In Rⁿ, n independent vectors are already a basis. For 3 vectors in R³: det ≠ 0.",
                  "True/false classic: “S spans V, so dim V = |S|” is false. S may contain wasted vectors."],
        trap="Copying the pivot columns from the reduced matrix. The pivots only tell you which original columns to take.",
        check=("Find a basis and the dimension of the span of (0, 2, −1), (2, 2, 0), (6, 16, −5).",
               "v₃ = 5v₁ + 3v₂, and v₁, v₂ are not multiples of each other. Pivots are in columns 1 and 2: basis {(0, 2, −1), (2, 2, 0)}, dimension 2."))
V.save()
