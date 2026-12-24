from dsl import *
V = Video("algebra-T1b", topic="T1", title="The check digit", part="Part 2 of 2", next="Next: the gcd", poster=11)
D = ["1", "2", "3", "4", "5", "6", "7", "8"]

# ---- hook
V.line("You type your student number, and you swap two digits by accident. How could a computer notice that?",
       r"Two digits *swapped*. How could a computer notice?",
       (0, add("id", "tiles", cells=D, x=330, y=430, cell=130)), (.1, pip("wave")), (.5, set_("id", mark={3: 4, 4: 4})), (.6, set_("id", cells=["1", "2", "3", "5", "4", "6", "7", "8"])), (.85, pip("think")),
       head=("The question", "How to catch a typing mistake?"))
V.line("With one extra digit at the end. It's called the check digit, and you find it with mod eleven.",
       r"One extra digit at the end: the *check digit*.",
       (0, set_("id", cells=D, mark={3: None, 4: None})), (.2, add("ck", "tiles", cells=["?"], x=1440, y=430, cell=130, mark={0: 2})), (.45, hl("ck", dur=2)), (.3, pip("point", look=[1500, 490])), gap=.9)

# ---- idea
V.line("Every place gets a weight. The first digit counts once, the second digit twice, the third three times, and so on.",
       r"Every place has a *weight*: 1, 2, 3, and so on.",
       (0, rm("ck")), *[(.18 + .09 * i, add(f"w{i}", "tex", tex=rf"\times {i + 1}", x=399 + 138 * i, y=640, size=56, align="center", color="cyan")) for i in range(8)],
       head=("The idea", "Every place has a weight"))
V.line("Multiply, and add everything up. The rule is: the total must be zero, mod eleven.",
       r"Total $1\cdot x_1+2\cdot x_2+3\cdot x_3+\dots\equiv 0 \pmod{11}$",
       (.2, add("r", "tex", tex=r"1\cdot x_1+2\cdot x_2+3\cdot x_3+\dots\ \equiv\ 0 \pmod{11}", x=870, y=800, size=68, align="center")), (.75, hl("r", dur=2)), (.6, pip("nod")), gap=.9)
V.line("Why weights? Swap the four and the five. A plain sum doesn't change. But with weights, it does.",
       r"Why weights? A swap changes the *weighted* sum.",
       (0, clear()), (.12, add("t", "table", rows=[["", "4, 5", "5, 4"], ["plain sum", "$4+5=9$", "$5+4=9$"], ["with weights", r"$4\cdot 4+5\cdot 5=41$", r"$4\cdot 5+5\cdot 4=40$"]], x=290, y=360, size=54, rowh=110, colw=[380, 470, 470], n=1)),
       (.4, set_("t", n=2)), (.75, set_("t", n=3)), (.88, hl("t", row=2)), head=("Why it works", "Why weights, and why eleven?"))
V.line("And why eleven? It's a prime, and bigger than every digit and every weight. So one wrong digit always breaks the rule.",
       r"11 is *prime* and bigger than every digit and weight.",
       (.1, add("why", "tex", tex=r"\text{weight}\cdot\text{mistake}\ \not\equiv\ 0\pmod{11}", x=900, y=800, size=72, align="center", color="cyan")), (.6, hl("why", dur=2.4)), (.7, pip("nod")), gap=.9)

# ---- exam
V.line("The twenty-twenty final asked exactly this, for your own student number. Let's take an invented one: one to eight.",
       r"2020 final, Q9: find the check digit of *your own number*.",
       (0, clear()), (.6, add("id", "tiles", cells=D + ["x"], x=120, y=270, cell=104, mark={8: 2}, under=["×" + str(i) for i in range(1, 10)])), (.7, pip("point", look=[600, 320])),
       head=("2020 final, question 9", "Step 1: the sum"))
V.line("Step one, the sum. One times one, two times two, three times three, up to eight times eight.",
       r"$1\cdot 1+2\cdot 2+3\cdot 3+\dots+8\cdot 8$",
       (.15, add("s", "steps", lines=[r"&1+4+9+16+25+36+49+64", r"&=204=18\cdot 11+6", r"&\equiv {\color{green}{6}}\pmod{11}"], n=1, x=300, y=580, size=80)), (.3, hl("id", cells=[0], dur=.8)), (.45, hl("id", cells=[1], dur=.8)), (.6, hl("id", cells=[2], dur=.8)), (.85, hl("id", cells=[7], dur=1)), (.2, pip("write")))
V.line("That makes two hundred and four. Eighteen elevens are one hundred ninety-eight, so six is left.",
       r"$204-18\cdot 11=204-198=$ *6*",
       (.12, set_("s", n=2)), (.8, set_("s", n=3)), (.88, hl("s", line=2, dur=2)), (.9, pip("nod")), gap=.9)
V.line("Step two. The check digit x stands in place nine, so it counts nine times. Six plus nine x must be zero, mod eleven.",
       r"Place 9 has weight 9: *$6+9x\equiv 0$*.",
       (0, rm("s")), (.2, hl("id", cells=[8], dur=2)), (.6, add("e", "steps", lines=[r"6+9x&\equiv 0\pmod{11}", r"9x&\equiv 5\pmod{11}"], n=1, x=200, y=580, size=80)),
       head=("2020 final, question 9", "Step 2: the last digit"))
V.line("Six plus five makes eleven. So nine x has to leave five.",
       r"$6+5=11$, so $9x$ must leave *5*.",
       (.45, set_("e", n=2)), (.7, hl("e", line=1, dur=2)))
V.line("Now just try the digits. Nine times one leaves nine. Nine times two is eighteen, that leaves seven. Nine times three is twenty-seven, that leaves five. Found it!",
       r"Try digits: $9\cdot 1\to 9$, $9\cdot 2\to 7$, *$9\cdot 3\to 5$*.",
       (.14, add("q", "steps", lines=[r"9\cdot 1&=9", r"9\cdot 2&=18\equiv 7", r"9\cdot 3&=27\equiv {\color{green}{5}}"], n=1, x=1160, y=540, size=76)), (.35, set_("q", n=2)), (.62, set_("q", n=3)), (.85, hl("q", line=2, dur=2)), (.88, set_("id", i=8, val="3", mark={8: 3})), (.9, pip("cheer")))
V.line("The check digit is three. Test it: two hundred four plus twenty-seven is two hundred thirty-one. That's twenty-one elevens, exactly.",
       r"Check: $204+9\cdot 3=231=21\cdot 11$",
       (.2, rm("q", "e")), (.3, add("c", "tex", tex=r"204+9\cdot 3=231=21\cdot 11", x=870, y=640, size=96, align="center")), (.8, hl("c", dur=2)), (.85, pip("nod", say="OK")), gap=.9)

# ---- trap + remember
V.line("The trap: x is multiplied by its own place, here nine. Don't just add it. And if x comes out as ten, write a capital X.",
       r"Trap: use the *weight of the last place*. And 10 is written *X*.",
       (0, clear()), (.15, add("b", "tex", tex=r"6+x\equiv 0", x=520, y=470, size=92, align="center")), (.4, cross("b")), (.3, add("g", "tex", tex=r"6+9x\equiv 0", x=1180, y=470, size=92, align="center", color=3)), (.75, add("X", "tex", tex=r"x=10\ \Rightarrow\ \text{write X}", x=850, y=680, size=84, align="center", color="cyan")), (.1, pip("worried")),
       head=("Watch out", "The last digit has a weight too", 4))
V.line("So: weights one, two, three. The sum mod eleven. Then the last digit that brings it to zero.",
       r"*Weights*, *sum mod 11*, then the digit that makes it *0*.",
       (0, clear()), (.1, add("m1", "text", text="1. weights 1, 2, 3, ...", x=300, y=420, size=66)), (.35, add("m2", "text", text="2. sum mod 11", x=300, y=545, size=66)), (.6, add("m3", "text", text="3. last digit: bring it to *0*", x=300, y=670, size=66)), (.85, pip("cheer")),
       head=("Remember", "Weights, sum, bring it to zero", 3))
V.notes(understand="A check digit is chosen so that the weighted sum 1·x₁ + 2·x₂ + 3·x₃ + … is 0 mod 11. One wrong digit, or two neighbours swapped, always breaks that.",
        remember=["Find S = Σ i·xᵢ mod 11 for the number you have (k digits).", "The new digit has weight k + 1: solve S + (k + 1)·x ≡ 0 (mod 11), if needed by trying x = 0, …, 10.", "x = 10 is written X. ISBN-10 uses the same rule with ten places."],
        trap="Adding the check digit without its weight. In place 9 it counts 9 times.",
        check=("Sheet Q25: the first nine digits of an ISBN-10 are 0-07-119881. Find the check digit.", "S = 1·0 + 2·0 + 3·7 + 4·1 + 5·1 + 6·9 + 7·8 + 8·8 + 9·1 = 213 ≡ 4 (mod 11). Now 4 + 10x ≡ 0, and 10 ≡ −1, so x = **4**. Check: 213 + 40 = 253 = 23·11."))
V.save()
