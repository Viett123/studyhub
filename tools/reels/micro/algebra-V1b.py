from dsl import *
V = Video("algebra-V1b", topic="V1", title="Areas with vectors", part="Part 2 of 2", next="Next: linear systems", poster=9)

# ---- hook
V.line("Here are two arrows, u and v. Slide a copy of each to the tip of the other. You get a slanted box: a parallelogram.",
       r"Two arrows $u$ and $v$ span a *parallelogram*.",
       (0, add("p", "plane", x=190, y=810, unit=112, xr=[0, 6], yr=[0, 4], ticks=False)),
       (.08, add("u", "vec", on="p", to=[2, 3], color=0, width=9, label="$u$", size=54)), (.16, add("v", "vec", on="p", to=[4, 1], color=2, width=9, label="$v$", size=54)),
       (.4, add("u2", "vec", on="p", **{"from": [4, 1]}, to=[6, 4], color=0, dash=True, head=False)), (.5, add("v2", "vec", on="p", **{"from": [2, 3]}, to=[6, 4], color=2, dash=True, head=False)),
       (.75, add("par", "poly", on="p", pts=[[0, 0], [4, 1], [6, 4], [2, 3]], color="cyan", stroke=False, fill=.25)), (.05, pip("wave")),
       head=("The question", "How big is this area?"))
V.line("How big is its area? Nobody gave us a height. But four coordinates are enough.",
       r"No height given. But *four coordinates* are enough.",
       (.05, hl("par", dur=2)), (.1, pip("think")), (.6, add("uu", "tex", tex=r"u=(2,\,3)", x=1130, y=470, size=90, color=0)), (.72, add("vv", "tex", tex=r"v=(4,\,1)", x=1130, y=610, size=90, color=2)), gap=.9)

# ---- why
V.line("Put a big box around it. It's two plus four wide, and three plus one high. That's twenty-four.",
       r"Big box: $(2+4)\cdot(3+1)=24$",
       (0, rm("uu", "vv")), (.08, add("big", "line", on="p", pts=[[190, 810], [862, 810], [862, 362], [190, 362], [190, 810]], color="yellow", width=6)),
       (.6, add("c", "steps", lines=[r"\text{big box}\quad&\;\;24", r"\text{2 rectangles}\quad&{-}4", r"\text{2 flat triangles}\quad&{-}4", r"\text{2 steep triangles}\quad&{-}6", r"\text{area}\quad&=10"], n=1, x=1000, y=360, size=62, lh=.5)), (.7, pip("write")),
       head=("The idea", "Cut away the corners"))
V.line("Now cut off what's too much. Two small rectangles, each two wide and one high. Minus four.",
       r"Two rectangles, each $2\cdot 1$: *minus 4*.",
       (.3, add("r1", "poly", on="p", pts=[[4, 0], [6, 0], [6, 1], [4, 1]], color=4, label="2", fill=.4)), (.4, add("r2", "poly", on="p", pts=[[0, 3], [2, 3], [2, 4], [0, 4]], color=4, label="2", fill=.4)), (.85, set_("c", n=2)))
V.line("Two flat triangles. Each is half of four times one, so two. Together, minus four.",
       r"Two flat triangles, each $\frac12\cdot 4\cdot 1=2$: *minus 4*.",
       (.05, add("t1", "poly", on="p", pts=[[0, 0], [4, 0], [4, 1]], color=1, label="2", fill=.45, lx=14, ly=2, size=38)), (.15, add("t2", "poly", on="p", pts=[[2, 3], [2, 4], [6, 4]], color=1, label="2", fill=.45, lx=-14, ly=0, size=38)), (.85, set_("c", n=3)))
V.line("Two steep triangles. Half of two times three is three. Together, minus six.",
       r"Two steep triangles, each $\frac12\cdot 2\cdot 3=3$: *minus 6*.",
       (.05, add("t3", "poly", on="p", pts=[[0, 0], [0, 3], [2, 3]], color=3, label="3", fill=.4)), (.15, add("t4", "poly", on="p", pts=[[4, 1], [6, 1], [6, 4]], color=3, label="3", fill=.4)), (.85, set_("c", n=4)))
V.line("Twenty-four minus fourteen. The parallelogram has area ten.",
       r"$24-4-4-6=$ *10*",
       (.35, set_("c", n=5)), (.5, hl("c", line=4, dur=2.5)), (.5, hl("par", dur=2.5)), (.7, pip("cheer")), gap=1)
V.line("You don't have to cut corners every time. Do the same cutting with letters, and almost everything cancels.",
       r"Box $(a+b)(c+d)$ minus the corners: almost everything *cancels*.",
       (0, clear()), (.1, add("m", "matrix", rows=[["$a$", "$b$"], ["$c$", "$d$"]], bracket="|", x=250, y=330, size=110)),
       (.12, add("mu", "text", text="$u$", x=345, y=735, size=70, color=0, align="center")), (.16, add("mv", "text", text="$v$", x=495, y=735, size=70, color=2, align="center")),
       (.45, add("k", "steps", lines=[r"&(a+b)(c+d)", r"&-2ad-bd-ac", r"&=bc-ad"], n=1, x=880, y=420, size=84, lh=.5)), (.62, set_("k", n=2)), (.92, set_("k", n=3)),
       head=("The shortcut", "The determinant"))
V.line("What's left is the determinant: [a] d minus b c, up to the sign. So write u and v as columns, and multiply along the diagonals.",
       r"What's left is the *determinant* $ad-bc$, up to the sign.",
       (.12, hl("k", line=2, dur=2)), (.35, rm("k")), (.4, add("f", "tex", tex=r"\text{area}=|\,ad-bc\,|", x=860, y=420, size=88)),
       (.52, set_("m", rows=[[2, 4], [3, 1]])), (.75, hl("m", cells=[[0, 0], [1, 1]], color=3)), (.9, hl("m", cells=[[0, 1], [1, 0]], color=2)))
V.line("Two times one, minus four times three. That's minus ten.",
       r"$2\cdot 1-4\cdot 3=-10$",
       (.05, hl("m", cells=[[0, 0], [1, 1]], color=3)), (.3, hl("m", cells=[[0, 1], [1, 0]], color=2)), (.1, add("n", "steps", lines=[r"2\cdot 1-4\cdot 3&=-10", r"\text{area}&=|-10|=10"], n=1, x=860, y=590, size=78)), (.8, pip("worried", dur=2)))
V.line("The minus only tells you which arrow you wrote first. An area is never negative. So ten.",
       r"An area is *never negative*: $|-10|=10$.",
       (.6, set_("n", n=2)), (.8, hl("n", line=1, dur=2)), (.9, pip("nod")), gap=1)

# ---- space
V.line("In space, the arrows have three coordinates, so there's no two by two determinant. Here you use the cross product.",
       r"In space, use the *cross product* $u\times v$.",
       (0, clear()), (.05, add("fl", "poly", pts=[[230, 760], [620, 800], [860, 660], [470, 620]], color="cyan", fill=.25, stroke=False)),
       (.05, add("a1", "vec", **{"from": [230, 760]}, to=[620, 800], color=0, width=9, label="$u$", size=54)), (.12, add("a2", "vec", **{"from": [230, 760]}, to=[470, 620], color=2, width=9, label="$v$", size=54)),
       (.75, add("a3", "vec", **{"from": [230, 760]}, to=[230, 370], color="yellow", width=11, label=r"$u\times v$", size=54, lx=60)),
       head=("In space", "The cross product"))
V.line("It's a new arrow, at a right angle to both. And its length is exactly the area.",
       r"A new arrow, *perpendicular to both*. Its *length is the area*.",
       (.15, hl("a3", dur=2)), (.3, add("rt", "angle", at=[230, 760], **{"from": [230, 370]}, to=[620, 800], r=90, right=True)), (.65, hl("fl", dur=3)), (.7, add("ar", "tex", tex=r"\text{area}=|u\times v|", x=960, y=450, size=92)), (.8, pip("nod")))
V.line("Why? Each coordinate is [a] d minus b c again: the area of the shadow on one wall. Pythagoras combines the three.",
       r"Each coordinate is a *shadow area*, again an $ad-bc$ (up to sign).",
       (.15, add("cr", "tex", tex=r"u\times v=(\cssId{x}{s_1},\,\cssId{y}{s_2},\,\cssId{z}{s_3})", x=960, y=600, size=72)), (.5, hl("cr", part="x")), (.6, hl("cr", part="y")), (.7, hl("cr", part="z")),
       (.78, add("py", "tex", tex=r"|u\times v|=\sqrt{s_1^2+s_2^2+s_3^2}", x=960, y=735, size=62)), gap=.9)

# ---- example
V.line("Now the triangle A, B, C from part one. Write the two arrows from B under each other.",
       r"Triangle $ABC$ from part 1: write $\overrightarrow{BA}$ over $\overrightarrow{BC}$.",
       (0, clear()), (.45, add("M", "matrix", rows=[[-1, -1, 0], [0, -1, 1]], x=300, y=390, size=100, bracket="[")),
       (.5, add("lb1", "tex", tex=r"\overrightarrow{BA}", x=130, y=490, size=68, color=0)), (.6, add("lb2", "tex", tex=r"\overrightarrow{BC}", x=130, y=640, size=68, color=2)),
       (.5, pip("point", look=[500, 500])), head=("Exam example", "Area of a triangle"))
V.line("First coordinate: cover column one. Minus one times one, minus zero times minus one. That's minus one.",
       r"Cover column 1: $(-1)\cdot 1-0\cdot(-1)=$ *$-1$*",
       (.15, set_("M", dim={"col": 0})), (.35, hl("M", cells=[[0, 1], [1, 2]], color=3)), (.6, hl("M", cells=[[0, 2], [1, 1]], color=2)),
       (.8, add("x", "steps", lines=[r"\text{1st:}\quad&{-}1", r"\text{2nd:}\quad&{-}(-1)=1", r"\text{3rd:}\quad&\;\;\;1"], n=1, x=1100, y=460, size=78, lh=.6)))
V.line("Second: cover column two. We get minus one. But the middle one always flips its sign. So plus one.",
       r"Cover column 2: $(-1)\cdot 1-0\cdot 0=-1$. *Flip the middle*: $+1$.",
       (.08, set_("M", dim={"col": 1})), (.25, hl("M", cells=[[0, 0], [1, 2]], color=3)), (.35, hl("M", cells=[[0, 2], [1, 0]], color=2)), (.55, pip("worried", dur=1.6)), (.85, set_("x", n=2)))
V.line("Third: cover column three. Minus one times minus one, minus minus one times zero. That's one.",
       r"Cover column 3: $(-1)(-1)-(-1)\cdot 0=$ *1*",
       (.08, set_("M", dim={"col": 2})), (.3, hl("M", cells=[[0, 0], [1, 1]], color=3)), (.6, hl("M", cells=[[0, 1], [1, 0]], color=2)), (.88, set_("x", n=3)), (.95, pip("nod")))
V.line("The length is the square root of three. That's the parallelogram. A triangle is half of it.",
       r"Length $\sqrt3$ is the parallelogram. The triangle is *half*.",
       (0, clear()), (.02, add("L", "tex", tex=r"|(-1,1,1)|=\sqrt{1+1+1}=\sqrt3", x=880, y=440, size=66)),
       (.3, add("P", "poly", pts=[[150, 780], [560, 780], [760, 420], [350, 420]], color="cyan", fill=.22)), (.65, add("T", "poly", pts=[[150, 780], [560, 780], [350, 420]], color="yellow", fill=.5)),
       (.78, add("H", "tex", tex=r"\text{triangle}=\frac{\sqrt3}{2}", x=880, y=640, size=92)), (.85, pip("cheer")), gap=1.1)

# ---- trap + takeaway
V.line("So the classic mistake is to stop at root three. If the question says triangle, take half.",
       r"The trap: stopping at $\sqrt3$. *Triangle means half.*",
       (0, clear()), (.1, add("bad", "tex", tex=r"\text{triangle}=\sqrt3", x=960, y=450, size=100, align="center")), (.15, pip("worried")), (.4, cross("bad")), (.75, add("ok", "tex", tex=r"\text{triangle}=\tfrac12\cdot\sqrt3", x=960, y=680, size=100, align="center", color=3)),
       head=("Watch out", "Triangle means half", 4), gap=.9)
V.line("Remember: in the plane, the determinant without its sign. In space, the length of the cross product.",
       r"Plane: *determinant*, no sign. Space: *length of $u\times v$*.",
       (0, clear()), (.12, add("g1", "text", text="*in the plane*", x=190, y=450, size=72)), (.25, add("g2", "tex", tex=r"|\,ad-bc\,|", x=900, y=450, size=96)),
       (.55, add("g3", "text", text="*in space*", x=190, y=650, size=72)), (.7, add("g4", "tex", tex=r"|\,u\times v\,|", x=900, y=650, size=96)), (.9, pip("cheer")), head=("Remember", "Which area tool?", 3))

V.notes(understand="Two arrows span a parallelogram. In the plane its area is the size of the determinant, because cutting the corners off the surrounding box leaves exactly ad − bc (up to sign). In space the cross product does the same job: its length is the area.",
        remember=["Plane: area = |ad − bc|, with u and v as the columns.",
                  "Space: u × v = (u₂v₃ − u₃v₂, u₃v₁ − u₁v₃, u₁v₂ − u₂v₁), area = |u × v|. Check: u × v must have dot product 0 with u and with v.",
                  "A triangle has half the area of the parallelogram."],
        trap="Forgetting to flip the sign of the middle coordinate, or forgetting the half for a triangle.",
        check=("Find the area of the triangle with corners P = (1, 0), Q = (4, 2), R = (2, 5).",
               "Both arrows from P: PQ = (3, 2), PR = (1, 5). Determinant 3·5 − 1·2 = 13. The triangle is half: **13/2**."))
V.save()
