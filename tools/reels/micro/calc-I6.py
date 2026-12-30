import math
import sympy as sp
from dsl import *
V = Video("calc-I6", topic="I6", title="Improper integrals", next="Next: area between curves", poster=3)
x, t = sp.symbols("x t", positive=True)
A = sp.integrate(1/x**2, (x, 1, t)); assert sp.simplify(A-(1-1/t)) == 0
assert [float(A.subs(t, k)) for k in (2, 4, 10, 100)] == [.5, .75, .9, .99] and sp.limit(A, t, sp.oo) == 1
assert [f"{math.log(k):.1f}" for k in (10, 100, 1000)] == ["2.3", "4.6", "6.9"] and sp.integrate(1/x, (x, 1, t)) == sp.log(t)
assert sp.limit(sp.log(t/(t+1)), t, sp.oo) == 0
assert sp.integrate(1/(x+2)**2, (x, 1, sp.oo)) == sp.Rational(1, 3) and sp.integrate(1/(x+2), (x, 1, sp.oo)) == sp.oo
X, Y, U, W = 230, 800, 260, 490                    # origin, unit to the right, unit up (pixels)
f = lambda s: 1/s**2
g = lambda s: 1/s
zero = lambda s: 0
px = lambda s: X+U*s
reg = lambda b, F=f: area(F, zero, 1, b, X, Y, U, W, n=40)
flat = lambda p: [q for c in p for q in c]
board = lambda F, name, c: [(0, add("p", "plane", x=X, y=Y, unit=100, xr=[-.3, 13.3], yr=[-.3, 5], grid=False, ticks=False, axes=False)), (.02, add("c", "line", pts=curve(F, .98, 5.05, X, Y, U, W), color=c, width=8)),
                            (.03, add("cl", "tex", tex=name, x=640, y=400, size=84, color=c)), (.03, add("x1", "text", text="1", x=px(1), y=856, size=46, align="center", color="dim"))]

V.line("This strip starts at one and never stops. It gets thinner and thinner. Can its area be a finite number? Place your bet.",
       r"It goes on *forever*. Can the area be finite?",
       *board(f, r"\frac{1}{x^2}", 0), (.03, pip("wave")), (.1, add("a", "poly", pts=reg(1.2), color=0)), (.2, set_("a", flat=flat(reg(2.5)))), (.38, set_("a", flat=flat(reg(5)))), (.5, add("inf", "tex", tex=r"\to\infty", x=1400, y=690, size=88)), (.88, pip("think")),
       head=("The question", "Endless strip, finite area?"))
V.line("You can't add up forever. So put a wall at t. From one to t, it's a normal integral. With the wall at two, the area is a half.",
       r"A wall at $t$: from 1 to $t$ it's a *normal integral*",
       (0, rm("a", "inf")), (.25, add("a", "poly", pts=reg(2), color=2, fill=.45)), (.25, add("w", "line", pts=[[px(2), Y], [px(2), 650]], color=2, width=9)), (.27, add("wt", "text", text="$t$", x=px(2), y=632, size=72, align="center", color=2)), (.7, add("tb", "table", rows=[["wall $t$", "area"], ["2", "0.5"], ["4", "0.75"], ["10", "0.9"], ["100", "0.99"], [r"$t\to\infty$", "1"]], x=1130, y=250, size=54, rowh=74, colw=[280, 240], n=1)), (.85, set_("tb", n=2)),
       head=("The idea", "Put a wall in, then push it"))
V.line("Push it. At four: three quarters. At ten: zero point nine. At a hundred: zero point nine nine.",
       r"Push the wall: 0.5, 0.75, 0.9, *0.99*",
       (.08, set_("a", flat=flat(reg(4)))), (.08, move("w", x=2*U)), (.08, move("wt", x=px(4))), (.28, set_("tb", n=3)), (.44, rm("w", "wt")), (.46, set_("a", flat=flat(reg(5.05)))), (.55, set_("tb", n=4)), (.88, set_("tb", n=5)))
V.line("It creeps up to one and never passes it. So the whole endless strip has area one. We say: the integral converges.",
       r"The area goes to *1*: the integral *converges*", (.12, set_("tb", n=6)), (.4, hl("a", dur=2)), (.55, hl("tb", row=5, dur=2.5)), (.85, pip("cheer")), gap=1)

V.line("Infinity is not a number, so you can't put it in. Replace it by t, integrate, and then let t go to infinity.",
       r"Replace $\infty$ by $t$, integrate, *then* let $t\to\infty$",
       (0, clear()), (.05, add("rule", "tex", tex=r"\int_a^{\infty}\! f(x)\,dx\;=\;\cssId{l}{\lim_{t\to\infty}}\;\cssId{i}{\int_a^{t}\! f(x)\,dx}", x=960, y=460, size=112, align="center")), (.5, hl("rule", part="i", dur=1.6)), (.78, hl("rule", part="l", dur=2)),
       head=("The rule", "First t, then infinity"))
V.line("If the limit is a number, the integral converges. If not, it diverges.",
       r"A number: *converges*. No number: *diverges*.",
       (.1, add("y", "text", text="a number: converges", x=960, y=670, size=72, align="center", color=3)), (.6, add("n", "text", text="no number: diverges", x=960, y=800, size=72, align="center", color=4)))

V.line("One over x squared, on paper. First write the limit with t. The antiderivative of x to the minus two is minus one over x.",
       r"$x^{-2}$ has the antiderivative $-\frac1x$",
       (0, clear()), (.02, add("s", "steps", lines=[r"\int_1^\infty\!\frac{1}{x^2}\,dx\;&=\lim_{t\to\infty}\int_1^t\!\frac{1}{x^2}\,dx", r"&=\lim_{t\to\infty}\Big[-\frac1x\Big]_1^t", r"&=\lim_{t\to\infty}\Big(-\frac1t+1\Big)", r"&=1"], x=330, y=335, size=64, lh=.42)), (.3, hl("s", line=0, dur=1.8)), (.6, set_("s", n=2)),
       head=("The example", "Two strips, two answers"))
V.line("Put in t, then take away the value at one. Minus one over t, plus one. When t gets huge, one over t goes to zero. So one is left.",
       r"$\frac1t\to 0$, so *1* is left: converges", (.1, set_("s", n=3)), (.55, hl("s", line=2, dur=1.8)), (.85, set_("s", n=4)), (.9, hl("s", line=3, dur=2)), (.92, pip("nod")), gap=.9)
V.line("Now one over x. It sinks more slowly, and its antiderivative is the natural log. So up to the wall, the area is log t.",
       r"$\int_1^t\frac1x\,dx=\ln t-\ln 1=$ *$\ln t$*",
       (0, clear()), *board(g, r"\frac1x", 2), (.12, add("c2", "line", pts=curve(f, .98, 5.05, X, Y, U, W), color=0, width=5, dash=True)), (.35, add("a", "poly", pts=reg(5.05, g), color=2)), (.8, add("tb", "table", rows=[["wall $t$", r"area $\ln t$"], ["10", "2.3"], ["100", "4.6"], ["1000", "6.9"]], x=1110, y=250, size=54, rowh=82, colw=[260, 300], n=1)))
V.line("At ten that's two point three. At a hundred, four point six. At a thousand, six point nine. It never stops growing: it diverges.",
       r"$\ln t$ never stops growing: *diverges*", (.05, set_("tb", n=2)), (.28, set_("tb", n=3)), (.5, set_("tb", n=4)), (.8, hl("a", dur=2)), (.86, pip("wow")), gap=.9)
V.line("In general, for one over x to the power p: if p is bigger than one, it converges. If p is one or smaller, it diverges.",
       r"$\int_1^\infty\frac{1}{x^p}\,dx$ converges only for *$p>1$*",
       (0, clear()), (.08, add("p", "tex", tex=r"\int_1^\infty\!\frac{1}{x^p}\,dx", x=560, y=560, size=130, align="center")), (.45, add("y", "text", text=r"$p>1$: converges", x=960, y=490, size=80, color=3)), (.74, add("n", "text", text=r"$p\leq 1$: diverges", x=960, y=640, size=80, color=4)))

V.line("The usual mistake is putting infinity in. Take log x minus log of x plus one. You get infinity minus infinity, which tells you nothing.",
       r"$\infty-\infty$ tells you *nothing*",
       (0, clear()), (.25, add("e", "tex", tex=r"\Big[\ln x-\ln(x+1)\Big]_1^{\infty}", x=960, y=390, size=92, align="center")), (.6, add("bad", "tex", tex=r"\infty-\infty=\,?", x=430, y=640, size=92, align="center")), (.85, cross("bad")), (.88, pip("worried")),
       head=("Watch out", "Infinity is not a number", 4))
V.line("With t, first make it one log: log of t over t plus one. The fraction goes to one, and log one is zero.",
       r"One log first: $\ln\frac{t}{t+1}\to\ln 1=$ *0*", (.2, add("ok", "tex", tex=r"\ln\frac{t}{t+1}\;\to\;\ln 1=0", x=1230, y=640, size=92, align="center", color=3)), (.6, hl("ok", dur=2)), (.88, pip("nod")))
V.line("So when you see infinity on an integral: write t and the limit, integrate, then let t run. A number means it converges.",
       r"*Write the limit* in every line until $t$ is gone",
       (0, clear()), (.3, add("a1", "text", text=r"1.  replace $\infty$ by $t$, write the limit", x=330, y=400, size=74)), (.52, add("a2", "text", text=r"2.  integrate from $a$ to $t$", x=330, y=550, size=74)), (.66, add("a3", "text", text=r"3.  let $t\to\infty$: is it a number?", x=330, y=700, size=74)), (.9, pip("cheer")),
       head=("Remember", "Go to t, then let t run", 3))
V.notes(understand="You can't put ∞ into a function. So you compute a normal integral up to a wall at t and watch where the area goes when the wall moves away.",
        remember=["∫ₐ^∞ f(x) dx = lim (t → ∞) ∫ₐᵗ f(x) dx. Keep writing the limit until t is gone.", "∫₁^∞ 1/xᵖ dx converges for p > 1 and diverges for p ≤ 1.", "Type II: if f goes to ±∞ at an end (1/√x at 0), stop at t and let t go to that end. If it happens inside, split there."],
        trap="Putting ∞ in like a number. ∞ − ∞ is not 0: combine first, then take the limit.",
        check=("Do these converge? Give the value if they do.  a) ∫₁^∞ 1/(x + 2)² dx  b) ∫₁^∞ 1/(x + 2) dx", "a) lim [−1/(x + 2)]₁ᵗ = lim (−1/(t + 2) + 1/3) = **1/3**, converges.  b) lim (ln(t + 2) − ln 3) = ∞, **diverges**."))
V.save()
