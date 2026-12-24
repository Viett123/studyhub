from dsl import *
V = Video("algebra-T3b", topic="T3", title="Euler's phi", part="Part 2 of 3", next="Next: big powers mod n", poster=12)

# ---- hook
V.line("Here are the numbers one to seven. How many of them have an inverse mod seven?",
       r"How many of $1,\dots ,7$ have an *inverse mod 7*?",
       (0, add("p", "tiles", cells=[1, 2, 3, 4, 5, 6, 7], cell=150, gap=24, x=960, y=330, align="center")), (.1, pip("wave")), (.8, pip("think")), head=("The question", "How many can be undone?"))
V.line("A number has an inverse exactly when it shares no divisor with seven, except one. So cross out the ones that do share.",
       r"Inverse $\Leftrightarrow$ $\gcd(a,7)=1$. *Cross out* the others.",
       (.05, hl("p", dur=1.5)), (.35, add("g", "tex", tex=r"\gcd(a,7)=1", x=960, y=640, size=108, align="center", color="cyan")), (.75, hl("p", dur=2)))
V.line("Seven is prime, so only seven itself goes out. Six numbers stay.",
       r"7 is prime: only 7 goes out. *6 stay.*",
       (.35, set_("p", mark={6: 4})), (.65, set_("p", mark={i: 3 for i in range(6)})), (.7, set_("g", tex=r"\varphi(7)=6")), (.75, pip("nod")), gap=.8)
V.line("This count has a name: Euler's phi. Phi of n counts the numbers from one to n that have an inverse.",
       r"*Euler's $\varphi(n)$* counts the numbers with an inverse mod $n$.",
       (.35, hl("g", dur=2)), (.7, hl("p", cells=[0, 1, 2, 3, 4, 5], dur=2.5)))
V.line("So for every prime p, only p itself is lost: phi of p is p minus one.",
       r"Prime $p$: *$\varphi(p)=p-1$*",
       (.55, set_("g", tex=r"\varphi(p)=p-1")), (.7, hl("g", dur=2)), gap=.9)

# ---- prime power
def grid(n, per, x, y, c=130, g=16):
    rows = [list(range(i, min(i + per, n + 1))) for i in range(1, n + 1, per)]
    return [add(f"r{k}", "tiles", cells=r, cell=c, gap=g, x=x, y=y + k * (c + g)) for k, r in enumerate(rows)]
V.line("Now a prime power: nine is three squared. Only multiples of three share a divisor with nine.",
       r"Prime power: $9=3^2$. Bad: the *multiples of 3*.",
       (0, clear()), *[(.05 + .08 * i, a) for i, a in enumerate(grid(9, 3, 200, 320, 150, 18))], *[(.7 + .06 * i, set_(f"r{i}", mark={2: 4})) for i in range(3)], (.6, pip("point", look=[600, 500])),
       head=("Prime powers", "Every p-th number goes out"))
V.line("Every third number is one. That's three out of nine. So phi of nine is nine minus three: six.",
       r"$\varphi(9)=9-3=6$",
       (.15, hl("r0", cells=[2], dur=1)), (.2, hl("r1", cells=[2], dur=1)), (.25, hl("r2", cells=[2], dur=1)), (.5, set_("r0", mark={0: 3, 1: 3})), (.55, set_("r1", mark={0: 3, 1: 3})), (.6, set_("r2", mark={0: 3, 1: 3})), (.65, add("f", "steps", lines=[r"\varphi(9)&=9-3=6", r"\varphi(p^k)&=p^k-p^{k-1}"], n=1, x=880, y=480, size=104, lh=.7)))
V.line("In general: from p to the k, every p-th number goes out. So subtract the power one step lower.",
       r"*$\varphi(p^k)=p^k-p^{k-1}$*",
       (.3, set_("f", n=2)), (.7, hl("f", line=1, dur=2.5)), (.8, pip("nod")))
V.line("Exam claim: phi of one thousand twenty-four is five hundred twelve. That's two to the ten. Every second number goes out, so it's true.",
       r"$\varphi(1024)=2^{10}-2^9=1024-512=$ *512*",
       (0, clear()), (.05, add("e", "steps", lines=[r"\varphi(1024)&=\varphi(2^{10})", r"&=2^{10}-2^{9}", r"&=1024-512={\color{green}{512}}"], n=1, x=370, y=380, size=104, lh=.45)), (.55, set_("e", n=2)), (.8, set_("e", n=3)), (.9, pip("nod")), gap=.9)

# ---- two primes
V.line("Last case: two different primes, like three times five. Fifteen numbers. What goes out?",
       r"Two different primes: $15=3\cdot 5$",
       (0, clear()), *[(.05 + .1 * i, a) for i, a in enumerate(grid(15, 5, 130, 275, 140, 16))], (.8, pip("think")), head=("Two different primes", "Two kinds go out"))
V.line("The multiples of five are the last column. That leaves four columns: five minus one.",
       r"Out: multiples of 5. *$5-1=4$* columns stay.",
       *[(.12 + .06 * i, set_(f"r{i}", mark={4: 4})) for i in range(3)], (.65, add("t", "steps", lines=[r"5-1&=4\text{ columns}", r"3-1&=2\text{ in each}", r"\varphi(15)&=4\cdot 2=8"], n=1, x=1010, y=355, size=80, lh=.75)))
V.line("Now the multiples of three. Look: each column has exactly one. So in each column, two of three stay.",
       r"Out: multiples of 3, *one in each column*. $3-1=2$ stay.",
       (.1, set_("r0", mark={2: 2})), (.18, set_("r1", mark={0: 2, 3: 2})), (.26, set_("r2", mark={1: 2})), (.45, hl("r0", cells=[2], dur=1.5)), (.45, hl("r1", cells=[0, 3], dur=1.5)), (.45, hl("r2", cells=[1], dur=1.5)), (.75, set_("t", n=2)))
V.line("Four columns, two in each: eight numbers stay. That's why phi of p times q is p minus one, times q minus one.",
       r"*$\varphi(p\cdot q)=(p-1)(q-1)$* for different primes.",
       (.1, set_("r0", mark={0: 3, 1: 3, 3: 3})), (.15, set_("r1", mark={1: 3, 2: 3})), (.2, set_("r2", mark={0: 3, 2: 3, 3: 3})), (.25, set_("t", n=3)), (.4, hl("t", line=2, dur=2.5)), (.55, add("pq", "tex", tex=r"\varphi(p\cdot q)=(p-1)(q-1)", x=800, y=845, size=84, align="center", color="cyan")), (.9, pip("nod")), gap=.9)

# ---- worked example
V.line("Exam question: phi of seventy-five. First step, always: split it into primes. Three times five squared.",
       r"First *split into primes*: $75=3\cdot 5^2$",
       (0, clear()), (.1, add("w", "steps", lines=[r"\varphi(75)&=\varphi(3\cdot 5^2)", r"&=\varphi(3)\cdot \varphi(5^2)", r"&=(3-1)\cdot (25-5)", r"&=2\cdot 20={\color{green}{40}}"], n=1, x=520, y=340, size=96, lh=.42)), (.15, pip("write")), head=("Exam question", "Find $\\varphi(75)$"))
V.line("Three and twenty-five share no divisor, so you may multiply their phis, just like before.",
       r"$\gcd(3,25)=1$, so *multiply the parts*.",
       (0, hl("w", line=0, dur=2)), (.45, set_("w", n=2)), (.7, hl("w", line=1, dur=2)))
V.line("Three is prime: two. Twenty-five is a prime power: twenty-five minus five, twenty. Two times twenty is forty.",
       r"$2\cdot 20=$ *40*",
       (.1, set_("w", n=3)), (.8, set_("w", n=4)), (.85, hl("w", line=3, dur=2.5)), (.9, pip("nod")), gap=.9)

# ---- trap, takeaway
V.line("The trap: phi of twenty-five is not four times four. That rule needs two different primes. Twenty-five is five twice.",
       r"The trap: $(p-1)(q-1)$ needs two *different* primes.",
       (0, clear()), (.1, add("b", "tex", tex=r"\varphi(25)=4\cdot 4=16", x=960, y=420, size=116, align="center")), (.3, pip("worried")), (.35, cross("b")), (.7, add("b2", "tex", tex=r"\varphi(25)=25-5={\color{green}{20}}", x=960, y=640, size=116, align="center")),
       head=("Watch out", "Same prime twice", 4), gap=.9)
V.line("So: split into primes, use one rule for each prime power, then multiply.",
       r"*Split into primes*, one rule per prime power, *multiply*.",
       (0, clear()), (.1, add("z", "steps", lines=[r"\varphi(p)&=p-1", r"\varphi(p^k)&=p^k-p^{k-1}", r"\varphi(p\cdot q)&=(p-1)(q-1)"], n=1, x=400, y=370, size=108, lh=.5)), (.4, set_("z", n=2)), (.75, set_("z", n=3)), (.85, pip("cheer")), head=("Remember", "Count what stays", 3))

V.notes(understand="φ(n) counts the numbers from 1 to n that share no divisor with n except 1. These are exactly the numbers with an inverse mod n, so φ(n) is the size of Zₙ×. You find it by crossing out the multiples of each prime in n.",
        remember=["φ(p) = p − 1 and φ(pᵏ) = pᵏ − pᵏ⁻¹.",
                  "If a and b share no divisor except 1: φ(a·b) = φ(a)·φ(b). So φ(pq) = (p − 1)(q − 1) for two different primes.",
                  "First split n into primes, then multiply the φ of each prime power."],
        trap="Using (p − 1)(q − 1) when the prime appears twice. φ(25) = 25 − 5 = 20, not 4·4 = 16.",
        check=("Find φ(63) and φ(100).", "63 = 3²·7: φ = (9 − 3)·6 = **36**. 100 = 2²·5²: φ = (4 − 2)·(25 − 5) = **40**."))
V.save()
