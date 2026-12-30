import sympy as sp
from dsl import *
V = Video("calc-D3", topic="D3", title="The chain rule", next="Next: implicit differentiation", poster=1)
x = sp.symbols("x"); D = lambda e: sp.diff(e, x)
assert sp.simplify(D((3*x**2 + 1)**5) - 30*x*(3*x**2 + 1)**4) == 0 and D(3*x**2 + 1) == 6*x and 5*6 == 30
assert D((x**2)**3) == 6*x**5 and sp.expand(3*(x**2)**2*2*x) == 6*x**5 and sp.expand(3*(x**2)**2) == 3*x**4
f, g, df, dg = {1: 3, 2: 1}, {1: 2, 2: 8}, {1: 4, 2: 5}, {1: 6, 2: 7}      # exercise sheet 46
assert g[1] == 2 and df[g[1]]*dg[1] == 30 and df[1]*dg[1] == 24
assert D(sp.sin(4*x + 1)) == 4*sp.cos(4*x + 1)
R1, R2, R3 = 222, 74, 37; assert (R1/R2, R2/R3, R1/R3) == (3, 2, 6)              # true gear sizes
cy, c1 = 540, 480; c2 = c1 + R1 + R2; c3 = c2 + R2 + R3
gear = lambda id, cx, r, col, w=1.6: add(id, "icon", name="cog", x=cx, y=cy, size=round(r*2.5), color=col, width=w, over=True)

V.line("Turn the big gear once. Then the middle one turns three times. And for each of its turns, the little one turns twice. How often does the little one turn?",
       r"First 3 times as fast, then 2 times. *Together?*",
       (0, gear("a", c1, R1, 0, .9)), (.02, pip("wave")), (.1, add("ta", "text", text="1 turn", x=c1, y=850, size=56, align="center", color=0)), (.25, gear("b", c2, R2, 2)), (.38, add("tb", "text", text="3 turns", x=c2 + 80, y=710, size=56, align="center", color=2, over=True)), (.55, gear("c", c3, R3, 3)), (.72, add("x2", "tex", tex=r"\times 3\ \text{ then }\times 2", x=1080, y=440, size=92)), (.85, pip("think")),
       head=("The question", "Gears in a row"))
V.line("Each of the three turns gives two more. Three times two is six. In a chain, the speeds multiply.",
       r"$3\cdot2=6$: in a chain, *speeds multiply*",
       (.35, set_("x2", tex=r"3\cdot 2=6")), (.45, add("tc", "text", text="6 turns", x=1080, y=575, size=66, color=3)), (.7, hl("x2", dur=2)), (.75, pip("nod")), gap=.9)

V.line("A function inside a function is the same thing. Take three x squared plus one, all to the power five. x runs through the inside first.",
       r"$(3x^2+1)^5$: a function *inside* a function",
       (0, clear()), (.22, add("y", "tex", tex=r"y=(\cssId{i}{3x^2+1})^5", x=960, y=370, size=100, align="center")), (.65, add("xx", "tex", tex="x", x=240, y=630, size=90, align="center")), (.72, add("a1", "arrow", **{"from": [290, 605], "to": [400, 605]}, color="dim", width=6)), (.75, add("in", "box", x=420, y=520, w=380, h=170, value="$3x^2+1$", label="inside", color=2, size=66)), (.8, hl("y", part="i", dur=1.5)), (.85, pip("point")),
       head=("The idea", "The inside and the outside"))
V.line("Call the result u. Then the outside takes u to the power five. It's the gears again. So we find both speeds and multiply them.",
       r"Inside gives $u$, *outside* makes $u^5$",
       (.05, add("a2", "arrow", **{"from": [815, 605], "to": [965, 605]}, color="dim", width=6)), (.07, add("u", "tex", tex="u", x=890, y=580, size=72, align="center")), (.25, add("ou", "box", x=985, y=520, w=300, h=170, value="$u^5$", label="outside", color=3, size=72)), (.32, add("a3", "arrow", **{"from": [1300, 605], "to": [1410, 605]}, color="dim", width=6)), (.36, add("yy", "tex", tex="y", x=1450, y=630, size=90, align="center")), (.7, add("v1", "text", text="speed $6x$", x=610, y=790, size=60, align="center", color=2)), (.78, add("v2", "text", text="speed $5u^4$", x=1135, y=790, size=60, align="center", color=3)), (.9, pip("nod")))

V.line("That's the chain rule. Differentiate the outside and leave the inside as it is. Then multiply by the derivative of the inside.",
       r"*Outside* first, then times the *inside's derivative*",
       (0, clear()), (.05, add("r", "tex", tex=r"\big(f(g(x))\big)'=\cssId{o}{\color{green}{f'}(g(x))}\cssId{i}{\,\cdot\,\color{orange}{g'(x)}}", x=960, y=560, size=124, align="center", hide=["o", "i"])), (.25, set_("r", show="o")), (.65, set_("r", show="i")), (.85, hl("r", part="i", dur=1.6)), (.8, pip("point")), gap=.9,
       head=("The rule", "Outside first, then the inside"))

V.line("Now on paper. The outside is something to the power five. That gives five times something to the fourth. The something stays: three x squared plus one.",
       r"$(\ldots)^5$ becomes $5(\ldots)^4$",
       (0, clear()), (.03, add("s", "steps", lines=[r"y&=(3x^2+1)^5", r"y'&=5\,(3x^2+1)^4\cdot(\ldots)", r"&=5\,(3x^2+1)^4\cdot 6x", r"&=30x\,(3x^2+1)^4"], x=420, y=360, size=92, lh=.5)), (.42, set_("s", n=2)), (.7, hl("s", line=1, dur=1.6)), (.5, pip("write")),
       head=("The example", "A formula, then a table"))
V.line("Now the inside. The derivative of three x squared plus one is six x. Multiply, and five times six x is thirty x.",
       r"Inside: $(3x^2+1)'=$ *$6x$*", (.4, set_("s", n=3)), (.78, set_("s", n=4)), (.85, hl("s", line=3, dur=1.6)), (.88, pip("cheer")), gap=1)

V.line("Sometimes there's no formula, only a table. h of x is f of g of x. What's h prime of one?",
       r"$h(x)=f(g(x))$. Find $h'(1)$.",
       (0, clear()), (.12, add("t", "table", rows=[["$x$", "$f(x)$", "$g(x)$", "$f'(x)$", "$g'(x)$"]] + [[str(k), str(f[k]), str(g[k]), str(df[k]), str(dg[k])] for k in (1, 2)], x=360, y=270, size=56, rowh=96, colw=[200, 250, 250, 250, 250])), (.75, add("q", "tex", tex=r"h'(1)=f'(g(1))\cdot g'(1)", x=960, y=680, size=88, align="center")), (.85, pip("think")))
V.line("Start inside. g of one is two. So the outside stands at two, not at one. f prime of two is five.",
       r"$g(1)=2$, so read *$f'(2)=5$*, not $f'(1)$", (.2, set_("t", mark=[[1, 2]], color=2)), (.22, hl("t", cell=[1, 2], dur=1.2)), (.4, set_("q", tex=r"h'(1)=f'(2)\cdot g'(1)")), (.75, set_("t", mark=[[2, 3]], color=3)), (.8, set_("q", tex=r"h'(1)=5\cdot g'(1)")))
V.line("g prime of one is six. Five times six is thirty.",
       r"$h'(1)=5\cdot6=$ *30*", (.05, set_("t", mark=[[1, 4]], color=2)), (.45, set_("q", tex=r"h'(1)=5\cdot 6=30")), (.75, hl("q", dur=2)), (.8, pip("cheer")), gap=1)

V.line("Here's the usual mistake. Pip differentiates x squared to the third, and stops after the outside. He gets three x to the fourth.",
       r"Only the outside: *something is missing*",
       (0, clear()), (.3, add("m", "tex", tex=r"\big((x^2)^3\big)'=3\,(x^2)^2=3x^4", x=960, y=430, size=100, align="center")), (.6, pip("write")), head=("Watch out", "Don't forget the inside", 4))
V.line("But that's just x to the sixth, and its derivative is six x to the fifth. The factor two x was missing: the derivative of the inside.",
       r"$3x^4\cdot2x=$ *$6x^5$*",
       (.12, cross("m")), (.15, pip("worried")), (.4, add("k", "tex", tex=r"(x^6)'=6x^5", x=960, y=600, size=100, align="center", color=3)), (.65, add("k2", "tex", tex=r"3(x^2)^2\cdot 2x=6x^5", x=960, y=770, size=100, align="center", color=3)), (.82, hl("k2", dur=2)), gap=.9)
V.line("So always ask: what is inside? Differentiate the outside, keep the inside, then multiply by the inside's derivative. In a chain, the speeds multiply.",
       r"*What is inside?* Multiply by its derivative",
       (0, clear()), (.06, add("a", "text", text="1.  what is inside?", x=330, y=400, size=76)), (.25, add("b", "text", text="2.  differentiate the outside, keep the inside", x=330, y=550, size=70)), (.55, add("c", "text", text="3.  times the inside's derivative", x=330, y=700, size=70, color=3)), (.85, pip("cheer")), head=("Remember", "In a chain, speeds multiply", 3))
V.notes(understand="A function inside a function is like gears in a row. Each step has its own speed, and the speeds multiply.",
        remember=["(f(g(x)))′ = f′(g(x)) · g′(x).", "With a table: read g(1) first, then f′ at that value, then times g′(1).", "For powers like xˣ: take ln on both sides first, differentiate, then multiply by y."],
        trap="Stopping after the outside: (sin 3x)′ is 3cos 3x, not cos 3x. Ask 'what is inside?' every time.",
        check=("Differentiate y = sin(4x + 1).", "Outside: sin becomes cos, the inside stays 4x + 1. Inside: the derivative of 4x + 1 is 4. So **y′ = 4cos(4x + 1)**."))
V.save()
