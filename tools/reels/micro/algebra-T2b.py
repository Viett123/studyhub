from dsl import *
V = Video("algebra-T2b", topic="T2", title="Bézout: Euclid backwards", part="Part 2 of 2", next="Next: inverses mod n", poster=13)
A, B = r"{\color{cyan}{60}}", r"{\color{cyan}{7}}"          # the two original numbers
F, D = r"{\color{orange}{4}}", r"{\color{orange}{3}}"       # the remainders

# ---- hook
V.line("In a strange country there are only two notes: sixty and seven. Can you pay exactly one?",
       r"Only notes of *60* and *7*. Can you pay exactly *1*?",
       (0, add("n60", "box", value="60", x=300, y=300, w=560, h=230, color="cyan", size=120)), (.12, add("n7", "box", value="7", x=1060, y=300, w=560, h=230, color=1, size=120)),
       (.3, hl("n60", dur=1.2)), (.45, hl("n7", dur=1.2)), (0, pip("wave")), (.85, pip("think")), head=("The question", "Can you pay exactly 1?"))
V.line("Yes. Give two sixties, that's a hundred and twenty. Get back seventeen sevens, that's a hundred and nineteen.",
       r"Give $2\cdot 60=120$, get back $17\cdot 7=119$.",
       (.05, hl("n60", dur=2)), (.15, add("p", "steps", lines=[r"2\cdot 60&=120", r"17\cdot 7&=119"], n=1, x=300, y=650, size=84)), (.55, hl("n7", dur=2)), (.65, set_("p", n=2)),
       (.92, add("p1", "tex", tex=r"120-119=1", x=1340, y=700, size=100, align="center", color=3)))
V.line("But who finds the two and the seventeen? Euclid does, if you run the algorithm backwards.",
       r"How to find the 2 and the 17? *Euclid backwards*.",
       (0, clear()), (.1, add("z", "tex", tex=rf"1=\cssId{{s}}{{2}}\cdot {A}-\cssId{{t}}{{17}}\cdot {B}", x=960, y=430, size=130, align="center")), (.3, hl("z", part="s", dur=1.5, color="yellow")), (.42, hl("z", part="t", dur=1.5, color="yellow")), (.6, pip("nod")))
V.line("This always works. The gcd of [a] and b is some whole number times [a], plus some whole number times b. Negative ones are fine. That's Bézout.",
       r"*Bézout*: $\gcd(a,b)=s\cdot a+t\cdot b$",
       (.3, add("bz", "tex", tex=r"\gcd(a,b)=s\cdot a+t\cdot b", x=960, y=650, size=110, align="center", color="cyan")), (.8, hl("bz", dur=2)), gap=.9)

# ---- step 1
V.line("Step one: Euclid as usual. Divide, shift left, repeat. Sixty is eight sevens, plus four.",
       r"Euclid as usual: $60=8\cdot 7+4$",
       (0, clear()), (.55, add("e", "steps", lines=[r"60&=8\cdot 7+4", r"7&=1\cdot 4+3", r"4&=1\cdot 3+1", r"3&=3\cdot 1+0"], n=1, x=640, y=370, size=104)), (.6, pip("write")),
       head=("Step 1", "Euclid down"))
V.line("Seven is one four, plus three. Four is one three, plus one. Three leaves zero, so the gcd is one.",
       r"$\ldots\ 4=1\cdot 3+$ *1*, so $\gcd(60,7)=1$.",
       (.08, set_("e", n=2)), (.32, set_("e", n=3)), (.58, set_("e", n=4)), (.8, hl("e", line=2, dur=2.5)), gap=.8)

# ---- step 2
V.line("Step two: turn each line around, so its remainder stands alone. Four is sixty minus eight sevens.",
       r"Remainder alone: $4=60-8\cdot 7$",
       (0, clear()), (0, add("e", "steps", lines=[r"60&=8\cdot 7+4", r"7&=1\cdot 4+3", r"4&=1\cdot 3+1"], n=3, x=150, y=420, size=92, lh=.7)),
       (.5, hl("e", line=0, dur=2.5)), (.55, add("ar", "arrow", **{"from": [820, 510], "to": [990, 510]}, color="cyan", width=8)),
       (.65, add("c", "steps", lines=[rf"{F}&={A}-8\cdot {B}", rf"{D}&={B}-1\cdot {F}", rf"1&={F}-1\cdot {D}"], n=1, x=1090, y=420, size=92, lh=.7)), head=("Step 2", "Turn every line around"))
V.line("Three is seven minus one four. And one is four minus one three.",
       r"$3=7-1\cdot 4$ and $1=4-1\cdot 3$",
       (.05, hl("e", line=1, dur=1.8)), (.15, set_("c", n=2)), (.5, hl("e", line=2, dur=2)), (.6, set_("c", n=3)))
V.line("Now every remainder has a recipe. It tells you how to build it from the numbers above.",
       r"Each line is a *recipe* for one remainder.",
       (.15, hl("c", dur=3)), (.6, pip("nod")), gap=.9)

# ---- step 3
V.line("Step three: climb up. Start with the last line. One is four minus three.",
       r"Start with the last recipe: $1=4-3$",
       (0, clear()), (0, add("c", "steps", lines=[rf"{F}&={A}-8\cdot {B}", rf"{D}&={B}-1\cdot {F}"], n=2, x=130, y=420, size=84, lh=.7)),
       (.55, add("w", "steps", lines=[rf"1&={F}-{D}", rf"&={F}-({B}-{F})", rf"&=2\cdot {F}-{B}", rf"&=2\cdot ({A}-8\cdot {B})-{B}", rf"&=2\cdot {A}-17\cdot {B}"], n=1, x=880, y=335, size=78, lh=.38)),
       head=("Step 3", "Climb back up"))
V.line("We want sixties and sevens, so the three has to go. Its recipe says seven minus four. Use brackets!",
       r"Replace the 3 by its recipe, in *brackets*.",
       (.4, hl("c", line=1, dur=2.5)), (.6, set_("w", n=2)), (.85, hl("w", line=1, dur=1.5)))
V.line("Minus a minus four is plus four. So we have two fours, and one seven taken away.",
       r"$4-7+4$: *two* fours, minus one seven.",
       (.55, set_("w", n=3)), (.2, pip("think", dur=1.5)))
V.line("Next, the four has to go. Put in its recipe: sixty minus eight sevens. Brackets again.",
       r"Replace the 4 by *its recipe*.",
       (.25, hl("c", line=0, dur=2.5)), (.5, set_("w", n=4)))
V.line("Twice eight is sixteen sevens. One more seven makes seventeen, all taken away.",
       r"$16+1=17$ sevens, all taken away.",
       (.1, hl("w", line=3, dur=2)), (.6, set_("w", n=5)), (.75, hl("w", line=4, dur=3)), (.8, pip("nod")))
V.line("Only sixty and seven are left, so we're done. Now check: one hundred twenty minus one hundred nineteen is one.",
       r"*Check:* $120-119=1$",
       (.05, hl("w", line=4, dur=2)), (.5, add("ck", "tex", tex=r"120-119=1", x=395, y=740, size=84, align="center", color=3)), (.85, add("ok", "mark", kind="yes", x=750, y=712, size=64)), (.9, pip("nod")), gap=1)

# ---- trap, takeaway
V.line("The trap is multiplying out. Write fifty-six for eight times seven, and your sevens are gone. You can't count them any more.",
       r"The trap: $8\cdot 7=56$, and the *sevens are gone*.",
       (0, clear()), (.1, add("bad", "tex", tex=rf"1=2\cdot ({A}-56)-{B}", x=960, y=420, size=112, align="center")), (.4, pip("worried")), (.5, cross("bad")),
       (.7, add("good", "tex", tex=rf"1=2\cdot ({A}-8\cdot {B})-{B}", x=960, y=640, size=112, align="center")), head=("Watch out", "Never multiply out", 4))
V.line("Treat sixty, seven and the remainders like letters. Only calculate with the numbers in front.",
       r"Treat 60 and 7 like *letters*: only count how many.",
       (.1, hl("good", dur=2.5)), (.6, pip("nod")), gap=.9)
V.line("So: Euclid down, turn the lines around, climb back up. And always check the last line.",
       r"*Down, turn around, climb up.* Then check.",
       (0, clear()), (.05, add("r1", "text", text="1.  Euclid *down* to the gcd", x=420, y=390, size=72)), (.25, add("r2", "text", text="2.  every remainder *alone*", x=420, y=510, size=72)),
       (.45, add("r3", "text", text="3.  *replace* remainders, bottom to top", x=420, y=630, size=72)), (.7, add("r4", "text", text="4.  *check* by calculating", x=420, y=750, size=72)), (.85, pip("cheer")),
       head=("Remember", "Four moves", 3))

V.notes(understand="Each line of Euclid's algorithm is a recipe for its remainder. If you replace the remainders one after another, from the bottom up, only the two original numbers stay: gcd(a, b) = s·a + t·b.",
        remember=["Euclid down, then write each line as remainder = a − q·b.",
                  "Start with the line that gives the gcd and replace the remainders upwards, always in brackets.",
                  "Check at the end: 2·60 − 17·7 = 120 − 119 = 1."],
        trap="Multiplying 8·7 out to 56. Keep the original numbers and the remainders like letters, and only count how many you have.",
        check=("Write gcd(44, 21) as s·44 + t·21.", "44 = 2·21 + 2 and 21 = 10·2 + 1, so the gcd is 1. Backwards: 1 = 21 − 10·2 = 21 − 10·(44 − 2·21) = **21·21 − 10·44**. Check: 441 − 440 = 1."))
V.save()
