from dsl import *
V = Video("algebra-T3a", topic="T3", title="Inverses mod n", part="Part 1 of 3", next="Next: Euler's phi", poster=6)

# ---- hook
V.line("Five times x equals eight. Normally you divide by five. But here we count on a clock with eleven numbers.",
       r"$5x=8$, but on a *clock with 11 numbers*: in $\Z_{11}$.",
       (0, add("q", "tex", tex=r"5\cdot x= 8", x=1330, y=430, size=120, align="center")), (.1, pip("wave")), (.55, add("c", "ring", n=11, r=220, x=500, y=555, at=0, label="mod 11", size=48)),
       (.6, add("q1", "tex", tex=r"\text{in }\mathbb{Z}_{11}", x=1330, y=570, size=84, align="center", color="cyan")), head=("The question", "How do you divide on a clock?"))
V.line("There is no eight fifths on this clock, only zero to ten. So what does dividing mean here?",
       r"There is no $\frac{8}{5}$ here, only $0,1,\dots ,10$.",
       (.1, add("fr", "tex", tex=r"x=\frac{8}{5}\,?", x=1330, y=740, size=90, align="center")), (.35, cross("fr")), (.8, pip("think")), gap=.9)

# ---- idea
V.line("Dividing by five means undoing times five. So we need a number that turns five back into one.",
       r"Dividing by 5 = *undoing* $\cdot\,5$: turn 5 back into 1.",
       (0, rm("q", "q1", "fr")), (.6, add("i", "tex", tex=r"5\cdot {\color{cyan}{?}}\equiv 1\pmod{11}", x=1330, y=430, size=88, align="center")), (.9, set_("c", mark={1: 3})), head=("The idea", "Undo the multiplication"))
V.line("That number is called the inverse of five. Let's find it: jump in steps of five, and count until we land on one.",
       r"The *inverse* $5^{-1}$. Jump in steps of 5 until you hit 1.",
       (.2, add("i2", "text", text="the *inverse* of 5", x=1330, y=570, size=64, align="center")), (.35, set_("i2", text="jump 1")), (.35, set_("c", step=5, dur=.7)), (.47, set_("i2", text="jump 2")), (.47, set_("c", step=5, dur=.7)), (.59, set_("i2", text="jump 3")), (.59, set_("c", step=5, dur=.7)), (.71, set_("i2", text="jump 4")), (.71, set_("c", step=5, dur=.7)), (.83, set_("i2", text="jump 5")), (.83, set_("c", step=5, dur=.7)))
V.line("Six, seven, eight, nine. Nine jumps land on one! Five times nine is forty-five, and that is four rounds plus one.",
       r"9 jumps: $5\cdot 9=45=4\cdot 11+1$. So *$5^{-1}=9$*.",
       (0, set_("i2", text="jump 6")), (0, set_("c", step=5, dur=.4)), (.07, set_("i2", text="jump 7")), (.07, set_("c", step=5, dur=.4)), (.13, set_("i2", text="jump 8")), (.13, set_("c", step=5, dur=.4)), (.19, set_("i2", text="jump *9*")), (.19, set_("c", step=5, dur=.4)),
       (.4, set_("i", tex=r"5\cdot {\color{green}{9}}\equiv 1\pmod{11}")), (.5, add("i3", "tex", tex=r"45=4\cdot 11+1", x=1330, y=710, size=88, align="center")), (.4, pip("cheer")), gap=.9)

# ---- when does it exist
V.line("Does every number have an inverse? Try two, on a clock with ten numbers.",
       r"Does every number have one? Try *2 in* $\Z_{10}$.",
       (0, clear()), (.3, add("d", "ring", n=10, r=220, x=500, y=555, at=0, label="mod 10", size=48, mark={1: 3})), (.5, add("j", "tex", tex=r"2\cdot {\color{cyan}{?}}\equiv 1\pmod{10}", x=1330, y=430, size=88, align="center")), (.4, pip("think")),
       head=("When does it work?", "Sometimes you never hit 1"))
V.line("Two, four, six, eight, zero. And round again. We jump over one, forever.",
       r"$2,4,6,8,0,\dots$ We *never* land on 1.",
       (.02, set_("d", step=2, dur=.4)), (.1, set_("d", mark={2: 2})), (.12, set_("d", step=2, dur=.4)), (.2, set_("d", mark={4: 2})), (.22, set_("d", step=2, dur=.4)), (.3, set_("d", mark={6: 2})), (.32, set_("d", step=2, dur=.4)), (.4, set_("d", mark={8: 2})), (.42, set_("d", step=2, dur=.4)), (.5, set_("d", mark={0: 2})),
       (.6, set_("d", step=10, dur=1.6)), (.7, set_("d", mark={1: 4})), (.7, pip("worried")), (.8, cross("j")))
V.line("Why? Two divides the jumps, and two divides the full round. So every landing place is even.",
       r"2 divides the jump *and* the round: every landing place is even.",
       (.3, add("y", "tex", tex=r"\gcd(2,10)=2", x=1330, y=580, size=96, align="center")), (.65, hl("d", nums=[0, 2, 4, 6, 8], dur=2.5)))
V.line("If the gcd is one, Bézout promises you a way to reach one. So the rule is: an inverse exists exactly when the gcd is one.",
       r"*$a^{-1}$ exists in $\Z_n$ exactly when $\gcd(a,n)=1$.*",
       (.55, add("y2", "tex", tex=r"\gcd(a,n)=1", x=1330, y=730, size=104, align="center", color=3)), (.85, hl("y2", dur=2)), (.85, pip("nod")), gap=.9)

# ---- worked example
V.line("Counting jumps is slow for big numbers. Use Euclid instead: eleven is two times five, plus one.",
       r"For big numbers use *Euclid*: $11=2\cdot 5+1$",
       (0, clear()), (.45, add("s", "steps", lines=[r"11&=2\cdot 5+1", r"1&=11-2\cdot 5", r"5^{-1}&\equiv -2\equiv {\color{green}{9}}"], n=1, x=140, y=370, size=92, lh=.5)), (.5, pip("write")), head=("Exercise sheet", "Solve $5x=8$ in $\\Z_{11}$"))
V.line("Backwards: one is eleven, minus two times five. Elevens are full rounds, so they count as zero.",
       r"Backwards: $1=11-2\cdot 5$, and *11 counts as 0*.",
       (.08, set_("s", n=2)), (.6, hl("s", line=1, dur=2.5)))
V.line("So minus two times five gives one. Minus two is the inverse, and plus eleven, that's nine. The same nine.",
       r"$5^{-1}\equiv -2\equiv -2+11=$ *9*",
       (.3, set_("s", n=3)), (.7, hl("s", line=2, dur=2.5)), (.8, pip("nod", say="9")), gap=.8)
V.line("Now solve. Multiply both sides by nine. On the left, nine times five is one, so only x is left.",
       r"Multiply *both sides* by $9$: only $x$ is left.",
       (.05, add("t", "steps", lines=[r"5x&\equiv 8", r"9\cdot 5x&\equiv 9\cdot 8", r"x&\equiv 72\equiv {\color{green}{6}}"], n=1, x=1010, y=370, size=92, lh=.5)), (.25, set_("t", n=2)), (.6, hl("t", line=1, dur=2.5)))
V.line("Nine times eight is seventy-two. Take away six rounds, sixty-six, and x is six.",
       r"$72-66=6$, so *$x=6$*.",
       (.1, set_("t", n=3)), (.7, hl("t", line=2, dur=2.5)))
V.line("Check it: five times six is thirty, and thirty is two rounds plus eight. Correct.",
       r"*Check:* $5\cdot 6=30=2\cdot 11+8$",
       (.15, add("ck", "tex", tex=r"5\cdot 6=30=2\cdot 11+8", x=860, y=790, size=92, align="center", color=3)), (.85, pip("nod")), gap=1)

# ---- trap, takeaway
V.line("The trap: taking the wrong number from Bézout. The inverse of five stands in front of the five, not in front of the eleven.",
       r"The trap: take the number *in front of $a$*, not in front of $n$.",
       (0, clear()), (.1, add("b", "tex", tex=r"1=\cssId{p}{1}\cdot 11+\cssId{g}{(-2)}\cdot 5", x=960, y=430, size=124, align="center")), (.2, pip("worried")), (.55, hl("b", part="g", color=3, dur=3)), (.85, hl("b", part="p", color=4, dur=2)),
       (.6, add("b2", "tex", tex=r"5^{-1}\equiv -2\equiv 9", x=960, y=650, size=112, align="center", color=3)), head=("Watch out", "Which number is the inverse?", 4), gap=.9)
V.line("So: gcd one? Then Euclid backwards gives the inverse. Multiply both sides by it, and check.",
       r"gcd 1? *Euclid backwards*, multiply both sides, check.",
       (0, clear()), (.05, add("r1", "tex", tex=r"\gcd(a,n)=1\,?", x=960, y=390, size=100, align="center")), (.3, add("r2", "tex", tex=r"1=s\cdot n+t\cdot a\ \Rightarrow\ a^{-1}\equiv t", x=960, y=560, size=100, align="center")), (.65, add("r3", "tex", tex=r"ax\equiv b\ \Rightarrow\ x\equiv a^{-1}\cdot b", x=960, y=730, size=100, align="center", color="cyan")), (.9, pip("cheer")),
       head=("Remember", "Dividing = times the inverse", 3))

V.notes(understand="On a clock you can't divide, but you can undo a multiplication. The inverse a⁻¹ is the number with a · a⁻¹ ≡ 1 (mod n). It exists exactly when gcd(a, n) = 1, because otherwise the multiples of a jump over 1.",
        remember=["a⁻¹ exists in Zₙ exactly when gcd(a, n) = 1.",
                  "Euclid backwards: 1 = s·n + t·a, so a⁻¹ ≡ t. If t is negative, add n.",
                  "ax ≡ b (mod n) with gcd(a, n) = 1: x ≡ a⁻¹ · b. Check by plugging in."],
        trap="Taking the number in front of n. The inverse of a is the number in front of a, brought into 0 … n − 1.",
        check=("Solve 7x ≡ 5 (mod 31).", "31 = 4·7 + 3 and 7 = 2·3 + 1, so 1 = 7 − 2·(31 − 4·7) = 9·7 − 2·31 and 7⁻¹ ≡ 9. Then x ≡ 9·5 = 45 ≡ **14**. Check: 7·14 = 98 = 3·31 + 5."))
V.save()
