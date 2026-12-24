from dsl import *
V = Video("algebra-F1a", topic="F1", title="Linear maps and their matrix", part="Part 1 of 3", next="Next: kernel and image", poster=6)
F = lambda a: {"from": a}
def grid(n, m=(1, 0, 0, 1), k=None):
    """a snake through every grid line of [-n, n] x [-k, k], sent through the matrix m (one poly, so it can tween)"""
    k = k or n; I, J = range(-n, n + 1), range(k, -k - 1, -1); P = []
    for a, i in enumerate(I): P += [(i, -k), (i, k)] if a % 2 == 0 else [(i, k), (i, -k)]
    for a, j in enumerate(J): P += [(n, j), (-n, j)] if a % 2 == 0 else [(-n, j), (n, j)]
    return [[m[0] * x + m[1] * y, m[2] * x + m[3] * y] for x, y in P]
flat = lambda P: [c for p in P for c in p]
GRID = dict(on="p", fill=0, color="#4A6FAE")
PL = dict(x=600, y=562, unit=76, xr=[-6, 6], yr=[-3, 3.35])
T = (2, -1, 1, 1)

# ---- hook
V.line("This is from the 2022 final. A linear map T, and only two known values. Find its matrix.",
       r"2022 final: $T$ is linear, two values given. *Find its matrix.*",
       (.08, add("h1", "tex", tex=r"T(1,1)=(1,-2)", x=880, y=430, size=100, align="center")), (.45, add("h2", "tex", tex=r"T(2,3)=(-2,5)", x=880, y=590, size=100, align="center")), (.8, add("h3", "tex", tex=r"A=\;?", x=880, y=760, size=100, align="center", color="cyan")), (.1, pip("wave")),
       head=("The question", "Can two values fix a whole map?"))
V.line("A map moves every point of the plane. How can two points be enough? Let's see what linear means.",
       r"Two points fix *every* point. How?",
       (.1, hl("h1", dur=2)), (.3, hl("h2", dur=2)), (.5, pip("think")), gap=.8)

# ---- idea
V.line("Take the plane with its grid. This is e one, one step right. And this is e two, one step up.",
       r"$e_1=(1,0)$: one step right. $\;e_2=(0,1)$: one step up.",
       (0, clear()), (.05, add("p", "plane", **PL)), (.12, add("g", "poly", pts=grid(2), **GRID)),
       (.45, add("e1", "vec", on="p", to=[1, 0], color=2, width=11, label="$e_1$", ly=-34, ld=36)), (.75, add("e2", "vec", on="p", to=[0, 1], color=3, width=11, label="$e_2$", lx=-48, ld=16)),
       head=("The idea", "The whole grid moves together"))
V.line("Now a linear map moves everything. The lines stay straight, parallel, and evenly spaced. And zero stays where it is.",
       r"*Linear*: lines stay straight, parallel, evenly spaced. *0 stays*.",
       (.12, set_("g", flat=flat(grid(2, T)))), (.12, set_("e1", to=[2, 1], label="$T(e_1)$")), (.12, set_("e2", to=[-1, 1], label="$T(e_2)$")),
       (.8, add("o", "pt", on="p", at=[0, 0], r=14)), (.85, hl("o", dur=2)), (.3, pip("wow")), gap=.9)
V.line("Where does the point two one go? Go back for a second. It's two steps e one, plus one step e two.",
       r"Before: $(2,1)=2e_1+1e_2$",
       (.3, set_("g", flat=flat(grid(2)))), (.3, set_("e1", to=[1, 0], label="$e_1$")), (.3, set_("e2", to=[0, 1], label="$e_2$")),
       (.12, add("q1", "tex", tex=r"(2,1)=2e_1+e_2", x=1500, y=380, size=66, align="center")),
       (.55, add("s1", "vec", on="p", **F([1, 0]), to=[2, 0], color=2, width=8, dash=True)), (.75, add("s2", "vec", on="p", **F([2, 0]), to=[2, 1], color=3, width=8, dash=True)), (.85, add("x", "pt", on="p", at=[2, 1], r=15)))
V.line("After the map, it's still two steps and one step. Just with the new arrows. So it lands on three three.",
       r"After: $T(2,1)=2\,T(e_1)+1\,T(e_2)=(3,3)$",
       (.05, set_("g", flat=flat(grid(2, T)))), (.05, set_("e1", to=[2, 1], label="$T(e_1)$")), (.05, set_("e2", to=[-1, 1], label="$T(e_2)$")),
       (.05, set_("s1", to=[4, 2], **F([2, 1]))), (.05, set_("s2", to=[3, 3], **F([4, 2]))), (.05, set_("x", at=[3, 3])),
       (.4, add("q2", "tex", tex=r"2\,T(e_1)+T(e_2)", x=1500, y=490, size=66, align="center")), (.8, set_("q2", tex=r"T(2,1)=(3,3)")), (.9, pip("nod")), gap=.9)
V.line("So two arrows decide everything: where e one lands, and where e two lands. Write them as columns. That's the matrix.",
       r"Columns of $A$ = *$T(e_1)$ and $T(e_2)$*",
       (0, rm("q1", "q2", "s1", "s2", "x")), (.25, hl("e1", dur=1.5)), (.42, hl("e2", dur=1.5)), (.6, add("A", "matrix", rows=[[2, -1], [1, 1]], x=1370, y=370, size=84)), (.68, hl("A", col=0, color=2, dur=1.6)), (.8, hl("A", col=1, color=3, dur=2.5)), gap=.9)
V.line("Here are the two rules in symbols. A sum may be split, and a number may be pulled out.",
       r"$T(u+v)=T(u)+T(v)$ and $T(c\,u)=c\,T(u)$",
       (0, clear()), (.35, add("r1", "tex", tex=r"T(u+v)=T(u)+T(v)", x=880, y=430, size=96, align="center")), (.65, add("r2", "tex", tex=r"T(c\,u)=c\,T(u)", x=880, y=590, size=96, align="center")),
       head=("The rules", "Two tests for linear"))
V.line("And zero must stay zero. So a map that adds a constant is never linear.",
       r"$T(0)=0$ always, so $(x,\,y+2)$ is *not linear*.",
       (.1, add("r3", "tex", tex=r"T(0)=0", x=560, y=750, size=88, align="center", color="cyan")), (.45, add("r4", "tex", tex=r"(x,\,y+2)", x=1130, y=750, size=88, align="center")), (.75, cross("r4")), (.8, pip("worried", dur=1.5)), gap=.9)

# ---- example
V.line("Back to the exam. We need T of e one. But we only know T at one one and two three. So build e one from those.",
       r"Known: $T(1,1)$, $T(2,3)$. So *build $e_1$* from $(1,1)$ and $(2,3)$.",
       (0, clear()), (.1, add("k", "tex", tex=r"T{\color{orange}(1,1)}=(1,-2)\qquad T{\color{green}(2,3)}=(-2,5)", x=880, y=320, size=72, align="center")), (.72, add("a", "steps", lines=[r"a\,{\color{orange}(1,1)}+b\,{\color{green}(2,3)}&=(1,0)", r"a+2b=1,\quad a+3b&=0", r"b=-1,\quad a&=3"], n=1, x=440, y=470, size=76)), (.2, pip("write")),
       head=("In the exam", "Build e1 and e2 first"))
V.line("The first entries give [a] plus two b equals one. The second ones: [a] plus three b equals zero.",
       r"$a+2b=1$ and $a+3b=0$", (.3, set_("a", n=2)), (.35, hl("a", line=1, dur=3)))
V.line("Subtract them: b is minus one. Then [a] is three.",
       r"Subtract: *$b=-1$*, so *$a=3$*.", (.3, set_("a", n=3)), (.35, hl("a", line=2, dur=2.5)), (.9, pip("nod")))
V.line("So e one is three times one one, minus two three. T is linear, so we do the same with the outputs. That gives five, minus eleven.",
       r"$T(e_1)=3(1,-2)-(-2,5)=(5,-11)$",
       (.0, rm("a")), (.08, add("b1", "tex", tex=r"e_1=3\,{\color{orange}(1,1)}-{\color{green}(2,3)}", x=150, y=450, size=74)), (.6, add("b2", "tex", tex=r"T(e_1)=3\,{\color{orange}(1,-2)}-{\color{green}(-2,5)}", x=150, y=560, size=74)), (.85, set_("b2", tex=r"T(e_1)=3\,{\color{orange}(1,-2)}-{\color{green}(-2,5)}={\color{cyan}(5,-11)}")), gap=.8)
V.line("Same for e two. It's two three, minus twice one one. So T of e two is minus four, nine.",
       r"$T(e_2)=(-2,5)-2(1,-2)=(-4,9)$",
       (.12, add("c1", "tex", tex=r"e_2={\color{green}(2,3)}-2\,{\color{orange}(1,1)}", x=150, y=700, size=74)), (.55, add("c2", "tex", tex=r"T(e_2)={\color{green}(-2,5)}-2\,{\color{orange}(1,-2)}={\color{cyan}(-4,9)}", x=150, y=810, size=74)), gap=.8)
V.line("Those are the columns. Now check with the input one one. Five minus four is one. Minus eleven plus nine is minus two. It fits.",
       r"Check: $5-4=1,\;-11+9=-2$, so $T(1,1)=(1,-2)$ ",
       (0, clear("k")), (.05, add("A", "matrix", rows=[[5, -4], [-11, 9]], x=150, y=430, size=110, label=r"$A=$")), (.1, hl("A", col=0, dur=1)), (.17, hl("A", col=1, dur=1)),
       (.35, add("v1", "tex", tex=r"5\cdot 1-4\cdot 1=1", x=960, y=500, size=80)), (.65, add("v2", "tex", tex=r"-11\cdot 1+9\cdot 1=-2", x=960, y=640, size=80)), (.9, pip("cheer", say="yes")), gap=.9)

# ---- trap
V.line("The usual mistake: writing the given outputs straight into the matrix. They belong to one one and two three, not to e one and e two.",
       r"The trap: these are not $T(e_1)$ and $T(e_2)$.",
       (0, clear("k")), (.15, add("B", "matrix", rows=[[1, -2], [-2, 5]], x=620, y=450, size=110)), (.38, cross("B")), (.4, pip("worried")), (.6, hl("k", dur=3)),
       head=("Watch out", "Not the given outputs", 4), gap=.9)
V.line("So: build e one and e two from the given points. Do the same with the outputs. The results are the columns.",
       r"The columns of $A$ are *where $e_1$ and $e_2$ land*.",
       (0, clear()), (.08, add("w1", "text", text=r"1.  build $e_1$, $e_2$ from the given points", x=200, y=430, size=68)), (.42, add("w2", "text", text=r"2.  same combination of the *outputs*", x=200, y=570, size=68)), (.72, add("w3", "text", text=r"3.  results = *columns* of $A$", x=200, y=710, size=68)), (.85, pip("cheer")),
       head=("Remember", "Where do e1 and e2 land?", 3))

V.notes(understand="A linear map moves the whole grid together, so it is fixed by where e₁ and e₂ land. Those two results are the columns of its matrix.",
        remember=["Linear means T(u + v) = T(u) + T(v) and T(cu) = cT(u). “Prove that T is linear”: put in letters, u = (x, y) and v = (x′, y′), and show that both sides are equal.",
                  "Matrix of T: column 1 is T(e₁), column 2 is T(e₂).",
                  "Not linear at once: T(0) ≠ 0, or products and powers like xy, x²."],
        trap="Using the given outputs as columns although the inputs are not e₁ and e₂.",
        check=("T is linear with T(1, 1) = (2, 2) and T(2, 0) = (0, 0). Find the matrix of T.",
               "e₁ = ½(2, 0), so T(e₁) = (0, 0). e₂ = (1, 1) − e₁, so T(e₂) = (2, 2) − (0, 0) = (2, 2). A = [0 2; 0 2]."))
V.save()
