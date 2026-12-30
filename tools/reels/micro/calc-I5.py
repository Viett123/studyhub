import math
from dsl import *
V = Video("calc-I5", topic="I5", title="Numerical integration", next="Next: improper integrals", poster=3)
H = [1/(1+k/4) for k in range(5)]; h = .25
sT = H[0]+2*sum(H[1:4])+H[4]; sS = 0
assert [f"{q:.4f}" for q in H] == ["1.0000", "0.8000", "0.6667", "0.5714", "0.5000"]
assert f"{sT:.3f} {sT*h/2:.4f}" == "5.576 0.6970" and f"{math.log(2):.4f}" == "0.6931"
MX = [1.125, 1.375, 1.625, 1.875]; M = [1/x for x in MX]                      # the final asks for midpoint and trapezoid, not for Simpson
assert [f"{q:.4f}" for q in M] == ["0.8889", "0.7273", "0.6154", "0.5333"] and f"{sum(M):.3f} {sum(M)*h:.4f}" == "2.765 0.6912"
assert h/2*10 == 1.25 and h/2*8 == 1
R = [math.sqrt(k) for k in range(5)]
assert f"{(R[0]+2*sum(R[1:4])+R[4])/2:.3f} {sum(math.sqrt(k+.5) for k in range(4)):.3f}" == "5.146 5.384"

e = lambda s: math.exp(s*s)
X, Y, U, W = 480, 800, 860, 188                    # e^(x^2) on [0, 1]
zero = lambda s: 0
def para(s):                                        # the parabola through (0, f), (1/2, f), (1, f)
    a, b, c = e(0), e(.5), e(1); return a*(1-s)*(1-2*s)+4*b*s*(1-s)+c*s*(2*s-1)
assert abs(para(0)-e(0))+abs(para(.5)-e(.5))+abs(para(1)-e(1)) < 1e-9
chord = lambda k: (lambda s: e(k/2)+(e((k+1)/2)-e(k/2))*(s-k/2)*2)
strip = lambda f, a, b, n=1: area(f, zero, a, b, X, Y, U, W, n=n)
dots = [(.0, add(f"d{k}", "pt", at=[X+U*k/2, Y-W*e(k/2)], r=13)) for k in range(3)]

V.line("You want the area under e to the x squared, from zero to one. But no formula you know has this derivative. End minus start is not possible.",
       r"There is *no formula* for an antiderivative of $e^{x^2}$",
       (0, add("p", "plane", x=X, y=Y, unit=100, xr=[-.3, 10], yr=[-.3, 5.3], grid=False, ticks=False, axes=False)), (.03, pip("wave")), (.08, add("c", "line", pts=curve(e, 0, 1, X, Y, U, W), color=0, width=8)), (.12, add("cl", "text", text="$e^{x^2}$", x=1390, y=330, size=80, color=0)),
       (.3, add("x0", "text", text="0", x=X, y=856, size=46, align="center", color="dim")), (.33, add("x1", "text", text="1", x=X+U, y=856, size=46, align="center", color="dim")), (.35, add("a", "poly", pts=strip(e, 0, 1, 32), color=0)), (.9, pip("worried")),
       head=("The question", "No antiderivative. What now?"))
V.line("So swap the curve for shapes you can add. Cut the area into strips of equal width. The easiest shape: a rectangle, as high as the curve in the middle of the strip.",
       r"*Midpoint rule*: rectangles, as high as the curve in the middle",
       (0, rm("a")), (.3, add("cut", "line", pts=[[X+U/2, Y], [X+U/2, Y-W*e(.5)]], color="dim", width=5)), (.55, add("r0", "poly", pts=strip(lambda s: e(.25), 0, .5), color=2)), (.62, add("r1", "poly", pts=strip(lambda s: e(.75), .5, 1), color=2)), (.82, add("m0", "pt", at=[X+U*.25, Y-W*e(.25)], r=13)), (.86, add("m1", "pt", at=[X+U*.75, Y-W*e(.75)], r=13)), (.9, pip("point")),
       head=("The idea", "Swap the curve for easy shapes"))
V.line("Or join points on the curve with straight lines. Each strip is now a trapezoid. Its area is the width, times the average of its two sides.",
       r"*Trapezoidal rule*: width × average of the two sides",
       (0, rm("r0", "r1", "m0", "m1")), *[(.04+.03*i, d[1]) for i, d in enumerate(dots)], (.2, add("t0", "poly", pts=strip(chord(0), 0, .5), color=1)), (.28, add("t1", "poly", pts=strip(chord(1), .5, 1), color=1)), (.7, hl("t1", dur=2)))
V.line("A parabola on top would hug the curve even better. That's Simpson's rule. But your final only asks for the first two, so we stay with them.",
       r"On the final: *midpoint* and *trapezoidal*. Simpson is extra.",
       (0, rm("t0", "t1")), (.1, add("s", "poly", pts=strip(para, 0, 1, 32), color=3)), (.5, rm("s")), (.52, add("t0", "poly", pts=strip(chord(0), 0, .5), color=1)), (.55, add("t1", "poly", pts=strip(chord(1), .5, 1), color=1)), (.7, pip("nod")), gap=.9)

A, B, K = 330, 760, 1100                             # the strips of 1/x: x = 1 at pixel A, 1.25 is K/4 further
Z = 380
top = lambda k: [A+K*k/4, B-Z*H[k]]
bot = lambda k: [A+K*k/4, B]
V.line("Four trapezoids. Every inner side belongs to two strips, so it counts twice. The two ends belong to only one, so they count once.",
       r"Inner heights count *twice*, the two ends *once*",
       (0, clear()), (.02, add("ax", "line", pts=[[A-40, B], [A+K+50, B]], color="dim", width=4)), *[(.05+.03*k, add(f"z{k}", "poly", pts=[bot(k), top(k), top(k+1), bot(k+1)], color=[1, 0][k % 2])) for k in range(4)],
       *[(.05+.03*k, add(f"xl{k}", "text", text=s, x=A+K*k/4, y=B+62, size=46, align="center", color="dim")) for k, s in enumerate(["1", "1.25", "1.5", "1.75", "2"])],
       *[(.3+.06*k, add(f"n{k}", "text", text="2", x=top(k)[0], y=top(k)[1]-34, size=76, align="center", color="cyan")) for k in (1, 2, 3)],
       (.72, add("n0", "text", text="1", x=top(0)[0], y=top(0)[1]-34, size=76, align="center", color=2)), (.8, add("n4", "text", text="1", x=top(4)[0], y=top(4)[1]-34, size=76, align="center", color=2)), (.85, pip("point", look=[1400, 520])),
       head=("The rule", "Who counts twice?"))

V.line("Use both for one over x, from one to two, with four strips. The width is one divided by four: zero point two five. First the trapezoids: they need the five heights.",
       r"$\int_1^2\frac1x\,dx$ with $n=4$: $\Delta x=\frac{2-1}{4}=$ *0.25*",
       (0, clear()), (.05, add("t", "table", rows=[["$x$", "1", "1.25", "1.5", "1.75", "2"], ["height $1/x$", "1", "0.8", "0.6667", "0.5714", "0.5"], ["count", "1", "2", "2", "2", "1"]], x=235, y=260, size=60, rowh=106, colw=[350, 220, 220, 220, 220, 220], n=1)), (.78, set_("t", n=2)), (.82, hl("t", row=1, dur=2)),
       head=("The example", "One integral, two rules"))
V.line("The counts are one, two, two, two, one. Height times count, add it all: five point five seven six. Times half the width. Zero point six nine seven.",
       r"*Trapezoid*: half the width × the sum $\approx$ *0.6970*",
       (.02, set_("t", n=3)), (.4, add("T", "tex", tex=r"T_4=\frac{0.25}{2}\cdot 5.576\approx \cssId{r}{0.6970}", x=235, y=710, size=80)), (.88, hl("T", part="r", dur=2)), gap=.8)
V.line("Now the midpoint rule. It needs the middle of each strip. One point one two five, one point three seven five, and so on. Four strips, so four middles.",
       r"*Midpoint*: go to the *middle* of each strip",
       (0, clear()), (.12, add("m", "table", rows=[["middle $x$", "1.125", "1.375", "1.625", "1.875"], ["height $1/x$", "0.8889", "0.7273", "0.6154", "0.5333"]], x=235, y=260, size=60, rowh=106, colw=[350, 270, 270, 270, 270], n=1)), (.3, hl("m", row=0, dur=2)), (.75, set_("m", n=2)), (.8, pip("point")))
V.line("No doubling here. Add the four heights: two point seven six five. Times the whole width: zero point six nine one two.",
       r"*Midpoint*: the whole width × the sum $\approx$ *0.6912*",
       (.2, add("S", "tex", tex=r"M_4=0.25\cdot 2.765\approx \cssId{r}{0.6912}", x=235, y=600, size=80)), (.7, hl("S", part="r", dur=2)))
V.line("The true value is zero point six nine three one. This curve bends like a bowl. So the trapezoids are a bit too big, and the midpoint is a bit too small.",
       r"True: $\ln2\approx0.6931$, *between* the two",
       (.05, rm("S")), (.08, add("v", "table", rows=[["midpoint", "true", "trapezoid"], ["0.6912", "0.6931", "0.6970"]], x=510, y=570, size=60, rowh=106, colw=[300, 300, 300])), (.5, set_("v", mark=[[1, 1]], color=3)), (.9, pip("cheer")), gap=1)

Q, S0, S1 = 480, 330, 810                            # a flat line: four strips, height 1, width 1
V.line("The usual mistake: you double the ends too. Test it on a flat line at height one, over a width of one. The area is one.",
       r"Test: a flat line, *area 1*",
       (0, clear()), (.3, add("fl", "poly", pts=[[S0, S1], [S0+Q, S1], [S0+Q, S1-Q+20], [S0, S1-Q+20]], color=0)), (.32, add("fa", "text", text="area 1", x=S0+Q/2, y=872, size=52, align="center")), *[(.36+.02*k, add(f"v{k}", "line", pts=[[S0+Q*k/4, S1], [S0+Q*k/4, S1-Q+20]], color=0, width=3)) for k in (1, 2, 3)],
       *[(.62+.03*k, add(f"m{k}", "text", text="2", x=S0+Q*k/4, y=S1-Q-10, size=68, align="center", color=4 if k in (0, 4) else "cyan")) for k in range(5)], (.86, pip("think")),
       head=("Watch out", "The ends count once", 4))
V.line("With all of them doubled, you count ten. Times half the width, that's one point two five. Too much. Ends once: eight times zero point one two five is exactly one.",
       r"$10\cdot 0.125=1.25$ is wrong, $8\cdot 0.125=$ *1* is right",
       (.2, add("b", "tex", tex=r"10\cdot 0.125=1.25", x=960, y=480, size=88)), (.5, cross("b")), (.52, pip("worried")), (.58, set_("m0", text="1", color=2)), (.6, set_("m4", text="1", color=2)), (.68, add("g", "tex", tex=r"8\cdot 0.125=1", x=960, y=660, size=88, color=3)), (.9, pip("nod")))
V.line("So make a table first. Trapezoid: the ends count once, the rest twice, times half the width. Midpoint: only the middles, each one once, times the whole width.",
       r"Trapezoid: *half* the width. Midpoint: the *whole* width.",
       (0, clear()), (.05, add("a1", "text", text=r"1.  make a table: $x$ and height", x=300, y=370, size=72)), (.2, add("a2", "tex", tex=r"T_n=\frac{\Delta x}{2}\,(1,\,2,\,2,\ldots,2,\,1)", x=300, y=550, size=84, color=1)), (.62, add("a3", "tex", tex=r"M_n=\Delta x\,(\text{all the middles})", x=300, y=730, size=84, color=2)), (.9, pip("cheer")),
       head=("Remember", "Table, count, multiply", 3))
V.notes(understand="If you can't find an antiderivative, replace the curve by simple shapes: rectangles or trapezoids. You only need the heights at a few points.",
        remember=["Trapezoid: Tₙ = (Δx/2)·[f(x₀) + 2f(x₁) + … + 2f(xₙ₋₁) + f(xₙ)], with Δx = (b − a)/n.", "Midpoint: Mₙ = Δx·[sum of the heights in the middle of each strip]. No extra factors.", "Bowl (f″ > 0): Tₙ is too big and Mₙ too small. The final asks for these two rules, not for Simpson's."],
        trap="Doubling the two end values, or using the ends of the strips in the midpoint rule.",
        check=("Estimate ∫₀⁴ √x dx with n = 4: first the trapezoidal rule, then the midpoint rule (3 decimals).", "Δx = 1. T₄ = ½·(0 + 2 + 2.8284 + 3.4641 + 2) ≈ **5.146**. Middles 0.5, 1.5, 2.5, 3.5: M₄ = 0.7071 + 1.2247 + 1.5811 + 1.8708 ≈ **5.384**. (Exact: 16/3 ≈ 5.333.)"))
V.save()
