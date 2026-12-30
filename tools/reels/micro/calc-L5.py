from math import sin, pi
import sympy as sp
from dsl import *
V = Video("calc-L5", topic="L5", title="The Intermediate Value Theorem", next="Next: the derivative", poster=8)
f = lambda x: x**3 - x + 1
assert (f(-2), f(-1), f(-1.5)) == (-5, 1, -.875) and [f"{float(r):.4f}" for r in sp.real_roots(sp.Symbol("x")**3 - sp.Symbol("x") + 1)] == ["-1.3247"]
c = -1.3247; assert abs(c - (c**3 + 1)) < 1e-3
h = lambda t: -200 + 62.5*t + 180*sin(pi*t/2)
assert round(h(0)) == -200 and round(h(8)) == 300 and sum(h(i/50)*h((i + 1)/50) < 0 for i in range(400)) == 3
CROSS = [i/400 for i in range(3200) if h(i/400)*h((i + 1)/400) < 0]; assert len(CROSS) == 3
HX, HY, HU, HV = 330, 570, 135, .8
H = lambda t, m=None: [round(HX + HU*t), round(HY - HV*(h(t) if m is None else m))]
man = lambda t: dict(x=H(t)[0], y=H(t)[1] - 62)
def path(): return add("w", "line", pts=[[HX + HU*i/12, round(HY - HV*h(i/12), 1)] for i in range(97)], color=0, width=10, over=True)
def dot(id, p, col, full=True, r=15): return add(id, "shape", x=p[0], y=p[1], r=r, fill=1 if full else 0, color=col, over=True)

V.line("You start a walk two hundred metres below sea level. In the evening you stand on a hill, three hundred metres above it. Were you ever exactly at sea level?",
       r"From $-200$ m to $+300$ m. *Ever at 0?*",
       (0, add("sea", "line", pts=[[HX - 60, HY], [HX + 8.4*HU, HY]], color="cyan", width=5)), (.04, add("sl", "text", text="sea level", x=HX + 8*HU, y=HY + 62, size=50, align="center", color="cyan")), (.03, pip("wave")), (.12, dot("s0", H(0), 2)), (.14, add("t0", "text", text="$-200$", x=H(0)[0], y=H(0)[1] + 72, size=58, align="center", color=2)), (.15, add("m", "icon", name="person-standing", size=90, color="yellow", over=True, **man(0))), (.45, rm("m")), (.48, dot("s1", H(8), 3)), (.5, add("m2", "icon", name="person-standing", size=90, color="yellow", over=True, **man(8))), (.55, add("t1", "text", text="$+300$", x=H(8)[0] + 40, y=H(8)[1] + 20, size=58, color=3)), (.85, pip("think")), head=("The question", "Were you ever at sea level?"))
V.line("Yes, you must have been. You walk, you don't jump, so your path has no gap. It has to cross that line. We don't know where, or how often. But at least once.",
       r"No gap in the path: *it must cross*",
       (.2, path()), *[(.6 + .06*i, dot(f"c{i}", [round(HX + HU*t), HY], "yellow")) for i, t in enumerate(CROSS)], (.85, pip("nod")), head=("The idea", "Below, above, so across"), gap=.8)

V.line("That's the Intermediate Value Theorem. If a function is continuous between [a] and b, it takes every height between f of [a] and f of b.",
       r"*Continuous* on $[a,b]$: every height between $f(a)$ and $f(b)$",
       (0, rm("m2", "sl", "sea", "c0", "c1", "c2")), (.03, set_("t0", text="$f(a)$")), (.03, set_("t1", text="$f(b)$")), (.3, hl("w", dur=1.6)), (.55, add("lv", "shape", kind="rect", x=HX + 4*HU, y=H(0, -120)[1], w=8*HU, h=4, fill=1, color="yellow", over=True)), (.68, move("lv", y=H(0, 60)[1], dur=1)), (.84, move("lv", y=H(0, 220)[1], dur=1)), (.6, pip("point")), head=("The rule", "It takes every height in between"))
V.line("Most of the time we want the height zero. Minus on one side, plus on the other. Then there's a root in between.",
       r"Minus here, plus there: *a root in between*",
       (.15, move("lv", y=HY, dur=1)), (.3, add("z", "text", text="$0$", x=HX - 30, y=HY + 18, size=58, align="right", color="yellow")), (.4, hl("t0", dur=1.4, color=2)), (.55, hl("t1", dur=1.4, color=3)), (.9, pip("nod")), gap=.9)

V.line("The example. Is there a number that is exactly one more than its cube? So x equals x cubed plus one.",
       r"A number that is *one more than its cube*",
       (0, clear()), (.05, add("e", "tex", tex=r"\cssId{l}{x}=\cssId{r}{x^3+1}", x=960, y=560, size=160, align="center")), (.35, hl("e", part="r", dur=1.4)), (.3, pip("think")), (.65, hl("e", part="l", dur=1.4)), head=("The example", "A proof in four lines"))
V.line("That's hard to solve. But we only have to prove that such an x exists.",
       r"*Prove* that a solution exists", (.5, hl("e", dur=1.8)), (.6, pip("nod")))
GX, GY, GU, GQ = 1940, 420, 420, 60
G = lambda a, b=0: [round(GX + GU*a), round(GY - GQ*b)]
T = lambda id, t, y, **k: add(id, "text", text=t, x=120, y=y, size=58, **k)
V.line("Line one: bring everything to one side, and call it f. Line two: say why it's continuous. It's a polynomial, so it has no gaps. Never leave this line out.",
       r"$f$ is a polynomial, so $f$ is *continuous*",
       (0, clear()), (.05, T("p1", r"$f(x)=x^3-x+1$,  want $f(x)=0$", 340)), (.45, T("p2", r"$f$ is a polynomial: continuous", 460)), (.5, hl("p2", dur=2)), (.75, pip("write")))
V.line("Line three: try numbers until the sign changes. At minus one you get one: plus. At minus two you get minus eight, plus two, plus one. That's minus five: minus.",
       r"$f(-1)=$ *1*,  $f(-2)=$ *$-5$*",
       (.02, add("ax", "line", pts=[G(-2.12), G(-.8)], color="dim", width=5)), (.35, T("p4", r"$f(-1)=-1+1+1=1>0$", 700, color=3)), (.4, dot("b", G(-1, 1), 3)), (.42, add("lb", "text", text="$-1$", x=G(-1)[0], y=GY + 64, size=52, align="center")), (.7, T("p3", r"$f(-2)=-8+2+1=-5<0$", 580, color=2)), (.75, dot("a", G(-2, -5), 2)), (.77, add("la", "text", text="$-2$", x=G(-2)[0], y=GY - 26, size=52, align="center")), (.9, pip("nod")))
V.line("Line four: so by the theorem, there's a c between minus two and minus one where f is zero. Done. That's a proof.",
       r"By the IVT: *$f(c)=0$* for some $c$ in $(-2,-1)$",
       (.1, add("cu", "line", pts=curve(f, -2, -1, GX, GY, GU, GQ), color=0, width=9, over=True)), (.3, T("p5", r"IVT: $f(c)=0$ for a $c$ in $(-2,-1)$", 820, color="yellow")), (.6, dot("r", G(c), "yellow", True, 17)), (.65, add("lc", "text", text="$c$", x=G(c)[0] + 14, y=GY + 66, size=60, align="center", color="yellow")), (.85, pip("cheer")), gap=1)
V.line("Want it closer? Test the middle. At minus one point five you're still below zero. So the root is between minus one point five and minus one.",
       r"$f(-1.5)=-0.875<0$: *root in $(-1.5,-1)$*",
       (.35, dot("mm", G(-1.5, -.875), 2)), (.45, add("lm", "text", text="$-1.5$", x=G(-1.5)[0] - 10, y=GY - 26, size=52, align="center", color=2)), (.65, add("seg", "line", pts=[G(-1.5), G(-1)], color="yellow", width=12, over=True)), (.7, hl("seg", dur=1.6)), gap=.9)

A, B, W, K = 800, 570, 170, 85
V.line("Now a warning. One over x is minus one at minus one, and plus one at one. Minus, then plus. So there's a root? No. One over x is never zero.",
       r"$\frac1x$ goes from $-1$ to $1$ but is *never 0*",
       (0, clear()), (.05, add("ax", "line", pts=[[A - 3.4*W, B], [A + 3.4*W, B]], color="dim", width=5)), (.08, add("g", "tex", tex=r"\frac1x", x=1390, y=360, size=110, color=0)), (.1, add("c1", "line", pts=curve(lambda t: 1/t, -3.3, -.3, A, B, W, K, n=70), color=0, width=9, over=True)), (.12, add("c2", "line", pts=curve(lambda t: 1/t, .3, 3.3, A, B, W, K, n=70), color=0, width=9, over=True)), (.2, dot("d1", [A - W, B + K], 2)), (.35, dot("d2", [A + W, B - K], 3)), (.45, hl("c1", dur=1.3)), (.6, pip("think")), (.75, pip("worried")), (.88, hl("ax", dur=1.5)), head=("Watch out", "It must not jump", 4))
V.line("It jumps from far below to far above at zero, because there it isn't continuous. No continuity, no theorem.",
       r"Not continuous at 0: the theorem *doesn't work*",
       (.15, add("j", "line", pts=[[A, 260], [A, 860]], color=4, width=6, dash=True)), (.4, hl("j", dur=1.6)), (.8, pip("nod")), gap=.8)
V.line("So write four lines. Everything on one side. Continuous, and why. Two values with different signs. And then: by the theorem, there's a root in between.",
       r"*Continuous* + *sign change* $=$ a root",
       (0, clear()), (.12, add("a1", "text", text="1.  one side: $f(x)=0$", x=330, y=370, size=74)), (.3, add("a2", "text", text="2.  $f$ is continuous, because …", x=330, y=500, size=74, color="cyan")), (.48, add("a3", "text", text="3.  $f(a)<0$ and $f(b)>0$", x=330, y=630, size=74)), (.68, add("a4", "text", text="4.  IVT: a root in $(a,b)$", x=330, y=760, size=74, color=3)), (.9, pip("cheer")), head=("Remember", "Four lines", 3))
V.notes(understand="A continuous curve can't jump over a height. If it is below 0 at one end and above 0 at the other, it has to cross 0 somewhere in between.",
        remember=["Four lines: f(x) = 0, f is continuous because …, two values with different signs, so by the IVT there is a root in (a, b).", "It works for every height N between f(a) and f(b), not only for 0.", "Halve the interval and test the middle to get closer to the root."],
        trap="Using the theorem without continuity. 1/x changes its sign between −1 and 1, but it has no root, because it jumps at 0.",
        check=("Show that x³ + x − 5 = 0 has a solution between 1 and 2.", "f(x) = x³ + x − 5 is a polynomial, so it is continuous on [1, 2]. f(1) = −3 < 0 and f(2) = 5 > 0. By the IVT there is a c in **(1, 2)** with f(c) = 0."))
assert 1 + 1 - 5 == -3 and 8 + 2 - 5 == 5
V.save()
