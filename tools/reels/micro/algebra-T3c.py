from dsl import *
V = Video("algebra-T3c", topic="T3", title="Big powers mod n by hand", part="Part 3 of 3", next="Next: classical ciphers", poster=11)
CIRC = ["1", "3", "2", "6", "4", "5"]          # 3^0 .. 3^5 mod 7: the place on this ring is the exponent

# ---- hook
V.line("Three to the power one hundred, mod seven. That number has forty-eight digits, and you have no calculator.",
       r"$3^{100}\bmod 7$: a number with *48 digits*, no calculator.",
       (0, add("q", "tex", tex=r"3^{100}\bmod 7=\,?", x=960, y=490, size=170, align="center")), (.1, pip("wave")), (.45, add("q2", "text", text="*48* digits", x=960, y=690, size=80, align="center")), (.8, pip("worried")),
       head=("The question", "How do you tame a huge power?"))
V.line("You never calculate it. You shrink the exponent, the small number on top. Let's see why that's allowed.",
       r"Don't calculate: *shrink the exponent*.",
       (.3, hl("q", dur=2.5)), (.35, set_("q2", text="shrink the *exponent*")), (.8, pip("think")), gap=.9)

# ---- idea
V.line("Start at one. Multiply by three again and again, always mod seven. Three. Then nine, which is two. Then six.",
       r"Times 3, again and again, mod 7: $1,3,2,6,\dots$",
       (0, clear()), (.05, add("c", "ring", n=6, r=215, x=500, y=555, at=0, labels=CIRC, label=r"$\cdot\,3$", size=56, ls=84)),
       (.45, set_("c", step=1, dur=.6)), (.45, add("s", "steps", lines=[r"1\cdot 3&=3", r"3\cdot 3&=9\equiv 2", r"2\cdot 3&=6", r"6\cdot 3&=18\equiv 4", r"4\cdot 3&=12\equiv 5", r"5\cdot 3&=15\equiv {\color{green}{1}}"], n=1, x=1080, y=315, size=76, lh=.38)),
       (.6, set_("c", step=1, dur=.6)), (.6, set_("s", n=2)), (.87, set_("c", step=1, dur=.6)), (.87, set_("s", n=3)), head=("The idea", "Powers run in a circle"))
V.line("Eighteen is four. Twelve is five. And fifteen is one. We're back at the start!",
       r"$\dots ,4,5,$ and back to *1*.",
       (.05, set_("c", step=1, dur=.6)), (.05, set_("s", n=4)), (.3, set_("c", step=1, dur=.6)), (.3, set_("s", n=5)), (.55, set_("c", step=1, dur=.6)), (.55, set_("s", n=6)), (.8, set_("c", mark={0: 3})), (.8, pip("wow")))
V.line("So six threes multiplied together count as one. Every six steps are a full circle, and change nothing.",
       r"*$3^6\equiv 1$*: six steps are a full circle.",
       (0, rm("s")), (.1, add("f", "tex", tex=r"3^6\equiv 1\pmod 7", x=1290, y=520, size=110, align="center")), (.55, set_("c", step=6, dur=1.8)), (.75, pip("nod")), gap=.9)

# ---- why
V.line("Why six? Take the numbers one to six, and multiply each by three. You get the same six numbers, just shuffled.",
       r"Times 3 only *shuffles* the numbers 1 to 6.",
       (0, clear()), (.15, add("u", "tiles", cells=[1, 2, 3, 4, 5, 6], cell=130, gap=24, x=700, y=275)), (.5, add("v", "tiles", cells=[3, 6, 2, 5, 1, 4], cell=130, gap=24, x=700, y=470)), (.05, add("ul", "tex", tex="a", x=440, y=362, size=88, align="center")), (.4, add("vl", "tex", tex=r"3\cdot a\bmod 7", x=340, y=557, size=76, align="center")),
       (.75, hl("u", dur=2)), (.8, hl("v", dur=2)), head=("Why it works", "The same numbers, shuffled"))
V.line("So both rows have the same product. But the second one has six extra threes in it. Cancel the rest, and those six threes must be one.",
       r"Same product, but *six extra 3s*: so $3^6\equiv 1$.",
       (.1, add("w", "tex", tex=r"3^6\cdot (1\cdot 2\cdots 6)\equiv 1\cdot 2\cdots 6", x=960, y=750, size=88, align="center")), (.4, hl("v", dur=1.5)), (.75, set_("w", tex=r"3^6\equiv 1\pmod 7")), (.85, pip("nod")), gap=.9)
V.line("That's Fermat's little theorem. For a prime p, and [a] not a multiple of p, [a] to the p minus one is one.",
       r"*Fermat*: $a^{p-1}\equiv 1 \pmod p$ if $p$ is prime, $p\nmid a$.",
       (0, clear()), (.1, add("t1", "tex", tex=r"a^{p-1}\equiv 1\pmod p", x=960, y=430, size=120, align="center")), (.6, hl("t1", dur=2.5)), head=("The rule", "Fermat and Euler"))
V.line("For any n, Euler uses phi of n, the count of numbers with an inverse. The gcd of [a] and n must be one.",
       r"*Euler*: $a^{\varphi(n)}\equiv 1 \pmod n$ if $\gcd(a,n)=1$.",
       (.1, add("t2", "tex", tex=r"a^{\varphi(n)}\equiv 1\pmod n", x=960, y=610, size=120, align="center", color="cyan")), (.7, add("t3", "tex", tex=r"\gcd(a,n)=1", x=960, y=780, size=84, align="center")), (.8, pip("nod")), gap=.9)

# ---- worked example 1
V.line("Back to our question. How many full circles are in one hundred? Sixteen times six is ninety-six, and four are left.",
       r"$100=16\cdot 6+4$",
       (0, clear()), (.05, add("c", "ring", n=6, r=215, x=500, y=555, at=0, labels=CIRC, label=r"$\cdot\,3$", size=56, ls=84)),
       (.4, add("k", "steps", lines=[r"100&=16\cdot 6+4", r"3^{100}&=(3^6)^{16}\cdot 3^4", r"&\equiv 1\cdot 3^4", r"&=81=77+4", r"&\equiv {\color{green}{4}}"], n=1, x=1010, y=340, size=80, lh=.42)), (.4, set_("c", step=12, dur=1.8)), (.2, pip("write")), head=("Exam style", "Find $3^{100}\\bmod 7$"))
V.line("Sixteen circles count as one. So only four threes matter.",
       r"16 circles count as 1. Only *$3^4$* is left.",
       (.05, set_("k", n=2)), (.5, set_("k", n=3)), (.6, set_("c", step=4, dur=1.4)))
V.line("Three to the four is eighty-one. That's seventy-seven plus four. So the answer is four, just like on the circle.",
       r"$3^4=81=11\cdot 7+4$, so $3^{100}\bmod 7=$ *4*.",
       (.1, set_("k", n=4)), (.55, set_("k", n=5)), (.75, set_("c", mark={4: 3})), (.75, hl("k", line=4, dur=2.5)), (.85, pip("nod")), gap=1)

# ---- repeated squaring
V.line("Sometimes the exponent is already small. Five to the thirteen, mod twenty-three. A full circle is twenty-two steps, so there is nothing to throw away.",
       r"$5^{13}\bmod 23$: 13 is smaller than $\varphi(23)=22$.",
       (0, clear()), (.35, add("h", "tex", tex=r"5^{13}\bmod 23", x=960, y=350, size=110, align="center")), (.6, add("h2", "tex", tex=r"\varphi(23)=22>13", x=960, y=590, size=110, align="center", color="cyan")), (.75, pip("think")), head=("When shrinking doesn't help", "Keep squaring"))
V.line("Then square, reduce, and square again. Five squared is twenty-five, so two. Two squared is four. Four squared is sixteen.",
       r"*Square and reduce*, again and again.",
       (0, rm("h2")), (.12, add("g", "steps", lines=[r"5^2&=25\equiv 2", r"5^4&\equiv 2^2=4", r"5^8&\equiv 4^2=16"], n=1, x=180, y=530, size=88, lh=.45)), (.55, set_("g", n=2)), (.78, set_("g", n=3)))
V.line("Thirteen is eight plus four plus one. So multiply sixteen, four and five, and reduce on the way. You get twenty-one.",
       r"$13=8+4+1$: $16\cdot 4\cdot 5\equiv$ *21*",
       (.05, add("m", "steps", lines=[r"13&=8+4+1", r"16\cdot 4&=64\equiv 18", r"18\cdot 5&=90\equiv {\color{green}{21}}"], n=1, x=970, y=530, size=88, lh=.45)), (.3, hl("g", dur=2)), (.45, set_("m", n=2)), (.75, set_("m", n=3)), (.9, pip("nod")), gap=1)

# ---- trap, takeaway
V.line("The trap: shrinking the exponent mod seven. The circle has six steps, not seven. So the exponent goes mod six.",
       r"The trap: the *exponent* goes mod $\varphi(7)=6$, not mod 7.",
       (0, clear()), (.1, add("b", "tex", tex=r"100\bmod 7=2:\ \ 3^2\equiv 2", x=960, y=420, size=110, align="center")), (.25, pip("worried")), (.35, cross("b")), (.7, add("b2", "tex", tex=r"100\bmod 6=4:\ \ 3^4\equiv {\color{green}{4}}", x=960, y=640, size=110, align="center")),
       head=("Watch out", "Two different clocks", 4), gap=.9)
V.line("So: the base, that's the big number below, goes mod n. The exponent goes mod phi of n. Then finish with small numbers.",
       r"If $\gcd(\text{base},n)=1$: base mod $n$, *exponent mod $\varphi(n)$*.",
       (0, clear()), (.1, add("r1", "text", text=r"base:  mod $n$", x=960, y=420, size=100, align="center")), (.55, add("r2", "text", text=r"*exponent:*  mod $\varphi(n)$", x=960, y=590, size=100, align="center")), (.75, add("r3", "tex", tex=r"\gcd(\text{base},n)=1", x=960, y=750, size=80, align="center")), (.85, pip("cheer")),
       head=("Remember", "Shrink both", 3))

V.notes(understand="Powers mod n run in a circle. After φ(n) steps you are back at 1, so full circles in the exponent can be thrown away. For a prime p the circle closes after p − 1 steps.",
        remember=["Fermat: aᵖ⁻¹ ≡ 1 (mod p) for a prime p that does not divide a. Euler: a^φ(n) ≡ 1 (mod n) if gcd(a, n) = 1.",
                  "Write the exponent as q·φ(n) + r. Then only aʳ is left.",
                  "Exponent already small? Square and reduce: a², a⁴, a⁸, … and multiply the ones you need."],
        trap="Reducing the exponent mod n. The exponent goes mod φ(n) (for a prime p: mod p − 1), only the base goes mod n.",
        check=("Find 7¹²¹ mod 13.", "13 is prime, so 7¹² ≡ 1 (mod 13). 121 = 10·12 + 1, so 7¹²¹ ≡ 7¹ = **7**."))
V.save()
