from math import sqrt
import sympy as sp
from dsl import *
V = Video("calc-L2", topic="L2", title="Computing limits: 0/0", next="Next: asymptotes", poster=8)
x = sp.symbols("x"); F = x/(sp.sqrt(1 + 3*x) - 1)
assert sp.limit(F, x, 0) == sp.Rational(2, 3)
f = lambda t: t/(sqrt(1 + 3*t) - 1); h = lambda t: (sqrt(1 + 3*t) + 1)/3
assert [f"{f(t):.4f}" for t in (.1, .01, .001)] == ["0.7134", "0.6716", "0.6672"] and all(abs(f(t) - h(t)) < 1e-9 for t in (-.3, .5, 1.9))
assert sp.factor(x**2 + x - 12) == (x - 3)*(x + 4) and 3 + 4 == 7
assert sp.expand((sp.sqrt(1 + 3*x) - 1)*(sp.sqrt(1 + 3*x) + 1)) == 3*x
OX, OY, U, Q = 480, 800, 520, 400
P = lambda a, b=0: [round(OX + U*a), round(OY - Q*b)]
frac = r"\frac{x}{\sqrt{1+3x}-1}"

V.line("Put zero into this fraction. The top is zero. The root of one is one, minus one: the bottom is zero too. The calculator says error. So is there no answer?",
       r"At $x=0$: *0/0*",
       (0, add("f", "tex", tex=r"\lim_{x\to0}" + frac, x=620, y=520, size=130, align="center")), (.03, pip("wave")), (.55, add("z", "tex", tex=r"\to\ \frac00", x=1180, y=520, size=130, color=4)), (.7, pip("worried")), (.85, pip("think")), head=("The question", "Zero over zero: what now?"))
V.line("Don't stand on zero. Come close to it. At zero point one you get about zero point seven one. At zero point zero one, zero point six seven. It's heading somewhere.",
       r"Close to 0, the values *settle*",
       (0, rm("z")), (.02, move("f", x=960, y=370, s=.75)), (.2, add("t", "table", rows=[["$x$", "0.1", "0.01", "0.001"], [r"value", "0.7134", "0.6716", "0.6672"]], x=360, y=580, size=60, rowh=110, colw=[240, 320, 320, 320], n=2)), (.45, hl("t", row=1, col=1, dur=1.4)), (.72, hl("t", row=1, col=2, dur=1.4)), (.9, hl("t", row=1, col=3, dur=1.4)), (.9, pip("wow")), head=("The idea", "The answer is hiding"))
V.line("And here's the picture. A smooth curve with one tiny hole. So zero over zero doesn't mean no answer. It means: I can't see it yet, rewrite me first.",
       r"0/0 means: *rewrite first*",
       (0, clear()), (.03, add("ax", "line", pts=[P(-.5), P(2.1)], color="dim", width=4)), (.03, add("ay", "line", pts=[P(0, -.08), P(0, 1.36)], color="dim", width=4)), (.08, add("c1", "line", pts=curve(h, -1/3, -.031, OX, OY, U, Q), color=0, width=9)), (.1, add("c2", "line", pts=curve(h, .031, 2, OX, OY, U, Q), color=0, width=9)), (.2, add("h", "shape", x=P(0)[0], y=P(0, 2/3)[1], r=16, fill=0, color="yellow", over=True)), (.24, hl("h", dur=2)),
       (.3, add("q", "text", text="?", x=P(0)[0] - 44, y=P(0, 2/3)[1] - 14, size=80, align="right", color="yellow")), (.05, add("fl", "tex", tex=frac, x=1140, y=640, size=76, color=0)), (.8, pip("point")))

V.line("An easy one first. At three, this is zero over zero. Why? Because the same zero hides in the top and in the bottom. Factor, and you see it: x minus three.",
       r"The *same zero* hides above and below",
       (0, clear()), (.05, add("f", "tex", tex=r"\frac{x^2+x-12}{x-3}", x=260, y=400, size=88)), (.25, add("z", "tex", tex=r"\to\ \frac00", x=880, y=400, size=88, color=4)), (.38, pip("think")), (.68, rm("f", "z")), (.68, add("s", "steps", lines=[r"\frac{x^2+x-12}{x-3}&=\frac{(x-3)(x+4)}{x-3}", r"&=x+4", r"&\to 3+4=7"], x=260, y=400, size=88, lh=.6)), (.88, hl("s", line=0, dur=1.6)), head=("The rule", "Find the hidden zero, cancel it"))
V.line("Cancel it. That's allowed, because x comes close to three but never is three. Now put three in: seven.",
       r"$x\neq3$, so you may *cancel*. $3+4=$ *7*", (.05, set_("s", n=2)), (.75, set_("s", n=3)), (.85, hl("s", line=2, dur=1.6)), (.88, pip("nod")), gap=.9)

V.line("Now our fraction. The zero sits behind a root, and you can't factor that. So get rid of the root.",
       r"A *root* minus a number: nothing to factor",
       (0, clear()), (.05, add("s", "steps", lines=[r"\frac{x}{\sqrt{1+3x}-1}&=\frac{x}{\sqrt{1+3x}-1}\cdot\frac{\sqrt{1+3x}+1}{\sqrt{1+3x}+1}", r"&=\frac{x\,(\sqrt{1+3x}+1)}{(1+3x)-1}", r"&=\frac{x\,(\sqrt{1+3x}+1)}{3x}", r"&=\frac{\sqrt{1+3x}+1}{3}"], n=0, x=170, y=320, size=58, lh=.34)), (.05, add("f", "tex", tex=frac, x=170, y=320, size=58)), (.8, pip("think")), head=("The example", "Get rid of the root"))
V.line("The trick: multiply top and bottom by the same thing, but with a plus. It's called the conjugate. Top and bottom are the same, so that's times one.",
       r"Multiply by the *conjugate*: the sign flips",
       (.12, rm("f")), (.12, set_("s", n=1)), (.6, hl("s", line=0, dur=1.6)), (.85, pip("nod")))
V.line("Why does it help? Minus times plus gives a square minus a square. So the root goes away: one plus three x, minus one. That's three x.",
       r"$(\sqrt{A}-1)(\sqrt{A}+1)=A-1$", (.3, set_("s", n=2)), (.8, set_("s", n=3)), (.88, hl("s", line=2, dur=1.6)), gap=.8)
V.line("There's the hidden zero: x above, and x below. Cancel it. Put zero in: root of one plus one is two. Two thirds. That's what the table told us: zero point six six seven.",
       r"$\dfrac{1+1}{3}=$ *$\dfrac23$* $\approx0.667$", (.12, hl("s", line=2, dur=1.5)), (.3, set_("s", n=4)), (.58, add("r", "tex", tex=r"\to\ \frac23", x=1200, y=690, size=110, color=3, over=True)), (.7, hl("r", dur=2)), (.85, pip("cheer")), gap=1)

V.line("Two things to avoid. Never write zero over zero equals zero. We've just seen two thirds, and seven. It can be anything.",
       r"0/0 is *not* 0",
       (0, clear()), (.15, add("w", "tex", tex=r"\frac00=0", x=560, y=500, size=130, align="center")), (.4, cross("w")), (.45, pip("worried")), head=("Watch out", "What 0/0 is not", 4))
V.line("And five over zero is a different story. Only the bottom is zero, so nothing cancels. The values shoot off to plus or minus infinity.",
       r"$\frac50$: nothing to cancel, it goes to $\pm\infty$", (.05, add("v", "tex", tex=r"\frac50\ \to\ \pm\infty", x=1270, y=500, size=130, align="center", color=2)), (.6, hl("v", dur=1.6)), gap=.9)
V.line("So: always put the number in first. Is it zero over zero? Then rewrite. Polynomials: factor. A root: use the conjugate. Cancel, and put the number in again.",
       r"0/0? *Rewrite, cancel, put in again*",
       (0, clear()), (.05, add("a1", "text", text="1.  put the number in", x=330, y=360, size=74)), (.35, add("a2", "text", text="2.  0/0?  Rewrite:", x=330, y=480, size=74)), (.48, add("a3", "text", text="polynomials: factor", x=430, y=580, size=62, color="cyan")), (.6, add("a4", "text", text="a root: conjugate", x=430, y=670, size=62, color="cyan")), (.75, add("a5", "text", text="3.  cancel, put it in again", x=330, y=790, size=74)), (.9, pip("cheer")), head=("Remember", "Rewrite first", 3))
V.notes(understand="0/0 means that the same zero hides in the top and in the bottom. Rewrite the fraction until you can cancel it. Then you can put the number in.",
        remember=["Put the number in first. If there is no 0 in the bottom, you are done.", "0/0: factor polynomials, use the conjugate for roots, make one fraction out of two.", "sin x/x → 1 for x → 0."],
        trap="Writing 0/0 = 0 or \"does not exist\". 0/0 is not an answer yet.",
        check=("Find the limit of (√(4 + x) − 2)/x for x → 0.", "It is 0/0. Multiply top and bottom by √(4 + x) + 2: the top becomes (4 + x) − 4 = x. Cancel x: 1/(√(4 + x) + 2) → 1/(2 + 2) = **1/4**."))
assert sp.limit((sp.sqrt(4 + x) - 2)/x, x, 0) == sp.Rational(1, 4)
V.save()
