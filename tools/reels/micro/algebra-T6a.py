from dsl import *
V = Video("algebra-T6a", topic="T6", title="What is a group?", part="Part 1 of 2", next="Next: order and cyclic groups", poster=7)

# ---- hook
V.line("Here's a clock with five numbers. Start at zero and walk three steps. Can you get back?",
       r"Walk 3 steps on this clock. Can you *get back*?",
       (0, add("r", "ring", n=5, r=230, size=58, at=0, label="mod 5", x=870, y=560)), (.5, set_("r", step=3)), (.1, pip("wave")), (.85, pip("think")),
       head=("The question", "Can you always get back?"))
V.line("Sure. Two more steps, and you're at zero. On this clock, every walk can be undone.",
       r"2 more steps: back at 0. Every walk can be *undone*.",
       (.1, set_("r", step=2)), (.4, hl("r", nums=[0], dur=2)), (.6, pip("nod")), gap=.8)

# ---- intuition
V.line("That is what a group is: a set, plus one operation. You never fall out of the set, and you can always undo.",
       r"*Group* $(G,*)$: one set, one operation. Never fall out, always undo.",
       (0, move("r", x=430)), (.35, add("i1", "text", text="a set", x=880, y=430, size=68)), (.45, add("i2", "text", text="one operation", x=880, y=530, size=68)),
       (.62, add("i3", "text", text="*never fall out*", x=880, y=670, size=68)), (.85, add("i4", "text", text="*always undo*", x=880, y=770, size=68)), head=("The idea", "You can always undo"), gap=.9)

# ---- four checks on (Z5, +)
V.line("To prove it, make four checks. One: closed. Three plus four is seven, that's two. Still on the clock.",
       r"1. *Closed*: the result stays in the set.",
       (.05, rm("i1", "i2", "i3", "i4")), (.2, add("k", "steps", lines=[[r"3+4&=7\equiv 2", "closed"], [r"(1+3)+4&=1+(3+4)", "associative"], [r"3+0&=3", "identity 0"], [r"3+2&=5\equiv 0", "inverses"]], n=1, x=750, y=390, size=70, lh=.75)),
       (.75, hl("r", nums=[2], dur=2)), head=("Four checks", r"Is $(\Z_5,+)$ a group?"))
V.line("Two: associative. It doesn't matter where the brackets go. For plus and times, that's always true.",
       r"2. *Associative*: brackets don't matter.",
       (.1, set_("k", n=2)), (.35, hl("k", line=1, dur=2)))
V.line("Three: an identity. That's the element that changes nothing. For plus, it's zero.",
       r"3. *Identity*: changes nothing. For $+$ it is $0$.",
       (.1, set_("k", n=3)), (.8, hl("r", nums=[0], dur=1.5)))
V.line("Four: every element has an inverse, a partner that takes it back to the identity. Three goes with two. In general, [a] goes with n minus [a].",
       r"4. *Inverses*: $a$ and $n-a$ undo each other.",
       (.1, set_("k", n=4)), (.55, set_("r", mark={3: 3, 2: 3})), (.8, set_("r", mark={1: 2, 4: 2})))
V.line("Four times yes. So Z n with plus is a group, for every n.",
       r"$(\Z_n,+)$ is a *group*.", (.1, pip("cheer")), (.1, hl("k", dur=2.5)), gap=1)

# ---- multiplication
V.line("What about times? Take Z eight. Now the identity is one, because times one changes nothing.",
       r"With $\cdot$ the identity is *$1$*, not 0.",
       (0, clear()), (.25, add("t", "tiles", cells=[str(i) for i in range(8)], x=870, y=360, cell=140, align="center")), (.55, set_("t", mark={1: 3})),
       head=("Now multiply", r"Is $(\Z_8,\,\cdot\,)$ a group?"))
V.line("But zero times anything is zero. It never gets back to one. No inverse, so this is not a group.",
       r"$0\cdot x=0$, never 1. *No inverse*: not a group.",
       (.1, set_("t", mark={0: 4})), (.15, add("z", "tex", tex=r"0\cdot x=0\neq 1", x=870, y=680, size=100, align="center")), (.8, pip("worried")))
V.line("Two, four and six have the same problem: their multiples stay even, and one is odd.",
       r"$2,4,6$: multiples stay *even*, never 1.",
       (.05, set_("t", mark={2: 4, 4: 4, 6: 4})), (.4, set_("z", tex=r"2x\in\{0,2,4,6\}")))
V.line("So throw them out. Keep the numbers that share no factor with eight: one, three, five, seven. Those are the invertible numbers.",
       r"Keep $\gcd(a,8)=1$: *$\Z_8^{\times}=\{1,3,5,7\}$*",
       (.1, rm("z")), (.45, set_("t", mark={1: 3, 3: 3, 5: 3, 7: 3})), (.8, add("u", "tex", tex=r"\Z_8^{\times}=\{1,3,5,7\}", x=870, y=680, size=100, align="center", color="cyan")), gap=.8)
V.line("Look at its table. Three times five is fifteen, that's seven. Every result is in the set again: closed.",
       r"$3\cdot 5=15\equiv 7$: every result is in the set. *Closed.*",
       (0, clear()), (.08, add("m", "table", rows=[[r"$\cdot$", "1", "3", "5", "7"], ["1", "1", "3", "5", "7"], ["3", "3", "1", "7", "5"], ["5", "5", "7", "1", "3"], ["7", "7", "5", "3", "1"]], x=210, y=280, size=54, rowh=112, colw=[130] * 5, vline=1)),
       (.35, hl("m", row=2, col=3, dur=3)), (.38, add("m1", "tex", tex=r"3\cdot 5=15\equiv 7", x=980, y=440, size=84)), head=("Now multiply", r"$(\Z_8^{\times},\,\cdot\,)$ is a group"))
V.line("And every row has a one in it, so everyone has an inverse. One is the identity, and times is always associative. Four times yes: a group.",
       r"A $1$ in every row: *inverses*. All four checks hold: a *group*.",
       (.1, set_("m", mark=[[1, 1], [2, 2], [3, 3], [4, 4]])), (.3, add("m2", "tex", tex=r"3\cdot 3=9\equiv 1", x=980, y=590, size=84)), (.85, pip("nod", say="yes")), gap=1)

# ---- trap + takeaway
V.line("In the exam, a no is quick: one broken check is enough. One, two, three with times mod four? Two times two is zero. It fell out.",
       r"One broken check is enough: $2\cdot 2=4\equiv 0\notin\{1,2,3\}$",
       (0, clear()), (.4, add("s", "tex", tex=r"\{1,2,3\},\ \cdot \text{ mod } 4", x=870, y=440, size=100, align="center")), (.7, add("s2", "tex", tex=r"2\cdot 2=4\equiv 0", x=800, y=640, size=100, align="center")), (.9, add("x", "mark", kind="no", x=1330, y=610, size=90)),
       (.92, pip("worried")), head=("Watch out", "One broken check means no", 4), gap=.9)
V.line("Remember the four: closed, associative, identity, inverses. And with times, only the invertible numbers are allowed in.",
       r"*Closed, associative, identity, inverses.*",
       (0, clear()), *[(f, add(f"e{i}", "text", text=t, x=330, y=370 + 105 * i, size=70)) for i, (f, t) in enumerate([(.2, "1.  closed"), (.27, "2.  associative"), (.38, "3.  identity"), (.47, "4.  inverses")])],
       (.55, add("e5", "tex", tex=r"(\Z_n,+)", x=980, y=400, size=96, color="cyan")), (.58, add("e6", "text", text="identity 0", x=1330, y=396, size=60, color="dim")), (.72, add("e7", "tex", tex=r"(\Z_n^{\times},\,\cdot\,)", x=980, y=580, size=96, color="cyan")), (.75, add("e8", "text", text="identity 1", x=1330, y=576, size=60, color="dim")), (.85, add("e9", "tex", tex=r"\gcd(a,n)=1", x=980, y=700, size=72)), (.9, pip("cheer")), head=("Remember", "Four checks", 3))

V.notes(understand="A group is a set with one operation in which you never fall out and every step can be undone. Clocks with + are groups. With · you must first throw out every number that has no inverse.",
        remember=["Four checks: **closed, associative, identity, inverse for every element**.",
                  "**(Zₙ, +)**: identity 0, inverse of a is n − a. **(Zₙ×, ·)**: identity 1, contains the a with gcd(a, n) = 1, so it has φ(n) elements.",
                  "Not groups: (Zₙ, ·) because 0 has no inverse, (ℤ without 0, ·) because 2x = 1 has no whole solution."],
        trap="Using identity 0 for multiplication. With · the identity is 1, so an inverse means a·x ≡ 1.",
        check=("In (Z₂₀, +) and in (Z₂₀×, ·): what is the inverse of 13?", "With +: 13 + 7 = 20 ≡ 0, so it is 7. With ·: 13·17 = 221 = 11·20 + 1, so it is 17."))
V.save()
