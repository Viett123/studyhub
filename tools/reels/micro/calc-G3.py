import math
import sympy as sp
from dsl import *
V = Video("calc-G3", topic="G3", title="Average value and arc length", next="Next: which technique?", poster=4)
x = sp.symbols("x", positive=True)
assert sp.integrate(x**2, (x, 0, 3)) == 9 and 9/3 == 3 and (0+9)/2 == 4.5 and 4.5*3 == 13.5 and math.isclose(math.sqrt(3)**2, 3)
f = sp.Rational(2, 3)*x**sp.Rational(3, 2)
assert sp.simplify(sp.diff(f, x)-sp.sqrt(x)) == 0 and sp.simplify(sp.integrate(sp.sqrt(1+x), (x, 0, 3))-sp.Rational(14, 3)) == 0
assert sp.simplify(sp.diff(sp.Rational(2, 3)*(1+x)**sp.Rational(3, 2), x)-sp.sqrt(1+x)) == 0 and 4**1.5 == 8 and 2/3*7 - 14/3 < 1e-12
assert f"{14/3:.2f} {math.hypot(3, float(f.subs(x, 3))):.2f}" == "4.67 4.58"
assert sp.integrate(3*x**2, (x, 0, 2))/2 == 4 and (0+12)/2 == 6 and f"{2/math.sqrt(3):.3f}" == "1.155"
X, Y, U, W = 210, 800, 230, 54                       # x^2 on [0, 3]
sq = lambda s: s*s
zero = lambda s: 0
box = lambda h: [[X, Y], [X+3*U, Y], [X+3*U, Y-W*h], [X, Y-W*h]]
flat = lambda p: [c for r in p for c in r]
A, B, K = 250, 800, 145                              # the walk: same unit on both axes, so lengths are true
h = lambda s: 2/3*s**1.5
at = lambda s: [round(A+K*s), round(B-K*h(s))]

V.line("Pip has a box of sand, three units long. On the left it's empty. On the right the sand is nine high. The top follows x squared.",
       r"The sand is *$x^2$* high, from $x=0$ to $x=3$",
       (0, add("bx", "line", pts=[[X, 290], [X, Y], [X+3*U, Y], [X+3*U, 290]], color="dim", width=7)), (.03, pip("wave")), (.12, add("s", "poly", pts=area(sq, zero, 0, 3, X, Y, U, W, n=40), color=2, fill=.5)), (.28, add("n0", "text", text="0", x=X, y=858, size=48, align="center", color="dim")), (.32, add("n3", "text", text="3", x=X+3*U, y=858, size=48, align="center", color="dim")),
       (.6, add("h9", "text", text="9", x=X+3*U+24, y=Y-9*W+18, size=60, color="yellow")), (.85, add("l", "tex", tex="x^2", x=560, y=430, size=84, color=2)),
       head=("The question", "How high is the flat sand?"))
V.line("He shakes the box until the sand is flat. How high is it? Pip says: between zero and nine, so four and a half.",
       r"Pip: $\dfrac{0+9}{2}=4.5$",
       *[(q, move(i, x=d, y=0)) for q, d in ((.05, 9), (.12, -9), (.19, 0)) for i in ("bx", "s")], (.5, add("g", "poly", pts=box(4.5), color="yellow", fill=.12, over=True)), (.6, add("w", "tex", tex=r"\frac{0+9}{2}=4.5", x=1080, y=430, size=92)), (.65, pip("think")))
V.line("But that block needs four and a half times three: thirteen and a half. There isn't that much sand. Most of it is low.",
       r"$4.5\cdot3=13.5$: *more sand than he has*",
       (.15, hl("g", dur=1.8)), (.25, add("w2", "tex", tex=r"4.5\cdot 3=13.5", x=1080, y=620, size=92)), (.6, cross("w")), (.62, pip("worried")), gap=.8)

V.line("Shaking doesn't change the amount of sand. So the flat block has the same area as the area under the curve.",
       r"*Same area*, but with a flat top",
       (0, rm("w", "w2", "g")), (.05, hl("s", dur=1.6)), (.4, add("b", "poly", pts=box(3), color=3, fill=.35, over=True)), (.72, add("e", "text", text="same area", x=1080, y=560, size=84, color=3)), (.8, pip("nod")),
       head=("The idea", "Same area, flat top"))
V.line("The area is the integral. Divide it by the length, and you get the height. That's the average value.",
       r"*Average value* = area ÷ length",
       (0, rm("e")), (.12, add("r", "tex", tex=r"f_{\text{avg}}=\frac{1}{b-a}\int_a^b f(x)\,dx", x=990, y=560, size=76)), (.4, hl("b", dur=2)), (.8, hl("r", dur=2)),
       head=("The rule", "Area divided by length"))
V.line("Here: the integral of x squared from zero to three. That's x cubed over three: twenty-seven thirds, so nine. Nine divided by three: the flat sand is three high.",
       r"$\frac13\int_0^3x^2\,dx=\frac13\cdot 9=$ *3*",
       (0, rm("r")), (.05, add("c", "steps", lines=[r"\int_0^3\!x^2\,dx&=\Big[\frac{x^3}{3}\Big]_0^3=9", r"f_{\text{avg}}&=\frac{9}{3}=3"], x=1010, y=430, size=80, lh=.6)), (.65, set_("c", n=2)), (.78, hl("c", line=1, dur=2)), (.85, add("h3", "text", text="3", x=X+3*U+24, y=Y-3*W+18, size=60, color=3)), (.88, pip("cheer")), gap=.9)
V.line("And look: at root three, the sand was already three high. A continuous function always reaches its average. That's the Mean Value Theorem for integrals.",
       r"$f(c)=f_{\text{avg}}$ at $c=$ *$\sqrt3$*",
       (.2, add("d", "shape", x=X+U*math.sqrt(3), y=Y-3*W, r=15, fill=1, color="yellow", over=True)), (.34, add("dl", "tex", tex=r"c=\sqrt3", x=370, y=Y-3*W-30, size=66, color="yellow")), (.5, pip("point", look=[X+U*1.7, Y-3*W])))

V.line("Now a new question. An ant walks along a curve. How long is its path? Take a tiny piece. It's almost straight.",
       r"*Arc length*: how long is the curve?",
       (0, clear()), (.02, add("ax", "line", pts=[[A, 280], [A, B], [A+K*3+90, B]], color="dim", width=5)), (.08, add("cv", "line", pts=curve(h, 0, 3, A, B, K), color=0, width=9, over=True)), (.15, add("ant", "icon", name="bug", x=at(0)[0], y=at(0)[1]-40, size=80, color=2, over=True)), (.28, move("ant", x=at(1)[0]-25, y=at(1)[1]-40)), (.4, move("ant", x=at(2)[0]-35, y=at(2)[1]-35)), (.52, move("ant", x=at(3)[0]-45, y=at(3)[1]-20)), (.45, pip("think")), (.62, add("tp", "line", pts=curve(h, .86, 1.14, A, B, K), color="yellow", width=16, over=True)),
       (.7, add("tr", "poly", pts=[[1010, 780], [1390, 780], [1390, 400]], color="yellow", fill=.15)), (.85, hl("tr", dur=1.6)),
       head=("The method", "How long is a curve?"))
V.line("It goes d x to the right and d y up. Pythagoras gives its length. And d y is the slope times d x.",
       r"Pythagoras: $\sqrt{dx^2+dy^2}$, with *$dy=f'(x)\,dx$*",
       (.1, add("dx", "tex", tex="dx", x=1200, y=850, size=72, align="center")), (.25, add("dy", "tex", tex="dy", x=1420, y=610, size=72)), (.45, add("ds", "tex", tex=r"\sqrt{dx^2+dy^2}", x=800, y=490, size=66, color="yellow")), (.8, hl("dy", dur=1.6)), (.85, pip("nod")))
V.line("Take d x out of the root, and add up all the pieces. There's your formula: one plus the slope squared, under a root.",
       r"$L=\int_a^b\sqrt{1+f'(x)^2}\,dx$",
       (0, clear()), (.15, add("L", "tex", tex=r"L=\int_a^b\sqrt{1+\cssId{k}{f'(x)^2}}\;dx", x=960, y=580, size=140, align="center")), (.7, hl("L", part="k", dur=2)), gap=.8)

V.line("The ant's curve is two thirds x to the three halves. Its slope is root x. Square it, and you get x. So one plus x is under the root.",
       r"$f'(x)=\sqrt x$, squared: *$x$*",
       (0, clear()), (.05, add("f", "tex", tex=r"f(x)=\tfrac23x^{3/2}", x=150, y=320, size=76, color=0)), (.38, add("fp", "tex", tex=r"f'(x)=\sqrt x", x=920, y=320, size=76, color=2)), (.75, add("s", "steps", lines=[r"L&=\int_0^3\sqrt{1+x}\;dx", r"&=\Big[\tfrac23(1+x)^{3/2}\Big]_0^3", r"&=\tfrac23(8-1)=\tfrac{14}{3}"], x=150, y=475, size=74, lh=.45)), (.8, pip("write")),
       head=("The example", "The ant's path"))
V.line("Go backwards: two thirds, times one plus x to the three halves. At three: four to the three halves is eight. At zero: one. Two thirds times seven: fourteen thirds.",
       r"$\frac23\,(8-1)=$ *$\frac{14}{3}$* $\approx4.67$",
       (.05, set_("s", n=2)), (.4, add("n", "text", text=r"$4^{3/2}=(\sqrt4)^3=8$", x=1110, y=620, size=62, color="cyan")), (.75, set_("s", n=3)), (.85, hl("s", line=2, dur=2)), (.88, pip("cheer")), gap=1)
V.line("So: average value is area divided by length. And for a curve's length, square the slope, add one, take the root, integrate.",
       r"Average: *area ÷ length*. Curve: *slope squared, plus 1, root*",
       (0, clear()), (.05, add("a", "tex", tex=r"f_{\text{avg}}=\frac{1}{b-a}\int_a^b f(x)\,dx", x=960, y=420, size=100, align="center", color=3)), (.45, add("b", "tex", tex=r"L=\int_a^b\sqrt{1+f'(x)^2}\,dx", x=960, y=710, size=100, align="center", color=0)), (.9, pip("cheer")),
       head=("Remember", "Two formulas, two pictures", 3))
V.notes(understand="The average value is the height of the flat rectangle with the same area. The arc length adds up tiny straight pieces, each measured with Pythagoras.",
        remember=["f_avg = 1/(b − a) · ∫ₐᵇ f(x) dx. A continuous f takes this value at some c in [a, b].", "L = ∫ₐᵇ √(1 + f′(x)²) dx. Find f′, square it, simplify, then integrate.", "No simple antiderivative? Use Simpson's rule."],
        trap="Taking (f(a) + f(b))/2 as the average. That only looks at the two ends. For the length: f′ goes under the root, not f.",
        check=("Find the average value of f(x) = 3x² on [0, 2], and the c where f takes it.", "∫₀² 3x² dx = 8, divided by 2 gives **4**. 3c² = 4, so c = 2/√3 ≈ 1.155, which is inside. (0 + 12)/2 = 6 would be wrong."))
V.save()
