from dsl import *
V = Video("ics-N2", topic="N2", title="How a network learns", next="Next: convolution", poster=6)

def bx(id, v, cx, y, w=240, h=120, size=70, **k): return add(id, "box", x=cx - w / 2, y=y, w=w, h=h, value=v, size=size, **k)
def ar(id, a, b, **k): return add(id, "arrow", **{"from": a, "to": b}, **{"color": "dim", "width": 7, **k})
def tx(id, s, x, y, size=54, **k): return add(id, "text", text=s, x=x, y=y, size=size, **{"align": "center", **k})
def tq(id, s, x, y, size=80, **k): return add(id, "tex", tex=s, x=x, y=y, size=size, **{"align": "center", **k})
CX, CY, SX, SY = 560, 780, 2500, 1649                     # the valley L = 9 (w - 1.1)^2 in screen pixels
def P(w): return [CX + (w - 1.1) * SX, CY - 9 * (w - 1.1) ** 2 * SY]
def B(w): p = P(w); return dict(x=p[0], y=p[1] - 22)
curve = [P(.94 + .32 * i / 30) for i in range(31)]

# ---- hook
V.line("Three kilos of mangoes cost three point three euros. You guess one point two euros per kilo. How could a machine correct that guess?",
       r"3 kg cost 3.3 euros. Your guess: *1.2 per kilo*. How to correct it?",
       (0, bx("x", "3", 330, 330, color=0)), (.05, tx("xt", "$x$: kilos", 330, 305)), (.1, pip("wave")), (.25, bx("y", "3.3", 1330, 640, color=3)), (.3, tx("yt", "$y$: true price", 1330, 815)), (.55, add("w", "shape", r=95, x=830, y=390, color=2)), (.58, tq("wt", r"\times 1.2", 830, 415, 64, over=True)), (.85, pip("think")),
       head=("The question", "What's the price per kilo?"))
V.line("This is the smallest network there is. One weight, w. Its prediction is called y hat: w times x.",
       r"The smallest network: one *weight*. Prediction *$\hat y=w\cdot x$*",
       (.05, ar("a1", [465, 390], [722, 390])), (.35, hl("w", dur=1.6)), (.5, ar("a2", [938, 390], [1195, 390])), (.6, bx("h", "?", 1330, 330, color="cyan")), (.65, tx("ht", r"$\hat y$: prediction", 1330, 305)))

# ---- loss
V.line("First, predict. One point two times three is three point six. But the true price is three point three.",
       r"Predict: $\hat y=1.2\cdot 3=$ *3.6*. True: $y=3.3$.",
       (.1, pulse("a1")), (.3, pulse("a2")), (.45, set_("h", value="3.6")), (.8, hl("y", dur=1.8)),
       head=("The mistake", "Predict, and see how wrong"))
V.line("How wrong is that? The loss says it: y minus y hat, squared. The square makes too high and too low both count.",
       r"The *loss* measures how wrong: $L=(y-\hat y)^2=0.09$",
       (.1, hl("h", dur=1.2)), (.15, hl("y", dur=1.2)), (.35, tq("L", r"L=(y-\hat y)^2\cssId{b}{{}=(-0.3)^2}\cssId{c}{{}=0.09}", 600, 730, 74, hide=["b", "c"])), (.65, set_("L", show="b")), (.85, set_("L", show="c")), gap=.9)

# ---- the valley
V.line("Now draw the loss for every possible w. You get a valley. The best w is at the bottom, and we stand up here.",
       r"The loss for every $w$ is a *valley*. We stand at $w=1.2$.",
       (0, clear()), (.05, ar("ax", [130, CY], [1010, CY], width=5)), (.08, tq("axw", "w", 1040, CY + 14, 60)), (.12, tx("axl", "loss", 200, 360, 50, color="dim")), (.2, add("cv", "line", pts=curve, color="cyan", width=9)),
       (.65, tq("t1", "1.1", P(1.1)[0], CY + 66, 54, color=3)), (.85, add("ball", "shape", r=22, color=2, fill=1, over=True, **B(1.2))), (.88, tq("t2", "1.2", P(1.2)[0], CY + 66, 54, color=2)),
       (.3, tq("Lw", r"L=(3.3-3w)^2", 1420, 400, 84)),
       head=("The idea", "Walk downhill"))
p = P(1.2); s = 1.187
V.line("Imagine thick fog in that valley. You can't see the bottom. But your feet feel the slope, so you step downhill.",
       r"In fog you can't see the bottom. But you *feel the slope*.",
       (0, rm("Lw")), (.08, add("fog", "icon", name="cloud-fog", x=1420, y=440, size=300, color="dim")), (.5, hl("ball", dur=1.5)), (.6, add("tan", "line", pts=[[p[0] - 95, p[1] + 95 * s], [p[0] + 95, p[1] - 95 * s]], color="yellow", width=9, over=True)), (.85, ar("go", [p[0] - 60, p[1] - 90], [p[0] - 170, p[1] + 25], color="yellow", width=9, over=True)))
V.line("That slope is called the gradient. The new w is the old w, minus eta times the gradient. Minus, because you go down.",
       r"The *gradient* is the slope. We go *down*, so *minus*.",
       (0, rm("fog")), (.1, hl("tan", dur=1.6)), (.3, tq("R", r"w\leftarrow w\cssId{m}{{}-{}}{\color{yellow}{\eta}}\cdot{\color{orange}{\frac{\partial L}{\partial w}}}", 1400, 410, 92)), (.75, hl("R", part="m", dur=2, color="red")), (.8, hl("go", dur=1.5)), (.9, pip("nod")))
V.line("Eta is the learning rate. It says how big your step is.",
       r"*$\eta$* is the *learning rate*: the size of the step.",
       (.1, tx("e", r"$\eta$ = step size", 1400, 560, 64, color="yellow")), (.6, hl("e", dur=1.6)), gap=.9)

# ---- one update
ST = [r"\tfrac{\partial L}{\partial w} &= -2x\,(y-\hat y)", r"&= -2\cdot 3\cdot(-0.3)", r"&= 1.8", r"w &= 1.2-0.01\cdot 1.8", r"&= \color{cyan}{1.182}"]
V.line("Now one full update, with eta zero point zero one. The slope is the derivative of the loss: minus two x, times y minus y hat.",
       r"With $\eta=0.01$. The derivative of $(y-wx)^2$ is *$-2x(y-\hat y)$*.",
       (0, rm("e")), (.05, move("R", y=340, s=.8)), (.55, add("st", "steps", lines=ST, x=1090, y=480, size=62)),
       head=("Exam example", "One full update"))
V.line("Put the numbers in. Minus two, times three, times minus zero point three. That's plus one point eight.",
       r"$-2\cdot 3\cdot(-0.3)=$ *$+1.8$*",
       (.3, set_("st", n=2)), (.8, set_("st", n=3)), (.85, hl("tan", dur=1.5)))
V.line("Now the update. One point two minus zero point zero one times one point eight. The new w is one point one eight two.",
       r"$w=1.2-0.01\cdot 1.8=$ *1.182*",
       (.15, set_("st", n=4)), (.6, rm("tan", "go")), (.65, set_("st", n=5)), (.75, move("ball", **B(1.182))), (.8, hl("ball", dur=1.6)), gap=.8)
V.line("Check it. The prediction is now three point five four six. Closer to three point three. Repeat it, and w reaches one point one.",
       r"New $\hat y=1.182\cdot 3=3.546$: *closer* to 3.3. Repeat!",
       (.1, pip("point", look=[900, 700])), *[(.55 + .07 * i, move("ball", **B(1.1 + .1 * .82 * .6 ** i))) for i in range(1, 6)], (.95, hl("t1", dur=1.2)), (.95, pip("nod")), gap=.9)

# ---- learning rate
big = [.1, -.116, .1346, -.156]
V.line("If eta is too small, you creep, and training takes forever. If it's too big, you jump across the valley and land even higher.",
       r"*$\eta$ too small*: very slow. *$\eta$ too big*: you jump over the bottom.",
       (0, rm("st", "R")), (0, move("ball", **B(1.2))), (.05, tx("s1", r"$\eta$ too small: slow", 1420, 420, 62, color=0)), *[(.1 + .06 * i, move("ball", **B(1.2 - .004 * i))) for i in range(1, 5)],
       (.5, move("ball", **B(1.2))), (.55, tx("s2", r"$\eta$ too big: jumps over", 1420, 560, 62, color=4)), *[(.6 + .1 * i, move("ball", **B(1.1 + big[i]))) for i in range(1, 4)], (.7, pip("worried")),
       head=("Step size", "Too small, too big"), gap=.8)

# ---- backpropagation
n1 = [f"0.{a}-1.{b}" for b in range(4) for a in range(3)]; n2 = [f"1.{a}-2.{b}" for b in range(2) for a in range(4)]
N = {f"{i}.{j}": [220 + 400 * i, 260 + 440 * (j + .5) / n] for i, n in enumerate([3, 4, 2]) for j in range(n)}
V.line("Real networks have many weights. Forward, they compute the prediction and the loss. Then backpropagation goes backward and finds the gradient for every weight.",
       r"*Forward*: prediction and loss. *Backpropagation*: every gradient, backward.",
       (0, clear()), (.03, add("n", "graph", nodes=N, edges=n1 + n2, names={k: "" for k in N}, color={k: {"0": "dim", "1": 1, "2": 3}[k[0]] for k in N}, stagger=.01)), (.05, bx("lo", "loss", 1480, 420, 260, color=4)), (.05, ar("al", [1080, 480], [1335, 480])),
       (.22, tx("fw", "forward →", 620, 780, 60, color="cyan")), (.24, set_("n", edgeColor=n1, color="cyan")), (.32, set_("n", edgeColor=n2, color="cyan")), (.42, pulse("al")), (.46, hl("lo", dur=1.2)),
       (.6, set_("fw", text="← backpropagation", color=2)), (.68, set_("al", color=2)), (.74, set_("n", edgeColor=n2, color=2)), (.84, set_("n", edgeColor=n1, color=2)), (.95, pip("nod")),
       head=("Real networks", "The same, for many weights"), gap=.9)

# ---- trap, takeaway
V.line("The usual mistake is a plus sign in the update. The gradient points uphill, to a bigger loss. So subtract it.",
       r"The gradient points *uphill*. So *subtract* it.",
       (0, clear()), (.02, pip("worried")), (.1, tq("bad", r"w\leftarrow w+\eta\cdot\frac{\partial L}{\partial w}", 960, 420, 104, color=4)), (.35, cross("bad")), (.75, tq("good", r"w\leftarrow w-\eta\cdot\frac{\partial L}{\partial w}", 960, 700, 104, color=3)),
       head=("Watch out", "The minus sign", 4), gap=.9)
V.line("So learning is a loop. Predict, measure the loss, find the slope, take a small step down.",
       r"*Predict, loss, gradient, step down.* Again and again.",
       (0, clear()), *[e for i, (f, t, c) in enumerate([(.28, "predict", 0), (.42, "loss", 4), (.6, "gradient", 2), (.78, "step down", 3)]) for e in ([(f, bx(f"k{i}", t, 280 + 430 * i, 420, 320, 140, 56, color=c))] + ([(f, ar(f"j{i}", [448 + 430 * (i - 1), 490], [542 + 430 * (i - 1), 490]))] if i else []))],
       (.88, add("back", "arrow", **{"from": [1570, 575], "to": [280, 575]}, via=[[1570, 690], [280, 690]], color="cyan", width=8)), (.95, pip("cheer")),
       head=("Remember", "Four steps, repeated", 3))

V.notes(understand="The loss says how wrong the network is. The gradient is the slope of the loss for one weight. Training takes many small steps downhill, so the loss gets smaller.",
        remember=["Update rule: **w ← w − η · ∂L/∂w** (η = learning rate = step size).",
                  "For ŷ = wx and L = (y − ŷ)²: **∂L/∂w = −2x(y − ŷ)**. If the question uses L = ½(y − ŷ)², the 2 disappears: −x(y − ŷ).",
                  "**Forward pass**: prediction and loss. **Backpropagation**: the gradients, from the loss backward. Then every weight is updated."],
        trap="Adding the gradient instead of subtracting it. Quick check: if the prediction was too big (and x > 0), w must go down.",
        check=("ŷ = wx, L = (y − ŷ)², w = 2, x = 2, y = 5, η = 0.1. Do one update. Is the new prediction better?",
               "ŷ = 4, so y − ŷ = 1. Gradient: −2 · 2 · 1 = −4. New w = 2 − 0.1 · (−4) = **2.4**. New ŷ = 4.8, closer to 5: **better**."))
V.save()
