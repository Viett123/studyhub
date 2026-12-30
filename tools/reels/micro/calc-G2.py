import math
import sympy as sp
from dsl import *
V = Video("calc-G2", topic="G2", title="Volumes: discs and washers", next="Next: a mock test", poster=4)
x = sp.symbols("x"); pi = sp.pi
assert sp.solve(x-x**2, x) == [0, 1] and pi*sp.integrate(x**2-x**4, (x, 0, 1)) == 2*pi/15 and sp.Rational(1, 3)-sp.Rational(1, 5) == sp.Rational(5-3, 15)
assert 3**2-2**2 == 5 and (3-2)**2 == 1
assert sp.solve(2*x-x**2, x) == [0, 2] and pi*sp.integrate((2*x)**2-(x**2)**2, (x, 0, 2)) == sp.Rational(64, 15)*pi
X, Y, U, W = 210, 545, 640, 290                     # the region; one unit up = 290 px, the washer uses the same scale
S = .6; RO, RI = W*S, W*S*S; CX = 1180
BG = "#121A26"
one = lambda s: s
two = lambda s: s*s
neg = lambda f: (lambda s: -f(s))
sx = X+U*S; d = 17
bar = lambda k: [[sx-d, Y-k*RI], [sx+d, Y-k*RI], [sx+d, Y-k*RO], [sx-d, Y-k*RO]]

V.line("How much metal is in this stack of coins? One coin is a circle, pi times radius squared, times its thickness. Then add up all the coins.",
       r"One coin: $\pi R^2\cdot$ thickness. Then *add them up*.",
       *[(.02+.03*k, add(f"c{k}", "shape", kind="rect", x=560, y=790-66*k, w=460, h=58, rad=16, color="yellow", fill=.25)) for k in range(7)], (.03, pip("wave")), (.4, hl("c6", dur=2)), (.42, add("f", "tex", tex=r"\pi R^2\cdot\text{thickness}", x=1280, y=520, size=92, align="center")), (.45, add("rr", "arrow", **{"from": [560, 325], "to": [790, 325]}, color="cyan", label="$R$", size=60)),
       *[(.8+.02*k, hl(f"c{k}", dur=.8)) for k in range(7)],
       head=("The question", "What's the volume?"))
V.line("Now take the region between y equals x and x squared. Spin it round the x-axis. You get a solid with a hollow inside. Its volume?",
       r"Spin the region round the *x-axis*",
       (0, clear()), (.02, add("p", "plane", x=X, y=Y, unit=100, xr=[-.4, 7], yr=[-3, 2.6], grid=False, ticks=False, axes=False)), (.06, add("k1", "line", pts=curve(one, 0, 1, X, Y, U, W), color=0, width=8)), (.1, add("k2", "line", pts=curve(two, 0, 1, X, Y, U, W), color=2, width=8)), (.15, add("reg", "poly", pts=area(one, two, 0, 1, X, Y, U, W), color=1, fill=.45)),
       (.18, add("l1", "tex", tex="y=x", x=390, y=350, size=62, color=0)), (.22, add("l2", "tex", tex="y=x^2", x=880, y=300, size=62, color=2)), (.45, add("mir", "poly", pts=area(neg(one), neg(two), 0, 1, X, Y, U, W), color=1, fill=.2)), (.4, add("sp", "icon", x=1330, y=530, name="rotate-3d", size=260, color="cyan")), (.5, add("ax", "text", text="x-axis", x=975, y=560, size=46, color="dim")), (.88, pip("think")))

V.line("Do it like the coins: cut it into thin slices. This thin strip spins once round the axis. What does it make? A flat ring.",
       r"A thin strip spins round and makes a *flat ring*",
       (0, rm("l2", "ax", "sp")), (.25, add("s", "poly", pts=bar(1), color="yellow", fill=.75)), (.5, add("s2", "poly", pts=bar(-1), color="yellow", fill=.4)), (.72, add("o", "shape", x=CX, y=Y, r=RO, color="yellow", fill=.4)), (.74, add("i", "shape", x=CX, y=Y, r=RI, color=BG, fill=1)), (.76, add("i2", "shape", x=CX, y=Y, r=RI, color="yellow", fill=0)), (.85, pip("point", look=[CX, Y])),
       head=("The idea", "Coins with a hole"))
V.line("The outer radius goes from the axis to the far curve: big R is x. The hole goes from the axis to the near curve: small r is x squared.",
       r"$R=x$ (far curve), $\;r=x^2$ (near curve)",
       (.08, add("aR", "arrow", **{"from": [CX, Y], "to": [CX, Y-RO]}, color=0, width=8)), (.1, add("aR2", "arrow", **{"from": [sx+34, Y], "to": [sx+34, Y-RO]}, color=0, width=8)), (.35, add("tR", "tex", tex="R=x", x=1420, y=430, size=80, color=0)), (.55, add("ar", "arrow", **{"from": [CX, Y], "to": [CX+RI, Y]}, color=2, width=8)), (.57, add("ar2", "arrow", **{"from": [sx, Y], "to": [sx, Y-RI]}, color=2, width=8)), (.85, add("tr", "tex", tex="r=x^2", x=1420, y=580, size=80, color=2)), (.9, pip("nod")))
V.line("How big is the ring? The full circle minus the hole. Pi big R squared, minus pi small r squared. That's called a washer.",
       r"*Washer* = full circle − hole $=\pi R^2-\pi r^2$",
       (.2, hl("o", dur=1.4)), (.38, hl("i2", dur=1.4)), (.5, rm("tR", "tr")), (.55, add("w", "tex", tex=r"\pi R^2-\pi r^2", x=1390, y=490, size=70)), (.85, hl("w", dur=1.8)), gap=.8)

V.line("Times the thin thickness, and add all the rings. That's the integral. No gap to the axis? Then there is no hole: small r is zero, and you have a plain disc.",
       r"Add all rings: $V=\pi\int(R^2-r^2)\,dx$. No gap: $r=0$, a *disc*",
       (0, clear()), (.08, add("v", "tex", tex=r"V=\pi\int_a^b\!\big(R^2-r^2\big)\,dx", x=960, y=470, size=120, align="center")), (.3, hl("v", dur=1.6)), (.6, add("v2", "tex", tex=r"r=0:\quad V=\pi\int_a^b\! R^2\,dx", x=960, y=730, size=84, align="center", color="cyan")),
       head=("The rule", "Add up the rings"))

V.line("Our region. The curves meet where x equals x squared: at zero and one. Those are the limits. Far curve x, near curve x squared.",
       r"$x=x^2$ at 0 and 1: *these are the limits*",
       (0, clear()), (.25, add("s", "steps", lines=[r"V&=\pi\int_0^1\!\Big((x)^2-(x^2)^2\Big)dx", r"&=\pi\int_0^1\!\big(x^2-x^4\big)\,dx", r"&=\pi\Big[\frac{x^3}{3}-\frac{x^5}{5}\Big]_0^1", r"&=\pi\Big(\frac13-\frac15\Big)=\frac{2\pi}{15}"], x=440, y=340, size=66, lh=.42)), (.65, hl("s", line=0, dur=2)),
       head=("The example", "Between x and x squared"))
V.line("Square each radius first: x squared, and x to the four. Then integrate: x cubed over three, minus x to the five over five.",
       r"Square *each* radius, then integrate", (.12, set_("s", n=2)), (.3, hl("s", line=1, dur=1.4)), (.55, set_("s", n=3)))
V.line("At one: a third minus a fifth. That's five fifteenths minus three fifteenths, so two. The volume is two pi over fifteen.",
       r"$\frac{5}{15}-\frac{3}{15}=\frac{2}{15}$, so $V=$ *$\frac{2\pi}{15}$*", (.08, set_("s", n=4)), (.7, hl("s", line=3, dur=2.2)), (.85, pip("cheer")), gap=1)

V.line("The usual mistake: subtract first, then square. Test it on a ring with radius three and a hole of radius two. Three minus two is one, squared is one. So pi?",
       r"Subtract first? $\pi(3-2)^2=\pi$",
       (0, clear()), (.28, add("o", "shape", x=440, y=550, r=255, color="yellow", fill=.4)), (.45, add("i", "shape", x=440, y=550, r=170, color=BG, fill=1)), (.46, add("i2", "shape", x=440, y=550, r=170, color="yellow", fill=0)), (.48, add("r3", "arrow", **{"from": [440, 550], "to": [440, 295]}, color=0, width=8, label="3", size=64, lx=-36, ly=36)), (.52, add("r2", "arrow", **{"from": [440, 550], "to": [610, 550]}, color=2, width=8, label="2", size=64)), (.62, add("b", "tex", tex=r"\pi(3-2)^2=\pi", x=1130, y=440, size=88)), (.9, pip("think")),
       head=("Watch out", "Square first, then subtract", 4))
V.line("But pi is only this small disc, with radius one. It's clearly not the whole ring. Square first: nine minus four. The ring is five pi.",
       r"$\pi(9-4)=$ *$5\pi$*, not $\pi$",
       (.12, add("sm", "shape", x=880, y=550, r=85, color=4, fill=.4, label=r"$\pi$", size=64)), (.4, cross("b")), (.42, pip("worried")), (.6, add("g", "tex", tex=r"\pi(3^2-2^2)=5\pi", x=1130, y=660, size=88, color=3)), (.9, pip("nod")), gap=.8)
V.line("So: cut across the axis. Far curve is big R, near curve is small r. Square each one, subtract, integrate, and keep the pi.",
       r"*Far² − near²*, integrate, times $\pi$",
       (0, clear()), (.05, add("a1", "text", text="1.  cut across the axis", x=330, y=380, size=76)), (.25, add("a2", "text", text="2.  far curve $R$, near curve $r$", x=330, y=520, size=76)), (.55, add("a3", "text", text=r"3.  $V=\pi\int(R^2-r^2)\,dx$", x=330, y=670, size=76)), (.9, pip("cheer")),
       head=("Remember", "Square, subtract, add", 3))
V.notes(understand="Cut the solid into thin slices across the axis. Each slice is a disc or a ring (a disc with a hole). The integral adds all the slices.",
        remember=["Washer: V = π ∫ₐᵇ (R² − r²) dx. R = distance from the axis to the far curve, r = distance to the near curve.", "Disc: if the region touches the axis, r = 0 and V = π ∫ₐᵇ R² dx.", "Round the y-axis, washers use dy. Round y = −1, both radii get +1."],
        trap="(R − r)² instead of R² − r². Square each radius on its own.",
        check=("The region between y = 2x and y = x² is rotated about the x-axis. Find the volume.", "2x = x² gives x = 0 and x = 2. Far curve R = 2x, near curve r = x². V = π∫₀² (4x² − x⁴) dx = π(32/3 − 32/5) = **64π/15**."))
V.save()
