import sympy as sp
from dsl import *
V = Video("calc-I3", topic="I3", title="The definite integral", next="Next: the Fundamental Theorem", poster=6)
R = [30, 28, 25, 22, 24, 27]
assert 60/12 == 5 and 12*30 == 360 and 12*sum(R[:5]) == 1548 and 12*sum(R[1:]) == 1512
S = lambda n: sum((k/n)**2 for k in range(1, n+1))/n                    # right ends, x^2 on [0, 1]
assert (1/16, 1/4, 9/16, 1) == tuple((k/4)**2 for k in range(1, 5)) and S(4) == .46875
assert [f"{S(n):.3f}" for n in (4, 10, 100, 1000)] == ["0.469", "0.385", "0.338", "0.334"]
x = sp.symbols("x"); assert sp.integrate(x**2, (x, 0, 1)) == sp.Rational(1, 3)
assert sp.integrate(x-1, (x, 0, 1)) == -sp.Rational(1, 2) and sp.integrate(x-1, (x, 1, 3)) == 2 and sp.integrate(x-1, (x, 0, 3)) == sp.Rational(3, 2)
assert .5*sum(2*q for q in (.5, 1, 1.5, 2)) == 5
X, Y, U, W = 250, 790, 170, 14.5                     # one step = 12 s, one ft/s
T = lambda k: X+U*k
zero = lambda s: 0
bar = lambda k, h, c, i: add(i, "poly", pts=[[T(k), Y], [T(k+1), Y], [T(k+1), Y-W*h], [T(k), Y-W*h]], color=c, fill=.4)
A, B, P, Q = 250, 800, 900, 470                      # x^2 on [0, 1]
sq = lambda s: s*s
def rects(n, c=0): return [add(f"b{n}_{k}", "poly", pts=[[A+P*k/n, B], [A+P*(k+1)/n, B], [A+P*(k+1)/n, B-Q*sq((k+1)/n)], [A+P*k/n, B-Q*sq((k+1)/n)]], color=c, fill=.4) for k in range(n)]
ids = lambda n: [f"b{n}_{k}" for k in range(n)]

V.line("You drive for one minute. Every twelve seconds you read your speed, in feet per second. How far did you drive?",
       r"Six speeds in one minute. *How far?*",
       (0, add("ax", "line", pts=[[X, 335], [X, Y], [T(5)+60, Y]], color="dim", width=5)), (.03, pip("wave")), *[(.05, add(f"t{k}", "text", text=str(12*k), x=T(k), y=850, size=46, align="center", color="dim")) for k in range(6)], (.06, add("sec", "text", text="seconds", x=T(5)+70, y=850, size=46, color="dim")),
       *[(.3+.07*k, add(f"p{k}", "shape", x=T(k), y=Y-W*r, r=13, fill=1, color="yellow", over=True)) for k, r in enumerate(R)], *[(.32+.07*k, add(f"v{k}", "text", text=str(r), x=T(k)+(26 if k == 0 else 0), y=Y-W*max(R[max(k-1, 0):k+2])-24, size=52, align="center", color="yellow")) for k, r in enumerate(R)],
       head=("The question", "How far did you drive?"))
V.line("In twelve seconds the speed hardly changes. So take thirty feet per second, times twelve seconds: three hundred and sixty feet. That's a rectangle.",
       r"Speed × time $=30\cdot12=$ *360 feet*: a rectangle",
       (.42, bar(0, 30, 0, "l0")), (.88, hl("l0", dur=1.6)), (.7, pip("nod")))
V.line("You do that for each piece, with the speed at its start. The sum is one thousand five hundred and forty-eight feet.",
       r"Speed at the *start* of each piece: *1548 feet*",
       *[(.1+.06*k, bar(k, R[k], 0, f"l{k}")) for k in range(1, 5)], (.62, add("s1", "text", text="start:  1548", x=1330, y=430, size=72, color=0)))
V.line("Pip takes the speed at the end of each piece. He gets one thousand five hundred and twelve. Place your bet: who is right?",
       r"Speed at the *end* of each piece: *1512 feet*",
       (.04, rm(*[f"l{k}" for k in range(5)])), *[(.1+.05*k, bar(k, R[k+1], 2, f"e{k}")) for k in range(5)], (.5, add("s2", "text", text="end:  1512", x=1330, y=540, size=72, color=2)), (.85, pip("think")), gap=.9)

V.line("Nobody. Inside twelve seconds the speed still changes, and a flat rectangle can't see that. So make the pieces shorter.",
       r"Both are only close. Make the pieces *shorter*",
       (0, clear()), (.05, add("ax", "line", pts=[[A, 300], [A, B], [A+P+90, B]], color="dim", width=5)), (.08, add("c", "line", pts=curve(sq, 0, 1.03, A, B, P, Q), color="yellow", width=8, over=True)), (.1, add("cl", "tex", tex="x^2", x=1010, y=310, size=80, color="yellow")), *[(.35+.02*k, r) for k, r in enumerate(rects(4))], (.9, pip("point")),
       (.05, add("n0", "text", text="0", x=A, y=860, size=46, align="center", color="dim")), (.05, add("n1", "text", text="1", x=A+P, y=860, size=46, align="center", color="dim")),
       head=("The idea", "Thinner rectangles"))
V.line("Look what happens. Four rectangles stick out a lot. Ten stick out less. With thirty, the steps almost melt into the curve. The sum becomes the area.",
       r"More rectangles: the sum becomes the *area*",
       (.26, hl("c", dur=1)), (.3, rm(*ids(4))), *[(.31, r) for r in rects(10, 1)], (.52, rm(*ids(10))), *[(.53, r) for r in rects(30, 3)], (.85, pip("wow")), gap=.8)

V.line("Now with letters. Height, f of x, times width, delta x. Add them all. Then let the number of rectangles go to infinity. That limit is the definite integral.",
       r"The *definite integral* is the limit of the sums",
       (0, clear()), (.06, add("r", "tex", tex=r"\int_a^b \cssId{f}{f(x)}\,\cssId{d}{dx}=\lim_{n\to\infty}\sum_{i=1}^{n}\cssId{h}{f(x_i)}\,\cssId{w}{\Delta x}", x=880, y=500, size=104, align="center")), (.12, hl("r", part="h", dur=1.6)), (.27, hl("r", part="w", dur=1.6)), (.5, pip("point")), (.9, hl("r", part="f", dur=2)),
       head=("The rule", "A sum with a limit"))
V.line("Delta x is the whole width, cut into n equal pieces: b minus a, over n. And the integral sign is just a long S, for sum.",
       r"$\Delta x=\dfrac{b-a}{n}$, and $\int$ is a long *S* for sum",
       (.15, add("dx", "tex", tex=r"\Delta x=\frac{b-a}{n}", x=560, y=790, size=92, align="center", color="cyan")), (.75, add("ss", "text", text=r"$\int$  =  sum", x=1230, y=780, size=80, align="center", color=2)), (.88, pip("nod")))

V.line("Try it on x squared, from zero to one, with four rectangles. The width is a quarter. The right ends are one, two, three and four quarters.",
       r"$n=4$: width *$\frac14$*, heights at the right ends",
       (0, clear()), (.05, add("t", "table", rows=[["right end $x$", r"$\frac14$", r"$\frac24$", r"$\frac34$", "$1$"], ["height $x^2$", r"$\frac1{16}$", r"$\frac4{16}$", r"$\frac9{16}$", r"$\frac{16}{16}$"]], x=150, y=250, size=60, rowh=130, colw=[440, 250, 250, 250, 250], n=1)), (.6, hl("t", row=0, dur=2)), (.8, pip("write")),
       head=("The example", "The area under x squared"))
V.line("Square them: those are the heights. They add up to thirty sixteenths. Times a quarter: zero point four six nine.",
       r"$\frac14\cdot\frac{30}{16}\approx$ *0.469*",
       (.05, set_("t", n=2)), (.5, add("s", "tex", tex=r"\frac14\cdot\frac{1+4+9+16}{16}=\frac{30}{64}\approx0.469", x=150, y=680, size=84)), (.85, hl("s", dur=1.6)))
V.line("Ten rectangles give zero point three eight five. A hundred: zero point three three eight. A thousand: zero point three three four. It settles at one third.",
       r"$\int_0^1x^2\,dx=$ *$\frac13$*",
       (0, clear()), (.03, add("q", "table", rows=[["$n$", "4", "10", "100", "1000"], ["sum", "0.469", "0.385", "0.338", "0.334"]], x=200, y=300, size=64, rowh=120, colw=[230, 290, 290, 290, 290])), (.2, hl("q", col=2, dur=1.2)), (.42, hl("q", col=3, dur=1.2)), (.66, hl("q", col=4, dur=1.2)), (.86, add("a", "tex", tex=r"\int_0^1x^2\,dx=\frac13", x=900, y=730, size=110, align="center", color=3)), (.92, pip("cheer")), gap=1)

V.line("One trap. Take x minus one, from zero to three. Below the axis the heights are negative. So this part counts minus.",
       r"Below the axis counts *minus*",
       (0, clear()), (.05, add("ax", "line", pts=[[300, 610], [1130, 610]], color="dim", width=5)), (.1, add("g", "line", pts=curve(lambda s: s-1, 0, 3.1, 330, 610, 240, 150), color=0, width=8, over=True)), (.12, add("gl", "tex", tex="x-1", x=830, y=340, size=72, color=0)), (.4, add("m", "poly", pts=[[330, 610], [330, 760], [570, 610]], color=4, fill=.5)), (.75, add("ml", "tex", tex=r"-\frac12", x=440, y=800, size=80, color=4)), (.8, pip("worried")),
       *[(.2, add(f"k{k}", "text", text=str(k), x=330+240*k, y=(590 if k == 0 else 672), size=46, align="center", color="dim")) for k in (0, 1, 3)],
       head=("Watch out", "Area below the axis", 4))
V.line("Minus one half, plus two: the integral is one and a half. It's the net area.",
       r"$-\frac12+2=$ *$\frac32$*: the *net area*",
       (.15, add("pl", "poly", pts=[[570, 610], [1050, 610], [1050, 310]], color=3, fill=.5, label="$+2$", size=72)), (.45, add("n", "tex", tex=r"\int_0^3(x-1)\,dx=\frac32", x=1200, y=500, size=76)), (.8, pip("nod")), gap=.8)
V.line("So: cut into pieces, add height times width, make the pieces thinner. And below the axis, count minus.",
       r"*Cut, add, make it thinner*. Below the axis: minus",
       (0, clear()), (.05, add("a1", "text", text=r"1.  cut: $\Delta x=\frac{b-a}{n}$", x=380, y=370, size=76)), (.2, add("a2", "text", text=r"2.  add height × width", x=380, y=510, size=76)), (.42, add("a3", "text", text=r"3.  let $n\to\infty$: the integral", x=380, y=650, size=76)), (.68, add("a4", "text", text="Below the axis counts minus.", x=380, y=790, size=64, color="cyan")), (.9, pip("cheer")),
       head=("Remember", "Cut, add, make it thinner", 3))
V.notes(understand="A definite integral is a sum of very many thin rectangles, each one height times width. If the height is a speed, the sum is the distance.",
        remember=["Δx = (b − a)/n. Right ends: xᵢ = a + i·Δx.", "∫ₐᵇ f(x) dx = lim Σ f(xᵢ)Δx for n → ∞.", "f goes up: left ends give too little, right ends too much. f goes down: the other way."],
        trap="Counting the area below the axis as plus. The integral is a net area, so that part counts minus.",
        check=("Estimate ∫₀² 2x dx with four rectangles and right ends. Is it too big or too small?", "Δx = 1/2, right ends 0.5, 1, 1.5, 2, heights 1, 2, 3, 4. Sum: ½ · 10 = **5**. Too big, because 2x goes up. The exact value is the triangle, 4."))
V.save()
