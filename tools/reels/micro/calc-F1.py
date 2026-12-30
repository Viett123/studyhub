from math import log, sqrt
import sympy as sp
from dsl import *
V = Video("calc-F1", topic="F1", title="Functions and their domain", next="Next: shifting, combining, inverting", poster=9)
t = sp.symbols("t", real=True)
assert sp.calculus.util.continuous_domain(sp.log(5 - t)/sp.sqrt(t + 1), t, sp.S.Reals) == sp.Interval.open(-1, 5)
assert sqrt(9) == 3 and round(log(5 - 0)/sqrt(0 + 1), 2) == 1.61 and 5 - (-1) == 6 and -1 + 1 == 0
assert sp.solveset(6 - 2*t > 0, t, sp.S.Reals) == sp.Interval.open(-sp.oo, 3)
X0, U, Y = 640, 110, 790                       # the number line: 0 sits at X0
P = lambda x: X0 + U*x
def ring(id, x, y, c, full): return add(id, "shape", x=P(x), y=y, r=15, fill=1 if full else 0, color=c, over=True)
def axis(lo=-4, hi=8): return [(.02, add("ax", "line", pts=[[P(lo), Y], [P(hi), Y]], color="dim", width=5))]
lab = lambda id, x: add(id, "text", text=f"${x}$", x=P(x), y=Y + 70, size=54, align="center")

V.line("Type these three into your calculator. One divided by zero. The root of minus four. The logarithm of zero. Error, error, error.",
       r"Three inputs, three times *error*",
       (0, pip("wave")), (.03, add("ic", "icon", name="calculator", x=900, y=310, size=120, color="cyan")), (.2, add("a", "tex", tex=r"\frac{1}{0}", x=400, y=550, size=150, align="center")), (.36, add("b", "tex", tex=r"\sqrt{-4}", x=900, y=550, size=130, align="center")), (.52, add("c", "tex", tex=r"\ln 0", x=1420, y=550, size=130, align="center")),
       *[(.72 + .09*i, add(f"e{i}", "text", text="error", x=x, y=745, size=70, align="center", color=4)) for i, x in enumerate((400, 900, 1420))], (.85, pip("worried")),
       head=("The question", "Why does it say error?"))

V.line("Think of a function as a machine. One number goes in, and exactly one number comes out. This machine takes the square root.",
       r"*Function*: one number in, exactly one number out",
       (0, clear()), (.05, add("m", "box", x=760, y=420, w=340, h=240, value=r"$\sqrt{x}$", size=100, color=0)), (.3, add("i", "arrow", **{"from": [330, 540], "to": [740, 540]}, color="dim")), (.32, add("il", "text", text="in", x=530, y=640, size=54, align="center", color="dim")), (.55, add("o", "arrow", **{"from": [1120, 540], "to": [1530, 540]}, color="dim")), (.57, add("ol", "text", text="out", x=1320, y=640, size=54, align="center", color="dim")), (.75, hl("m", dur=1.6)),
       head=("The idea", "One in, one out"))
V.line("Nine goes in, three comes out. Now minus four. Nothing comes out, because no real number times itself gives minus four.",
       r"$9\to3$, but $-4\to$ *nothing*",
       (.02, add("n", "text", text="9", x=370, y=505, size=84, align="center", color=3)), (.1, move("n", x=690)), (.2, add("r", "text", text="3", x=1180, y=505, size=84, align="center", color=3)), (.24, move("r", x=1470)), (.4, rm("n", "r")), (.42, add("n2", "text", text="$-4$", x=370, y=505, size=84, align="center", color=4)), (.5, move("n2", x=650)), (.6, add("no", "mark", kind="no", x=1320, y=480, size=90)), (.62, pip("worried")))
V.line("All the inputs that do work are called the domain. For the root, that's zero and everything above.",
       r"*Domain*: all inputs that work",
       (0, clear()), *axis(), (.1, add("sq", "tex", tex=r"\sqrt{x}", x=P(2), y=440, size=130, align="center", color=0)), (.15, lab("z", 0)), (.55, ring("d", 0, Y, 3, True)), (.62, add("g", "line", pts=[[P(0), Y], [P(8), Y]], color=3, width=14, over=True)), (.7, add("gl", "tex", tex=r"x\ge 0", x=P(4), y=700, size=84, align="center", color=3)), (.8, pip("nod")), gap=.9)

V.line("So how do you find a domain? Take all numbers and throw out what's forbidden. In most exam questions, there are three things to look for.",
       r"Start with *all* numbers, throw out the forbidden ones",
       (0, clear()), (.6, add("t", "table", rows=[["you see", "it must be", "why"], ["a fraction", r"bottom $\neq 0$", r"$0\cdot{?}=1$ has no answer"], [r"a root $\sqrt{x}$", r"inside $\geq 0$", "squares are never negative"], [r"a logarithm $\ln x$", r"inside $> 0$", r"$e$ to any power is above 0"]], x=170, y=300, size=52, rowh=112, colw=[440, 420, 700], n=1)), (.75, pip("point")),
       head=("The rule", "Three things to look for"))
V.line("The bottom of a fraction can't be zero. Under a square root, no negative numbers. And inside a logarithm, only numbers above zero.",
       r"bottom $\neq0$,  root $\geq0$,  logarithm $>0$", (.05, set_("t", n=2)), (.35, set_("t", n=3)), (.65, set_("t", n=4)), (.88, hl("t", col=1, dur=1.8)), gap=.9)

V.line("The example. It looks scary, so don't look at everything at once. There's a logarithm. And there's a root.",
       r"Find the *domain*",
       (0, clear()), (.05, add("f", "tex", tex=r"f(x)=\frac{\cssId{l}{\ln(5-x)}}{\cssId{r}{\sqrt{x+1}}}", x=190, y=380, size=96)), (.05, axis()[0][1]), (.62, hl("f", part="l", color=1, dur=1.6)), (.82, hl("f", part="r", color=2, dur=1.6)), (.3, pip("think")),
       head=("The example", "One condition for each"))
V.line("The logarithm first. Five minus x must be above zero. So x is smaller than five. Five itself is out: an open circle.",
       r"$5-x>0$, so *$x<5$*",
       (.2, add("c1", "tex", tex=r"5-x>0\ \Rightarrow\ x<5", x=950, y=330, size=76, color=1)), (.45, lab("n5", 5)), (.5, add("s1", "line", pts=[[P(-4), 700], [P(5) - 17, 700]], color=1, width=12)), (.75, ring("k1", 5, 700, 1, False)), (.82, hl("k1", dur=1.5)))
V.line("Now the root. x plus one must be at least zero. So x is at least minus one. Both have to be true: that's the part where the lines overlap.",
       r"$x+1\geq0$, so $x\geq-1$. Both must hold: *overlap*",
       (.12, add("c2", "tex", tex=r"x+1\ge 0\ \Rightarrow\ x\ge -1", x=950, y=460, size=76, color=2)), (.4, lab("n1", -1)), (.42, ring("k2", -1, 610, 2, True)), (.44, add("s2", "line", pts=[[P(-1), 610], [P(8), 610]], color=2, width=12, over=True)), (.8, add("ov", "poly", pts=[[P(-1), 560], [P(5), 560], [P(5), Y], [P(-1), Y]], color=3, fill=.22, over=True)), (.9, pip("point")))

V.line("Looks finished. But always test the ends. Put in minus one. The root of zero is zero, and it's in the bottom. We'd divide by zero. Error!",
       r"Test $x=-1$: $\sqrt0=0$ in the bottom, *error!*",
       (.12, hl("k2", dur=2, color="yellow")), (.4, hl("f", part="r", color=4, dur=2.5)), (.6, pip("worried")), (.88, cross("c2")), head=("Watch out", "Is minus one allowed?", 4))
V.line("So a root in the bottom must be above zero, not just at least zero. Minus one is out too. Open circle.",
       r"Root in the bottom: *$x+1>0$*, so $x>-1$",
       (0, rm("c2")), (.1, add("c3", "tex", tex=r"x+1>0\ \Rightarrow\ x>-1", x=950, y=460, size=76, color=2)), (.6, rm("k2", "s2")), (.62, ring("k3", -1, 610, 2, False)), (.62, add("s3", "line", pts=[[P(-1) + 17, 610], [P(8), 610]], color=2, width=12, over=True)), (.8, hl("k3", dur=1.5)), (.7, pip("nod")))
V.line("The domain goes from minus one to five. Round brackets, because both ends are out. Test a number inside, like zero: you get about one point six. It works.",
       r"Domain: *$(-1,5)$*. Test: $f(0)=\dfrac{\ln5}{1}\approx1.61$",
       (.05, clear("f", "ax", "n1", "n5")), (.08, add("g", "line", pts=[[P(-1) + 17, Y], [P(5) - 17, Y]], color=3, width=14, over=True)), (.1, ring("o1", -1, Y, 3, False)), (.12, ring("o2", 5, Y, 3, False)), (.25, add("D", "tex", tex=r"(-1,\,5)", x=1250, y=430, size=130, align="center", color=3)), (.4, hl("D", dur=2)), (.68, add("tz", "text", text="0 works", x=P(0) + 30, y=730, size=54, align="center", color="yellow")), (.68, ring("tp", 0, Y, "yellow", True)), (.85, pip("cheer")), gap=1)

V.line("So: look for a fraction, a root and a logarithm. Write one condition for each. Keep what fits all of them. And if a root is in the bottom, write bigger than zero.",
       r"Root in the bottom: write *$>0$*, not $\geq0$",
       (0, clear()), (.05, add("a1", "text", text="1.  find: fraction, root, logarithm", x=300, y=380, size=72)), (.3, add("a2", "text", text="2.  one condition for each", x=300, y=510, size=72)), (.48, add("a3", "text", text="3.  keep the overlap, test the ends", x=300, y=640, size=72)), (.7, add("a4", "text", text="root in the bottom:  inside $> 0$", x=300, y=780, size=66, color="cyan")), (.9, pip("cheer")),
       head=("Remember", "Throw out what's forbidden", 3))
V.notes(understand="A function is a machine: one number in, exactly one number out. The domain is the set of all inputs for which the machine really gives a number.",
        remember=["Bottom ≠ 0, inside an even root ≥ 0, inside a logarithm > 0.", "Several conditions must hold at the same time: take the overlap.", "Round bracket: the end is out. Square bracket: the end belongs to it."],
        trap="A root in the bottom of a fraction. There the inside must be > 0 and not only ≥ 0, because √0 = 0 and you can't divide by 0.",
        check=("Find the domain of f(x) = √(x + 2)/ln(6 − 2x). Look at all three danger spots.", "Root: x + 2 ≥ 0, so x ≥ −2. Logarithm: 6 − 2x > 0, so x < 3. Bottom: ln(6 − 2x) ≠ 0, so 6 − 2x ≠ 1 and x ≠ 5/2. Together: **[−2, 5/2) ∪ (5/2, 3)**."))
assert sp.solve(sp.Eq(6 - 2*t, 1), t) == [sp.Rational(5, 2)]
V.save()
