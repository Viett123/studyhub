from dsl import *
V = Video("ics-N1", topic="N1", title="The perceptron", next="Next: training a network", poster=11)

def seg(id, a, b, **k): return add(id, "arrow", **{"from": a, "to": b}, **{"color": "dim", "width": 7, **k})
CY = 460                                     # height of the sum circle

# ---- hook: a small decision
V.line("Cinema tonight? One friend is coming. But two hours of homework are waiting.",
       r"Cinema tonight? *1 friend* is coming, *2 hours* of homework are left.",
       (0, add("film", "icon", name="clapperboard", x=1330, y=CY, size=300, color="cyan")), (.1, pip("wave")),
       (.4, add("i1", "icon", name="users", x=190, y=335, size=120, color=3, label="friends")), (.44, add("x1", "box", x=300, y=280, w=130, h=120, value="1", size=76, color=3)),
       (.68, add("i2", "icon", name="book-open", x=190, y=575, size=120, color=4, label="homework")), (.72, add("x2", "box", x=300, y=520, w=130, h=120, value="2", size=76, color=4)),
       head=("The question", "Cinema or homework?"))
V.line("The friend pulls you out, the homework holds you back. A perceptron weighs things up just like that.",
       r"One says go, one says stay. A *perceptron* weighs them up.",
       (.05, seg("p1", [450, 340], [1130, 430], color=3, width=10)), (.32, seg("p2", [1130, 500], [450, 580], color=4, width=10)), (.6, pip("think")), (.7, hl("film", dur=1.5)), gap=.8)

# ---- weights
V.line("Each input gets a weight. It says how much that input counts, and in which direction.",
       r"Each *input* $x$ gets a *weight* $w$: how much it counts, and which way.",
       (0, rm("p1", "p2")), (.02, move("film", x=1560, y=CY, s=.65)), (.25, seg("go", [1070, CY], [1430, CY])), (.3, add("gq", "text", text="?", x=1250, y=CY - 30, size=80, align="center", color="cyan")), (.05, add("S", "shape", r=92, x=960, y=CY, color=1)), (.05, add("St", "tex", tex=r"\Sigma", x=960, y=CY + 32, size=96, align="center", over=True)),
       (.15, seg("a1", [450, 340], [860, CY - 32])), (.2, seg("a2", [450, 580], [860, CY + 32])),
       (.3, add("w1", "tex", tex=r"w_1", x=655, y=352, size=72, align="center", color=2)), (.4, add("w2", "tex", tex=r"w_2", x=655, y=632, size=72, align="center", color=2)),
       (.75, hl("w1", dur=1.4)), (.75, hl("w2", dur=1.4)),
       head=("The idea", "A weight for every input"))
V.line("Say a friend counts plus zero point four. An hour of homework counts minus zero point three.",
       r"A friend counts *$+0.4$*, an hour of homework *$-0.3$*.",
       (.3, set_("w1", tex=r"\times\,0.4")), (.3, set_("a1", color=3)), (.8, set_("w2", tex=r"\times(-0.3)")), (.8, set_("a2", color=4)))
SUM = r"\cssId{z}{z=}\,\cssId{a}{0.4}\cssId{b}{{}-0.6}\cssId{c}{{}+0.1}\cssId{d}{{}=-0.1}"
V.line("Now multiply. One friend times zero point four gives zero point four.",
       r"1 friend: $1\cdot 0.4=$ *0.4*",
       (.15, hl("x1", dur=1.4)), (.35, hl("w1", dur=1.4)), (.55, pulse("a1")), (.75, add("sum", "tex", tex=SUM, x=800, y=850, size=100, align="center", hide=["z", "b", "c", "d"])))
V.line("Two hours times minus zero point three gives minus zero point six.",
       r"2 hours: $2\cdot(-0.3)=$ *$-0.6$*",
       (.05, hl("x2", dur=1.4)), (.3, hl("w2", dur=1.4)), (.55, pulse("a2")), (.75, set_("sum", show="b")))
V.line("Then comes one extra number, the bias. It's how far you lean towards yes before any input counts.",
       r"The *bias* $b=0.1$: how far you lean to yes *before any input*.",
       (.2, add("b", "box", x=885, y=640, w=150, h=90, value="+0.1", size=54, color="yellow")), (.2, add("bt", "text", text="bias", x=1060, y=702, size=52, color="yellow")), (.3, seg("ab", [960, 632], [960, 562], color="yellow")), (.45, pulse("ab")), (.6, hl("b", dur=2)), (.85, set_("sum", show="c")), (.05, pip("point", look=[960, 680])))
V.line("Add it all up, and you get minus zero point one. This sum is called z.",
       r"Add everything: *$z=-0.1$*",
       (.05, hl("S", dur=1.8)), (.45, set_("sum", show="d")), (.85, set_("sum", show="z")), (.9, pip("nod")), gap=.9)

# ---- activation
V.line("Now an activation function turns the sum into the output. A common one is ReLU.",
       r"The *activation function* turns $z$ into the output. Ours: *ReLU*.",
       (0, rm("film", "go", "gq")), (.05, seg("a3", [1062, CY], [1190, CY])), (.1, add("z", "tex", tex=r"-0.1", x=1124, y=CY - 28, size=54, align="center")),
       (.2, add("F", "shape", kind="rect", x=1330, y=CY, w=260, h=210, color="cyan")), (.3, add("ax", "line", pts=[[1330, 380], [1330, 545]], color="dim", width=3, over=True)), (.3, add("ax2", "line", pts=[[1220, 500], [1440, 500]], color="dim", width=3, over=True)),
       (.4, seg("a4", [1470, CY], [1575, CY])), (.45, add("y", "box", x=1590, y=CY - 60, w=170, h=120, value="?", size=76)), (.88, add("Ft", "text", text="ReLU", x=1330, y=330, size=56, align="center", color="cyan")),
       head=("The last step", "What to do with the sum?"))
V.line("Below zero means silence, so zero comes out. Above zero, the sum goes through unchanged.",
       r"ReLU: below 0 gives *0*, above 0 goes *through unchanged*.",
       (.15, add("r1", "line", pts=[[1222, 500], [1330, 500]], color="cyan", width=11, over=True)), (.6, add("r2", "line", pts=[[1330, 500], [1434, 396]], color="cyan", width=11, over=True)))
V.line("Minus zero point one is below zero, so the output is zero. You stay at home.",
       r"$z=-0.1<0$, so the output is *0*: you stay at home.",
       (.05, hl("z", dur=1.5)), (.15, pulse("a3")), (.25, add("dot", "shape", r=15, x=1300, y=500, color=2, fill=1, over=True)), (.55, pulse("a4")), (.6, set_("y", value="0")), (.8, add("out", "icon", name="house", x=1675, y=310, size=120, color=4)), gap=.9)
V.line("With two friends, the sum is plus zero point three. That goes through, so the output is zero point three.",
       r"Two friends: $z=0.8-0.6+0.1=0.3$, so the output is *0.3*.",
       (.05, set_("x1", value="2")), (.15, pulse("a1")), (.3, set_("sum", tex=r"z=0.8-0.6+0.1=0.3", show=["z", "a", "b", "c", "d"])), (.4, set_("z", tex=r"0.3")), (.55, move("dot", x=1420, y=410)), (.7, pulse("a4")), (.85, set_("y", value="0.3")), (.88, set_("out", name="clapperboard", color=3)), (.9, pip("wow")), gap=.9)
V.line("As a formula: the output, y hat, is f of the weighted sum plus the bias. And f is the activation function.",
       r"*$\hat y=f(w_1x_1+w_2x_2+b)$*, where $f$ is the activation function.",
       (.02, set_("sum", tex=r"\hat y={\color{cyan}{f}}({\color{orange}{w_1}}x_1+{\color{orange}{w_2}}x_2+{\color{yellow}{b}})")), (.35, hl("S", dur=1.4)), (.55, hl("b", dur=1.4)), (.75, hl("F", dur=1.8)))

# ---- the network
NX, NY, H = [170, 540, 910], 295, 570
L = [4, 5, 3]
N = {f"{i}.{j}": [NX[i], NY + H * (j + .5) / n] for i, n in enumerate(L) for j in range(n)}
E1 = [f"0.{a}-1.{b}" for b in range(5) for a in range(4)]
E2 = [f"1.{a}-2.{b}" for b in range(3) for a in range(5)]
names = {k: (rf"$x_{int(k[2]) + 1}$" if k[0] == "0" else r"$\Sigma$") for k in N}
colr = {k: {"0": "dim", "1": 1, "2": 3}[k[0]] for k in N}
V.line("One perceptron makes one small decision. For harder tasks we connect many, in layers.",
       r"Harder task? Connect *many perceptrons* in *layers*.",
       (0, clear()), (.08, add("one", "graph", nodes={"p": N["1.2"]}, edges=[], names={"p": r"$\Sigma$"}, color={"p": 1})), (.6, rm("one")), (.6, add("n", "graph", nodes=N, edges=[], names=names, color=colr, size=40)),
       head=("The network", "Many perceptrons in layers"))
V.line("Every input goes to all five perceptrons in the hidden layer. Those feed all three in the output layer.",
       r"*Input* layer 4, *hidden* layer 5, *output* layer 3.",
       (.05, add("t0", "text", text="input", x=NX[0], y=285, size=46, align="center", color="dim")), (.15, set_("n", addEdge=E1, color="dim")), (.35, add("t1", "text", text="hidden", x=NX[1], y=285, size=46, align="center", color=1)),
       (.6, set_("n", addEdge=E2, color="dim")), (.85, add("t2", "text", text="output", x=NX[2], y=285, size=46, align="center", color=3)), gap=.8)
V.line("A typical question: how many learnable parameters? That's every weight and every bias, the numbers that training changes.",
       r"*Learnable parameters* = all weights + all biases.",
       (.1, pip("think")), (.3, add("q", "text", text="weights + biases = ?", x=1420, y=390, size=64, align="center")), (.9, hl("q", dur=1.2)),
       head=("Exam question", "Count the parameters"))
one = [f"0.{a}-1.2" for a in range(4)]
V.line("Take one hidden perceptron. Four inputs reach it, so it has four weights. Every line is one weight.",
       r"One perceptron, 4 inputs: *4 weights*. Every line is a weight.",
       (.05, hl("n", node="1.2", dur=2.5)), (.35, set_("n", edgeColor=one, color=2)), (.7, set_("q", text="1 line = 1 weight")), (.75, hl("q", dur=1.5)))
C = [[r"4\times 5 &= 20", "weights"], [r"5\times 3 &= 15", "weights"], [r"5+3 &= 8", "biases"], [r"20+15+8 &= \color{cyan}{43}"]]
V.line("There are five like it. So the first gap has four times five, twenty weights.",
       r"First gap: $4\cdot 5=$ *20 weights*",
       (.1, set_("n", edgeColor=E1, color=2)), (.4, rm("q")), (.6, add("c", "steps", lines=C, x=1040, y=400, size=76)))
V.line("Second gap, same idea. Five times three is fifteen.",
       r"Second gap: $5\cdot 3=$ *15 weights*",
       (.1, set_("n", edgeColor=E1, color="dim")), (.15, set_("n", edgeColor=E2, color=2)), (.6, set_("c", n=2)))
V.line("And each perceptron has its own bias. Five plus three: eight biases.",
       r"One *bias* per perceptron: $5+3=$ *8*",
       (.05, set_("n", edgeColor=E2, color="dim")), *[(.2 + .04 * i, set_("n", node=k, color="yellow")) for i, k in enumerate([k for k in N if k[0] != "0"])], (.75, set_("c", n=3)))
V.line("Twenty plus fifteen plus eight is forty-three learnable parameters.",
       r"$20+15+8=$ *43 learnable parameters*",
       (.4, set_("c", n=4)), (.7, hl("c", line=3, dur=1.6)), (.8, pip("nod")), gap=1)

# ---- trap
V.line("The usual mistake: giving the inputs a bias too. Then you'd get forty-seven.",
       r"The trap: $4+5+3=12$ biases, so $47$.",
       (0, rm("c")), (.3, set_("n", node="0.0", color=4)), (.34, set_("n", node="0.1", color=4)), (.38, set_("n", node="0.2", color=4)), (.42, set_("n", node="0.3", color=4)),
       (.5, add("bad", "tex", tex=r"35+12=47", x=1420, y=450, size=96, align="center", color=4)), (.1, pip("worried")), (.95, cross("bad")),
       head=("Watch out", "Inputs have no bias", 4))
V.line("But inputs only hand numbers in. They add nothing up, so no bias. Forty-three is right.",
       r"Inputs only *pass numbers in*. No sum, no bias.",
       *[(.1 + .04 * j, set_("n", node=f"0.{j}", color="dim")) for j in range(4)], (.75, add("good", "tex", tex=r"35+8=43", x=1420, y=650, size=96, align="center", color=3)), gap=.9)

# ---- takeaway
V.line("So one perceptron does this: multiply, add up, add the bias, activate.",
       r"One perceptron: multiply, add up, *$+\,b$*, activate.",
       (0, clear()), (.1, add("k1", "tex", tex=r"\hat y={\color{cyan}{f}}(\,{\color{orange}{w_1}}x_1+{\color{orange}{w_2}}x_2+\dots+{\color{yellow}{b}}\,)", x=960, y=420, size=104, align="center")),
       head=("Remember", "Two things to write down", 3))
V.line("And to count: multiply neighbouring layers for the weights, then add one bias per perceptron.",
       r"Count: *neighbours multiplied*, plus *one bias per perceptron*.",
       (.15, add("k2", "tex", tex=r"{\color{orange}{4\cdot 5+5\cdot 3}}\;+\;{\color{yellow}{(5+3)}}=43", x=960, y=680, size=104, align="center")), (.8, pip("cheer")))

V.notes(understand="A perceptron is one small decision: multiply each input by its weight, add everything up, add the bias, and send the sum z through an activation function. A neural network is many of these connected in layers.",
        remember=["ŷ = f(w₁x₁ + w₂x₂ + … + b). **ReLU**: max(0, z). **Step**: 1 if z ≥ 0, else 0. **Sigmoid**: 1 / (1 + e⁻ᶻ), always between 0 and 1.",
                  "**Weights** = product of each pair of neighbouring layers, all added up. **Biases** = one per perceptron (hidden + output).",
                  "**Learnable parameters** = weights + biases."],
        trap="Counting a bias for the input nodes. They only pass numbers in, so the 4-5-3 network has 8 biases (not 12) and 43 parameters (not 47). Also: don't forget the bias when you compute z.",
        check=("(a) Inputs (3, 1), weights (0.2, −0.5), bias 0.3, ReLU: what is the output? (b) A network has 2 inputs, 6 hidden perceptrons and 2 outputs. How many learnable parameters?",
               "(a) z = 3 · 0.2 + 1 · (−0.5) + 0.3 = 0.6 − 0.5 + 0.3 = 0.4. It is positive, so ReLU gives **0.4**. (b) Weights: 2 · 6 + 6 · 2 = 24. Biases: 6 + 2 = 8. Together **32**."))
V.save()
