from dsl import *
V = Video("algebra-T1", topic="T1", title="Division with remainder and mod", part="Part 1 of 2", next="Next: the check digit", poster=13)

# ---- hook
V.line("Say today is Sunday. Which day was it two thousand and twenty days ago?",
       r"Today is Sunday. Which day was it *2020 days ago*?",
       (0, add("wk", "ring", n=7, r=215, x=500, y=555, at=0, labels=["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"], size=50)),
       (.1, pip("wave")), (.15, set_("wk", mark={0: 2})), (.5, add("q", "tex", tex=r"-2020\text{ days}=\,?", x=1290, y=490, size=100, align="center")),
       (.85, pip("think")), head=("The question", "Which day was it?"))
V.line("Don't count. Seven days are one full round, and a full round changes nothing.",
       r"7 days = one *full round*. It changes nothing.",
       (.25, set_("wk", step=-7, dur=1.8)), (.5, add("q2", "tex", tex=r"7\text{ days}=\text{back to Sunday}", x=1290, y=650, size=72, align="center", color="cyan")))
V.line("So only the leftover days matter. That leftover is the remainder.",
       r"Only the leftover days matter: the *remainder*.",
       (.1, hl("q", dur=2)), (.6, set_("q2", tex=r"\text{leftover}=\text{remainder}")), (.7, pip("nod")), gap=.9)

# ---- idea
V.line("Take seventeen squares, and pack them in rows of five. Three rows are full, and two squares are left over.",
       r"17 squares in rows of 5: *3 full rows, 2 left over*.",
       (0, clear()), (.08, add("d", "dots", n=5, per=5, sz=92, x=170, y=345)), (.25, set_("d", n=10)), (.35, set_("d", n=15)), (.5, set_("d", n=17)),
       head=("The idea", "Full rows and a rest"))
V.line("So seventeen is three times five, plus two. Three is the quotient, q. Two is the remainder, r.",
       r"$17=3\cdot 5+2$: *quotient* $q=3$, *remainder* $r=2$.",
       (.1, add("e1", "tex", tex=r"17=\cssId{q}{3}\cdot 5+\cssId{r}{\color{orange}{2}}", x=1260, y=430, size=104, align="center")),
       (.5, hl("e1", part="q", dur=1.6)), (.8, hl("e1", part="r", dur=1.6, color=2)), (.3, pip("point", look=[1260, 420])))
V.line("The remainder must be smaller than five, because five squares would fill another row. And it is never negative.",
       r"The remainder is *smaller than 5* and *never negative*.",
       (.1, add("e2", "tex", tex=r"0\leq r<5", x=1260, y=590, size=96, align="center")), (.4, set_("d", n=20)), (.72, set_("d", n=17)), (.85, hl("e2", dur=2)))
V.line("We write: seventeen mod five equals two. Mod just asks for the remainder.",
       r"$17 \bmod 5=2$. *Mod* asks for the remainder.",
       (.1, add("e3", "tex", tex=r"17\bmod 5={\color{orange}{2}}", x=1260, y=740, size=96, align="center")), (.7, pip("nod")), gap=.9)

# ---- negatives
V.line("Here's where people get lost. What is minus one, mod seven? Picture a clock with the numbers zero to six.",
       r"What is $-1 \bmod 7$? Take a clock with *0 to 6*.",
       (0, clear()), (.35, add("n1", "tex", tex=r"-1\bmod 7=\,?", x=1290, y=430, size=104, align="center")), (.4, pip("think")),
       (.6, add("c", "ring", n=7, r=215, x=500, y=555, at=0, label="mod 7", size=46)), head=("Negative numbers", "Walk backwards on the clock"))
V.line("Plus means forwards, minus means backwards. One step back from zero lands on six.",
       r"One step *back* from 0 lands on *6*.",
       (.55, set_("c", step=-1, dur=.9)), (.85, set_("c", mark={6: 3})), (.9, set_("n1", tex=r"-1\bmod 7={\color{green}{6}}")))
V.line("In numbers: add seven. That is one full round, so you stay at the same place.",
       r"Adding 7 is a full round: *same place*.",
       (.15, add("n2", "tex", tex=r"-1+7=6", x=1290, y=620, size=104, align="center")), (.35, set_("c", step=7, dur=1.8)), (.9, pip("nod")), gap=.9)

# ---- exam
V.line("Now a real exam claim. Minus two thousand and twenty, mod seven, is four. True or false?",
       r"Exam claim: *$-2020 \bmod 7=4$*. True or false?",
       (0, rm("n1", "n2")), (0, set_("c", mark={6: None}, at=0)), (.2, add("cl", "tex", tex=r"-2020\bmod 7=4\ \text{?}", x=1290, y=340, size=88, align="center")), (.85, pip("think")),
       head=("Exam question", "Is $-2020 \\bmod 7$ equal to 4?"))
V.line("First forget the minus. Two hundred eighty-eight sevens make two thousand and sixteen. Four are left.",
       r"Without the minus: $2020=288\cdot 7+4$.",
       (.3, add("s", "steps", lines=[r"2020&=288\cdot 7+4", r"-2020&=-288\cdot 7-4", r"-4+7&={\color{green}{3}}"], n=1, x=960, y=500, size=76, lh=.6)), (.3, pip("write")))
V.line("Now put the minus back. Full rounds do nothing, and then we go four steps back from zero.",
       r"With the minus: full rounds, then *4 steps back*.",
       (.1, set_("s", n=2)), (.6, set_("c", step=-4, dur=1.6)))
V.line("Minus four is no remainder, so add seven. We get three. The claim is false.",
       r"$-4$ is no remainder: add 7 and get *3*. The claim is *false*.",
       (.2, set_("s", n=3)), (.5, set_("c", mark={3: 3})), (.5, hl("s", line=2, dur=3)), (.85, cross("cl")), (.9, pip("nod", say="3")), gap=.7)
V.line("And the puzzle? Sunday is zero, so three is a Wednesday.",
       r"The puzzle: Sunday is 0, so 3 is a *Wednesday*.",
       (.55, set_("c", label="3 = Wed")), (.6, hl("c", nums=[3], dur=2.5)), gap=.9)

# ---- shrink first
V.line("One more tool. Two numbers with the same remainder are called congruent. They share a place on the clock.",
       r"Same remainder: the numbers are *congruent*, $a\equiv b$.",
       (0, clear()), (.15, add("k0", "ring", n=5, r=205, x=500, y=555, at=2, mark={2: 2}, label="mod 5", size=50)),
       (.35, add("k1", "tex", tex=r"17\equiv 2 \pmod 5", x=1290, y=580, size=100, align="center")), (.6, set_("k0", step=15, dur=1.8)), head=("Exam tool", "Shrink before you calculate"))
V.line("Full rounds change nothing. So in a sum or a product, you may replace every number by its remainder first.",
       r"In $+$ and $\cdot$: replace every number by its *remainder* first.",
       (0, clear()), (.1, add("k2", "tex", tex=r"2403+791+688+4339", x=960, y=450, size=112, align="center")), (.5, hl("k2", dur=2)))
V.line("The last digit of this sum? A last digit is the number mod ten. Three plus one plus eight plus nine is twenty-one. So it's one.",
       r"Last digit = mod 10: $3+1+8+9=21\equiv$ *1*.",
       (.25, set_("k2", tex=r"240{\color{cyan}{3}}+79{\color{cyan}{1}}+68{\color{cyan}{8}}+433{\color{cyan}{9}}")),
       (.5, add("k3", "tex", tex=r"3+1+8+9=21\equiv {\color{green}{1}}\pmod{10}", x=960, y=650, size=100, align="center")), (.9, pip("nod")), gap=.9)

# ---- trap, takeaway
V.line("The trap: just moving the minus sign over. A remainder is never negative.",
       r"The trap: a remainder is *never negative*.",
       (0, clear()), (.1, add("b", "tex", tex=r"-2020\bmod 7=-4", x=960, y=420, size=104, align="center")), (.35, pip("worried")), (.45, cross("b")),
       (.7, add("g", "tex", tex=r"-2020\bmod 7=-4+7={\color{green}{3}}", x=960, y=620, size=104, align="center")), head=("Watch out", "Where does the minus go?", 4), gap=.9)
V.line("So remember: if it's negative, keep adding n until you land between zero and n minus one.",
       r"Negative? *Add $n$* until you land in $0,\dots ,n-1$.",
       (0, clear()), (.25, add("t1", "tex", tex=r"a=q\cdot n+r", x=960, y=430, size=116, align="center")), (.7, add("t2", "tex", tex=r"0\leq r\leq n-1", x=960, y=620, size=116, align="center", color="cyan")), (.85, pip("cheer")),
       head=("Remember", "Land on the clock", 3))

V.notes(understand="a mod n is the place where a lands on a clock with the numbers 0 to n − 1. Full rounds don't count, only the rest does.",
        remember=["a = q·n + r with 0 ≤ r < n, and then a mod n = r.",
                  "Negative number: find the rest without the minus, put the minus back, add n (a rest of 0 stays 0).",
                  "a ≡ b (mod n) means the same remainder. In sums and products, reduce every number first."],
        trap="Writing −2020 mod 7 = −4 (or 4). The rest is never negative: −4 + 7 = 3.",
        check=("Find −45 mod 7 and the last digit of 38 · 27.", "45 = 6·7 + 3, so −45 mod 7 = −3 + 7 = **4**. Last digit: 8 · 7 = 56 ≡ **6** (mod 10)."))
V.save()
