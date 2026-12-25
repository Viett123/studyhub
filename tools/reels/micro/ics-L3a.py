from dsl import *
V = Video("ics-L3a", topic="L3", title="Half adder and full adder", part="Part 1 of 2", next="Next: decoder and multiplexer", poster=11)
def wire(id, pts, c="dim"): return add(id, "line", pts=pts, color=c, width=9)
def dot(id, x, y): return add(id, "shape", kind="circle", r=11, x=x, y=y, color="ink", fill=1, over=True)
def col(f, c, *ids): return [(f, set_(i, color=c)) for i in ids]
def many(f, *ev): return [(f, e) for e in ev]
XG = {"xor": .09, "or": .09, "and": 0}
def gate(id, kind, x, y, w, c): return add(id, "gate", kind=kind, x=x, y=y, w=w, color=c)
def pin(kind, x, y, w, i): return [x - w / 2 + XG[kind] * w, y + (.19 * w if i else -.19 * w)]

# ---- hook
V.line("A chip can add numbers. But all it has is gates: tiny parts, bits in, one bit out. So how do gates add?",
       r"A chip only has *gates*: bits in, one bit out. How can they add?",
       (.05, add("chip", "icon", name="cpu", x=520, y=540, size=380, color=0)), (.4, gate("g1", "and", 1150, 420, 260, 2)), (.5, gate("g2", "xor", 1150, 680, 260, 0)), (.05, pip("wave")), (.85, pip("think")),
       head=("The question", "How can gates add?"))
V.line("Start with the smallest sum: one bit plus one bit. Zero plus zero is zero. Zero plus one is one.",
       r"One bit plus one bit: $0+0=0$, $0+1=1$.",
       (0, clear()), (.45, add("t1", "tex", tex=r"0+0=0", x=700, y=390, size=110)), (.75, add("t2", "tex", tex=r"0+1=1", x=700, y=560, size=110)))
V.line("One plus one is two, and two in binary is one zero. So we write zero, and carry one.",
       r"$1+1=2=10_2$: write 0, *carry 1*.",
       (.05, add("t3", "tex", tex=r"1+1={\color{orange}{1}}0", x=700, y=730, size=110)), (.75, add("tc", "text", text="carry", x=1290, y=720, size=64, color=2)), (.75, hl("t3", dur=1.5)), gap=.8)

# ---- half adder
V.line("So we need two outputs: a sum and a carry. Look at the sum. It's one only when the bits are different. That's XOR.",
       r"*Sum*: 1 only when the bits are *different*. That's *XOR* ($\oplus$).",
       (0, clear()), (.05, add("t", "table", x=110, y=300, rowh=96, colw=[95, 95, 150, 170], size=52, vline=2, rows=[["$x$", "$y$", "Sum", "Carry"], ["0", "0", "0", "0"], ["0", "1", "1", "0"], ["1", "0", "1", "0"], ["1", "1", "0", "1"]])),
       (.38, hl("t", col=2, dur=2.5)), (.55, set_("t", mark=[[2, 2], [3, 2]], color=0)), (.85, gate("X", "xor", 1250, 390, 240, 0)),
       head=("Half adder", "Two outputs, two gates"))
V.line("The carry is one only when both bits are one. That's AND.",
       r"*Carry*: 1 only when *both* are 1. That's *AND*.",
       (.05, hl("t", col=3, dur=2)), (.35, set_("t", mark=[[4, 3]], color=2)), (.8, gate("A", "and", 1250, 690, 240, 2)))
V.line("So send both bits into the XOR for the sum, and into the AND for the carry. This is a half adder.",
       r"*Half adder*: $\text{Sum}=x\oplus y$, $\text{Carry}=xy$",
       (.05, add("ix", "tex", tex="x", x=690, y=362, size=76)), (.08, add("iy", "tex", tex="y", x=690, y=454, size=76)),
       (.15, wire("x1", [[760, 344], pin("xor", 1250, 390, 240, 0)])), (.2, wire("y1", [[760, 436], pin("xor", 1250, 390, 240, 1)])), (.35, wire("s", [[1370, 390], [1500, 390]])), (.4, add("os", "text", text="Sum", x=1520, y=410, size=60, color=0)),
       (.5, dot("dx", 900, 344)), (.5, wire("x2", [[900, 344], [900, 644], [1130, 644]])), (.55, dot("dy", 1000, 436)), (.55, wire("y2", [[1000, 436], [1000, 736], [1130, 736]])), (.68, wire("c", [[1370, 690], [1500, 690]])), (.7, add("oc", "text", text="Carry", x=1520, y=710, size=60, color=2)), (.95, pip("nod")), gap=.9)
V.line("Follow one plus one. The XOR sees two equal bits: zero. The AND sees two ones: one. Together: one zero.",
       r"$1+1$: Sum $=0$, Carry $=1$. Together $10_2=2$.",
       (.05, hl("t", row=4, dur=3)), *col(.12, "yellow", "x1", "x2", "y1", "y2"), (.12, set_("ix", tex="1")), (.12, set_("iy", tex="1")), (.35, hl("X", dur=1.3)), (.48, set_("os", text="Sum 0")), (.6, hl("A", dur=1.3)), *col(.75, "yellow", "c"), (.75, set_("oc", text="Carry 1")), gap=.9)

# ---- full adder
V.line("Why only half? In a longer sum, each column also gets a carry from the column before. That's three bits to add.",
       r"Longer numbers: each column also gets a *carry in*. *Three* bits.",
       (0, clear()), *many(.05, *[add(f"m{r}{c}", "text", text="1", x=[960, 1120][c], y=[520, 670][r], size=110, align="center") for r in (0, 1) for c in (0, 1)], add("pl", "text", text="+", x=790, y=670, size=110, align="center")), (.1, add("ln", "line", pts=[[680, 720], [1240, 720]], color="ink", width=7)),
       (.42, add("ca", "arrow", **{"from": [1120, 425], "to": [1000, 370]}, color=2, width=8)), (.5, add("cb", "text", text="1", x=945, y=400, size=84, align="center", color=2)), (.55, add("cc", "text", text="carry in", x=640, y=395, size=60, color=2)), (.8, hl("m00", dur=2)), (.8, hl("m10", dur=2)), (.8, hl("cb", dur=2)), (.3, pip("think")),
       head=("Full adder", "Three bits to add", 2))
O = "color"
V.line("So use two half adders. The first one adds x and y. The second one adds the carry in, called z.",
       r"Two half adders: first $x+y$, then *$+z$* (the carry in).",
       (0, clear()), *many(.12, add("b1", "shape", kind="rect", x=488, y=580, w=452, h=540, color=0, dash=True, fill=.06, over=True), add("l1", "text", text="half adder 1", x=560, y=595, size=44, align="center", color=0),
             gate("X1", "xor", 550, 400, 190, 0), gate("A1", "and", 550, 760, 190, 2)),
       *many(.3, add("ix", "tex", tex="x", x=110, y=382, size=64), add("iy", "tex", tex="y", x=110, y=454, size=64), wire("x1", [[215, 364], pin("xor", 550, 400, 190, 0)]), wire("x2", [[310, 364], [310, 724], [455, 724]]), wire("y1", [[215, 436], pin("xor", 550, 400, 190, 1)]), wire("y2", [[380, 436], [380, 796], [455, 796]]), dot("d1", 310, 364), dot("d2", 380, 436)),
       *many(.52, add("b2", "shape", kind="rect", x=980, y=496, w=460, h=400, color=1, dash=True, fill=.06, over=True), add("l2", "text", text="half adder 2", x=1070, y=502, size=44, align="center", color=1), gate("X2", "xor", 1060, 364, 190, 0), gate("A2", "and", 1060, 600, 190, 2),
             wire("s1", [[645, 400], pin("xor", 1060, 364, 190, 1)]), wire("s2", [[790, 400], [790, 564], [965, 564]]), dot("d3", 790, 400)),
       *many(.8, add("iz", "tex", tex="z", x=110, y=288, size=64), wire("z1", [[215, 270], [860, 270], [860, 328], pin("xor", 1060, 364, 190, 0)]), wire("z2", [[860, 328], [860, 636], [965, 636]]), dot("d4", 860, 328)),
       *many(.92, wire("S", [[1155, 364], [1590, 364]]), add("os", "text", text="Sum", x=1610, y=384, size=56, color=0)))
V.line("Either one can make a carry, but never both. So an OR joins the two carries. That's the full adder.",
       r"The *OR* joins the two carries. This is a *full adder*.",
       (.05, hl("A1", dur=1.5)), (.15, hl("A2", dur=1.5)), *many(.5, gate("O", "or", 1430, 700, 190, 3), wire("c2", [[1155, 600], [1240, 600], [1240, 664], pin("or", 1430, 700, 190, 0)]), wire("c1", [[645, 760], [1240, 760], [1240, 736], pin("or", 1430, 700, 190, 1)])),
       (.62, wire("C", [[1525, 700], [1590, 700]])), (.64, add("oc", "text", text="Carry", x=1610, y=720, size=56, color=2)), (.9, pip("nod")), gap=.8)
V.line("Now send in one plus one plus one. First half adder: sum zero, carry one.",
       r"$1+1+1$. First: $1+1$ gives sum 0, *carry 1*.",
       *many(.2, set_("ix", tex="1"), set_("iy", tex="1"), set_("iz", tex="1")), *col(.25, "yellow", "x1", "x2", "y1", "y2", "z1", "z2"), (.6, hl("X1", dur=1.2)), (.85, hl("A1", dur=1.2)), *col(.92, "yellow", "c1"),
       head=("Example", "1 + 1 + 1 through the circuit", 3))
V.line("Second half adder: zero plus one. That's sum one, carry zero.",
       r"Second: $0+1$ gives *sum 1*, carry 0.",
       (.1, hl("s1", dur=1.5)), (.6, hl("X2", dur=1.2)), *col(.68, "yellow", "S"), (.68, set_("os", text="Sum 1")), (.85, hl("A2", dur=1.2)))
V.line("The OR sees a one. So the carry is one and the sum is one: one one, that's three. Correct.",
       r"Carry 1, Sum 1: *$11_2=3$*. Correct.",
       (.05, hl("O", dur=1.5)), *col(.2, "yellow", "C"), (.22, set_("oc", text="Carry 1")), (.4, hl("oc", dur=1.5)), (.5, hl("os", dur=1.5)), (.9, pip("nod")), gap=.9)

# ---- expressions
V.line("In the exam, read the formulas off the gates. The sum goes through both XORs. The carry is an OR of the two ANDs.",
       r"Sum: two XORs. Carry: *OR* of the two *ANDs*.",
       (0, clear()), (.1, add("h", "text", text="half adder", x=130, y=370, size=60, color=0)), (.12, add("h1", "tex", tex=r"\text{Sum}=x\oplus y\qquad\text{Carry}=xy", x=560, y=370, size=80)),
       (.3, add("u", "text", text="full adder", x=130, y=560, size=60, color=2)), (.42, add("u1", "tex", tex=r"\text{Sum}=x\oplus y\oplus z", x=560, y=560, size=80)), (.72, add("u2", "tex", tex=r"\text{Carry}=xy+z\,(x\oplus y)", x=560, y=720, size=80)), (.85, hl("u2", dur=1.5)),
       head=("In the exam", "Write the expressions", 3))
V.line("The trap is to write the carry as x y z. But two ones are already enough for a carry.",
       r"Not $xyz$: *two* ones already make a carry.",
       (.2, add("w", "tex", tex=r"xyz", x=1530, y=720, size=90, color=4)), (.42, cross("w")), (.3, pip("worried")), gap=.8)

# ---- chain
FX = [1390, 1040, 690, 340]
V.line("For long numbers, chain full adders. Each carry out goes into the next carry in. That's a ripple-carry adder.",
       r"*Ripple-carry adder*: each carry goes into the next full adder.",
       (0, clear()), *[(.06 + .07 * i, add(f"f{i}", "box", x=x, y=430, w=210, h=190, value="full adder", size=52, color=2)) for i, x in enumerate(FX)], *[(.1 + .07 * i, add(f"i{i}", "text", text=["1 + 1", "1 + 0", "1 + 0", "1 + 0"][i], x=x + 105, y=360, size=72, align="center")) for i, x in enumerate(FX)],
       *[(.4 + .07 * i, add(f"k{i}", "arrow", **{"from": [x - 8, 525], "to": [x - 132, 525]}, color="dim", width=9)) for i, x in enumerate(FX)],
       head=("Long numbers", "A chain of full adders", 1))
V.line("It's simple, but slow. The last adder has to wait until the carry has come through all the others.",
       r"Simple but *slow*: the last one waits for *all* the carries.",
       *[e for i, x in enumerate(FX) for e in [(.1 + .2 * i, add(f"r{i}", "text", text="0", x=x + 105, y=730, size=84, align="center", color=3)), (.12 + .2 * i, hl(f"f{i}", dur=1)), (.16 + .2 * i, set_(f"k{i}", color="yellow"))]], (.85, add("co", "text", text="1", x=165, y=550, size=84, align="center", color="yellow")), (.4, pip("think", say="...")), gap=.9)
V.line("Remember: the sum is XOR, the carry is AND. And a full adder is two half adders plus an OR.",
       r"Sum = *XOR*, carry = *AND*. Full adder = *2 half adders + OR*.",
       (0, clear()), (.1, gate("X", "xor", 560, 400, 260, 0)), (.18, add("a", "text", text="Sum", x=790, y=420, size=72, color=0)), (.3, gate("A", "and", 1190, 400, 260, 2)), (.38, add("b", "text", text="Carry", x=1420, y=420, size=72, color=2)),
       (.6, add("e", "text", text="*full adder* = half adder + half adder + OR", x=960, y=690, size=72, align="center")), (.85, pip("cheer")), head=("Remember", "XOR for the sum, AND for the carry", 3))

V.notes(understand="Adding two bits needs a sum (1 when the bits differ, so XOR) and a carry (1 when both are 1, so AND). A full adder also adds the carry from the column before.",
        remember=["Half adder: **Sum = x ⊕ y, Carry = xy**.",
                  "Full adder: **Sum = x ⊕ y ⊕ z, Carry = xy + z(x ⊕ y)**, built from two half adders and an OR.",
                  "Ripple-carry adder: full adders in a chain. Slow, because each one waits for the carry of the one before."],
        trap="Writing the full adder's carry as xyz. Two ones already give a carry: 1 + 1 + 0 = 10₂.",
        check=("A full adder gets x = 1, y = 0 and carry-in z = 1. Go through both half adders and the OR. What are Sum and Carry?",
               "Half adder 1: 1 ⊕ 0 = 1, carry 0. Half adder 2: 1 ⊕ 1 = 0, carry 1. OR: 0 + 1 = 1. So **Sum = 0, Carry = 1**, which is 10₂ = 2 = 1 + 0 + 1."))
V.save()
