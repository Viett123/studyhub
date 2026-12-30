import sympy as sp
from dsl import *
V = Video("calc-D1", topic="D1", title="What a derivative is", next="Next: rules that save you the limit", poster=5)
f = lambda t: t*t
sl = lambda b: (f(b) - f(1))/(b - 1)
assert [round(sl(b), 9) for b in (2, 1.5, 1.1, 1.01)] == [3, 2.5, 2.1, 2.01] and (f(1), f(2)) == (1, 4)
x, h, t = sp.symbols("x h t")
assert sp.expand((x + h)**2) == x**2 + 2*x*h + h**2 and sp.cancel(((x + h)**2 - x**2)/h) == 2*x + h and sp.limit(((x + h)**2 - x**2)/h, h, 0) == 2*x
s = t**3 - 12*t**2 + 36*t; w = sp.symbols("w")
assert sp.expand(sp.limit(((t + h)**2 - 3*(t + h) - t**2 + 3*t)/h, h, 0)) == 2*t - 3
OX, OY, U, Q = 200, 800, 420, 112
P = lambda a, b: [round(OX + U*a, 1), round(OY - Q*b, 1)]
ln = lambda m, a=.62, b=2.18: P(a, 1 + m*(a - 1)) + P(b, 1 + m*(b - 1))
bar = lambda m: (lambda q: [q[0], q[1] - 2, q[2], q[3] - 2, q[2], q[3] + 2, q[0], q[1] + 2])(ln(m))      # the secant as a thin strip that can turn
dot = lambda id, a, b, c="yellow": add(id, "shape", x=P(a, b)[0], y=P(a, b)[1], r=14, fill=1, color=c, over=True)
R = 1190

V.line("A car pulls away. After t seconds it has gone t squared metres. What does the speedometer show at exactly one second?",
       r"$t^2$ metres after $t$ seconds. *How fast at 1 s?*",
       (0, add("rd", "line", pts=[[200, 770], [1560, 770]], color="dim", width=8)), (.02, add("car", "icon", name="car", x=280, y=705, size=130, color=2)), (.03, pip("wave")), (.12, move("car", x=560)), (.3, add("s", "tex", tex=r"s(t)=t^2", x=330, y=460, size=110, color=0)), (.45, move("car", x=1100)), (.6, add("g", "icon", name="gauge", x=1250, y=430, size=230, color="cyan")), (.8, pip("think")),
       head=("The question", "How fast, right now?"))
V.line("Speed is distance over time. But in one single moment, no distance and no time go by. You'd get zero over zero.",
       r"One moment: $\dfrac{0\text{ metres}}{0\text{ seconds}}$",
       (.05, rm("s")), (.08, add("q", "tex", tex=r"\frac{\text{distance}}{\text{time}}", x=400, y=440, size=90, align="center")), (.75, add("z", "tex", tex=r"=\frac{0}{0}", x=670, y=440, size=100, color=4)), (.82, pip("worried")), gap=.8)

V.line("So take a second moment, at two seconds. The car goes from one metre to four. That's three metres in one second.",
       r"From 1 s to 2 s: $\dfrac{4-1}{2-1}=$ *3 m/s*",
       (0, clear()), (.02, add("ax", "line", pts=[P(0, 4.75), P(0, 0), P(2.4, 0)], color="dim", width=5)), (.04, add("c", "line", pts=curve(f, 0, 2.14, OX, OY, U, Q), color=0, width=9, over=True)), (.06, add("cl", "tex", tex=r"s=t^2", x=P(.3, 0)[0], y=430, size=70, color=0)), (.08, add("n1", "text", text="1 s", x=P(1, 0)[0], y=860, size=46, align="center", color="yellow")), (.1, dot("a", 1, 1)),
       (.25, dot("b", 2, 4, 2)), (.28, add("n2", "text", text="2 s", x=P(2, 0)[0], y=860, size=46, align="center", color=2)), (.45, add("d1", "line", pts=[P(1, 1), P(2, 1)], color="yellow", width=5, over=True)), (.6, add("d2", "line", pts=[P(2, 1), P(2, 4)], color="yellow", width=5, over=True)), (.72, add("m", "tex", tex=r"\frac{4-1}{2-1}=3", x=R, y=520, size=92)), (.8, pip("point", look=[1400, 500])),
       head=("The idea", "Take a second point"))
V.line("In the picture, that's the slope of the line through both points. This line is called a secant. But three is only an average.",
       r"The *secant* goes through two points", (.15, add("L", "poly", pts=[bar(3)[i:i + 2] for i in (0, 2, 4, 6)], color=2, fill=1, over=True)), (.5, add("se", "text", text="secant", x=R, y=690, size=66, color=2)), (.8, hl("m", dur=1.6)))
V.line("Now slide the second point closer. At one and a half, the slope is two point five. At one point one, it's two point one.",
       r"Slope: 3, then 2.5, then *2.1*",
       (.02, rm("d1", "d2", "n2")), (.1, move("b", x=P(1.5, 2.25)[0], y=P(1.5, 2.25)[1])), (.1, set_("L", flat=bar(2.5), dur=1.2)), (.38, set_("m", tex=r"\frac{2.25-1}{1.5-1}=2.5")), (.6, move("b", x=P(1.1, 1.21)[0], y=P(1.1, 1.21)[1])), (.6, set_("L", flat=bar(2.1), dur=1.2)), (.8, set_("m", tex=r"\frac{1.21-1}{1.1-1}=2.1")))
V.line("The two points melt together. The secant becomes the tangent, and its slope is two. So the speedometer shows two metres per second.",
       r"The *tangent* at 1 s has slope *2*", (.05, move("b", x=P(1, 1)[0], y=P(1, 1)[1])), (.05, set_("L", flat=bar(2), dur=1)), (.3, add("T", "poly", pts=[bar(2)[i:i + 2] for i in (0, 2, 4, 6)], color=3, fill=1, over=True)), (.34, rm("L")), (.32, set_("se", text="tangent", color=3)), (.5, set_("m", tex=r"\text{slope }2")), (.75, hl("m", dur=2)), (.8, pip("wow")), gap=1)

V.line("Now as a formula. The gap between the two points is called h. Take the slope over that gap, and let h go to zero. That's the derivative, f prime.",
       r"*Derivative*: slope over a gap $h$, then $h\to0$",
       (0, clear()), (.05, add("r", "tex", tex=r"f'(x)=\cssId{l}{\lim_{h\to0}}\cssId{q}{\frac{f(x+h)-f(x)}{h}}", x=960, y=560, size=120, align="center", hide=["l"])), (.35, hl("r", part="q", dur=1.8)), (.62, set_("r", show="l")), (.85, pip("nod")),
       head=("The rule", "The slope, with the gap going to 0"))

V.line("Let's do it for x squared. First put x plus h into the function, and take away the old value.",
       r"$f(x+h)$ means: *write $x+h$ instead of $x$*",
       (0, clear()), (.05, add("e0", "tex", tex=r"f(x)=x^2", x=1290, y=345, size=84, color=0, over=True)), (.35, add("e", "steps", lines=[r"\frac{f(x+h)-f(x)}{h}&=\frac{(x+h)^2-x^2}{h}", r"&=\frac{x^2+2xh+h^2-x^2}{h}", r"&=\frac{2xh+h^2}{h}", r"&=2x+h", ], x=200, y=370, size=66, lh=.42)), (.6, pip("write")),
       head=("The example", r"The slope of $x^2$"))
V.line("Multiply out: x squared, plus two x h, plus h squared. x squared minus x squared is gone.",
       r"$x^2-x^2$ is gone: *only terms with $h$ stay*", (.1, set_("e", n=2)), (.72, set_("e", n=3)), (.75, pip("nod")))
V.line("Now both terms on top have an h. Divide by it. Two x plus h.",
       r"*Cancel the $h$*: $2x+h$", (.5, set_("e", n=4)), (.7, hl("e", line=3, dur=1.5)))
V.line("Only now let h go to zero, and two x is left. At x equals one that's two, just like on the speedometer.",
       r"$h\to0$:  $f'(x)=$ *$2x$*", (.25, add("a", "tex", tex=r"f'(x)=2x", x=1180, y=700, size=100, color=3, over=True)), (.55, add("b", "tex", tex=r"f'(1)=2", x=1180, y=830, size=84, color="yellow", over=True)), (.75, pip("cheer")), gap=1)

V.line("The usual mistake: putting h equals zero in at the start. That's zero over zero, and it tells you nothing. Cancel the h first.",
       r"$h=0$ too early gives *$\frac00$*. Cancel first.",
       (0, clear()), (.1, add("w", "tex", tex=r"\frac{(x+0)^2-x^2}{0}=\frac00", x=960, y=560, size=120, align="center")), (.45, cross("w")), (.5, pip("worried")), head=("Watch out", "Not too early, and not at a corner", 4))
V.line("And look at this corner. From the left the slope is minus one, from the right it's plus one. No single slope, so no derivative at zero.",
       r"$|x|$ has a *corner* at 0: no derivative there",
       (0, clear()), (.05, add("ax", "line", pts=[[460, 760], [1460, 760]], color="dim", width=5)), (.06, add("k1", "line", pts=[[560, 360], [960, 760]], color=0, width=9, over=True)), (.06, add("k2", "line", pts=[[960, 760], [1360, 360]], color=0, width=9, over=True)), (.07, add("kl", "tex", tex=r"y=|x|", x=960, y=400, size=76, align="center", color=0)), (.32, add("m1", "text", text="slope −1", x=610, y=600, size=62, align="right", color=2)), (.32, hl("k1", dur=1.5)), (.58, add("m2", "text", text="slope +1", x=1310, y=600, size=62, color=2)), (.58, hl("k2", dur=1.5)), (.8, pip("think")), gap=.9)
V.line("So: take the slope over a gap h, cancel the h, then let h go to zero. That gives you the slope, or the speed, at one single point.",
       r"Slope over $h$, *cancel $h$*, then $h\to0$",
       (0, clear()), (.05, add("a", "text", text=r"1.  slope over a gap $h$", x=330, y=400, size=76)), (.25, add("b", "text", text=r"2.  cancel the $h$", x=330, y=550, size=76)), (.4, add("c", "text", text=r"3.  let $h$ go to 0", x=330, y=700, size=76, color=3)), (.88, pip("cheer")), head=("Remember", "Two points melt into one", 3))
V.notes(understand="The derivative is the slope of a curve at one point. You get it from the slope through two points by letting the second point slide into the first. For a distance, it is the speed at that moment.",
        remember=["f′(x) = lim (f(x + h) − f(x))/h for h → 0.", "Tangent line at a: y = f(a) + f′(a)(x − a).", "No derivative at a corner, a jump or a vertical tangent. Differentiable implies continuous, but not the other way round."],
        trap="Putting h = 0 in before the h is cancelled. That is always 0/0.",
        check=("Use the definition to find f′(x) for f(x) = x² − 3x.", "((x + h)² − 3(x + h) − x² + 3x)/h = (2xh + h² − 3h)/h = 2x + h − 3. Let h → 0: **f′(x) = 2x − 3**."))
V.save()
