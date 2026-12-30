from fractions import Fraction as Fr
from dsl import *
V = Video("calc-Q3", topic="Q3", title="Series: adding up for ever", next="Next: convergence tests", poster=1)
S = [sum(Fr(1, 2**k) for k in range(1, m + 1)) for m in range(1, 6)]
assert S[:4] == [Fr(1, 2), Fr(3, 4), Fr(7, 8), Fr(15, 16)] and Fr(1, 2)/(1 - Fr(1, 2)) == 1
t = lambda n: Fr(2, (n + 1)*(n + 3)); tot = lambda m: sum(t(n) for n in range(1, m + 1))
assert all(t(n) == Fr(1, n + 1) - Fr(1, n + 3) for n in range(1, 50)) and all(tot(m) == Fr(5, 6) - Fr(1, m + 2) - Fr(1, m + 3) for m in range(1, 50))
assert Fr(1, 2) + Fr(1, 3) == Fr(5, 6) and [t(n) for n in (1, 2, 3)] == [Fr(1, 4), Fr(2, 15), Fr(1, 12)]
assert Fr(1, 3) + Fr(1, 4) > Fr(1, 2) and sum(Fr(1, k) for k in range(5, 9)) > Fr(1, 2)
BX, BW, BY, BH = 240, 1340, 440, 170                # the whole pizza as a bar
def bite(k, y=BY, c=None):
    a, w = BX + BW*(1 - .5**(k - 1)), BW*.5**k
    return add(f"b{k}", "shape", kind="rect", x=round(a + w/2), y=y, w=round(w) - 6, h=BH - 14, rad=8, fill=.55, color=[2, 0, 3, 1, "yellow", "cyan"][k - 1] if c is None else c, over=True)
frame = add("bar", "shape", kind="rect", x=BX + BW/2, y=BY, w=BW + 12, h=BH, rad=14, fill=.03, color="dim")
lab = lambda k, y=BY: add(f"f{k}", "tex", tex=rf"\frac{{1}}{{{2**k}}}", x=round(BX + BW*(1 - .5**(k - 1)) + BW*.5**k/2), y=y + 16, size=56, align="center", over=True)

V.line("Eat half of a pizza. Then half of what's left. Then half of that, and so on for ever. How much do you eat in the end?",
       r"Half, then half of the rest, and so on *for ever*",
       (0, frame), (.02, pip("wave")), (.05, bite(1)), (.07, lab(1)), (.28, bite(2)), (.3, lab(2)), (.46, bite(3)), (.48, lab(3)), (.6, bite(4)), (.66, bite(5)), (.72, bite(6)), (.8, pip("think", say="yum")),
       head=("The question", "How much pizza is that?"))
V.line("Keep count. First a half. Then three quarters, seven eighths, fifteen sixteenths. The rest halves every time and goes to zero. So in the end it's one whole pizza.",
       r"Eaten so far: $\frac12,\ \frac34,\ \frac78,\ \frac{15}{16},\ \ldots\to$ *1*",
       *[(f, add(f"s{i}", "tex", tex=x, x=330 + 260*i, y=725, size=92, align="center")) for i, (f, x) in enumerate([(.12, r"\frac12"), (.24, r"\frac34"), (.34, r"\frac78"), (.42, r"\frac{15}{16}")])],
       (.8, add("s5", "tex", tex=r"\cdots\to 1", x=1420, y=725, size=92, align="center", color=3)), (.84, hl("bar", dur=2)), (.88, pip("wow")))

V.line("A sum that never ends is called a series. Nobody can add for ever. So you stop after n terms and write down the total so far, s n.",
       r"$s_n$ is the total so far, the *partial sum*",
       (0, clear()), (.03, add("e", "tex", tex=r"a_1+a_2+a_3+\cdots", x=960, y=370, size=104, align="center")), (.55, add("s", "tex", tex=r"s_n=a_1+a_2+\cdots+a_n", x=960, y=560, size=104, align="center", color="cyan")), (.8, hl("s", dur=1.8)), (.82, pip("point")), head=("The idea", "Watch the running total"))
V.line("Then watch where s n goes. If the totals settle on one number, the series converges, and that number is its sum.",
       r"$s_n\to s$: the series *converges*, its sum is $s$",
       (.2, add("l", "tex", tex=r"s_n\to s", x=960, y=760, size=120, align="center", color=3)), (.7, hl("l", dur=2)), (.8, pip("nod")), gap=.8)

V.line("In the pizza sum every term is the last one times one half. Always times the same r: that's a geometric series.",
       r"*Geometric*: always times the same $r$",
       (0, clear()), (.05, add("g", "tex", tex=r"S=a+ar+ar^2+ar^3+\cdots", x=960, y=370, size=96, align="center")), (.7, hl("g", dur=2)), (.8, pip("point")), head=("The rule", "First term over 1 − r"))
V.line("Leave out the first term, and the rest is the whole series again, times r. Solve for S: first term over one minus r. That works if r is between minus one and one.",
       r"$S=a+r\cdot S$, so $S=\dfrac{a}{1-r}$ if $|r|<1$",
       (.3, add("g2", "tex", tex=r"S=a+r\cdot S", x=960, y=520, size=96, align="center")), (.52, add("g3", "tex", tex=r"S=\frac{a}{1-r}\quad(|r|<1)", x=960, y=730, size=110, align="center", color=3)), (.75, hl("g3", dur=2)), (.88, pip("nod")), gap=.9)

rows = [(r"\tfrac12", r"\tfrac14"), (r"\tfrac13", r"\tfrac15"), (r"\tfrac14", r"\tfrac16"), (r"\tfrac15", r"\tfrac17")]
yy = [420, 545, 670, 795]
V.line("An exam example that isn't geometric. The trick: split the fraction. One over n plus one, minus one over n plus three.",
       r"*Split* it: $\frac{2}{(n+1)(n+3)}=\frac{1}{n+1}-\frac{1}{n+3}$",
       (0, clear()), (.08, add("q", "tex", tex=r"\sum_{n=1}^{\infty}\frac{2}{(n+1)(n+3)}", x=960, y=390, size=80, align="center")), (.55, add("q2", "tex", tex=r"=\ \sum_{n=1}^{\infty}\Big(\frac{1}{n+1}-\frac{1}{n+3}\Big)", x=960, y=670, size=80, align="center")), (.65, hl("q2", dur=2)), (.8, pip("write")), head=("The example", "A sum that eats itself"))
V.line("Write the first lines. One half minus one quarter. One third minus one fifth. One quarter minus one sixth. One fifth minus one seventh.",
       r"Put in $n=1,2,3,4$",
       (0, clear()), *[z for i, (p, m) in enumerate(rows) for z in [(.2 + .19*i, add(f"n{i}", "tex", tex=f"n={i + 1}", x=330, y=yy[i], size=58, color="dim")), (.21 + .19*i, add(f"p{i}", "tex", tex=p, x=640, y=yy[i], size=88, align="center")), (.27 + .19*i, add(f"m{i}", "tex", tex="-" + m, x=850, y=yy[i], size=88, align="center"))]])
V.line("Minus one quarter meets plus one quarter, and they're gone. The fifths too. Every minus meets its plus two lines later. That's telescoping.",
       r"Every minus finds its plus: *telescoping*",
       (.05, hl("m0", dur=1.5)), (.12, hl("p2", dur=1.5)), (.25, cross("m0")), (.27, cross("p2")), (.36, cross("m1")), (.4, cross("p3")), (.6, add("ar", "arrow", **{"from": [775, 455], "to": [690, 595]}, color="yellow", width=6)), (.85, pip("wow")))
V.line("Only one half and one third have no partner. At the end two tiny minuses are left, and they go to zero. One half plus one third: five sixths.",
       r"$\frac12+\frac13=\frac36+\frac26=$ *$\frac56$*",
       (.02, rm("ar")), (.05, set_("p0", tex=r"\color{green}{\tfrac12}")), (.12, set_("p1", tex=r"\color{green}{\tfrac13}")), (.32, add("sn", "tex", tex=r"s_n=\frac12+\frac13-\frac{1}{n+2}-\frac{1}{n+3}", x=1400, y=440, size=58, align="center")), (.45, hl("sn", dur=1.8)), (.72, add("r", "tex", tex=r"\frac12+\frac13=\frac56", x=1330, y=660, size=100, align="center", color=3)), (.88, pip("cheer")), gap=.9)

V.line("Now the trap. One plus a half plus a third plus a quarter. Pip says: the terms go to zero, so it converges. Wrong!",
       r"$\frac1n\to0$. Does the sum *converge*?",
       (0, clear()), (.1, add("h", "tex", tex=r"1+\frac12+\frac13+\frac14+\frac15+\frac16+\frac17+\frac18+\cdots", x=930, y=370, size=84, align="center")), (.5, pip("think")), (.62, add("w", "text", text="terms go to 0, so it converges", x=930, y=560, size=66, align="center")), (.88, cross("w")), (.9, pip("worried")), head=("Watch out", "Small terms are not enough", 4))
V.line("A third plus a quarter is more than a half. The next four together: again more than a half. There's always another half, so it grows for ever.",
       r"Always another $\frac12$: it *diverges*",
       (0, rm("w")), (.06, add("h1", "tex", tex=r"\frac13+\frac14>\frac12", x=470, y=590, size=84, align="center", color=2)), (.36, add("h2", "tex", tex=r"\frac15+\frac16+\frac17+\frac18>\frac12", x=1200, y=590, size=84, align="center", color=2)), (.72, add("h3", "tex", tex=r"s_n\to\infty", x=930, y=780, size=96, align="center", color=4)), (.8, pip("nod")), gap=.8)
V.line("So: if the terms don't go to zero, it diverges. If they do, you know nothing yet. Then look: geometric, or telescoping?",
       r"Terms $\not\to0$: *diverges*. Terms $\to0$: keep looking.",
       (0, clear()), (.06, add("a1", "text", text=r"$a_n\not\to 0$: diverges, done", x=330, y=390, size=74, color=4)), (.38, add("a2", "text", text=r"$a_n\to 0$: you know nothing yet", x=330, y=530, size=74)), (.68, add("a3", "text", text=r"geometric: $\frac{a}{1-r}$ if $|r|<1$", x=330, y=670, size=74, color=3)), (.84, add("a4", "text", text="telescoping: split, then cancel", x=330, y=800, size=74, color=3)), (.9, pip("cheer")), head=("Remember", "Watch the running total", 3))
V.notes(understand="You can't add for ever. So you look at the total after n terms. If these totals settle on one number, that number is the sum of the series.",
        remember=["Partial sums: s_n = a₁ + … + a_n. The series converges to s if s_n → s.", "Geometric: first term/(1 − r) if |r| < 1. For |r| ≥ 1 it diverges.", "Divergence test: a_n does not go to 0 ⇒ the series diverges. It never proves convergence."],
        trap="The terms go to 0, so it converges. No: 1 + 1/2 + 1/3 + … has terms going to 0 and still grows to ∞.",
        check=("Find the sum if there is one.  a) 6 + 2 + 2/3 + 2/9 + …  b) Σ n/(2n + 1), n from 1 to ∞", "a) Geometric with first term 6 and r = 1/3: 6/(1 − 1/3) = 6·3/2 = **9**.  b) The terms go to 1/2 and not to 0, so it **diverges**."))
assert Fr(6)/(1 - Fr(1, 3)) == 9 and Fr(2)/6 == Fr(1, 3) == Fr(2, 9)/Fr(2, 3)
V.save()
