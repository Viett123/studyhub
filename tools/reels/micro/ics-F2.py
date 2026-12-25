from dsl import *
V = Video("ics-F2", topic="F2", title="Four generations of computers", next="Next: algorithms", poster=6)
CX = [300, 720, 1140, 1560]; Y = 385
def tube(x, y, f, k="t"):                               # glass bulb with a glowing wire, on two legs
    return [(f, add(k + "a", "shape", kind="ellipse", rx=62, ry=88, x=x, y=y - 18, color="ink", fill=.06)), (f + .01, add(k + "b", "line", pts=[[x - 28, y + 100], [x - 28, y + 10], [x - 14, y - 40], [x, y + 5], [x + 14, y - 40], [x + 28, y + 10], [x + 28, y + 100]], color=2, width=7, over=True))]
def trans(x, y, f, k="r"):                              # small solid block with three legs
    return [(f, add(k + "a", "shape", kind="rect", w=110, h=76, x=x, y=y - 20, color=1, fill=.5)), *[(f + .01, add(k + f"l{i}", "line", pts=[[x + d, y + 22], [x + d, y + 85]], color="ink", width=7, over=True)) for i, d in enumerate((-32, 0, 32))]]
def name(i, t, f): return (f, add(f"n{i}", "text", text=t, x=CX[i], y=565, size=54, align="center"))
def years(i, t, f): return (f, add(f"y{i}", "text", text=t, x=CX[i], y=635, size=46, align="center", color="dim"))
def bad(i, t, f, c=4): return (f, add(f"b{i}", "text", text=t, x=CX[i], y=725, size=48, align="center", color=c))
def to(i, f): return (f, add(f"a{i}", "arrow", **{"from": [CX[i] + 135, 390], "to": [CX[i + 1] - 135, 390]}, color="dim", width=7))

# ---- hook
V.line("Your phone's chip holds billions of tiny switches. One of the first computers had about seventeen thousand, and it filled a room. What changed?",
       r"17 000 switches filled a *room*. Now billions fit on *one chip*.",
       (0, add("ph", "icon", name="smartphone", x=1390, y=440, size=230, color="cyan")), (.02, pip("wave")), (.15, add("pt", "text", text="billions", x=1390, y=660, size=90, align="center", color="cyan")), (.4, add("rm1", "icon", name="server", x=430, y=440, size=300, color=2)), (.42, add("rm2", "icon", name="server", x=745, y=440, size=300, color=2)), (.52, add("rt", "text", text="17 000", x=587, y=690, size=90, align="center", color=2)), (.9, pip("think")),
       head=("The question", "From a room to a pocket"))

# ---- the idea: a switch
V.line("Inside, a computer is made of switches that turn each other on and off. Every generation is a better way to build that one switch.",
       r"A computer is made of *switches*. New generation = *better switch*",
       (0, clear()), *[(.08 + .05 * i, add(f"s{i}", "icon", name="toggle-left", x=460 + 330 * i, y=470, size=220, color="dim")) for i in range(4)], *[(.3 + .06 * i, set_(f"s{i}", name="toggle-right")) for i in range(4)], *[(.31 + .06 * i, set_(f"s{i}", color=3)) for i in range(4)], *[(.72 + .05 * i, hl(f"s{i}", dur=1)) for i in range(4)], *[(.24 + .06 * i, add(f"w{i}", "arrow", **{"from": [575 + 330 * i, 470], "to": [675 + 330 * i, 470]}, width=6, color="dim")) for i in range(3)],
       head=("The idea", "Always the same part: a switch"))

# ---- four generations, each needed because of the one before
V.line("First generation: the vacuum tube, a glass bulb with a hot wire. It switches, but it's big, it gets hot, and it burns out.",
       r"1st: *vacuum tube*. Big, hot, burns out",
       (0, clear()), *tube(CX[0], Y, .15), name(0, "vacuum tube", .2), years(0, "1951–1959", .3), (.55, hl("ta", dur=2)), bad(0, "hot, burns out", .72), (.85, pip("worried")), head=("Four generations", "Each one fixes the last"))
V.line("Second: the transistor. It does the same job in a small solid block. Smaller, faster, cheaper, and it doesn't burn out all the time.",
       r"2nd: *transistor*. Smaller, faster, cheaper, more durable",
       to(0, .05), *trans(CX[1], Y, .1), name(1, "transistor", .14), years(1, "1959–1965", .25), (.45, hl("ra", dur=2)), (.9, pip("nod")))
V.line("But then you want thousands, and each one has to be wired up. So the third generation puts many transistors on one chip: the integrated circuit.",
       r"3rd: *integrated circuit*. Many transistors on one chip",
       bad(1, "too many wires", .2), to(1, .4), (.5, add("ic", "icon", name="microchip", x=CX[2], y=Y, size=180, color=0)), name(2, "integrated circuit", .8), years(2, "1965–1971", .88))
V.line("Fourth: V L S I, very large scale integration. So many transistors fit on one chip that it holds a whole processor: the microprocessor.",
       r"4th: *VLSI*. A whole processor on one chip",
       bad(2, "still many chips", .05), to(2, .1), (.15, add("vl", "icon", name="cpu", x=CX[3], y=Y, size=180, color=3)), name(3, "VLSI", .2), years(3, "1971–", .3), bad(3, "CPU on one chip", .75, 3), (.9, pip("wow")), gap=.8)
V.line("So it's one story. Tubes get too hot. Transistors need too many wires. A chip solves that, and then one chip holds it all.",
       r"*Tube, transistor, integrated circuit, VLSI*",
       (.22, hl("b0", dur=1.4)), (.24, hl("n0", dur=1.4)), (.4, hl("b1", dur=1.4)), (.42, hl("n1", dur=1.4)), (.62, hl("n2", dur=1.4)), (.82, hl("n3", dur=1.6)), (.84, hl("b3", dur=1.6)), gap=1)

# ---- Moore
assert 9 * 12 == 108 and 108 / 18 == 6 and 50 * 2 ** 6 == 3200 and 50 * 6 == 300 and 100 * 2 ** 4 == 1600 and 5 * 2 ** 2 == 20
V.line("How fast does this go? Moore's law says: the number of transistors on a chip doubles about every eighteen months.",
       r"*Moore's law*: transistors per chip *double every 18 months*",
       (0, clear()), (.3, add("c1", "icon", name="cpu", x=480, y=500, size=200, color=0)), (.62, add("ar", "arrow", **{"from": [630, 500], "to": [980, 500]}, width=9, color=2)), (.7, add("at", "text", text="18 months", x=800, y=460, size=56, align="center", color=2)), (.66, add("c2", "icon", name="cpu", x=1120, y=500, size=200, color=0)), (.68, add("c3", "icon", name="cpu", x=1370, y=500, size=200, color=0)), head=("Moore's law", "Doubling, again and again"))
V.line("An exam question: a chip has fifty million transistors. How many after nine years? First ask: how many doublings is that?",
       r"50 million now. In *9 years*? Count the *doublings* first.",
       (0, clear()), (.15, add("q", "text", text="50 million", x=430, y=360, size=88, align="center", color=0)), (.42, add("qa", "arrow", **{"from": [690, 330], "to": [1130, 330]}, width=9)), (.44, add("qt", "text", text="9 years", x=910, y=300, size=56, align="center")), (.5, add("q2", "text", text="?", x=1290, y=370, size=120, align="center", color=2)), (.8, pip("think")))
V.line("Nine years are one hundred eight months. Divide by eighteen: six doublings.",
       r"$9\times 12=108$ months, $108\div 18=$ *6 doublings*",
       (.15, add("st", "steps", lines=[r"9\times 12 &= 108\ \text{months}", r"108\div 18 &= 6\ \text{doublings}"], x=560, y=560, size=88)), (.55, set_("st", n=2)), (.8, hl("st", line=1, dur=1.6)), gap=.8)
v = [50 * 2 ** i for i in range(7)]; BY = 770
V.line("Now double six times. One hundred, two hundred, four hundred, eight hundred, one thousand six hundred, three thousand two hundred million.",
       r"$50\to100\to200\to400\to800\to1600\to$ *3200 million*",
       (0, clear()), *[(f, add(f"v{i}", "box", x=250 + 200 * i, y=round(BY - 400 * v[i] / 3200), w=140, h=max(8, round(400 * v[i] / 3200)), color=0 if i < 6 else 3)) for i, f in enumerate((.03, .2, .3, .4, .5, .62, .8))],
       *[(f + .02, add(f"l{i}", "text", text=str(v[i]), x=320 + 200 * i, y=round(BY - 400 * v[i] / 3200) - 22, size=50, align="center")) for i, f in enumerate((.03, .2, .3, .4, .5, .62, .8))], *[(f, add(f"k{i}", "text", text="now" if i == 0 else f"{i}", x=320 + 200 * i, y=835, size=46, align="center", color="dim")) for i, f in enumerate((.03, .2, .3, .4, .5, .62, .8))])
V.line("Short way: fifty million times two to the six. Two to the six is sixty-four, so three point two billion.",
       r"$50\ \text{million}\times 2^6=50\ \text{million}\times 64=$ *3.2 billion*",
       (.1, add("s", "tex", tex=r"50\times 2^{6}=50\times 64=3200", x=760, y=420, size=76, align="center")), (.7, hl("v6", dur=2)), (.9, pip("nod")), gap=1)

# ---- trap, Rock's law, takeaway
V.line("The trap is to multiply by six. But you double six times in a row: times two, and again times two, and so on. That's times sixty-four.",
       r"Not $\times 6$, but $\times 2^6=\times 64$",
       (0, clear()), (.1, add("w", "tex", tex=r"50\times 6=300", x=860, y=430, size=120, align="center")), (.25, pip("worried")), (.28, cross("w")), (.5, add("g", "tex", tex=r"50\times 2\times2\times2\times2\times2\times2", x=860, y=640, size=104, align="center")), (.85, set_("g", tex=r"50\times 64=\color{green}{3200}")), (.92, add("m", "mark", kind="yes", x=1430, y=605, size=80)),
       head=("Watch out", "Six doublings is not times six", 4))
V.line("And there is a brake, Rock's law: the cost of a chip factory doubles every four years.",
       r"*Rock's law*: a chip factory costs *double every 4 years*",
       (0, clear()), (.3, add("f1", "icon", name="factory", x=480, y=490, size=230, color=2)), (.66, add("ar", "arrow", **{"from": [650, 490], "to": [980, 490]}, width=9)), (.72, add("at", "text", text="4 years", x=810, y=450, size=56, align="center")), (.45, add("d1", "text", text="cost", x=480, y=690, size=72, align="center")), (.78, add("f2", "icon", name="factory", x=1190, y=490, size=230, color=2)), (.82, add("d2", "text", text="cost × 2", x=1190, y=690, size=72, align="center", color=4)), head=("One more law", "The price of the factory"))
V.line("Tube, transistor, integrated circuit, V L S I. And for Moore: count the doublings, then multiply by two to that number.",
       r"Moore: *start $\times\,2^{\text{doublings}}$*",
       (0, clear()), *[(.02 + .08 * i, add(f"r{i}", "box", x=150 + 410 * i, y=310, w=380, h=160, value=t, size=50, color=c)) for i, (t, c) in enumerate((("tube", 2), ("transistor", 1), ("integrated circuit", 0), ("VLSI", 3)))], (.55, add("m", "tex", tex=r"\text{start}\times 2^{\,\text{doublings}}", x=900, y=660, size=110, align="center", color="cyan")), (.92, pip("cheer")),
       head=("Remember", "Four switches, one law", 3))

V.notes(understand="Every computer is built from switches. Each generation found a better way to make them: glass tubes, single transistors, many transistors on a chip, and then a whole processor on one chip.",
        remember=["1st vacuum tubes, 2nd transistors, 3rd integrated circuits, 4th VLSI and microprocessors. The slides differ a little on the years, so name the **technology** first.",
                  "Moore's law: transistors per chip double about every 18 months. New number = start × 2^(months ÷ 18).",
                  "Rock's law: the cost of a chip factory doubles every 4 years."],
        trap="Multiplying by the number of doublings. Six doublings are × 2⁶ = × 64, not × 6.",
        check=("A chip has 100 million transistors. How many after 6 years (Moore, 18 months)? And what does a 5 billion dollar chip factory cost after 8 years (Rock)?",
               "6 years = 72 months, 72 ÷ 18 = 4 doublings: 100 million × 2⁴ = **1.6 billion**. 8 years = 2 doublings of 4 years: 5 × 2² = **20 billion dollars**."))
V.save()
