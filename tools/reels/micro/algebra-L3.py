from dsl import *
V = Video("algebra-L3", topic="L3", title="If p, then q", next="Next: bigger truth tables", poster=5)
def c(r, k, v, t="t"): return set_(t, cell=[r, k], val=v)

# ---- hook: the promise
V.line("Your mum makes a promise. If you finish your homework, you can play. When exactly has she broken it?",
       r"A promise. When exactly is it *broken*?",
       (0, add("h", "icon", name="book-open-check", x=480, y=480, size=250, color=0)), (.3, add("ht", "text", text="homework done", x=480, y=720, size=64, align="center")),
       (.45, add("ar", "arrow", **{"from": [720, 480], "to": [1090, 480]}, color="cyan", width=9)), (.5, add("g", "icon", name="gamepad-2", x=1340, y=480, size=270, color=2)), (.52, add("gt", "text", text="you can play", x=1340, y=720, size=64, align="center")),
       (.02, pip("wave")), (.85, pip("think", say="?")), head=("The question", "When is a promise broken?"))
V.line("That's all an if, then sentence is. We write it p, arrow, q, and read it: p implies q. p is the condition. q is what was promised.",
       r"*$p\to q$*: $p$ is the condition, $q$ is the promise.",
       (.4, add("f", "tex", tex=r"p\;\to\;q", x=905, y=380, size=110, align="center")), (.6, hl("ht")), (.62, set_("ht", text="$p$ = homework done")), (.82, hl("gt")), (.84, set_("gt", text="$q$ = you can play")), gap=.8)

# ---- explanation: four cases
V.line("Let's check all four cases. You did the homework, and you play. Promise kept. True.",
       r"Homework, and you play: *kept*.",
       (0, clear()), (.02, add("h", "icon", name="book-open-check", x=370, y=420, size=210, color=3)), (.02, add("g", "icon", name="gamepad-2", x=690, y=420, size=220, color=3)), (.02, add("pt", "tex", tex="p", x=370, y=660, size=100, align="center")), (.02, add("qt", "tex", tex="q", x=690, y=660, size=100, align="center")),
       (.05, add("t", "table", tf=True, rows=[["$p$", "$q$", r"$p\to q$"], ["T", "T", ""], ["T", "F", ""], ["F", "T", ""], ["F", "F", ""]], n=1, x=970, y=290, colw=[170, 170, 260], rowh=104, size=62, vline=2)),
       (.35, set_("t", n=2)), (.9, c(1, 2, "T")), (.9, pip("nod")), head=("How it works", "Check every case"))
V.line("You did the homework, but you can't play. Now the promise is broken. False.",
       r"Homework, but no play: *broken*.",
       (.02, set_("t", n=3)), (.3, set_("g", color=4)), (.32, pip("worried")), (.88, c(2, 2, "F")), (.92, set_("t", mark=[[2, 2]], color=4)), gap=.9)
V.line("Now the strange one. No homework, and you play anyway. Did your mum break her promise?",
       r"No homework, but you play. *Broken?*",
       (.2, set_("t", n=4)), (.25, set_("h", color=4)), (.45, set_("g", color=3)), (.75, pip("think", say="?")), (.7, hl("t", row=3, dur=2.5)))
V.line("No! She only said what happens if you do the homework. She said nothing about this case. Not broken counts as true.",
       r"She said *nothing* about this case. Not broken counts as T.",
       (.3, hl("h", dur=2)), (.3, hl("pt", dur=2)), (.9, c(3, 2, "T")), (.95, pip("nod")))
V.line("And no homework, no games? Again, not broken. True.",
       r"No homework, no play: *not broken*.",
       (.02, set_("t", n=5)), (.3, set_("g", color=4)), (.85, c(4, 2, "T")), gap=.8)
V.line("So look for one row only. True, then false. That's the only way to break it.",
       r"False only for *$T\to F$*.",
       (.25, hl("t", row=2, dur=3)), (.5, add("k", "tex", tex=r"\color{green}{T}\to\color{red}{F}", x=530, y=825, size=90, align="center")), (.7, hl("k")), gap=1)

# ---- exam example
V.line("Now a question that looks silly. If two is greater than three, then one equals one. True or false?",
       r"$(2>3)\to(1=1)$: T or F?",
       (0, clear()), (.05, add("s", "steps", lines=[r"(2>3)\;&\to\;(1=1)", r"\color{red}{F}\;&\to\;\color{green}{T}", r"&\;\color{green}{T}"], x=560, y=410, size=120)), (.85, pip("think")),
       head=("Example", "The condition is false"))
V.line("Two greater than three is false. So the promise is never tested, and it can't be broken. The answer is true.",
       r"False condition: *never tested*, so the answer is *T*.",
       (.03, hl("s", line=0, dur=1.5)), (.25, set_("s", n=2)), (.9, set_("s", n=3)), (.95, pip("nod", say="T")), gap=1)

# ---- converse / contrapositive
V.line("Next, people love to turn sentences around. Take this one. If it rains, the street is wet. p, arrow, q.",
       r"If it rains, the street is *wet*: $p\to q$",
       (0, clear()), (.42, add("a1", "icon", name="cloud-rain", x=300, y=360, size=150, color=0)), (.56, add("aa", "arrow", **{"from": [410, 360], "to": [560, 360]}, color="cyan", width=8)), (.66, add("a2", "icon", name="droplets", x=670, y=360, size=150, color=0)),
       (.85, add("f1", "tex", tex=r"p\to q", x=1060, y=390, size=100)), head=("Turning it around", "Which version still works?"))
V.line("Swap the sides: if it's wet, it rained. No! Maybe somebody washed a car. This swap is the converse, and it's a different sentence.",
       r"*Converse* $q\to p$: a different sentence.",
       (.05, add("b1", "icon", name="droplets", x=300, y=570, size=150, color=0)), (.15, add("ba", "arrow", **{"from": [410, 570], "to": [560, 570]}, color="cyan", width=8)), (.22, add("b2", "icon", name="cloud-rain", x=670, y=570, size=150, color=0)),
       (.42, pip("worried")), (.7, add("f2", "tex", tex=r"q\to p", x=1060, y=600, size=100)), (.9, add("no", "mark", kind="no", x=1550, y=570, size=80)))
V.line("Now swap and negate both. Not wet? Then it didn't rain. That is the contrapositive, and it always has the same value as the original.",
       r"*Contrapositive* $\neg q\to\neg p$: always the *same value*.",
       (.2, add("c1", "icon", name="droplet-off", x=300, y=780, size=150, color=4)), (.3, add("ca", "arrow", **{"from": [410, 780], "to": [560, 780]}, color="cyan", width=8)), (.38, add("c2", "icon", name="sun", x=670, y=780, size=150, color=2)),
       (.55, add("f3", "tex", tex=r"\neg q\to\neg p", x=1060, y=810, size=100)), (.8, add("yes", "mark", kind="yes", x=1550, y=770, size=80)), (.85, hl("f1", dur=2)), (.85, hl("f3", dur=2)), (.95, pip("nod")), gap=1)

V.line("Why? The original breaks when p is true and q is false. Then not q is true, and not p is false. So the contrapositive breaks at the very same moment.",
       r"Both break in the *same row*: $p=T$, $q=F$.",
       (0, clear()), (.03, add("l1", "tex", tex=r"p\;\to\;q", x=530, y=430, size=130, align="center")), (.05, add("l2", "tex", tex=r"\neg q\;\to\;\neg p", x=1330, y=430, size=130, align="center")),
       (.25, add("v1", "tex", tex=r"\color{green}{T}\;\to\;\color{red}{F}", x=530, y=650, size=130, align="center")), (.62, add("v2", "tex", tex=r"\color{green}{T}\;\to\;\color{red}{F}", x=1330, y=650, size=130, align="center")), (.88, hl("v1")), (.88, hl("v2")), (.92, pip("nod")), gap=1)

# ---- iff
V.line("And if both directions hold, we write a double arrow: p if and only if q. It's true when p and q have the same value.",
       r"*$p\leftrightarrow q$*: true when $p$ and $q$ have the *same* value.",
       (0, clear()), (.02, add("d", "tex", tex=r"p\leftrightarrow q", x=520, y=580, size=150, align="center")), (.35, hl("d")),
       (.1, add("t2", "table", tf=True, rows=[["$p$", "$q$", r"$p\leftrightarrow q$"], ["T", "T", ""], ["T", "F", ""], ["F", "T", ""], ["F", "F", ""]], x=970, y=290, colw=[170, 170, 260], rowh=104, size=62, vline=2)),
       (.7, c(1, 2, "T", "t2")), (.76, c(4, 2, "T", "t2")), (.88, c(2, 2, "F", "t2")), (.94, c(3, 2, "F", "t2")),
       head=("Both directions", "If and only if"), gap=.9)

# ---- takeaway
V.line("So in the exam: find where p is true and q is false. Write F there, and T everywhere else.",
       r"F where *$p=T$, $q=F$*. T everywhere else.",
       (0, clear()), (.15, add("r1", "text", text=r"1.  $p\to q$ is F only for $T\to F$", x=200, y=390, size=68)), (.75, add("r2", "text", text="2.  every other row is T", x=200, y=530, size=68)), head=("Remember", "Hunt the broken promise", 3))
V.line("And never swap an arrow, unless you also negate both sides.",
       r"Swap *and* negate both: *$\neg q\to\neg p$*",
       (.1, add("r3", "text", text=r"3.  to turn it around: $\neg q\to\neg p$", x=200, y=670, size=68)), (.8, pip("cheer")))

V.notes(understand="p → q is a promise. It is broken only when the condition p happens and the promised q does not. If p is false, the promise was never tested, so it counts as true.",
        remember=["p → q is F only for p = T, q = F. A false condition always gives T.",
                  "Contrapositive ¬q → ¬p has the same value as p → q. The converse q → p does not.",
                  "p ↔ q is T when p and q have the same value. “p only if q” means p → q."],
        trap="Swapping the arrow. “If it rains, the street is wet” does not say “if the street is wet, it rained”.",
        check=("“If the program compiles, then it has no syntax errors.” Give the converse and the contrapositive. Which one always has the same value as the original?",
               "Converse: if it has no syntax errors, then it compiles. Contrapositive: **if it has syntax errors, then it does not compile**. Only the contrapositive matches the original."))
V.save()
