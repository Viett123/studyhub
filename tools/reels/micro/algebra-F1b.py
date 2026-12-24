from dsl import *
V = Video("algebra-F1b", topic="F1", title="Kernel and image", part="Part 2 of 3", next="Next: prove that a map is linear", poster=5)
F = lambda a: {"from": a}
def grid(n, m=(1, 0, 0, 1), k=None):
    """a snake through every grid line of [-n, n] x [-k, k], sent through the matrix m (one poly, so it can tween)"""
    k = k or n; I, J = range(-n, n + 1), range(k, -k - 1, -1); P = []
    for a, i in enumerate(I): P += [(i, -k), (i, k)] if a % 2 == 0 else [(i, k), (i, -k)]
    for a, j in enumerate(J): P += [(n, j), (-n, j)] if a % 2 == 0 else [(-n, j), (n, j)]
    return [[m[0] * x + m[1] * y, m[2] * x + m[3] * y] for x, y in P]
flat = lambda P: [c for p in P for c in p]
GRID = dict(on="p", fill=0, color="#4A6FAE")
PL = dict(x=600, y=562, unit=66, xr=[-6, 6], yr=[-4, 4.3])
A = (0, 2, 0, 2)
PTS = [-5, -3, -1, 2, 4]

# ---- hook
V.line("Watch what this map does to the plane. The whole grid gets squashed onto one line.",
       r"$T(x,y)=(2y,2y)$ squashes the plane onto *one line*.",
       (0, add("p", "plane", **PL)), (.05, add("g", "poly", pts=grid(5, k=2), **GRID)), (.1, add("T", "tex", tex=r"T(x,y)=(2y,2y)", x=1450, y=340, size=68, align="center")),
       (.6, set_("g", flat=flat(grid(5, A, 2)))), (.8, add("l0", "vec", on="p", **F([-4, -4]), to=[4, 4], head=False, color=0, width=9)), (.1, pip("wave")), (.85, pip("wow")),
       head=("The question", "What gets lost, and what is left?"))
V.line("So two questions. Which points got lost, crushed down to zero? And which points can still be hit?",
       r"What is *crushed to 0*? What can still be *hit*?",
       (.3, add("q1", "text", text="crushed to 0?", x=1450, y=500, size=62, align="center", color=4)), (.75, add("q2", "text", text="still hit?", x=1450, y=620, size=62, align="center", color=3)), (.5, pip("think")), gap=.8)

# ---- idea
V.line("Undo it for a moment. Take the points on the x axis. There, y is zero.",
       r"Back to the start: points with $y=0$.",
       (0, rm("q1", "q2", "l0")), (.05, set_("g", flat=flat(grid(5, k=2)))), *[(.45 + .06 * i, add(f"k{i}", "pt", on="p", at=[a, 0], color=4, r=15)) for i, a in enumerate(PTS)],
       head=("The idea", "Crushed to zero: the kernel"))
V.line("Now apply the map. All of them fall into zero. All the inputs that go to zero: that's the kernel.",
       r"*Kernel* = all inputs with $T(v)=0$",
       (.12, set_("g", flat=flat(grid(5, A, 2)))), *[(.12, set_(f"k{i}", at=[0, 0])) for i in range(5)],
       (.5, add("K", "tex", tex=r"\ker T:\;\text{sent to }0", x=1450, y=500, size=64, align="center", color=4)), (.55, add("kl", "vec", on="p", **F([-6, 0]), to=[6, 0], head=False, color=4, width=10)), (.85, pip("nod")), gap=.9)
V.line("And the image is all the outputs you can hit. Here it's only this line. The rest of the plane is never reached.",
       r"*Image* = all the outputs you can hit",
       (.2, add("I", "tex", tex=r"\operatorname{im}T:\;\text{outputs we hit}", x=1450, y=620, size=64, align="center", color=3)), (.35, add("il", "vec", on="p", **F([-4, -4]), to=[4, 4], head=False, color=3, width=10)), (.7, add("n", "pt", on="p", at=[-3, 2], color="dim", r=13, label="never", size=42)),
       head=("The idea", "What you can hit: the image"), gap=.9)
V.line("Keep the two sides apart. The kernel sits among the inputs. The image sits among the outputs.",
       r"Kernel: on the *input* side. Image: on the *output* side.",
       (0, clear()), (.05, add("V", "shape", x=480, y=560, rx=290, ry=250, color=0, fill=.08)), (.05, add("W", "shape", x=1260, y=560, rx=290, ry=250, color=0, fill=.08)),
       (.05, add("Vt", "text", text="inputs", x=480, y=290, size=52, align="center", over=True, color="dim")), (.05, add("Wt", "text", text="outputs", x=1260, y=290, size=52, align="center", over=True, color="dim")), (.1, add("ar", "arrow", **{"from": [790, 560], "to": [950, 560]}, label="$T$", width=8)),
       (.35, add("ke", "shape", x=480, y=620, rx=165, ry=95, color=4, fill=.3)), (.36, add("ket", "text", text="kernel", x=480, y=640, size=56, align="center", over=True)),
       (.45, add("z", "pt", x=1260, y=690, at=[0, 0], r=14, label="0", size=48)), (.48, add("a1", "arrow", **{"from": [650, 640], "to": [1235, 692]}, color=4, width=5)),
       (.78, add("im", "shape", x=1260, y=590, rx=205, ry=150, color=3, fill=.25)), (.79, add("imt", "text", text="image", x=1260, y=570, size=56, align="center", over=True)), gap=.9)

# ---- example
V.line("Now find both by hand. Here's the matrix of our map.",
       r"$T(x,y)=(2y,2y)$ as a matrix",
       (0, clear()), (.1, add("M", "matrix", rows=[[0, 2], [0, 2]], x=130, y=430, size=110, label=r"$A=$")), (.6, pip("write")),
       head=("In the exam", "Find both from the matrix"))
V.line("Kernel first. Solve A x equals zero. Both rows say two y equals zero, so y is zero.",
       r"Kernel: solve $Ax=0$. Here $2y=0$, so $y=0$.",
       (.1, add("s1", "text", text=r"*kernel*:  $Ax=0$", x=820, y=350, size=66)), (.4, hl("M", row=0, dur=2)), (.45, hl("M", row=1, dur=2)), (.6, add("s2", "tex", tex=r"2y=0\;\Rightarrow\;y=0", x=820, y=455, size=70)))
V.line("And x? Nothing stops it, x is free. So the kernel is every multiple of one zero.",
       r"$x$ is free: *$\ker T=$ Span$\{(1,0)\}$*",
       (.15, set_("s2", tex=r"2y=0\;\Rightarrow\;y=0,\;x\text{ free}")), (.6, add("s3", "tex", tex=r"\ker T=\text{Span}\{(1,0)\}", x=820, y=555, size=70, color=4)), (.9, pip("nod")), gap=.8)
V.line("Now the image. Every output is x times column one, plus y times column two. So the image is the span of the columns.",
       r"Image: $A\binom{x}{y}=x\cdot$column 1$\;+\;y\cdot$column 2",
       (.05, add("t1", "text", text="*image*:  span of the columns", x=820, y=710, size=66)), (.3, hl("M", col=0, color=2, dur=1.6)), (.5, hl("M", col=1, color=3, dur=1.6)))
V.line("Column one is zero, so it adds nothing. Column two gives two two, the direction one one.",
       r"*$\operatorname{im}T=$ Span$\{(2,2)\}=$ Span$\{(1,1)\}$*",
       (.05, hl("M", col=0, color=4, dur=1.6)), (.45, hl("M", col=1, color=3, dur=2)), (.65, add("t2", "tex", tex=r"\operatorname{im}T=\text{Span}\{(1,1)\}", x=820, y=815, size=70, color=3)), (.9, pip("nod")), gap=.9)

# ---- why the dimensions add up
V.line("Count dimensions. We started with two. One was crushed, one survived. That always adds up.",
       r"*$\dim V=\dim\ker T+\dim\operatorname{im}T$*",
       (0, clear()), (.15, add("d", "tex", tex=r"2={\color{red}1}+{\color{green}1}", x=880, y=430, size=130, align="center")), (.75, add("d2", "tex", tex=r"\dim V={\color{red}\dim\ker T}+{\color{green}\dim\operatorname{im}T}", x=880, y=640, size=92, align="center")),
       head=("Why it works", "Every input direction is counted"), gap=.8)
V.line("Why? Reduce the matrix and look at its columns. This one is from the practice test. It's already reduced.",
       r"Practice test: $T(x,y,z)=(2x+y,\,2y-z)$",
       (0, rm("d")), (.05, move("d2", y=320, s=.85)), (.35, add("N", "matrix", rows=[[2, 1, 0], [0, 2, -1]], x=180, y=460, size=110)), (.6, pip("point", look=[500, 600])))
V.line("A column with a pivot gives one direction of the image. A column without one gives a free variable, so one direction of the kernel.",
       r"Pivot column: *image*. Free column: *kernel*.",
       (.05, set_("N", mark=[[0, 0], [1, 1]], color=3)), (.3, add("n1", "text", text="2 pivots:  $\\dim\\operatorname{im}T=2$", x=900, y=560, size=62, color=3)), (.6, hl("N", col=2, color=4, dur=3)), (.75, add("n2", "text", text="1 free:  $\\dim\\ker T=1$", x=900, y=670, size=62, color=4)))
V.line("Each column is one or the other. So the two numbers add up to all the columns. Here, one plus two is three.",
       r"Kernel $1$ + image $2$ = *3 columns*",
       (.1, hl("N", col=0, color=3, dur=2)), (.15, hl("N", col=1, color=3, dur=2)), (.2, hl("N", col=2, color=4, dur=2)), (.7, set_("d2", tex=r"3={\color{red}1}+{\color{green}2}")), (.85, pip("cheer")), gap=.9)

# ---- trap
V.line("Careful: the sum is the dimension of the input space. Here inputs have three entries, and outputs only two. Three is the right total.",
       r"The total is the dimension of the *inputs*: 3, not 2.",
       (0, clear()), (.1, add("m", "tex", tex=r"T:\R^3\to\R^2", x=880, y=390, size=110, align="center")), (.35, add("bad", "tex", tex=r"\dim\ker T+\dim\operatorname{im}T=2", x=880, y=570, size=84, align="center")), (.5, cross("bad")), (.45, pip("worried")), (.8, add("good", "tex", tex=r"\dim\ker T+\dim\operatorname{im}T=3", x=880, y=730, size=84, align="center", color="cyan")),
       head=("Watch out", "Count the inputs", 4), gap=.9)
V.line("So: for the kernel, solve A x equals zero. For the image, keep the pivot columns.",
       r"Kernel: solve $Ax=0$. Image: *pivot columns* of $A$.",
       (0, clear()), (.15, add("w1", "text", text=r"kernel:  solve $Ax=0$", x=230, y=430, size=72)), (.6, add("w2", "text", text=r"image:  pivot columns of $A$", x=230, y=570, size=72)),
       head=("Remember", "Kernel in, image out", 3))
V.line("Then check your answer: the two dimensions must add up to the number of columns.",
       r"Check: the dimensions add up to the *number of columns*.",
       (.2, add("w3", "text", text=r"check:  $\dim\ker T+\dim\operatorname{im}T=$ columns", x=230, y=710, size=72)), (.75, pip("cheer")))

V.notes(understand="The kernel is everything the map crushes to 0. The image is everything the map can hit. Each input direction is either crushed or survives, so the two dimensions add up to the dimension of the input space.",
        remember=["Kernel: solve Ax = 0 and write the solutions as a span (one vector per free variable).",
                  "Image: span of the columns; a basis is the pivot columns of the original A.",
                  "dim V = dim ker T + dim im T, where V is the input space (number of columns)."],
        trap="Using the output dimension as the total. For T : R³ → R² the two dimensions add up to 3.",
        check=("T(x, y) = (x, x). Find kernel and image and check the dimensions.",
               "Kernel: x = 0, so (0, y): Span{(0, 1)}. Image: all (x, x): Span{(1, 1)}. Check: 1 + 1 = 2 = dim R²."))
V.save()
