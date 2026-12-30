import math
from dsl import *
V = Video("calc-I5", topic="I5", title="Numerical integration", next="Next: improper integrals", poster=3)
H = [1/(1+k/4) for k in range(5)]; h = .25
sT = H[0]+2*sum(H[1:4])+H[4]; sS = H[0]+4*H[1]+2*H[2]+4*H[3]+H[4]
assert [f"{q:.4f}" for q in H] == ["1.0000", "0.8000", "0.6667", "0.5714", "0.5000"]
assert f"{sT:.3f} {sT*h/2:.4f}" == "5.576 0.6970" and f"{sS:.3f} {sS*h/3:.4f}" == "8.319 0.6933" and f"{math.log(2):.4f}" == "0.6931"
assert h/2*10 == 1.25 and h/2*8 == 1
R = [math.sqrt(k) for k in range(5)]
assert f"{(R[0]+2*sum(R[1:4])+R[4])/2:.3f} {(R[0]+4*R[1]+2*R[2]+4*R[3]+R[4])/3:.3f}" == "5.146 5.252"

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
V.line("Or bend the top. Simpson's rule puts a parabola through three points, so it always needs two strips together. It hugs the curve much better.",
       r"*Simpson's rule*: a parabola through 3 points, over 2 strips",
       (0, rm("t0", "t1")), (.2, add("s", "poly", pts=strip(para, 0, 1, 32), color=3)), (.4, hl("d0", dur=1)), (.44, hl("d1", dur=1)), (.48, hl("d2", dur=1)), (.88, pip("nod")), gap=.9)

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

V.line("Use it for one over x, from one to two, with four strips. The width is one divided by four: zero point two five. Then the five heights.",
       r"$\int_1^2\frac1x\,dx$ with $n=4$: $\Delta x=\frac{2-1}{4}=$ *0.25*",
       (0, clear()), (.05, add("t", "table", rows=[["$x$", "1", "1.25", "1.5", "1.75", "2"], ["height $1/x$", "1", "0.8", "0.6667", "0.5714", "0.5"], ["trapezoid", "1", "2", "2", "2", "1"], ["Simpson", "1", "4", "2", "4", "1"]], x=235, y=250, size=56, rowh=92, colw=[350, 220, 220, 220, 220, 220], n=1)), (.72, set_("t", n=2)), (.76, hl("t", row=1, dur=2)),
       head=("The example", "One table, two rules"))
V.line("Trapezoid: one, two, two, two, one. Height times count, add it all: five point five seven six. Times half the width. Zero point six nine seven.",
       r"*Trapezoid*: half the width × the sum $\approx$ *0.6970*",
       (.02, set_("t", n=3)), (.4, add("T", "tex", tex=r"T_4=\frac{0.25}{2}\cdot 5.576\approx \cssId{r}{0.6970}", x=235, y=745, size=76)), (.88, hl("T", part="r", dur=2)), gap=.8)
V.line("Simpson: one parabola counts its three points one, four, one. Where two parabolas meet, one plus one makes two. So: one, four, two, four, one.",
       r"1, 4, 1 and 1, 4, 1 together: *1, 4, 2, 4, 1*",
       (.0, rm("T")), (.03, add("p1", "tiles", cells=["1", "4", "1"], x=653, y=650, cell=84, gap=136, size=56)), (.45, add("p2", "tiles", cells=["1", "4", "1"], x=1093, y=750, cell=84, gap=136, size=56)), (.55, hl("p1", cells=[2], dur=2)), (.55, hl("p2", cells=[0], dur=2)), (.72, set_("t", n=4)), (.8, hl("t", row=3, dur=2)))
V.line("The sum is eight point three one nine. Times a third of the width: zero point six nine three three. The true value is zero point six nine three one. So close.",
       r"*Simpson*: a third of the width × the sum $\approx$ *0.6933*",
       (0, rm("p1", "p2")), (.05, add("S", "tex", tex=r"S_4=\frac{0.25}{3}\cdot 8.319\approx \cssId{r}{0.6933}", x=235, y=745, size=76)), (.5, hl("S", part="r", dur=1.6)), (.68, add("tr", "text", text=r"true: $\ln 2\approx 0.6931$", x=1230, y=735, size=52, color=3)), (.9, pip("cheer")), gap=1)

Q, S0, S1 = 480, 330, 810                            # a flat line: four strips, height 1, width 1
V.line("The usual mistake: you double the ends too. Test it on a flat line at height one, over a width of one. The area is one.",
       r"Test: a flat line, *area 1*",
       (0, clear()), (.3, add("fl", "poly", pts=[[S0, S1], [S0+Q, S1], [S0+Q, S1-Q+20], [S0, S1-Q+20]], color=0)), (.32, add("fa", "text", text="area 1", x=S0+Q/2, y=872, size=52, align="center")), *[(.36+.02*k, add(f"v{k}", "line", pts=[[S0+Q*k/4, S1], [S0+Q*k/4, S1-Q+20]], color=0, width=3)) for k in (1, 2, 3)],
       *[(.62+.03*k, add(f"m{k}", "text", text="2", x=S0+Q*k/4, y=S1-Q-10, size=68, align="center", color=4 if k in (0, 4) else "cyan")) for k in range(5)], (.86, pip("think")),
       head=("Watch out", "The ends count once", 4))
V.line("With all of them doubled, you count ten. Times half the width, that's one point two five. Too much. Ends once: eight times zero point one two five is exactly one.",
       r"$10\cdot 0.125=1.25$ is wrong, $8\cdot 0.125=$ *1* is right",
       (.2, add("b", "tex", tex=r"10\cdot 0.125=1.25", x=960, y=480, size=88)), (.5, cross("b")), (.52, pip("worried")), (.58, set_("m0", text="1", color=2)), (.6, set_("m4", text="1", color=2)), (.68, add("g", "tex", tex=r"8\cdot 0.125=1", x=960, y=660, size=88, color=3)), (.9, pip("nod")))
V.line("In the exam, make the table first: x, height, count. Ends once. And for Simpson, check that the number of strips is even.",
       r"Table first. *Ends once.* Simpson: $n$ must be *even*.",
       (0, clear()), (.12, add("a1", "text", text=r"1.  table: $x$, height, count", x=330, y=400, size=78)), (.45, add("a2", "text", text="2.  the ends count once", x=330, y=550, size=78)), (.7, add("a3", "text", text=r"3.  Simpson: $n$ even", x=330, y=700, size=78)), (.9, pip("cheer")),
       head=("Remember", "Table, count, multiply", 3))
V.notes(understand="If you can't find an antiderivative, replace the curve by simple shapes: rectangles, trapezoids or parabolas. You only need the heights at a few points.",
        remember=["Trapezoid: Tₙ = (Δx/2)·[f(x₀) + 2f(x₁) + … + 2f(xₙ₋₁) + f(xₙ)], with Δx = (b − a)/n.", "Simpson (n even): Sₙ = (Δx/3)·[f(x₀) + 4f(x₁) + 2f(x₂) + 4f(x₃) + … + 4f(xₙ₋₁) + f(xₙ)].", "Midpoint: Mₙ = Δx·[sum of the heights in the middle of each strip]. No extra factors."],
        trap="Doubling the two end values, or using Simpson with an odd number of strips.",
        check=("Estimate ∫₀⁴ √x dx with n = 4: first the trapezoidal rule, then Simpson's rule (3 decimals).", "Δx = 1, heights 0, 1, 1.4142, 1.7321, 2. T₄ = ½·(0 + 2 + 2.8284 + 3.4641 + 2) ≈ **5.146**. S₄ = ⅓·(0 + 4 + 2.8284 + 6.9282 + 2) ≈ **5.252**. (Exact: 16/3 ≈ 5.333.)"))
V.save()
