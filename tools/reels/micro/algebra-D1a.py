from dsl import *
V = Video("algebra-D1a", topic="D1", title="What a determinant is", part="Part 1 of 2", next="Next: determinant shortcuts", poster=4)
FP = [[.25, .15], [.25, .85], [.75, .85], [.75, .7], [.42, .7], [.42, .57], [.65, .57], [.65, .42], [.42, .42], [.42, .15]]
def stage(f=0, m=None):
    return [(f, add("bg", "plane", x=230, y=790, unit=105, xr=[0, 8], yr=[0, 5], ticks=False)),
            (f, add("p", "plane", x=230, y=790, unit=105, xr=[8, 8], yr=[5, 5], ticks=False, axes=False, grid=False, **({"m": m} if m else {}))),
            (f, add("sq", "poly", on="p", pts=[[0, 0], [1, 0], [1, 1], [0, 1]], tf=True, color=0)),
            (f, add("F", "poly", on="p", pts=FP, tf=True, color=2, fill=.75, stroke=False))]

# ---- hook
V.line("Here's a small square with a letter F on it. Its area is one. Now watch what a matrix does to it.",
       r"One small square, *area 1*.",
       *stage(), (.35, hl("sq", dur=1.5)), (.6, add("M", "matrix", rows=[[3, 1], [1, 2]], x=1300, y=245, size=104)), (0, pip("wave")), head=("The question", "What does a matrix do to area?"))
V.line("The columns say where the two sides go. The square turns into a slanted box, and it's much bigger.",
       r"The *columns* say where the two sides go.",
       (.12, add("e1", "vec", on="p", to=[1, 0], tf=True, color="cyan")), (.12, hl("M", col=0, dur=1.4)), (.45, add("c2", "poly", on="p", pts=[[1, 0], [2, 0], [2, 1], [1, 1]], tf=True, color=0, fill=.09)), (.25, add("e2", "vec", on="p", to=[0, 1], tf=True, color="yellow")), (.3, hl("M", col=1, dur=1.4, color="yellow")),
       (.5, set_("p", m=[3, 1, 1, 2])), (.8, hl("sq", dur=1.5)), (.85, pip("wow")))
V.line("How many times bigger? That one number is the determinant.",
       r"*Determinant* (square matrices only): how many times bigger the area gets.",
       (.2, add("d", "tex", tex=r"\det = \,?", x=1230, y=665, size=88, color="cyan")), (.6, hl("d", dur=1.8)), (.3, pip("think")), gap=.8)

# ---- intuition: ad - bc
V.line("Start easy. This matrix stretches three times to the side, and two times up. So the area is three times two, six.",
       r"Only stretching: area $3\cdot 2=$ *6*",
       (.05, set_("p", m=[3, 0, 0, 2])), (.05, set_("M", rows=[[3, 0], [0, 2]])), (.05, set_("d", tex=r"\det =")), (.35, hl("M", cell=[0, 0], dur=1.6)), (.52, hl("M", cell=[1, 1], dur=1.6)), (.8, set_("d", tex=r"\det = 3\cdot 2=6")),
       head=("The idea", "How much bigger?"))
V.line("Now let the sides lean towards each other. That costs area: one times one. Six minus one is five.",
       r"Leaning costs area: $6-1\cdot 1=$ *5*",
       (.1, set_("p", m=[3, 1, 1, 2])), (.1, set_("M", rows=[[3, 1], [1, 2]])), (.5, hl("M", cells=[[0, 1], [1, 0]], color=2, dur=2)), (.6, set_("d", tex=r"6-1\cdot 1=5")), (.75, hl("sq", dur=1.5)), (.9, pip("nod")))
V.line("That's the formula for two by two: [a] d minus b c. And every shape gets five times bigger, not only this square.",
       r"$2\times 2$: *$\det = ad-bc$*. It scales *every* area.",
       (.15, set_("d", tex=r"ad-bc=5")), (.3, hl("d", dur=2)), (.6, hl("F", dur=2.5)), gap=.9)

# ---- sign and zero
V.line("What if it's negative? Swap the two columns. The box has the same size, but the F is now a mirror image. So, minus five.",
       r"Negative: the picture is *flipped*. $1\cdot 1-3\cdot 2=$ *$-5$*",
       (.12, set_("d", tex=r"\det =\,?")), (.18, set_("p", m=[1, 3, 2, 1])), (.18, set_("M", rows=[[1, 3], [2, 1]])), (.65, hl("F", dur=2)), (.88, set_("d", tex=r"1\cdot 1-3\cdot 2=-5")), (.65, pip("wow")),
       head=("The sign", "Minus means mirror"))
V.line("And zero? Then the whole picture is squashed flat, onto a line. No area left. You can't undo that, so there's no inverse.",
       r"*$\det=0$*: squashed flat, so *no inverse*.",
       (.08, set_("p", m=[2, 2, 1, 1])), (.08, set_("M", rows=[[2, 2], [1, 1]])), (.1, set_("d", tex=r"\det =\,?")), (.5, set_("d", tex=r"2\cdot 1-2\cdot 1=0")), (.6, hl("d", dur=1.5, color=4)), (.7, pip("worried")),
       head=("Zero", "Squashed flat", 4), gap=1)

# ---- 3x3
V.line("For three by three, the determinant scales volume. We build it from small two by two ones. That's cofactor expansion.",
       r"$3\times 3$: *cofactor expansion*, many small $2\times 2$ determinants.",
       (0, clear()), (.1, add("A", "matrix", rows=[[0, -1, 3], [2, -6, 4], [3, 1, 2]], bracket="|", x=150, y=300, size=112)), (.6, hl("A", cells=[[1, 1], [1, 2], [2, 1], [2, 2]], dur=2.5)),
       head=("Bigger matrices", "Break it into small ones"))
V.line("Walk along one row. Each number is multiplied by what's left when you cover its own row and column.",
       r"Each number times *what is left* after covering its row and column.",
       (.05, hl("A", row=0, dur=2)), (.3, set_("A", mark=[[0, 0]])), (.65, set_("A", dim={"row": 0, "col": 0})), (.72, hl("A", cells=[[1, 1], [1, 2], [2, 1], [2, 2]], dur=2)), (.2, pip("point", look=[400, 380])))
V.line("Each place also has a sign, like a chessboard. One step to the side is one column swap, and a swap flips the sign.",
       r"*Chessboard signs*: each step is one swap, one flip.",
       (0, set_("A", dim=None)), (0, set_("A", unmark=True)), (.2, add("S", "matrix", rows=[["$+$", "$-$", "$+$"], ["$-$", "$+$", "$-$"], ["$+$", "$-$", "$+$"]], bracket="|", x=1080, y=300, size=112)),
       (.45, hl("S", cell=[0, 0], color=3, dur=1.2)), (.55, hl("S", cell=[0, 1], color=4, dur=1.4)), (.78, hl("S", cell=[0, 1], color=4, dur=1)), (.88, hl("S", cell=[0, 2], color=3, dur=1.2)), (.9, pip("nod")), gap=.9)

# ---- example
V.line("You may use any row or column, so pick one with zeros. Row one starts with zero, so that piece is gone.",
       r"Pick the row or column with the *most zeros*.",
       (.3, hl("A", row=0, dur=3)), (.65, set_("A", mark=[[0, 0]])), (.05, rm("S")), (.8, add("w", "steps", lines=[r"&+0", r"&-(-1)\cdot(-8)", r"&+3\cdot 20", r"&=0-8+60=52"], x=1120, y=375, size=78, lh=.55)),
       head=("Exercise sheet, Q18", "Choose the row with zeros"))
V.line("Next, the minus one. Cover its row and column. Two times two, minus four times three. That's minus eight.",
       r"Left over: $2\cdot 2-4\cdot 3=$ *$-8$*",
       (.02, set_("A", unmark=True)), (.05, set_("A", mark=[[0, 1]])), (.25, set_("A", dim={"row": 0, "col": 1})), (.42, hl("A", cells=[[1, 0], [2, 2]], dur=1.3)), (.62, hl("A", cells=[[1, 2], [2, 0]], color=2, dur=1.4)), (.1, pip("write")))
V.line("This place has a minus. So: minus, times minus one, times minus eight. That gives minus eight.",
       r"Place sign *$-$*: $\;-(-1)\cdot(-8)=$ *$-8$*",
       (.3, set_("w", n=2)), (.5, hl("w", line=1, dur=2.5)), (.1, set_("A", op=[0, r"sign $-$"])))
V.line("Now the three, on a plus. Left over: two times one, minus minus six times three. Two plus eighteen is twenty.",
       r"Left over: $2\cdot 1-(-6)\cdot 3=$ *20*",
       (0, set_("A", dim=None)), (0, set_("A", unmark=True)), (0, set_("A", op=[])), (.05, set_("A", mark=[[0, 2]])), (.12, set_("A", op=[0, r"sign $+$"])), (.28, set_("A", dim={"row": 0, "col": 2})), (.38, hl("A", cells=[[1, 0], [2, 1]], dur=1.4)), (.55, hl("A", cells=[[1, 1], [2, 0]], color=2, dur=1.6)), (.9, set_("w", n=3)))
V.line("Zero, minus eight, plus sixty. The determinant is fifty-two. Not zero, so this matrix has an inverse.",
       r"$0-8+60=$ *52*, not zero: there is an inverse.",
       (0, set_("A", dim=None)), (0, set_("A", op=[])), (0, set_("A", unmark=True)), (.2, set_("w", n=4)), (.4, hl("w", line=3, dur=2.5)), (.5, pip("cheer")), gap=.9)

# ---- trap + takeaway
V.line("The trap: two signs. The number has its own sign, and its place has one too. Write both down.",
       r"*Two signs*: the sign of the place *and* the sign of the number.",
       (0, clear()), (.12, add("bad", "tex", tex=r"(-1)\cdot(-8)=8", x=520, y=560, size=100, align="center")), (.15, pip("worried")), (.35, cross("bad")), (.4, add("ok", "tex", tex=r"\cssId{s}{\color{red}{-}}\cssId{n}{(-1)}\cdot(-8)=-8", x=1370, y=560, size=100, align="center")), (.45, hl("ok", part="n", dur=1.4)), (.65, hl("ok", part="s", dur=1.8, color=4)),
       head=("Watch out", "The minus of the place", 4), gap=.8)
V.line("So: the determinant says how much area or volume grows. Negative means flipped. Zero means flat.",
       r"*Size* of the change, *minus* = flipped, *0* = flat.",
       (0, clear()), (.08, add("r1", "text", text=r"$|\det A|$ :  how much area or volume grows", x=250, y=400, size=68)), (.55, add("r2", "text", text=r"$\det A<0$ :  flipped", x=250, y=540, size=68)), (.8, add("r3", "text", text=r"$\det A=0$ :  flat, no inverse", x=250, y=680, size=68)), head=("Remember", "One number, three messages", 3))
V.line("And to compute it, take the row or column with the most zeros.",
       r"Expand along the line with the *most zeros*.",
       (.2, add("r4", "text", text=r"expand where the *zeros* are", x=250, y=820, size=68)), (.75, pip("cheer")))

V.notes(understand="The determinant is the factor by which a matrix scales area (2 × 2) or volume (3 × 3). A minus means the picture is mirrored. Zero means it is squashed flat, so the matrix has no inverse.",
        remember=["2 × 2: det = ad − bc.", "Bigger: go along one row or column: place sign (+ − + …) times the number times the determinant left after covering its row and column.", "Any row or column gives the same answer, so take the one with the most zeros."],
        trap="Forgetting the sign of the place. For −1 on a minus place you need −(−1) = +1.",
        check=("Find det [2 0 1; 1 3 4; 0 0 5]. Pick a good row.", "Row 3 has two zeros. The 5 sits on a plus place, and [2 0; 1 3] is left: 5·(2·3 − 0·1) = 30."))
V.save()
