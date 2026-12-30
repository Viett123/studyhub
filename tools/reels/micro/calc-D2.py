import sympy as sp
from dsl import *
V = Video("calc-D2", topic="D2", title="The product rule, and why it has two parts", next="Next: the chain rule", poster=5)
x = sp.symbols("x"); D = lambda e: sp.diff(e, x)
assert D(x**2*x**3) == 5*x**4 and sp.expand(D(x**2)*D(x**3)) == 6*x**3 and D(x**2)*x**3 == 2*x**4 and x**2*D(x**3) == 3*x**4
e = sp.exp(x)
assert sp.simplify(D(e*(x**2 - 3*x)) - e*(x**2 - x - 3)) == 0 and sp.expand((x**2 - 3*x) + (2*x - 3)) == x**2 - x - 3
assert sp.simplify(D((x + 1)/(x**2 + 1)) - (1 - 2*x - x**2)/(x**2 + 1)**2) == 0 and round(.01*.01, 9) == .0001
assert sp.simplify(D(x**2*sp.sin(x)) - x*(2*sp.sin(x) + x*sp.cos(x))) == 0
X0, Y0, W0, H0 = 300, 790, 600, 330            # the rectangle: bottom left corner, length f, height g
box = lambda a, b, c, d: [[a, b], [c, b], [c, d], [a, d]]
flat = lambda p: [q for r in p for q in r]
right = lambda a: box(X0 + W0, Y0, X0 + W0 + a, Y0 - H0)
top = lambda b: box(X0, Y0 - H0, X0 + W0, Y0 - H0 - b)
cor = lambda a, b: box(X0 + W0, Y0 - H0, X0 + W0 + a, Y0 - H0 - b)
A, B, A2, B2 = 170, 110, 34, 22; assert (A2*B2)/(A*B) < .05 and abs(A2/A - B2/B) < 1e-9

V.line("What's the derivative of x squared times x cubed? Pip says: easy. Differentiate both, then multiply. Two x times three x squared.",
       r"$(x^2\cdot x^3)'=2x\cdot3x^2$? *Bet on it?*",
       (0, add("q", "tex", tex=r"(x^2\cdot x^3)'", x=330, y=400, size=110)), (.03, pip("wave")), (.4, pip("write")), (.62, add("p", "tex", tex=r"2x\cdot 3x^2=6x^3", x=900, y=400, size=100, color=2)), (.75, add("pl", "text", text="Pip's answer", x=900, y=500, size=48, color="dim")),
       head=("The question", "Just multiply the derivatives?"))
V.line("Let's check. Multiply first: x to the fifth. The power rule says: bring the power down, then make it one smaller. Five x to the fourth.",
       r"Power rule: $(x^n)'=n\,x^{n-1}$",
       (.12, add("t", "tex", tex=r"(x^5)'", x=330, y=700, size=110)), (.4, hl("t", dur=1.5)), (.78, add("r", "tex", tex=r"5x^4", x=900, y=700, size=110, color=3)), (.85, add("rl", "text", text="the true answer", x=900, y=800, size=48, color="dim")))
V.line("Not the same. Pip loses the bet. But why does it go wrong?",
       r"$6x^3\neq5x^4$: *you can't just multiply*", (.05, cross("p")), (.12, pip("worried")), (.6, hl("q", dur=1.5)), gap=.8)

V.line("Draw it. A product is the area of a rectangle: one side is f, the other side is g.",
       r"$f\cdot g$ is an *area*",
       (0, clear()), (.3, add("m", "poly", pts=box(X0, Y0, X0 + W0, Y0 - H0), color=0)), (.4, add("ml", "tex", tex=r"f\cdot g", x=X0 + W0/2, y=Y0 - H0/2 + 24, size=84, align="center")), (.65, add("lf", "tex", tex="f", x=X0 + W0/2, y=860, size=70, align="center", color=2)), (.82, add("lg", "tex", tex="g", x=X0 - 40, y=Y0 - H0/2 + 20, size=70, align="right", color=3)), (.6, pip("point")),
       head=("The idea", "A rectangle that grows"))
V.line("Now both sides grow a little. On the right you get a strip: the growth of f, times the height g.",
       r"Right strip: *growth of $f$* times $g$", (.32, add("s1", "poly", pts=right(A), color=2, fill=.45)), (.55, add("t1", "tex", tex=r"(\text{growth of }f)\cdot g", x=1160, y=660, size=68, color=2)), (.7, hl("s1", dur=1.5)))
V.line("On top you get a second strip: the length f, times the growth of g. That's why there are two parts.",
       r"Top strip: $f$ times *growth of $g$*", (.08, add("s2", "poly", pts=top(B), color=3, fill=.45)), (.35, add("t2", "tex", tex=r"f\cdot(\text{growth of }g)", x=1160, y=430, size=68, color=3)), (.65, hl("s1", dur=1.5)), (.75, hl("s2", dur=1.5)), (.8, pip("nod")))
V.line("And the corner? That's small times small. Let the growth shrink, and the corner almost disappears. So we can drop it.",
       r"Corner: $0.01\cdot0.01=0.0001$, *almost nothing*",
       (.03, add("s3", "poly", pts=cor(A, B), color="yellow", fill=.7)), (.12, hl("s3", dur=1.3)), (.45, set_("s1", flat=flat(right(A2)), dur=1.6)), (.45, set_("s2", flat=flat(top(B2)), dur=1.6)), (.45, set_("s3", flat=flat(cor(A2, B2)), dur=1.6)), (.88, rm("s3")), (.9, pip("wow")), gap=.9)

V.line("How fast each side grows is its derivative. So we get f prime g, plus f g prime. That's the product rule. Each factor gets its turn, and the other one waits.",
       r"*Product rule*: each factor gets its turn",
       (0, clear()), (.12, add("r", "tex", tex=r"(f\,g)'=\cssId{a}{\color{orange}{f'}\,g}\cssId{b}{\,+\,f\,\color{green}{g'}}", x=960, y=480, size=140, align="center", hide=["a", "b"])), (.28, set_("r", show="a")), (.4, set_("r", show="b")), (.68, hl("r", part="a", dur=1.5)), (.82, hl("r", part="b", dur=1.5)),
       head=("The rule", "Two strips, two parts"))
V.line("Try again. Two x times x cubed, plus x squared times three x squared. Two x to the fourth plus three x to the fourth: five x to the fourth. It fits.",
       r"$2x\cdot x^3+x^2\cdot3x^2=$ *$5x^4$*", (.12, add("c", "steps", lines=[r"(x^2\cdot x^3)'&=2x\cdot x^3+x^2\cdot 3x^2", r"&=2x^4+3x^4=5x^4"], x=440, y=660, size=78, lh=.45)), (.58, set_("c", n=2)), (.85, pip("cheer", say="yes")), gap=1)

V.line("Now a typical exam one: e to the x, times x squared minus three x. First write down both factors with their derivatives.",
       r"First write down *both factors and both derivatives*",
       (0, clear()), (.1, add("e", "tex", tex=r"y=e^x\,(x^2-3x)", x=200, y=330, size=88, color=0)), (.6, add("t", "table", rows=[["factor", "derivative"], ["$e^x$", "$e^x$"], ["$x^2-3x$", "$2x-3$"]], x=1010, y=250, size=54, rowh=92, colw=[340, 340], n=1)), (.75, set_("t", n=2)), (.88, set_("t", n=3)), (.7, pip("write")),
       head=("The example", "Two factors, two turns"))
V.line("The derivative of e to the x is e to the x again. First turn: e to the x times the bracket. Second turn: e to the x times two x minus three.",
       r"$(e^x)'=e^x$, so $e^x$ stands in *both* parts", (.05, hl("t", row=1, dur=2)), (.42, add("s", "steps", lines=[r"y'&=e^x(x^2-3x)", r"&\quad+\,e^x(2x-3)", r"&=e^x(x^2-3x+2x-3)", r"&=e^x(x^2-x-3)"], x=200, y=520, size=74, lh=.36)), (.72, set_("s", n=2)), (.75, hl("t", row=2, dur=1.6)))
V.line("Both parts share e to the x, so take it out. Then minus three x plus two x is minus x. Done.",
       r"$y'=$ *$e^x(x^2-x-3)$*", (.15, set_("s", n=3)), (.55, set_("s", n=4)), (.8, hl("s", line=3, dur=2)), (.85, pip("cheer")), gap=1)

V.line("A fraction works in a similar way, but with a minus. So the order matters: differentiate the top first. Then divide by the bottom squared.",
       r"*Quotient rule*: the top is differentiated *first*",
       (0, clear()), (.1, add("k", "tex", tex=r"\left(\frac fg\right)'=\frac{\cssId{a}{f'\,g}-\cssId{b}{f\,g'}}{\cssId{c}{g^2}}", x=960, y=560, size=130, align="center")), (.5, hl("k", part="a", dur=1.8)), (.8, hl("k", part="c", dur=1.5)), (.45, pip("point")),
       head=("Watch out", "A fraction has a minus", 4))
V.line("So: never just multiply the derivatives. Each factor gets its turn while the other one waits, and then you add.",
       r"$(fg)'=f'g+fg'$, *never* $f'g'$",
       (0, clear()), (.1, add("w", "tex", tex=r"(fg)'=f'g'", x=960, y=420, size=100, align="center", color=4)), (.25, cross("w")), (.42, add("g", "tex", tex=r"(fg)'=f'g+fg'", x=960, y=640, size=130, align="center", color=3)), (.7, hl("g", dur=2)), (.85, pip("cheer")), head=("Remember", "Each factor gets its turn", 3))
V.notes(understand="A product is the area of a rectangle. When both sides grow, two strips are added: one from f growing, one from g growing. That's why the product rule has two parts.",
        remember=["(fg)′ = f′g + fg′.", "(f/g)′ = (f′g − fg′)/g². Mind the minus: the top is differentiated first.", "Power rule (xⁿ)′ = n·xⁿ⁻¹. Also: (eˣ)′ = eˣ, (ln x)′ = 1/x, (sin x)′ = cos x, (cos x)′ = −sin x."],
        trap="(fg)′ = f′g′ is wrong. Test it on x²·x³: you would get 6x³, but the derivative of x⁵ is 5x⁴.",
        check=("Differentiate y = x² sin x.", "Factors x² and sin x, derivatives 2x and cos x. So **y′ = 2x sin x + x² cos x**."))
V.save()
