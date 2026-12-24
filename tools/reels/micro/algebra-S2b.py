from dsl import *
V = Video("algebra-S2b", topic="S2", title="Free variables and parameters", part="Part 2 of 2", next="Next: the null space", poster=17)

# ---- hook
V.line("You eliminate, just like in part one. And suddenly the last row is all zeros. Did you do something wrong?",
       r"The last row is *all zeros*. Did you do something wrong?",
       (0, add("M", "matrix", rows=[[1, -3, 1], [4, -12, 4]], aug=2, x=620, y=390, size=120)), (.05, pip("wave")),
       (.2, set_("M", op=[1, r"$R_2-4R_1$"])), (.45, set_("M", row=1, vals=[0, 0, 0])), (.8, pip("worried")),
       head=("The question", "What if a row disappears?"))
V.line("No. Row two was four times row one. It told you nothing new, so it disappears.",
       r"No: row 2 was *4 times row 1*. Nothing new.",
       (.1, set_("M", op=[])), (.2, hl("M", row=0, dur=2)), (.65, hl("M", row=1, dur=2)), (.9, pip("nod")), gap=.8)

# ---- free variable
V.line("So one real equation is left, for two unknowns: x minus three y equals one.",
       r"One equation for *two unknowns*: $x-3y=1$.",
       (.1, move("M", x=150, y=370, s=.85)), (.55, add("e", "steps", lines=[r"x-3y&=1", r"x&=1+3y"], n=1, x=1010, y=480, size=100, lh=.7)),
       head=("The idea", "A free variable"))
V.line("Look at the columns. The x column has a pivot. The y column has none.",
       r"$x$ has a *pivot*. The $y$ column has *none*.",
       (.35, set_("M", mark=[[0, 0]])), (.75, hl("M", col=1, color=2, dur=3)), (.4, pip("point", look=[300, 480])))
V.line("No pivot means no row fixes y. So you may choose it. That's a free variable.",
       r"No row fixes $y$, so *you choose it*: a *free variable*.",
       (.1, hl("M", col=1, color=2, dur=2)), (.75, add("fr", "text", text="$y$ is *free*", x=1010, y=805, size=72)), (.5, pip("think")), gap=.8)
V.line("And x follows from your choice. Move the three y to the other side: x is one plus three y.",
       r"$x$ follows: *$x=1+3y$*.", (.5, set_("e", n=2)), (.75, hl("e", line=1, dur=2)))

# ---- point + t * direction
V.line("Let's see all these solutions. Choose y equals zero: x is one. That's our first point.",
       r"Choose $y=0$: the point *$(1,0)$*.",
       (0, clear()), (.05, add("p", "plane", x=170, y=740, unit=104, xr=[0, 8], yr=[0, 3])), (.55, add("a", "pt", on="p", at=[1, 0], r=16, color="yellow")),
       (.12, add("g", "tex", tex=r"x=1+3y", x=1160, y=380, size=80)),
       head=("The picture", "Point plus direction"))
V.line("Choose y equals one: x is four. y equals two: x is seven. Each step goes three right and one up.",
       r"Each step: *3 right, 1 up*.",
       (.12, add("b", "pt", on="p", at=[4, 1], r=16, color="yellow")), (.4, add("c", "pt", on="p", at=[7, 2], r=16, color="yellow")),
       (.6, add("d1", "vec", on="p", **{"from": [1, 0]}, to=[4, 1], color=2, width=9)), (.8, add("d2", "vec", on="p", **{"from": [4, 1]}, to=[7, 2], color=2, width=9)))
V.line("So write it as a starting point, plus y times a direction. That's the form the exam wants.",
       r"*Starting point* plus $y$ times a *direction*.",
       (.05, add("ln", "vec", on="p", **{"from": [7, 2]}, to=[8.2, 2.4], color="cyan", head=False, dash=True, width=6)),
       (.2, add("v", "tex", tex=r"\begin{pmatrix}x\\y\end{pmatrix}={\color{yellow}{\begin{pmatrix}1\\0\end{pmatrix}}}+y\,{\color{orange}{\begin{pmatrix}3\\1\end{pmatrix}}}", x=1080, y=590, size=74)), (.35, hl("a", dur=2)), (.6, hl("d1", dur=2)), (.9, pip("nod")), gap=1)

# ---- parameter
V.line("Now the exam's favourite. There's a letter in the system, and they ask: for which [a] is there one solution, none, or infinitely many?",
       r"For which $a$: *one, none or infinitely many* solutions?",
       (0, clear()), (.08, add("A", "matrix", rows=[[1, 2, -3, 4], [3, -1, 5, 2], [4, 1, "$a^2-14$", "$a+2$"]], aug=3, x=200, y=360, size=88)), (.25, hl("A", cells=[[2, 2], [2, 3]], color=2, dur=3)), (.7, pip("think")),
       head=("Exam example", "A letter in the system"))
V.line("Don't be scared of the letter. Eliminate as usual. Row two minus three times row one.",
       r"Eliminate as usual: $R_2-3R_1$.", (.05, hl("A", row=0, dur=2)), (.6, set_("A", op=[1, r"$R_2-3R_1$"])), (.85, set_("A", row=1, vals=[0, -7, 14, -10])))
V.line("Row three minus four times row one. Minus fourteen plus twelve is minus two. Two minus sixteen is minus fourteen.",
       r"$R_3-4R_1$: $\;-14-4\cdot(-3)=-2$ and $2-4\cdot 4=-14$.",
       (.1, set_("A", op=[2, r"$R_3-4R_1$"])), (.4, set_("A", row=2, vals=[0, -7, "$a^2-2$", "$a-14$"])), (.45, hl("A", cell=[2, 2], color=2, dur=2)), (.75, hl("A", cell=[2, 3], color=2, dur=2)))
V.line("Then row three minus row two. Now everything depends on the last row.",
       r"$R_3-R_2$. Now the *last row* decides.",
       (.05, set_("A", op=[2, r"$R_3-R_2$"])), (.35, set_("A", row=2, vals=[0, 0, "$a^2-16$", "$a-4$"])), (.75, hl("A", row=2, dur=3)), (.9, pip("nod")), gap=.9)
V.line("Ask one question: can this pivot be zero? [a] squared minus sixteen is zero when [a] is four, or minus four.",
       r"*Can the pivot be 0?* $a^2-16=0$ for $a=4$ or $a=-4$.",
       (0, clear()), (.05, add("r", "tex", tex=r"(0\;\;\;0\;\;\;\cssId{q}{a^2-16}\;\;|\;\;a-4)", x=960, y=340, size=92, align="center")), (.2, hl("r", part="q", dur=3)), (.2, pip("think")),
       (.65, add("T", "table", rows=[["case", "last row", "solutions"], [r"$a\neq\pm4$", "a real pivot", "exactly one"], ["$a=-4$", r"$0=-8$", "none"], ["$a=4$", "$0=0$", "infinitely many"]], n=1, x=230, y=430, size=52, rowh=84, colw=[380, 440, 500])),
       head=("Exam example", "Can the pivot be zero?"))
V.line("Any other [a]: the pivot isn't zero, so z is fixed, then y, then x. Exactly one solution.",
       r"*$a\neq\pm4$*: every variable has a pivot. *One solution.*", (.1, set_("T", n=2)), (.75, hl("T", row=1, color=3, dur=2)))
V.line("[a] equals minus four: the right side is minus eight. Zero equals minus eight is impossible. No solution.",
       r"*$a=-4$*: $0=-8$, *no solution*.", (.1, set_("T", n=3)), (.4, hl("T", row=2, color=4, dur=3)), (.6, pip("worried", dur=2)))
V.line("[a] equals four: the right side is zero too. The row disappears, z is free. Infinitely many.",
       r"*$a=4$*: $0=0$, so $z$ is free. *Infinitely many.*", (.1, set_("T", n=4)), (.5, hl("T", row=3, color=2, dur=3)), (.9, pip("cheer")), gap=1.1)

# ---- trap + takeaway
V.line("The trap: dividing by [a] squared minus sixteen straight away. If it's zero, you've just divided by zero, and two cases are gone.",
       r"Trap: dividing by $a^2-16$ *before* asking if it's 0.",
       (0, clear()), (.12, add("bad", "tex", tex=r"z=\frac{a-4}{a^2-16}", x=520, y=540, size=110, align="center")), (.15, pip("worried")), (.5, cross("bad")), (.7, add("ok", "tex", tex=r"a^2-16=0\,?", x=1330, y=540, size=110, align="center", color=3)),
       head=("Watch out", "Ask before you divide", 4), gap=.9)
V.line("So: a column without a pivot is a variable you choose.",
       r"Column *without a pivot*: a *free variable*.",
       (0, clear()), (.15, add("f1", "text", text="no pivot in the column:  *free variable*", x=200, y=460, size=72)), head=("Remember", "Look at the pivots", 3))
V.line("And with a letter, always ask first: can the pivot be zero?",
       r"With a letter: *can the pivot be 0?*",
       (.25, add("f2", "text", text="a letter in the pivot:  *can it be 0?*", x=200, y=630, size=72)), (.85, pip("cheer")))

V.notes(understand="A pivot fixes its variable. A column without a pivot leaves its variable free: you choose it and the others follow, so the solutions form a starting point plus a direction. With a parameter, the letter decides whether the last pivot exists.",
        remember=["Free variable = column without a pivot. Write the solution as point + y · direction, one direction per free variable.",
                  "Parameter: eliminate, then ask for which values the last pivot is 0. Look at each of those values separately.",
                  "Pivot ≠ 0: one solution. Pivot 0 and right side ≠ 0: none. Pivot 0 and right side 0: infinitely many (if there is no other impossible row)."],
        trap="Dividing by an expression with the parameter before checking that it can't be 0. And a² = 16 has two solutions: 4 and −4.",
        check=("x + 3y = 2, 4x + hy = k. For which h and k is there no solution, exactly one, infinitely many?",
               "R₂ − 4R₁ gives (0, h − 12 | k − 8). **h ≠ 12**: exactly one. **h = 12, k ≠ 8**: none. **h = 12, k = 8**: infinitely many."))
V.save()
