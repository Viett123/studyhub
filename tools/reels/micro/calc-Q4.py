import sympy as sp
from dsl import *
V = Video("calc-Q4", topic="Q4", title="Convergence tests", next="Next: alternating and power series", poster=1)
n = sp.symbols("n", positive=True)
H = lambda m, p: sum(1/k**p for k in range(1, m + 1))
tab = [[f"{H(m, p):.2f}" for p in (1, 2)] for m in (10, 100, 1000)]
assert tab == [["2.93", "1.55"], ["5.19", "1.63"], ["7.49", "1.64"]] and H(10**6, 2) < 2
a = (2*n + 5)/(n**3 - n + 4)
assert sp.simplify(a*n**2 - (2*n**3 + 5*n**2)/(n**3 - n + 4)) == 0 and sp.simplify(a*n**2 - (2 + 5/n)/(1 - 1/n**2 + 4/n**3)) == 0 and sp.limit(a*n**2, n, sp.oo) == 2
assert all(k**3 - k + 4 > 0 for k in range(1, 100)) and sp.limit(n/(n + 1), n, sp.oo) == 1 == sp.limit(n**2/(n + 1)**2, n, sp.oo)
assert sp.simplify(sp.gammasimp((3**(n + 1)/sp.factorial(n + 1))/(3**n/sp.factorial(n))) - 3/(n + 1)) == 0
X, Y, U, W, N = 220, 830, 40, 150, 22               # origin, one step to the right, one unit up, number of dots
D = lambda id, k, p, c: add(f"{id}{k}", "shape", x=X + U*k, y=round(Y - W*H(k, p)), r=10, fill=1, color=c, over=True)

V.line("One plus a half plus a third plus a quarter. And one plus a quarter plus a ninth. Both go on for ever. But only one of these sums is finite. Which one?",
       r"Two endless sums. *Only one* is finite.",
       (0, add("A", "tex", tex=r"1+\frac12+\frac13+\frac14+\cdots", x=900, y=430, size=110, align="center", color=2)), (.02, pip("wave")), (.3, add("B", "tex", tex=r"1+\frac14+\frac19+\frac{1}{16}+\cdots", x=900, y=710, size=110, align="center", color=0)), (.72, hl("A", dur=1.2)), (.82, hl("B", dur=1.2)), (.88, pip("think")), head=("The question", "Which one is finite?"))
V.line("Let's add them up and draw the totals. The orange one, with one over n, keeps climbing. The blue one, with one over n squared, gets flat.",
       r"Totals: $\sum\frac1n$ *climbs*, $\sum\frac{1}{n^2}$ gets *flat*",
       (0, clear()), (.05, add("ax", "line", pts=[[X, 245], [X, Y], [X + U*(N + .8), Y]], color="dim", width=5)), (.08, add("nl", "text", text="$n$", x=X + U*(N + .8) + 16, y=Y + 14, size=50, color="dim")),
       *[(.3 + .016*k, D("h", k, 1, 2)) for k in range(1, N + 1)], *[(.7 + .008*k, D("q", k, 2, 0)) for k in range(1, N + 1)], (.5, add("lh", "tex", tex=r"\sum\frac1n", x=290, y=330, size=64, color=2)), (.85, add("lq", "tex", tex=r"\sum\frac{1}{n^2}", x=800, y=730, size=64, color=0)), (.9, pip("point", look=[900, 500])),
       head=("The idea", "How fast do the terms shrink?"))
V.line("After ten terms: two point nine three, and one point five five. After a thousand: seven point four nine, and only one point six four. The blue terms shrink fast enough.",
       r"The squares shrink *fast enough*",
       (.02, add("t", "table", rows=[["$n$", r"$\sum\frac1n$", r"$\sum\frac{1}{n^2}$"], ["10", *tab[0]], ["100", *tab[1]], ["1000", *tab[2]]], x=1220, y=330, size=48, rowh=88, colw=[150, 170, 190], n=1)), (.1, set_("t", n=2)), (.42, set_("t", n=3)), (.52, set_("t", n=4)), (.62, hl("t", row=3, dur=2)), (.88, pip("nod")), gap=.8)

V.line("Both are p-series: one over n to the power p. If p is bigger than one, it converges. If p is one or smaller, it diverges. Learn that by heart.",
       r"*p-series*: converges only for $p>1$",
       (0, clear()), (.08, add("p", "tex", tex=r"\sum_{n=1}^{\infty}\frac{1}{n^p}", x=560, y=560, size=130, align="center")), (.36, add("y", "text", text=r"$p>1$: converges", x=900, y=490, size=80, color=3)), (.58, add("no", "text", text=r"$p\leq 1$: diverges", x=900, y=640, size=80, color=4)), (.88, pip("write")), head=("The rule", "Your measuring sticks"))
V.line("Now compare. Divide your term by a known one. It goes to a normal number, bigger than zero? Then far out they only differ by a factor, so both do the same.",
       r"*Limit comparison* (positive terms): $\frac{a_n}{b_n}\to c$ with $0<c<\infty$",
       (0, clear()), (.18, add("l", "tex", tex=r"\frac{a_n}{b_n}\to c", x=960, y=450, size=140, align="center")), (.42, add("c", "tex", tex=r"0<c<\infty", x=960, y=640, size=84, align="center", color=3)), (.78, add("s", "text", text="both converge, or both diverge", x=960, y=790, size=68, align="center", color="cyan")), (.88, pip("nod")), gap=.9)

V.line("The example. Which known one fits? Look at the strongest parts: n on top, n cubed below. n over n cubed is one over n squared. That's the partner.",
       r"Strongest parts: $\frac{n}{n^3}=\frac{1}{n^2}$",
       (0, clear()), (.03, add("e", "tex", tex=r"a_n=\frac{2n+5}{n^3-n+4}", x=200, y=390, size=84)), (.45, add("st", "tex", tex=r"\frac{n}{n^3}=\frac{1}{n^2}", x=900, y=390, size=84, color="yellow")), (.82, add("b", "tex", tex=r"b_n=\frac{1}{n^2}", x=1380, y=390, size=76, color=0)), (.85, pip("point")), head=("The example", "Strongest parts first"))
V.line("Now divide. Dividing by one over n squared means times n squared. Then divide every piece by n cubed. The small fractions go to zero, and two is left.",
       r"$\frac{a_n}{b_n}=a_n\cdot n^2\to$ *2*",
       (.15, add("s", "steps", lines=[r"\frac{a_n}{b_n}&=\frac{2n^3+5n^2}{n^3-n+4}", r"&=\frac{2+\frac5n}{1-\frac{1}{n^2}+\frac{4}{n^3}}\ \to\ 2"], x=200, y=590, size=62, lh=.5, n=1)), (.42, hl("s", line=0, dur=1.6)), (.58, set_("s", n=2)), (.88, hl("s", line=1, dur=2)))
V.line("Two is a normal number, so both do the same. One over n squared converges, because p is two. So our series converges too.",
       r"$\sum\frac{1}{n^2}$ converges ($p=2$), so ours *converges* too", (.2, hl("s", line=1, dur=1.5)), (.45, hl("b", dur=2)), (.78, add("r", "text", text="converges", x=1180, y=700, size=84, color=3)), (.85, pip("cheer")), gap=.9)

V.line("A factorial, or a number to the power n? Then take the ratio test: next term divided by this one. Below one, it converges. Above one, it diverges.",
       r"*Ratio test*: $L=\lim\left|\frac{a_{n+1}}{a_n}\right|$",
       (0, clear()), (.03, add("g", "tex", tex=r"\frac{3^n}{n!}", x=330, y=430, size=110, align="center")), (.42, add("g2", "tex", tex=r"\frac{a_{n+1}}{a_n}=\frac{3}{n+1}\to 0", x=620, y=430, size=96)), (.72, add("y", "text", text=r"$L<1$: converges", x=960, y=640, size=76, align="center", color=3)), (.86, add("no", "text", text=r"$L>1$: diverges", x=960, y=770, size=76, align="center", color=4)), (.9, pip("nod")), head=("The method", "With $n!$ or $c^n$"))
V.line("Pip tries it on one over n. The ratio goes to one. One, so it converges, he says.",
       r"$\frac{n}{n+1}\to1$. So it *converges*?",
       (0, clear()), (.05, add("w", "tex", tex=r"\sum\frac1n:\quad\frac{n}{n+1}\to 1", x=930, y=400, size=92, align="center", color=2)), (.6, add("wt", "text", text="1, so it converges", x=930, y=560, size=72, align="center")), (.65, pip("think")), head=("Watch out", "Ratio 1 says nothing", 4))
V.line("But you saw it climb for ever! And one over n squared also gives one, and that converges. So a ratio of one tells you nothing.",
       r"$L=1$: *no answer*. Take another test.",
       (.05, cross("wt")), (.08, pip("worried")), (.42, add("w2", "tex", tex=r"\sum\frac{1}{n^2}:\quad\frac{n^2}{(n+1)^2}\to 1", x=930, y=760, size=92, align="center", color=0)), (.85, hl("w", dur=2)), (.86, hl("w2", dur=2)), gap=.8)
V.line("So: strongest parts first. Powers of n? Compare with a p-series. Factorial, or a number to the n? Ratio test. And one means: no answer.",
       r"*Strongest parts*, then pick the test",
       (0, clear()), (.08, add("a1", "text", text="look at the strongest parts", x=330, y=370, size=74)), (.22, add("a2", "text", text=r"powers of $n$: compare with $\sum\frac{1}{n^p}$", x=330, y=510, size=74, color=0)), (.48, add("a3", "text", text=r"$n!$ or $c^n$: ratio test", x=330, y=650, size=74, color=2)), (.75, add("a4", "text", text=r"ratio $1$: no answer", x=330, y=790, size=74, color=4)), (.9, pip("cheer")), head=("Remember", "Look, then pick a test", 3))
V.notes(understand="What counts is how fast the terms shrink. So you look at the strongest parts and compare your series with one you already know.",
        remember=["p-series Σ1/nᵖ: converges for p > 1, diverges for p ≤ 1.", "Limit comparison (positive terms): a_n/b_n → c with 0 < c < ∞, then both do the same.", "Ratio test with n! or cⁿ, root test with (…)ⁿ: L < 1 converges, L > 1 diverges, L = 1 no answer."],
        trap="Calling a series convergent because the ratio goes to 1. That happens for 1/n and for 1/n², and only one of them converges.",
        check=("Converge or diverge?  a) Σ (n² + 3)/(2n³ − 1)  b) Σ 5ⁿ/n!", "a) Strongest parts: n²/n³ = 1/n. a_n/(1/n) = (n³ + 3n)/(2n³ − 1) → 1/2, so it does the same as Σ1/n: **diverges**.  b) Ratio: 5/(n + 1) → 0 < 1: **converges**."))
assert sp.limit((n**2 + 3)/(2*n**3 - 1)*n, n, sp.oo) == sp.Rational(1, 2)
V.save()
