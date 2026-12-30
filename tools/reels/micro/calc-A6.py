from dsl import *
V = Video("calc-A6", topic="A6", title="Newton's method", next="Next: maxima and minima", poster=4)
f = lambda x: x**3 + 2*x - 4; d = lambda x: 3*x*x + 2
x1 = 1 - f(1)/d(1); x2 = x1 - f(x1)/d(x1); x3 = x2 - f(x2)/d(x2)
assert (f(1), d(1), round(x1, 6), round(f(x1), 6), round(d(x1), 6)) == (-1, 5, 1.2, .128, 6.32)
assert f"{x2:.4f} {x3:.4f} {x3 - f(x3)/d(x3):.4f}" == "1.1797 1.1795 1.1795"
g = lambda x: x**3 - 3*x + 6; assert g(1) == 4 and 3*1 - 3 == 0
OX, OY, U, Q = -580, 580, 1300, 92          # the curve near its root, stretched sideways
P = lambda x, y=0: [round(OX + U*x), round(OY - Q*y)]
W = lambda x, y=0: [round(-6200 + 6000*x), round(OY - 420*y)]      # the same curve, looked at from close by
dt = lambda id, x, y, c="yellow": add(id, "shape", x=W(x, y)[0], y=W(x, y)[1], r=14, fill=1, color=c, over=True)
dot = lambda id, x, y, c="yellow": add(id, "shape", x=P(x, y)[0], y=P(x, y)[1], r=13, fill=1, color=c, over=True)

V.line("Solve this. x cubed plus two x equals four. You can't get x alone here, and no easy formula helps.",
       r"$x^3+2x=4$: *no easy formula*",
       (0, add("e", "tex", tex=r"x^3+2x=4", x=960, y=580, size=170, align="center")), (.05, pip("wave")), (.6, pip("think")), head=("The question", "How do you solve this?"))
V.line("But you can draw it. Bring the four over, and look where the curve crosses the axis. That crossing is the answer.",
       r"Bring everything to one side: where is $f(x)=0$?",
       (0, clear()), (.02, add("ax", "line", pts=[P(.68), P(1.62)], color="dim", width=5)), (.2, add("c", "line", pts=curve(f, .7, 1.6, OX, OY, U, Q), color=0, width=8, over=True)), (.3, add("fx", "tex", tex=r"f(x)=x^3+2x-4", x=330, y=330, size=70, color=0)),
       (.62, add("rt", "shape", x=P(x3)[0], y=P(x3)[1], r=17, fill=0, color=3, over=True)), (.7, add("rl", "text", text="the answer", x=P(x3)[0] - 20, y=520, size=50, align="right", color=3)), (.75, pip("point", look=P(x3))), gap=.8)

V.line("A curve is hard. A straight line is easy. So stand on the curve at x equals one, and take the tangent: the straight line that just touches it there.",
       r"Swap the curve for its *tangent*, a straight line",
       (.05, rm("rt", "rl")), (.42, dot("p0", 1, -1)), (.46, add("l0", "text", text=r"$x=1$", x=P(1, -1)[0] + 40, y=P(1, -1)[1] + 50, size=54, color="yellow")), (.6, add("t0", "line", pts=[P(.86, -1.7), P(1.42, 1.1)], color=2, width=6, over=True)), (.8, hl("t0", dur=1.6)),
       head=("The idea", "Follow a straight line"))
V.line("Now slide along the tangent until you hit the axis. You land at one point two. And the real answer is right next to it.",
       r"The tangent hits the axis at *1.2*, very close to the answer",
       (.1, hl("t0", dur=1.5)), (.42, dot("p1", 1.2, 0, 2)), (.48, add("l1", "text", text="1.2", x=P(1.2)[0] + 34, y=OY + 62, size=54, color=2)), (.75, add("rt", "shape", x=P(x3)[0], y=P(x3)[1], r=17, fill=0, color=3, over=True)), (.8, pip("wow")))
V.line("So one point two is a better guess than one. Do the same again from there, and you land even closer. That's Newton's method.",
       r"Better guess, same trick again: *Newton's method*",
       (.08, clear()), (.1, add("ax", "line", pts=[W(1.09), W(1.29)], color="dim", width=5)), (.12, add("c", "line", pts=curve(f, 1.1, 1.28, -6200, OY, 6000, 420), color=0, width=8, over=True)), (.16, dt("q1", 1.2, 0, 2)), (.18, add("m1", "text", text="1.2", x=W(1.2)[0] + 30, y=OY + 66, size=58, color=2)),
       (.42, dt("q2", 1.2, .128)), (.42, add("up", "line", pts=[W(1.2), W(1.2, .128)], color="yellow", width=4, over=True)), (.55, add("t1", "line", pts=[W(1.145, .128 - 6.32*.055), W(1.245, .128 + 6.32*.045)], color=1, width=6, over=True)), (.68, dt("q3", 1.1797, 0, 3)), (.72, add("m3", "text", text="1.1797", x=W(1.1797)[0] - 30, y=OY - 34, size=58, align="right", color=3)), (.8, pip("nod")), gap=1)

V.line("As a formula. You know the height, f of x, and the slope, f prime. Slope means height over step. So the step is height over slope.",
       r"step $=\dfrac{\text{height}}{\text{slope}}=\dfrac{f(x)}{f'(x)}$",
       (0, clear()), (.03, add("tri", "poly", pts=[[330, 780], [930, 780], [930, 380]], color=2)), (.25, add("h", "tex", tex=r"f(x)", x=960, y=600, size=72)), (.4, add("sl", "text", text="slope $f'(x)$", x=590, y=520, size=60, align="right", color=2)), (.72, add("st", "text", text="step", x=630, y=850, size=60, align="center", color="cyan")), (.78, pip("point")),
       head=("The rule", "Height divided by slope"))
V.line("The new x is the old x, minus f of x over f prime of x. That's the only formula you need.",
       r"new $x$ $=$ old $x$ $-\dfrac{f(x)}{f'(x)}$",
       (0, clear()), (.02, add("r", "tex", tex=r"x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}", x=960, y=590, size=140, align="center")), (.6, hl("r", dur=2)), (.7, pip("nod")), gap=.9)

V.line("The example. First write f and f prime on your paper. Then plug in x equals one.",
       r"First write down $f$ *and* $f'$",
       (0, clear()), (.1, add("f1", "tex", tex=r"f(x)=x^3+2x-4", x=150, y=330, size=72, color=0)), (.32, add("f2", "tex", tex=r"f'(x)=3x^2+2", x=1010, y=330, size=72, color=2)),
       (.6, add("t", "table", rows=[["$x$", "$f(x)$", "$f'(x)$", "new $x$"], ["1", "$-1$", "5", "1.2"], ["1.2", "0.128", "6.32", "1.1797"], ["1.1797", "0.0015", "6.18", "1.1795"]], x=150, y=420, size=56, rowh=104, colw=[330, 330, 330, 370], n=1)), head=("The example", "Three steps, four decimals"))
V.line("f of one is minus one, and f prime of one is five. One minus minus one fifth. That's one plus zero point two, so one point two.",
       r"$1-\dfrac{-1}{5}=1+0.2=$ *1.2*", (.05, set_("t", n=2)), (.75, hl("t", row=1, col=3, dur=1.6)), (.8, pip("nod")))
V.line("Now one point two goes in. f is zero point one two eight, f prime is six point three two. You get one point one seven nine seven.",
       r"$1.2-\dfrac{0.128}{6.32}=$ *1.1797*", (.1, set_("t", n=3)), (.75, hl("t", row=2, col=3, dur=1.6)))
V.line("Once more: one point one seven nine five. After that, the first four decimals don't change any more. So you can stop.",
       r"The decimals stay the same: *stop*. $x\approx1.1795$", (.1, set_("t", n=4)), (.55, hl("t", row=3, col=3, dur=2)), (.85, pip("cheer", say="stop")), gap=1)

V.line("When does it fail? Take this curve and start at one. The slope there is zero, so the tangent is flat. It never reaches the axis.",
       r"$f'(x)=0$: the tangent is *flat*",
       (0, clear()), (.05, add("ax", "line", pts=[[420, 800], [1500, 800]], color="dim", width=5)), (.15, add("c", "line", pts=curve(g, -2.42, 2.3, 960, 800, 210, 52), color=0, width=8, over=True)), (.16, add("gx", "tex", tex=r"x^3-3x+6", x=1475, y=330, size=66, color=0)),
       (.35, add("s", "shape", x=1170, y=800 - 4*52, r=13, fill=1, color="yellow", over=True)), (.6, add("tt", "line", pts=[[820, 592], [1560, 592]], color=4, width=6, over=True)), (.7, pip("worried")), head=("Watch out", "A flat tangent", 4))
V.line("In the formula you'd divide by zero. Then pick another start. And between the steps, keep all the digits in your calculator.",
       r"Dividing by 0? *Pick another start.*", (.15, add("z", "tex", tex=r"\frac{4}{0}", x=240, y=470, size=120, align="center", color=4)), (.32, cross("z")), (.6, pip("write")), gap=.9)
V.line("So: everything on one side. Write f and f prime. Then old x minus f over f prime, again and again, until the decimals stay the same.",
       r"$x-\dfrac{f(x)}{f'(x)}$, *again and again*",
       (0, clear()), (.05, add("a", "text", text=r"1.  everything on one side: $f(x)=0$", x=300, y=400, size=74)), (.28, add("b", "text", text=r"2.  write $f$ and $f'$", x=300, y=550, size=74)), (.5, add("e", "text", text=r"3.  repeat until the decimals stay the same", x=300, y=700, size=74)), (.88, pip("cheer")), head=("Remember", "Slide, land, repeat", 3))
V.notes(understand="You replace the curve by its tangent, because a straight line is easy to solve. Where the tangent meets the x-axis is your next, better guess.",
        remember=["Bring everything to one side first: f(x) = 0.", "x_new = x − f(x)/f′(x). Write f and f′ down before you start.", "Stop when the decimals you need don't change any more. Radians for sin and cos."],
        trap="Rounding between the steps, or a start where f′(x) = 0. There the tangent is flat and you would divide by 0.",
        check=("Use Newton's method on x² − 10 = 0 with x₁ = 3. Find x₂ and x₃ to four decimals.", "f′(x) = 2x. x₂ = 3 − (−1)/6 = 3.1667. x₃ = 3.16667 − 0.02778/6.33333 = **3.1623**."))
y = 3 + 1/6; assert f"{y:.4f} {y*y - 10:.5f} {y - (y*y - 10)/(2*y):.4f}" == "3.1667 0.02778 3.1623"
assert f"{f(x2):.4f} {d(x2):.2f}" == "0.0015 6.18"
V.save()
