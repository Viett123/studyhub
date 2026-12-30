import sympy as sp
from fractions import Fraction as Fr
from dsl import *
V = Video("calc-Q2", topic="Q2", title="Bounded and monotone", next="Next: series", poster=3)
A = [Fr(2)]
for _ in range(9): A.append(1/(3 - A[-1]))
assert A[:4] == [2, 1, Fr(1, 2), Fr(2, 5)] and f"{float(A[4]):.3f}" == "0.385" and all(p > q > 0 for p, q in zip(A, A[1:]))
L = sp.symbols("L"); lo, hi = sorted(sp.solve(L**2 - 3*L + 1, L), key=float)
assert sp.expand(L*(3 - L) - 1) == -(L**2 - 3*L + 1).expand() and lo == (3 - sp.sqrt(5))/2 and f"{float(lo):.3f} {float(hi):.2f}" == "0.382 2.62"
assert (1/Fr(3), 1/Fr(1)) == (Fr(1, 3), 1)         # 1 <= 3 - a < 3 for 0 < a <= 2, so 1/3 < next <= 1
assert sp.solve(L - 2*L, L) == [0] and [2**k for k in range(5)] == [1, 2, 4, 8, 16]
X, Y, U, W = 250, 810, 165, 200; N = 7              # origin, one step to the right, one unit up
P = lambda k, v: [X + U*k, round(Y - W*float(v))]
axes = [(.02, add("ax", "line", pts=[[X, 250], [X, Y], [X + U*8, Y]], color="dim", width=5)), (.03, add("y2", "text", text="2", x=X - 28, y=P(0, 2)[1] + 18, size=52, align="right", color="dim")), (.03, add("y0", "text", text="0", x=X - 28, y=Y + 16, size=52, align="right", color="dim")), (.03, add("nl", "text", text="$n$", x=X + U*8 + 20, y=Y + 14, size=54, color="dim"))]
dot = lambda k, c=2: add(f"d{k}", "shape", x=P(k, A[k-1])[0], y=P(k, A[k-1])[1], r=15, fill=1, color=c, over=True)
stair = lambda k: add(f"s{k}", "line", pts=[[P(k, 0)[0] + 17, P(k, A[k-1])[1]], P(k + 1, A[k-1]), [P(k + 1, 0)[0], max(P(k, A[k-1])[1], P(k, A[k])[1] - 17)]], color="dim", width=5)

V.line("Start with two. The next number is always one over three minus the last one. Where does this end? You can't put in a huge n, because there's no formula with n.",
       r"Each term comes from the *one before*",
       (0, add("r1", "tex", tex=r"a_1=2", x=960, y=390, size=120, align="center")), (.02, pip("wave")), (.14, add("r2", "tex", tex=r"a_{n+1}=\frac{1}{3-a_n}", x=960, y=670, size=130, align="center")), (.45, hl("r2", dur=2)), (.6, pip("worried")), head=("The question", "Where does it end?"))
V.line("So just compute. Three minus two is one, so you get one. Three minus one is two, so one half. Then zero point four, then zero point three eight five.",
       r"$\frac{1}{3-2}=1,\quad\frac{1}{3-1}=\frac12$, and so on",
       (0, clear()), (.02, add("t", "tiles", cells=["2", "", "", "", ""], cell=230, size=68, x=330, y=400)), *[(.03, add(f"u{i}", "tex", tex=f"a_{i + 1}", x=446 + 240*i, y=720, size=62, align="center", color="dim")) for i in range(5)], (.3, set_("t", i=1, val="1")), (.58, set_("t", i=2, val=r"$\frac12$")), (.72, set_("t", i=3, val="0.4")), (.85, set_("t", i=4, val="0.385")), (.88, pip("write")))
V.line("Draw it. The dots only go down, like on stairs. But there's a floor at zero, and they never get below it.",
       r"Only *down*, but never through the *floor*",
       (0, clear()), *axes, *[(.12 + .05*(k - 1), dot(k)) for k in range(1, N + 1)], *[(.15 + .05*(k - 1), stair(k)) for k in range(1, N)], (.6, add("fl", "line", pts=[[X, Y], [X + U*8, Y]], color=3, width=10)), (.63, add("ft", "text", text="floor", x=X + U*7.95, y=Y - 34, size=54, align="right", color=3)), (.85, pip("point", look=[1200, 790])),
       head=("The idea", "Stairs with a floor"))
V.line("Always down, but never through the floor? Then the steps can't stay big. The dots have to settle somewhere.",
       r"The steps can't stay big: it *has to settle*",
       *[(.4 + .06*k, hl(f"d{k}", dur=1)) for k in range(3, N + 1)], (.86, pip("nod")), gap=.8)

V.line("That's the theorem. Monotone means it goes in one direction only. Bounded means there's a floor and a ceiling. Both together: it converges.",
       r"The *monotone convergence theorem* (Weierstrass)",
       (0, clear()), (.14, add("m", "text", text="*monotone*: only up, or only down", x=960, y=390, size=76, align="center")), (.42, add("b", "text", text="*bounded*: a floor and a ceiling", x=960, y=530, size=76, align="center")), (.72, add("c", "text", text=r"both $\Rightarrow$ it converges", x=960, y=710, size=92, align="center", color=3)), (.88, pip("cheer")), head=("The rule", "One direction, plus a wall"))

V.line("Now the proof. Step one, bounded. Is every term above zero and at most two? The first one is two. Fine.",
       r"Step 1, *bounded*: is $0<a_n\leq2$ for every $n$?",
       (0, clear()), (.08, add("h1", "text", text=r"1.  bounded:  $0<a_n\leq 2$", x=200, y=330, size=76, color="cyan")), (.75, add("k1", "text", text=r"start: $a_1=2$", x=290, y=450, size=62)), (.85, add("ok", "mark", kind="yes", x=760, y=430, size=60)), head=("The example", "Bounded, monotone, solve"))
V.line("If one term is inside, three minus it lies between one and three. One over that lies between one third and one. So the next term is inside too. Then all are.",
       r"One inside, so the *next one* inside too: *induction*",
       (.12, add("k2", "tex", tex=r"0<a_n\leq2\ \Rightarrow\ 1\leq 3-a_n<3", x=290, y=570, size=66)), (.38, add("k3", "tex", tex=r"\Rightarrow\ \tfrac13<a_{n+1}\leq 1", x=290, y=690, size=66)), (.68, hl("k3", dur=2)), (.85, pip("nod")))
V.line("Step two, monotone. The first step goes down, from two to one. A smaller term makes the bottom bigger, so the next fraction is smaller again. It keeps going down.",
       r"Step 2, *monotone*: smaller $a_n$, bigger bottom, smaller fraction",
       (0, clear()), (.05, add("h2", "text", text=r"2.  monotone:  $a_{n+1}<a_n$", x=200, y=330, size=76, color="cyan")), (.18, add("k1", "text", text=r"start: $a_2=1<2=a_1$", x=290, y=460, size=62)), (.4, add("k2", "tex", tex=r"a_{n+1}<a_n\ \Rightarrow\ 3-a_{n+1}>3-a_n", x=290, y=590, size=66)), (.65, add("k3", "tex", tex=r"\Rightarrow\ \frac{1}{3-a_{n+1}}<\frac{1}{3-a_n}", x=290, y=740, size=66)), (.85, pip("nod")))
V.line("So a limit exists. Only now may you call it L. Far out, this term and the next one are both L. So L equals one over three minus L.",
       r"Step 3: now the limit exists, so *solve* for $L$",
       (0, clear()), (.05, add("h3", "text", text=r"3.  solve:  $a_n\to L$ and $a_{n+1}\to L$", x=200, y=330, size=76, color="cyan")), (.6, add("s", "steps", lines=[r"L&=\frac{1}{3-L}", r"L^2-3L+1&=0", r"L&=\frac{3\pm\sqrt5}{2}"], x=420, y=490, size=72, lh=.4, n=1)), (.85, pip("write")))
V.line("Multiply out and use the quadratic formula. Two answers: about two point six two, and zero point three eight two.",
       r"$L\approx2.62$ or $L\approx$ *0.382*",
       (.08, set_("s", n=2)), (.28, set_("s", n=3)), (.6, add("v1", "text", text="2.62", x=1330, y=560, size=84)), (.8, add("v2", "text", text="0.382", x=1330, y=700, size=84)))
V.line("But it starts at two and goes down. So two point six two is out. The limit is three minus root five, over two.",
       r"$L=\dfrac{3-\sqrt5}{2}\approx$ *0.382*", (.3, cross("v1")), (.6, hl("v2", dur=2.5)), (.85, pip("cheer")), gap=.9)

V.line("Why not solve straight away? Take one, two, four, eight, always doubling. L equals two L gives zero. But the numbers run to infinity. There is no limit at all.",
       r"$L=2L$ gives 0, but *there is no limit*",
       (0, clear()), (.2, add("t", "tiles", cells=["1", "2", "4", "8", "16"], cell=170, size=72, x=480, y=330)), (.48, add("e", "tex", tex=r"L=2L\ \Rightarrow\ L=0", x=905, y=700, size=100, align="center")), (.68, cross("e")), (.72, pip("worried")), head=("Watch out", "Solving too early", 4))
V.line("So: first bounded, then monotone. Then the limit exists, and you may solve for L. Keep the answer that fits.",
       r"*Bounded, monotone, solve*. Keep the $L$ that fits.",
       (0, clear()), (.08, add("a1", "text", text="1.  bounded: a floor and a ceiling", x=330, y=370, size=74)), (.24, add("a2", "text", text="2.  monotone: one direction", x=330, y=500, size=74)), (.45, add("a3", "text", text="3.  put $L$ on both sides and solve", x=330, y=630, size=74)), (.8, add("a4", "text", text="4.  keep the $L$ inside the bounds", x=330, y=760, size=74, color=3)), (.88, pip("cheer")), head=("Remember", "First prove, then solve", 3))
V.notes(understand="A sequence that only goes down but never through a floor has to settle somewhere. That tells you the limit exists. After that you may calculate it.",
        remember=["Bounded + monotone ⇒ convergent (Weierstrass, monotone convergence theorem).", "Recursive rule: 1. bounded by induction, 2. monotone, 3. solve L = f(L) and keep the root inside the bounds.", "Squeeze: b_n ≤ a_n ≤ c_n and both outer ones → L, then a_n → L."],
        trap="Solving L = f(L) before you know that a limit exists. The equation can give a number even when the sequence runs to infinity.",
        check=("a₁ = 1, a_{n+1} = √(a_n + 6). You may use that it is increasing and that 0 < a_n < 3. Does it converge, and to what?", "Increasing and bounded, so it converges. L = √(L + 6) gives L² − L − 6 = 0, so (L − 3)(L + 2) = 0. L can't be negative, so **L = 3**."))
assert sorted(sp.solve(L**2 - L - 6, L)) == [-2, 3]
V.save()
