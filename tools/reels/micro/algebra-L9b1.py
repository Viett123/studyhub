from dsl import *
V = Video("algebra-L9b1", topic="L9b", title="Direct proof and contraposition", part="Part 1 of 2", next="Next: proof by contradiction", poster=10)
X = 150

# ---- hook
V.line("Prove this: the product of two odd integers is odd. Three times five is fifteen. Seven times nine is sixty-three.",
       r"Prove: *odd times odd is odd*.",
       (.05, add("c", "text", text="The product of two odd integers is odd.", x=960, y=370, size=72, align="center")), (.1, pip("wave")),
       (.5, add("e1", "tex", tex=r"3\cdot 5=15", x=600, y=570, size=100, align="center")), (.78, add("e2", "tex", tex=r"7\cdot 9=63", x=1320, y=570, size=100, align="center")),
       head=("The question", "How do you start a proof?"))
V.line("Looks right. But two examples are not a proof. There are infinitely many odd numbers.",
       r"Examples are *not a proof*: there are infinitely many odd numbers.",
       (.3, set_("e1", fade=.35)), (.35, set_("e2", fade=.35)), (.4, add("np", "text", text="examples, not a proof", x=960, y=750, size=68, align="center", color=4)), (.4, pip("worried")), gap=.9)

# ---- idea
V.line("Every claim like this says: if p, then q. If both numbers are odd, then the product is odd.",
       r"Every such claim is *if $p$, then $q$*.",
       (0, clear()), (.2, add("p", "box", x=150, y=430, w=420, h=190, value="both odd", size=64, color=0)), (.2, add("pl", "tex", tex="p", x=360, y=395, size=100, align="center", color=0)), (.6, add("ql", "tex", tex="q", x=1500, y=395, size=100, align="center", color=3)), (.6, add("q", "box", x=1290, y=430, w=420, h=190, value="product odd", size=60, color=3)),
       (.75, add("ar", "arrow", **{"from": [600, 525], "to": [1260, 525]}, color="cyan", width=8)),
       head=("The idea", "A bridge from p to q"))
V.line("This can only fail if p is true and q is false. So assume p, and show that q must follow.",
       r"*Assume $p$*, then show that *$q$ must follow*.",
       (.5, hl("p", dur=2)), (.8, hl("q", dur=2)), (.8, pulse("ar")), (.9, pip("nod")))
V.line("And the bridge between them? It's the definition. Write out what the word odd really means.",
       r"The bridge is the *definition* of the words.",
       (.3, add("d", "text", text="definition", x=930, y=490, size=60, color="cyan", align="center")), (.6, pip("point", look=[900, 480])), gap=.9)

# ---- direct proof
V.line("So line one is always the same: assume p. Let m and n be odd integers.",
       r"Line 1: *assume $p$*.",
       (0, clear()), (.6, add("l1", "text", text="Let $m$ and $n$ be odd integers.", x=X, y=320, size=62)), (.55, pip("write")),
       head=("Direct proof", "Assume, unfold, reach the goal"))
V.line("Line two: unfold the definition. Odd means two times something, plus one.",
       r"Line 2: *unfold the definition*. Odd $=2\cdot$ integer $+\,1$.",
       (.2, add("l2", "text", text="Then $m=2a+1$ and $n=2b+1$ with integers $a,b$.", x=X, y=430, size=62)), (.6, hl("l2", dur=2.5)))
V.line("Why two letters? Because m and n can be different numbers.",
       r"Two letters $a,b$: *$m$ and $n$ can differ*.",
       (.1, pip("think")), (.4, hl("l2", dur=2.5)))
V.line("Line three: multiply, because the claim is about the product. Each term times each term.",
       r"Line 3: the claim is about $mn$, so *multiply*.",
       (.15, add("l3", "steps", lines=[r"mn&=(2a+1)(2b+1)", r"&=4ab+2a+2b+1", r"&=2(2ab+a+b)+1"], n=1, x=X, y=550, size=66)), (.7, set_("l3", n=2)))
V.line("We want to see odd again, so we need two times something, plus one. Pull out the two.",
       r"Aim for *2 · something + 1*: pull out the 2.",
       (.2, pip("think")), (.75, set_("l3", n=3)), (.9, hl("l3", line=2, dur=2.5)))
V.line("The bracket is an integer, so m n is odd. That is q. Proof finished.",
       r"The bracket is an integer, so *$mn$ is odd*. $\square$",
       (.1, add("l4", "text", text=r"$2ab+a+b$ is an integer, so $mn$ is odd. $\blacksquare$", x=X, y=850, size=62)), (.6, hl("l4", color=3, dur=2.5)), (.75, pip("cheer")), gap=1.0)

# ---- contraposition
V.line("Next claim: if n squared is even, then n is even. Start directly: n squared is two k.",
       r"Claim: *$n^2$ even $\Rightarrow$ $n$ even*. Direct start: $n^2=2k$.",
       (0, clear()), (.15, add("k", "text", text=r"If $n^2$ is even, then $n$ is even.", x=960, y=370, size=72, align="center")), (.72, add("s", "tex", tex=r"n^2=2k\;\Rightarrow\; n=\sqrt{2k}\;\;?", x=960, y=570, size=92, align="center")),
       head=("When it gets stuck", "Flip the claim", 2))
V.line("Now n is the square root of two k. Is that even? You can't see it. We're stuck.",
       r"$n=\sqrt{2k}$: even or odd? *Stuck.*",
       (.1, hl("s", color=4, dur=3)), (.6, pip("worried")))
V.line("So flip it. Rain makes the road wet. The road is dry, so it didn't rain. Same rule, read backwards.",
       r"Rain $\to$ wet road. *Not wet*, so *no rain*. Same rule.",
       (0, rm("s")), (.15, add("f1", "tex", tex=r"p\to q", x=560, y=580, size=110, align="center")), (.55, add("f2", "tex", tex=r"\equiv", x=960, y=580, size=110, align="center", color="cyan")), (.6, add("f3", "tex", tex=r"\neg q\to\neg p", x=1360, y=580, size=110, align="center", color="cyan")), (.9, pip("nod")))
V.line("That's the contrapositive: not q implies not p. For us: if n is odd, then n squared is odd. Say that first.",
       r"The *contrapositive*: $n$ odd $\Rightarrow$ $n^2$ odd.",
       (0, clear()), (.35, add("g1", "text", text=r"We prove the contrapositive:", x=X, y=320, size=62)), (.5, add("g2", "text", text=r"if $n$ is odd, then $n^2$ is odd.", x=X, y=410, size=62, color="cyan")), (.8, pip("write")),
       head=("Contrapositive proof", "Assume not q, reach not p", 2))
V.line("Now the same recipe. Assume n is odd: two k plus one. Square it. Then pull out the two.",
       r"Same recipe: *assume, unfold, compute*.",
       (.3, add("g3", "text", text=r"Let $n$ be odd: $n=2k+1$ with an integer $k$.", x=X, y=520, size=62)), (.65, add("g4", "steps", lines=[r"n^2&=4k^2+4k+1", r"&=2(2k^2+2k)+1"], n=1, x=X, y=630, size=66)), (.9, set_("g4", n=2)))
V.line("So n squared is odd. Then finish with the claim itself.",
       r"$n^2$ is odd. Finish with *the original claim*.",
       (.05, hl("g4", line=1, color=3, dur=2)), (.45, add("g5", "text", text=r"So $n^2$ is odd. Hence: $n^2$ even $\Rightarrow$ $n$ even. $\blacksquare$", x=X, y=850, size=60)), (.7, pip("cheer")), gap=1.0)

# ---- trap, takeaway
V.line("The trap: proving n even gives n squared even. That's q implies p, a different claim.",
       r"The trap: proving *$q\to p$*. That is a different claim.",
       (0, clear()), (.15, add("t1", "tex", tex=r"q\to p", x=500, y=540, size=130, align="center", color=4)), (.6, cross("t1")), (.5, pip("worried")), (.8, add("t2", "tex", tex=r"\neg q\to\neg p", x=1250, y=540, size=130, align="center", color=3)),
       head=("Watch out", "Swap and negate, both", 4), gap=.9)
V.line("Remember: assume p, unfold the definition, compute, reach q. If p is hard to use, assume not q and reach not p.",
       r"*Assume, unfold, reach.* Stuck? Start from *$\neg q$*.",
       (0, clear()), (.08, add("r1", "text", text="1.  assume $p$", x=300, y=350, size=68)), (.2, add("r2", "text", text="2.  unfold the definition", x=300, y=470, size=68)), (.35, add("r3", "text", text="3.  compute until you see $q$", x=300, y=590, size=68)),
       (.62, add("r4", "text", text=r"stuck?  assume $\neg q$, reach $\neg p$", x=300, y=750, size=68, color="cyan")), (.85, pip("cheer")), head=("Remember", "The recipe", 3))

V.notes(understand="A proof of “if p then q” starts by assuming p, writes out what the words mean, and calculates until q appears. The contrapositive ¬q → ¬p says exactly the same thing, so you may prove that instead.",
        remember=["Even: n = 2k. Odd: n = 2k + 1 (k an integer). Use a new letter for each new number.",
                  "Direct: assume p, unfold, reach q. Contrapositive: write “We prove the contrapositive”, assume ¬q, reach ¬p.",
                  "Flip when the conclusion is easier to start from, for example when p talks about n² and q about n."],
        trap="Proving q → p (the converse) instead. The contrapositive swaps **and** negates both parts.",
        check=("Prove: if 3n + 2 is odd, then n is odd (n an integer).", "We prove the contrapositive: if n is even, then 3n + 2 is even. Let n = 2k. Then 3n + 2 = 6k + 2 = 2(3k + 1), and 3k + 1 is an integer, so 3n + 2 is even. ∎"))
V.save()
