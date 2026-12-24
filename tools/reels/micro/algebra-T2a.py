from dsl import *
V = Video("algebra-T2a", topic="T2", title="Euclid's algorithm", part="Part 1 of 2", next="Next: Bézout backwards", poster=11)

S, X0, Y0 = 2.8, 190, 290          # the floor: 252 x 198, 2.8 px per cm
def tile(id, x, y, w, h, **k):     # x, y, w, h in cm, from the top left corner of the floor
    p = lambda a, b: [X0 + S * a, Y0 + S * b]
    return add(id, "poly", pts=[p(x, y), p(x + w, y), p(x + w, y + h), p(x, y + h)], over=True, **k)

# ---- hook
V.line("A floor is two hundred fifty-two centimetres long and one hundred ninety-eight wide.",
       r"A floor: *252 cm* by *198 cm*.",
       (0, tile("fl", 0, 0, 252, 198, color="ink", fill=.02)), (.2, add("w", "text", text="252", x=X0 + S * 126, y=Y0 - 22, size=50, align="center")),
       (.65, add("h", "text", text="198", x=125, y=Y0 + S * 99 + 16, size=50, align="center")), (.1, pip("wave")), head=("The question", "The biggest square tile"))
V.line("What is the biggest square tile that covers it exactly, with no cutting?",
       r"The *biggest square tile* that fits, with no cutting?",
       (.3, tile("tq", 0, 0, 40, 40, color="yellow", label="?")), (.5, pip("think")))
V.line("Its side has to divide both numbers. The largest number that does is the greatest common divisor, the gcd.",
       r"The *gcd*: the largest number that divides both.",
       (.3, hl("w", dur=1.5)), (.35, hl("h", dur=1.5)), (.75, add("g", "tex", tex=r"\gcd(252,198)=\,?", x=1370, y=540, size=96, align="center")), gap=.9)

# ---- idea
V.line("These numbers are too big to guess. So cut off the biggest square you can. A strip is left, fifty-four wide.",
       r"Cut off the biggest square. A strip of *54* is left.",
       (0, rm("tq", "g")), (.42, tile("a", 0, 0, 198, 198, color=0, label="198")), (.8, tile("st", 198, 0, 54, 198, color="yellow", label="54")),
       (.75, add("m", "tex", tex=r"252-198=54", x=1370, y=400, size=92, align="center")), head=("The idea", "Cut off squares"))
V.line("Now think. A tile that fits the floor also fits along the square. So it has to fit the strip too. In numbers: if d divides both, it divides the difference.",
       r"Fits the floor and the square? Then it *fits the strip*.",
       (.1, hl("fl", dur=1.5)), (.25, hl("a", dur=1.5)), (.45, hl("st", dur=2)), (.1, pip("point", look=[600, 500])),
       (.65, add("m1", "tex", tex=r"d\mid 252,\ d\mid 198", x=1370, y=560, size=80, align="center")), (.88, add("m2", "tex", tex=r"\Rightarrow\ d\mid 54", x=1370, y=670, size=80, align="center", color="cyan")))
V.line("It works the other way too: a tile that fits the square and the strip fits the whole floor.",
       r"Fits the square and the strip? Then it *fits the floor*.",
       (.4, hl("a", dur=1.5)), (.55, hl("st", dur=1.5)), (.8, hl("fl", dur=1.5)), (.6, rm("m1", "m2")), (.65, pip("nod")))
V.line("So the small problem has the same answer. We may swap the big number for the remainder.",
       r"Same answer: swap the big number for the *remainder*.",
       (.1, add("k", "steps", lines=[r"&\gcd(252,198)", r"&=\gcd(198,54)"], n=1, x=1090, y=560, size=88)), (.4, set_("k", n=2)), (.55, hl("k", line=1, dur=3)), gap=.9)

# ---- method
V.line("Write it as divisions. Two hundred fifty-two is one times one hundred ninety-eight, plus fifty-four.",
       r"$252=1\cdot 198+54$",
       (0, rm("m", "k")), (.2, add("s", "steps", lines=[r"252&=1\cdot 198+54", r"198&=3\cdot 54+36", r"54&=1\cdot 36+18", r"36&=2\cdot 18+0"], n=1, x=1080, y=345, size=82, lh=.42)),
       (.5, hl("a", dur=1.5)), (.85, hl("st", dur=1.5)), (.1, pip("write")), head=("The method", "Divide, shift left, repeat"))
V.line("Shift left: the one ninety-eight moves to the front. Three squares of fifty-four fit, and thirty-six is left.",
       r"Shift left: $198=3\cdot 54+36$",
       (.35, rm("st")), (.35, set_("s", n=2)), (.45, tile("b1", 198, 0, 54, 54, color=1, label="54")), (.5, tile("b2", 198, 54, 54, 54, color=1, label="54")), (.55, tile("b3", 198, 108, 54, 54, color=1, label="54")),
       (.82, tile("r3", 198, 162, 54, 36, color="yellow", label="36")))
V.line("Same again. Fifty-four is one times thirty-six, plus eighteen.",
       r"Again: $54=1\cdot 36+18$",
       (.2, set_("s", n=3)), (.4, rm("r3")), (.45, tile("c1", 198, 162, 36, 36, color=2, label="36")), (.8, tile("r4", 234, 162, 18, 36, color="yellow", label="18", size=32)))
V.line("And thirty-six is two times eighteen, with nothing left. So we stop.",
       r"$36=2\cdot 18+0$: nothing left, *stop*.",
       (.2, set_("s", n=4)), (.35, rm("r4")), (.4, tile("d1", 234, 162, 18, 18, color=3)), (.45, tile("d2", 234, 180, 18, 18, color=3)), (.8, pip("nod")))
V.line("The last remainder that isn't zero is the gcd. Eighteen. And that tile really fits the whole floor.",
       r"*Last non-zero remainder* = gcd = *18*.",
       (.1, hl("s", line=2, dur=3)), (.4, add("g", "tex", tex=r"\gcd=18", x=1330, y=855, size=84, align="center", color=3)),
       (.55, rm("a", "b1", "b2", "b3", "c1", "d1", "d2")), (.55, tile("full", 0, 0, 252, 198, color=3)),
       *[(.58 + .012 * i, add(f"v{i}", "line", pts=[[X0 + S * 18 * i, Y0], [X0 + S * 18 * i, Y0 + S * 198]], color=3, width=3, over=True)) for i in range(1, 14)],
       *[(.62 + .012 * i, add(f"z{i}", "line", pts=[[X0, Y0 + S * 18 * i], [X0 + S * 252, Y0 + S * 18 * i]], color=3, width=3, over=True)) for i in range(1, 11)],
       (.9, pip("wow")), gap=1)

# ---- lcm
V.line("Now the lcm, the least common multiple: the smallest number that both divide. Split off the eighteen first.",
       r"The *lcm*: the smallest number that both divide.",
       (0, clear()), (.75, add("l", "steps", lines=[r"252&=18\cdot 14", r"198&=18\cdot 11", r"\text{lcm}&=18\cdot 14\cdot 11=2772"], n=2, x=520, y=330, size=92, lh=.42)), head=("Bonus", "The lcm comes for free"))
V.line("Both share the eighteen, so the lcm needs it only once. Eighteen times fourteen times eleven is two thousand seven hundred seventy-two.",
       r"The shared 18 counts *only once*: lcm = *2772*.",
       (.05, hl("l", line=0, dur=1.6)), (.15, hl("l", line=1, dur=1.6)), (.4, set_("l", n=3)))
V.line("That's why the exam shortcut works: multiply the two numbers, then divide by the gcd.",
       r"Exam shortcut: *$a\cdot b$ divided by the gcd*.",
       (.35, add("f", "tex", tex=r"\text{lcm}(a,b)=\frac{a\cdot b}{\gcd(a,b)}", x=960, y=790, size=92, align="center", color="cyan")), (.8, pip("nod")), gap=.9)

# ---- trap, takeaway
V.line("The trap is the last line. The answer isn't the zero, and it isn't the two in front.",
       r"The trap: not the *0*, and not the *2*.",
       (0, clear()), (.1, add("t", "tex", tex=r"36=\cssId{q}{2}\cdot \cssId{g}{18}+\cssId{z}{0}", x=960, y=440, size=130, align="center")), (.45, hl("t", part="z", color=4, dur=2)), (.8, hl("t", part="q", color=4, dur=2)), (.5, pip("worried")),
       head=("Watch out", "Read off the right number", 4))
V.line("It's the number you divided by: the last remainder before the zero.",
       r"Take the last remainder *before the zero*: 18.",
       (.2, set_("t", tex=r"36=2\cdot {\color{green}{18}}+0")), (.6, add("t2", "tex", tex=r"\gcd(252,198)=18", x=960, y=660, size=110, align="center", color=3)), gap=.9)
V.line("So: divide, shift left, repeat, until the remainder is zero. Then look one line up.",
       r"*Divide, shift left, repeat.* At remainder 0, look one line up.",
       (0, clear()), (.05, add("r1", "tex", tex=r"a=q\cdot b+r", x=960, y=430, size=116, align="center")), (.35, add("r2", "tex", tex=r"\gcd(a,b)=\gcd(b,r)", x=960, y=620, size=116, align="center", color="cyan")), (.8, pip("cheer")),
       head=("Remember", "Keep the small one and the rest", 3))

V.notes(understand="Any number that divides a and b also divides the remainder r, and the other way round. So (a, b) and (b, r) have the same gcd, and the numbers shrink fast.",
        remember=["Write a = q·b + r, then go on with b and r, until r = 0.",
                  "The gcd is the last remainder that is not 0.",
                  "lcm(a, b) = a·b / gcd(a, b). Divide first, then multiply: 252 · (198 / 18) = 252 · 11 = 2772."],
        trap="Reading off the 0 or the last quotient. The gcd is the number you divided by in the last line.",
        check=("Find gcd(210, 126) and lcm(210, 126).", "210 = 1·126 + 84, 126 = 1·84 + 42, 84 = 2·42 + 0. So gcd = **42** and lcm = 210 · (126 / 42) = 210 · 3 = **630**."))
V.save()
