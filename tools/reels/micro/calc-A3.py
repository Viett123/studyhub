from math import sin, pi, sqrt, cos
from dsl import *
V = Video("calc-A3", topic="A3", title="The Mean Value Theorem", next="Next: Taylor series", poster=4)
f = lambda x: x**3 - 3*x + 2; c = 2/sqrt(3)
assert (f(2), f(-2)) == (4, 0) and abs(3*c*c - 3 - 1) < 1e-9 and round(c, 3) == 1.155
r = lambda x: x**3 - 2*x*x - 4*x + 2; assert r(-2) == r(2) == -6 and 3*4 - 8 - 4 == 0 and abs(3*(4/9) + 8/3 - 4) < 1e-9
s = lambda x: 5*(x/6 - .12*sin(2*pi*x/6)); ds = lambda x: 5/6 - 5*.12*2*pi/6*cos(2*pi*x/6)
assert abs(ds(1.5) - 5/6) < 1e-9 and abs(ds(4.5) - 5/6) < 1e-9 and min(ds(i/50) for i in range(301)) > 0
OX, OY, U = 300, 840, 105; P = lambda x, y: [round(OX + U*x), round(OY - U*y)]
dot = lambda id, x, y, col: add(id, "shape", x=P(x, y)[0], y=P(x, y)[1], r=14, fill=1, color=col, over=True)

V.line("You drive one hundred and twenty kilometres in exactly one hour. The limit is one hundred. No camera ever saw you too fast. You still get a fine. Is that fair?",
       r"120 km in 1 hour, the limit is 100. *A fine?*",
       (0, add("a", "icon", name="camera", x=330, y=420, size=170, color="cyan", label="12:00")), (.05, add("b", "icon", name="camera", x=1430, y=420, size=170, color="cyan", label="13:00")), (.08, add("rd", "line", pts=[[330, 720], [1430, 720]], color="dim", width=8)), (.1, add("car", "icon", name="car", x=360, y=660, size=120, color=2)), (.2, move("car", x=880)), (.35, move("car", x=1400)), (.12, add("km", "text", text="120 km", x=880, y=400, size=84, align="center")), (.42, add("lim", "text", text="limit: 100 km/h", x=880, y=510, size=58, align="center", color=4)), (.05, pip("wave")), (.85, pip("think")),
       head=("The question", "Can they prove you were too fast?"))
V.line("Yes. Your average speed was one hundred and twenty. And if that's the average, then at some moment you were driving exactly one hundred and twenty.",
       r"Average 120: at some moment your speed was *exactly 120*", (.08, add("av", "text", text="average: 120 km/h", x=880, y=600, size=58, align="center", color="yellow")), (.6, hl("av", dur=2)), (.75, pip("nod")), gap=.8)

V.line("Here's why. This is your trip: the time goes to the right, the distance goes up. You drive slowly, then fast, then slowly again.",
       r"Time to the right, *distance* up",
       (0, clear()), (.1, add("ax", "line", pts=[P(0, 5.3), P(0, 0), P(6.4, 0)], color="dim", width=5)), (.3, add("tl", "text", text="time", x=P(6.4, 0)[0] + 20, y=OY + 12, size=48, color="dim")), (.38, add("dl", "text", text="distance", x=P(0, 0)[0] + 24, y=P(0, 5.05)[1], size=48, color="dim")), (.45, add("c", "line", pts=curve(s, 0, 6, OX, OY, U), color=0, width=9, over=True)), (.5, pip("point")),
       head=("The idea", "Slide the straight line"))
V.line("Join the start and the end with a straight line. Its slope is the total distance over the total time. That's your average speed.",
       r"Slope of the straight line $=$ *average speed*", (.05, add("sec", "poly", pts=[P(0, 0), P(6, 5)], color="yellow", over=True)), (.1, dot("s0", 0, 0, "yellow")), (.14, dot("s1", 6, 5, "yellow")), (.7, add("avg", "text", text="average speed", x=1080, y=430, size=62, color="yellow")), (.75, hl("sec", dur=1.5)))
V.line("Now slide this line up without turning it, until it only just touches the curve. There it's the tangent. So at that moment your speed equals the average.",
       r"Here the *tangent* has the same slope", (.08, set_("sec", flat=P(3, 3.1) + P(6, 5.6), dur=1.8)), (.48, dot("t", 4.5, s(4.5), 3)), (.55, add("tt", "text", text="speed here = average", x=1080, y=560, size=62, color=3)), (.75, hl("tt", dur=1.6)), (.7, pip("wow")), gap=1)

V.line("That's the Mean Value Theorem. Somewhere between a and b there's a c, where f prime of c is the average slope.",
       r"*Mean Value Theorem*: tangent slope $=$ average slope",
       (0, clear()), (.12, add("r", "tex", tex=r"f'(c)=\frac{f(b)-f(a)}{b-a}", x=960, y=500, size=130, align="center")), (.7, hl("r", dur=2)), (.75, pip("nod")), head=("The rule", "Somewhere you drive the average"))
V.line("It needs two things. The curve has no gap, and it has no corner. In exam words: continuous on the closed interval, differentiable inside.",
       r"*Continuous* on $[a,b]$, *differentiable* on $(a,b)$", (.2, add("k1", "text", text="no gap:  continuous on $[a,b]$", x=960, y=700, size=60, align="center", color=0)), (.38, add("k2", "text", text="no corner:  differentiable on $(a,b)$", x=960, y=800, size=60, align="center", color=1)), (.6, pip("point")))

V.line("The example. Find every c that the theorem promises here. It's a polynomial, so there are no gaps and no corners. Write that down first.",
       r"A *polynomial* is continuous and differentiable",
       (0, clear()), (.05, add("e", "tex", tex=r"f(x)=x^3-3x+2\quad\text{on }[-2,2]", x=200, y=310, size=80, color=0)), (.62, add("ok", "mark", kind="yes", x=1480, y=285, size=80)), (.7, pip("write")), head=("The example", "Find every c"))
V.line("First the average slope. f of two is four, and f of minus two is zero. Four over four is one.",
       r"Average slope: $\dfrac{4-0}{2-(-2)}=$ *1*",
       (.1, add("s", "steps", lines=[[r"\frac{f(2)-f(-2)}{2-(-2)}&=\frac{4-0}{4}=1", ""], [r"3c^2-3&=1", ""], [r"c^2&=\frac43", ""], [r"c&=\pm\frac{2}{\sqrt3}\approx\pm1.155", ""]], x=200, y=475, size=58, lh=.36)), (.8, pip("nod")))
V.line("Now f prime of c has to be one. f prime is three c squared minus three.",
       r"Now set $f'(c)=1$", (.45, set_("s", n=2)), (.5, pip("write")), gap=.4)
V.line("So c squared is four thirds, and c is plus or minus two over root three. That's about one point one five five.",
       r"$c=\pm\dfrac{2}{\sqrt3}$", (.05, set_("s", n=3)), (.35, set_("s", n=4)), (.8, hl("s", line=3, dur=1.6)))
V.line("Last check: both lie between minus two and two. So both count.",
       r"Both are inside $(-2,2)$: *both count*", (.1, add("in", "text", text="inside!", x=1330, y=850, size=60, color=3)), (.3, pip("cheer")), gap=1)

V.line("That last check matters. Here, with equal heights at both ends, you need slope zero. You get minus two thirds and two. But two is the end itself, not inside. Cross it out.",
       r"$c$ must be *inside*, not at the end",
       (0, clear()), (.15, add("g", "tex", tex=r"x^3-2x^2-4x+2\quad\text{on }[-2,2]", x=960, y=380, size=76, align="center", color=0)), (.42, add("c1", "tex", tex=r"c=-\frac23", x=560, y=640, size=110, align="center", color=3)), (.52, add("c2", "tex", tex=r"c=2", x=1240, y=640, size=110, align="center")), (.66, pip("worried")), (.88, cross("c2")), head=("Watch out", "Is c really inside?", 4))
V.line("Equal heights and slope zero: that special case is called Rolle's theorem. So: check no gap and no corner, average slope, f prime of c, and keep only the c inside.",
       r"Check, average slope, $f'(c)$, *keep c inside*",
       (0, clear()), (.2, add("a", "text", text="1.  no gap, no corner", x=330, y=370, size=74)), (.5, add("b", "text", text="2.  average slope", x=330, y=500, size=74)), (.65, add("d", "text", text="3.  $f'(c)=$ average slope", x=330, y=630, size=74)), (.8, add("e", "text", text="4.  keep only the $c$ inside", x=330, y=760, size=74, color=3)), (.88, pip("cheer")), head=("Remember", "Four small steps", 3))
V.notes(understand="Somewhere between the start and the end, the slope of the curve is exactly the average slope. Like in a car: if you averaged 120, you once drove exactly 120.",
        remember=["Conditions: continuous on [a, b], differentiable on (a, b). Write them down first.", "f′(c) = (f(b) − f(a))/(b − a), with c strictly between a and b.", "Rolle: f(a) = f(b), so f′(c) = 0."],
        trap="Keeping a c that is outside the interval or at its end, or using the theorem for a curve with a gap or a corner.",
        check=("Find the c that the Mean Value Theorem promises for f(x) = √x on [0, 4].", "Average slope: (2 − 0)/4 = 1/2. f′(c) = 1/(2√c) = 1/2, so √c = 1 and **c = 1**, which is inside (0, 4)."))
V.save()
