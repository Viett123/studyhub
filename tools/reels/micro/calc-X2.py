import sympy as sp
from dsl import *
V = Video("calc-X2", topic="X2", title="The past exam: sequences", next="Next: the lecturer's board methods", poster=5)
n = sp.symbols("n", positive=True)
a = (4*n + 3)/(2*n + 5)
assert sp.expand(2*(2*n + 5) - 7) == 4*n + 3 and sp.simplify(a - (2 - 7/(2*n + 5))) == 0
assert a.subs(n, 1) == 1 and sp.limit(a, n, sp.oo) == 2 and sp.simplify(sp.diff(a, n) - 14/(2*n + 5)**2) == 0
assert all(1 <= a.subs(n, k) < a.subs(n, k + 1) < 2 for k in range(1, 40)) and sp.expand(4*(2*n + 5) - 2*(4*n + 3)) == 14
N = 19; X, Y, U, W = 230, 830, 66, 235              # origin, one step to the right, one unit up
D = lambda k: add(f"d{k}", "shape", x=X + U*k, y=round(Y - W*float(a.subs(n, k))), r=12, fill=1, color=0, over=True)
F = r"a_n=2-\frac{7}{2n+5}"

V.line("A real exam question, five of the ten points. Is this sequence bounded and monotone? Does it converge, and to what?",
       r"Bounded? Monotone? *Limit?* Justify your answer.",
       (0, add("q", "tex", tex=r"a_n=\frac{4n+3}{2n+5}", x=960, y=430, size=130, align="center")), (.02, pip("wave")), (.2, add("p", "text", text="5 of 10 points", x=1560, y=300, size=54, align="center", color="yellow")), (.4, add("q1", "text", text="bounded?", x=430, y=720, size=70, align="center")), (.52, add("q2", "text", text="monotone?", x=880, y=720, size=70, align="center")), (.72, add("q3", "text", text="limit?", x=1310, y=720, size=70, align="center")), head=("The question", "Five points"))
V.line("Pip writes: it clearly gets bigger. Is that true? Yes. Does it bring the points? No. The paper says, justify your answer, and Pip gives no reason.",
       r"True, but there's *no reason*",
       (.02, rm("q1", "q2", "q3")), (.05, pip("write")), (.08, add("w", "text", text="\"It clearly gets bigger.\"", x=960, y=700, size=80, align="center")), (.5, cross("w")), (.52, pip("worried")), (.85, hl("p", dur=1.5)), gap=.8)
V.line("So every claim needs a because. Three sentences, three reasons: monotone, bounded, limit.",
       r"Three sentences, each with a *because*",
       (0, clear()), (.05, add("cb", "text", text="claim  +  because", x=960, y=310, size=70, align="center", color="yellow")), *[z for i, (f, t) in enumerate([(.45, "monotone"), (.63, "bounded"), (.8, "limit")]) for z in [(f, add(f"b{i}", "text", text=t, x=420, y=470 + 140*i, size=84, color="cyan")), (f + .04, add(f"c{i}", "text", text="because …", x=930, y=470 + 140*i, size=76))]], (.1, pip("point")), (.92, pip("nod")), head=("The idea", "Claim, because"))

V.line("First make n easier to see. Two times the bottom is four n plus ten. We only have four n plus three. That's seven less.",
       r"$4n+3=2(2n+5)-$ *7*",
       (0, clear()), (.05, add("s", "steps", lines=[r"a_n&=\frac{4n+3}{2n+5}", r"&=\frac{2(2n+5)-7}{2n+5}", r"&=2-\frac{7}{2n+5}"], x=200, y=355, size=82, lh=.45, n=1)), (.32, add("h", "tex", tex=r"2(2n+5)=4n+10", x=1000, y=370, size=70, color="yellow")), (.8, set_("s", n=2)), (.88, pip("write")), head=("The method", "n in one place only"))
V.line("Divide, and you get two minus seven over two n plus five. Now n stands in one place only. You start at two and take a piece away.",
       r"$a_n=2-\dfrac{7}{2n+5}$: 2 *minus a piece*",
       (.1, set_("s", n=3)), (.4, hl("s", line=2, dur=2.5)), (.65, rm("h")), (.7, add("h2", "text", text="2 minus a piece", x=1000, y=750, size=70, color=3)), (.88, pip("nod")), gap=.8)
V.line("Here's the picture. The dots climb, the piece gets smaller, and two is the ceiling. That's what the three sentences must say.",
       r"The *piece* up to 2 gets smaller and smaller",
       (0, clear()), (.03, add("ax", "line", pts=[[X, 260], [X, Y], [X + U*(N + 1), Y]], color="dim", width=5)), (.03, add("nl", "text", text="$n$", x=X + U*(N + 1) + 16, y=Y - 14, size=50, color="dim")), *[(.12 + .018*k, D(k)) for k in range(1, N + 1)],
       (.05, add("L", "line", pts=[[X, Y - 2*W], [X + U*(N + 1), Y - 2*W]], color=3, width=5, dash=True)), (.05, add("L2", "text", text="2", x=X - 30, y=Y - 2*W + 18, size=56, align="right", color=3)), (.05, add("L1", "text", text="1", x=X - 30, y=Y - W + 18, size=56, align="right", color="dim")),
       *[(.38 + .03*i, add(f"g{k}", "line", pts=[[X + U*k, round(Y - 2*W) + 5], [X + U*k, round(Y - W*float(a.subs(n, k))) - 16]], color=2, width=6)) for i, k in enumerate((1, 2, 3, 5, 7))], (.62, hl("L", dur=2)), (.85, pip("point", look=[900, 400])))

paper = [(0, clear()), (.01, add("sh", "shape", kind="rect", x=875, y=553, w=1500, h=630, rad=18, fill=.05, color="dim")), (.02, add("f", "tex", tex=F, x=170, y=332, size=56, color="yellow"))]
S = lambda id, y, t, **k: add(id, "text", text=t, x=170, y=y, size=48, **k)
V.line("Now write. Sentence one. When n grows, two n plus five grows, so seven over it shrinks. You take away less each time. So the sequence is strictly increasing.",
       r"Bottom grows, the piece shrinks: *increasing*",
       *paper, (.18, S("a1", 445, r"$2n+5$ grows, so $\frac{7}{2n+5}$ shrinks. So $a_n$ is *strictly increasing*.")), (.55, hl("a1", dur=2)), (.88, pip("nod")), head=("The example", "Write three sentences"))
V.line("Sentence two. You always take something away, so every term is below two. It's increasing, so the first term is the smallest. Put in one: seven over seven is one.",
       r"$a_1=\frac{4+3}{2+5}=1$, so $1\leq a_n<2$",
       (.1, S("a2", 545, r"$\frac{7}{2n+5}>0$, so $a_n<2$. Increasing, so $a_n\geq a_1=1$.")), (.8, set_("a2", text=r"$\frac{7}{2n+5}>0$, so $a_n<2$. Increasing, so $a_n\geq a_1=1$. *Bounded*.")), (.9, pip("write")))
V.line("Sentence three. Bounded and monotone, so it converges. Write the name down: Monotone Convergence Theorem. The piece goes to zero, so the limit is two.",
       r"$\frac{7}{2n+5}\to0$, so $\lim a_n=$ *2*",
       (.08, S("a3", 640, r"Bounded and monotone, so $a_n$ is *convergent*")), (.4, S("a4", 725, r"by the *Monotone Convergence Theorem*.")), (.68, S("a5", 815, r"$\frac{7}{2n+5}\to 0$, so $\lim a_n=2$.")), (.85, hl("a5", dur=2)), (.88, pip("cheer")), gap=1)

V.line("You don't see the trick in the exam? Then take the derivative of the same formula. Fourteen over a square is positive, so it's increasing.",
       r"Plan B: $f'(x)=\dfrac{14}{(2x+5)^2}>0$",
       (0, clear()), (.1, add("d1", "tex", tex=r"f(x)=\frac{4x+3}{2x+5}", x=960, y=390, size=92, align="center")), (.4, add("d2", "tex", tex=r"f'(x)=\frac{4(2x+5)-2(4x+3)}{(2x+5)^2}=\frac{14}{(2x+5)^2}>0", x=960, y=680, size=78, align="center", color=3)), (.65, hl("d2", dur=2)), (.88, pip("nod")), head=("The method", "Plan B: the derivative"))
V.line("One more trap. Pip writes: bounded, because it's below two. That's only the ceiling. Bounded needs a floor too, so write both numbers.",
       r"Bounded $=$ *floor and ceiling*",
       (0, clear()), (.18, add("w", "tex", tex=r"a_n<2", x=960, y=430, size=130, align="center")), (.42, cross("w")), (.45, pip("worried")), (.68, add("ok", "tex", tex=r"1\leq a_n<2", x=960, y=700, size=130, align="center", color=3)), (.8, hl("ok", dur=2)), head=("Watch out", "Only half of bounded", 4))
V.line("So: rewrite, then three sentences. Monotone, bounded, convergent with its limit. Each one with a because, and the name of the theorem.",
       r"*Claim, because*, name of the theorem",
       (0, clear()), (.05, add("r0", "text", text=r"rewrite: $n$ in one place", x=330, y=370, size=74)), (.3, add("r1", "text", text="1.  monotone, because …", x=330, y=500, size=74)), (.42, add("r2", "text", text="2.  bounded: floor and ceiling, because …", x=330, y=630, size=74)), (.55, add("r3", "text", text="3.  so it converges (theorem), limit $L$", x=330, y=760, size=74, color=3)), (.9, pip("cheer")), head=("Remember", "Claim, because, theorem", 3))
V.notes(understand="The points are for the reasons. Write a_n so that n stands in one place only. Then you can read off that it climbs, that it stays between two numbers, and where it goes.",
        remember=["Rewrite: (4n + 3)/(2n + 5) = 2 − 7/(2n + 5). Or show f′(x) > 0.", "Bounded means a floor and a ceiling: 1 ≤ a_n < 2.", "Bounded + monotone ⇒ convergent. Write the name: Monotone Convergence Theorem."],
        trap="\"It clearly gets bigger\" without a reason, or only one bound. Both cost points.",
        check=("a_n = (6n + 1)/(2n + 3), n ≥ 1. Show that it is monotone and bounded, and find the limit.", "6n + 1 = 3(2n + 3) − 8, so a_n = 3 − 8/(2n + 3). 2n + 3 grows, so 8/(2n + 3) shrinks: strictly increasing. So a_n ≥ a₁ = 7/5, and a_n < 3: bounded. By the Monotone Convergence Theorem it converges, and the limit is **3**."))
b = (6*n + 1)/(2*n + 3); assert sp.simplify(b - (3 - 8/(2*n + 3))) == 0 and b.subs(n, 1) == sp.Rational(7, 5) and sp.limit(b, n, sp.oo) == 3
V.save()
