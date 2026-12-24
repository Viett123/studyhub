from dsl import *
BL = [("matrices", 0), ("elimination", 0), ("determinants", 0), ("linear maps", 0), ("true / false", 2), ("logic", 1), ("relations", 3), ("numbers, RSA", 3)]
V = Video("algebra-E1", topic="E1", title="How to get every point", next="Good luck!", poster=4)

# ---- hook
V.line("Here's good news. Three past papers, and they all asked the same eight things.",
       r"Three past papers, the *same eight topics*.",
       *[(.1 + .09 * i, add(f"b{i}", "box", x=130 + 385 * (i % 4), y=330 + 210 * (i // 4), w=350, h=160, value=n, color=c, size=46)) for i, (n, c) in enumerate(BL)],
       (.05, pip("wave")), head=("The exam", "It's more predictable than you think"))
V.line("You have ninety minutes for about thirty points. That's three minutes per point.",
       r"$90$ minutes, about $30$ points: *3 minutes per point*",
       (0, clear()), (.15, add("t", "tex", tex=r"90 : 30 = 3", x=870, y=520, size=150, align="center")), (.75, add("t2", "text", text="*3 minutes per point*", x=870, y=680, size=76, align="center")), head=("Your time", "Three minutes per point"))
V.line("So a four-point question gets twelve minutes. Time's up? Leave some space, move on, and come back later.",
       r"4 points: *12 minutes*. Time's up? Move on, come back.",
       (.12, set_("t", tex=r"4\cdot 3=12")), (.2, set_("t2", text="4 points: *12 minutes*")), (.75, pip("nod")), gap=.8)

# ---- order
V.line("Here's a simple plan. First ten minutes: read everything, and do the true or false you're sure of.",
       r"First 10 minutes: *read all*, sure true/false.",
       (0, clear()), (.08, add("p1", "box", x=110, y=460, w=180, h=190, value="10", label="look", color=0, size=80, ls=46)), (.1, pip("point", look=[200, 550])), head=("Your order", "Fast questions first"))
V.line("Then your fastest questions. Easy points first, because they count just as much. Then the hard ones. And keep ten minutes to check.",
       r"*Fast ones*, then *hard ones*, then *check*.",
       (.08, add("p2", "box", x=305, y=460, w=690, h=190, value="45", label="fast questions", color=3, size=80, ls=46)), (.55, add("p3", "box", x=1010, y=460, w=390, h=190, value="25", label="hard ones", color=2, size=80, ls=46)),
       (.78, add("p4", "box", x=1415, y=460, w=180, h=190, value="10", label="check", color=1, size=80, ls=46)), (.92, add("sum", "tex", tex=r"10+45+25+10=90", x=850, y=770, size=72, align="center")), gap=.9)

# ---- true / false
V.line("True or false has a catch. Right is plus one, wrong is minus one, and blank is zero.",
       r"Right $+1$, wrong $-1$, blank *$0$*",
       (0, clear()), *[(f, add(i, "box", x=x, y=350, w=400, h=190, value=v, label=l, color=c, size=96, ls=50)) for f, i, x, v, l, c in [(.35, "r", 200, "$+1$", "right", 3), (.55, "w", 670, "$-1$", "wrong", 4), (.8, "o", 1140, "$0$", "blank", 0)]],
       (.6, pip("worried")), head=("True or false", "A wrong answer costs a point", 4))
V.line("A coin flip wins one and loses one, so on average you get nothing. Not sure? Leave it blank.",
       r"Coin flip: $\frac{1}{2}\cdot 1-\frac{1}{2}\cdot 1=0$. *Not sure? Blank.*",
       (.2, add("ev", "tex", tex=r"\tfrac{1}{2}\cdot(+1)+\tfrac{1}{2}\cdot(-1)=0", x=870, y=730, size=96, align="center")), (.8, hl("o", dur=2.5)), gap=.9)

V.line("But these traps you can know. Zeros on the right side? That system always has a solution. Moving everything by a fixed step isn't linear. And a remainder is never negative.",
       r"Known traps: learn them, collect the points.",
       (0, clear()), (.12, add("tr", "table", rows=[["trap", "truth"], ["$A\\cdot x=0$", "always has a solution"], ["$T(x)=x+b,\\ b\\neq 0$", "not linear"], [r"$-2020 \bmod 7$", "$3$, never negative"]], n=1, x=250, y=310, size=60, rowh=125, colw=[600, 700])),
       (.25, set_("tr", n=2)), (.55, set_("tr", n=3)), (.82, set_("tr", n=4)), (.9, pip("nod")), head=("True or false", "The same traps come back", 4), gap=.8)

# ---- steps earn marks
V.line("All later questions need full working. The steps earn marks, so write every step, like this row operation.",
       r"Full working: *every step* on paper.",
       (0, clear()), (.1, add("m", "matrix", rows=[[1, 1, 2, 0], [2, 4, -3, 1]], aug=3, x=330, y=400, size=100)), (.8, set_("m", op=[1, r"$R_2-2R_1$"])), (.95, set_("m", row=1, vals=[0, 2, -7, 1])), (.5, pip("write")),
       head=("Full working", "Steps earn marks"))
V.line("Stuck? Never hand in an empty answer. Write the definition, then the first step. For an inverse mod n, start Euclid. For transitive, write what it says.",
       r"Stuck? Write the *definition* and the *first step*.",
       (0, clear()), (.25, add("s0", "text", text="*definition*, then *first step*", x=870, y=360, size=72, align="center")), (.5, add("s1", "steps", lines=[r"7^{-1}\bmod 72:\quad 72&=10\cdot 7+2"], x=330, y=530, size=80)),
       (.8, add("s2", "tex", tex=r"aRb \,\wedge\, bRc \;\Rightarrow\; aRc", x=330, y=700, size=80)), gap=.8)

# ---- checks
V.line("Now the best trick: check your answer. An inverse matrix? Multiply. You must get the identity.",
       r"Inverse matrix: *multiply back*, $A\cdot A^{-1}=I$.",
       (0, clear()), (.06, add("c", "table", rows=[["you found", "check"], [r"$A^{-1}$", r"$A\cdot A^{-1}=I$"], ["solution $x$", r"$A\cdot x=b$"], ["null space $v$", r"$A\cdot v=0$"], ["$d=31$ (RSA)", r"$7\cdot 31\equiv 1\ (\mathrm{mod}\ 72)$"]], n=1, x=290, y=280, size=58, rowh=114, colw=[520, 640])), (.45, set_("c", n=2)), (.1, pip("think")),
       head=("Ten minutes to check", "Let the answer prove itself"))
V.line("A solution? Plug it in. A null space vector? Multiply, and you must get zero.",
       r"Solution, null space: *plug it in*.",
       (.1, set_("c", n=3)), (.35, hl("c", row=2)), (.5, set_("c", n=4)), (.75, hl("c", row=3)))
V.line("An inverse mod n? Seven times thirty-one is two hundred seventeen. Mod seventy-two, that's one. It's right.",
       r"Inverse mod 72: $217=3\cdot 72+1$",
       (.1, set_("c", n=5)), (.4, hl("c", row=4, dur=3)), (.9, pip("nod", say="OK")), gap=.9)
V.line("No calculator, so keep numbers small. Mod ninety-one, eighty-seven is just minus four.",
       r"Reduce at every step: $87\equiv$ *$-4$* $\pmod{91}$",
       (0, clear()), (.15, add("k", "tex", tex=r"87^7", x=560, y=580, size=170, align="center")), (.45, cross("k")), (.65, add("k2", "tex", tex=r"(-4)^7", x=1180, y=580, size=170, align="center", color="cyan")), head=("No calculator", "Keep the numbers small"), gap=.8)

# ---- cheat sheet
V.line("Your one sheet of notes. Don't copy the course. Write recipes: the RSA steps, the Euclid layout, what row operations do to a determinant.",
       r"Your A4 sheet: *recipes*, not theory.",
       (0, clear()), (.2, add("n", "icon", name="notebook-pen", x=330, y=550, size=300, color="cyan")), *[(f, add(f"n{i}", "text", text=t, x=640, y=360 + 92 * i, size=60)) for i, (f, t) in enumerate([(.5, "RSA steps"), (.62, "Euclid forwards and backwards"), (.8, "row operations and det")])],
       (.4, pip("write")), head=("Your A4 sheet", "Recipes, not theory"))
V.line("Then the four relation properties, the logic laws, and the rotation and reflection matrices.",
       r"One line each, on *both sides*.",
       *[(f, add(f"n{i}", "text", text=t, x=640, y=360 + 92 * i, size=60)) for i, (f, t) in [(3, (.1, "four relation properties")), (4, (.4, "logic laws, De Morgan")), (5, (.65, "rotation, reflection"))]], gap=.9)
V.line("So: three minutes per point, fast ones first, show every step, and check. You've practised this. Now go and collect your points.",
       r"*3 min per point. Fast first. Every step. Check.*",
       (0, clear()), *[(f, add(f"z{i}", "text", text=t, x=430, y=400 + 125 * i, size=76)) for i, (f, t) in enumerate([(.06, "1.  3 minutes per point"), (.2, "2.  fast questions first"), (.32, "3.  write every step"), (.43, "4.  check the answer")])],
       (.75, pip("cheer")), head=("Remember", "Four habits", 3))

V.notes(understand="The exam repeats the same topics, so points come from calm routine: fair time per question, easy points first, visible steps, and a quick check that proves your answer.",
        remember=["About **3 minutes per point**. Do your fastest questions first and leave 10 minutes to check.",
                  "True/false: +1, −1, 0. Leave it blank when it is only a guess.",
                  "Checks: A·A⁻¹ = I, A·x = b, A·v = 0, e·d ≡ 1 (mod φ(n))."],
        trap="Spending 25 minutes on one hard question while easy points wait on the next page.",
        check=("You found that the inverse of 7 mod 60 is 43 and that v = (1, −1) solves the system x + y = 0, 2x + 2y = 0. Check both in one line each.", "7·43 = 301 = 5·60 + 1 ≡ 1 ✓. 1 + (−1) = 0 and 2·1 + 2·(−1) = 0 ✓."))
V.save()
