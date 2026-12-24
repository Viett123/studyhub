from dsl import *
V = Video("algebra-L11", topic="L11", title="Order and negation of quantifiers", next="Next: sets", poster=3)

# ---- hook
V.line("Everyone has a mother. There is one mother that everyone has. Same words, but very different claims.",
       r"Everyone has a mother. *One mother* that everyone has?",
       (0, add("s1", "text", text="Everyone has a mother.", x=960, y=430, size=80, align="center")), (.05, pip("wave")), (.28, add("s2", "text", text="One mother is everyone's mother.", x=960, y=600, size=80, align="center", color=2)), (.75, pip("think")),
       head=("The question", "Does the order matter?"))

# ---- picture
V.line("Draw it. For all x, there exists y: pick a person x first, then find a mother y for that person.",
       r"*$\forall x\,\exists y$*: first $x$, then a $y$ *for that $x$*.",
       (0, clear()), (.1, add("m1", "map", left=["An", "Ben", "Chi"], right=["Mai", "Lan", "Hoa"], labels=["person $x$", "mother $y$"], pairs=[], x=150, y=420, w=640, h=400)), (.2, add("h1", "text", text=r"$\forall x\,\exists y$", x=470, y=310, size=76, align="center", color=0)),
       (.55, hl("m1", left=0)), (.75, set_("m1", addPair=[0, 0])), head=("The idea", "Who is chosen first?"))
V.line("The next person may get a different mother. So y may depend on x.",
       r"Another $x$, another $y$: *$y$ may depend on $x$*.",
       (.1, set_("m1", addPair=[1, 1])), (.35, set_("m1", addPair=[2, 2])), (.7, pip("nod")))
V.line("Now swap. There exists y, for all x: you fix one mother first, and she must work for everybody.",
       r"*$\exists y\,\forall x$*: *one $y$* must work for every $x$.",
       (.05, add("m2", "map", left=["An", "Ben", "Chi"], right=["Mai", "Lan", "Hoa"], labels=["person $x$", "mother $y$"], pairs=[], x=960, y=420, w=640, h=400)), (.12, add("h2", "text", text=r"$\exists y\,\forall x$", x=1280, y=310, size=76, align="center", color=2)),
       (.5, hl("m2", right=1, color=2)), (.7, set_("m2", addPair=[0, 1])), (.8, set_("m2", addPair=[1, 1])), (.9, set_("m2", addPair=[2, 1])), gap=.9)

# ---- numbers
V.line("Same thing with natural numbers. For all x there exists y with y bigger than x. True?",
       r"Natural numbers: *$\forall x\,\exists y\;(y>x)$*",
       (0, clear()), (.3, add("a", "tex", tex=r"\forall x\,\exists y\;(y>x)", x=200, y=400, size=96)), (.9, pip("think")),
       head=("With numbers", "Bigger than what?"))
V.line("Yes. You give me x, and I answer with x plus one. That's always bigger.",
       r"*T*: take $y=x+1$.",
       (.35, add("a1", "text", text=r"T:  take $y=x+1$", x=970, y=400, size=64, color=3)), (.7, pip("nod")))
V.line("Now swap. One y that is bigger than every x.",
       r"Swapped: *$\exists y\,\forall x\;(y>x)$*",
       (.1, add("b", "tex", tex=r"\exists y\,\forall x\;(y>x)", x=200, y=620, size=96)))
V.line("That fails. x runs over all numbers, so it also hits y itself. And y is not bigger than y.",
       r"*F*: take $x=y$, then $y>y$ is false.",
       (.05, add("b1", "text", text=r"F:  take $x=y$,  $y>y$ is false", x=970, y=620, size=64, color=4)), (.4, pip("point", look=[1200, 620])), gap=.9)

# ---- negation
V.line("Next: how do you say not? Every bird can fly. Is the opposite: no bird can fly? No, that says far too much.",
       r"Negate: *every bird can fly*.",
       (0, clear()), (.2, add("n1", "text", text="Every bird can fly.", x=960, y=350, size=80, align="center")), (.45, add("n2", "text", text="No bird can fly.", x=960, y=520, size=80, align="center", color=4)), (.75, cross("n2")), (.75, pip("worried")),
       head=("Negation", "What breaks the claim?"))
V.line("One bird that can't fly is enough. So not for all becomes: there exists one that doesn't.",
       r"With $f(x)$ = “$x$ can fly”: *$\neg\forall$ becomes $\exists\neg$*. One bird is enough.",
       (.05, add("n3", "text", text="Some bird cannot fly.", x=960, y=680, size=80, align="center", color=3)), (.55, add("n4", "tex", tex=r"\neg\forall x\,f(x)\;\equiv\;\exists x\,\neg f(x)", x=960, y=830, size=80, align="center", color="cyan")), (.9, pip("nod")), gap=.8)
V.line("The other way too. Not, there exists one, means: for all of them, not.",
       r"And *$\neg\exists$ becomes $\forall\neg$*.",
       (0, clear("n4")), (0, move("n4", y=460)), (.25, add("n5", "tex", tex=r"\neg\exists x\,f(x)\;\equiv\;\forall x\,\neg f(x)", x=960, y=640, size=80, align="center", color="cyan")), gap=.9)

# ---- worked example
V.line("Exam style, with integers. Negate: for all x there exists y with y bigger than x squared.",
       r"Negate *$\forall x\,\exists y\;(y>x^2)$*.",
       (0, clear()), (.2, add("w", "steps", lines=[r"\neg\,&\forall x\,\exists y\;(y>x^2)", r"\equiv\;&\exists x\,\neg\exists y\;(y>x^2)", r"\equiv\;&\exists x\,\forall y\;\neg(y>x^2)", r"\equiv\;&\exists x\,\forall y\;(y\le x^2)"], n=1, x=430, y=370, size=92)), (.1, pip("write")), (.6, hl("w", line=0, dur=2.5)),
       head=("Exam style", "Push the not inside"))
V.line("For all and there exists are called quantifiers. Push the not to the right, past one at a time. It passes for all, which flips to exists.",
       r"*Quantifiers*: $\forall$ and $\exists$. Past $\forall$: it flips to *$\exists$*.",
       (.3, hl("w", line=0, dur=2)), (.75, set_("w", n=2)), (.82, hl("w", line=1, dur=2.5)))
V.line("It passes exists, which flips to for all. Now the not sits in front of the inside.",
       r"Past $\exists$: it flips to *$\forall$*.",
       (.1, set_("w", n=3)), (.2, hl("w", line=2, dur=2.5)), (.7, pip("point", look=[900, 660])))
V.line("Negate the inside. Not bigger means smaller or equal. Finished.",
       r"$\neg(y>x^2)$ is *$y\leq x^2$*.",
       (.3, set_("w", n=4)), (.45, hl("w", line=3, color=3, dur=3)), (.8, pip("cheer")), gap=1.0)

# ---- trap + takeaway
V.line("The trap: changing the order as well. The negation flips each symbol, but x stays first and y stays second.",
       r"The trap: *flip the symbols*, never the order.",
       (0, clear()), (.1, add("t1", "tex", tex=r"\forall y\,\exists x\;(y\le x^2)", x=960, y=430, size=104, align="center", color=4)), (.3, cross("t1")), (.35, pip("worried")), (.6, add("t2", "tex", tex=r"\exists x\,\forall y\;(y\le x^2)", x=960, y=640, size=104, align="center", color=3)),
       head=("Watch out", "Flip, don't reorder", 4), gap=.9)
V.line("Read quantifiers from left to right: what comes later may depend on what came before.",
       r"Left to right: *later may depend on earlier*.",
       (0, clear()), (.1, add("r1", "text", text="1.  read left to right: later *may depend* on earlier", x=200, y=420, size=64)), head=("Remember", "Order and negation", 3))
V.line("To negate, flip every quantifier, keep the order, and negate the end.",
       r"Negate: *flip each*, *keep the order*, *negate the end*.",
       (.1, add("r2", "text", text=r"2.  negate: flip each  $\forall\leftrightarrow\exists$,  keep the order,", x=200, y=570, size=64)), (.7, add("r3", "text", text="negate the end", x=282, y=670, size=64)), (.8, pip("cheer")))

V.notes(understand="In ∀x ∃y the y may be a different one for each x. In ∃y ∀x a single y has to work for every x, which is a much stronger claim.",
        remember=["¬∀x f(x) ≡ ∃x ¬f(x) and ¬∃x f(x) ≡ ∀x ¬f(x).",
                  "Several quantifiers: flip each one from left to right, keep the order, negate the inside.",
                  "Opposites: > and ≤, < and ≥, = and ≠. Also ¬(p → q) is p ∧ ¬q."],
        trap="The negation of “every bird can fly” is not “no bird can fly”. It is “some bird cannot fly”.",
        check=("Integers. Negate ∃x ∀y (x + y = 5). Which one is true, the statement or its negation?", "Negation: ∀x ∃y (x + y ≠ 5). The negation is true: for any x take y = 6 − x, then x + y = 6 ≠ 5. So the statement is false."))
V.save()
