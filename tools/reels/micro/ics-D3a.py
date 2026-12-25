import struct
from dsl import *
V = Video("ics-D3a", topic="D3", title="IEEE 754: writing a number", part="Part 1 of 2", next="Next: reading it back", poster=12)

def ieee(x): return format(struct.unpack(">I", struct.pack(">f", x))[0], "032b")
B = ieee(12.25); assert B == "0" + "10000010" + "10001" + "0" * 18 and int(B, 2) == 0x41440000
XS, XE, XF, Y = 113, 183, 617, 640                                   # the 32 boxes: sign | exponent | significand
def field(id, x, n, c, cells=None, y=Y): return add(id, "tiles", cells=list(cells or " " * n), x=x, y=y, cell=46, gap=6, size=34, **({"mark": {i: c for i in range(n)}} if c is not None else {}))
def fields(f=0, c=True): return [(f, field("s", XS, 1, 2 if c else None)), (f, field("e", XE, 8, 3 if c else None)), (f, field("f", XF, 23, 0 if c else None))]
def names(f): return [(f[0], add("ns", "text", text="sign", x=XS - 8, y=745, size=44, color=2)), (f[1], add("ne", "text", text="exponent: 8", x=XE + 205, y=745, size=44, align="center", color=3)), (f[2], add("nf", "text", text="significand: 23", x=XF + 595, y=745, size=44, align="center", color=0))]
def gapx(i): return 430 + (i + 1) * 140 - 15                          # the place of the point after digit i

# ---- hook
V.line("Thirty-two boxes, each for a zero or a one. None of them is for the point. So how do you store twelve point two five?",
       r"32 bits, and no box for the *point*. How do you store 12.25?",
       (0, add("q", "tex", tex=r"12\color{orange}{.}25", x=960, y=460, size=190, align="center")), (.02, pip("wave")), *fields(.08, False), (.45, hl("q", dur=1.6)), (.85, pip("think")),
       head=("The question", "Where does the point go?"))

# ---- idea
V.line("Here's a trick for long numbers. Five million is five times ten to the six: the digits, and how far the point moved.",
       r"$5\,000\,000=5.0\times 10^6$: the *digits*, and *how far the point moved*",
       (0, rm("q")), (.22, add("a", "tex", tex=r"5\,000\,000", x=480, y=440, size=120, align="center")), (.42, add("b", "tex", tex=r"=\ \cssId{s}{\color{orange}{+}}\cssId{d}{\color{blue}{5.0}}\times 10^{\cssId{e}{\color{green}{6}}}", x=1230, y=440, size=120, align="center")), (.68, hl("b", part="d", dur=1.5)), (.85, hl("b", part="e", dur=1.5)),
       head=("The idea", "Digits, and where the point goes"))
V.line("IEEE seven fifty-four does the same in binary. One box for the sign, eight for the exponent, and twenty-three for the digits, the significand.",
       r"*IEEE 754*, single precision: $1+8+23=32$ bits",
       (0, rm("s", "e", "f")), *[(f, a) for f, (_, a) in zip((.3, .48, .72), fields())], *names((.3, .48, .72)), (.32, hl("b", part="s", dur=1.2)), (.5, hl("b", part="e", dur=1.2)), (.74, hl("b", part="d", dur=1.2)), gap=.8)

# ---- step 1
V.line("Step one: write twelve point two five in binary. Twelve is eight plus four. The quarter is the second place after the point.",
       r"$12.25=8+4+\frac14=$ *1100.01*",
       (0, rm("a", "b")), (.12, add("h", "tiles", cells=["1"], x=430, y=290, cell=110, size=66, bits=True)), (.12, add("d", "tiles", cells=list("10001"), x=570, y=290, cell=110, gap=30, size=66, bits=True)), (.2, add("pt", "shape", kind="ellipse", r=13, x=gapx(3), y=395, color="yellow", fill=1)),
       *[(.3, add(f"w{i}", "text", text=t, x=485 + 140 * i, y=465, size=46, align="center", color="dim")) for i, t in enumerate(["8", "4", "2", "1", "1/2", "1/4"])],
       (.45, set_("w0", text="8", color=2)), (.53, set_("w1", text="4", color=2)), (.68, set_("w5", text="1/4", color=2)), head=("Step 1", "Binary, then slide the point"))
V.line("Now slide the point left until just one digit is in front. That's three places, so we write: times two to the three.",
       r"$1100.01=$ *$1.10001\times 2^3$*: 3 places to the left",
       (0, rm(*[f"w{i}" for i in range(6)])), (.2, add("p", "tex", tex=r"\times 2^{0}", x=1290, y=375, size=96)),
       *[e for k, f in ((1, .28), (2, .42), (3, .56)) for e in ((f, move("pt", x=gapx(3 - k))), (f + .03, set_("p", tex=rf"\times 2^{{{k}}}")))], (.88, hl("p", dur=1.6)), gap=.9)

# ---- step 2
V.line("Step two: fill the boxes. Twelve point two five is positive, so the sign bit is zero.",
       r"*Sign*: 0 for plus, 1 for minus",
       (.1, hl("s", dur=1.6)), (.88, set_("s", i=0, val="0")), head=("Step 2", "Fill the three fields"))
V.line("The exponent is three. But tiny numbers need negative exponents, and a box can't hold a minus sign.",
       r"The *exponent* can also be negative. Where does the minus go?",
       (.05, hl("p", dur=1.8)), (.4, add("t", "tex", tex=r"0.5=1.0\times 2^{\color{orange}{-1}}", x=960, y=560, size=88, align="center")), (.75, pip("think")))
V.line("So before storing, we always add one hundred twenty-seven. That's the bias. Minus one becomes one hundred twenty-six: no minus left.",
       r"Add the *bias* 127, and nothing is negative: $-1+127=126$",
       (.25, set_("t", tex=r"-1+\color{green}{127}=126")), (.7, hl("t", dur=1.8)), (.88, pip("nod")))
V.line("Our three becomes one hundred thirty. That's one hundred twenty-eight plus two, so these eight bits.",
       r"$3+127=130=128+2=$ *1000 0010*",
       (.05, set_("t", tex=r"3+\color{green}{127}=130")), (.55, set_("e", cells=list("10000010"))), (.6, hl("e", dur=1.6)), gap=.8)
V.line("Now the digits. Look at the front: after sliding, the first digit is always a one. It isn't zero, and binary has nothing else.",
       r"After sliding, the first digit is *always 1*",
       (0, rm("t")), (.3, hl("h", dur=3)), (.6, set_("h", mark={0: 2})), (.85, pip("think")))
V.line("So we don't store it. This is the hidden one. Everybody knows it's there, and it saves a box.",
       r"The *hidden 1* is not stored: one bit of precision for free",
       (.1, set_("h", fade=.35)), (.3, add("ht", "text", text="hidden 1", x=485, y=475, size=52, align="center", color=2)), (.85, pip("nod")))
V.line("Store only what comes after the point: one, zero, zero, zero, one. Then fill up with zeros.",
       r"*Significand*: only the digits *after the point*, then zeros",
       (.1, hl("d", dur=2)), (.4, add("ar", "arrow", **{"from": [905, 420], "to": [745, 625]}, color=0, width=7)), (.45, set_("f", cells=list("10001") + [" "] * 18)), (.8, set_("f", cells=list(B[9:]))), gap=.9)

# ---- step 3
G = [B[4 * i:4 * i + 4] for i in range(8)]; HX = [format(int(g, 2), "X") for g in G]
def colour(k): return 2 if k == 0 else 3 if k < 9 else 0
V.line("Last step: hex. Cut the bits into groups of four. Every group is one hex digit. That gives four one four four, and four zeros.",
       r"Groups of 4: *0x41440000*",
       (0, clear()), *[(.02, add(f"g{i}", "tiles", cells=list(G[i]), x=110 + 216 * i, y=400, cell=44, gap=4, size=34, mark={j: colour(4 * i + j) for j in range(4)})) for i in range(8)],
       *[((.5 + .07 * i) if i < 4 else .84 + .02 * i, add(f"x{i}", "text", text=HX[i], x=204 + 216 * i, y=600, size=120, align="center", color="cyan")) for i in range(8)],
       head=("Step 3", "Write it as hex"), gap=1.1)

# ---- trap + takeaway
V.line("The usual mistake is to store the first one too. The hidden one stays out: start right after the point.",
       r"Don't store the *hidden 1*",
       (0, clear()), (.02, add("n", "tex", tex=r"{\color{orange}{1}}.10001\times 2^3", x=960, y=370, size=110, align="center")), (.1, add("wr", "tiles", cells=list("110001") + ["…"], x=500, y=460, cell=100, size=60, mark={0: 2})), (.3, pip("worried")), (.42, cross("wr")), (.65, add("ok", "tiles", cells=list("10001") + ["0", "…"], x=500, y=640, cell=100, size=60, bits=True)), (.9, add("m", "mark", kind="yes", x=1340, y=690, size=76)),
       head=("Watch out", "The first 1 stays hidden", 4), gap=.8)
V.line("So: binary, slide the point, then write the sign, the exponent plus one hundred twenty-seven, and the digits after the point.",
       r"*sign*, *exponent + 127*, *digits after the point*",
       (0, clear()), (.08, add("n", "tex", tex=r"\pm\,1.{\color{blue}{xxx}}\times 2^{\color{green}{e}}", x=960, y=400, size=130, align="center")), (.42, add("b1", "box", x=200, y=530, w=220, h=150, value="sign", size=64, color=2)), (.55, add("b2", "box", x=450, y=530, w=420, h=150, value=r"$e+127$", size=72, color=3)), (.8, add("b3", "box", x=900, y=530, w=820, h=150, value="digits after the point", size=64, color=0)), (.92, pip("cheer")),
       head=("Remember", "Three fields, one hidden 1", 3))

C = ieee(-20.5); assert C == "1" + "10000011" + "01001" + "0" * 18 and int(C, 2) == 0xC1A40000
V.notes(understand="IEEE 754 is scientific notation in binary. Write the number as 1.xxx × 2ᵉ and store three things: the sign, how far the point moved (e + 127), and the digits after the point.",
        remember=["Single precision: 1 sign bit, 8 exponent bits (bias 127), 23 significand bits. Double: 1, 11 (bias 1023), 52.",
                  "The bias makes every stored exponent non-negative: store e + 127.",
                  "The leading 1 is always there, so it is **not stored** (hidden or implied 1)."],
        trap="Storing the leading 1 in the significand, or forgetting to add 127 to the exponent.",
        check=("Encode −20.5 in IEEE 754 single precision. Give the three fields and the hex.",
               "20.5 = 10100.1₂ = 1.01001 × 2⁴. Sign **1**. Exponent 4 + 127 = 131 = **1000 0011**. Significand **01001** and then 18 zeros. Bits: 1100 0001 1010 0100 0000 … = **0xC1A40000**."))
V.save()
