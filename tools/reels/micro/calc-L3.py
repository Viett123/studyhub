import sympy as sp
from dsl import *
V = Video("calc-L3", topic="L3", title="Limits at infinity and asymptotes", next="Next: continuity", poster=9)
x = sp.symbols("x"); oo = sp.oo; F = (2*x**2 - 1)/(x**2 - 4); f = lambda t: (2*t*t - 1)/(t*t - 4)
assert (2*10**2, 1000*10) == (200, 10000) and (2*10000**2, 1000*10000) == (200_000_000, 10_000_000)
assert sp.limit(F, x, oo) == sp.limit(F, x, -oo) == 2 and sp.solve(x**2 - 4) == [-2, 2] and 2*4 - 1 == 7
assert [sp.limit(F, x, 2, "+"), sp.limit(F, x, 2, "-"), sp.limit(F, x, -2, "+"), sp.limit(F, x, -2, "-")] == [oo, -oo, -oo, oo]
assert sp.limit((3*x**2 + 1)/(2*x**2 - x), x, oo) == sp.Rational(3, 2) and sp.limit((x + 3)/(x**2 + 2), x, oo) == 0 and sp.limit((x**2 - 3)/(2*x - 4), x, oo) == oo
assert sp.cancel((x**2 - 1)/(x - 1)) == x + 1
OX, OY, U, Q = 640, 610, 70, 44
P = lambda a, b=0: [round(OX + U*a), round(OY - Q*b)]
R = 1210

V.line("A bet. For a huge x, which is bigger: two x squared, or a thousand x? At ten, it's two hundred against ten thousand. The thousand wins by far.",
       r"$2x^2$ or $1000x$?",
       (0, add("t", "table", rows=[["$x$", "$2x^2$", "$1000x$"], ["10", "200", r"10 000"], ["10 000", "200 000 000", "10 000 000"]], x=210, y=330, size=68, rowh=140, colw=[380, 560, 560], n=1)), (.03, pip("wave")), (.3, pip("think")), (.5, set_("t", n=2)), (.85, set_("t", mark=[[1, 2]], color=3)), head=("The question", "Which one is bigger?"))
V.line("Now go further out. At ten thousand, it's two hundred million against ten million. The square has overtaken. And from here on, the gap only grows.",
       r"Far out, *$2x^2$ wins*",
       (.12, set_("t", n=3)), (.6, set_("t", mark=[[2, 1]], color=3)), (.65, hl("t", row=2, col=1, dur=2)), (.7, pip("wow")), gap=.8)
V.line("So far away, only the highest power counts. The rest is dust. That's the whole trick for limits at infinity.",
       r"Far away: *only the highest power counts*",
       (0, clear()), (.03, add("a", "tex", tex=r"2x^2", x=520, y=560, size=170, color=3)), (.03, add("b", "tex", tex=r"{}+1000x-1", x=790, y=560, size=130)), (.35, hl("a", dur=1.8)), (.5, set_("b", fade=.2)), (.75, pip("nod")), head=("The idea", "The rest is dust"))

V.line("In a fraction, compare the highest powers. The same above and below? Then the numbers in front decide: three over two.",
       r"Same power: *divide the numbers in front*",
       (0, clear()), (.05, add("t", "table", rows=[["highest power", "example", r"$x\to\infty$"], ["the same", r"$\dfrac{3x^2+1}{2x^2-x}$", r"$\to\ \dfrac32$"], ["bigger below", r"$\dfrac{x+3}{x^2+2}$", r"$\to\ 0$"], ["bigger on top", r"$\dfrac{x^2-3}{2x-4}$", r"$\to\ \infty$"]], x=240, y=245, size=52, rowh=146, colw=[500, 500, 380], n=1)), (.4, set_("t", n=2)), (.85, hl("t", row=1, col=2, dur=1.6)), head=("The rule", "Compare the highest powers"))
V.line("Bigger below? The bottom wins, and the fraction goes to zero. Bigger on top? Then it runs off to infinity.",
       r"Bigger below: *0*. Bigger on top: *$\pm\infty$*", (.05, set_("t", n=3)), (.4, hl("t", row=2, col=2, dur=1.4)), (.55, set_("t", n=4)), (.85, hl("t", row=3, col=2, dur=1.4)), (.7, pip("nod")), gap=.9)

V.line("The example. Find the asymptotes. Those are straight lines that the curve gets closer and closer to. First, look far away.",
       r"*Asymptote*: a line the curve gets closer and closer to",
       (0, clear()), (.03, add("ax", "line", pts=[P(-7), P(7)], color="dim", width=4)), (.03, add("ay", "line", pts=[P(0, -5), P(0, 8)], color="dim", width=4)), (.06, add("f", "tex", tex=r"f(x)=\frac{2x^2-1}{x^2-4}", x=R, y=350, size=80, color=0)), (.5, hl("f", dur=1.6)), (.8, pip("point")), head=("The example", "First far away, then the walls"))
V.line("On paper: divide everything by x squared. One over x squared and four over x squared go to zero. Two over one is left, so the limit is two.",
       r"Divide everything by *$x^2$*",
       (.1, add("s", "tex", tex=r"=\frac{2-1/x^2}{1-4/x^2}", x=R, y=545, size=80)), (.6, hl("s", dur=1.6)), (.75, add("s2", "tex", tex=r"\to\ 2/1=2", x=R, y=725, size=80, color="yellow")), (.9, pip("nod")))
V.line("So the curve hugs the flat line y equals two, on the far left and on the far right.",
       r"Horizontal asymptote: *$y=2$*",
       (.15, add("h", "line", pts=[P(-7, 2), P(7, 2)], color="yellow", width=5, dash=True, over=True)), (.3, add("hl", "text", text="$y=2$", x=P(7, 0)[0], y=P(0, 2)[1] + 58, size=54, align="right", color="yellow")), (.55, add("cl", "line", pts=curve(f, -7, -4, OX, OY, U, Q), color=0, width=9, over=True)), (.8, add("cr", "line", pts=curve(f, 7, 4, OX, OY, U, Q), color=0, width=9, over=True)), gap=.8)
V.line("Now the walls. Where is the bottom zero? At two and at minus two. And the top there? Two times four minus one: seven. Not zero.",
       r"Bottom 0 at $x=\pm2$, top $=$ *7*",
       (0, rm("s", "s2")), (.2, add("b", "steps", lines=[r"x^2-4&=0", r"x&=\pm2", r"2\cdot4-1&=7"], x=R, y=530, size=70, lh=.45)), (.35, set_("b", n=2)), (.42, add("v1", "line", pts=[P(2, -5), P(2, 8)], color=2, width=5, dash=True, over=True)), (.48, add("v2", "line", pts=[P(-2, -5), P(-2, 8)], color=2, width=5, dash=True, over=True)), (.7, set_("b", n=3)), (.9, hl("b", line=2, dur=1.6)))
V.line("Seven divided by almost nothing is huge. So the curve shoots up or down along these walls. They are the vertical asymptotes.",
       r"Vertical asymptotes: *$x=2$ and $x=-2$*",
       (.15, rm("cl", "cr")), (.15, add("c1", "line", pts=curve(f, -7, -2.28, OX, OY, U, Q, n=90), color=0, width=9, over=True)), (.3, add("c2", "line", pts=curve(f, 7, 2.28, OX, OY, U, Q, n=90), color=0, width=9, over=True)), (.45, add("c3", "line", pts=curve(f, -1.73, 1.73, OX, OY, U, Q, n=90), color=0, width=9, over=True)),
       (.65, add("w1", "text", text="$x=2$", x=P(2)[0] + 20, y=P(0, -4.6)[1], size=54, color=2)), (.7, add("w2", "text", text="$x=-2$", x=P(-2)[0] - 20, y=P(0, -4.6)[1], size=54, align="right", color=2)), (.85, pip("cheer")), gap=1)

A, B, W, H = 560, 790, 170, 100
V.line("But careful. Here the bottom is zero at one. Pip draws a wall. Then he checks the top: one minus one, also zero.",
       r"At $x=1$ top *and* bottom are 0",
       (0, clear()), (.03, add("g", "tex", tex=r"g(x)=\frac{x^2-1}{x-1}", x=1130, y=370, size=84, color=0)), (.05, add("ax", "line", pts=[[A - 2*W, B], [A + 3*W, B]], color="dim", width=4)), (.05, add("ay", "line", pts=[[A, B + 60], [A, 260]], color="dim", width=4)), (.36, add("w", "line", pts=[[A + W, 840], [A + W, 260]], color=2, width=5, dash=True)), (.65, pip("think")), (.8, add("z", "tex", tex=r"g(1)=\frac00", x=1130, y=570, size=84, color=4)), (.88, pip("worried")), head=("Watch out", "Wall or hole?", 4))
V.line("So rewrite. Factor the top, cancel, and x plus one is left. A straight line, with a hole at height two. No wall at all.",
       r"Only *a hole*, no asymptote",
       (.05, rm("z")), (.12, add("k", "tex", tex=r"=\frac{(x-1)(x+1)}{x-1}", x=1130, y=590, size=76)), (.35, add("k2", "tex", tex=r"=x+1", x=1130, y=745, size=76, color=3)), (.5, rm("w")), (.52, add("l1", "line", pts=[[A - 2*W, B + H], [A + W - 14, round(B - 2*H + 14*H/W)]], color=0, width=9, over=True)), (.55, add("l2", "line", pts=[[A + W + 14, round(B - 2*H - 14*H/W)], [A + 3*W, B - 4*H]], color=0, width=9, over=True)), (.62, add("ho", "shape", x=A + W, y=B - 2*H, r=16, fill=0, color="yellow", over=True)), (.72, hl("ho", dur=2)), (.88, pip("nod")), gap=.9)
V.line("So: far away, compare the highest powers. That gives the flat line. And a wall stands where the bottom is zero, but the top isn't.",
       r"Wall: *bottom $=0$, top $\neq0$*",
       (0, clear()), (.08, add("a1", "text", text="far away:  compare the highest powers", x=300, y=420, size=74, color="yellow")), (.3, add("a2", "text", text="gives  $y=\\ldots$", x=300, y=530, size=66)), (.5, add("a3", "text", text="wall:  bottom $=0$ and top $\\neq0$", x=300, y=690, size=74, color=2)), (.6, add("a4", "text", text="gives  $x=\\ldots$", x=300, y=800, size=66)), (.9, pip("cheer")), head=("Remember", "Two questions", 3))
V.notes(understand="Far away from 0, the highest power is so big that nothing else counts. Near a point where only the bottom is 0, the fraction gets huge, so the curve runs along a vertical wall.",
        remember=["x → ±∞: same power → divide the numbers in front. Bigger below → 0. Bigger on top → ±∞.", "Vertical asymptote x = a: bottom 0 and top not 0 (after cancelling).", "√(x²) = |x|. For x → −∞ that is −x."],
        trap="Calling every zero of the bottom an asymptote. If the top is 0 too, cancel first: it can be a hole.",
        check=("Find all asymptotes of f(x) = (3x² + 3x)/(x² − 1).", "Same power: horizontal **y = 3**. Bottom 0 at x = 1 and x = −1. At x = 1 the top is 6, so **x = 1** is a vertical asymptote. At x = −1 the top is 0 too. Cancel x + 1: 3x/(x − 1) → 3/2, so there is only a hole."))
G = (3*x**2 + 3*x)/(x**2 - 1); assert sp.cancel(G) == 3*x/(x - 1) and sp.limit(G, x, -1) == sp.Rational(3, 2) and sp.limit(G, x, oo) == 3
V.save()
