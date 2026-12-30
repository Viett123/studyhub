import math
import sympy as sp
from dsl import *
V = Video("calc-I2", topic="I2", title="Substitution and by parts", next="Next: the definite integral", poster=1)
x, u = sp.symbols("x u")
f = x*sp.exp(x**2); val = sp.integrate(f, (x, 0, 1))
assert sp.simplify(val-(sp.E-1)/2) == 0 and f"{float(val):.2f} {math.e/2:.2f}" == "0.86 1.36" and f.subs(x, 1) == sp.E
assert all(sp.diff(f, x, 2).subs(x, k/20) >= 0 for k in range(21))      # bends up, so the curve lies below the straight line
assert sp.integrate(sp.exp(u), (u, 0, 1))/2 == val or sp.simplify(sp.integrate(sp.exp(u), (u, 0, 1))/2-val) == 0
assert sp.simplify(sp.diff(x*sp.exp(x)-sp.exp(x), x)-x*sp.exp(x)) == 0
assert sp.simplify(sp.integrate(f, (x, 0, 2))-(sp.exp(4)-1)/2) == 0
assert sp.integrate(x*(x**2+1)**3, (x, 0, 1)) == sp.Rational(15, 8) and sp.integrate(u**3/2, (u, 1, 2)) == sp.Rational(15, 8)
X, Y, U, W = 300, 800, 600, 178
e = lambda s: s*math.exp(s*s)
zero = lambda s: 0
line = lambda s: s*math.e

V.line("The area under x times e to the x squared, from zero to one. Pip integrates each factor by itself, and gets e over two.",
       r"Pip integrates *factor by factor*",
       (0, add("ax", "line", pts=[[X, 290], [X, Y], [990, Y]], color="dim", width=5)), (.04, pip("wave")), (.06, add("c", "line", pts=curve(e, 0, 1.03, X, Y, U, W), color=0, width=8, over=True)), (.12, add("cl", "tex", tex=r"x\,e^{x^2}", x=560, y=360, size=76, color=0)), (.3, add("a", "poly", pts=area(e, zero, 0, 1, X, Y, U, W), color=0)),
       (.32, add("n0", "text", text="0", x=X, y=858, size=46, align="center", color="dim")), (.36, add("n1", "text", text="1", x=X+U, y=858, size=46, align="center", color="dim")),
       (.5, add("w", "tex", tex=r"\frac{x^2}{2}\cdot e^{x^2}\Big|_0^1=\frac e2", x=1080, y=480, size=88)), (.9, pip("think")),
       head=("The question", "Can you integrate factor by factor?"))
V.line("But e over two is the area of this whole triangle: one wide, e high. The curve lies below it. So the true area must be smaller.",
       r"$\frac e2\approx1.36$ is the *whole triangle*: too big",
       (.2, add("tr", "poly", pts=[[X, Y], [X+U, Y], [X+U, Y-W*math.e]], color="yellow", fill=.22, over=True)), (.42, add("h", "tex", tex="e", x=X+U+22, y=575, size=72, color="yellow")), (.6, hl("c", dur=1.6)), (.85, cross("w")), (.88, pip("worried")))
V.line("There's no product rule for integrals. So first look, then choose a method.",
       r"No product rule for integrals: *look first*", (.1, add("no", "text", text="look first!", x=1080, y=720, size=76, color="cyan")), (.5, pip("nod")), gap=.8)

V.line("Look inside. In the exponent there's x squared. Its derivative is two x. And there's an x, right next to it.",
       r"Inside: $x^2$. Its derivative $2x$ has an *$x$*, too",
       (0, clear()), (.02, add("q", "tex", tex=r"\int \cssId{a}{x}\;e^{\cssId{b}{x^2}}\,dx", x=960, y=490, size=170, align="center")), (.25, hl("q", part="b", dur=2)), (.45, add("d", "tex", tex=r"(x^2)'=2\,\cssId{k}{x}", x=960, y=750, size=100, align="center", color="cyan")), (.75, hl("q", part="a", dur=2)), (.78, hl("d", part="k", dur=2)), (.8, pip("point")),
       head=("The idea", "Look inside"))
V.line("That's a trace of the chain rule. It always leaves the derivative of the inside as a factor. Substitution runs it backwards.",
       r"*Substitution* is the chain rule backwards",
       (.1, set_("d", tex=r"\big(e^{x^2}\big)'=e^{x^2}\cdot 2x")), (.45, hl("d", dur=2)), (.85, pip("nod")), gap=.8)

V.line("Call the inside u. So u is x squared, and d u is two x d x. We only have x d x. That's one half d u.",
       r"$u=x^2$, $\;du=2x\,dx$, so $\;x\,dx=$ *$\frac12du$*",
       (0, clear()), (.02, add("q", "tex", tex=r"\int_0^1 x\,e^{x^2}\,dx", x=150, y=370, size=88)), (.12, add("s", "steps", lines=[r"u&=x^2", r"du&=2x\,dx", r"x\,dx&=\tfrac12\,du"], x=1080, y=370, size=76, lh=.5)), (.35, set_("s", n=2)), (.75, set_("s", n=3)), (.85, hl("s", line=2, dur=1.6)),
       head=("The method", "Substitution"))
V.line("Change the limits too. x equals zero gives u equals zero. And x equals one gives u equals one.",
       r"New letter $u$, so *new limits*",
       (.25, add("l0", "text", text=r"$x=0$  gives  $u=0$", x=1080, y=715, size=64, color="cyan")), (.6, add("l1", "text", text=r"$x=1$  gives  $u=1$", x=1080, y=812, size=64, color="cyan")), (.62, add("r", "tex", tex=r"=\frac12\int_0^1 e^u\,du", x=150, y=570, size=80)), gap=.4)
V.line("Now it's easy: one half times e minus one. That's zero point eight six, smaller than the triangle.",
       r"$\frac12(e-1)\approx$ *0.86*",
       (.2, add("r2", "tex", tex=r"=\frac12(e-1)\approx0.86", x=150, y=770, size=80, color=3)), (.6, hl("r2", dur=2)), (.8, pip("cheer")), gap=1)

V.line("Now x times e to the x. The inside is just x. There's no derivative to use up, so substitution doesn't help. Take by parts.",
       r"Nothing inside: take *by parts*",
       (0, clear()), (.02, add("q", "tex", tex=r"\int x\,e^x\,dx", x=960, y=430, size=140, align="center")), (.35, hl("q", dur=1.6)), (.5, pip("think")), (.85, add("p", "tex", tex=r"\int u\,dv=u\,v-\int v\,du", x=960, y=720, size=110, align="center", color="cyan")),
       head=("The example", "By parts"))
V.line("It's the product rule backwards: you trade your integral for another one. So u should be the factor that gets easier. x becomes one. e to the x stays the same.",
       r"$u$ = the factor that gets *easier* when you differentiate",
       (.2, hl("p", dur=1.6)), (.55, move("q", x=460, s=.72)), (.6, add("k", "steps", lines=[r"u&=x,\quad du=dx", r"dv&=e^x dx,\quad v=e^x"], x=960, y=370, size=76, lh=.6, n=1)), (.82, set_("k", n=2)), (.88, pip("nod")))
V.line("Put it in. x times e to the x, minus the integral of e to the x. So x e to the x, minus e to the x, plus C.",
       r"$x\,e^x-e^x+C$",
       (0, rm("p", "q")), (.02, move("k", x=150, y=330)), (.12, add("r", "steps", lines=[r"\int x\,e^x\,dx&=x\,e^x-\int e^x\,dx", r"&=x\,e^x-e^x+C"], x=150, y=630, size=88, lh=.4)), (.65, set_("r", n=2)), (.8, hl("r", line=1, dur=2)), (.85, pip("cheer")), gap=1)

V.line("One trap. Take the first integral up to two. Then u runs up to four, because u is x squared. Old limits with a new letter are wrong.",
       r"New letter, *new limits*: $2\to2^2=4$",
       (0, clear()), (.12, add("q", "tex", tex=r"\int_0^2 x\,e^{x^2}\,dx", x=170, y=570, size=110)), (.35, add("g", "tex", tex=r"=\frac12\int_0^{4} e^u\,du", x=850, y=440, size=100, color=3)), (.68, add("b", "tex", tex=r"=\frac12\int_0^{2} e^u\,du", x=850, y=750, size=100)), (.85, cross("b")), (.88, pip("worried")),
       head=("Watch out", "The limits change too", 4))
V.line("So: is there an inside with its derivative next to it? Substitution. If not, and it's a product, by parts.",
       r"Look inside first, *then choose*",
       (0, clear()), (.03, add("n", "box", x=560, y=270, w=760, h=130, value="inside, with its derivative?", size=52, color="cyan")), (.35, add("y1", "arrow", **{"from": [760, 410], "to": [540, 590]}, color=3)), (.36, add("ty", "text", text="yes", x=520, y=500, size=56, color=3)), (.4, add("b1", "box", x=220, y=600, w=620, h=140, value="substitution", size=64, color=3)), (.62, add("y2", "arrow", **{"from": [1120, 410], "to": [1320, 590]}, color=2)), (.63, add("tn", "text", text="no", x=1290, y=500, size=56, color=2)), (.8, add("b2", "box", x=1020, y=600, w=600, h=140, value="by parts", size=64, color=2)), (.92, pip("cheer")),
       head=("Remember", "One question first", 3))
V.notes(understand="Both methods run a derivative rule backwards. Substitution undoes the chain rule, by parts undoes the product rule. So look first which rule has left its trace.",
        remember=["Substitution: u = inside, du = its derivative · dx. Change the limits too.", "By parts: ∫u dv = uv − ∫v du. Take as u what gets easier (ln x or x).", "A bottom you can factor? Partial fractions. sin² or cos²? Half-angle formula."],
        trap="Keeping the old limits after a substitution, or choosing u = eˣ in ∫x eˣ dx, which makes the new integral harder.",
        check=("Evaluate ∫₀¹ x(x² + 1)³ dx.", "u = x² + 1, so x dx = ½ du. The limits become 1 and 2. ½∫₁² u³ du = ½ · (16 − 1)/4 = **15/8**."))
V.save()
