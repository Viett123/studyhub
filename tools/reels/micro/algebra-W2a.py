from dsl import *
V = Video("algebra-W2a", topic="W2", title="Span: what can you reach?", part="Part 1 of 2", next="Next: linear independence", poster=7)
F = lambda a: {"from": a}
def grid(n, m=(1, 0, 0, 1), k=None):
    """a snake through every grid line of [-n, n] x [-k, k], sent through the matrix m (one poly, so it can tween)"""
    k = k or n; I, J = range(-n, n + 1), range(k, -k - 1, -1); P = []
    for a, i in enumerate(I): P += [(i, -k), (i, k)] if a % 2 == 0 else [(i, k), (i, -k)]
    for a, j in enumerate(J): P += [(n, j), (-n, j)] if a % 2 == 0 else [(-n, j), (n, j)]
    return [[m[0] * x + m[1] * y, m[2] * x + m[3] * y] for x, y in P]
flat = lambda P: [c for p in P for c in p]
GRID = dict(on="p", fill=0, color="#4A6FAE")
PL = dict(x=610, y=562, unit=76, xr=[-6, 6], yr=[-3, 3.35])

# ---- hook
V.line("You're standing at zero, and you own two arrows. You may stretch them, flip them, and add them.",
       r"Start at 0 with two arrows: *stretch*, *flip*, *add*.",
       (0, add("p", "plane", **PL)), (.3, add("u", "vec", on="p", to=[2, 1], color=2, label="$u$", width=10)),
       (.42, add("v", "vec", on="p", to=[-1, 1], color=3, label="$v$", width=10)), (.15, pip("wave")),
       head=("The question", "Where can two arrows take you?"))
V.line("Can you reach this point? And which points can you reach at all?",
       r"Can you reach *this point*? Which points at all?",
       (.1, add("s", "pt", on="p", at=[4, -1], r=17, label="$(4,-1)$", size=48, lx=26, ly=14)), (.3, hl("s", dur=2)), (.5, pip("think", look=[950, 640])), gap=.8)

# ---- idea
V.line("Start with one arrow. Stretch it, shrink it, flip it. You only ever trace out a line.",
       r"One arrow: all its multiples make *a line*.",
       (0, rm("v", "s")), (.25, set_("u", to=[4, 2])), (.4, set_("u", to=[1, .5])), (.52, set_("u", to=[-4, -2])),
       (.7, add("l", "vec", on="p", **F([-6, -3]), to=[6, 3], head=False, color=0, width=8)), (.88, set_("u", to=[2, 1])),
       (.75, add("t1", "text", text="1 arrow: a *line*", x=1540, y=370, size=56, align="center")),
       head=("The idea", "Everything you can reach"))
V.line("Now use both. They point in different directions, so their steps make a tilted grid. It covers the whole plane.",
       r"Two *different directions*: a tilted grid over *the whole plane*.",
       (0, rm("l", "u")), (.02, add("g", "poly", pts=grid(2), **GRID)), (.05, add("u", "vec", on="p", to=[2, 1], color=2, label="$u$", width=10)),
       (.2, add("v", "vec", on="p", to=[-1, 1], color=3, label="$v$", width=10)), (.42, set_("g", flat=flat(grid(2, (2, -1, 1, 1))))),
       (.8, add("t2", "text", text="2 arrows: a *plane*", x=1540, y=480, size=56, align="center")), (.9, pip("wow")))
V.line("So yes, we get there. Once along u, then twice backwards along v.",
       r"$1\cdot u-2\cdot v=(2,1)+(2,-2)=(4,-1)$",
       (.05, add("s", "pt", on="p", at=[4, -1], r=17, label="$(4,-1)$", size=48, lx=26, ly=14)), (.35, hl("u", dur=1.5)),
       (.6, add("w1", "vec", on="p", **F([2, 1]), to=[3, 0], color=3, dash=False, width=9)), (.8, add("w2", "vec", on="p", **F([3, 0]), to=[4, -1], color=3, width=9)), (.95, pip("nod", say="yes")), gap=.8)
V.line("The set of all places you can reach has a name: the span of u and v.",
       r"*Span*$\{u,v\}$ = all the points $a\,u+b\,v$",
       (.1, rm("w1", "w2", "s")), (.6, add("sp", "tex", tex=r"a\,u+b\,v", x=1540, y=600, size=78, align="center", color="cyan")), gap=.8)
V.line("Does a third arrow help? Not always. This one is just u plus v. We could already get there.",
       r"$w=u+v$ adds *nothing new*.",
       (.1, add("w", "vec", on="p", to=[1, 2], color=4, label="$w$", width=10)), (.55, add("d", "vec", on="p", **F([2, 1]), to=[1, 2], color=3, dash=True, width=8)), (.6, pip("think")),
       head=("The idea", "More arrows, more places?"))
V.line("In space, two arrows give a flat plane through zero. A third one helps only if it points out of that plane.",
       r"In $\R^3$: a third vector helps only if it points *out of the plane*.",
       (0, clear()), (.02, add("q", "plane", three=True, x=860, y=640, unit=100, xr=[0, 4], yr=[0, 5], zr=[0, 3])),
       (.15, add("a", "vec", on="q", to=[1, 2.5, .8], color=2, width=10)), (.2, add("b", "vec", on="q", to=[2, -.8, -.2], color=3, width=10)),
       (.32, add("P", "poly", on="q", pts=[[3, 1.7, .6], [-1, 3.3, 1], [-3, -1.7, -.6], [1, -3.3, -1]], color=0)),
       (.6, add("c", "vec", on="q", to=[0, 1, 2.7], color=4, width=10, label="$w$")), (.8, pip("point", look=[950, 400])), gap=.9)

# ---- example
V.line("Now the exam question. Is five six in the span of one two and three four?",
       r"Is $(5,6)$ in Span$\{(1,2),(3,4)\}$?",
       (0, clear()), (.1, add("Q", "tex", tex=r"(5,6)\in\text{Span}\{(1,2),\,(3,4)\}\;?", x=960, y=340, size=84, align="center")), (.8, pip("write")),
       head=("In the exam", "Is this point in the span?"))
V.line("In plain words: how much of the first, and how much of the second, do we need?",
       r"How much of each? Find $a$ and $b$.",
       (.25, add("e", "tex", tex=r"a\begin{pmatrix}1\\2\end{pmatrix}+b\begin{pmatrix}3\\4\end{pmatrix}=\begin{pmatrix}5\\6\end{pmatrix}", x=960, y=560, size=92, align="center")), gap=.8)
V.line("That's just a linear system. The arrows are the columns, and the target goes behind the bar.",
       r"A linear system: *arrows as columns*, target behind the bar.",
       (.1, move("e", y=370, s=.7)), (0, rm("Q")),
       (.4, add("M", "matrix", rows=[[1, 3, 5], [2, 4, 6]], aug=2, x=170, y=500, size=104)), (.55, hl("M", cells=[[0, 0], [1, 0], [0, 1], [1, 1]], dur=1.4)), (.85, hl("M", col=2, color=2)))
V.line("Row two minus two times row one leaves zero, minus two, minus four.",
       r"$R_2-2R_1$",
       (.1, set_("M", op=[1, r"$R_2-2R_1$"])), (.55, set_("M", row=1, vals=[0, -2, -4])))
V.line("So minus two b is minus four, and b is two.",
       r"$-2b=-4$, so *$b=2$*.",
       (.05, hl("M", row=1, dur=2.5)), (.35, add("s1", "steps", lines=[r"-2b&=-4\;\Rightarrow\;b=2", r"a+3\cdot 2&=5\;\Rightarrow\;a=-1"], n=1, x=1080, y=560, size=66)))
V.line("Then [a] plus six is five, so [a] is minus one. We found a recipe, so the answer is yes.",
       r"$a+6=5$, so *$a=-1$*. A recipe exists: *yes*.",
       (.05, hl("M", row=0, dur=2.5)), (.3, set_("s1", n=2)), (.85, pip("nod", say="yes")), gap=.8)
V.line("Check it on the grid. Go backwards along one two. Then go along three four, twice. We land on five six.",
       r"Check: $-1\cdot(1,2)+2\cdot(3,4)=(5,6)$",
       (0, clear()), (.02, add("k", "plane", x=560, y=690, unit=62, xr=[-3, 8], yr=[-2.6, 6.7])),
       (.1, add("t", "pt", on="k", at=[5, 6], r=16, label="$(5,6)$", size=48, lx=26, ly=12)),
       (.28, add("k1", "vec", on="k", to=[-1, -2], color=2, width=10)), (.5, add("k2", "vec", on="k", **F([-1, -2]), to=[2, 2], color=3, width=10)), (.65, add("k3", "vec", on="k", **F([2, 2]), to=[5, 6], color=3, width=10)),
       (.2, add("c1", "tex", tex=r"-1\cdot{\color{orange}(1,2)}", x=1200, y=430, size=78)), (.55, add("c2", "tex", tex=r"+\,2\cdot{\color{green}(3,4)}", x=1200, y=560, size=78)), (.85, add("c3", "tex", tex=r"=(5,6)", x=1200, y=690, size=78)), (.92, pip("cheer")), gap=.9)

# ---- trap
V.line("When is the answer no? When the system breaks. Take one two and two four. They lie on the same line.",
       r"$(1,2)$ and $(2,4)$ lie on *one line*.",
       (0, clear()), (.35, add("N", "matrix", rows=[[1, 2, 5], [2, 4, 6]], aug=2, x=150, y=360, size=104)), (.45, hl("N", cells=[[0, 0], [1, 0], [0, 1], [1, 1]], color=2)),
       (.1, add("m", "plane", x=1150, y=720, unit=62, xr=[-1, 6], yr=[-1, 6.4])), (.4, add("m1", "vec", on="m", to=[2, 4], color=3, width=10)), (.36, add("m2", "vec", on="m", to=[1, 2], color=2, width=10)),
       (.8, add("ml", "vec", on="m", **F([-.5, -1]), to=[3.2, 6.4], head=False, color=0, width=6)), (.7, add("mt", "pt", on="m", at=[5, 6], r=16, label="$(5,6)$", size=46, lx=22, ly=14)),
       head=("Watch out", "When the answer is no", 4))
V.line("Reduce, and the last row says zero equals minus four. Impossible. So five six is not in this span.",
       r"$0=-4$ is impossible: *not in the span*.",
       (.02, set_("N", op=[1, r"$R_2-2R_1$"])), (.12, set_("N", row=1, vals=[0, 0, -4])), (.35, hl("N", row=1, color=4, dur=3)),
       (.35, add("z", "tex", tex=r"0=-4", x=370, y=800, size=96, align="center", color=4)), (.75, hl("mt", dur=2)), (.6, pip("worried")), gap=.9)
V.line("So when you see the word span, build a system. Arrows as columns, target behind the bar.",
       r"See *span*? Build $(\,v_1\;v_2\;|\;\text{target}\,)$.",
       (0, clear()), (.1, add("r1", "text", text=r"1.  vectors as *columns*, target behind the bar", x=200, y=430, size=68)),
       head=("Remember", "Span means: solve a system", 3))
V.line("A solution means yes. A row like zero equals four means no.",
       r"Solution: *yes*. Row $0=4$: *no*.",
       (.1, add("r2", "text", text=r"2.  a solution exists: *yes*", x=200, y=560, size=68)), (.5, add("r3", "text", text=r"3.  a row like $0=4$: *no*", x=200, y=690, size=68)), (.8, pip("cheer")))

V.notes(understand="The span of some vectors is everything you can reach by scaling them and adding: all points a·u + b·v. One vector (not 0) gives a line through 0, two independent ones give a plane, and a third may add nothing.",
        remember=["w ∈ Span{v₁, …, vₖ} exactly when the system with columns v₁, …, vₖ and right side w has a solution.",
                  "A span always contains 0 and is always a subspace.",
                  "Is there an h in the vector? Reduce to the last row and ask when it becomes 0 = 0."],
        trap="Writing the vectors as rows. They are the columns of the system, and the target goes behind the bar.",
        check=("For which h is (2, 5, h) in Span{(1, 2, 1), (0, 1, 3)}?",
               "a = 2 from the first row. Second row: 2·2 + b = 5, so b = 1. Third row: h = 2·1 + 1·3 = 5. Only h = 5."))
V.save()
