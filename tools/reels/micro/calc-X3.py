import math
import sympy as sp
from dsl import *
V = Video("calc-X3", topic="X3", title="x in both limits", next="Next: a mock test", poster=5)
x, t = sp.symbols("x t", positive=True)
d = sp.diff(sp.Integral(sp.exp(t**2), (t, sp.sqrt(x), x**3)), x).doit()
assert sp.simplify(d-(3*x**2*sp.exp(x**6)-sp.exp(x)/(2*sp.sqrt(x)))) == 0
num = lambda a: float(sp.Integral(sp.exp(t**2), (t, sp.sqrt(a), a**3)).evalf(20))
assert abs((num(sp.Rational(11001, 10000))-num(sp.Rational(10999, 10000)))/.0002-float(d.subs(x, 1.1))) < 1e-3
assert sp.diff(sp.integrate(1, (t, x, 3*x)), x) == 2 and 3-1 == 2
c = sp.diff(sp.Integral(sp.sin(t**2), (t, 2*x, x**2)), x).doit(); assert sp.simplify(c-(2*x*sp.sin(x**4)-2*sp.sin(4*x**2))) == 0
X, Y, U, W = 200, 780, 215, 100                       # some positive curve f(t)
f = lambda s: 2+.5*s+.6*math.sin(s)
zero = lambda s: 0
reg = lambda a, b: area(f, zero, a, b, X, Y, U, W, n=16)
flat = lambda p: [q for r in p for q in r]
wall = lambda i, s, c: add(i, "line", pts=[[X+U*s, Y+14], [X+U*s, Y-W*f(s)-34]], color=c, width=9, over=True)
A0, B0, A1, B1 = 1.2, 3.9, 1.6, 4.5

V.line("Differentiate this. x stands in both limits. And there's no formula for an antiderivative of e to the t squared. So how can this work?",
       r"$x$ in *both* limits, and no antiderivative",
       (0, add("q", "tex", tex=r"y(x)=\int_{\cssId{v}{\sqrt x}}^{\cssId{u}{x^3}} \cssId{f}{e^{t^2}}\,dt", x=960, y=580, size=160, align="center")), (.06, pip("wave")), (.22, hl("q", part="u", dur=1.6)), (.28, hl("q", part="v", dur=1.6)), (.5, hl("q", part="f", dur=2)), (.85, pip("think")),
       head=("The question", "Two limits that move"))
V.line("An integral is an area between two walls. One wall stands at the lower limit, one at the upper limit. When x grows, both walls move.",
       r"The limits are *two walls*",
       (0, clear()), (.02, add("ax", "line", pts=[[X-60, Y], [X+U*5.5, Y]], color="dim", width=5)), (.04, add("c", "line", pts=curve(f, 0, 5.3, X, Y, U, W), color=0, width=8)), (.06, add("cl", "tex", tex="f(t)", x=X+U*5.3+24, y=Y-W*f(5.3)+20, size=66, color=0)), (.15, add("a", "poly", pts=reg(A0, B0), color=0, fill=.35, label="area", size=64)),
       (.34, wall("wv", A0, 2)), (.36, add("lv", "text", text="$v(x)$", x=X+U*A0, y=862, size=56, align="center", color=2)), (.55, wall("wu", B0, 3)), (.57, add("lu", "text", text="$u(x)$", x=X+U*B0, y=862, size=56, align="center", color=3)),
       (.8, set_("a", flat=flat(reg(A1, B1)))), (.8, move("wv", x=U*(A1-A0), y=0)), (.8, move("wu", x=U*(B1-B0), y=0)), (.8, move("lv", x=X+U*A1, y=862)), (.8, move("lu", x=X+U*B1, y=862)), (.88, pip("wow")),
       head=("The idea", "Two moving walls"))
V.line("At the right wall new area comes in. How fast? The height of the curve there, times the speed of the wall.",
       r"Right wall: *plus* height × speed",
       (.1, add("sr", "poly", pts=reg(B0, B1), color=3, fill=.65, over=True)), (.55, add("gr", "tex", tex=r"+f(u)\cdot u'", x=X+U*B1-60, y=300, size=72, align="right", color=3)), (.8, hl("gr", dur=1.6)), (.85, pip("nod")))
V.line("At the left wall area gets lost. Same idea: height times speed. But this part counts minus.",
       r"Left wall: *minus* height × speed",
       (.1, add("sl", "poly", pts=reg(A0, A1), color=4, fill=.65, over=True)), (.45, add("gl", "tex", tex=r"-f(v)\cdot v'", x=X+U*.2, y=385, size=72, color=4)), (.8, hl("gl", dur=1.6)), (.85, pip("point", look=[X+U*A1, 600])), gap=.8)

V.line("The lecturer writes it like this. Big G is an antiderivative of f. You don't need to know it. The integral is G of u minus G of v.",
       r"$\int_v^u f(t)\,dt=G(u)-G(v)$, with $G'=f$",
       (0, clear()), (.12, add("g", "tex", tex=r"\int_{v(x)}^{u(x)}\!f(t)\,dt=G(u)-G(v)", x=960, y=400, size=100, align="center")), (.75, hl("g", dur=2)),
       head=("The rule", "Upper part minus lower part"))
V.line("Differentiate with the chain rule. G becomes f, and then times the derivative of the limit. Once for the top, once for the bottom.",
       r"The *chain rule* on each part",
       (.1, add("r", "tex", tex=r"\frac{d}{dx}\!\int_{v}^{u}\!f\,dt=\cssId{a}{f(u)\,u'}-\cssId{b}{f(v)\,v'}", x=960, y=700, size=100, align="center", color="cyan")), (.72, hl("r", part="a", dur=1.8)), (.86, hl("r", part="b", dur=1.8)), (.9, pip("nod")), gap=.9)

V.line("Back to our task. The top limit is x cubed. Put it in for t, and the square of x cubed is x to the six. Then times its derivative, three x squared.",
       r"Top: $e^{(x^3)^2}\cdot(x^3)'=e^{x^6}\cdot$ *$3x^2$*",
       (0, clear()), (.02, add("q", "tex", tex=r"y=\int_{\cssId{v}{\sqrt x}}^{\cssId{u}{x^3}} e^{t^2}dt", x=150, y=390, size=100)), (.15, hl("q", part="u", dur=2)), (.3, add("t1", "text", text="top", x=830, y=370, size=60, color=3)), (.4, add("p1", "tex", tex=r"e^{(x^3)^2}=e^{x^6}", x=1020, y=370, size=84, color=3)), (.8, set_("p1", tex=r"e^{x^6}\cdot 3x^2")), (.85, pip("write")),
       head=("The example", "Put in, times derivative, twice"))
V.line("The lower limit is root x. Put it in: the square of root x is just x. Then times its derivative, one over two root x.",
       r"Bottom: $e^{(\sqrt x)^2}\cdot(\sqrt x)'=e^x\cdot$ *$\frac{1}{2\sqrt x}$*",
       (.1, hl("q", part="v", dur=2)), (.15, add("t2", "text", text="bottom", x=830, y=530, size=60, color=4)), (.35, add("p2", "tex", tex=r"e^{(\sqrt x)^2}=e^{x}", x=1110, y=530, size=84, color=4)), (.7, set_("p2", tex=r"e^{x}\cdot\frac{1}{2\sqrt x}")))
V.line("Top part minus bottom part, and that's the answer. No integration at all.",
       r"*Top − bottom*. Nothing to integrate",
       (.05, add("y", "tex", tex=r"y'=3x^2\,e^{x^6}-\frac{e^x}{2\sqrt x}", x=870, y=790, size=100, align="center")), (.5, hl("y", dur=2)), (.6, pip("cheer")), gap=1)

V.line("Most people only count the top limit. Test it on a rectangle, one high, from x to three x. Its area is two x. So the derivative must be two.",
       r"A rectangle from $x$ to $3x$, 1 high: area *$2x$*",
       (0, clear()), (.22, add("e", "tex", tex=r"\int_x^{3x}\!1\,dt=3x-x=2x", x=150, y=400, size=92)), (.36, add("re", "poly", pts=[[1240, 330], [1640, 330], [1640, 460], [1240, 460]], color=0, fill=.35, label="$2x$", size=64)), (.38, add("e1", "tex", tex="x", x=1240, y=520, size=60, align="center", color=2)), (.4, add("e3", "tex", tex="3x", x=1640, y=520, size=60, align="center", color=3)), (.42, add("eh", "tex", tex="1", x=1200, y=415, size=60, align="center")), (.8, add("ok", "tex", tex=r"(2x)'=2", x=150, y=630, size=92, color=3)), (.85, pip("think")),
       head=("Watch out", "Don't forget the lower limit", 4))
V.line("The top alone gives three. Wrong. Minus the one that you lose at the bottom: two. That fits.",
       r"Top alone: 3. With the bottom: $3-1=$ *2*",
       (.05, add("b", "tex", tex=r"1\cdot 3=3", x=900, y=630, size=92)), (.32, cross("b")), (.34, pip("worried")), (.6, add("g", "tex", tex=r"1\cdot 3-1\cdot 1=2", x=150, y=800, size=92, color=3)), (.9, pip("nod")), gap=.8)
V.line("And if one limit is just a number? That wall stands still. Its speed is zero, so its part drops out.",
       r"A number as a limit: that wall *stands still*",
       (0, clear()), (.15, add("k", "tex", tex=r"\frac{d}{dx}\int_{\sin x}^{\cssId{n}{2}} f\,dt", x=490, y=570, size=110, align="center")), (.4, hl("k", part="n", dur=2)), (.7, add("k2", "tex", tex=r"=0-f(\sin x)\cdot\cos x", x=850, y=570, size=92, color="cyan")), (.85, pip("nod")))
V.line("So: put the top limit in, times its derivative. Minus: the lower limit in, times its derivative.",
       r"$f(u)\,u'-f(v)\,v'$",
       (0, clear()), (.05, add("a", "text", text=r"top:  $f(u)\cdot u'$", x=960, y=400, size=96, align="center", color=3)), (.45, add("b", "text", text=r"minus", x=960, y=550, size=72, align="center")), (.55, add("d", "text", text=r"bottom:  $f(v)\cdot v'$", x=960, y=700, size=96, align="center", color=4)), (.9, pip("cheer")),
       head=("Remember", "Top minus bottom, each times its derivative", 3))
V.notes(understand="The limits are two walls that move. Each wall changes the area by height times its speed: plus at the upper limit, minus at the lower limit. So you never have to integrate.",
        remember=["d/dx ∫ᵥᵘ f(t) dt = f(u)·u′ − f(v)·v′.", "Put the limit in for t everywhere: e^(t²) with t = x³ becomes e^(x⁶).", "A limit that is only a number stands still: its part is 0."],
        trap="Only counting the upper limit, or forgetting to multiply by the derivatives of the limits.",
        check=("Find y′ for y = ∫ from 2x to x² of sin(t²) dt.", "Top: sin(x⁴)·2x. Bottom: sin(4x²)·2. **y′ = 2x sin(x⁴) − 2 sin(4x²)**."))
V.save()
