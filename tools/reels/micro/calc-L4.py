import sympy as sp
from dsl import *
V = Video("calc-L4", topic="L4", title="Continuity", next="Next: proving that a root exists", poster=9)
x, c = sp.symbols("x c")
L, Rr = x**2 - c**2, c*x + 20
assert sp.solve(sp.Eq(L.subs(x, 4), Rr.subs(x, 4)), c) == [-2] and sp.expand((c + 2)**2) == c**2 + 4*c + 4 == sp.expand(Rr.subs(x, 4) - L.subs(x, 4))
assert (L.subs({x: 4, c: 0}), Rr.subs({x: 4, c: 0})) == (16, 20) and L.subs({x: 4, c: -2}) == 12 == Rr.subs({x: 4, c: -2})
assert sp.limit((x**2 - 1)/(x - 1), x, 1) == 2
OX, OY, U, Q = 190, 750, 108, 21
P = lambda a, b=0: [round(OX + U*a), round(OY - Q*b)]
def dot(id, p, col, full=True, r=15): return add(id, "shape", x=p[0], y=p[1], r=r, fill=1 if full else 0, color=col, over=True)
wave = lambda t: 520 - 130*__import__("math").sin(t/210)
pen = lambda t: dict(x=t + 42, y=wave(t) - 42)

V.line("Take a pen and draw a curve. If you never lift the pen, the curve is continuous. With a picture, that's easy to see. But in the exam you get a formula.",
       r"*Continuous*: drawn without lifting the pen",
       (.02, add("pe", "icon", name="pencil", size=100, color="yellow", over=True, **pen(260))), (.04, pip("wave")), *[(.1 + .06*i, move("pe", dur=.7, **pen(260 + 230*(i + 1)))) for i in range(5)], *[(.1 + .06*i, add(f"w{i}", "line", pts=[[260 + 230*i + 23*k, round(wave(260 + 230*i + 23*k))] for k in range(11)], color=0, width=10)) for i in range(5)],
       (.8, add("q", "tex", tex=r"g(x)=\ldots\ ?", x=880, y=790, size=84, align="center")), (.85, pip("think")), head=("The question", "Can you draw it in one go?"))

V.line("Think of a train track made of two pieces. At the joint, three things must sit at the same height: the left piece, the right piece, and the bolt in the middle.",
       r"Left piece, right piece and *bolt*: the same height",
       (0, clear()), (.05, add("t1", "line", pts=[[300, 640], [866, 540]], color=2, width=14)), (.12, add("t2", "line", pts=[[894, 536], [1460, 480]], color=3, width=14)), (.3, add("bo", "shape", x=880, y=538, r=22, fill=0, color="yellow", over=True)), (.5, add("l1", "text", text="left", x=520, y=700, size=60, align="center", color=2)), (.55, hl("t1", dur=1)), (.62, add("l2", "text", text="right", x=1250, y=620, size=60, align="center", color=3)), (.65, hl("t2", dur=1)), (.78, rm("bo")), (.78, dot("b2", [880, 538], "yellow", True, 22)), (.8, add("l3", "text", text="bolt", x=880, y=440, size=60, align="center", color="yellow")), (.88, pip("nod")), head=("The idea", "Two pieces and a bolt"))
V.line("What can go wrong? The pieces meet, but the bolt is missing or sits too high: a hole. You can repair it, so it's called removable.",
       r"*Removable*: only one point is wrong",
       (0, clear()), (.15, add("h1", "line", pts=[[160, 660], [326, 565]], color=0, width=10)), (.17, add("h2", "line", pts=[[354, 549], [520, 454]], color=0, width=10)), (.25, dot("ho", [340, 557], "yellow", False)), (.45, dot("hb", [340, 380], "yellow")), (.8, add("n1", "text", text="removable", x=340, y=800, size=60, align="center", color="yellow")), (.4, pip("worried")))
V.line("Or the pieces end at different heights: a jump. Or the curve shoots off to infinity. Those two you can't repair with one point.",
       r"*Jump* and *infinite*: no repair",
       (.05, add("j1", "line", pts=[[720, 660], [886, 600]], color=0, width=10)), (.1, dot("j0", [900, 595], 0, False)), (.12, dot("j3", [900, 440], 0)), (.14, add("j2", "line", pts=[[900, 440], [1080, 390]], color=0, width=10)), (.25, add("n2", "text", text="jump", x=900, y=800, size=60, align="center", color=2)),
       (.4, add("v", "line", pts=[[1460, 300], [1460, 690]], color="dim", width=4, dash=True)), (.42, add("i1", "line", pts=[[1460 - d, round(690 - 550000/d**2)] for d in range(200, 37, -6)], color=0, width=10)), (.46, add("i2", "line", pts=[[1460 + d, round(690 - 550000/d**2)] for d in range(200, 37, -6)], color=0, width=10)), (.55, add("n3", "text", text="infinite", x=1440, y=800, size=60, align="center", color=4)), (.8, pip("think")), gap=.8)

V.line("Now in maths. Limit from the left, limit from the right, and the value at the point. All three have to be the same number.",
       r"Three numbers, *all the same*",
       (0, clear()), (.02, add("r", "tex", tex=r"\cssId{a}{\lim_{x\to a^-}f(x)}=\cssId{b}{\lim_{x\to a^+}f(x)}=\cssId{c}{f(a)}", x=960, y=560, size=108, align="center")), (.2, hl("r", part="a", color=2, dur=1.3)), (.38, hl("r", part="b", color=3, dur=1.3)), (.55, hl("r", part="c", color="yellow", dur=1.3)), (.85, pip("nod")), head=("The rule", "Left, right and value"), gap=.9)

ex = r"g(x)=\begin{cases}x^2-c^2&x<4\\ cx+20&x\ge4\end{cases}"
def joint(k, col="yellow"):
    a, b = (lambda t: t*t - k*k), (lambda t: k*t + 20)
    return [add("gl", "line", pts=curve(a, 0, 4, OX, OY, U, Q), color=2, width=10, over=True), add("gr", "line", pts=curve(b, 4, 7.7, OX, OY, U, Q), color=3, width=10, over=True)]
g0, g2 = joint(0), joint(-2)
V.line("The example. Find c, so that this function is continuous. Two pieces, and each one alone is smooth. So only the joint counts, at x equals four.",
       r"Only the *joint* at $x=4$ can break",
       (0, clear()), (.05, add("g", "tex", tex=ex, x=1090, y=350, size=66)), (.4, add("ax", "line", pts=[P(-.3), P(8)], color="dim", width=4)), (.4, add("ay", "line", pts=[P(0, -5), P(0, 23)], color="dim", width=4)), (.8, add("j", "line", pts=[P(4, -2), P(4, 23)], color="dim", width=4, dash=True)), (.85, add("t4", "text", text="4", x=P(4)[0] + 24, y=OY + 60, size=54, color="yellow")), (.3, pip("think")), head=("The example", "Make the two pieces meet"))
V.line("Try c equals zero. The left piece ends at sixteen, the right one starts at twenty. That's a jump. So which c brings them together?",
       r"$c=0$: left 16, right 20. *A jump*",
       (.08, g0[0]), (.12, g0[1]), (.2, dot("d1", P(4, 16), 2, False)), (.4, dot("d2", P(4, 20), 3)), (.3, add("v1", "text", text="16", x=P(4)[0] + 32, y=P(4, 15)[1], size=56, color=2)), (.5, add("v2", "text", text="20", x=P(4)[0] - 24, y=P(4, 20)[1] + 10, size=56, align="right", color=3)), (.62, pip("worried")))
V.line("Put four into both pieces. Left: sixteen minus c squared. Right: four c plus twenty. The value at four also comes from the second piece, because of the equals sign.",
       r"$x\geq4$: the value $g(4)$ belongs to the *second piece*",
       (.1, add("s", "steps", lines=[r"16-c^2&=4c+20", r"0&=c^2+4c+4", r"0&=(c+2)^2", r"c&=-2"], n=0, x=1100, y=520, size=58, lh=.42)), (.15, add("e1", "tex", tex=r"16-c^2", x=1100, y=520, size=58, color=2)), (.42, add("e2", "tex", tex=r"4c+20", x=1420, y=520, size=58, color=3)), (.8, hl("e2", dur=1.6)))
V.line("They have to be equal. Bring everything to one side: c squared plus four c plus four is zero. That's c plus two, squared. So c is minus two.",
       r"$(c+2)^2=0$, so *$c=-2$*", (.05, rm("e1", "e2")), (.05, set_("s", n=1)), (.3, set_("s", n=2)), (.65, set_("s", n=3)), (.85, set_("s", n=4)), (.9, hl("s", line=3, dur=1.8)))
V.line("Check it. Left: sixteen minus four is twelve. Right: minus eight plus twenty is twelve. The pieces meet.",
       r"Left $16-4=12$, right $-8+20=12$: *they meet*",
       (.03, rm("gl", "gr", "v1", "v2", "d1", "d2")), (.1, g2[0]), (.4, g2[1]), (.7, dot("bb", P(4, 12), "yellow", True, 18)), (.72, add("v3", "text", text="12", x=P(4)[0] + 26, y=P(4, 12)[1] - 30, size=56, color="yellow")), (.85, pip("cheer")), gap=1)

V.line("Don't forget the bolt. Here left and right both head for two, so Pip says continuous. But the value at one is five. The bolt is in the wrong place.",
       r"$2=2$, but $f(1)=5$: *not continuous*",
       (0, clear()), (.05, add("f", "tex", tex=r"f(x)=\frac{x^2-1}{x-1}\ \ (x\ne1),\qquad f(1)=5", x=960, y=340, size=80, align="center", color=0)), (.2, add("a1", "text", text="left: 2", x=480, y=600, size=84, align="center", color=2)), (.28, add("a2", "text", text="right: 2", x=960, y=600, size=84, align="center", color=3)), (.45, pip("cheer")), (.66, add("a3", "text", text="value: 5", x=1420, y=600, size=84, align="center", color=4)), (.72, hl("a3", dur=2)), (.78, pip("worried")), head=("Watch out", "Check the value too", 4))
V.line("So write down three numbers: from the left, from the right, and the value. All the same? Then it's continuous. If there's a c, set them equal and solve.",
       r"*Left $=$ right $=$ value*",
       (0, clear()), (.12, add("b1", "text", text="1.  limit from the left", x=330, y=370, size=74, color=2)), (.25, add("b2", "text", text="2.  limit from the right", x=330, y=500, size=74, color=3)), (.38, add("b3", "text", text="3.  value at the point", x=330, y=630, size=74, color="yellow")), (.55, add("b4", "text", text="all equal: continuous", x=330, y=780, size=74)), (.9, pip("cheer")), head=("Remember", "Three numbers", 3))
V.notes(understand="Continuous means that the curve has no break: from the left and from the right it heads for the same height, and the point itself sits exactly there.",
        remember=["Continuous at a: left limit = right limit = f(a).", "Removable: only one point is missing or wrong. Jump: left ≠ right. Infinite: it goes to ±∞.", "Find a letter c: put the break point into both pieces, set them equal, solve."],
        trap="Comparing only left and right. If the value f(a) is missing or different, the function is not continuous there.",
        check=("Find c so that f(x) = cx + 1 for x < 3 and f(x) = x² − c for x ≥ 3 is continuous.", "Put 3 into both: 3c + 1 = 9 − c. So 4c = 8 and **c = 2**. Check: 2·3 + 1 = 7 and 9 − 2 = 7. The value f(3) = 7 comes from the second piece."))
assert sp.solve(sp.Eq(3*c + 1, 9 - c), c) == [2]
V.save()
