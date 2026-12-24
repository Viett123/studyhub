from dsl import *
V = Video("algebra-L9", topic="L9", title="Is the argument valid?", next="Next: proofs", poster=8)

# ---- hook
V.line("If the exam is easy, you pass. You passed. So the exam was easy. Convinced?",
       r"Easy exam $\to$ pass. You passed. So it was *easy*?",
       (0, add("a1", "text", text="If the exam is easy, you pass.", x=200, y=370, size=72)), (.38, add("a2", "text", text="You passed.", x=200, y=490, size=72)),
       (.55, add("ln", "line", pts=[[200, 540], [1330, 540]], color="dim", width=5)), (.6, add("a3", "text", text="So the exam was easy.", x=200, y=640, size=72, color="cyan")), (.9, pip("think", say="?")),
       head=("The question", "Do you believe this argument?"))
V.line("Maybe the exam was hard, and you studied a lot. Then both sentences on top are true, but the last one is false.",
       r"Hard exam, but you studied: top *true*, bottom *false*.",
       (.1, pip("point", look=[1000, 400])), (.5, add("y1", "mark", kind="yes", x=1480, y=345, size=76)), (.58, add("y2", "mark", kind="yes", x=1480, y=465, size=76)), (.88, add("n3", "mark", kind="no", x=1480, y=615, size=76)))
V.line("The sentences on top are the premises. The last one is the conclusion.",
       r"Top: *premises*. Bottom: *conclusion*.",
       (.15, hl("a1", dur=2.5)), (.25, hl("a2", dur=2.5)), (.75, hl("a3", dur=2.5)))
V.line("An argument is valid if true premises force a true conclusion, in every row. This one doesn't. It's invalid.",
       r"*Valid*: true premises *force* a true conclusion, in every row.",
       (.7, cross("a3")), (.75, pip("nod")), gap=.9)

# ---- patterns
V.line("Take the rule p implies q. What can you do with it? Four things people try.",
       r"The rule *$p\to q$*. Four things people try:",
       (0, clear()), (.1, add("t", "table", rows=[[r"$p\to q$ and", "so", ""], [r"$p$", r"$q$", "modus ponens"], [r"$\neg q$", r"$\neg p$", "modus tollens"], [r"$q$", r"$p$", "fallacy"], [r"$\neg p$", r"$\neg q$", "fallacy"]], n=1, x=150, y=265, size=54, rowh=98, colw=[460, 460, 520])),
       head=("The patterns", "Two good moves, two bad ones"))
V.line("You know p. Then q follows. That's modus ponens, or direct proof in the lecture.",
       r"$p$, so $q$: *modus ponens* (lecture: direct proof).",
       (.1, set_("t", n=2)), (.4, hl("t", row=1, color=3, dur=3)), (.55, add("k0", "mark", kind="yes", x=1690, y=412, size=66)))
V.line("You know q is false. Then p can't be true, because p would have given you q. That's modus tollens, the contrapositive proof.",
       r"$\neg q$, so $\neg p$: *modus tollens* (contrapositive proof).",
       (.08, set_("t", n=3)), (.4, hl("t", row=2, color=3, dur=4)), (.55, add("k1", "mark", kind="yes", x=1690, y=510, size=66)), (.8, pip("nod")))
V.line("But knowing q tells you nothing about p. You can pass a hard exam too.",
       r"$q$ says *nothing* about $p$. A wrong step like this is a *fallacy*.",
       (.1, set_("t", n=4)), (.35, hl("t", row=3, color=4, dur=3)), (.55, add("k2", "mark", kind="no", x=1690, y=608, size=66)), (.6, pip("worried")))
V.line("And knowing not p tells you nothing about q. A hard exam doesn't mean you fail.",
       r"$\neg p$ says *nothing* about $q$.",
       (.1, set_("t", n=5)), (.4, hl("t", row=4, color=4, dur=3)), (.55, add("k3", "mark", kind="no", x=1690, y=706, size=66)), gap=.8)
V.line("One more good move: chain two rules. p gives q, q gives r, so p gives r. That's the syllogism.",
       r"Chain: $p\to q$, $q\to r$, so *$p\to r$* (syllogism).",
       (0, clear()), (.2, add("c1", "tex", tex=r"p\to q", x=560, y=430, size=120, align="center")), (.42, add("c2", "tex", tex=r"q\to r", x=1360, y=430, size=120, align="center")),
       (.6, add("c3", "tex", tex=r"p\to r", x=960, y=680, size=120, align="center", color=3)), (.62, add("ar1", "arrow", **{"from": [620, 480], "to": [830, 590]}, color="cyan", width=7)), (.62, add("ar2", "arrow", **{"from": [1300, 480], "to": [1090, 590]}, color="cyan", width=7)), (.9, pip("nod")), head=("The patterns", "One more good move: the chain"), gap=.9)

# ---- worked example F22 Q6
V.line("Now a real exam question. To get good grades, it is sufficient to study.",
       r"*Sufficient*: studying is enough for good grades.",
       (0, clear()), (.35, add("p1", "text", text="Studying is sufficient for good grades.", x=130, y=340, size=54)), (.86, add("f1", "tex", tex=r"s\to g", x=1430, y=342, size=84, color="cyan")),
       head=("Exam question", "Translate, then attack"))
V.line("Sufficient means enough: s implies g. Next: to get a good job, good grades are necessary.",
       r"*Necessary*: no job without good grades.",
       (.15, hl("f1", dur=2)), (.5, add("p2", "text", text="Good grades are necessary for a good job.", x=130, y=450, size=54)))
V.line("Necessary means: no job without the grades. So if you have the job, you have the grades. j implies g.",
       r"If you have the job, you have the grades: *$j\to g$*.",
       (.1, hl("p2", dur=2.5)), (.1, pip("think")), (.82, add("f2", "tex", tex=r"j\to g", x=1430, y=452, size=84, color="cyan")), (.88, hl("f2", dur=2)))
V.line("Conclusion: if you study, you get a good job. s implies j.",
       r"Conclusion: *$s\to j$*.",
       (.05, add("ln", "line", pts=[[130, 495], [1700, 495]], color="dim", width=5)), (.2, add("p3", "text", text="So if you study, you will get a good job.", x=130, y=570, size=54)), (.75, add("f3", "tex", tex=r"s\to j", x=1430, y=572, size=84, color=2)))
V.line("Now attack it. Make the conclusion false. That needs s true and j false.",
       r"*Make the conclusion false*: $s=\T$, $j=\F$.",
       (.3, hl("f3", color=4, dur=3)), (.6, add("v", "tex", tex=r"\cssId{a}{s=\T,\;\;j=\F}\cssId{b}{,\;\;g=\T}", x=130, y=720, size=84, hide=["b"])), (.35, add("m3", "mark", kind="no", x=1755, y=545, size=70)))
V.line("Then try to keep the premises true. The first one needs g true.",
       r"Keep the premises true: $s\to g$ needs *$g=\T$*.",
       (.4, hl("f1", color=3, dur=3)), (.65, set_("v", show="b")), (.9, add("m1", "mark", kind="yes", x=1755, y=315, size=70)))
V.line("The second one is false implies true. That's true. So we found a bad row: the argument is invalid.",
       r"$\F\to\T$ is T. A *bad row* exists: *invalid*.",
       (.1, hl("f2", color=3, dur=3)), (.4, add("m2", "mark", kind="yes", x=1755, y=425, size=70)), (.62, add("res", "text", text="premises T, conclusion F: not valid", x=130, y=850, size=58, color=4)), (.65, pip("cheer")), gap=1.0)

# ---- trap + takeaway
V.line("The trap: showing one row where everything is true. That proves nothing. Valid means there is no bad row at all.",
       r"The trap: one good row proves *nothing*.",
       (0, clear()), (.15, add("b1", "text", text=r"one row with all T  $\Rightarrow$  valid", x=960, y=430, size=76, align="center", color=4)), (.4, cross("b1")), (.4, pip("worried")),
       (.65, add("b2", "text", text=r"*no* row with premises T, conclusion F  $\Rightarrow$  valid", x=960, y=620, size=64, align="center")),
       head=("Watch out", "One good row is not enough", 4), gap=.9)
V.line("So make the conclusion false, and try to keep every premise true. If it works, it's invalid. If you get a clash, it's valid.",
       r"Conclusion F, premises T: *works* = invalid, *clash* = valid.",
       (0, clear()), (.05, add("r1", "text", text="1.  make the conclusion F", x=300, y=380, size=68)), (.25, add("r2", "text", text="2.  try to keep all premises T", x=300, y=500, size=68)),
       (.55, add("r3", "text", text="it works:  *invalid*, write down the row", x=300, y=650, size=64)), (.8, add("r4", "text", text="clash:  *valid*", x=300, y=760, size=64)), (.85, pip("cheer")),
       head=("Remember", "Hunt for the bad row", 3))

V.notes(understand="An argument is valid if there is no row where all premises are true and the conclusion is false. Whether the sentences are true in real life doesn't matter, only the form.",
        remember=["Good moves: p, p → q give q (modus ponens). ¬q, p → q give ¬p (modus tollens). p → q, q → r give p → r (syllogism).",
                  "“A is sufficient for B” is A → B. “A is necessary for B” is B → A.",
                  "Test: make the conclusion F and try to keep every premise T. One such row = not valid."],
        trap="From p → q and q you cannot conclude p. From p → q and ¬p you cannot conclude ¬q.",
        check=("Valid? “If Tom cooks, the kitchen is messy. If the kitchen is messy, Ana is angry. Ana is not angry. So Tom did not cook.”", "Valid. Try the conclusion F: Tom cooks is T. Then messy is T, so angry is T. But “not angry” must be T: clash. (Chain c → m → a, then modus tollens with ¬a.)"))
V.save()
