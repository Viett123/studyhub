from dsl import *
V = Video("ics-D1b", topic="D1", title="Fractions and other bases", part="Part 2 of 2", next="Next: signed integers", poster=10)
def row(id, b, x, y, c=100, bits=True, **k): return add(id, "tiles", cells=list(b), x=x, y=y, cell=c, size=c * .6, bits=bits, **k)

# ---- hook
V.line("How do you write zero point six eight seven five with only zeros and ones? Let's first look at what the places after the point mean.",
       r"0.6875 with only 0 and 1. *How?*",
       (0, add("q", "text", text="0.6875", x=960, y=440, size=170, align="center", color=2)), (.02, pip("wave")), (.35, row("t", "0.????", 620, 560, 110, False)), (.6, pip("think")), (.75, hl("t", cells=[2, 3, 4, 5], dur=1.8)),
       head=("The question", "Bits after the point"))

# ---- place value: reading 1011.101
W = ["8", "4", "2", "1", "", "1/2", "1/4", "1/8"]
V.line("In front of the point, one step to the right makes a place half as big: eight, four, two, one. Behind the point, it just goes on.",
       r"One place to the right is worth *half*: 8, 4, 2, 1, ...",
       (0, clear()), (.05, row("n", "1011.101", 440, 340, 120)), *[(f, add(f"w{i}", "text", text=W[i], x=500 + 130 * i, y=520, size=54, align="center", color="dim")) for f, i in ((.5, 0), (.56, 1), (.61, 2), (.66, 3))], (.85, hl("n", cells=[5, 6, 7], dur=1.8)),
       head=("Place value", "Every step halves the value"))
V.line("Half of one is a half. Then a quarter. Then an eighth.",
       r"After the point: *$\frac12,\ \frac14,\ \frac18$*, ...",
       *[(f, add(f"w{i}", "text", text=W[i], x=500 + 130 * i, y=520, size=54, align="center", color="dim")) for f, i in ((.2, 5), (.5, 6), (.8, 7))], (.88, pip("nod")))
V.line("Now add the places with a one. Eight, two and one make eleven. A half and an eighth make zero point six two five.",
       r"$1011.101=11+0.5+0.125=$ *11.625*",
       *[(f, set_(f"w{i}", text=W[i], color=2)) for f, i in ((.26, 0), (.32, 2), (.38, 3), (.55, 5), (.64, 7))], (.47, add("s1", "text", text="11", x=760, y=700, size=100, align="center", color=2)), (.85, add("s2", "text", text="+  0.625", x=1130, y=700, size=100, align="center", color=2)), gap=1)

# ---- method
V.line("Now the other way. Try it with ten: multiply zero point six eight seven five by ten, and the six jumps out in front.",
       r"$0.6875\times 10=$ *6*$.875$",
       (0, clear()), (.35, add("m", "tex", tex=r"0.\color{orange}{6}875\times 10", x=600, y=560, size=130, align="center")), (.75, add("m2", "tex", tex=r"=\color{orange}{6}.875", x=1280, y=560, size=130, align="center")), (.85, hl("m2", dur=1.5)),
       head=("The method", "Multiply, take the whole part"))
V.line("So multiplying by the base pushes out the first digit after the point. For bits, the base is two.",
       r"Multiplying by the base *pushes out the first digit*",
       (.2, hl("m", dur=1.6)), (.45, hl("m2", dur=1.6)), (.8, set_("m", tex=r"0.6875\times \color{cyan}{2}")), (.8, set_("m2", tex=r"=\,?")), (.85, pip("think")))
x, rows, bits = .6875, [["multiply by 2", "bit"]], ""
while x: y = 2 * x; b = int(y); rows.append([rf"${x:g}\times 2=\color{{orange}}{{{b}}}.{f'{y - b:g}'[2:] or 0}$", str(b)]); bits += str(b); x = y - b
assert bits == "1011" and len(rows) == 5
BX, BW = 1180, 600                                                    # the bar of length 1
def part(id, a, b, c): return add(id, "shape", kind="rect", w=(b - a) * BW, h=70, x=BX + (a + b) / 2 * BW, y=655, color=c, fill=.55, over=True)
V.line("Times two gives one point three seven five. The whole part is one, so the first bit is a one.",
       r"$0.6875\times 2=1.375$: first bit *1*",
       (0, clear()), (.02, add("t", "table", rows=rows, x=140, y=300, size=60, rowh=104, colw=[720, 200], n=1)), (.05, row("r", "0.    ", 1190, 400, 88)), (.1, set_("t", n=2)), (.65, hl("t", row=1, col=1, dur=1.6)), (.85, set_("r", i=2, val="1")))
V.line("Why a one? Because there's a half inside our number, and two halves make a whole.",
       r"Bit 1, because *a half fits* into 0.6875",
       (.05, add("bar", "shape", kind="rect", w=BW, h=70, x=BX + BW / 2, y=655, color="dim")), (.1, add("fill", "line", pts=[[BX, 710], [BX + .6875 * BW, 710]], color=2, width=8)), (.4, part("h1", 0, .5, 0)), (.55, add("ht", "text", text="1/2", x=BX + .25 * BW, y=672, size=48, align="center", over=True)), (.9, pip("nod")), gap=.8)
V.line("Now keep only the rest, zero point three seven five. Times two is zero point seven five. No whole part, so the bit is zero.",
       r"Keep the rest: $0.375\times 2=0.75$, bit *0*",
       (.12, hl("t", row=1, col=0, dur=1.6)), (.4, set_("t", n=3)), (.75, hl("t", row=2, col=1, dur=1.6)), (.9, set_("r", i=3, val="0")))
V.line("The rest again: that gives one point five, so a one. And a half times two is exactly one. Nothing is left, so we stop.",
       r"$0.75\to$ *1*, $0.5\to$ *1*, rest 0: stop",
       (.1, set_("t", n=4)), (.35, set_("r", i=4, val="1")), (.45, set_("t", n=5)), (.65, set_("r", i=5, val="1")), (.8, hl("t", row=4, dur=1.6)), gap=.8)
V.line("This time you read from top to bottom, because the first digit came out first. Check: a half, an eighth and a sixteenth fill it exactly.",
       r"Read *top to bottom*: *0.1011*",
       (.1, add("dn", "arrow", **{"from": [1118, 410], "to": [1118, 815]}, color=2, width=9)), (.2, hl("t", col=1, dur=2)), (.45, hl("r", dur=1.6)), (.62, hl("h1", dur=1)), (.7, part("h3", .5, .625, 1)), (.8, part("h4", .625, .6875, 3)), (.92, pip("nod")), gap=1)

# ---- base 5
n, r5 = 213, [["divide by 5", "remainder"]]
while n: r5.append([f"{n} ÷ 5 = {n // 5}", str(n % 5)]); n //= 5
assert "".join(r[1] for r in r5[:0:-1]) == "1323"
V.line("Other bases work the same way. Two hundred thirteen in base five? A whole number, so divide by five and keep the remainders.",
       r"213 in base 5: *divide by 5*, keep the remainders",
       (0, clear()), (.3, add("t", "table", rows=r5, x=220, y=300, size=60, rowh=104, colw=[560, 340], n=1)), *[(f, set_("t", n=k)) for f, k in ((.55, 2), (.68, 3), (.8, 4), (.92, 5))], head=("Other bases", "213 in base 5"))
V.line("That was dividing, so read upwards: one, three, two, three.",
       r"Read *bottom to top*: $213=1323_5$",
       (.2, add("up", "arrow", **{"from": [1165, 815], "to": [1165, 410]}, color=2, width=9)), *[(.52 + .13 * i, add(f"d{i}", "box", x=1250 + 130 * i, y=470, w=112, h=130, value="1323"[i], size=76, color=2)) for i in range(4)], *[(.5 + .13 * i, hl("t", row=4 - i, col=1, dur=.7)) for i in range(4)], gap=1)

# ---- trap + takeaway
V.line("The trap is the direction. Read our four bits upwards, and you get a different number.",
       r"$0.1101$ is $0.8125$, *not* $0.6875$",
       (0, clear()), (.1, row("ok", "0.1011", 480, 330, 110)), (.2, add("okt", "text", text="= 0.6875", x=1230, y=410, size=76, color=3)), (.5, row("no", "0.1101", 480, 560, 110)), (.75, add("not", "text", text="= 0.8125", x=1230, y=640, size=76, color=4)), (.85, cross("no")), (.55, pip("worried")), head=("Watch out", "Up or down?", 4), gap=.8)
V.line("Whole numbers: divide and read upwards. Fractions: multiply and read downwards.",
       r"Whole part: *divide, read up*. Fraction: *multiply, read down*",
       (0, clear()), (.05, add("k1", "box", x=230, y=320, w=700, h=330, value="whole number: divide by the base", size=64, color=0)), (.3, add("u", "arrow", **{"from": [580, 790], "to": [580, 675]}, color=0, width=12)), (.36, add("ut", "text", text="read up", x=620, y=752, size=60, color=0)),
       (.52, add("k2", "box", x=990, y=320, w=700, h=330, value="fraction: multiply by the base", size=64, color=2)), (.85, add("dd", "arrow", **{"from": [1340, 675], "to": [1340, 790]}, color=2, width=12)), (.88, add("dt", "text", text="read down", x=1310, y=752, size=60, align="right", color=2)), (.92, pip("cheer")), head=("Remember", "Two methods, two directions", 3))

assert format(26, "b") == "11010" and .25 + .0625 == .3125 and int("1101", 2) / 16 == .8125
V.notes(understand="After the point every place is worth half of the one before: 1/2, 1/4, 1/8, ... Multiplying by the base pushes the first digit after the point out in front, so the whole parts are the digits.",
        remember=["Fraction → base r: multiply by r, write down the whole part, go on with the rest. Read **top to bottom**.",
                  "Whole number → base r: divide by r, write down the remainder. Read **bottom to top**.",
                  "For a number like 26.3125, convert the two parts separately. Some fractions never end (0.1 in binary): stop after the number of digits you are asked for."],
        trap="Keeping the whole part when you multiply again. After 1.375, go on with 0.375 only.",
        check=("Convert 26.3125 to binary.",
               "26 ÷ 2 gives the remainders 0, 1, 0, 1, 1, read upwards: 11010. 0.3125 × 2 = **0**.625, 0.625 × 2 = **1**.25, 0.25 × 2 = **0**.5, 0.5 × 2 = **1**.0, read downwards: .0101. Result: **11010.0101**."))
V.save()
