import sympy as sp
from dsl import *
V = Video("calc-I1", topic="I1", title="Antiderivatives", next="Next: substitution and by parts", poster=3)
t, x = sp.symbols("t x")
assert sp.integrate(2*t, (t, 0, 3)) == 9
v = 3*t**2+4*t-6; s = t**3+2*t**2-6*t+9
assert sp.expand(sp.diff(v, t)-(6*t+4)) == 0 and sp.expand(sp.diff(s, t)-v) == 0 and v.subs(t, 0) == -6 and s.subs(t, 0) == 9
g = 2*x**3-x**2+5; assert sp.expand(sp.diff(g, x)-(6*x**2-2*x)) == 0 and g.subs(x, 1) == 6
M = 72; RX = 250                                     # one metre, position 0 m
road = lambda k, y, a: [(.02, add(f"r{k}", "line", pts=[[RX, y], [RX+M*18, y]], color="dim", width=6)), (.1, add(f"c{k}", "icon", name="bike", x=RX+M*a, y=y-58, size=104, color=k))]
X, Y, U, W = 330, 810, 300, 44                       # the family t^2 + c
q = lambda c: (lambda z: z*z+c)
tan = lambda c: [[X+U*(1.5+d), Y-W*(2.25+c+3*d)] for d in (-.42, .42)]

V.line("Pip's bike has the speed two t. After three seconds, where is he? Something is missing.",
       r"Speed $2t$ metres per second. *Where is he* after 3 s?",
       (0, add("sp", "tex", tex=r"v(t)=2t", x=960, y=420, size=130, align="center")), (.1, pip("wave")), *road(0, 700, 2), (.45, add("qq", "text", text="t = 3:  ?", x=RX+M*14, y=670, size=72, align="center", color="yellow")), (.7, pip("think")),
       head=("The question", "You know the speed. Where are you?"))
V.line("Look at three bikes with this same speed. Each one drives nine metres. But they start at different places, so they end at different places.",
       r"All drive *9 m*, but from different *starts*",
       (0, rm("sp", "qq", "r0", "c0")), *road(0, 420, 0), *road(1, 600, 4), *road(2, 780, 7),
       *[(.12, add(f"s{k}", "line", pts=[[RX+M*a, y-22], [RX+M*a, y+22]], color="yellow", width=8, over=True)) for k, y, a in ((0, 420, 0), (1, 600, 4), (2, 780, 7))],
       *[(.38, move(f"c{k}", x=RX+M*(a+9))) for k, a in ((0, 0), (1, 4), (2, 7))], (.9, pip("nod")), gap=.8)

V.line("How do you get the nine? Speed is the derivative of position. So go backwards. Which function has the derivative two t? T squared.",
       r"Go backwards: whose derivative is $2t$? *$t^2$*",
       (0, clear()), (.05, add("a", "tex", tex=r"t^2", x=560, y=590, size=170, align="center", color=3)), (.06, add("b", "tex", tex=r"2t", x=1360, y=590, size=170, align="center", color=0)),
       (.2, add("f", "arrow", **{"from": [700, 480], "to": [1230, 480]}, label="derivative", color=0)), (.48, add("k", "arrow", **{"from": [1230, 620], "to": [700, 620]}, label="backwards", color=3)), (.88, hl("a", dur=1.6)),
       head=("The idea", "Go backwards"))
V.line("But t squared plus two has the derivative two t as well. So does t squared plus four.",
       r"$t^2+2$ and $t^2+4$ have the *same derivative*",
       (0, clear()), (.02, add("ax", "line", pts=[[X, 300], [X, Y], [1330, Y]], color="dim", width=5)), (.05, add("g0", "line", pts=curve(q(0), 0, 2.62, X, Y, U, W), color=0, width=8)), (.06, add("l0", "tex", tex="t^2", x=1140, y=525, size=64, color=0)),
       (.2, add("g1", "line", pts=curve(q(2), 0, 2.62, X, Y, U, W), color=1, width=8)), (.22, add("l1", "tex", tex="t^2+2", x=1140, y=430, size=64, color=1)), (.8, add("g2", "line", pts=curve(q(4), 0, 2.62, X, Y, U, W), color=2, width=8)), (.82, add("l2", "tex", tex="t^2+4", x=1140, y=335, size=64, color=2)), gap=.4)
V.line("The same curve, only shifted up, so the same slope. A constant has slope zero, and the derivative never sees it.",
       r"Shifted up, *same slope*: the derivative is still $2t$",
       *[(.12+.1*i, add(f"t{i}", "line", pts=tan(c), color="yellow", width=8, over=True)) for i, c in enumerate((0, 2, 4))], (.55, add("z", "tex", tex=r"(+4)'=0", x=1420, y=680, size=80, color="cyan")), (.6, pip("point", look=[1500, 660])), gap=.8)
V.line("So the answer is a whole family: t squared plus C. This is called the antiderivative, and we write it with the integral sign. C is the start that you don't know yet.",
       r"The *antiderivative*: a family with *$+C$*",
       (0, clear()), (.12, add("r", "tex", tex=r"\int 2t\,dt=t^2\cssId{k}{+C}", x=960, y=580, size=170, align="center")), (.68, hl("r", part="k", dur=2.4)), (.8, pip("nod")),
       head=("The rule", "Backwards, plus C"))
V.line("For powers it's one rule. Add one to the exponent, then divide by the new exponent. Only one over x is special: it gives the logarithm of x.",
       r"Exponent *plus 1*, then *divide by it*",
       (0, clear()), (.08, add("p", "tex", tex=r"\int x^n\,dx=\frac{x^{n+1}}{n+1}+C", x=960, y=470, size=120, align="center")), (.4, hl("p", dur=1.6)), (.7, add("l", "tex", tex=r"\int \frac1x\,dx=\ln|x|+C", x=960, y=745, size=92, align="center", color="cyan")))

V.line("The example. The acceleration is six t plus four. At the start the speed is minus six and the position is nine. Find the position s.",
       r"Given: $a(t)$ and two *start values*",
       (0, clear()), (.12, add("a", "tex", tex=r"a(t)=6t+4", x=150, y=330, size=76, color=2)), (.42, add("v0", "tex", tex=r"v(0)=-6", x=790, y=330, size=76, color=0)), (.6, add("s0", "tex", tex=r"s(0)=9", x=1370, y=330, size=76, color=3)), (.85, pip("write")),
       head=("The example", "From acceleration to position"))
V.line("Acceleration is the derivative of speed. So go backwards once. Six t gives three t squared, and four gives four t. Plus C.",
       r"Backwards once: *the speed*",
       (.4, add("e", "steps", lines=[r"v(t)&=3t^2+4t+C", r"v(0)&=C=-6", r"v(t)&=3t^2+4t-6"], x=150, y=480, size=66, lh=.8)), (.42, pip("write")))
V.line("At time zero, both t terms are zero. Only C is left. And the speed there is minus six, so C is minus six.",
       r"Put in $t=0$: $C=$ *$-6$*",
       (.08, set_("e", n=2)), (.6, hl("v0", dur=1.6)), (.75, set_("e", n=3)), (.85, hl("e", line=2, dur=1.6)))
V.line("Now backwards again, from speed to position. T cubed, plus two t squared, minus six t. And a new constant, D.",
       r"Backwards again: *the position*, with a new constant $D$",
       (.3, add("h", "steps", lines=[r"s(t)&=t^3+2t^2-6t+D", r"s(0)&=D=9", r"s(t)&=t^3+2t^2-6t+9"], x=900, y=480, size=66, lh=.8)), (.85, pip("think")))
V.line("At zero the position is nine, so D is nine. Finished. Check it: differentiate twice, and you're back at six t plus four.",
       r"$s(t)=$ *$t^3+2t^2-6t+9$*",
       (.05, set_("h", n=2)), (.2, hl("s0", dur=1.4)), (.36, set_("h", n=3)), (.44, hl("h", line=2, dur=2)), (.85, hl("a", dur=1.6)), (.88, pip("cheer")), gap=1)

V.line("Now without the constants. Put in zero, and the position is zero. But it has to be nine. No C, no way to fit the start.",
       r"Without $+C$ the *start value* can't fit",
       (0, clear()), (.08, add("n", "tex", tex=r"s(t)=t^3+2t^2", x=960, y=420, size=110, align="center")), (.25, add("n0", "tex", tex=r"s(0)=0", x=600, y=680, size=110, align="center", color=4)), (.5, add("n9", "tex", tex=r"s(0)=9", x=1300, y=680, size=110, align="center", color=3)), (.75, cross("n0")), (.78, pip("worried")),
       head=("Watch out", "No C, no start", 4))
V.line("So: go backwards. Write plus C at once. Then put the start value in, before you go backwards again.",
       r"Backwards, *$+C$*, then the start value",
       (0, clear()), (.05, add("a1", "text", text="1.  go backwards", x=380, y=400, size=80)), (.28, add("a2", "text", text="2.  write $+C$ at once", x=380, y=550, size=80, color="cyan")), (.5, add("a3", "text", text="3.  put the start value in", x=380, y=700, size=80)), (.85, pip("cheer")),
       head=("Remember", "Backwards, plus C, start value", 3))
V.notes(understand="An antiderivative goes backwards from the speed to the position. The derivative can't see a constant, so there is a whole family of answers. The start value picks the right one.",
        remember=["∫xⁿ dx = xⁿ⁺¹/(n + 1) + C for n ≠ −1, and ∫1/x dx = ln|x| + C.", "Check your answer: differentiate it, and you must get the start back.", "Given f″? Go backwards twice, with a new constant each time."],
        trap="Forgetting + C, or adding it only at the very end. The first C becomes C·t when you go backwards again.",
        check=("Find f if f′(x) = 6x² − 2x and f(1) = 6.", "f(x) = 2x³ − x² + C. f(1) = 2 − 1 + C = 6, so C = 5. **f(x) = 2x³ − x² + 5**."))
V.save()
