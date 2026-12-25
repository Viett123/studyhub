from dsl import *
V = Video("ics-L2", topic="L2", title="Gates, and why NAND can do it all", next="Next: adders", poster=13)
def wire(id, pts, c="dim"): return add(id, "line", pts=pts, color=c, width=10)
def dot(id, x, y): return add(id, "shape", kind="circle", r=12, x=x, y=y, color="ink", fill=1, over=True)
def many(f, *ev): return [(f, e) for e in ev]
def col(f, c, *ids): return [(f, set_(i, color=c)) for i in ids]
def nand(id, x, y, w, c=2): return add(id, "gate", kind="nand", x=x, y=y, w=w, color=c)
def lab(id, t, x, y, **k): return add(id, "tex", tex=t, x=x, y=y + 26, size=88, **k)

# ---- hook
V.line("Imagine you may use only one kind of gate for your whole computer. Which one would you take? NAND really works.",
       r"Only *one kind* of gate for a whole computer. Which one?",
       *[(.05 + .05 * i, add(f"g{i}", "gate", kind=k, x=x, y=y, w=250, color=c)) for i, (k, x, y, c) in enumerate([("and", 420, 400, 0), ("or", 930, 400, 1), ("xor", 1440, 400, 3), ("not", 420, 690, 4), ("nand", 930, 690, 2)])],
       (.05, pip("wave")), (.6, pip("think")), *many(.82, *[set_(f"g{i}", fade=.2) for i in range(4)]), (.84, hl("g4", dur=2)), head=("The question", "One gate for everything?"))
V.line("First, what's a gate? A tiny electronic part. Bits go in, and one bit comes out.",
       r"*Gate*: a tiny electronic part. Bits in, *one bit* out.",
       (0, clear()), (.25, add("g", "gate", kind="and", x=960, y=540, w=420, color=0)), (.5, set_("g", vals=["1", "1"])), (.85, set_("g", out="1")))
COLS = [("and", 750, 0), ("or", 990, 1), ("xor", 1230, 3)]
T = [["$x$", "$y$", "AND", "OR", "XOR"], ["0", "0", "", "", ""], ["0", "1", "", "", ""], ["1", "0", "", "", ""], ["1", "1", "", "", ""]]
def fill(f, c, bits, color): return [(f + .03 * r, set_("t", cell=[r + 1, c], val=b)) for r, b in enumerate(bits)] + [(f + .15, set_("t", mark=[[r + 1, c] for r, b in enumerate(bits) if b == "1"], color=color))]
V.line("AND gives one only if both inputs are one. OR gives one if at least one input is one.",
       r"*AND*: both are 1. *OR*: at least one is 1.",
       (0, clear()), (.02, add("t", "table", x=390, y=400, rowh=92, colw=[120, 120, 240, 240, 240], size=52, vline=2, rows=T)), (.05, add("g0", "gate", kind="and", x=750, y=315, w=160, color=0, text="")), *fill(.2, 2, "0001", 0), (.45, hl("t", row=4, dur=1)),
       (.52, add("g1", "gate", kind="or", x=990, y=315, w=160, color=1, text="")), *fill(.65, 3, "0111", 1), head=("The gates", "What each gate does"))
V.line("XOR gives one only if the inputs are different. And NOT has just one input, and flips it.",
       r"*XOR*: the inputs are *different*. *NOT*: flips its one input.",
       (.02, add("g2", "gate", kind="xor", x=1230, y=315, w=160, color=3, text="")), *fill(.2, 4, "0110", 3), (.4, hl("t", row=4, dur=1)), (.58, add("g3", "gate", kind="not", x=1580, y=500, w=170, color=4, vals=["1"], out="0")), (.9, set_("g3", vals=["0"], out="1")), gap=.8)

# ---- NAND
V.line("Now NAND. It's an AND with a NOT behind it. The little circle at the tip means NOT.",
       r"*NAND* = AND, then NOT. The *small circle* means NOT.",
       (0, clear()), (.12, add("a", "gate", kind="and", x=420, y=540, w=260, color=0)), (.35, add("n", "gate", kind="not", x=790, y=540, w=170, color=4)), (.36, wire("w", [[552, 540], [703, 540]])), (.52, add("e", "tex", tex="=", x=1010, y=570, size=110, align="center")), (.55, nand("na", 1370, 540, 330)), (.75, add("ring", "shape", kind="circle", r=34, x=1524, y=540, color="cyan", fill=0, over=True)), (.76, hl("ring", dur=2)),
       head=("NAND", "The opposite of AND", 2))
V.line("So it does the opposite of AND. It gives zero only when both inputs are one. In all other rows it gives one.",
       r"NAND is *0 only for 1, 1*. Otherwise 1.",
       (0, clear()), (.02, add("t", "table", x=230, y=290, rowh=106, colw=[130, 130, 220, 240], size=58, vline=2, rows=[["$x$", "$y$", "AND", "NAND"], ["0", "0", "0", ""], ["0", "1", "0", ""], ["1", "0", "0", ""], ["1", "1", "1", ""]])),
       (.05, nand("na", 1360, 520, 320)), (.42, set_("t", cell=[4, 3], val="0")), (.45, hl("t", row=4, dur=1.8)), (.45, set_("na", vals=["1", "1"], out="0")), *[(.75 + .06 * i, set_("t", cell=[i + 1, 3], val="1")) for i in range(3)], (.8, set_("na", vals=["0", "1"], out="1")), (.92, set_("t", mark=[[1, 3], [2, 3], [3, 3]], color=2)), gap=.9)

# ---- NOT
V.line("Let's build a NOT first. We have one bit, but a NAND wants two. So feed the same bit into both inputs.",
       r"*NOT* from NAND: the *same bit* into both inputs.",
       (0, clear()), (.35, nand("na", 960, 530, 360)), (.38, lab("ix", "x", 320, 530)), (.65, wire("x0", [[420, 530], [620, 530]])), (.68, dot("d", 620, 530)), *many(.72, wire("x1", [[620, 530], [620, 462], [780, 462]]), wire("x2", [[620, 530], [620, 598], [780, 598]])), (.8, wire("o", [[1144, 530], [1420, 530]])), (.82, lab("ov", r"\overline{x}", 1450, 530, color="cyan")),
       head=("Build NOT", "One NAND", 3))
V.line("If x is one, both inputs are one, so zero comes out. If x is zero, one comes out. That's a NOT.",
       r"$x=1$ gives 0. $x=0$ gives 1. That's *NOT*.",
       (.08, set_("ix", tex="1")), *col(.1, "yellow", "x0", "x1", "x2"), (.38, set_("ov", tex="0")), (.55, set_("ix", tex="0")), *col(.57, "dim", "x0", "x1", "x2"), *col(.72, "yellow", "o"), (.74, set_("ov", tex="1")), (.9, pip("nod")), gap=.9)

# ---- AND
V.line("Next, AND. A NAND gives the opposite of AND. So flip it back: put our NOT behind it.",
       r"*AND* from NAND: a NAND, then our *NOT* behind it.",
       (0, clear()), *many(.15, nand("n1", 620, 530, 260), lab("ix", "x", 150, 481), lab("iy", "y", 150, 579), wire("x", [[230, 481], [490, 481]]), wire("y", [[230, 579], [490, 579]])), (.55, wire("m0", [[753, 530], [880, 530]])),
       *many(.7, dot("d", 880, 530), wire("m1", [[880, 530], [880, 481], [1010, 481]]), wire("m2", [[880, 530], [880, 579], [1010, 579]]), nand("n2", 1140, 530, 260, 3)), (.82, add("nl", "text", text="NOT", x=1125, y=700, size=60, align="center", color=3)), (.88, wire("o", [[1273, 530], [1500, 530]])), (.9, lab("ov", "xy", 1530, 530, color="cyan")),
       head=("Build AND", "Two NANDs", 0))
V.line("Try one and one. The first NAND gives zero, the second flips it to one. Correct: AND, from two NANDs.",
       r"$1,1$: first NAND 0, then flipped to *1*.",
       *many(.12, set_("ix", tex="1"), set_("iy", tex="1")), *col(.14, "yellow", "x", "y"), (.32, hl("n1", dur=1.2)), (.42, add("mb", "text", text="0", x=820, y=500, size=64, align="center")), (.52, hl("n2", dur=1.2)), *col(.62, "yellow", "o"), (.64, set_("ov", tex="1")), (.85, pip("nod")), gap=.9)

# ---- OR
V.line("OR is the tricky one. Here DeMorgan helps: a NAND gives one when x is zero, or y is zero. So NOT x or NOT y.",
       r"DeMorgan: $\overline{xy}=\overline{x}+\overline{y}$. There's an *OR* inside a NAND.",
       (0, clear()), (.01, add("goal", "gate", kind="or", x=960, y=530, w=360, color=1)), (.27, rm("goal")), (.3, nand("na", 520, 530, 320)), (.35, lab("ix", "x", 200, 469)), (.35, lab("iy", "y", 200, 591)), (.5, add("e", "tex", tex=r"\overline{x\,y}\;=\;\overline{x}+\overline{y}", x=1270, y=565, size=120, align="center")), (.85, hl("e", dur=1.5)), (.1, pip("think")),
       head=("Build OR", "Three NANDs", 1))
V.line("But we want x or y, without the NOTs. So flip both bits before they go in.",
       r"We want $x+y$, so *flip both inputs* first.",
       (0, clear()), *many(.05, nand("n3", 1180, 540, 260), wire("o", [[1313, 540], [1500, 540]]), lab("ov", "x+y", 1530, 540, color="cyan")),
       *many(.5, nand("n1", 620, 370, 220, 3), lab("ix", "x", 140, 370), wire("x0", [[230, 370], [390, 370]]), dot("d1", 390, 370), wire("x1", [[390, 370], [390, 328], [510, 328]]), wire("x2", [[390, 370], [390, 412], [510, 412]]), wire("a", [[733, 370], [900, 370], [900, 491], [1050, 491]])),
       *many(.65, nand("n2", 620, 710, 220, 3), lab("iy", "y", 140, 710), wire("y0", [[230, 710], [390, 710]]), dot("d2", 390, 710), wire("y1", [[390, 710], [390, 668], [510, 668]]), wire("y2", [[390, 710], [390, 752], [510, 752]]), wire("b", [[733, 710], [900, 710], [900, 589], [1050, 589]])))
V.line("Try x one, y zero. The first two give zero and one. The last NAND sees a zero, so it gives one. That's OR.",
       r"$x=1,\ y=0$: flipped to 0 and 1, and the last NAND gives *1*.",
       *many(.1, set_("ix", tex="1")), *many(.18, set_("iy", tex="0")), *col(.12, "yellow", "x0", "x1", "x2"), (.3, hl("n1", dur=1)), (.34, add("ma", "text", text="0", x=830, y=340, size=64, align="center")), (.38, hl("n2", dur=1)), *col(.44, "yellow", "b"), (.44, add("mb", "text", text="1", x=830, y=790, size=64, align="center", color="yellow")), (.62, hl("n3", dur=1.2)), *col(.8, "yellow", "o"), (.82, set_("ov", tex="1")), (.92, pip("nod")), gap=.9)

# ---- why it is enough
def three(f): return [e for i, (n, k, c) in enumerate([("NOT", "1 NAND", 3), ("AND", "2 NANDs", 0), ("OR", "3 NANDs", 1)]) for e in many(f + .06 * i, add(f"b{i}", "box", x=150, y=280 + 190 * i, w=300, h=150, value=n, size=76, color=c), add(f"k{i}", "text", text=k, x=490, y=375 + 190 * i, size=62))]
V.line("Why is that enough? Every Boolean function can be written with NOT, AND and OR. And we've just built all three.",
       r"Every function = *NOT, AND, OR*. All three come from NAND.",
       (0, clear()), *three(.3), *[(.6 + .04 * i, wire(f"w{i}", [[800, 355 + 190 * i], [960, 355 + 190 * i], [960, 545], [1090, 545]], "cyan")) for i in range(3)], (.7, add("all", "box", x=1100, y=440, w=460, h=210, value="any Boolean function", size=70, color="cyan")), (.05, pip("think")),
       head=("Universal", "Why these three are enough", 2))
V.line("That's what universal means. NOR can do it too, and both are cheap to make.",
       r"*Universal*: one kind of gate builds any function. True for *NAND* and *NOR*.",
       (.1, hl("all", dur=2)), (.4, add("no", "gate", kind="nor", x=1480, y=320, w=190, color=1)), (.42, nand("na", 1180, 320, 190)))
V.line("Watch out: one NAND alone isn't an AND. You need the second one, to flip it back.",
       r"One NAND alone is *not* an AND. It takes *two*.",
       (0, clear()), (.05, add("s", "gate", kind="nand", x=430, y=480, w=250, color=4, vals=["1", "1"], out="0")), (.35, add("st", "text", text="not an AND", x=430, y=690, size=64, align="center", color=4)), (.2, pip("worried")),
       *many(.55, add("p1", "gate", kind="nand", x=1010, y=480, w=220, color=2, vals=["1", "1"]), wire("p0", [[1123, 480], [1210, 480]]), dot("pd", 1210, 480), wire("pa", [[1210, 480], [1210, 438], [1290, 438]]), wire("pb", [[1210, 480], [1210, 522], [1290, 522]]), add("p2", "gate", kind="nand", x=1400, y=480, w=220, color=3, out="1")), (.85, add("pt", "text", text="AND", x=1205, y=690, size=64, align="center", color=3)), head=("Watch out", "AND takes two", 4))
V.line("In the exam, write: NAND is universal, because NOT, AND and OR can all be built from it. Then draw the three.",
       r"NAND is universal *because NOT, AND and OR can be built from it*.",
       (0, clear()), (.12, nand("na", 420, 530, 330)), (.4, add("ar", "arrow", **{"from": [640, 530], "to": [840, 530]}, color="cyan", width=10)), *[(.45 + .08 * i, add(f"g{i}", "gate", kind=k, x=1130, y=335 + 195 * i, w=210, color=c)) for i, (k, c) in enumerate([("not", 3), ("and", 0), ("or", 1)])], *[(.85 + .03 * i, add(f"t{i}", "text", text=t, x=1330, y=355 + 195 * i, size=64)) for i, t in enumerate(["1 NAND", "2 NANDs", "3 NANDs"])], (.88, pip("cheer")),
       head=("In the exam", "Say why, then draw", 3))

V.notes(understand="Every Boolean function can be written with NOT, AND and OR. All three can be built from NAND gates alone, so NAND alone is enough for any circuit.",
        remember=["NAND is the opposite of AND: it is **0 only when both inputs are 1**. XOR is 1 when the inputs **differ**.",
                  "NOT x = NAND(x, x). x AND y = NAND, then NOT (**2 NANDs**). x OR y = NOT x and NOT y into a NAND (**3 NANDs**).",
                  "**Universal**: any Boolean function can be built from this one kind of gate. True for NAND and for NOR."],
        trap="Taking one NAND for an AND. A single NAND gives the opposite, so you need a second one as a NOT behind it.",
        check=("Do the same with NOR (1 only when both inputs are 0): build NOT x, x OR y and x AND y from NOR gates only.",
               "NOT x = **NOR(x, x)**. x OR y = a NOR, then a NOT: **NOR(NOR(x, y), NOR(x, y))**. x AND y: flip both inputs first: **NOR(NOR(x, x), NOR(y, y))**. Check 1 AND 1: NOR(0, 0) = 1."))
V.save()
