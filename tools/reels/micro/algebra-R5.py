from dsl import *
V = Video("algebra-R5", topic="R5", title="Cartesian product and counting", next="Next: sets as bit strings", poster=6)

GX, C, P = 310, 192, 206                   # the grid: left edge, cell size, pitch
ROW = [355, 561]
def grow(id, r, cells): return add(id, "tiles", cells=cells, x=GX, y=ROW[r], cell=C, gap=P - C, size=64)
def colh(j, t, **k): return add(f"h{j}", "text", text=t, x=GX + C / 2 + j * P, y=325, size=76, align="center", color=2, **k)
def rowh(i, t): return add(f"r{i}", "text", text=t, x=220, y=ROW[i] + 122, size=76, align="center", color=0)

# ---- hook
V.line("A small menu: two dishes and three drinks. You take one of each. How many different meals are there?",
       r"Two dishes, three drinks. *How many different meals?*",
       (.12, add("d1", "icon", name="soup", x=430, y=400, size=190, color=0)), (.2, add("d2", "icon", name="salad", x=430, y=680, size=190, color=0)),
       (.3, add("e1", "icon", name="coffee", x=960, y=540, size=180, color=2)), (.36, add("e2", "icon", name="cup-soda", x=1210, y=540, size=180, color=2)), (.42, add("e3", "icon", name="milk", x=1460, y=540, size=180, color=2)),
       (.02, pip("wave")), (.8, pip("think")), head=("The question", "How many meals?"))
V.line("Let's not guess. Call the dishes one and two, and the drinks [a], b and c.",
       r"Dishes $X=\{1,2\}$, drinks $Y=\{a,b,c\}$.",
       (0, clear()), (.35, add("x", "tex", tex=r"X=\{1,2\}", x=1080, y=440, size=96, color=0)), (.62, add("y", "tex", tex=r"Y=\{a,b,c\}", x=1080, y=610, size=96, color=2)),
       (.42, rowh(0, "$1$")), (.5, rowh(1, "$2$")), (.75, colh(0, "$a$")), (.84, colh(1, "$b$")), (.94, colh(2, "$c$")),
       head=("The idea", "Put them in a grid"))
V.line("One row for each dish, one column for each drink. Every crossing is one meal. This one is dish one with drink [a].",
       r"Every *crossing* is one meal: $(1,a)$ is dish 1 with drink $a$.",
       (.02, hl("r0", dur=1.2)), (.1, hl("r1", dur=1.2)), (.2, hl("h0", dur=1.2)), (.25, hl("h1", dur=1.2)), (.3, hl("h2", dur=1.2)), (.55, grow("t0", 0, ["$(1,a)$", "", ""])), (.8, hl("t0", cells=[0], dur=2)), (.6, pip("point", look=[420, 450])))
V.line("We call that an ordered pair. The dish always comes first, the drink second. That's why it gets round brackets.",
       r"An *ordered pair*: first from $X$, second from $Y$.",
       (0, rm("x", "y")), (.12, add("pr", "tex", tex=r"(\,\cssId{f}{{\color{blue}{1}}}\,,\,\cssId{s}{{\color{orange}{a}}}\,)", x=1400, y=520, size=170, align="center")), (.35, hl("pr", part="f", dur=1.5)), (.55, hl("pr", part="s", dur=1.5)), gap=.8)
V.line("Fill the grid. One with [a], b, c. Two with [a], b, c.",
       r"Fill the grid, *row by row*.",
       (.25, set_("t0", i=1, val="$(1,b)$")), (.38, set_("t0", i=2, val="$(1,c)$")), (.55, grow("t1", 1, ["$(2,a)$", "", ""])), (.78, set_("t1", i=1, val="$(2,b)$")), (.9, set_("t1", i=2, val="$(2,c)$")))
V.line("The set of all these pairs is the Cartesian product, X cross Y.",
       r"All pairs together: the *Cartesian product* $X\times Y$.",
       (0, rm("pr")), (.2, hl("t0", dur=2)), (.2, hl("t1", dur=2)), (.6, add("xy", "tex", tex=r"X\times Y", x=1400, y=430, size=130, align="center")), (.9, pip("nod")), gap=.9)

# ---- why multiply
V.line("Why do we multiply to count them? You have two rows. And every row has three pairs.",
       r"*2 rows*, and every row has *3 pairs*.",
       (.45, hl("t0", dur=1.3)), (.7, hl("t1", dur=1.3)), (.6, add("k1", "tex", tex=r"3+3=2\cdot 3=6", x=1400, y=600, size=88, align="center")), (.15, pip("think")),
       head=("Counting", "Why we multiply"))
V.line("So the size of X cross Y is the size of X times the size of Y.",
       r"$|X\times Y|=|X|\cdot|Y|$",
       (.15, add("k2", "tex", tex=r"|X\times Y|=|X|\cdot|Y|", x=1400, y=745, size=76, align="center", color="cyan")), (.9, pip("nod")))
V.line("With five and four elements, that's twenty pairs. And if one set is empty, there's nothing to pair with. So no pairs at all.",
       r"$5\cdot 4=20$ pairs. And *$X\times\emptyset=\emptyset$*: nothing to pair with.",
       (.02, set_("k1", tex=r"5\cdot 4=20")), (.55, set_("k1", tex=r"X\times\emptyset=\emptyset")), (.6, set_("t0", fade=.2)), (.62, set_("t1", fade=.2)), *[(.55, set_(f"h{j}", fade=.2)) for j in range(3)], gap=1)

# ---- order matters
V.line("Now turn it round: Y cross X. The drink comes first. You still get six, but they are different pairs.",
       r"$Y\times X$: also 6, but *different pairs*.",
       (0, rm("k1", "k2")), (.15, set_("xy", tex=r"Y\times X")), (.05, set_("t0", fade=1)), (.05, set_("t1", fade=1)), *[(.05, set_(f"h{j}", fade=1)) for j in range(3)], (.35, set_("t0", cells=["$(a,1)$", "$(b,1)$", "$(c,1)$"])), (.45, set_("t1", cells=["$(a,2)$", "$(b,2)$", "$(c,2)$"])), (.75, add("ne", "tex", tex=r"(a,1)\neq(1,a)", x=1400, y=630, size=96, align="center")),
       head=("Watch the order", "Turned round is not the same"))
V.line("You know this from points in the plane. One right, two up is here. Two right, one up is somewhere else.",
       r"Points in the plane: *$(1,2)\neq(2,1)$*.",
       (0, clear()), (.02, add("p", "plane", x=700, y=790, unit=150, xr=[0, 4], yr=[0, 3])), (.45, add("p1", "pt", on="p", at=[1, 2], label="$(1,2)$", size=60, r=16)), (.72, add("p2", "pt", on="p", at=[2, 1], label="$(2,1)$", size=60, r=16, color=2)), (.8, pip("nod")), gap=.9)

# ---- example
V.line("An exam-style one. [A] is zero, one. B is x, y, z. How many elements does [A] cross B cross [A] have?",
       r"$A=\{0,1\}$, $B=\{x,y,z\}$. How big is *$A\times B\times A$*?",
       (0, clear()), (.12, add("a", "tex", tex=r"A=\{0,1\}\qquad B=\{x,y,z\}", x=960, y=340, size=84, align="center")),
       (.6, add("s1", "box", x=420, y=430, w=300, h=170, value="", label="from $A$", ls=48, color=0, size=72)), (.7, add("s2", "box", x=810, y=430, w=300, h=170, value="", label="from $B$", ls=48, color=2, size=72)), (.8, add("s3", "box", x=1200, y=430, w=300, h=170, value="", label="from $A$", ls=48, color=0, size=72)), (.9, pip("think")),
       head=("Example", "Three sets, three slots"))
V.line("Think of three slots to fill. Two ways for the first, three for the second, two for the third.",
       r"Three *slots*: 2 ways, 3 ways, 2 ways.",
       (.35, set_("s1", value="2 ways")), (.6, set_("s2", value="3 ways")), (.82, set_("s3", value="2 ways")))
V.line("Two times three times two is twelve. One of the twelve is: zero, x, one.",
       r"$2\cdot 3\cdot 2=12$. One of them: *$(0,x,1)$*.",
       (.05, add("res", "tex", tex=r"2\cdot 3\cdot 2=12", x=960, y=750, size=110, align="center", color="cyan")), (.65, set_("s1", value="$0$")), (.78, set_("s2", value="$x$")), (.9, set_("s3", value="$1$")), (.9, pip("nod", say="12")), gap=.9)

# ---- trap + takeaway
V.line("The trap: curly brackets instead of round ones. In a set, order doesn't count. In a pair, it does.",
       r"The trap: *$\{1,2\}$ is a set*, *$(1,2)$ is a pair*.",
       (0, clear()), (.12, add("b", "tex", tex=r"X\times Y=\{\,\{1,a\},\,\{1,b\},\dots\}", x=960, y=380, size=84, align="center")), (.2, pip("worried")), (.32, cross("b")),
       (.5, add("g1", "tex", tex=r"\{1,2\}=\{2,1\}", x=520, y=610, size=92, align="center")), (.78, add("g2", "tex", tex=r"(1,2)\neq(2,1)", x=1330, y=610, size=92, align="center", color="cyan")),
       head=("Watch out", "Round brackets for pairs", 4), gap=.9)
V.line("So: first from X, second from Y, round brackets. And to count, multiply the sizes.",
       r"First from $X$, second from $Y$. To count, *multiply*.",
       (0, clear()), (.08, add("f1", "tex", tex=r"(\,x,\,y\,)\qquad x\in X,\ y\in Y", x=960, y=440, size=104, align="center")), (.68, add("f2", "tex", tex=r"|X\times Y|=|X|\cdot|Y|", x=960, y=670, size=120, align="center", color="cyan")), (.85, pip("cheer")),
       head=("Remember", "Pairs in a grid", 3))

V.notes(understand="X × Y is the set of all ordered pairs (x, y): the first part comes from X, the second from Y. Picture a grid with a row for every x and a column for every y; each crossing is one pair.",
        remember=["|X × Y| = |X| · |Y| for finite sets: |X| rows with |Y| pairs each.",
                  "Order matters: (a, b) ≠ (b, a) unless a = b. In general X × Y ≠ Y × X, but both have the same size.",
                  "If one of the sets is empty, there are no pairs at all: X × ∅ = ∅."],
        trap="Writing {1, a} instead of (1, a), or adding the sizes instead of multiplying them.",
        check=("A = {p, q} and B = {5, 7}. List A × B and B × A. Do they share a pair? How many elements does A × A × B have?",
               "A × B = {(p, 5), (p, 7), (q, 5), (q, 7)}, B × A = {(5, p), (5, q), (7, p), (7, q)}. They share no pair, though both have 4 elements. |A × A × B| = 2 · 2 · 2 = 8."))
V.save()
