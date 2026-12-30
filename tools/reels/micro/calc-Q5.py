import math
import sympy as sp
from dsl import *
V = Video("calc-Q5", topic="Q5", title="Power series: for which x?", next="Next: functions", poster=10)
T = lambda x, m: sum((x - 1)**n/(n*2**n) for n in range(1, m + 1))
assert [f"{T(2, m):.3f}" for m in (2, 4, 8, 20)] == ["0.625", "0.682", "0.693", "0.693"] and [f"{T(4, m):.1f}" for m in (2, 4, 8, 20)] == ["2.6", "5.0", "14.1", "571.9"]
assert abs(T(2, 60) - math.log(2)) < 1e-12
n = sp.symbols("n", positive=True); z = sp.symbols("z", positive=True)     # z = |x - 1|
rat = sp.simplify((z**(n + 1)/((n + 1)*2**(n + 1)))/(z**n/(n*2**n)))
assert sp.simplify(rat - z/2*n/(n + 1)) == 0 and sp.limit(rat, n, sp.oo) == z/2 and (1 - 2, 1 + 2) == (-1, 3)
Z = [sum((-1)**j/j for j in range(1, m + 1)) for m in range(1, 13)]
assert abs(T(-1, 12) - Z[-1]) < 1e-12 and [round(v, 2) for v in Z[:4]] == [-1, -.5, -.83, -.58]
PX = lambda v: 960 + 200*(v - 1); LY = 640          # number line
num = lambda v, c="dim": add(f"t{v}".replace("-", "m"), "text", text=f"$-{-v}$" if v < 0 else str(v), x=PX(v), y=LY + 90, size=60, align="center", color=c)
dot = lambda id, v, c, fill=1: add(id, "shape", x=PX(v), y=LY, r=20, fill=fill, color=c, over=True)
line = [(.02, add("nl", "line", pts=[[330, LY], [1620, LY]], color="dim", width=6)), (.03, add("xl", "tex", tex="x", x=1650, y=LY + 14, size=60, color="dim"))]
P = r"\sum_{n=1}^{\infty}\frac{(x-1)^n}{n\cdot 2^n}"

V.line("Pip has a series with an x in it. He puts in two, and the totals settle near zero point six nine. Then he puts in four, and they explode. Which x are allowed?",
       r"$x=2$ works, $x=4$ *explodes*",
       (0, add("P", "tex", tex=P, x=480, y=560, size=120, align="center")), (.02, pip("wave")), (.2, add("t", "table", rows=[["terms", "$x=2$", "$x=4$"], ["2", "0.625", "2.6"], ["4", "0.682", "5.0"], ["8", "0.693", "14.1"], ["20", "0.693", "571.9"]], x=960, y=330, size=54, rowh=82, colw=[200, 220, 220], n=1)), (.26, set_("t", n=2)), (.34, set_("t", n=3)), (.42, set_("t", n=4)), (.5, hl("t", col=1, dur=1.5)), (.68, set_("t", n=5)), (.72, hl("t", col=2, dur=2)), (.75, pip("wow")), head=("The question", "Which x are allowed?"))
V.line("It's called a power series, and it has a centre. Here that's one, because of x minus one. Near the centre it converges. Too far away, it diverges.",
       r"Centre *1*: near it converges, far away it doesn't",
       (0, clear()), *line, (.25, dot("c", 1, "yellow")), (.27, num(1, "yellow")), (.5, add("in", "line", pts=[[PX(1) - 200, LY], [PX(1) + 200, LY]], color=3, width=16)), (.55, dot("d2", 2, 3)), (.55, num(2, 3)), (.8, dot("d4", 4, 4)), (.8, num(4, 4)), (.6, pip("point", look=[1100, 640])),
       (.05, add("P", "tex", tex=P, x=960, y=370, size=78, align="center")), head=("The idea", "A safe zone around the centre"))
V.line("How far may you go? That distance is the radius, capital R. Inside is safe. The two ends are open questions.",
       r"The *radius* $R$: how far from the centre?",
       (.05, rm("d2", "t2", "d4", "t4", "in")), (.15, add("R", "arrow", **{"from": [PX(1), LY - 60], "to": [PX(3), LY - 60]}, color="cyan", label="$R$", size=64)), (.55, add("in", "line", pts=[[PX(-1), LY], [PX(3), LY]], color=3, width=16)), (.75, add("q1", "text", text="?", x=PX(-1), y=LY + 90, size=84, align="center", color=2)), (.78, add("q2", "text", text="?", x=PX(3), y=LY + 90, size=84, align="center", color=2)), (.82, pip("think")), gap=.8)

V.line("The ratio test finds R. Divide the next term by this one. Nearly everything cancels.",
       r"$\left|\frac{a_{n+1}}{a_n}\right|$: next term over this term",
       (0, clear()), (.12, add("s", "steps", lines=[r"\left|\frac{(x-1)^{n+1}}{(n+1)\,2^{n+1}}\cdot\frac{n\,2^n}{(x-1)^n}\right|&=\frac{|x-1|}{2}\cdot\frac{n}{n+1}", r"&\to\ \frac{|x-1|}{2}", r"&<1\quad\text{if}\quad |x-1|<2"], x=170, y=390, size=72, lh=.65, n=1)), (.6, hl("s", line=0, dur=2)), (.8, pip("write")), head=("The method", "Ratio test for the inside"))
V.line("n over n plus one goes to one. What's left must be smaller than one. So the distance from x to one is smaller than two. R is two.",
       r"$|x-1|<2$, so *$R=2$*", (.1, set_("s", n=2)), (.45, set_("s", n=3)), (.72, hl("s", line=2, dur=2)), (.86, pip("nod")), gap=.9)

V.line("Two steps left from one: minus one. Two steps right: three. In between it converges. At the ends the ratio is exactly one, so the test says nothing. Put them in by hand.",
       r"Inside: $-1<x<3$. The ends: *by hand*",
       (0, clear()), *line, (.03, dot("c", 1, "yellow")), (.03, num(1, "yellow")), (.12, num(-1)), (.25, num(3)), (.34, add("in", "line", pts=[[PX(-1), LY], [PX(3), LY]], color=3, width=16)), (.55, dot("e1", -1, 2, 0)), (.57, dot("e2", 3, 2, 0)), (.75, hl("tm1", dur=2)), (.75, hl("t3", dur=2)), (.8, pip("point", look=[1200, 640])), head=("The example", "Now test both ends"))
V.line("x equals three. On top you get two to the n, and it cancels. One over n is left, and that diverges. So three is out.",
       r"$x=3$: $\sum\frac{2^n}{n\,2^n}=\sum\frac1n$ *diverges*",
       (.1, add("r3", "tex", tex=r"x=3:\ \ \sum\frac{2^n}{n\,2^n}=\sum\frac1n", x=960, y=400, size=92, align="center")), (.6, hl("r3", dur=1.8)), (.82, set_("e2", color=4)), (.84, cross("t3")), (.86, pip("nod")))
ZX = lambda m: 250 + 105*m; ZY = lambda v: 330 - 700*(v + .45)
V.line("x equals minus one. Now the signs jump: minus one, plus a half, minus a third. The totals go down, up, down. The steps get smaller and go to zero. So it settles.",
       r"$x=-1$: $\sum\frac{(-1)^n}{n}$, smaller and smaller *steps*",
       (0, clear()), (.03, add("ax", "line", pts=[[250, 270], [250, 810], [1580, 810]], color="dim", width=5)), (.05, add("r1", "tex", tex=r"-1+\frac12-\frac13+\frac14-\cdots", x=1130, y=735, size=66, align="center")),
       *[(.3 + .035*m, add(f"z{m}", "line", pts=[[ZX(m), ZY(Z[m - 1])], [ZX(m + 1), ZY(Z[m])]], color=0, width=6)) for m in range(1, 12)], *[(.29 + .035*m, add(f"p{m}", "shape", x=ZX(m), y=round(ZY(Z[m - 1])), r=12, fill=1, color=0, over=True)) for m in range(1, 13)],
       (.86, add("lim", "line", pts=[[250, ZY(-math.log(2))], [1580, ZY(-math.log(2))]], color=3, width=5, dash=True)), (.9, pip("wow")))
V.line("That's Leibniz: the signs switch, the sizes shrink to zero, so it converges. Minus one is in.",
       r"*Leibniz*: signs switch, sizes shrink to 0: converges",
       (.2, hl("r1", dur=2)), (.75, add("ok", "text", text="converges", x=1130, y=310, size=76, align="center", color=3)), (.85, pip("nod")), gap=.8)
V.line("Without the signs it would be one over n, and that diverges. So it only converges because of the signs. That's called conditionally convergent.",
       r"*Conditionally* convergent: $\sum|a_n|$ diverges",
       (.05, set_("r1", tex=r"1+\frac12+\frac13+\frac14+\cdots\ \to\infty")), (.08, hl("r1", dur=2, color=4)), (.6, set_("ok", text="conditionally convergent")), (.88, pip("write")), gap=.8)
V.line("So the answer: from minus one, included, to three, not included.",
       r"Interval of convergence: *$[-1,3)$*",
       (0, clear()), *line, (.05, add("in", "line", pts=[[PX(-1), LY], [PX(3), LY]], color=3, width=16)), (.1, num(-1, 3)), (.1, num(3, 4)), (.35, dot("e1", -1, 3)), (.75, add("e2", "shape", x=PX(3), y=LY, r=20, fill=1, color="#121A26", over=True)), (.76, dot("e3", 3, 4, 0)), (.5, add("I", "tex", tex=r"[-1,\,3)", x=960, y=430, size=140, align="center")), (.85, pip("cheer")), gap=1)

V.line("Pip would stop after the ratio test and write minus one to three, both open. He never tested the ends, and that costs points.",
       r"Ratio test only? Then the *ends* are missing.",
       (0, clear()), (.3, add("w", "tex", tex=r"(-1,\,3)", x=960, y=430, size=140, align="center")), (.05, pip("write")), (.72, cross("w")), (.74, pip("worried")), (.78, add("ok", "tex", tex=r"[-1,\,3)", x=960, y=690, size=140, align="center", color=3)), head=("Watch out", "Don't forget the ends", 4))
V.line("So: ratio test for the inside. Then put in both ends, and test two ordinary series by hand.",
       r"Inside: *ratio test*. Ends: *by hand*.",
       (0, clear()), (.06, add("a1", "text", text=r"1.  ratio test, limit $<1$: gives $R$", x=330, y=400, size=74)), (.35, add("a2", "text", text=r"2.  put in $x=a-R$ and $x=a+R$", x=330, y=550, size=74)), (.6, add("a3", "text", text=r"3.  test each one, then write $[$ or $)$", x=330, y=700, size=74, color=3)), (.88, pip("cheer")), head=("Remember", "Inside, then the ends", 3))
V.notes(understand="A power series is safe near its centre and breaks far away. The ratio test tells you how far you can go. At the two ends it says nothing, so you test them one by one.",
        remember=["Ratio test: solve lim |a_{n+1}/a_n| < 1 for |x − a|. That gives the radius R.", "Ends: put x = a − R and x = a + R in. Σ1/n diverges, Σ(−1)ⁿ/n converges (Leibniz).", "Absolutely convergent: Σ|a_n| converges too. Conditionally: only Σa_n converges."],
        trap="Writing the open interval without testing the ends, or measuring R from 0 and not from the centre a.",
        check=("Find the interval of convergence of Σ (x − 2)ⁿ/(n·3ⁿ), n from 1 to ∞.", "Ratio → |x − 2|/3 < 1, so R = 3 and the centre is 2: from −1 to 5. x = 5: Σ1/n diverges. x = −1: Σ(−1)ⁿ/n converges. Interval: **[−1, 5)**."))
V.save()
