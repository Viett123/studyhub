import struct
from dsl import *
V = Video("ics-D3b", topic="D3", title="IEEE 754: reading it back", part="Part 2 of 2", next="Next: character codes", poster=8)

def ieee(x): return format(struct.unpack(">I", struct.pack(">f", x))[0], "032b")
B = ieee(5.0); N = ieee(-0.75)
assert int(B, 2) == 0x40A00000 and (B[0], B[1:9], B[9:12]) == ("0", "10000001", "010") and int(N, 2) == 0xBF400000 and (N[0], N[1:9], N[9:12]) == ("1", "01111110", "100")
XS, XE, XF = 113, 183, 617
def field(id, x, s, c, y=350): return add(id, "tiles", cells=list(s), x=x, y=y, cell=46, gap=6, size=34, mark={i: c for i in range(len(s))})
def fields(b, f=(0, 0, 0), y=400): return [(f[0], field("s", XS, b[0], 2, y)), (f[1], field("e", XE, b[1:9], 3, y)), (f[2], field("f", XF, b[9:], 0, y))]
def names(f=(0, 0, 0)): return [(f[0], add("ns", "text", text="1", x=XS + 23, y=510, size=52, align="center", color=2)), (f[1], add("ne", "text", text="8 bits", x=XE + 205, y=510, size=52, align="center", color=3)), (f[2], add("nf", "text", text="23 bits", x=XF + 595, y=510, size=52, align="center", color=0))]
HX = "40A00000"; G = [B[4 * i:4 * i + 4] for i in range(8)]
def hexd(i, y=375): return add(f"x{i}", "text", text=HX[i], x=204 + 216 * i, y=y, size=110, align="center", color="cyan")
def group(i): return add(f"g{i}", "tiles", cells=list(G[i]), x=110 + 216 * i, y=400, cell=44, gap=4, size=34, bits=True)

# ---- hook
V.line("The exam gives you this: hex four zero A, then five zeros. It's one ordinary number. Which one?",
       r"*0x40A00000* is one ordinary number. Which one?",
       (0, add("q", "text", text="0x40A00000", x=960, y=590, size=190, align="center")), (.02, pip("wave")), (.5, hl("q", dur=1.8)), (.85, pip("think")),
       head=("The question", "What number is this?"))
T = [["writing", "reading back"], ["add 127", "take 127 away"], ["drop the first 1", "put the 1 back"]]
V.line("When it was stored, two things happened. One hundred twenty-seven was added to the exponent, and the first one was dropped.",
       r"Writing: *add 127* to the exponent, *drop the first 1*",
       (0, clear()), (.05, add("t", "table", rows=[T[0], [T[1][0], ""], [T[2][0], ""]], x=310, y=340, size=68, rowh=132, colw=[640, 660], n=1)), (.4, set_("t", n=2)), (.78, set_("t", n=3)), head=("The idea", "Undo what was done"))
V.line("Reading it back means undoing both: take the one hundred twenty-seven away, and put the one back.",
       r"Reading back: *take 127 away*, *put the 1 back*",
       (.45, set_("t", cell=[1, 1], val=T[1][1])), (.82, set_("t", cell=[2, 1], val=T[2][1])), (.9, pip("nod")), gap=.8)

# ---- step 1
V.line("Step one: hex to bits, four for each digit. Four is zero one zero zero. [A] is ten, so eight plus two: one zero one zero.",
       r"*4* = 0100, *0* = 0000, *A* = 10 = 1010",
       (0, clear()), *[(.05 + .02 * i, hexd(i)) for i in range(8)], (.33, group(0)), (.42, hl("x0", dur=1.2)), (.5, group(1)), (.62, group(2)), (.66, hl("x2", dur=2)), *[(.78 + .02 * i, group(i)) for i in range(3, 8)],
       head=("Step 1", "Hex to bits, then cut"))
V.line("Now forget the groups of four. Cut the row again: one bit, then eight, then twenty-three.",
       r"Cut: *1 | 8 | 23*",
       (.1, rm(*[f"x{i}" for i in range(8)])), (.42, rm(*[f"g{i}" for i in range(8)])), *fields(B, (.44, .44, .44)), *names((.52, .68, .84)), (.52, hl("s", dur=1)), (.68, hl("e", dur=1)), (.84, hl("f", dur=1)), gap=.8)

# ---- step 2
V.line("The first bit is the sign. It's zero, so our number is positive.",
       r"*Sign* 0: positive", (.05, hl("s", dur=2)), (.6, add("r1", "text", text="+", x=XS + 23, y=660, size=110, align="center", color=2)), head=("Step 2", "Read the three fields"))
V.line("The next eight are the exponent field: one hundred twenty-eight plus one is one hundred twenty-nine.",
       r"1000 0001 = $128+1=$ *129*", (.05, hl("e", dur=1.6)), (.5, hl("e", cells=[0, 7], dur=1.8)), (.6, add("r2", "tex", tex=r"128+1=129", x=440, y=650, size=80, align="center", color=3)))
V.line("But one hundred twenty-seven was added on the way in. Take it away, and the real exponent is two.",
       r"$129-127=$ *2*, the real exponent", (.45, add("r3", "tex", tex=r"129-127=\cssId{k}{2}", x=440, y=765, size=80, align="center", color=3)), (.85, hl("r3", part="k", dur=1.6)), (.88, pip("nod")))
V.line("Last field, the digits after the point: zero one, then only zeros. And in front goes the hidden one: one point zero one.",
       r"Digits $.01$, and the *hidden 1* in front: *1.01*",
       (.05, hl("f", dur=1.6)), (.3, hl("f", cells=[0, 1], dur=1.6)), (.35, add("r4", "tex", tex=r"\cssId{h}{\color{orange}{1}}\,.\,01", x=1212, y=710, size=150, align="center", hide=["h"])), (.72, set_("r4", show="h")), (.85, hl("r4", part="h", dur=1.5)), gap=.9)

# ---- step 3
X = 520; P = 190
def ptx(i): return X + (i + 1) * P - 20
V.line("Put it together: one point zero one, times two to the two. That means: move the point two places to the right.",
       r"$1.01\times 2^2$: the point moves *2 places right*",
       (0, clear()), (.18, add("d", "tiles", cells=["1", "0", "1"], x=X, y=370, cell=150, gap=40, size=92, bits=True)), (.2, add("pt", "shape", kind="ellipse", r=17, x=ptx(0), y=512, color="yellow", fill=1)), (.36, add("p", "tex", tex=r"\times 2^{2}", x=1180, y=490, size=130)),
       (.75, move("pt", x=ptx(1))), (.9, move("pt", x=ptx(2))), (.9, set_("p", tex=r"\times 2^{0}")), head=("Step 3", "Put it together"))
V.line("Now it reads one zero one. A four and a one: our number is five!",
       r"$101=4+1=$ *5*",
       (.05, hl("d", dur=1.5)), *[(.35, add(f"w{i}", "text", text=str(4 >> i), x=X + 75 + P * i, y=600, size=64, align="center", color=2 if i != 1 else "dim")) for i in range(3)], (.4, rm("p")), (.85, add("a", "text", text="= 5", x=1180, y=490, size=150, color=3)), (.9, pip("cheer")), gap=1.1)

# ---- trap
V.line("Forget the hidden one, and you get zero point zero one times four. That's one, not five.",
       r"Without the hidden 1: $0.01\times 2^2=1$. *Wrong!*",
       (0, clear()), (.2, add("bad", "tex", tex=r"{\color{red}{0}}.01\times 2^2=1", x=900, y=440, size=120, align="center")), (.3, pip("worried")), (.65, cross("bad")), (.75, add("good", "tex", tex=r"{\color{green}{1}}.01\times 2^2=5", x=900, y=660, size=120, align="center")), (.9, add("m", "mark", kind="yes", x=1430, y=620, size=84)), head=("Watch out", "Don't lose the hidden 1", 4), gap=.9)

# ---- negative example
V.line("A negative one: B F four, then zeros. The sign bit is one, so minus. The exponent field says one hundred twenty-six. Take away one hundred twenty-seven: minus one.",
       r"0xBF400000: sign *−*, exponent $126-127=$ *−1*",
       (0, clear()), (.12, add("x", "text", text="0xBF400000", x=960, y=310, size=80, align="center", color="cyan")), *fields(N, (.3, .3, .3), 350), (.38, hl("s", dur=1.5)), (.48, add("r1", "text", text="−", x=XS + 23, y=540, size=110, align="center", color=2)), (.58, hl("e", dur=1.8)), (.7, add("r3", "tex", tex=r"126-127=-1", x=470, y=540, size=76, align="center", color=3)), head=("One more", "A small negative number"))
V.line("Hidden one, point, one. The point goes one place left: a half plus a quarter. So it's minus zero point seven five.",
       r"$-1.1\times 2^{-1}=-0.11=$ *−0.75*",
       (.05, hl("f", cells=[0], dur=2)), (.08, add("r4", "tex", tex=r"{\color{orange}{1}}.1", x=1212, y=540, size=110, align="center", color=0)), (.42, add("r5", "tex", tex=r"-0.11_2=-\left(\tfrac12+\tfrac14\right)", x=720, y=720, size=96, align="center")), (.85, add("r6", "text", text="= −0.75", x=1180, y=720, size=96, color=3)), (.9, pip("nod")), gap=1)

V.line("To read any of them: cut one, eight, twenty-three. Take away one hundred twenty-seven. Put the hidden one back.",
       r"*Cut 1 | 8 | 23*, take away *127*, put the *hidden 1* back",
       (0, clear()), (.25, add("k1", "box", x=160, y=400, w=500, h=200, value="cut 1 | 8 | 23", size=64, color=2)), (.52, add("k2", "box", x=710, y=400, w=500, h=200, value="exponent − 127", size=60, color=3)), (.8, add("k3", "box", x=1260, y=400, w=500, h=200, value="1 in front", size=64, color=0)), (.55, add("a1", "arrow", **{"from": [666, 500], "to": [704, 500]}, width=6)), (.82, add("a2", "arrow", **{"from": [1216, 500], "to": [1254, 500]}, width=6)), (.92, pip("cheer")), head=("Remember", "Cut, subtract, add the 1", 3))

C = ieee(-42.0); assert int(C, 2) == 0xC2280000 and C[:13] == "1" + "10000100" + "0101"
V.notes(understand="Reading IEEE 754 is the writing recipe backwards: cut the 32 bits into three fields, undo the + 127, put the hidden 1 back in front, then move the point.",
        remember=["Hex to bits: 4 bits per digit. Then cut **1 | 8 | 23**.",
                  "Real exponent e = exponent field − 127.",
                  "Value = ± 1.(significand digits) × 2ᵉ. Positive e moves the point right, negative e left."],
        trap="Forgetting the hidden 1: 0x40A00000 would give 0.25 × 4 = 1 instead of 1.25 × 4 = 5.",
        check=("Which decimal number is 0xC2280000 in IEEE 754 single precision?",
               "1100 0010 0010 1000 0000 … → sign **1**, exponent 1000 0100 = 132, so e = 132 − 127 = **5**, digits 0101. 1.0101₂ × 2⁵ = 101010₂ = 32 + 8 + 2 = 42. The number is **−42**."))
V.save()
