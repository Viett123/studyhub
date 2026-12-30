from math import cos, sin, atan2, pi
import sympy as sp
from dsl import *
V = Video("calc-D4", topic="D4", title="Implicit differentiation", next="Next: Taylor series", poster=6)
x = sp.symbols("x"); y = sp.Function("y")(x); Y, p = sp.symbols("Y p")
def imp(e): return sp.simplify(sp.solve(sp.diff(e, x).subs(sp.diff(y, x), p).subs(y, Y), p)[0])
assert sp.simplify(imp(x**2 + y**2 - 25) + x/Y) == 0 and imp(x**2 + y**2 - 25).subs({x: 3, Y: 4}) == -sp.Rational(3, 4) and 3**2 + 4**2 == 25
assert sp.simplify(imp(x**3 + x**2*y + 4*y**2 - 6) + (3*x**2 + 2*x*Y)/(x**2 + 8*Y)) == 0
assert sp.simplify(imp(x*y + y**2 - 6) + Y/(x + 2*Y)) == 0 and 1*2 + 2**2 == 6 and imp(x*y + y**2 - 6).subs({x: 1, Y: 2}) == -sp.Rational(2, 5)
OX, OY, U = 470, 565, 54
P = lambda a, b: [round(OX + U*a, 1), round(OY - U*b, 1)]
A0 = atan2(4, 3); C = lambda a: P(5*cos(a), 5*sin(a))
arc = [A0 + 1.0*sin(pi*i/8) for i in range(9)]; assert abs(arc[-1] - A0) < 1e-9
R = 900

V.line("How steep is this circle at the point three, four? You'd like to differentiate. But there's no y equals something. There's only this equation.",
       r"$x^2+y^2=25$: *where is $y=\ldots$?*",
       (0, add("ax", "line", pts=[P(-5.9, 0), P(5.9, 0)], color="dim", width=4)), (.01, add("ay", "line", pts=[P(0, -5.6), P(0, 5.6)], color="dim", width=4)), (.03, add("c", "shape", x=OX, y=OY, r=5*U, fill=0, color=0, over=True)), (.05, pip("wave")), (.22, add("p", "shape", x=P(3, 4)[0], y=P(3, 4)[1], r=14, fill=1, color="yellow", over=True)), (.25, add("pl", "text", text="(3, 4)", x=P(3, 4)[0] + 34, y=P(3, 4)[1] - 14, size=54, color="yellow", over=True)), (.75, add("e", "tex", tex=r"x^2+y^2=25", x=R, y=470, size=110, color=0)), (.85, pip("think")),
       head=("The question", "How steep is a circle?"))
V.line("You could solve for y. But that gives you a root and two cases, and for many equations it doesn't work at all. So let's leave the equation alone.",
       r"$y=\pm\sqrt{25-x^2}$ is *not needed*", (.1, add("r", "tex", tex=r"y=\pm\sqrt{25-x^2}", x=R, y=640, size=90)), (.8, cross("r")), (.6, pip("worried")), gap=.8)

V.line("Walk along the circle. When x changes, y has to change too, or you fall off. So y depends on x. There's an x hiding inside y.",
       r"$y$ depends on $x$: *$y=y(x)$*",
       (0, rm("r", "pl")), *[(.05 + .055*i, move("p", x=C(a)[0], y=C(a)[1], dur=.5)) for i, a in enumerate(arc)], (.62, add("d", "text", text="$y$ depends on $x$", x=R, y=640, size=74, color=2)), (.8, hl("d", dur=1.8)), (.75, pip("point")),
       head=("The idea", "y hides an x"))
V.line("Then y squared is a function inside a function, and you need the chain rule. The outside gives two y. The inside is y itself, so times y prime.",
       r"$(y^2)'=$ *$2y\cdot y'$*, by the chain rule", (.05, rm("d")), (.4, add("k", "tex", tex=r"(y^2)'=\cssId{a}{2y}\cssId{b}{\,\cdot\,\color{orange}{y'}}", x=R, y=670, size=110, hide=["a", "b"])), (.5, set_("k", show="a")), (.82, set_("k", show="b")), (.9, hl("k", part="b", dur=1.8)), gap=.9)

V.line("So here's the rule. Differentiate both sides by x, as always. But every time you differentiate a y, a y prime comes along.",
       r"Every $y$ brings a *$y'$*",
       (0, clear("ax", "ay", "c", "p")), (.2, add("s", "steps", lines=[r"x^2+y^2&=25", r"2x+2y\cdot y'&=0", r"y'&=-\frac xy"], x=R - 10, y=360, size=84, lh=.6)), (.55, set_("s", n=2)), (.8, hl("s", line=1, dur=2)), (.85, pip("nod")),
       head=("The rule", "Both sides, then collect y'"))
V.line("x squared gives two x. y squared gives two y times y prime. And twenty-five never changes, so it gives zero. Solve for y prime: minus x over y.",
       r"$2x+2y\,y'=0$, so $y'=-\dfrac xy$", (.12, hl("s", line=1, dur=2)), (.72, set_("s", n=3)), (.85, pip("write")))
V.line("Put in three and four. The slope is minus three quarters. The circle goes down there, and the picture agrees.",
       r"At $(3,4)$: slope *$-\frac34$*", (.05, add("pl", "text", text="(3, 4)", x=P(3, 4)[0] + 34, y=P(3, 4)[1] - 14, size=54, color="yellow", over=True)), (.2, add("s4", "tex", tex=r"=-\frac34", x=1580, y=665, size=84, color=2, over=True)), (.45, add("t", "line", pts=[P(.4, 4 + .75*2.6), P(6.6, 4 - .75*3.6)], color=2, width=7, over=True)), (.7, hl("s4", dur=1.6)), (.8, pip("cheer")), gap=1)

V.line("Now a harder one. Find y prime. Go through it term by term. x cubed gives three x squared.",
       r"*Term by term*, both sides",
       (0, clear()), (.05, add("e", "tex", tex=r"x^3+x^2y+4y^2=6", x=960, y=340, size=92, align="center", color=0)), (.45, add("t", "table", rows=[["term", "derivative"], ["$x^3$", "$3x^2$"], ["$x^2\\,y$", "$2x\\,y+x^2\\,y'$"], ["$4y^2$", "$8y\\,y'$"], ["$6$", "$0$"]], x=460, y=400, size=56, rowh=90, colw=[380, 620], n=1)), (.75, set_("t", n=2)), (.85, pip("write")),
       head=("The example", "One term after the other"))
V.line("x squared times y is a product. So each factor gets its turn: two x times y, plus x squared times y prime.",
       r"$(x^2y)'=2x\,y+x^2\,y'$: *product rule*", (.4, set_("t", n=3)), (.7, hl("t", row=2, dur=2)), (.3, pip("point")))
V.line("Four y squared gives eight y times y prime. And six is a constant, so the right side is zero.",
       r"$(4y^2)'=$ *$8y\,y'$*", (.1, set_("t", n=4)), (.6, set_("t", n=5)), (.8, pip("nod")))
V.line("Now collect. The terms with y prime stay on the left, the others go to the right. Take y prime out, and divide.",
       r"*Collect $y'$*, take it out, divide",
       (0, clear()), (.02, add("s", "steps", lines=[r"3x^2+2xy+x^2y'+8y\,y'&=0", r"x^2y'+8y\,y'&=-3x^2-2xy", r"y'\,(x^2+8y)&=-(3x^2+2xy)", r"y'&=-\frac{3x^2+2xy}{x^2+8y}"], x=170, y=340, size=74, lh=.55)), (.25, set_("s", n=2)), (.65, set_("s", n=3)), (.85, set_("s", n=4)), (.93, hl("s", line=3, dur=1.6)), (.9, pip("cheer")), gap=1.1)

V.line("Two slips cost points here. Two y without the y prime. And only one part for x squared y. It's a product, so you need two parts.",
       r"$y'$ forgotten, or the *product rule* forgotten",
       (0, clear()), (.25, add("w1", "tex", tex=r"(y^2)'=2y", x=250, y=440, size=92)), (.36, cross("w1")), (.4, add("g1", "tex", tex=r"2y\,y'", x=1130, y=440, size=92, color=3)), (.5, add("w2", "tex", tex=r"(x^2y)'=2x\,y'", x=250, y=660, size=92)), (.68, cross("w2")), (.78, add("g2", "tex", tex=r"2x\,y+x^2\,y'", x=1130, y=660, size=92, color=3)), (.4, pip("worried")),
       head=("Watch out", "Two easy ways to lose points", 4))
V.line("So: y hides an x. Differentiate both sides, write y prime behind every y you differentiate, then collect and solve.",
       r"Every $y$ brings a *$y'$*",
       (0, clear()), (.15, add("a", "text", text="1.  differentiate both sides by $x$", x=330, y=400, size=74)), (.35, add("b", "text", text="2.  every $y$ brings a $y'$", x=330, y=550, size=74, color=2)), (.7, add("d", "text", text="3.  collect $y'$ and divide", x=330, y=700, size=74, color=3)), (.88, pip("cheer")), head=("Remember", "y hides an x", 3))
V.notes(understand="On a curve like a circle, y changes when x changes. So y is a function of x, and the chain rule adds y′ whenever you differentiate a y. You never have to solve for y.",
        remember=["(y²)′ = 2y·y′ and (xy)′ = y + x·y′.", "Differentiate both sides, collect the terms with y′, take y′ out, divide.", "Inverse function: (f⁻¹)′(b) = 1/f′(a) with b = f(a)."],
        trap="Forgetting the y′, or using only one part for a product like x²y. Correct is 2xy + x²y′.",
        check=("Find the slope of xy + y² = 6 at the point (1, 2).", "y + xy′ + 2yy′ = 0, so y′ = −y/(x + 2y). At (1, 2): **y′ = −2/5**."))
V.save()
