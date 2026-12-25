from dsl import *
V = Video("ics-D2a", topic="D2", title="Negative numbers in binary", part="Part 1 of 2", next="Next: adding and overflow", poster=12)

P37, SM, INV, TWO = "00100101", "10100101", "11011010", "11011011"      # +37, sign-magnitude, 1's, 2's complement
X, C = 560, 100                                                         # every bit row starts at x = 560, cells of 100 px
def bits(id, b, y, label=None, **k): return add(id, "tiles", cells=list(b), x=X, y=y, cell=C, size=60, bits=True, **({"label": label} if label else {}), **k)
def val(id, s, y, **k): return add(id, "text", text=s, x=1465, y=y + 72, size=64, **k)
def bar(id, y): return add(id, "line", pts=[[X - 10, y], [X + 880, y]], color="dim", width=5)

# ---- hook
V.line("A computer stores only zeros and ones, no minus sign. So how does it store minus thirty-seven?",
       r"Only 0 and 1, no minus sign. How do you store *−37*?",
       (0, add("q", "text", text="−", x=850, y=430, size=180, align="center", color=2)), (0, add("q3", "text", text="37", x=1010, y=430, size=180, align="center")), (.02, pip("wave")),
       (.2, add("t", "tiles", cells=["?"] * 8, x=525, y=560, cell=C, size=60)), (.45, cross("q")), (.8, pip("think")), (.75, hl("t", dur=1.5)),
       head=("The question", "Where does the minus go?"))
V.line("Plus thirty-seven is easy: thirty-two, plus four, plus one. Zeros fill the rest.",
       r"$37=32+4+1$, so in 8 bits: *0010 0101*",
       (0, clear()), (.05, bits("p", "00000000", 430, "+37")),
       *[(.07, add(f"u{i}", "text", text=str(128 >> i), x=X + 110 * i + 50, y=600, size=46, align="center", color="dim")) for i in range(8)],
       *[(f, set_("p", i=i, val="1")) for f, i in ((.32, 2), (.48, 5), (.62, 7))], *[(f, set_(f"u{i}", text=str(128 >> i), color=2)) for f, i in ((.32, 2), (.48, 5), (.62, 7))], (.8, hl("p", cells=[0, 1, 3, 4, 6], dur=1.6)), gap=.8)

# ---- first try: the sign bit
V.line("First idea: let the leftmost bit be the sign. Zero means plus, one means minus. That's signed magnitude.",
       r"*Signed magnitude*: leftmost bit = sign (0 is +, 1 is −)",
       (0, clear()), (.02, bits("p", P37, 300, "+37")), (.2, set_("p", mark={0: 2})), (.24, pip("write")), (.45, bits("s", P37, 480, "−37")), (.6, set_("s", i=0, val="1")), (.6, set_("s", mark={0: 2})),
       (.75, add("sz", "line", pts=[[X + 112, 610], [X + 868, 610]], color=0, width=6)), (.78, add("szt", "text", text="the size, 37, stays the same", x=1045, y=680, size=52, align="center", color=0)),
       head=("First try", "Spend one bit on the sign"))
V.line("Easy to read, but there are two problems. First: there's a plus zero and a minus zero.",
       r"Problem 1: *two zeros*, $+0$ and $-0$",
       (.3, clear()), (.5, bits("z1", "00000000", 330, "+0", mark={0: 2})), (.75, bits("z2", "10000000", 530, "−0", mark={0: 2})), (.8, pip("worried")), gap=.8)
V.line("Second: adding goes wrong. Thirty-seven plus minus thirty-seven must be zero. This gives minus seventy-four!",
       r"Problem 2: *adding goes wrong*. $37+(-37)$ gives $-74$",
       (0, clear()), (.15, bits("p", P37, 270, "+37")), (.3, bits("s", SM, 395, "−37", mark={0: 2})), (.45, bar("b", 520)), (.62, bits("r", "11001010", 545, "sum", mark={0: 2})),
       (.88, val("rv", "= −74", 545, color=4)), (.93, add("no", "mark", kind="no", x=1560, y=720, size=70)), gap=1)

# ---- intuition: the counter that rolls over
V.line("So start from what we want: a pattern that gives zero when you add thirty-seven to it.",
       r"What we want: $37+(-37)=$ *0*",
       (0, clear()), (.1, add("w", "text", text="37  +", x=640, y=590, size=150, align="center")), (.3, add("wb", "box", x=850, y=440, w=220, h=210, value="?", size=130, color=2)), (.5, add("w0", "text", text="=  0", x=1260, y=590, size=150, align="center")), (.62, hl("wb", dur=2.5)), (.5, pip("think")),
       head=("The idea", "What should −37 do?"))
def wheel(i, v="9"): return add(f"w{i}", "box", x=690 + 190 * i, y=430, w=170, h=210, value=v, size=130)
V.line("Think of a kilometre counter with three wheels, showing nine nine nine. One more, and it rolls over to zero.",
       r"A counter: 999, one more kilometre, and it *rolls over* to 000",
       (0, clear()), (.05, add("g", "icon", name="gauge", x=420, y=535, size=220, color="cyan")), (.2, wheel(0)), (.23, wheel(1)), (.26, wheel(2)), (.6, add("one", "text", text="+1", x=1310, y=565, size=100, color=3)),
       (.78, set_("w2", value="0")), (.82, set_("w1", value="0")), (.86, set_("w0", value="0")), (.9, pip("wow")), gap=.8)
V.line("So nine nine nine is one step before zero. It acts like minus one.",
       r"999 is one step before 0, so it acts like *−1*",
       (0, rm("one")), (.08, set_("w0", value="9")), (.11, set_("w1", value="9")), (.14, set_("w2", value="9")), (.7, add("m1", "text", text="= −1", x=1310, y=575, size=120, color=2)), gap=.9)
V.line("Eight bits do the same. All ones, plus one, rolls over to all zeros. The extra carry falls off the left.",
       r"$1111\,1111+1=$ *0000 0000*: the 9th bit falls off",
       (0, clear()), (.1, bits("f", "11111111", 300, "all ones")), (.32, bits("o", "00000001", 425, "+1")), (.4, bar("b", 550)), (.48, bits("r", "00000000", 575)),
       (.52, add("c", "box", x=X - 110, y=575, w=C, h=C, value="1", size=60, color=4)), (.75, pip("nod")), (.8, move("c", x=X - 230, y=720)), (.95, cross("c")), gap=1)

# ---- mechanism: flip, add one
V.line("Now flip every bit of thirty-seven: zero becomes one, one becomes zero. That's the one's complement.",
       r"Flip every bit: the *one's complement*",
       (0, clear()), (.05, bits("p", P37, 270, "+37")), (.2, bits("i", P37, 395, "flipped")), (.4, set_("i", cells=list(INV))),
       head=("Why it works", "Flip, then add 1"))
V.line("Add the two rows. Each column has a zero and a one, so the sum is all ones.",
       r"One 1 in every column, so the sum is *all ones*",
       (.05, bar("b", 520)), (.3, hl("p", cells=[2, 5, 7], dur=2.2)), (.42, hl("i", cells=[0, 1, 3, 4, 6], dur=1.8)), (.72, bits("r", "11111111", 545, "sum")), gap=.8)
V.line("And all ones is one step before zero. So add one more, and it rolls over.",
       r"All ones $+\,1$ rolls over to *zero*",
       (.05, hl("r", dur=1.8)), (.55, bits("r2", "11111111", 700, "then +1")), (.75, set_("r2", cells=list("00000000"))), (.92, add("ok", "mark", kind="yes", x=1510, y=750, size=70)), (.9, pip("nod")), gap=1)
V.line("So thirty-seven, plus its flip, plus one, is zero. Then flip plus one is minus thirty-seven!",
       r"$37+(\text{flip}+1)=0$, so *flip + 1 = −37*",
       (0, clear()), (.08, add("e", "tex", tex=r"37+\cssId{m}{\color{orange}{\text{flip}+1}}=0", x=960, y=440, size=120, align="center")), (.6, hl("e", part="m", dur=2.5)),
       (.68, add("e2", "tex", tex=r"\color{orange}{\text{flip}+1}=-37", x=960, y=680, size=120, align="center")), (.9, pip("cheer")), gap=1)

# ---- the exam question
T = [["form", "−37 in 8 bits", "zero is"], ["signed magnitude", "1010 0101", "+0 and −0"], ["one's complement", "1101 1010", "+0 and −0"], ["two's complement", "1101 1011", "only one"]]
V.line("In the exam, start with plus thirty-seven in all eight bits.",
       r"First write *+37 in all 8 bits*: 0010 0101",
       (0, clear()), (.05, add("p", "text", text="+37  =  0010 0101", x=960, y=330, size=84, align="center", color=0)), (.5, hl("p", dur=2)),
       (.2, add("t", "table", rows=T, x=250, y=410, size=56, rowh=104, colw=[540, 480, 360], n=1)), head=("Exam question", "Write −37 in 8 bits"))
V.line("Signed magnitude: change only the sign bit to one.",
       r"*Signed magnitude*: only the first bit changes", (.1, set_("t", n=2)), (.5, hl("t", row=1, col=1, dur=1.8)))
V.line("One's complement: flip all eight bits, and stop there.",
       r"*One's complement*: flip all 8 bits", (.1, set_("t", n=3)), (.5, hl("t", row=2, col=1, dur=1.8)))
V.line("Two's complement: take that, and add one.",
       r"*Two's complement*: flip, then $+1$", (.1, set_("t", n=4)), (.5, hl("t", row=3, col=1, dur=1.8)), (.8, set_("t", mark=[[3, 1]], color=3)), gap=.8)
V.line("Computers use the last one. Flip zero, add one, and you roll back to zero: only one zero. And plain adding works.",
       r"Why two's complement? *One zero*, and *plain adding works*",
       (.05, hl("t", row=3, dur=2)), (.6, hl("t", row=3, col=2, dur=2)), (.62, set_("t", mark=[[3, 2]], color=3)), (.8, pip("nod")), gap=1)

# ---- range
V.line("Eight bits make two hundred fifty-six patterns. Half start with a one: the negative numbers.",
       r"$2^8=256$ patterns. Half of them, *128*, are negative",
       (0, clear()), (.22, add("o", "tiles", cells=["0"] + ["·"] * 7, x=1000, y=400, cell=84, size=56, mark={0: 0})), (.1, add("n", "tiles", cells=["1"] + ["·"] * 7, x=140, y=400, cell=84, size=56, mark={0: 2})),
       (.62, hl("n", dur=2.4)), (.8, add("nt", "text", text="−128  to  −1", x=511, y=590, size=80, align="center", color=2)), head=("The range", "How far can 8 bits count?"))
V.line("The other half starts with a zero. Zero itself takes one place, so the top is one hundred twenty-seven.",
       r"Zero takes a place, so the top is *127*, not 128",
       (.05, hl("o", dur=2.2)), (.45, add("ot", "text", text="0  to  127", x=1371, y=590, size=80, align="center", color=0)), (.8, hl("ot", dur=1.8)))
V.line("With n bits, half the patterns is two to the n minus one. That gives the range.",
       r"$n$ bits: from *$-2^{n-1}$* to *$2^{n-1}-1$*",
       (.25, add("nr", "tex", tex=r"-2^{\,n-1}\ \ \text{to}\ \ 2^{\,n-1}-1", x=941, y=780, size=104, align="center", color="cyan")), (.6, hl("nr", dur=2)), gap=1)

# ---- trap + takeaway
V.line("One trap: don't flip plus thirty-seven. A positive number stays as it is.",
       r"Positive numbers are *never flipped*",
       (0, clear()), (.12, add("a", "text", text="+37  =  1101 1011", x=960, y=430, size=100, align="center")), (.42, cross("a")), (.1, pip("worried")), (.7, add("a2", "text", text="+37  =  0010 0101", x=960, y=650, size=100, align="center", color=3)), (.85, add("ok", "mark", kind="yes", x=1500, y=615, size=80)),
       head=("Watch out", "Only the minus needs a flip", 4), gap=.8)
V.line("To make a number negative, flip every bit and add one.",
       r"Negative: *flip every bit, add 1*",
       (0, clear()), (.05, bits("p", P37, 320, "+37")), (.45, bits("i", P37, 560, "−37")), (.5, set_("i", cells=list(INV))), (.85, set_("i", cells=list(TWO))), (.85, set_("i", mark={7: 3})), (.9, pip("cheer")),
       head=("Remember", "Flip, then add 1", 3))

V.notes(understand="−37 is the pattern that gives zero when you add it to +37. A number plus its flipped bits is all ones, and one more rolls over to all zeros. So flip + 1 is the negative number.",
        remember=["Signed magnitude: set the sign bit to 1. One's complement: flip all bits. Two's complement: flip all bits, then + 1.",
                  "Two's complement is used because it has **one zero** and plain addition works. The other two forms have +0 and −0.",
                  "Range of n bits in two's complement: −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1. For 8 bits: −128 to 127."],
        trap="Flipping before the number has all 8 bits. 37 = 100101 has only 6 bits: write 0010 0101 first, then flip. And positive numbers are not flipped at all.",
        check=("Write −44 in 8-bit signed magnitude, one's complement and two's complement.",
               "+44 = 32 + 8 + 4 = 0010 1100. Signed magnitude: **1010 1100**. One's complement: **1101 0011**. Two's complement: 1101 0011 + 1 = **1101 0100**. Check: the leftmost bit counts −128, so −128 + 64 + 16 + 4 = −44."))
V.save()
