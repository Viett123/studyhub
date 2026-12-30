import sympy as sp
from dsl import *
V = Video("calc-I4", topic="I4", title="The Fundamental Theorem", next="Next: numerical integration", poster=3)
t, x = sp.symbols("t x")
f, F = 2*t+1, t**2+t
assert sp.diff(F, t) == f and F.subs(t, 3) == 12 and F.subs(t, 1) == 2 and sp.integrate(f, (t, 1, 3)) == 10
assert (f.subs(t, 1)+f.subs(t, 3))/2*2 == 10 and f.subs(t, 2) == 5 and 4*3 == 12
assert sp.simplify(sp.diff(sp.integrate(sp.sin(t), (t, 1, x**2)), x)-sp.sin(x**2)*2*x) == 0
assert sp.diff(sp.integrate(1, (t, 0, x**2)), x) == 2*x
assert sp.integrate(6*t**2-2*t, (t, 1, 2)) == 11 and 6*x**2-2*x == sp.expand(sp.diff(2*x**3-x**2, x))
X, Y, U, W = 330, 800, 270, 72                     # origin, one minute, one litre per minute (pixels)
r = lambda s: 2*s+1
zero = lambda s: 0
px = lambda s: X+U*s
quad = lambda a, b: area(r, zero, a, b, X, Y, U, W, n=1)
flat = lambda p: [q for c in p for q in c]
axes = lambda at=0: [(at, add("p", "plane", x=X, y=Y, unit=W, xr=[-.4, 12.6], yr=[-.3, 7.3], grid=False, ticks=False, axes=False)),
                     (at+.01, add("lx", "text", text="minutes", x=1290, y=815, size=44, color="dim")), (at+.01, add("ly", "text", text="litres per minute", x=370, y=282, size=44, color="dim"))]
tick = lambda i, s: add(i, "text", text=str(s), x=px(s), y=856, size=46, align="center", color="dim")

V.line("A tap gives four litres every minute. After three minutes you have twelve litres. Look: that's the area of this rectangle.",
       r"4 litres a minute, 3 minutes: *12 litres*",
       *axes(), (.03, pip("wave")), (.1, add("c", "line", pts=[[X, Y-4*W], [px(3), Y-4*W]], color=0, width=8)), (.35, tick("t3", 3)), (.72, add("a", "poly", pts=area(lambda s: 4, zero, 0, 3, X, Y, U, W, n=1), color=0, label=r"$4\cdot 3=12$", size=72)),
       head=("The question", "How much water came in?"))
V.line("Now the tap opens more and more. Its rate is two t plus one. How much water comes in between minute one and minute three?",
       r"Rate $2t+1$: how much from minute *1* to minute *3*?",
       (0, rm("a", "c")), (.12, add("g", "line", pts=curve(r, 0, 3.1, X, Y, U, W), color=0, width=8)), (.36, add("gl", "text", text="$2t+1$", x=1190, y=330, size=64, color=0)), (.72, tick("t1", 1)), (.74, add("w1", "line", pts=[[px(1), Y], [px(1), Y-3*W]], color=2, width=6)), (.9, add("w3", "line", pts=[[px(3), Y], [px(3), Y-7*W]], color=2, width=6)), (.92, pip("think")))

N = 8; h = 2/N
V.line("Take one very short moment. The rate hardly changes there, so the water is rate times a little time. That's one thin strip.",
       r"One short moment: *rate × time* = one thin strip",
       (.12, add("s3", "poly", pts=area(lambda s: r(1+3.5*h), zero, 1+3*h, 1+4*h, X, Y, U, W, n=1), color=2, fill=.6)), (.6, hl("s3", dur=2)), (.62, pip("point", look=[px(1.9), 600])),
       head=("The idea", "Add up thin strips"))
V.line("Put all the strips together and you get the area under the line. So adding up a rate gives the total change. That sum is the integral.",
       r"Adding up a rate gives the *total change*: the *integral*",
       *[(.04+.04*k, add(f"s{k}", "poly", pts=area(lambda s, k=k: r(1+(k+.5)*h), zero, 1+k*h, 1+(k+1)*h, X, Y, U, W, n=1), color=2, fill=.4)) for k in range(N) if k != 3],
       (.72, add("i", "tex", tex=r"\int_1^3 (2t+1)\,dt", x=1520, y=560, size=76, align="center")), (.85, pip("nod")), gap=.9)
V.line("How do you get it without strips? Let the right wall move. The area grows exactly as fast as the tap runs. So the derivative of the area is the height of the line.",
       r"The area grows as fast as the line is high: *area′ = height*",
       (0, rm("i", "w3", *[f"s{k}" for k in range(N)])), (.04, add("ar", "poly", pts=quad(1, 1.3), color=1, fill=.4, label="$A$", size=72)), (.3, set_("ar", flat=flat(quad(1, 1.9)))), (.45, set_("ar", flat=flat(quad(1, 2.5)))), (.62, set_("ar", flat=flat(quad(1, 3)))), (.74, add("d", "tex", tex=r"A'=2t+1", x=1510, y=560, size=92, align="center", color="cyan")), (.86, add("w3", "line", pts=[[px(3), Y], [px(3), Y-7*W]], color="cyan", width=9)))

V.line("So go backwards. Find a function whose derivative is the rate: an antiderivative, big F. Then take the end value minus the start value.",
       r"*End value minus start value* of an antiderivative $F$",
       (0, clear()), (.04, add("rule", "tex", tex=r"\int_a^b f(t)\,dt\;=\;F(b)-F(a)", x=960, y=510, size=120, align="center")), (.3, add("w", "text", text=r"with  $F'=f$", x=960, y=710, size=80, align="center", color="cyan")), (.72, hl("rule", dur=2)),
       head=("The rule", "The Fundamental Theorem"))

V.line("Back to the tap. Which function has the derivative two t plus one? T squared plus t. Check it: two t, plus one.",
       r"$F(t)=t^2+t$, because $F'(t)=2t+1$",
       (0, clear()), (.02, add("s", "steps", lines=[r"\int_1^3(2t+1)\,dt\;&=\Big[\,t^2+t\,\Big]_1^3", r"&=(9+3)-(1+1)", r"&=12-2=10"], x=330, y=370, size=88, lh=.6)), (.72, hl("s", line=0, dur=1.8)),
       head=("The example", "Two exam questions"))
V.line("At three: nine plus three, that's twelve. At one: two. Those two litres came before minute one, so take them away. Ten litres.",
       r"$F(3)-F(1)=12-2=$ *10 litres*", (.03, set_("s", n=2)), (.55, hl("s", line=1, dur=1.8)), (.75, set_("s", n=3)), (.88, hl("s", line=2, dur=2)), (.9, pip("cheer")), gap=1)
V.line("The second question looks harder: differentiate an integral with x in the limit. Good news: you don't integrate. The derivative is the height at the wall.",
       r"$\frac{d}{dx}$ of an integral: take the *height at the wall*",
       (0, clear()), (.1, add("q", "tex", tex=r"\frac{d}{dx}\int_1^{\cssId{u}{x^2}}\!\sin t\,dt", x=960, y=430, size=110, align="center")), (.8, add("h", "tex", tex=r"=\;\sin(x^2)", x=640, y=720, size=110)), (.9, pip("point", look=[800, 690])))
V.line("But this wall stands at x squared, so it moves with speed two x. Height times speed: sine of x squared, times two x.",
       r"Height × speed of the wall: $\sin(x^2)\cdot$ *$2x$*", (.1, hl("q", part="u", dur=2.4)), (.45, add("k", "tex", tex=r"\cdot\;2x", x=1150, y=720, size=110, color="cyan")), (.88, pip("nod")), gap=1)

V.line("Most people forget that two x. Test it on an easy one: the integral of one, from zero to x squared. That's a rectangle with area x squared.",
       r"Test: a rectangle, $x^2$ wide and 1 high",
       (0, clear()), (.3, add("e", "tex", tex=r"\int_0^{x^2}\!1\,dt\;=\;x^2", x=560, y=455, size=100, align="center")), (.68, add("re", "poly", pts=[[1120, 340], [1620, 340], [1620, 510], [1120, 510]], color=0, label=r"area $x^2$", size=60)), (.72, add("rw", "tex", tex="x^2", x=1370, y=585, size=64, align="center")), (.74, add("rh", "tex", tex="1", x=1080, y=448, size=64, align="center")), (.76, pip("think")),
       head=("Watch out", "The limit moves too", 4))
V.line("The derivative of x squared is two x. Without the chain rule you'd say one. Wrong.",
       r"Its derivative is $2x$, *not* 1",
       (.05, add("ok", "tex", tex=r"(x^2)'=2x", x=560, y=780, size=92, align="center", color=3)), (.55, add("bad", "tex", tex=r"(x^2)'=1", x=1330, y=780, size=92, align="center")), (.85, cross("bad")), (.88, pip("worried")))
V.line("So: numbers as limits? Antiderivative, end minus start. D over d x in front? Put the limit in, times the derivative of the limit.",
       r"$\frac{d}{dx}$ in front: put the limit in, *times its derivative*",
       (0, clear()), (.05, add("a1", "tex", tex=r"\int_a^b f\,dt", x=560, y=430, size=84, align="center")), (.22, add("a2", "tex", tex=r"F(b)-F(a)", x=1230, y=430, size=84, align="center", color=3)), (.5, add("b1", "tex", tex=r"\frac{d}{dx}\int_a^{u(x)}\! f\,dt", x=560, y=710, size=84, align="center")), (.65, add("b2", "tex", tex=r"f(u(x))\cdot u'(x)", x=1230, y=710, size=84, align="center", color=3)), (.9, pip("cheer")),
       head=("Remember", "Two questions, two moves", 3))
V.notes(understand="The integral adds up a rate, so it gives the total change. The area grows as fast as the curve is high, so the area is an antiderivative of the curve.",
        remember=["∫ₐᵇ f(x) dx = F(b) − F(a) with F′ = f, if f is continuous on [a, b].", "d/dx ∫ₐ^(u(x)) f(t) dt = f(u(x)) · u′(x). You don't integrate.", "x in the lower limit: flip the limits first, that gives a minus sign."],
        trap="Forgetting the derivative of the limit when the limit is x², 5x or sin x.",
        check=("a) Evaluate ∫₁² (6x² − 2x) dx.  b) Find d/dx ∫₀^(5x) e^(t²) dt.", "a) F(x) = 2x³ − x², so F(2) − F(1) = 12 − 1 = **11**.  b) Put 5x in for t and multiply by 5: **5·e^(25x²)**."))
V.save()
