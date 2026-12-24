from dsl import *
V = Video("algebra-F2", topic="F2", title="Rotations, reflections, projections", next="Next: logic", poster=5)
F = lambda a: {"from": a}
def grid(n, m=(1, 0, 0, 1), k=None):
    """a snake through every grid line of [-n, n] x [-k, k], sent through the matrix m (one poly, so it can tween)"""
    k = k or n; I, J = range(-n, n + 1), range(k, -k - 1, -1); P = []
    for a, i in enumerate(I): P += [(i, -k), (i, k)] if a % 2 == 0 else [(i, k), (i, -k)]
    for a, j in enumerate(J): P += [(n, j), (-n, j)] if a % 2 == 0 else [(-n, j), (n, j)]
    return [[m[0] * x + m[1] * y, m[2] * x + m[3] * y] for x, y in P]
flat = lambda P: [c for p in P for c in p]
GRID = dict(on="p", fill=0, color="#4A6FAE")
import math
U = dict(x=480, y=560, unit=235, xr=[-1.25, 1], yr=[-1.2, .93], ticks=False, grid=False)
FLAG = [(.25, .2), (.25, .95), (.75, .95), (.75, .72), (.42, .72), (.42, .2)]
def rot(d): c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return (c, -s, s, c)
def send(m, P): return [[round(m[0] * x + m[1] * y, 4), round(m[2] * x + m[3] * y, 4)] for x, y in P]
def go(f, m, l1="$T(e_1)$", l2="$T(e_2)$", flag=True):
    """the picture moves by m: both arrows and the flag"""
    a, b = send(m, [(1, 0), (0, 1)]); return [(f, set_("e1", to=a, label=l1)), (f, set_("e2", to=b, label=l2))] + ([(f, set_("f", flat=flat(send(m, FLAG))))] if flag else [])
def stage(f=0, flag=True, l1="$e_1$", l2="$e_2$"):
    return [(f, add("p", "plane", **U))] + ([(f, add("f", "poly", on="p", pts=[list(q) for q in FLAG], color=1, fill=.45))] if flag else []) + [(f + .02, add("e1", "vec", on="p", to=[1, 0], color=2, width=12, label=l1, ld=40, lx=74, ly=-20)), (f + .04, add("e2", "vec", on="p", to=[0, 1], color=3, width=12, label=l2, ld=40, lx=-66, ly=-38))]
I = (1, 0, 0, 1)

# ---- hook
V.line("Turn a picture. Mirror it. Flatten it. Each of these moves is a matrix.",
       r"*Turn*, *mirror*, *flatten*: each move is a matrix.",
       *stage(), *go(.12, rot(45), "", ""), *go(.42, (1, 0, 0, -1), "", ""), *go(.6, (1, 0, 0, 0), "", ""), (.05, pip("wave")),
       (.12, add("h1", "text", text="turn", x=1300, y=400, size=80, align="center")), (.4, add("h2", "text", text="mirror", x=1300, y=540, size=80, align="center")), (.58, add("h3", "text", text="flatten", x=1300, y=680, size=80, align="center")),
       head=("The question", "How do you remember all these matrices?"))
V.line("You don't have to memorise them. One question gives you every single one: where do e one and e two land?",
       r"One question: *where do $e_1$ and $e_2$ land?*",
       (.1, rm("h1", "h2", "h3")), *go(.1, I, "$e_1$", "$e_2$"), (.5, hl("e1", dur=2)), (.6, hl("e2", dur=2)), (.6, add("m", "matrix", rows=[["?", "?"], ["?", "?"]], x=1130, y=420, size=110)), (.7, pip("point", look=[600, 500])), gap=.8)

# ---- rotation
V.line("Start with a rotation by the angle phi. The arrow e one has length one, so its tip moves on a circle.",
       r"Rotation by $\varphi$: the tip of $e_1$ moves on a *circle* of radius 1.",
       (0, rm("m", "f", "e2")), (.45, add("c", "shape", x=480, y=560, r=235, dash=True, color="dim", fill=0)), (.65, set_("e1", to=[.8192, .5736], label="$T(e_1)$")), (.8, add("an", "angle", on="p", at=[0, 0], **F([1, 0]), to=[.8192, .5736], label=r"$\varphi$", r=95)),
       head=("Rotation", "Follow e1 around the circle"))
V.line("How far right is it now? Cosine phi. How far up? Sine phi. That's what sine and cosine mean.",
       r"$T(e_1)=(\cos\varphi,\ \sin\varphi)$",
       (.15, add("co", "vec", on="p", to=[.8192, 0], head=False, color="cyan", width=9, label=r"$\cos\varphi$", lpos=.5, ld=-44)), (.45, add("si", "vec", on="p", **F([.8192, 0]), to=[.8192, .5736], head=False, color="yellow", width=9, label=r"$\sin\varphi$", lpos=.5, ld=-0, lx=88)),
       (.6, add("t1", "tex", tex=r"T(e_1)=(\cos\varphi,\,\sin\varphi)", x=1330, y=400, size=78, align="center", color=2)), (.85, pip("nod")))
V.line("And e two is always a quarter turn ahead of e one. A quarter turn sends [a], b to minus b, [a].",
       r"Quarter turn: $(a,b)\mapsto(-b,a)$",
       (0, rm("co", "si")), (.1, add("e2", "vec", on="p", to=[-.5736, .8192], color=3, width=12, label="$T(e_2)$", ld=50)), (.3, add("ra", "angle", on="p", at=[0, 0], **F([.8192, .5736]), to=[-.5736, .8192], right=True, r=80, color="dim")),
       (.6, add("t2", "tex", tex=r"(a,b)\mapsto(-b,\,a)", x=1330, y=530, size=78, align="center")), gap=.7)
V.line("So e two lands at minus sine phi, cosine phi. Two columns, and the rotation matrix is done.",
       r"$T(e_2)=(-\sin\varphi,\ \cos\varphi)$. Write both as *columns*.",
       (.1, set_("t2", tex=r"{\color{green}T(e_2)=(-\sin\varphi,\,\cos\varphi)}")), (.5, add("R", "tex", tex=r"\begin{pmatrix}{\color{orange}\cos\varphi}&{\color{green}-\sin\varphi}\\{\color{orange}\sin\varphi}&{\color{green}\cos\varphi}\end{pmatrix}", x=1300, y=705, size=80, align="center")), (.85, pip("nod")), gap=.9)

# ---- exam
V.line("The 2020 final asked for a quarter of pi. That's forty-five degrees. Sine and cosine are both root two over two.",
       r"2020 final: $\varphi=\frac{\pi}{4}$, and $\cos\varphi=\sin\varphi=\frac{\sqrt2}{2}$",
       (0, clear()), *stage(.02), *go(.3, rot(45)), (.6, add("cs", "tex", tex=r"\cos\tfrac{\pi}{4}=\sin\tfrac{\pi}{4}=\tfrac{\sqrt2}{2}", x=1330, y=430, size=84, align="center")), (.1, pip("write")),
       head=("In the exam", "Rotate by 45 degrees"))
V.line("Put that into the rotation matrix. It's the same root everywhere, so pull it out front. The only minus is top right.",
       r"Pull the $\frac{\sqrt2}{2}$ *out front*. One minus, top right.",
       (0, rm("cs")), (.08, add("A", "tex", tex=r"A=\begin{pmatrix}\frac{\sqrt2}{2}&-\frac{\sqrt2}{2}\\[.25em]\frac{\sqrt2}{2}&\frac{\sqrt2}{2}\end{pmatrix}", x=1330, y=430, size=92, align="center")), (.55, set_("A", tex=r"A=\frac{\sqrt2}{2}\begin{pmatrix}1&-1\\1&1\end{pmatrix}")), (.9, pip("nod")))
V.line("Then: apply T twice to three, minus two. Twice forty-five is a quarter turn. So our rule gives minus b, [a]: two, three.",
       r"$T^2$ is a quarter turn: $(3,-2)\mapsto(2,3)$",
       *go(.35, rot(90)), (.15, add("t3", "tex", tex=r"T^2(3,-2)=\;?", x=1330, y=640, size=84, align="center")), (.4, set_("t3", tex=r"T^2(a,b)=(-b,\,a)")), (.8, set_("t3", tex=r"T^2(3,-2)={\color{cyan}(2,3)}")), (.9, pip("cheer")), gap=.9)

# ---- reflection, projection
V.line("Now a mirror on the x axis. E one lies on the mirror, so it stays. E two flips down.",
       r"Reflection in the $x$-axis: $e_1$ stays, $e_2\mapsto(0,-1)$",
       (0, rm("A", "t3")), *go(.02, I, "$e_1$", "$e_2$"), (.2, add("mi", "vec", on="p", **F([-1.25, 0]), to=[1.25, 0], head=False, dash=True, color="cyan", width=5)), *go(.68, (1, 0, 0, -1)),
       (.45, add("M", "matrix", rows=[[1, " "], [0, " "]], x=1130, y=420, size=110)), (.5, hl("M", col=0, color=2, dur=1.4)), (.8, set_("M", rows=[[1, 0], [0, -1]])), (.85, hl("M", col=1, color=3, dur=2)),
       head=("Same question", "Mirror and shadow"))
V.line("And a projection is the shadow on the x axis. E one stays. E two is flattened to zero.",
       r"Projection onto the $x$-axis: $e_2\mapsto(0,0)$",
       (0, rm("mi")),        *go(.02, I, "$e_1$", "$e_2$"), (.03, set_("M", rows=[[1, " "], [0, " "]])), *go(.68, (1, 0, 0, 0), l2=""), (.8, set_("M", rows=[[1, 0], [0, 0]])), (.85, hl("M", col=1, color=3, dur=2)), (.95, pip("nod")), gap=.9)

# ---- composition
V.line("What if the exam gives two maps in a row? First turn clockwise by ninety degrees. Then mirror in the x axis.",
       r"First rotate 90° clockwise, *then* reflect in the $x$-axis.",
       (0, clear()), *stage(.02), *go(.5, rot(-90), "", ""), *go(.85, (0, 1, 1, 0), "", ""), (.45, add("b1", "text", text="1.  turn clockwise", x=1010, y=360, size=62)), (.75, add("b2", "text", text="2.  mirror", x=1010, y=460, size=62)),
       head=("In the exam", "Two maps in a row"))
V.line("Follow e one: down, then up. Follow e two: right, and it stays. So the columns are zero one, and one zero.",
       r"$e_1\to(0,-1)\to(0,1)\qquad e_2\to(1,0)\to(1,0)$",
       *go(0, I, "", ""), *go(.17, rot(-90), "", ""), *go(.3, (0, 1, 1, 0), "$T(e_1)$", "$T(e_2)$"),
       (.7, add("C", "matrix", rows=[[0, 1], [1, 0]], x=1130, y=550, size=110)), (.75, hl("C", col=0, color=2, dur=1.2)), (.9, hl("C", col=1, color=3, dur=2)), (.95, pip("nod")), gap=.8)
V.line("As a product, the first map stands on the right, because it touches the vector first.",
       r"First map on the *right*: it touches $v$ first.",
       (0, clear()), (.1, add("pr", "tex", tex=r"\underbrace{\begin{pmatrix}1&0\\0&-1\end{pmatrix}}_{\text{then mirror}}\;\underbrace{\begin{pmatrix}0&1\\-1&0\end{pmatrix}}_{\text{first turn}}=\begin{pmatrix}0&1\\1&0\end{pmatrix}", x=880, y=520, size=92, align="center")), (.6, pip("point", look=[1000, 500])), gap=.9)
V.line("The usual mistake is writing them in reading order. That gives a different matrix, so a different map.",
       r"Wrong order, *different map*.",
       (0, move("pr", y=390, s=.78)), (.3, add("wr", "tex", tex=r"\begin{pmatrix}0&1\\-1&0\end{pmatrix}\begin{pmatrix}1&0\\0&-1\end{pmatrix}=\begin{pmatrix}0&-1\\-1&0\end{pmatrix}", x=880, y=720, size=72, align="center")), (.6, cross("wr")), (.5, pip("worried")),
       head=("Watch out", "First map on the right", 4), gap=.9)
V.line("So whatever the map is: ask where e one lands, and where e two lands. Those are your columns.",
       r"Any map: *where do $e_1$ and $e_2$ land?* Those are the columns.",
       (0, clear()), (.25, add("r1", "text", text=r"column 1: where $e_1$ lands", x=230, y=430, size=72)), (.5, add("r2", "text", text=r"column 2: where $e_2$ lands", x=230, y=570, size=72)), (.75, add("r3", "text", text="two maps: the first one on the *right*", x=230, y=710, size=72)), (.85, pip("cheer")),
       head=("Remember", "One question, every matrix", 3))

V.notes(understand="Every one of these matrices comes from the same question: where do e₁ and e₂ land? Write the two answers as columns.",
        remember=["Rotation by φ: columns (cos φ, sin φ) and (−sin φ, cos φ). Quarter turn: (a, b) ↦ (−b, a).",
                  "Reflection in the x-axis: columns (1, 0) and (0, −1). Projection onto the x-axis: columns (1, 0) and (0, 0).",
                  "First S, then T has the matrix T·S. Two rotations add their angles."],
        trap="Multiplying in reading order. The map that acts first stands on the right, next to the vector.",
        check=("Find the matrix of the map that first projects onto the x-axis and then rotates by 90° (counterclockwise).",
               "e₁ stays (1, 0), then turns to (0, 1). e₂ goes to (0, 0) and stays there. A = [0 0; 1 0]."))
V.save()
