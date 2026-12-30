import sympy as sp
from dsl import *
V = Video("calc-G1", topic="G1", title="Area between curves", next="Next: volumes by slicing", poster=3)
x = sp.symbols("x")
lo, hi = x**2, 4*x-x**2
assert sp.solve(lo-hi, x) == [0, 2] and sp.integrate(lo-hi, (x, 0, 2)) == -sp.Rational(8, 3) and sp.integrate(hi-lo, (x, 0, 2)) == sp.Rational(8, 3)
assert hi.subs(x, 1) == 3 and lo.subs(x, 1) == 1 and sp.expand(hi-lo) == 4*x-2*x**2
assert sp.integrate(hi-lo, x) == -2*x**3/3+2*x**2 and 2*2**2 == 8 and sp.Rational(2*8, 3) == sp.Rational(16, 3)
q = sp.Rational(1, 4)
assert sp.integrate(x-x**3, (x, -1, 1)) == 0 and sp.integrate(x**3-x, (x, -1, 0)) == q == sp.integrate(x-x**3, (x, 0, 1))
assert sp.solve(x**2-2*x-x, x) == [0, 3] and sp.integrate(x-(x**2-2*x), (x, 0, 3)) == sp.Rational(9, 2)
X, Y, U, W = 250, 800, 290, 122
F = lambda s: 4*s-s*s
G = lambda s: s*s
flat = lambda p: [c for r in p for c in r]
def strip(s, w=.1, m=None): return [[X+U*(s-w/2), Y-W*G(s)], [X+U*(s+w/2), Y-W*G(s)], [X+U*(s+w/2), Y-W*F(s)], [X+U*(s-w/2), Y-W*F(s)]]
board = [(0, add("p", "plane", x=X, y=Y, unit=100, xr=[-.3, 6.7], yr=[-.3, 5], grid=False, ticks=False, axes=False)), (.02, add("cf", "line", pts=curve(F, 0, 2.12, X, Y, U, W), color=0, width=8)), (.04, add("cg", "line", pts=curve(G, 0, 2.08, X, Y, U, W), color=2, width=8)),
         (.05, add("lf", "tex", tex="4x-x^2", x=268, y=345, size=66, color=0)), (.05, add("lg", "tex", tex="x^2", x=700, y=700, size=66, color=2))]
R = 1010

V.line("How big is the area between these two curves? Pip integrates the first curve minus the second, and gets minus eight thirds. But an area can't be negative.",
       r"$-\frac83$? An area is *never negative*",
       *board, (.03, pip("wave")), (.2, add("a", "poly", pts=area(F, G, 0, 2, X, Y, U, W), color=1)), (.42, add("n", "tex", tex=r"\int_0^2\!\big(x^2-(4x-x^2)\big)dx", x=R, y=450, size=64)), (.65, add("n2", "tex", tex=r"=-\frac83", x=R, y=640, size=96, color=4)), (.9, pip("worried")),
       head=("The question", "A negative area?"))
V.line("Look at one thin strip. How tall is it? At x equals one the upper curve is at three, the lower one at one. Three minus one: the strip is two tall.",
       r"Strip height = *top − bottom* = $3-1=2$",
       (0, rm("n", "n2")), (.05, add("s", "poly", pts=strip(1), color="yellow", fill=.6)), (.3, add("d1", "pt", at=[X+U, Y-W*3], label="3", size=56, lx=-52, ly=-14)), (.45, add("d2", "pt", at=[X+U, Y-W], label="1", size=56, lx=30, ly=40)), (.6, add("h", "tex", tex=r"\text{height}=3-1=2", x=R, y=480, size=80, color="yellow")), (.85, pip("point", look=[1100, 500])),
       head=("The idea", "One thin strip"))
V.line("Pip took one minus three, bottom minus top. That's minus two. Every strip gets a minus like that, so the whole sum came out negative.",
       r"Bottom − top gives $1-3=-2$, so a *minus* everywhere", (.1, add("b", "tex", tex=r"1-3=-2", x=R, y=640, size=80)), (.55, cross("b")), (.6, pip("worried")))
V.line("So the strip has the height top minus bottom, and a tiny width. Let it run from the left end to the right end and add everything. That's the integral.",
       r"Add all strips from left to right: *the integral*",
       (0, rm("h", "b", "d1", "d2")), (.3, set_("s", flat=flat(strip(.25)))), (.42, set_("s", flat=flat(strip(.7)))), (.52, set_("s", flat=flat(strip(1.2)))), (.62, set_("s", flat=flat(strip(1.7)))), (.7, add("r", "tex", tex=r"A=\int_a^b\!(\text{top}-\text{bottom})\,dx", x=R-30, y=540, size=66)), (.88, hl("r", dur=2)),
       head=("The rule", "Top minus bottom"))

V.line("Now properly. Step one: where do the curves meet? The strip has height zero there, so the region starts and ends there. Set them equal.",
       r"Step 1: *where do they meet?* $x^2=4x-x^2$",
       (0, rm("r", "s")), (.25, add("m0", "pt", at=[X, Y], r=15)), (.3, add("m2", "pt", at=[X+2*U, Y-4*W], r=15)), (.35, hl("m0", dur=2)), (.4, hl("m2", dur=2)), (.85, add("e", "steps", lines=[r"x^2&=4x-x^2", r"2x^2-4x&=0", r"2x(x-2)&=0", r"x&=0\ \text{ or }\ x=2"], x=R+30, y=360, size=72, lh=.55)),
       head=("The example", "Meet, test, integrate"))
V.line("Bring everything to one side and factor. X is zero or two. Don't divide by x, or you lose the zero.",
       r"The region goes from $x=$ *0* to $x=$ *2*", (.1, set_("e", n=2)), (.3, set_("e", n=3)), (.48, set_("e", n=4)), (.6, hl("e", line=3, dur=2)), (.62, add("t0", "text", text="0", x=X, y=858, size=46, align="center", color="yellow")), (.66, add("t2", "text", text="2", x=X+2*U, y=858, size=46, align="center", color="yellow")))
V.line("Step two: who is on top? Test a number in between, like one. X squared gives one. Four x minus x squared gives three. So that's the top.",
       r"Step 2: test $x=1$: $1<3$, so *$4x-x^2$ is on top*",
       (0, rm("e")), (.2, add("s", "poly", pts=strip(1), color="yellow", fill=.6)), (.42, add("u1", "tex", tex=r"1^2=1", x=R+40, y=440, size=80, color=2)), (.6, add("u2", "tex", tex=r"4\cdot 1-1^2=3", x=R+40, y=600, size=80, color=0)), (.88, hl("cf", dur=2)))
V.line("Step three: integrate top minus bottom. That's four x minus two x squared. The antiderivative: two x squared, minus two thirds x cubed.",
       r"Step 3: top − bottom $=4x-2x^2$",
       (0, rm("u1", "u2")), (.05, add("i", "steps", lines=[r"A&=\int_0^2(4x-2x^2)\,dx", r"&=\Big[\,2x^2-\frac23x^3\Big]_0^2", r"&=8-\frac{16}{3}=\frac83"], x=R, y=360, size=66, lh=.65)), (.6, set_("i", n=2)))
V.line("At two: eight minus sixteen thirds. At zero there's nothing. Eight thirds, and this time it's positive.",
       r"$A=\frac{24}{3}-\frac{16}{3}=$ *$\frac83$*", (.1, set_("i", n=3)), (.55, hl("i", line=2, dur=2)), (.7, hl("a", dur=2)), (.8, pip("cheer")), gap=1)

X2, Y2, U2, W2 = 540, 540, 330, 205
c3 = lambda s: s**3
c1 = lambda s: s
V.line("One more trap. The curves x and x cubed meet three times: at minus one, zero and one. And at zero, they swap places.",
       r"At 0 they *swap*: another curve is on top",
       (0, clear()), (.05, add("p", "plane", x=X2, y=Y2, unit=100, xr=[-4, 4], yr=[-2.9, 2.5], grid=False, ticks=False, axes=False)), (.12, add("k1", "line", pts=curve(c1, -1.15, 1.15, X2, Y2, U2, W2), color=0, width=8)), (.16, add("k3", "line", pts=curve(c3, -1.1, 1.1, X2, Y2, U2, W2), color=2, width=8)), (.18, add("l1", "tex", tex="x", x=728, y=352, size=66, color=0)), (.2, add("l3", "tex", tex="x^3", x=800, y=490, size=66, color=2)),
       *[(.45+.1*i, add(f"q{i}", "pt", at=[X2+U2*s, Y2-W2*s], r=15)) for i, s in enumerate((-1, 0, 1))], (.85, hl("q1", dur=2)),
       head=("Watch out", "Curves that swap", 4))
V.line("One integral from minus one to one gives zero, but you can see area. The left part counts minus, the right part plus.",
       r"One integral gives *0*: the parts cancel", (.08, add("b", "tex", tex=r"\int_{-1}^{1}(x-x^3)\,dx=0", x=R, y=420, size=70)), (.38, cross("b")), (.42, pip("worried")), (.6, add("al", "poly", pts=area(c3, c1, -1, 0, X2, Y2, U2, W2), color=4, fill=.5)), (.82, add("ar", "poly", pts=area(c1, c3, 0, 1, X2, Y2, U2, W2), color=3, fill=.5)))
V.line("So split at zero, and take top minus bottom in each part. A quarter plus a quarter: one half.",
       r"Split at 0: $\frac14+\frac14=$ *$\frac12$*", (.05, add("sp", "line", pts=[[X2, 300], [X2, 780]], color="yellow", width=6, dash=True)), (.55, add("g", "tex", tex=r"\frac14+\frac14=\frac12", x=R+60, y=660, size=90, color=3)), (.85, pip("nod")), gap=.8)
V.line("So: find where they meet, test who is on top, integrate top minus bottom. If the answer is negative, you swapped them.",
       r"*Meet, test, top − bottom*. Negative? You swapped them.",
       (0, clear()), (.05, add("a1", "text", text="1.  where do they meet?", x=330, y=380, size=76)), (.28, add("a2", "text", text="2.  test: who is on top?", x=330, y=520, size=76)), (.45, add("a3", "text", text="3.  integrate top − bottom", x=330, y=660, size=76)), (.62, add("a4", "text", text="They cross inside? Split there.", x=330, y=800, size=60, color="cyan")), (.9, pip("cheer")),
       head=("Remember", "Meet, test, integrate", 3))
V.notes(understand="The region is made of thin upright strips. Each one is as tall as top minus bottom. The integral adds them all.",
        remember=["A = ∫ₐᵇ (top − bottom) dx, where a and b are the points where the curves meet.", "Test one number between a and b to see which curve is on top. Sketch it if you can.", "Curves cross inside? Split there. Curves given as x = …? Integrate right − left over y."],
        trap="Bottom minus top (a negative area), or one integral across a point where the curves swap.",
        check=("Find the area enclosed by y = x² − 2x and y = x.", "x² − 2x = x gives x(x − 3) = 0, so x = 0 and x = 3. Test x = 1: −1 and 1, so y = x is on top. A = ∫₀³ (3x − x²) dx = 27/2 − 9 = **9/2**. It doesn't matter that a part lies below the x-axis."))
V.save()
