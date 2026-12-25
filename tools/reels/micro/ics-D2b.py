from dsl import *
V = Video("ics-D2b", topic="D2", title="Overflow", part="Part 2 of 2", next="Next: IEEE 754", poster=8)

X, C = 560, 100
def two(n): return format(n & 255, "08b")
def adder(a, b):                                     # result bits, carry INTO each column (0 = sign column), carry out, value read back
    A, B, c, res, into = two(a), two(b), 0, [""] * 8, [0] * 8
    for i in range(7, -1, -1): into[i] = c; s = int(A[i]) + int(B[i]) + c; res[i] = str(s % 2); c = s // 2
    v = int("".join(res), 2); return "".join(res), into, c, v - 256 if v > 127 else v
def bits(id, b, y, label=None, **k): return add(id, "tiles", cells=list(b), x=X, y=y, cell=C, size=60, bits=True, **({"label": label} if label else {}), **k)
def bar(id, y): return add(id, "line", pts=[[X - 10, y], [X + 880, y]], color="dim", width=5)
def cin(v, c=2): return add("cin", "box", x=X, y=290, w=C, h=84, value=str(v), size=54, color=c, label="in", ls=44)
def cout(v, c=2): return add("cout", "box", x=X - 110, y=290, w=C, h=84, value=str(v), size=54, color=c, label="out", ls=44)
R1, I1, O1, N1 = adder(90, 60); R2, I2, O2, N2 = adder(23, -9)
assert (R1, I1[0], O1, N1) == ("10010110", 1, 0, -106) and (R2, I2[0], O2, N2) == ("00001110", 1, 1, 14)
def column(i, into, f, res):                         # result bit i appears, then its carry over the next column on the left
    ev = [(f, set_("r", i=i, val=res[i]))]
    if 0 < i and into[i - 1] and i > 1: ev.append((f + .02, add(f"c{i-1}", "text", text="1", x=X + 110 * (i - 1) + 50, y=360, size=54, align="center", color=2)))
    return ev

# ---- hook
V.line("Ninety plus sixty. An eight-bit computer can answer: minus one hundred six. What went wrong?",
       r"$90+60=$ *−106*? What went wrong?",
       (0, add("q", "text", text="90 + 60  =", x=720, y=580, size=150, align="center")), (.02, pip("wave")), (.55, add("a", "text", text="−106", x=1330, y=580, size=150, align="center", color=4)), (.85, pip("think")),
       head=("The question", "A sum that turns negative"))

# ---- the road
S, L0, L1 = 5.1, 260, 1560
def px(v): return round(L0 + (v + 128) * S)
V.line("Eight bits in two's complement hold minus one hundred twenty-eight up to one hundred twenty-seven. Picture a road between them.",
       r"8 bits hold only *−128 to 127*",
       (0, clear()), (.05, add("rd", "line", pts=[[L0, 560], [L1, 560]], color=0, width=14)), (.3, add("lo", "text", text="−128", x=L0, y=650, size=60, align="center", color=0)), (.6, add("hi", "text", text="127", x=L1, y=650, size=60, align="center", color=0)), (.8, add("z", "text", text="0", x=px(0), y=650, size=60, align="center", color="dim")), (.85, hl("rd", dur=1.5)),
       head=("The idea", "The answer has to fit"))
V.line("Stand at ninety and walk sixty steps to the right. But at one hundred twenty-seven, the road ends.",
       r"Start at 90, go 60 steps. The road ends at *127*",
       (.05, add("me", "box", x=px(90) - 80, y=460, w=160, h=84, value="90", size=56, color=3)), (.4, move("me", x=px(127) - 80)), (.44, set_("me", value="…")), (.72, set_("me", value="127")), (.75, hl("hi", dur=2)))
V.line("The next step puts you at the other end, at minus one hundred twenty-eight. So you land on minus one hundred six.",
       r"One step too far: back to −128. You land on *−106*",
       (.12, add("jp", "arrow", **{"from": [L1, 440], "to": [L0, 440]}, via=[[L1, 330], [L0, 330]], color=2, width=8)), (.4, move("me", x=L0 - 80)), (.42, set_("me", value="−128")), (.72, move("me", x=px(-106) - 80)), (.8, set_("me", value="−106")), (.8, set_("me", color=4)), (.85, pip("worried")), gap=.8)
V.line("That's overflow. The true answer, one hundred fifty, doesn't fit into the bits we have.",
       r"*Overflow*: the true result, 150, does not fit",
       (.3, add("tr", "box", x=px(150) - 70, y=520, w=140, h=84, value="150", size=56, color=4, over=True)), (.55, hl("tr", dur=2)), gap=1)

# ---- the sum in bits
order = [7, 6, 5, 4, 3, 2, 1]
V.line("Now find it in the bits. Write ninety and sixty, and add from the right, with carries, as you do on paper.",
       r"Add from the right, *carry* to the left",
       (0, clear()), (.15, bits("p", two(90), 395, "90")), (.25, bits("q", two(60), 510, "60")), (.33, bar("b", 630)), (.34, bits("r", " " * 8, 652, "sum")),
       *[e for k, i in enumerate(order) for e in column(i, I1, .45 + .07 * k, R1)],
       head=("In the bits", "Watch the leftmost column"))
V.line("Now the sign column. A carry of one comes in. Zero, plus zero, plus one, is one.",
       r"Sign column: *carry in = 1*, so $0+0+1=1$",
       (.08, hl("p", cells=[0], dur=2.5)), (.08, hl("q", cells=[0], dur=2.5)), (.35, cin(1)), (.85, set_("r", i=0, val="1")), (.88, set_("r", mark={0: 4})))
V.line("That one makes the result negative. The leftmost bit counts minus one hundred twenty-eight, so we read minus one hundred six.",
       r"$-128+16+4+2=$ *−106*",
       (.05, hl("r", cells=[0], dur=2)), (.6, hl("r", cells=[3, 5, 6], dur=2)), (.85, add("v", "text", text="= −106", x=1465, y=724, size=64, color=4)), gap=.8)
V.line("And what goes out on the left? Zero plus zero plus one is only one, so nothing. A one went in, a zero came out.",
       r"*Carry in 1, carry out 0*: different",
       (.35, cout(0)), (.7, hl("cin", dur=1.5)), (.87, hl("cout", dur=1.5)), (.9, pip("nod")), gap=1)

# ---- the rule and why
T = [["sign bits", "in", "out", "result"], ["0 + 0", "1", "0", "plus and plus gives minus"], ["1 + 1", "0", "1", "minus and minus gives plus"], ["0 + 1", "0 or 1", "the same", "always fits"]]
V.line("That's the rule. In the sign column, carry in and carry out are different: overflow. Equal: the result is right.",
       r"*in ≠ out*: overflow. *in = out*: the result is right.".replace("≠", r"$\neq$"),
       (0, clear()), (.3, add("e1", "tex", tex=r"\text{in}\neq\text{out}", x=560, y=470, size=120, align="center", color=4)), (.55, add("e1t", "text", text="overflow", x=1240, y=465, size=90, align="center", color=4)),
       (.7, add("e2", "tex", tex=r"\text{in}=\text{out}", x=560, y=690, size=120, align="center", color=3)), (.85, add("e2t", "text", text="correct", x=1240, y=685, size=90, align="center", color=3)),
       head=("The rule", "Compare carry in and carry out"))
V.line("Why does it work? Two positives have sign bits zero. If a carry comes in, the sign flips to one: a wrong minus.",
       r"$+$ and $+$ can't give $-$: *overflow*",
       (0, clear()), (.02, add("t", "table", rows=T, x=190, y=290, size=52, rowh=114, colw=[290, 230, 270, 750], n=1)), (.25, set_("t", n=2)), (.55, hl("t", row=1, col=1, dur=1.6)), (.8, hl("t", row=1, col=3, dur=1.8)), (.82, set_("t", mark=[[1, 1], [1, 2]], color=4)))
V.line("Two negatives: one plus one always sends a carry out. If none came in, the sign becomes zero: a wrong plus.",
       r"$-$ and $-$ can't give $+$: *overflow*",
       (.05, set_("t", n=3)), (.4, hl("t", row=2, col=2, dur=1.6)), (.65, hl("t", row=2, col=1, dur=1.6)), (.88, set_("t", mark=[[2, 1], [2, 2]], color=4)))
V.line("A plus and a minus: the answer lies between them, so it always fits. What comes in also goes out.",
       r"$+$ and $-$: *never* overflow",
       (.05, set_("t", n=4)), (.4, hl("t", row=3, col=3, dur=1.6)), (.7, set_("t", mark=[[3, 1], [3, 2]], color=3)), (.85, pip("nod")), gap=1)

# ---- second example
V.line("Check that with twenty-three plus minus nine. Add from the right again.",
       r"$23+(-9)$: add as usual",
       (0, clear()), (.15, bits("p", two(23), 395, "23")), (.3, bits("q", two(-9), 510, "−9")), (.42, bar("b", 630)), (.43, bits("r", " " * 8, 652, "sum")),
       *[e for k, i in enumerate(order) for e in column(i, I2, .52 + .065 * k, R2)],
       head=("Example 2", "23 + (−9)"))
V.line("In the sign column a one comes in, and a one goes out. Equal, so no overflow. The result is fourteen.",
       r"*in 1, out 1*: equal, no overflow. Result *14*",
       (.15, cin(1, 3)), (.36, set_("r", i=0, val="0")), (.4, cout(1, 3)), (.55, pip("nod")), (.82, add("v", "text", text="= 14", x=1465, y=724, size=64, color=3)), gap=.9)

# ---- trap + takeaway
V.line("Here's the trap. The carry that goes out has no ninth place, so drop it. A carry out alone is not overflow!",
       r"A carry out alone is *not* overflow: just drop it",
       (.12, pip("worried")), (.2, hl("cout", dur=2)), (.45, move("cout", x=300, y=290)), (.6, cross("cout")), (.8, hl("r", dur=1.6)), head=("Watch out", "The lost ninth bit is fine", 4), gap=.9)
V.line("So for any sum, compare the two carries at the sign bit. Different means overflow.",
       r"Compare *carry in* and *carry out* of the sign bit",
       (0, clear()), (.1, add("e1", "tex", tex=r"\text{in}\neq\text{out}\ \Rightarrow\ \text{overflow}", x=960, y=430, size=120, align="center", color="cyan")), (.7, hl("e1", dur=1.8)), head=("Remember", "Different carries: overflow", 3))
V.line("The signs tell you too: same signs going in, the other sign coming out.",
       r"Quick check: *same signs in, other sign out* = overflow",
       (.35, add("s1", "text", text="(+) + (+)  =  (−)", x=530, y=660, size=76, align="center", color=4)), (.6, add("s2", "text", text="(−) + (−)  =  (+)", x=1260, y=660, size=76, align="center", color=4)), (.9, pip("cheer")))

a, b = -100, -40; rc, ic, oc, vc = adder(a, b); assert (two(a), two(b), rc, ic[0], oc, vc) == ("10011100", "11011000", "01110100", 0, 1, 116)
V.notes(understand="Overflow means the true result does not fit in the number of bits. In 8-bit two's complement everything outside −128 … 127 wraps around to the other end, so the sign comes out wrong.",
        remember=["Add normally and drop the carry that leaves the leftmost bit.",
                  "Overflow exactly when carry **into** the sign bit ≠ carry **out** of it.",
                  "Quick check: + and + giving −, or − and − giving +. A plus and a minus never overflow."],
        trap="Calling every carry out of the leftmost bit an overflow. 23 + (−9) has a carry out and is still correct, because a carry also went in.",
        check=("Compute (−100) + (−40) in 8-bit two's complement. Is there overflow? Give the carry in and the carry out.",
               "−100 = 1001 1100, −40 = 1101 1000. Sum: 1 0111 0100, drop the 9th bit: 0111 0100 = **116**. Carry in = 0, carry out = 1: different, so **overflow**. Two negatives gave a positive, and −140 is below −128."))
V.save()
