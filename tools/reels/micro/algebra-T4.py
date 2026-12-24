from dsl import *
V = Video("algebra-T4", topic="T4", title="Caesar and multiplicative ciphers", next="Next: RSA", poster=9)

# ---- hook: a secret message, solved by undoing
V.line("This secret message is from the 2022 exam. Every letter was moved three places to the right.",
       r"From the 2022 exam: every letter was moved *3 to the right*.",
       (.05, add("w1", "tiles", cells=list("FRGH"), x=205, y=290, cell=128)), (.25, add("w2", "tiles", cells=list("PRQNHB"), x=845, y=290, cell=128)),
       (.1, pip("wave")), (.8, pip("think")),
       head=("The question", "How do you read a secret message?"))
V.line("To read it, undo the move. From F, walk three places back: E, D, C.",
       r"*Undo* the move: from F walk 3 back.",
       (.05, add("abc", "tiles", cells=list("ABCDEFGH"), under=[str(i) for i in range(8)], x=495, y=600, cell=106)),
       (.45, hl("w1", cells=[0], dur=3)), (.45, set_("abc", mark={5: 2})), (.68, hl("abc", cells=[4], dur=.8)), (.78, hl("abc", cells=[3], dur=.8)), (.9, set_("abc", mark={2: 3})))
V.line("Do that with every letter, and it says: code monkey.",
       r"Every letter 3 back: *CODE MONKEY*.",
       (.1, set_("w1", cells=list("CODE"))), (.4, set_("w2", cells=list("MONKEY"))),
       (.6, set_("w1", mark={i: 3 for i in range(4)})), (.7, set_("w2", mark={i: 3 for i in range(6)})), (.8, pip("cheer")), gap=.9)

# ---- Caesar on a clock
V.line("That is the Caesar cipher. Number the letters: A is zero, up to Z, which is twenty-five.",
       r"*Caesar cipher*: number the letters, A $=0$ up to Z $=25$.",
       (0, clear()), (.2, add("r", "ring", n=26, r=262, size=30, labels=list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"), at=0, label="mod 26", x=500, y=575)),
       (.55, hl("r", nums=[0], dur=2)), (.85, hl("r", nums=[25], dur=2)),
       head=("Cipher 1: Caesar", "Shift, and shift back"))
V.line("After Z you start again at A. So the letters sit on a clock with twenty-six places. That's mod twenty-six.",
       r"After Z comes A again: a *clock with 26 places*.",
       (.05, set_("r", at=25)), (.15, set_("r", step=1)), (.6, hl("r", nums=list(range(26)), dur=1.6)))
V.line("With m for the message letter and k for the key: to encrypt, add k. To decrypt, take k away.",
       r"$m$ = message, $k$ = key, $c$ = secret letter",
       (.45, add("e", "text", text="encrypt", x=1000, y=400, size=48, color="dim")), (.52, add("et", "tex", tex=r"c=(m+k)\bmod 26", x=1000, y=480, size=84)),
       (.72, add("d", "text", text="decrypt", x=1000, y=610, size=48, color="dim")), (.78, add("dt", "tex", tex=r"m=(c-k)\bmod 26", x=1000, y=690, size=84)), (.95, pip("nod")), gap=.9)

# ---- multiplying: how do you undo it
V.line("Second cipher: multiply by the key instead. Now, how do you undo times seven on a clock?",
       r"Now *multiply* by the key. How do you undo $\times 7$ on a clock?",
       (0, clear()), (.15, add("c", "tex", tex=r"c=m\cdot k \bmod n", x=870, y=420, size=110, align="center")), (.75, pip("think", say="?")),
       (.6, hl("c", dur=2)), head=("Cipher 2: multiply", "Undo it with the inverse"))
V.line("You can't divide here, there are only whole numbers. But you can multiply by the inverse: the number that turns the key into one.",
       r"No division. Multiply by the *inverse* $k^{-1}$: it turns $k$ into 1.",
       (.55, add("i", "tex", tex=r"k\cdot k^{-1}\equiv 1 \pmod n", x=870, y=590, size=92, align="center")),
       (.85, add("dd", "tex", tex=r"m=c\cdot k^{-1}\bmod n", x=870, y=760, size=92, align="center", color="cyan")), gap=.9)

# ---- which keys work
V.line("The exam used n equals sixty. Is two a good key? Try it on five, and on thirty-five.",
       r"$n=60$. Is key $k=2$ any good? Try $5$ and $35$.",
       (0, clear()), (.3, add("mp", "map", left=["5", "35"], right=["10"], labels=["message", "secret"], pairs=[], x=200, y=340, w=700, h=440, size=64)),
       (.6, hl("mp", left=0)), (.85, hl("mp", left=1)), head=("The key", "Which keys can be undone?"))
V.line("Five times two is ten. Thirty-five times two is seventy, and that is ten again. Two messages, one secret!",
       r"$5\cdot 2=10$ and $35\cdot 2=70\equiv 10$. *Same secret!*",
       (.12, set_("mp", addPair=[0, 0])), (.12, add("s1", "tex", tex=r"5\cdot 2=10", x=1050, y=440, size=76)),
       (.4, add("s2", "tex", tex=r"35\cdot 2=70\equiv 10", x=1050, y=570, size=76)), (.6, set_("mp", addPair=[1, 0])), (.75, pip("worried")), (.8, hl("mp", right=0, dur=2)))
V.line("Nobody can undo that. It happens because two and sixty share a factor. So the rule is: the gcd of key and n must be one.",
       r"2 and 60 share a factor. Rule: *$\gcd(k,n)=1$*.",
       (.3, add("s3", "tex", tex=r"\gcd(2,60)=2", x=1050, y=700, size=76)), (.45, cross("s3")), (.7, rm("s1", "s2", "s3")), (.75, add("g", "tex", tex=r"\gcd(k,n)=1", x=1050, y=590, size=100, color="cyan")), gap=1)

# ---- exam question
V.line("Now the exam question. Find the smallest valid key for sixty. Two, three, four, five and six all share a factor with sixty.",
       r"*Smallest valid key* $k>1$ for $n=60=2^2\cdot 3\cdot 5$",
       (0, clear()), (.12, add("t", "tiles", cells=list("234567"), x=870, y=420, cell=150, align="center")),
       *[(.42 + i * .07, set_("t", mark={i: 4})) for i in range(5)], (.2, pip("write")), head=("2022 exam: n = 60", "Step 1: the key"))
V.line("Seven doesn't. So the key is seven.",
       r"$\gcd(7,60)=1$, so *$k=7$*.",
       (.1, set_("t", mark={5: 3})), (.35, add("k", "tex", tex=r"\gcd(7,60)=1\;\Rightarrow\; k=7", x=870, y=730, size=92, align="center")), (.9, pip("nod")))
V.line("Next, its inverse. Euclid backwards writes one as two times sixty, minus seventeen times seven.",
       r"Euclid backwards: $1=2\cdot 60-17\cdot 7$",
       (0, clear()), (.35, add("st", "steps", lines=[[r"1&=2\cdot 60-17\cdot 7", "$120-119$"], r"7^{-1}&\equiv -17\equiv -17+60=43", r"7\cdot 43&=301=5\cdot 60+1"], n=1, x=330, y=400, size=84)),
       head=("2022 exam: n = 60", "Step 2: the inverse"))
V.line("Sixty counts as zero, so seven's inverse is minus seventeen. Add sixty: forty-three.",
       r"$60\equiv 0$, so $7^{-1}\equiv -17\equiv$ *43*.", (.1, hl("st", line=0, dur=2)), (.45, set_("st", n=2)))
V.line("Check it: seven times forty-three is three hundred one, which is five sixties plus one. Good.",
       r"Check: $7\cdot 43=301\equiv 1$",
       (.15, set_("st", n=3)), (.9, pip("nod", say="OK")))
V.line("Last step: decrypt thirty-nine. Multiply it by the inverse, forty-three.",
       r"Decrypt $39$: multiply by the inverse *43*.",
       (0, clear()), (.35, add("x", "steps", lines=[r"m&=39\cdot 43 \bmod 60", [r"&=1677-1620", r"$1620=27\cdot 60$"], r"&=57", [r"57\cdot 7&=399\equiv 39", "check"]], n=1, x=330, y=370, size=88)),
       head=("2022 exam: n = 60", "Step 3: decrypt 39"))
V.line("That's one thousand six hundred seventy-seven. Take away twenty-seven sixties, and fifty-seven is left.",
       r"$39\cdot 43=1677$. Take away $27\cdot 60=1620$: *57*.",
       (.3, set_("x", n=2)), (.75, set_("x", n=3)), (.8, hl("x", line=2, dur=2)))
V.line("And check by encrypting again: fifty-seven times seven gives thirty-nine back.",
       r"Encrypt again: $57\cdot 7=399\equiv 39$",
       (.2, set_("x", n=4)), (.8, pip("cheer")), gap=1)

# ---- transposition, trap + takeaway
V.line("One more name: a transposition only shuffles the positions. You undo it by shuffling back.",
       r"*Transposition*: same letters, new positions. Undo it by shuffling back.",
       (0, clear()), (.1, add("a1", "tiles", cells=list("LIN"), x=240, y=480, cell=160, mark={0: 0, 1: 2, 2: 3})), (.4, add("ar", "arrow", **{"from": [800, 560], "to": [960, 560]}, color="cyan", width=8)),
       (.5, add("a2", "tiles", cells=list("INL"), x=1010, y=480, cell=160, mark={0: 2, 1: 3, 2: 0})), (.8, pulse("ar")), head=("One more name", "Transposition: shuffle the places"))
V.line("The trap: thirty-nine divided by seven. On a clock you never divide. You multiply by the inverse.",
       r"The trap: never divide. *Multiply by the inverse*.",
       (0, clear()), (.12, add("bad", "tex", tex=r"39 : 7", x=480, y=570, size=130, align="center")), (.25, pip("worried")), (.42, cross("bad")),
       (.72, add("good", "tex", tex=r"39\cdot 7^{-1}", x=1180, y=570, size=130, align="center", color="cyan")), head=("Watch out", "No dividing on a clock", 4))
V.line("So: decrypting means undoing the key. Shift back for Caesar. Times the inverse for multiplying, and that needs gcd one.",
       r"*Undo the key*: shift back, or times the inverse.",
       (0, clear()), (.28, add("tb", "table", rows=[["cipher", "encrypt", "decrypt"], ["Caesar", "$m+k$", "$c-k$"], ["multiply", r"$m\cdot k$", r"$c\cdot k^{-1}$"]], n=1, x=310, y=310, size=60, rowh=130, colw=[380, 370, 370])),
       (.32, set_("tb", n=2)), (.55, set_("tb", n=3)), (.85, add("gg", "tex", tex=r"\gcd(k,n)=1", x=870, y=810, size=76, align="center", color="cyan")), (.9, pip("cheer")), head=("Remember", "Decrypt = undo the key", 3))

V.notes(understand="A cipher is only useful if it can be undone. A shift is undone by shifting back; a multiplication mod n is undone by the inverse of the key, and that inverse exists only when the key shares no factor with n.",
        remember=["**Caesar:** c = (m + k) mod 26, m = (c − k) mod 26, with A = 0, …, Z = 25.",
                  "**Multiplicative:** c = m·k mod n, m = c·k⁻¹ mod n. Valid key: gcd(k, n) = 1. Get k⁻¹ from Euclid backwards.",
                  "**Transposition** changes no letters, it only reorders them inside each block. Undo it with the inverse permutation."],
        trap="Dividing the secret number by the key. In Zₙ you multiply by k⁻¹, and you check with k·k⁻¹ ≡ 1.",
        check=("Multiplicative cipher mod 30: find the smallest valid key k > 1, its inverse, and decrypt c = 19.", "30 = 2·3·5, so 2, 3, 4, 5, 6 fail and k = 7. 7·13 = 91 = 3·30 + 1, so 7⁻¹ = 13. m = 19·13 = 247 = 8·30 + 7, so m = 7. Check: 7·7 = 49 ≡ 19 ✓."))
V.save()
