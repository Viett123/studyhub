from math import sqrt, sin, pi
import sympy as sp
from dsl import *
V = Video("calc-A4", topic="A4", title="Curve sketching with two sign tables", next="Next: L'Hôpital's rule", poster=9)
x = sp.symbols("x"); F = x/(x - 1)**2; F1 = sp.diff(F, x); F2 = sp.diff(F, x, 2)
assert sp.simplify(F1 + (x + 1)/(x - 1)**3) == 0 and sp.simplify(F2 - 2*(x + 2)/(x - 1)**4) == 0
sg = lambda e, v: 1 if e.subs(x, v) > 0 else -1
assert [sg(F1, v) for v in (-2, 0, 2)] == [-1, 1, -1] and [sg(F2, v) for v in (-3, 0, 2)] == [-1, 1, 1]
assert F.subs(x, -1) == -sp.Rational(1, 4) and F.subs(x, -2) == -sp.Rational(2, 9) and F.subs(x, 0) == 0 and F1.subs(x, -1) == 0 and F2.subs(x, -2) == 0
assert sp.limit(F, x, 1, "+") == sp.limit(F, x, 1, "-") == sp.oo and sp.limit(F, x, sp.oo) == sp.limit(F, x, -sp.oo) == 0
g = x**3 - 3*x**2; assert sp.factor(sp.diff(g, x)) == 3*x*(x - 2) and sp.expand(sp.diff(g, x, 2)) == 6*x - 6 and (g.subs(x, 0), g.subs(x, 2), g.subs(x, 1)) == (0, -4, -2)
assert sp.diff(x**4, x, 2).subs(x, 0) == 0
f = lambda t: t/(t - 1)**2
OX, OY, U, Q = 880, 610, 150, 300                     # x from -5 to 5.3, one unit up = 300 px, so the small dip is visible
P = lambda a, b=0: [round(OX + U*a, 1), round(OY - Q*b, 1)]
TOP = 1.2                                              # the curve leaves the stage at this height: y = 610 - 360 = 250
xl = (2*TOP + 1 - sqrt(4*TOP + 1))/(2*TOP); xr = (2*TOP + 1 + sqrt(4*TOP + 1))/(2*TOP)
assert abs(f(xl) - TOP) < 1e-9 and abs(f(xr) - TOP) < 1e-9 and P(0, TOP)[1] >= 245
piece = lambda a, b, n=48: curve(f, a, b, OX, OY, U, Q, n)
dot = lambda id, a, b, c="yellow": add(id, "shape", x=P(a, b)[0], y=P(a, b)[1], r=14, fill=1, color=c, over=True)
H = lambda s: [round(300 + 1200*s, 1), round(790 - 330*sin(pi*s), 1)]          # a hill
car = lambda s: dict(x=H(s)[0], y=H(s)[1] - 58)
cell = lambda id, r, c, v: set_(id, cell=[r, c], val=v)
CW = [130, 270, 200, 270, 170, 270]

V.line("Somebody hides a curve and only gives you the formula. Can you draw it by hand? You only need plus and minus signs.",
       r"Draw it by hand: *only signs*, plus and minus",
       (0, add("f", "tex", tex=r"f(x)=\frac{x}{(x-1)^2}", x=960, y=520, size=150, align="center", color=0)), (.05, pip("wave")), (.35, pip("think")), (.78, add("pm", "text", text="−   +   −", x=960, y=800, size=110, align="center", color="yellow")), (.85, hl("pm", dur=1.5)),
       head=("The question", "A hidden curve"))

V.line("Think of a car. Uphill, the slope is plus. At the top it's zero. Downhill, it's minus. So the sign of f prime says up or down.",
       r"$f'>0$: up. $f'<0$: *down*.",
       (0, clear()), (.02, add("h", "line", pts=[H(i/40) for i in range(41)], color=0, width=9, over=True)), (.04, add("car", "icon", name="car", size=100, color=2, over=True, **car(.06))), (.15, move("car", **car(.28))), (.25, add("u", "text", text="$f'>0$", x=470, y=430, size=80, align="right", color=3)), (.38, move("car", **car(.5))), (.45, add("z", "text", text="$f'=0$", x=900, y=330, size=80, align="center", color="yellow")), (.6, move("car", **car(.75))), (.66, add("d", "text", text="$f'<0$", x=1360, y=430, size=80, color=4)), (.7, pip("point")),
       head=("The idea", "A car on a hill"))
V.line("The second derivative says which way the road bends. Plus means a bowl. Minus means a hilltop. The spot where bowl and hilltop change is an inflection point.",
       r"$f''>0$: bowl. $f''<0$: hilltop. Change: *inflection point*",
       (0, clear()), (.22, add("b", "line", pts=[[300 + 9*i, 660 - 280*((i - 20)/20)**2] for i in range(41)], color=3, width=10, over=True)), (.28, add("bt", "text", text="$f''>0$", x=480, y=780, size=80, align="center", color=3)), (.42, add("t", "line", pts=[[1080 + 9*i, 380 + 280*((i - 20)/20)**2] for i in range(41)], color=4, width=10, over=True)), (.47, add("tt", "text", text="$f''<0$", x=1260, y=780, size=80, align="center", color=4)), (.8, pip("nod")), gap=.9)

V.line("Now our curve. What's forbidden? x equals one. There the bottom gets tiny but stays positive, so the curve shoots up on both sides. And far away, it goes to zero.",
       r"Vertical line $x=1$, and far away $y\to0$",
       (0, clear()), (.05, add("f", "tex", tex=r"f(x)=\frac{x}{(x-1)^2}", x=200, y=400, size=100, color=0)), (.25, add("a1", "text", text="$x=1$ is forbidden: $f\\to\\infty$ on both sides", x=200, y=620, size=68)), (.72, add("a2", "text", text="$x\\to\\pm\\infty$: $f\\to0$", x=200, y=760, size=68)), (.8, pip("write")),
       head=("The example", "Two sign tables, then draw"))
V.line("First table: f prime. The quotient rule gives this. The top is zero at minus one, the bottom at one. They cut the line into three parts.",
       r"$f'=0$ at $x=-1$, no $f'$ at $x=1$",
       (0, clear()), (.15, add("d1", "tex", tex=r"f'(x)=-\frac{x+1}{(x-1)^3}", x=200, y=310, size=64, color=0)), (.45, add("T", "table", rows=[["$x$", "$x<-1$", "$-1$", "$-1<x<1$", "$1$", "$x>1$"], ["$f'$", "", "$0$", "", "gap", ""], ["$f$", "", "", "", "", ""]], x=200, y=380, size=46, rowh=68, colw=CW)), (.55, hl("T", col=2, dur=1.5)), (.68, hl("T", col=4, dur=1.5)), (.85, pip("point")))
V.line("Test one number in each part. Minus two gives minus. Zero gives plus. Two gives minus. So the curve goes down, up, down.",
       r"Test $-2$, $0$ and $2$: *$-,\ +,\ -$*",
       (.25, cell("T", 1, 1, "$-$")), (.42, cell("T", 1, 3, "$+$")), (.56, cell("T", 1, 5, "$-$")), (.76, cell("T", 2, 1, r"$\searrow$")), (.83, cell("T", 2, 3, r"$\nearrow$")), (.9, cell("T", 2, 5, r"$\searrow$")), (.6, pip("nod")))
V.line("At minus one it turns from down to up. So that's a lowest point, a local minimum. Its height is minus one quarter.",
       r"$-$ to $+$: *local minimum* at $\left(-1,-\frac14\right)$", (.1, hl("T", col=2, dur=2)), (.45, cell("T", 2, 2, "min")), (.8, pip("write")), gap=.8)
V.line("Second table: f double prime. The bottom is never negative, so only x plus two decides. Left of minus two it's a hilltop, then a bowl. Inflection point at minus two.",
       r"Bend changes at $x=-2$: *inflection* $\left(-2,-\frac29\right)$",
       (.05, add("d2", "tex", tex=r"f''(x)=\frac{2(x+2)}{(x-1)^4}", x=1130, y=310, size=64, color=0)), (.12, add("S", "table", rows=[["$x$", "$x<-2$", "$-2$", "$-2<x<1$", "$1$", "$x>1$"], ["$f''$", "", "$0$", "", "gap", ""], ["$f$", "", "", "", "", ""]], x=200, y=640, size=46, rowh=68, colw=CW)), (.4, hl("d2", dur=1.5)),
       (.55, cell("S", 1, 1, "$-$")), (.6, cell("S", 2, 1, r"$\cap$")), (.7, cell("S", 1, 3, "$+$")), (.72, cell("S", 2, 3, r"$\cup$")), (.74, cell("S", 1, 5, "$+$")), (.76, cell("S", 2, 5, r"$\cup$")), (.86, cell("S", 2, 2, "infl.")), (.9, pip("nod")), gap=1)

V.line("The tables draw the curve. From the left: down as a hilltop, to minus two. Then a bowl: down to the lowest point, up through zero, and along the dashed line.",
       r"*Down, turn, up*, along the line $x=1$",
       (0, clear()), (.01, add("ax", "line", pts=[P(-5), P(5.2)], color="dim", width=5)), (.02, add("ay", "line", pts=[P(0, -.12), P(0, TOP)], color="dim", width=4)), (.05, add("va", "line", pts=[P(1, -.75), P(1, TOP)], color="yellow", width=4, dash=True)), (.07, add("vl", "text", text="$x=1$", x=P(1)[0] + 24, y=825, size=50, color="yellow")),
       (.1, dot("i", -2, f(-2), 1)), (.12, add("il", "tex", tex=r"\left(-2,-\tfrac29\right)", x=370, y=775, size=50, color=1)), (.14, dot("m", -1, f(-1), 3)), (.16, add("ml", "tex", tex=r"\left(-1,-\tfrac14\right)", x=665, y=775, size=50, color=3)),
       (.24, add("s1", "tex", tex=r"\searrow\ \cap", x=P(-3.6)[0], y=500, size=64, align="center", color="dim")), (.24, add("c1", "line", pts=piece(-4.95, -2), color=0, width=9, over=True)), (.45, add("c2", "line", pts=piece(-2, -1), color=0, width=9, over=True)), (.45, add("s2", "tex", tex=r"\searrow\ \cup", x=645, y=500, size=64, align="center", color="dim")), (.66, add("c3", "line", pts=piece(-1, xl, 90), color=0, width=9, over=True)), (.66, add("s3", "tex", tex=r"\nearrow\ \cup", x=785, y=390, size=64, align="center", color="dim")), (.8, pip("wow")),
       head=("The method", "The tables draw the curve"))
V.line("Right of one: down and a bowl. It comes from the top and gets closer and closer to zero. Two tables, one whole curve.",
       r"Right side: *down*, and always a bowl", (.1, add("s4", "tex", tex=r"\searrow\ \cup", x=1500, y=390, size=64, align="center", color="dim")), (.2, add("c4", "line", pts=piece(xr, 5.2, 90), color=0, width=9, over=True)), (.8, pip("cheer")), gap=1)

V.line("One trap. f double prime is zero: is that already an inflection point? No. x to the fourth has that at zero, but it's a bowl on both sides. The sign has to change.",
       r"$f''(c)=0$ is *not enough*: the sign must change",
       (0, clear()), (.12, add("q", "tex", tex=r"f''(c)=0\ \Rightarrow\ \text{inflection}", x=880, y=350, size=76, align="center")), (.32, cross("q")), (.34, pip("worried")), (.42, add("ax", "line", pts=[[300, 790], [1060, 790]], color="dim", width=5)), (.44, add("c", "line", pts=[[680 + 300*(i - 24)/24*1.1, 790 - 250*((i - 24)/24)**4] for i in range(49)], color=0, width=9, over=True)), (.5, add("l", "tex", tex=r"y=x^4", x=680, y=600, size=76, align="center", color=0)), (.6, add("k", "steps", lines=[r"f''(x)&=12x^2", r"f''(0)&=0", r"\text{sign}&:\ +\ \ 0\ \ +"], x=1130, y=530, size=72, lh=.4)), (.66, set_("k", n=2)), (.8, set_("k", n=3)), (.86, hl("k", line=2, dur=2)),
       head=("Watch out", "Zero is not enough", 4))
V.line("So: first the forbidden spots. Then the signs of f prime: up or down. Then the signs of f double prime: bowl or hilltop. Then draw.",
       r"$f'$: *up or down*. $f''$: *how it bends*.",
       (0, clear()), (.05, add("a", "text", text="1.  forbidden $x$, and far away", x=330, y=370, size=74)), (.25, add("b", "text", text="2.  sign of $f'$: up or down", x=330, y=500, size=74)), (.5, add("c", "text", text="3.  sign of $f''$: bowl or hilltop", x=330, y=630, size=74)), (.8, add("d", "text", text="4.  points, then draw", x=330, y=760, size=74, color=3)), (.88, pip("cheer")), head=("Remember", "Two tables, one curve", 3))
V.notes(understand="The sign of f′ tells you if the curve goes up or down. The sign of f″ tells you if it bends like a bowl or like a hilltop. Together they fix the shape.",
        remember=["f′ from + to −: local max. From − to +: local min.", "f″ > 0: concave up (bowl). f″ < 0: concave down (hilltop). A change of bend is an inflection point.", "Second derivative test at f′(c) = 0: f″(c) < 0 max, f″(c) > 0 min, f″(c) = 0 says nothing."],
        trap="f″(c) = 0 is not yet an inflection point. For x⁴ it is 0 at 0, but the curve is a bowl on both sides.",
        check=("Find the local extrema and the inflection point of f(x) = x³ − 3x².", "f′ = 3x(x − 2): signs +, −, +, so a **local max at (0, 0)** and a **local min at (2, −4)**. f″ = 6x − 6 changes from − to + at x = 1: **inflection point (1, −2)**."))
V.save()
