from dsl import *
V = Video("algebra-X1", topic="X1", title="Why matrices multiply that way", next="Next: the inverse", poster=5)

# ---- hook
V.line("You want to bake a cake, or some cookies. You can shop in two stores. What does each one cost?",
       r"A cake or cookies, from two shops: *what does each cost?*",
       (.1, add("cake", "icon", name="cake", x=420, y=510, size=230, color=2, label="cake", ls=48)),
       (.3, add("cook", "icon", name="cookie", x=800, y=510, size=230, color=2, label="cookies", ls=48)),
       (.55, add("s1", "icon", name="store", x=1290, y=510, size=230, color="cyan", label="shops 1 and 2", ls=48)),
       (0, pip("wave")), (.85, pip("think")), head=("The question", "What does the cake cost?"))
V.line("First, the recipe. A cake needs two eggs and three cups of flour. Cookies need one egg and two cups.",
       r"First the *recipe*: what goes into each one.",
       (0, clear()), (.05, add("B", "table", rows=[["", "cake", "cookies"], ["eggs", "2", "1"], ["flour", "3", "2"]], n=1, x=640, y=330, size=50, rowh=106, colw=[150, 150, 210])),
       (.25, set_("B", n=2)), (.35, set_("B", n=3)), (.25, hl("B", col=1, dur=2.4)), (.68, hl("B", col=2, dur=2.4)))
V.line("Then, the prices. In shop one, an egg costs one euro, and a cup of flour costs two. In shop two it's the other way round.",
       r"Then the *prices*: what one egg and one cup of flour cost.",
       (.05, add("A", "table", rows=[["", "egg", "flour"], ["shop 1", "1", "2"], ["shop 2", "2", "1"]], n=1, x=90, y=330, size=50, rowh=106, colw=[190, 130, 160])),
       (.3, set_("A", n=2)), (.3, hl("A", row=1, dur=3)), (.72, set_("A", n=3)), (.75, hl("A", row=2, dur=2)), gap=.8)

# ---- intuition
V.line("So, a cake from shop one. Two eggs at one euro, plus three cups at two euros. That makes eight.",
       r"Cake, shop 1: $1\cdot 2+2\cdot 3=$ *8*",
       (.05, hl("A", row=1, dur=6)), (.1, hl("B", col=1, dur=5.5)),
       (.3, add("c", "tex", tex=r"\cssId{a}{1\cdot 2}\cssId{b}{\;+\;2\cdot 3}\cssId{c}{\;=\;8}", hide=["b", "c"], x=640, y=790, size=92, align="center")),
       (.58, set_("c", show="b")), (.88, set_("c", show="c")),
       (.9, add("P", "table", rows=[["", "cake", "cookies"], ["shop 1", "8", ""], ["shop 2", "", ""]], x=1220, y=330, size=50, rowh=106, colw=[190, 150, 210])),
       (.92, pip("nod")), head=("The idea", "Row times column"))
V.line("Look what we did. We took a row of prices, and a column of the recipe. Multiply in pairs, then add.",
       r"A *row* of prices, a *column* of the recipe: multiply in pairs, add.",
       (.25, hl("A", row=1, dur=6)), (.45, hl("B", col=1, dur=5)), (.7, hl("c", part="a", dur=.9)), (.8, hl("c", part="b", dur=1.1)))
V.line("Do that for every row and every column, and you have the full price list.",
       r"Every row with every column: the full *price list*.",
       (0, rm("c")), (.15, hl("A", row=1, dur=.9)), (.15, hl("B", col=2, dur=.9)), (.25, set_("P", cell=[1, 2], val="5")),
       (.45, hl("A", row=2, dur=2)), (.45, hl("B", col=1, dur=.8)), (.55, set_("P", cell=[2, 1], val="7")), (.7, hl("B", col=2, dur=.9)), (.82, set_("P", cell=[2, 2], val="4")))
V.line("That is the matrix product, A times B. It does B first, the recipe, and then A, the prices. Both steps in one table.",
       r"The product $AB$: *first $B$*, *then $A$*, in one table.",
       (.1, add("eq", "tex", tex=r"A", x=330, y=760, size=92, align="center")), (.14, add("eq2", "tex", tex=r"B", x=895, y=760, size=92, align="center")),
       (.18, add("eq3", "tex", tex=r"AB", x=1495, y=760, size=92, align="center", color="cyan")),
       (.4, hl("B", dur=1.2)), (.4, hl("eq2", dur=1.4)), (.66, hl("eq", dur=1.4)), (.9, hl("eq3", dur=1.5)), (.5, pip("point", look=[895, 700])), gap=1)

# ---- sizes
V.line("When can you multiply? The row and the column must have the same length. Otherwise the pairs don't work out.",
       r"The row and the column need the *same length*.",
       (0, clear()), (.3, add("rw", "matrix", rows=[["$a_1$", "$a_2$", "$a_3$"]], x=430, y=480, size=100)), (.42, add("co", "matrix", rows=[["$b_1$"], ["$b_2$"], ["$b_3$"]], x=1090, y=340, size=100)),
       *[(f, hl(m, cell=c, dur=.8, color=k)) for i, (f, k) in enumerate([(.74, 2), (.83, 3), (.92, 1)]) for m, c in (("rw", [0, i]), ("co", [i, 0]))],
       head=("The size check", "Do they fit together?"))
V.line("So write the sizes side by side. The inside numbers must match. The outside numbers are the size of the answer.",
       r"*Inside* numbers match. *Outside* numbers: size of the answer.",
       (0, clear()), (.12, add("sz", "tex", tex=r"(\cssId{o1}{\color{cyan}{m}}\times \cssId{i1}{\color{yellow}{n}})\;\cdot\;(\cssId{i2}{\color{yellow}{n}}\times \cssId{o2}{\color{cyan}{p}})\cssId{r}{\;\to\;\color{cyan}{m}\times\color{cyan}{p}}", hide=["r"], x=960, y=560, size=120, align="center")),
       (.4, hl("sz", part="i1", dur=1.5, color="yellow")), (.4, hl("sz", part="i2", dur=1.5, color="yellow")), (.65, hl("sz", part="o1", dur=1.8)), (.65, hl("sz", part="o2", dur=1.8)), (.85, set_("sz", show="r")), (.5, pip("nod")), gap=.8)

# ---- example
V.line("Here is the 2022 exam. P is two by three, Q is three by two. The threes match, so P Q is two by two.",
       r"2022 exam: $(2\times 3)(3\times 2)$ gives *$2\times 2$*.",
       (0, clear()), (.12, add("p", "matrix", rows=[[-1, 2, -3], [4, -5, 6]], label="$P$", x=100, y=365, size=74)), (.35, add("q", "matrix", rows=[[6, -5], [4, -3], [2, -1]], label="$Q$", x=690, y=310, size=74)),
       (.8, add("r", "matrix", rows=[["$\\cdot$", "$\\cdot$"], ["$\\cdot$", "$\\cdot$"]], label="$PQ=$", x=1170, y=365, size=74)),
       head=("Exam 2022, question 2", "Now with pure numbers"))
V.line("Top left entry: row one of P, with column one of Q.",
       r"Entry (1, 1): *row 1* of $P$, *column 1* of $Q$.",
       (.25, hl("p", row=0, dur=9)), (.65, hl("q", col=0, dur=8)), (.1, pip("write")))
V.line("Minus one times six is minus six. Two times four is eight. Minus three times two is minus six. Together, minus four.",
       r"$-6+8-6=$ *$-4$*",
       (.1, add("w", "tex", tex=r"\cssId{a}{-6}\cssId{b}{\;+\;8}\cssId{c}{\;-\;6}\cssId{d}{\;=\;-4}", hide=["b", "c", "d"], x=860, y=780, size=96, align="center")),
       (.06, hl("q", cell=[0, 0], dur=1.6)), (.06, hl("p", cell=[0, 0], dur=1.6)), (.36, hl("p", cell=[0, 1], dur=1.6)), (.36, hl("q", cell=[1, 0], dur=1.6)), (.4, set_("w", show="b")), (.6, hl("p", cell=[0, 2], dur=1.6)), (.6, hl("q", cell=[2, 0], dur=1.6)), (.68, set_("w", show="c")),
       (.9, set_("w", show="d")), (.95, set_("r", cell=[0, 0], val="-4")), gap=.8)
V.line("Same row, next column. Five, minus six, plus three. That's two.",
       r"Row 1, column 2: $5-6+3=$ *2*",
       (.02, hl("p", row=0, dur=4)), (.15, hl("q", col=1, dur=3.5)), (.4, set_("w", tex=r"5-6+3=2")), (.9, set_("r", cell=[0, 1], val="2")))
V.line("Row two works the same way, and gives sixteen and minus eleven.",
       r"Row 2 the same way: *16* and *$-11$*.",
       (.02, hl("p", row=1, dur=4)), (.1, hl("q", col=0, dur=1.6)), (.1, set_("w", tex=r"24-20+12=16")), (.55, set_("r", cell=[1, 0], val="16")), (.6, hl("q", col=1, dur=2)), (.62, set_("w", tex=r"-20+15-6=-11")), (.95, set_("r", cell=[1, 1], val="-11")), (.95, pip("cheer")), gap=1)

# ---- trap
V.line("Now the trap. Can you swap them? Q times P is three by two times two by three. That's a three by three matrix!",
       r"Swapped: $(3\times 2)(2\times 3)$ gives a *$3\times 3$* matrix!",
       (0, clear()), (.18, add("t1", "tex", tex=r"P\,Q:\;\;(2\times 3)(3\times 2)\;\to\;2\times 2", x=250, y=430, size=88)), (.4, add("t2", "tex", tex=r"Q\,P:\;\;(3\times 2)(2\times 3)\;\to\;3\times 3", x=250, y=590, size=88)),
       (.85, pip("worried")), head=("Watch out", "Order matters", 4))
V.line("So A B and B [A] are different things, even when both exist. Never swap the order.",
       r"$AB$ is *not* $BA$ in general. Keep the order.",
       (.1, add("bad", "tex", tex=r"AB=BA", x=780, y=780, size=96, align="center")), (.45, cross("bad")), gap=.9)

# ---- transpose
V.line("One last tool. The transpose turns rows into columns.",
       r"The *transpose* $A^T$: rows become columns.",
       (0, clear()), (.2, add("m", "matrix", rows=[[1, 2, 3], [4, 5, 6]], label="$A=$", x=200, y=390, size=84)), (.7, add("mt", "matrix", rows=[[1, 4], [2, 5], [3, 6]], label="$A^T=$", x=1010, y=330, size=84)),
       (.6, hl("m", row=0, dur=2.5)), (.78, hl("mt", col=0, dur=2)), head=("The transpose", "Flip it, and the order flips too", 1))
V.line("Rows and columns trade jobs. So in a product, the two matrices trade places as well.",
       r"$(AB)^T=B^T A^T$: the matrices *trade places*.",
       (.05, hl("m", row=1, dur=1.8)), (.1, hl("mt", col=1, dur=1.8)), (.5, add("tr", "tex", tex=r"(AB)^T=B^T A^T", x=860, y=850, size=92, align="center", color="cyan")), (.8, pip("nod")), gap=.9)
V.line("So: check that the inside sizes match. Then go row times column.",
       r"*Inside sizes match?* Then *row times column*.",
       (0, clear()), (.15, add("r1", "text", text=r"1.  sizes: $(m\times {\color{yellow}{n}})({\color{yellow}{n}}\times p)$", x=260, y=420, size=72)), (.7, add("r2", "text", text="2.  each entry: *row* of the left, *column* of the right", x=260, y=560, size=60)),
       head=("Remember", "Fit first, then multiply", 3))
V.line("And read A B from the right. First B, then A.",
       r"Read $AB$ *from the right*: first $B$, then $A$.",
       (.3, add("r3", "text", text=r"3.  $AB$ means: first $B$, then $A$", x=260, y=700, size=72)), (.8, pip("cheer")))

V.notes(understand="AB is two steps packed into one matrix: first B, then A. Each entry adds up everything that passes through the middle, and that is exactly row of A times column of B.",
        remember=["(m × n)(n × p) gives m × p. The inside numbers must be equal.", "Entry (i, j) of AB = row i of A · column j of B.", "AB ≠ BA in general, and (AB)ᵀ = BᵀAᵀ."],
        trap="Swapping the order. For example (A + B)² = A² + AB + BA + B², not A² + 2AB + B².",
        check=("A = [1 2; 0 3; −1 1] and B = [2 1; 4 −2]. Which of AB and BA exists? Compute it.", "A is 3 × 2, B is 2 × 2. AB exists and is 3 × 2: rows (1·2 + 2·4, 1·1 − 2·2) = (10, −3), then (12, −6), then (2, −3). BA does not exist, because 2 × 2 times 3 × 2 does not fit."))
V.save()
