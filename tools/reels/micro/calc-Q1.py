import sympy as sp
from fractions import Fraction as Fr
from dsl import *
V = Video("calc-Q1", topic="Q1", title="Sequences and their limits", next="Next: proving that it converges", poster=3)
n = sp.symbols("n", positive=True)
a = lambda k: Fr(k, k + 1)
assert [a(k) for k in (1, 2, 3, 4)] == [Fr(1, 2), Fr(2, 3), Fr(3, 4), Fr(4, 5)] and all(1 - a(k) == Fr(1, k + 1) for k in range(1, 40))
E1, E2 = .155, .087                                  # half widths of the two bands
assert [k for k in range(1, 40) if 1 - a(k) < E1][0] == 6 and [k for k in range(1, 40) if 1 - a(k) < E2][0] == 11
q = (2*n**2 - n)/(4*n**2 + 7)
assert sp.simplify(q - (2 - 1/n)/(4 + 7/n**2)) == 0 and sp.limit(q, n, sp.oo) == sp.Rational(1, 2) and f"{float(q.subs(n, 100)):.3f}" == "0.497"
assert [1 + (-1)**k for k in (1, 2, 3, 4)] == [0, 2, 0, 2]
N = 17; X, Y, U, W = 230, 830, 76, 490               # origin, one step of n to the right, one unit up
D = lambda k, v, c=0, id="d": add(f"{id}{k}", "shape", x=X + U*k, y=round(Y - W*v), r=12, fill=1, color=c, over=True)
band = lambda id, e, c: add(id, "poly", pts=[[X, Y - W*(1 + e)], [X + U*(N + .6), Y - W*(1 + e)], [X + U*(N + .6), Y - W*(1 - e)], [X, Y - W*(1 - e)]], color=c, fill=.2, over=True)

V.line("One half, two thirds, three quarters, four fifths, and so on. Here's a bet: does this list ever reach one?",
       r"Does this list ever reach *1*?",
       *[(f, add(f"f{i}", "tex", tex=t, x=260 + 300*i, y=560, size=130, align="center")) for i, (f, t) in enumerate([(0, r"\frac12"), (.08, r"\frac23"), (.17, r"\frac34"), (.27, r"\frac45"), (.37, r"\cdots")])],
       (.02, pip("wave")), (.72, add("one", "tex", tex=r"1\,?", x=1660, y=590, size=130, align="center", color=3)), (.75, pip("think")), head=("The question", "Does it ever arrive?"))
V.line("Let's draw it. n goes to the right, the value goes up. The dots climb towards one, but a small piece is always missing. So no, they never reach it.",
       r"Term $n$ is $\frac{n}{n+1}$: always a *small piece* missing",
       (0, clear()), (.05, add("ax", "line", pts=[[X, 250], [X, Y], [X + U*(N + .6), Y]], color="dim", width=5)), (.14, add("nl", "text", text="$n$", x=X + U*(N + .6) + 20, y=Y + 14, size=54, color="dim")), (.24, add("vl", "text", text="value", x=X + 24, y=276, size=46, color="dim")),
       *[(.3 + .016*k, D(k, float(a(k)))) for k in range(1, N + 1)], (.5, add("L", "line", pts=[[X, Y - W], [X + U*(N + .6), Y - W]], color=3, width=5, dash=True)), (.52, add("L1", "text", text="1", x=X + U*(N + .6) + 20, y=Y - W + 20, size=60, color=3)), (.7, add("mis", "line", pts=[[X + U, Y - W + 6], [X + U, Y - W*.5 - 18]], color=2, width=6)), (.88, pip("nod")),
       head=("The idea", "Settle on one number"))
V.line("But look how close they get. Put a thin band around one. From dot six on, every dot is inside. And they stay inside.",
       r"From $n=6$ on, *every* dot is inside the band",
       (0, rm("mis", "vl")), (.32, band("b", E1, 3)), *[(.55 + .012*k, set_(f"d{k}", color=3)) for k in range(6, N + 1)], (.55, add("m6", "text", text="$n=6$", x=X + U*6, y=780, size=52, align="center", color="yellow")), (.56, hl("d6", dur=1.5)), (.85, pip("point", look=[1200, 340])))
V.line("Make the band thinner. A few dots drop out, but from dot eleven on they're all inside again. That works for every band, no matter how thin.",
       r"Thinner band? Then from $n=11$ on. It *always* works.",
       (.02, rm("b", "m6")), (.03, band("b2", E2, 3)), *[(.2 + .01*k, set_(f"d{k}", color=0)) for k in range(6, 11)], (.42, add("m11", "text", text="$n=11$", x=X + U*11, y=780, size=52, align="center", color="yellow")), (.43, hl("d11", dur=1.5)), (.9, pip("wow")), gap=.9)

V.line("A list of numbers in a fixed order is called a sequence. If it settles on one number like this, it converges, and that number is its limit.",
       r"It *converges*. Its *limit* is 1.",
       (0, clear()), (.12, add("r", "tex", tex=r"\lim_{n\to\infty} a_n = L", x=960, y=430, size=130, align="center")), (.75, hl("r", dur=2)), (.8, pip("nod")), head=("The rule", "Inside every thin band"))
V.line("Your lecturer writes the band with epsilon, a tiny number. For every epsilon there is a place N. After N, the distance to L is smaller than epsilon.",
       r"$|a_n-L|$ is the *distance* from the dot to the line",
       (.3, add("e1", "text", text=r"for every $\varepsilon>0$ there is an $N$:", x=960, y=630, size=64, align="center", color=3)), (.62, add("e2", "tex", tex=r"|a_n-L|<\varepsilon\quad\text{for all }n>N", x=960, y=780, size=88, align="center")), (.75, hl("e2", dur=2)))

V.line("Now an exam example. When n gets huge, the top and the bottom both get huge. That tells you nothing yet.",
       r"Huge over huge says *nothing* yet",
       (0, clear()), (.08, add("s", "steps", lines=[r"a_n&=\frac{2n^2-n}{4n^2+7}", r"&=\frac{2-\frac1n}{4+\frac{7}{n^2}}", r"&\to\frac{2-0}{4+0}=\frac12"], x=430, y=365, size=74, lh=.4, n=1)), (0, pip("think")), (.62, hl("s", line=0, dur=1.8)), head=("The example", "Who is the strongest?"))
V.line("So look for the strongest power. Here it's n squared. Divide every piece by n squared. On top, two minus one over n is left. Below, four plus seven over n squared.",
       r"Divide *every* piece by $n^2$", (.12, hl("s", line=0, dur=2)), (.22, add("st", "text", text=r"strongest: $n^2$", x=1230, y=385, size=68, color="yellow")), (.5, set_("s", n=2)), (.56, pip("point", look=[900, 380])))
V.line("One over n goes to zero, because you share one between more and more. Seven over n squared too. Two over four is left: one half.",
       r"$\frac1n\to0$ and $\frac{7}{n^2}\to0$, so $\frac24=$ *$\frac12$*", (.08, add("z1", "tex", tex=r"\tfrac1n\to0", x=1230, y=510, size=80, color="cyan")), (.42, add("z2", "tex", tex=r"\tfrac{7}{n^2}\to0", x=1230, y=635, size=80, color="cyan")), (.6, set_("s", n=3)), (.88, hl("s", line=2, dur=2)), (.9, pip("cheer")))
V.line("Quick check: put in one hundred, and you get about zero point four nine seven. That fits.",
       r"$a_{100}\approx$ *0.497*, close to 0.5", (.25, add("c", "text", text=r"$a_{100}\approx0.497$", x=1230, y=755, size=68, color=3)), (.8, pip("nod")), gap=.9)

J = lambda k: 1 + (-1)**k
V.line("Pip says: this one stays small, so it converges. One plus minus one to the n. That's zero, two, zero, two. It jumps for ever.",
       r"$a_n=1+(-1)^n$: 0, 2, 0, 2, …",
       (0, clear()), (.02, pip("think")), (.3, add("ax", "line", pts=[[X, 250], [X, Y - 40], [X + U*14.6, Y - 40]], color="dim", width=5)), (.3, add("nl", "text", text="$n$", x=X + U*14.6 + 20, y=Y - 26, size=54, color="dim")), (.32, add("y2", "text", text="2", x=X - 30, y=400, size=52, align="right", color="dim")), (.32, add("y0", "text", text="0", x=X - 30, y=Y - 24, size=52, align="right", color="dim")),
       *[(.52 + .025*k, add(f"j{k}", "shape", x=X + U*k, y=Y - 40 - 205*J(k), r=14, fill=1, color=2, over=True)) for k in range(1, 15)], head=("Watch out", "Bounded is not enough", 4))
V.line("Put a thin band around two: every second dot is outside. So it settles nowhere, and we call it divergent. Divergent doesn't have to mean infinity.",
       r"*Divergent* = it doesn't settle on a number",
       (.08, add("b", "poly", pts=[[X, 340], [X + U*14.6, 340], [X + U*14.6, 420], [X, 420]], color=3, fill=.2, over=True)), *[(.25 + .012*k, set_(f"j{k}", color=4)) for k in range(1, 15, 2)], (.4, pip("worried")), gap=.9)
V.line("So: divide by the highest power of n, and let the small fractions go to zero. One number is left? Then it converges to that number.",
       r"One number left: it *converges* to it",
       (0, clear()), (.05, add("a1", "text", text=r"1.  divide by the highest power of $n$", x=330, y=400, size=74)), (.32, add("a2", "text", text=r"2.  $\frac1n,\ \frac{7}{n^2},\ \ldots\to 0$", x=330, y=550, size=74)), (.58, add("a3", "text", text=r"3.  one number left: that's the limit", x=330, y=700, size=74, color=3)), (.88, pip("cheer")), head=("Remember", "Does it settle?", 3))
V.notes(understand="A sequence converges if it settles on one number: however thin a band you draw around that number, from some place on all terms are inside.",
        remember=["Fraction in n: divide every piece by the highest power of n.", "1/n → 0, 1/nᵖ → 0 for p > 0, and rⁿ → 0 for |r| < 1. For r > 1, rⁿ → ∞.", "ε–N: for every ε > 0 there is an N with |a_n − L| < ε for all n > N."],
        trap="Thinking that bounded means convergent, or that divergent means infinity. 1 + (−1)ⁿ stays between 0 and 2 and still diverges.",
        check=("Convergent or divergent? Give the limit if there is one.  a) (6n² + 1)/(3n² − n)  b) (1.2)ⁿ", "a) Divide by n²: (6 + 1/n²)/(3 − 1/n) → 6/3 = **2**, convergent.  b) r = 1.2 > 1, so (1.2)ⁿ → ∞: **divergent**."))
assert sp.limit((6*n**2 + 1)/(3*n**2 - n), n, sp.oo) == 2
V.save()
