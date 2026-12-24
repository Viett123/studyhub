from dsl import *
V = Video("algebra-T5b", topic="T5", title="A full RSA exam question", part="Part 2 of 2", next="Next: groups", poster=13)

# ---- the question
V.line("This is question ten of the 2020 final. RSA with n equals ninety-one, and four things to find.",
       r"2020 final, question 10: RSA with *$n=91$*",
       (.05, add("n", "tex", tex=r"n=91", x=870, y=360, size=120, align="center")), (.72, add("q1", "text", text=r"1.  $\varphi(n)$", x=330, y=510, size=60)), (.8, add("q2", "text", text=r"2.  $e$: the second smallest valid one", x=330, y=600, size=60)),
       (.87, add("q3", "text", text=r"3.  encrypt $x=87$", x=330, y=690, size=60)), (.94, add("q4", "text", text=r"4.  the private $d$", x=330, y=780, size=60)), (.1, pip("wave")),
       head=("The question", "Every line you have to write"), gap=.9)

# ---- 1. phi
V.line("First, split n into two primes. Two, three and five don't divide ninety-one. Seven does: seven times thirteen.",
       r"Split $n$ into *two primes*: try 2, 3, 5, 7.",
       (0, clear()), (.1, add("a", "steps", lines=[r"n&=91=7\cdot 13", r"\varphi(91)&=(7-1)(13-1)", r"&=6\cdot 12=72"], n=0, x=430, y=440, size=100)), (.72, set_("a", n=1)), (.1, pip("write")),
       head=("Part 1", "Find phi of n"))
V.line("Phi is each prime minus one, multiplied. Six times twelve is seventy-two.",
       r"$\varphi(n)=(p-1)(q-1)=$ *72*",
       (.1, set_("a", n=2)), (.6, set_("a", n=3)), (.85, hl("a", line=2, dur=1.5)), gap=.9)

# ---- 2. e
V.line("Next, e. It must share no factor with phi, or it has no inverse, and nobody could decrypt.",
       r"$e$ needs an inverse, so *$\gcd(e,\varphi(n))=1$*.",
       (0, clear()), (.25, add("g", "tex", tex=r"\gcd(e,72)=1", x=870, y=380, size=100, align="center")), head=("Part 2", "Find a valid e"))
V.line("Seventy-two is built from twos and threes. So two, three, four and six are out. Five works. Seven works.",
       r"$72=2^3\cdot 3^2$: no 2s, no 3s in $e$",
       (.05, add("f", "tex", tex=r"72=2^3\cdot 3^2", x=870, y=510, size=84, align="center")), (.3, add("t", "tiles", cells=list("234567"), x=870, y=590, cell=140, align="center")),
       (.45, set_("t", mark={0: 4})), (.51, set_("t", mark={1: 4})), (.57, set_("t", mark={2: 4})), (.63, set_("t", mark={4: 4})), (.78, set_("t", mark={3: 3})), (.92, set_("t", mark={5: 3})))
V.line("Smallest is five, second smallest is seven. So e is seven.",
       r"Smallest: 5. Second smallest: *$e=7$*.",
       (.1, hl("t", cells=[3], dur=1)), (.45, hl("t", cells=[5], dur=2)), (.7, add("e", "tex", tex=r"\gcd(7,72)=1\;\Rightarrow\; e=7", x=870, y=840, size=84, align="center", color="cyan")), (.9, pip("nod")), gap=.8)
V.line("Here's the trap. Seven divides ninety-one. Doesn't matter! You test e against phi, never against n.",
       r"The trap: test $e$ against *$\varphi(n)$*, never against $n$.",
       (0, clear()), (.12, add("b", "tex", tex=r"\gcd(7,91)=7", x=870, y=470, size=110, align="center")), (.2, pip("worried")), (.45, cross("b")), (.62, add("ok", "tex", tex=r"\gcd(7,72)=1", x=870, y=660, size=110, align="center", color="cyan")),
       (.75, add("yes", "mark", kind="yes", x=1330, y=625, size=90)), head=("Watch out", "Compare e with phi, not with n", 4), gap=1)

# ---- 3. encrypt
V.line("Now encrypt eighty-seven: raise it to the power e, that's seven, mod ninety-one. Eighty-seven is four below ninety-one, so use minus four. Much smaller.",
       r"$87=91-4$, so use *$-4$*.",
       (0, clear()), (.12, add("c", "steps", lines=[r"c&=87^7\equiv(-4)^7 \pmod{91}", r"(-4)^2&=16", r"(-4)^4&=16^2=256\equiv 256-182=74\equiv -17", r"(-4)^7&=(-4)^4\cdot(-4)^2\cdot(-4)", r"&\equiv(-17)\cdot 16\cdot(-4)=1088", r"&=1088-11\cdot 91=87"], n=1, x=230, y=320, size=70)),
       (.8, hl("c", line=0, dur=2)), (.45, pip("think")), head=("Part 3", "Encrypt x = 87"))
V.line("Square it: sixteen. Square again: two hundred fifty-six. Take away two times ninety-one, that's seventy-four, or minus seventeen.",
       r"Square, *reduce*, square, *reduce*.",
       (.05, set_("c", n=2)), (.3, set_("c", n=3)), (.85, hl("c", line=2, dur=1.5)))
V.line("Seven is four plus two plus one, so multiply those three powers.",
       r"$7=4+2+1$: multiply the powers.",
       (.3, set_("c", n=4)))
V.line("That's one thousand eighty-eight. Take away eleven times ninety-one, and we get eighty-seven.",
       r"$1088-1001=$ *87*",
       (.05, set_("c", n=5)), (.45, set_("c", n=6)))
V.line("The same as the message! Here that's just a coincidence, not a mistake.",
       r"$c=87=x$: a *coincidence*, not a mistake",
       (.05, hl("c", line=5, dur=3)), (.2, pip("wow")), gap=.9)

# ---- 4. d
V.line("Last, d. It's the inverse of seven, mod seventy-two. So run Euclid on seventy-two and seven, until the remainder is one.",
       r"$d=7^{-1} \bmod 72$. *Euclid* until the remainder is 1.",
       (0, clear()), (.15, add("eu", "steps", lines=[r"d&=7^{-1} \bmod 72", r"72&=10\cdot 7+2", r"7&=3\cdot 2+1"], n=1, x=110, y=350, size=72)), (.62, set_("eu", n=2)), (.88, set_("eu", n=3)),
       head=("Part 4", "Find d with Euclid backwards"))
V.line("Now backwards. The last line says: one is seven, minus three times two.",
       r"Last line, turned around: $1=7-3\cdot 2$",
       (.2, hl("eu", line=2, dur=2)), (.45, add("ba", "steps", lines=[r"1&=7-3\cdot 2", r"&=7-3\cdot(72-10\cdot 7)", r"&=7-3\cdot 72+30\cdot 7", r"&=31\cdot 7-3\cdot 72", r"d&=31", r"7\cdot 31&=217=3\cdot 72+1"], n=1, x=820, y=350, size=72)))
V.line("The line above gives us the two: seventy-two minus ten sevens. Put that in.",
       r"Replace: *$2=72-10\cdot 7$*",
       (.05, hl("eu", line=1, dur=2.5)), (.75, set_("ba", n=2)))
V.line("Open the bracket. Minus three times minus ten is plus thirty. One seven and thirty sevens: thirty-one sevens.",
       r"$1+30=31$ sevens",
       (.1, set_("ba", n=3)), (.35, hl("ba", line=2, dur=2.5)), (.85, set_("ba", n=4)), (.1, pip("write")))
V.line("Seventy-two counts as zero here, so thirty-one times seven is one. That's the inverse: d is thirty-one.",
       r"$72\equiv 0$, so $31\cdot 7\equiv 1$ and *$d=31$*.",
       (.1, hl("ba", line=3, dur=2.5)), (.8, set_("ba", n=5)), (.92, pip("nod")))
V.line("Always check. Seven times thirty-one is two hundred seventeen: three seventy-twos, plus one.",
       r"Check: $7\cdot 31=217\equiv 1 \pmod{72}$",
       (.2, set_("ba", n=6)), (.9, pip("cheer")), gap=1)

# ---- bonus + takeaway
V.line("One more part asks: what if x shares a factor with n? Then c shares it too. Their gcd is p or q, so n is split, and the attacker finds d.",
       r"If $x$ shares a factor with $n$, a gcd reveals *$p$ or $q$*.",
       (0, clear()), *[(f, add(i, "box", x=x, y=490, w=330, h=150, value=v, size=60, **({"color": 4} if i == "z4" else {}))) for f, i, x, v in [(.42, "z1", 110, r"$\gcd(c,n)$"), (.6, "z2", 520, r"$p,\ q$"), (.75, "z3", 930, r"$\varphi(n)$"), (.9, "z4", 1340, r"$d$")]],
       *[(f, add(i, "arrow", **{"from": [x, 565], "to": [x + 62, 565]}, color="dim", width=7)) for f, i, x in [(.6, "y1", 449), (.75, "y2", 859), (.9, "y3", 1269)]],
       (.9, pip("worried")), head=("Last part", "A dangerous message"), gap=.8)
V.line("So write it in this order: split n, phi, e against phi, power mod n, then d mod phi, and check.",
       r"*Split, phi, e, power, d, check.* Always this order.",
       (0, clear()), (.12, add("r", "steps", lines=[r"n&=p\cdot q", r"\varphi(n)&=(p-1)(q-1)", r"\gcd(e,\varphi(n))&=1", r"c&=x^e \bmod n", r"e\cdot d&\equiv 1 \pmod{\varphi(n)}"], n=1, x=430, y=330, size=84)),
       (.33, set_("r", n=2)), (.45, set_("r", n=3)), (.62, set_("r", n=4)), (.76, set_("r", n=5)), (.95, pip("cheer")), head=("Remember", "Same five lines every time", 3))

V.notes(understand="Every RSA question is the same chain. Split n to get φ(n), test e against φ(n), work out messages mod n, and find d by running Euclid backwards on φ(n) and e.",
        remember=["φ(n) = (p − 1)(q − 1), and e is valid when gcd(e, φ(n)) = 1.",
                  "Powers by hand: use a small negative number if you can, square, and reduce mod n every time.",
                  "d: Euclid on φ(n) and e, then backwards. If the number in front of e is negative, add φ(n). Check e·d ≡ 1."],
        trap="Testing gcd(e, n) instead of gcd(e, φ(n)). For n = 91, e = 7 is valid although 7 divides 91.",
        check=("RSA with n = 55 and e = 3. Find φ(n), show that e is valid, encrypt m = 8, and find d.", "55 = 5·11, φ = 4·10 = 40. gcd(3, 40) = 1, so e is valid. c = 8³ = 512 = 9·55 + 17, so c = 17. 40 = 13·3 + 1 gives 1 = 40 − 13·3, so d = −13 + 40 = 27. Check: 3·27 = 81 = 2·40 + 1 ✓."))
V.save()
