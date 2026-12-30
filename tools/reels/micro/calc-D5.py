from math import exp, factorial
from dsl import *
V = Video("calc-D5", topic="D5", title="Taylor and Maclaurin series", next="Next: definite integrals", poster=4)
assert f"{exp(.1):.6f}" == "1.105171" and abs(1 + .1 + .1**2/2 - 1.105) < 1e-12 and abs(1 + .1 + .01 - 1.11) < 1e-12
assert abs(exp(-.25) - (1 - .25 + .5**4/2 - .5**6/6)) < 2e-4
OX, OY, U = 720, 850, 135; K = lambda f, a, b: curve(f, a, b, OX, OY, U)

V.line("What is e to the zero point one? You have no calculator, only plus and times. Can you do it?",
       r"$e^{0.1}$ with only $+$ and $\times$",
       (0, add("q", "tex", tex=r"e^{0.1}=\;?", x=960, y=570, size=190, align="center")), (.05, pip("wave")), (.55, add("o", "text", text=r"only  $+$  and  $\times$", x=960, y=780, size=72, align="center", color="cyan")), (.85, pip("think")), head=("The question", "e to a power, by hand"))
V.line("Yes. One plus zero point one, plus zero point zero zero five. That's one point one zero five. And the calculator says one point one zero five one seven.",
       r"$1+0.1+0.005=$ *1.105*. Calculator: 1.10517",
       (0, rm("o")), (.02, move("q", x=960, y=430)), (.1, add("s", "tex", tex=r"1+0.1+0.005=1.105", x=960, y=620, size=110, align="center", color=3)), (.65, add("k", "text", text=r"calculator:  $1.10517\ldots$", x=960, y=770, size=68, align="center", color="dim")), (.8, pip("wow")), gap=.9)

V.line("Where do these numbers come from? This is e to the x. We build a simple copy of it, and we only look at one point: x equals zero.",
       r"Copy the curve, looking only at $x=0$",
       (0, clear()), (.18, add("ax", "line", pts=[[OX - 2.6*U, OY], [OX + 2.4*U, OY]], color="dim", width=5)), (.18, add("ay", "line", pts=[[OX, OY + 20], [OX, OY - 4.5*U]], color="dim", width=5)), (.3, add("e", "line", pts=K(exp, -2.4, 1.48), color=0, width=10, over=True)), (.34, add("el", "tex", tex=r"e^x", x=OX + 1.62*U, y=OY - 4.2*U, size=80, color=0)), (.85, add("p", "shape", x=OX, y=OY - U, r=15, fill=1, color="yellow", over=True)), (.88, pip("point")),
       head=("The idea", "Copy the curve at one point"))
V.line("First copy the height. That's one. Then copy the slope as well. That's also one, so you get one plus x, the tangent. Close to zero that's already good.",
       r"Same height, same slope: $1+x$",
       (.04, add("t0", "line", pts=K(lambda x: 1, -2.4, 1.6), color=1, width=6, over=True)), (.18, add("h", "text", text="height: $1$", x=1150, y=380, size=62, color=1)), (.36, rm("t0")), (.37, add("t1", "line", pts=K(lambda x: 1 + x, -1, 2.3), color=2, width=6, over=True)), (.4, add("sl", "text", text="slope: $x$", x=1150, y=490, size=62, color=2)), (.85, pip("nod")))
V.line("Then copy the bend too. The bend is the second derivative. Now the copy hugs the curve much longer. And every extra derivative makes it hug even longer.",
       r"Same *bend* too: $1+x+\dfrac{x^2}{2}$",
       (.12, rm("t1")), (.13, add("t2", "line", pts=K(lambda x: 1 + x + x*x/2, -2.4, 1.65), color=3, width=7, over=True)), (.2, add("b", "text", text=r"bend: $\frac{x^2}{2}$", x=1150, y=610, size=62, color=3)), (.5, hl("t2", dur=1.8)), (.55, pip("wow")), gap=.9)

V.line("But why over two? Differentiate x squared twice, and you get two, not one. So you divide by two. x cubed gives six, so divide by six.",
       r"$x^2\to2x\to$ *2*, so divide by 2",
       (0, clear()), (.18, add("a", "tex", tex=r"x^2\;\to\;2x\;\to\;2", x=250, y=420, size=88)), (.45, add("a2", "tex", tex=r"\frac{x^2}{2!}", x=1350, y=430, size=88, color=3)), (.65, add("b", "tex", tex=r"x^3\;\to\;3x^2\;\to\;6x\;\to\;6", x=250, y=670, size=88)), (.85, add("b2", "tex", tex=r"\frac{x^3}{3!}", x=1350, y=680, size=88, color=3)), (.6, pip("point")), head=("The rule", "Divide by n factorial"))
V.line("Two is two factorial, six is three factorial. So every term is a derivative, over n factorial, times a power of x minus a.",
       r"derivative at $a$, over $n!$, times $(x-a)^n$",
       (0, clear()), (.3, add("r", "tex", tex=r"f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}\,(x-a)^n", x=960, y=550, size=120, align="center")), (.6, hl("r", dur=2)), (.75, pip("nod")))
V.line("[a] is the point where you copy. If that point is zero, it's called a Maclaurin series.",
       r"$a$: the point you copy at. $a=0$: *Maclaurin*", (.05, add("m", "text", text=r"$a=0$:  Maclaurin series", x=960, y=800, size=70, align="center", color="cyan")), gap=1)

V.line("In the exam there are two ways. Way one, a table. For e to the x, every derivative is e to the x, and at zero that's always one. Divide by the factorials, done.",
       r"Way 1: *a table of derivatives*",
       (0, clear()), (.15, add("t", "table", rows=[["$n$", "0", "1", "2", "3"], ["derivative at 0", "1", "1", "1", "1"], ["divided by $n!$", "$1$", "$x$", "$x^2/2$", "$x^3/6$"]], x=200, y=300, size=58, rowh=120, colw=[480, 210, 210, 230, 230], n=1, vline=1)), (.35, set_("t", n=2)), (.72, set_("t", n=3)), (.8, add("e", "tex", tex=r"e^x=1+x+\frac{x^2}{2}+\frac{x^3}{6}+\cdots", x=200, y=800, size=84, color=3)), (.88, pip("nod")), head=("The example", "Two ways to a series"))
V.line("Way two is faster. You need e to the minus x squared. Don't differentiate. Take the series you know, and put minus x squared in for x.",
       r"Way 2: *put it into a series you know*",
       (0, clear()), (.02, add("s", "steps", lines=[[r"e^{u}&=1+u+\frac{u^2}{2}+\frac{u^3}{6}+\cdots", ""], [r"e^{-x^2}&=1+(-x^2)+\frac{(-x^2)^2}{2}+\frac{(-x^2)^3}{6}+\cdots", ""], [r"&=1-x^2+\frac{x^4}{2}-\frac{x^6}{6}+\cdots", ""]], x=200, y=390, size=74, lh=.7)), (.7, set_("s", n=2)), (.8, pip("point")))
V.line("Now clean up. Minus x squared, squared, is plus x to the four. And cubed it's minus x to the six. That's your series.",
       r"$e^{-x^2}=1-x^2+\dfrac{x^4}{2}-\dfrac{x^6}{6}+\cdots$", (.12, set_("s", n=3)), (.7, hl("s", line=2, dur=2)), (.8, pip("cheer")), gap=1)

V.line("The mistake that costs points: forgetting the factorial. Then e to the zero point one becomes one point one one. The right copy says one point one zero five.",
       r"Without $2!$ you get 1.11 instead of *1.105*",
       (0, clear()), (.2, add("bad", "tex", tex=r"1+x+x^2", x=530, y=460, size=110, align="center")), (.5, add("bn", "text", text="$1.11$", x=530, y=640, size=84, align="center", color=4)), (.55, cross("bad")), (.6, pip("worried")), (.65, add("ok", "tex", tex=r"1+x+\frac{x^2}{2!}", x=1270, y=460, size=110, align="center", color=3)), (.8, add("on", "text", text="$1.105$", x=1270, y=640, size=84, align="center", color=3)), head=("Watch out", "The missing factorial", 4))
V.line("So: is it built from a series you know? Put it in. If not, make the table, and divide by n factorial every time.",
       r"Known series: *put it in*. Else: *table, then divide by* $n!$",
       (0, clear()), (.05, add("a", "text", text="1.  a series you know?  Put it in.", x=330, y=460, size=76)), (.45, add("b", "text", text=r"2.  if not:  table, then divide by $n!$", x=330, y=640, size=76)), (.88, pip("cheer")), head=("Remember", "Put it in, or make a table", 3))
V.notes(understand="A Taylor series copies a function at one point: its height, its slope, its bend, and so on. The more derivatives you copy, the longer the copy stays close.",
        remember=["Each term: f⁽ⁿ⁾(a)/n! · (x − a)ⁿ. The derivatives are taken at a, not at x.", "By heart: eˣ, sin x, cos x, 1/(1 − x), ln(1 + x), arctan x.", "e^(−x²), x·cos x and so on: put it into a known series, or multiply it."],
        trap="Forgetting n!, or using x instead of (x − a) when the centre is not 0.",
        check=("Find the first four nonzero terms of the Taylor series of ln x at a = 1.", "Values at 1: 0, 1, −1, 2, −6. Divide by n!: **(x − 1) − (x − 1)²/2 + (x − 1)³/3 − (x − 1)⁴/4**."))
V.save()
