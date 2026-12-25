from dsl import *
V = Video("ics-D1a", topic="D1", title="Decimal, binary, hex", part="Part 1 of 2", next="Next: fractions", poster=9)
N = 156; B = format(N, "08b"); assert B == "10011100" and format(N, "X") == "9C" and format(N, "o") == "234"
def row(id, b, x, y, c=100, bits=True, **k): return add(id, "tiles", cells=list(b), x=x, y=y, cell=c, size=c * .6, bits=bits, **k)

# ---- hook
V.line("One hundred fifty-six. A long row of bits. And nine C. Three spellings, but the same number. How do you get from one to the next?",
       r"*156*, *1001 1100*, *9C*: one number, three spellings",
       (0, add("d", "text", text="156", x=350, y=560, size=150, align="center", color=2)), (.02, pip("wave")), (.2, add("b", "text", text="1001 1100", x=950, y=560, size=150, align="center", color=0)), (.32, add("h", "text", text="9C", x=1570, y=560, size=150, align="center", color=3)),
       (.65, add("a1", "arrow", **{"from": [500, 640], "to": [780, 640]}, width=8)), (.7, add("a2", "arrow", **{"from": [1160, 640], "to": [1470, 640]}, width=8)), (.85, pip("think")),
       head=("The question", "One number, three spellings"))

# ---- place value
V.line("In decimal, each place is worth ten times the place on its right: one, ten, one hundred.",
       r"Decimal: each place is worth *10 times* more",
       (0, clear()), (.05, row("p", "156", 795, 290, 100, False)), *[(f, add(f"w{i}", "text", text=t, x=845 + 110 * i, y=440, size=48, align="center", color=2)) for f, i, t in ((.62, 2, "1"), (.75, 1, "10"), (.86, 0, "100"))],
       head=("Place value", "What is a digit worth?"))
V.line("In binary, each place is worth two times the place on its right. One, two, four, eight, and so on up to one hundred twenty-eight.",
       r"Binary: each place is worth *2 times* more",
       (.05, row("q", B, 520, 560)), *[(.45 + .065 * k, add(f"v{7-k}", "text", text=str(1 << k), x=570 + 110 * (7 - k), y=715, size=48, align="center", color="dim")) for k in range(8)])
V.line("To read it, add up the places that have a one: one hundred twenty-eight, sixteen, eight, and four. That's one hundred fifty-six.",
       r"$128+16+8+4=$ *156*",
       *[(f, set_(f"v{i}", text=str(128 >> i), color=2)) for f, i in ((.4, 0), (.56, 3), (.64, 4), (.72, 5))], *[(f, hl("q", cells=[i], dur=1.2)) for f, i in ((.4, 0), (.56, 3), (.64, 4), (.72, 5))], (.85, hl("p", dur=1.6)), (.9, pip("nod")), gap=.9)

# ---- why division works, first with ten
T10 = [["divide by 10", "remainder"], ["156 ÷ 10 = 15", "6"], ["15 ÷ 10 = 1", "5"], ["1 ÷ 10 = 0", "1"]]
V.line("Now the other way. First a little trick with ten. Divide one hundred fifty-six by ten: fifteen, remainder six.",
       r"$156\div 10=15$, remainder *6*",
       (0, clear()), (.3, row("p", "156", 1250, 420, 120, False)), (.35, add("t", "table", rows=T10, x=200, y=330, size=60, rowh=110, colw=[560, 340], n=1)), (.5, set_("t", n=2)), (.88, hl("t", row=1, col=1, dur=1.6)),
       head=("The other way", "Divide, keep the remainder"))
V.line("Look: the remainder is the last digit! Divide again, and out comes the five. Once more, the one.",
       r"Each remainder is *the last digit*",
       (.12, hl("p", cells=[2], dur=1.6)), (.2, set_("p", mark={2: 2})), (.42, set_("t", n=3)), (.6, set_("p", mark={1: 2})), (.78, set_("t", n=4)), (.88, set_("p", mark={0: 2})))
V.line("So dividing by the base cuts off the last digit. That's why the digits come out backwards: last one first.",
       r"Dividing by the base *cuts off the last digit*, so they come out *backwards*",
       (.5, add("up", "arrow", **{"from": [1160, 750], "to": [1160, 460]}, color=2, width=9)), (.6, hl("t", col=1, dur=2.2)), (.9, pip("nod")), gap=.9)

# ---- by two
rows, n = [["divide by 2", "remainder"]], N
while n: rows.append([f"{n} ÷ 2 = {n // 2}", str(n % 2)]); n //= 2
assert "".join(r[1] for r in rows[:0:-1]) == B
V.line("For binary digits, divide by two instead. One hundred fifty-six by two is seventy-eight, remainder zero. That's the last bit.",
       r"$156\div 2=78$, remainder *0*: the last bit",
       (0, clear()), (.05, add("t", "table", rows=rows, x=180, y=236, size=46, rowh=66, colw=[430, 260], n=1)), (.4, set_("t", n=2)), (.75, hl("t", row=1, col=1, dur=1.8)), (.8, row("q", " " * 8, 960, 440, 84)), (.88, set_("q", i=7, val="0")))
V.line("Keep halving: seventy-eight, thirty-nine, nineteen, nine, four, two, one. Stop when you reach zero.",
       r"Keep dividing until you reach *0*",
       *[(f, set_("t", n=k)) for f, k in zip((.16, .27, .4, .5, .58, .65, .76), range(3, 10))], (.92, hl("t", row=8, dur=1.4)))
V.line("Then read the remainders from the bottom to the top: one zero zero one, one one zero zero.",
       r"Read *from bottom to top*: 1001 1100",
       (.1, add("up", "arrow", **{"from": [905, 815], "to": [905, 320]}, color=2, width=9)), (.42, set_("q", i=7, val=" ")), *[(.46 + .065 * i, a) for i in range(8) for a in (hl("t", row=8 - i, col=1, dur=.7), set_("q", i=i, val=B[i]))], (.98, pip("nod")), gap=1)

# ---- hex
V.line("Now hex. It has sixteen digits: zero to nine, then A to F for ten to fifteen. And four bits make sixteen patterns too.",
       r"16 hex digits, and 4 bits make $2^4=16$ patterns",
       (0, clear()), (.3, add("t", "table", rows=[["0 – 9", "10", "11", "12", "13", "14", "15"], ["0 – 9", "A", "B", "C", "D", "E", "F"]], x=330, y=300, size=60, rowh=110, colw=[300, 160, 160, 160, 160, 160, 160])), (.45, hl("t", row=1, dur=2.2)),
       (.7, row("four", "????", 560, 610, 110, False)), (.88, add("eq", "text", text="=  1 hex digit", x=1070, y=685, size=72, color=3)), head=("Hex", "Four bits, one digit"))
def grp(id, b, x, y, **k): return row(id, b, x, y, **k)
V.line("So cut the bits into fours. Eight plus four is twelve, that's C. Eight plus one is nine. Together: nine C.",
       r"$1001\,|\,1100$ = *9C*",
       (0, clear()), (.08, row("q1", B[:4], 510, 330)), (.08, row("q2", B[4:], 940, 330)), (.25, move("q1", x=440)), (.25, move("q2", x=1050)),
       *[(.3, add(f"u{g}{i}", "text", text=str(8 >> i), x=x + 50 + 110 * i, y=485, size=46, align="center", color="dim")) for g, x in ((0, 440), (1, 1050)) for i in range(4)],
       (.36, hl("q2", cells=[0, 1], dur=1.6)), (.56, add("h2", "text", text="C", x=1265, y=690, size=170, align="center", color=3)), (.66, hl("q1", cells=[0, 3], dur=1.6)), (.78, add("h1", "text", text="9", x=655, y=690, size=170, align="center", color=3)), gap=.9)
V.line("Octal has eight digits, so it takes groups of three. The left group has only two bits: put a zero in front. Two, three, four.",
       r"Octal: groups of *3*, pad with 0 on the left: *234*",
       (0, clear()), (.2, row("o1", "10", 460, 350)), (.2, row("o2", "011", 790, 350)), (.2, row("o3", "100", 1230, 350)), (.38, hl("o1", dur=1.6)), (.62, row("o0", "0", 350, 350, mark={0: 2})),
       *[(f, add(f"d{i}", "text", text=t, x=x, y=640, size=150, align="center", color=3)) for f, i, t, x in ((.76, 1, "2", 510), (.84, 2, "3", 950), (.92, 3, "4", 1390))], gap=.9)

# ---- trap + takeaway
V.line("Always start cutting at the right. Start at the left, and you get four seven zero: a wrong number.",
       r"Cut *from the right*, never from the left",
       (0, clear()), *[(.05, row(i, b, x, 310, 90)) for i, b, x in (("a", "10", 460), ("b", "011", 690), ("c", "100", 1020))], (.15, add("ar", "arrow", **{"from": [1310, 440], "to": [480, 440]}, color=3, width=8)), (.3, add("m1", "mark", kind="yes", x=1430, y=355, size=80)),
       *[(.45, row(i, b, x, 580, 90)) for i, b, x in (("e", "100", 460), ("f", "111", 790), ("g", "00", 1120))], (.5, add("al", "arrow", **{"from": [480, 710], "to": [1310, 710]}, color=4, width=8)), (.75, add("m2", "mark", kind="no", x=1430, y=625, size=80)), (.6, pip("worried")),
       head=("Watch out", "Which end do you start?", 4), gap=.8)
V.line("So: to a new base, divide and read the remainders upwards. From binary to hex, cut fours from the right.",
       r"*Divide, read upwards*. Binary to hex: *fours from the right*",
       (0, clear()), (.12, add("k1", "box", x=240, y=310, w=1440, h=170, value="new base: divide, read remainders upwards", size=60, color=2)), (.6, add("k2", "box", x=240, y=540, w=1440, h=170, value="binary to hex: groups of 4 from the right", size=60, color=3)), (.92, pip("cheer")),
       head=("Remember", "Divide, or group", 3))

assert (format(201, "b"), format(201, "X"), format(201, "o")) == ("11001001", "C9", "311")
V.notes(understand="A digit is worth more the further left it stands: 10 times per place in decimal, 2 times in binary, 16 times in hex. Dividing by the base cuts off the last digit, and the remainder is that digit.",
        remember=["Decimal → base r: divide by r until 0, read the remainders **from bottom to top**.",
                  "Binary → decimal: add the place values (128, 64, 32, 16, 8, 4, 2, 1) that have a 1.",
                  "Binary → hex: groups of **4** bits. Binary → octal: groups of **3** bits. Start at the right, pad with zeros on the left."],
        trap="Reading the remainders from top to bottom, or cutting the groups from the left.",
        check=("Convert 201 to binary, hexadecimal and octal.",
               "201 ÷ 2 again and again gives the remainders 1, 0, 0, 1, 0, 0, 1, 1. Read upwards: **1100 1001**. Fours: 1100 | 1001 = **C9**. Threes: 011 | 001 | 001 = **311**. Check: 12 · 16 + 9 = 201."))
V.save()
