from math import pi, sqrt
from dsl import *
V = Video("calc-D6", topic="D6", title="Linear approximation", next="Next: related rates", poster=3)
f = sqrt; d = lambda x: 1/(2*sqrt(x)); L = lambda x: f(4) + d(4)*(x - 4)
assert d(4) == .25 and round(L(4.1), 6) == 2.025 and f"{f(4.1):.4f}" == "2.0248" and f"{f(4.1):.3f}" == "2.025" and L(4.1) > f(4.1)
assert L(9) == 3.25 and f(9) == 3
dV = 4*pi*10**2*.05; Vol = 4/3*pi*1000
assert abs(dV - 20*pi) < 1e-9 and f"{dV:.1f} {Vol:.0f} {100*dV/Vol:.2f}" == "62.8 4189 1.50"
assert round(5 + 1/10, 6) == 5.1 and f"{sqrt(26):.3f}" == "5.099" and d(25) == .1
OX, OY, U, Q = 220, 790, 128, 150                                      # the whole curve
P = lambda x, y=0: [round(OX + U*x, 1), round(OY - Q*y, 1)]
ZX, ZY, Z = 480, 560, 11.6                                             # the same picture, 11.6 times bigger, centred on (4, 2)
W = lambda x, y: [round(ZX + Z*U*(x - 4), 1), round(ZY - Z*Q*(y - 2), 1)]
dot = lambda id, p, c="yellow": add(id, "shape", x=p[0], y=p[1], r=14, fill=1, color=c, over=True)
R = 880

V.line("The square root of four point one. No calculator. Pip bets he can get three decimals in ten seconds. Do you take the bet?",
       r"$\sqrt{4.1}$ in your head? *Take the bet?*",
       (0, add("q", "tex", tex=r"\sqrt{4.1}=\ ?", x=960, y=580, size=190, align="center")), (.05, pip("wave")), (.45, pip("nod", say="easy")), (.8, hl("q", dur=1.5)), head=("The question", "A root without a calculator"))
V.line("He knows one thing. The root of four is two. And four point one is very close to four. So the answer is a bit more than two. But how much more?",
       r"$\sqrt4=2$, so $\sqrt{4.1}=2+$ *a little*", (.02, move("q", y=430)), (.15, add("k", "tex", tex=r"\sqrt{4}=2", x=960, y=670, size=150, align="center", color=3)), (.65, set_("q", tex=r"\sqrt{4.1}=2+\ ?")), (.85, pip("think")), gap=.8)

V.line("Here's the root curve, and this is the point we know. Now take a magnifying glass and look at the curve right there.",
       r"The point we know: *$(4,2)$*",
       (0, clear()), (.02, add("ax", "line", pts=[P(0, 3.5), P(0), P(9.8)], color="dim", width=5)), (.05, add("c", "line", pts=[P(t*t/64, t/8) for t in range(0, 25)], color=0, width=9, over=True)), (.1, add("cl", "tex", tex=r"y=\sqrt x", x=P(8)[0], y=P(8, sqrt(8))[1] - 50, size=70, align="center", color=0)), (.3, dot("p", P(4, 2))), (.36, add("pl", "text", text="(4, 2)", x=P(4)[0] - 20, y=P(4, 2)[1] - 100, size=56, align="right", color="yellow")), (.65, add("mg", "shape", x=P(4)[0], y=P(4, 2)[1], r=80, fill=.12, color="cyan", over=True)), (.67, add("mh", "line", pts=[[P(4)[0] + 57, P(4, 2)[1] + 57], [P(4)[0] + 140, P(4, 2)[1] + 140]], color="cyan", width=14, over=True)), (.75, pip("point", look=P(4, 2))),
       head=("The idea", "Look very closely"))
V.line("Close up, the curve looks straight. It's almost the same as its tangent there. And with a straight line, you can calculate in your head.",
       r"Close up: *curve ≈ tangent*",
       (0, clear()), (.03, add("mg", "shape", x=ZX, y=ZY, r=290, fill=.06, color="cyan", over=True)), (.05, add("c", "line", pts=[W(3.82 + .36*i/24, sqrt(3.82 + .36*i/24)) for i in range(25)], color=0, width=18, over=True)), (.1, dot("p", W(4, 2))), (.12, add("pl", "text", text="(4, 2)", x=ZX - 30, y=ZY - 60, size=56, align="right", color="yellow", over=True)), (.4, add("t", "line", pts=[W(3.82, L(3.82)), W(4.18, L(4.18))], color=2, width=6, over=True)), (.5, add("tl", "text", text="tangent", x=R, y=430, size=76, color=2)), (.52, add("cl", "text", text="curve", x=R, y=540, size=76, color=0)), (.8, pip("wow")), gap=.9)

V.line("So here's the rule. Start at the height you know, f of [a]. Then follow the tangent: its slope times the small step from [a] to x.",
       r"Known height $+$ slope $\cdot$ *small step*",
       (0, rm("tl", "cl")), (.2, add("r", "tex", tex=r"f(x)\approx\cssId{h}{f(a)}\cssId{s}{+f'(a)\,(x-a)}", x=R - 40, y=430, size=86, hide=["h", "s"])), (.36, set_("r", show="h")), (.36, hl("p", dur=1.5)), (.62, set_("r", show="s")), (.72, add("dx", "line", pts=[W(4, 2), W(4.1, 2)], color="yellow", width=8, over=True)), (.85, pip("nod")), gap=.9,
       head=("The rule", "Known height plus slope times step"))

V.line("Now win the bet. f is the root, and the nice point [a] is four. The height there is two.",
       r"$f(x)=\sqrt x$, *nice point* $a=4$, $f(4)=2$",
       (.05, move("r", y=315)), (.3, add("s", "steps", lines=[r"f(4)&=2", r"f'(x)&=\frac{1}{2\sqrt x}", r"f'(4)&=\frac{1}{2\cdot 2}=\frac14", r"\sqrt{4.1}&\approx 2+\tfrac14\cdot 0.1=2.025"], x=R - 40, y=430, size=62, lh=.27)), (.75, hl("s", line=0, dur=1.5)), (.6, pip("write")),
       head=("The example", "Three small things to write"))
V.line("The slope: the derivative of root x is one over two root x. At four, that's one over two times two. A quarter.",
       r"$f'(4)=\dfrac{1}{2\cdot2}=$ *$\frac14$*", (.25, set_("s", n=2)), (.65, set_("s", n=3)), (.7, hl("t", dur=1.5)))
V.line("The step is zero point one. A quarter of that is zero point zero two five. So the root is about two point zero two five.",
       r"$\sqrt{4.1}\approx2+0.025=$ *2.025*", (.15, hl("dx", dur=1.5)), (.55, set_("s", n=4)), (.45, add("dy", "line", pts=[W(4.1, 2), W(4.1, 2.025)], color=3, width=8, over=True)), (.85, hl("s", line=3, dur=2)), (.88, pip("cheer")))
V.line("The calculator says two point zero two four eight. We're a tiny bit too high, because this curve bends down, so its tangent lies above it.",
       r"True: 2.0248. Curve bends down: tangent is *above*", (.12, hl("s", line=3, dur=1.5)), (.6, hl("c", dur=1.6)), (.75, hl("t", dur=1.8)), (.8, pip("nod")), gap=1)

V.line("Same trick for measuring errors. A ball has radius ten centimetres, maybe wrong by zero point zero five. How wrong is the volume?",
       r"$r=10\pm0.05$ cm. *Error in $V$?*",
       (0, clear()), (.15, add("b", "shape", x=430, y=560, r=230, fill=.2, color=0)), (.3, add("rl", "line", pts=[[430, 560], [660, 560]], color="yellow", width=7, over=True)), (.32, add("rt", "text", text="10", x=540, y=535, size=60, align="center", color="yellow", over=True)), (.55, add("b2", "shape", x=430, y=560, r=246, fill=0, color=2, dash=True, over=True)), (.8, add("v", "steps", lines=[r"V&=\frac43\pi r^3", r"dV&=4\pi r^2\cdot dr", r"&=4\pi\cdot 100\cdot 0.05", r"&=20\pi\approx 62.8"], x=880, y=380, size=80, lh=.48)), (.85, pip("think")),
       head=("The example", "A small error in the radius"))
V.line("Slope times small step again. The slope of the volume is four pi r squared. Times zero point zero five gives twenty pi, about sixty-three cubic centimetres.",
       r"$dV=V'(r)\cdot dr=20\pi\approx$ *62.8 cm³*", (.15, set_("v", n=2)), (.5, set_("v", n=3)), (.72, set_("v", n=4)), (.85, hl("v", line=3, dur=1.8)), (.88, pip("cheer")), gap=1)

V.line("But stay close. Pip uses the same tangent for the root of nine, and gets three point two five. It's three. Far away, the curve has left the tangent.",
       r"$\sqrt9$ from $a=4$: 3.25 instead of *3*",
       (0, clear()), (.02, add("ax", "line", pts=[P(0, 3.5), P(0), P(9.8)], color="dim", width=5)), (.03, add("c", "line", pts=[P(t*t/64, t/8) for t in range(0, 25)], color=0, width=9, over=True)), (.05, dot("p", P(4, 2))), (.12, add("t", "line", pts=[P(1, L(1)), P(9.5, L(9.5))], color=2, width=6, over=True)), (.4, dot("e", P(9, 3.25), 4)), (.42, add("el", "text", text="3.25", x=P(9)[0] - 10, y=P(9, 3.25)[1] - 40, size=60, align="right", color=4)), (.55, dot("g", P(9, 3), 3)), (.57, add("gl", "text", text="3", x=P(9)[0], y=P(9, 3)[1] + 80, size=60, align="center", color=3)), (.45, pip("worried")),
       head=("Watch out", "Only close to $a$", 4))
V.line("So: pick a nice point close by. Height, plus slope times step. And with sine and cosine, always use radians.",
       r"*Height + slope · step*, with $a$ close by",
       (0, clear()), (.05, add("a", "text", text="1.  a nice point $a$ close by", x=330, y=400, size=76)), (.35, add("b", "text", text="2.  $f(a)$ and $f'(a)$", x=330, y=550, size=76)), (.5, add("d", "text", text="3.  height + slope $\\cdot$ step", x=330, y=700, size=76, color=3)), (.88, pip("cheer")), head=("Remember", "Use the tangent, stay close", 3))
V.notes(understand="Very close to a point, a smooth curve looks like its tangent. So you may calculate with the straight line instead of the curve.",
        remember=["f(x) ≈ f(a) + f′(a)(x − a), with a nice point a close to x.", "Small errors: dy = f′(x)·dx.", "f″ > 0: the tangent lies below, the estimate is too small. f″ < 0: it lies above, too big."],
        trap="Using a point a that is far away. From a = 4 you would get √9 ≈ 3.25 instead of 3.",
        check=("Estimate √26 with a linear approximation.", "a = 25, f(25) = 5, f′(25) = 1/10. So √26 ≈ 5 + 0.1·1 = **5.1**. The true value is 5.099."))
V.save()
