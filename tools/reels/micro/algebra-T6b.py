from dsl import *
V = Video("algebra-T6b", topic="T6", title="Order and cyclic groups", part="Part 2 of 2", next="Next: the exam plan", poster=3)

# ---- hook: jumping on a clock
V.line("A clock with fifteen numbers. Start at zero and jump by three, again and again. When are you back?",
       r"Jump by 3 on a clock with 15 numbers. *When are you back?*",
       (0, add("r", "ring", n=15, r=255, size=42, at=0, label="mod 15", x=470, y=570)), (.55, set_("r", step=3)), (.75, set_("r", step=3)), (.1, pip("wave")), (.9, pip("think")),
       head=("The question", "How many jumps until you're back?"))
V.line("Three, six, nine, twelve, and then fifteen, which is zero. Five jumps.",
       r"$3,\,6,\,9,\,12,\,0$: back after *5 jumps*.",
       (0, set_("r", mark={3: 3, 6: 3})), (.05, add("t", "tiles", cells=["", "", "", "", ""], under=["1", "2", "3", "4", "5"], x=900, y=380, cell=130)), (.3, set_("r", step=3)), (.42, set_("r", step=3)), (.45, set_("r", mark={9: 3})), (.55, set_("r", mark={12: 3})),
       (.68, set_("r", step=3)), (.8, set_("r", mark={0: 3})), (.85, set_("t", mark={4: 3})), (.06, set_("t", i=0, val="3")), (.12, set_("t", i=1, val="6")), (.3, set_("t", i=2, val="9")), (.42, set_("t", i=3, val="12")), (.7, set_("t", i=4, val="0")), (.95, pip("nod")))

# ---- the name
V.line("That number has a name: the order of three is five. Order means: how many steps until you're back at the identity, here zero.",
       r"*Order* of $a$: steps until you're back at the *identity*.",
       (.25, add("o", "tex", tex=r"\operatorname{ord}(3)=5", x=900, y=680, size=100, color="cyan")), (.75, hl("r", nums=[0], dur=2.5)), head=("The idea", "Order = steps until you're back"), gap=.8)
V.line("And the places you visited are what three generates. We write three in pointed brackets.",
       r"Everything $3$ reaches: *$\langle 3\rangle=\{0,3,6,9,12\}$*",
       (.1, hl("r", nums=[0, 3, 6, 9, 12], dur=3)), (.5, rm("t")), (.55, add("g", "tex", tex=r"\langle 3\rangle=\{0,3,6,9,12\}", x=900, y=480, size=84)), gap=.9)

# ---- why the order divides the size
V.line("Now shift those five by one: five new numbers. Shift by two: the last five. Three equal teams fill the clock.",
       r"Shift them by 1, by 2: *3 teams of 5* fill the clock.",
       (0, rm("o", "g")), (.05, hl("r", nums=[0, 3, 6, 9, 12], dur=1.2)), *[(.22 + .03 * i, set_("r", mark={3 * i + 1: 2})) for i in range(5)], *[(.52 + .03 * i, set_("r", mark={3 * i + 2: 1})) for i in range(5)],
       (.1, add("a0", "tiles", cells=["0", "3", "6", "9", "12"], x=930, y=350, cell=110, mark={i: 3 for i in range(5)})), (.25, add("a1", "tiles", cells=["1", "4", "7", "10", "13"], x=930, y=480, cell=110, mark={i: 2 for i in range(5)})), (.55, add("a2", "tiles", cells=["2", "5", "8", "11", "14"], x=930, y=610, cell=110, mark={i: 1 for i in range(5)})),
       head=("Why it's useful", "The order divides the size"))
V.line("That's why the order always divides the size of the group. It's called Lagrange's theorem, and it's a quick check.",
       r"*Lagrange*: the order divides the size. $15=3\cdot 5$",
       (.2, add("l", "tex", tex=r"5\mid 15", x=1225, y=835, size=90, align="center", color="cyan")), (.9, pip("nod")), gap=.9)

# ---- 10
V.line("Now jump by ten. Ten. Twenty is five. Fifteen is zero. Three jumps: order three. And three divides fifteen, good.",
       r"$10,\ 20\equiv 5,\ 15\equiv 0$: *order 3*, and $3\mid 15$",
       (0, clear()), (.02, add("r2", "ring", n=15, r=255, size=42, at=0, label="mod 15", x=470, y=570)), (.15, set_("r2", step=10)), (.22, set_("r2", mark={10: 2})), (.28, set_("r2", step=10)), (.36, set_("r2", mark={5: 2})), (.42, set_("r2", step=10)), (.5, set_("r2", mark={0: 2})),
       (.5, add("g2", "tex", tex=r"\langle 10\rangle=\{0,10,5\}", x=900, y=480, size=84)), (.66, add("o2", "tex", tex=r"\operatorname{ord}(10)=3", x=900, y=680, size=100, color="cyan")), (.9, add("o3", "tex", tex=r"3\mid 15", x=900, y=810, size=84)), (.95, pip("nod")), head=("Example", "Order of 10 on the same clock"), gap=.8)

# ---- cyclic
V.line("Jump by one, and you visit every number. A group where one element reaches everything is called cyclic.",
       r"*Cyclic*: one element reaches the *whole group*.",
       (0, clear()), (.02, add("r3", "ring", n=15, r=255, size=42, at=0, label="mod 15", x=470, y=570)), (.1, set_("r3", step=15)), *[(.12 + i * .018, set_("r3", mark={i % 15: 0})) for i in range(1, 16)],
       (.55, add("cy", "tex", tex=r"\langle 1\rangle=\Z_{15}", x=940, y=500, size=110)), (.85, add("cy2", "text", text="*cyclic*", x=940, y=650, size=84)), head=("One step further", "Cyclic: one element reaches all"), gap=.9)

# ---- multiplication
V.line("From the exercise sheet: is this group cyclic? Mod twelve, with times. The invertible numbers are one, five, seven, eleven.",
       r"Is *$\Z_{12}^{\times}=\{1,5,7,11\}$* cyclic?",
       (0, clear()), (.05, add("z", "tex", tex=r"\Z_{12}^{\times}=\{1,5,7,11\}", x=870, y=350, size=100, align="center")), (.6, hl("z", dur=2)), (.1, pip("think")), head=("Exercise sheet", "Is it cyclic?"))
V.line("With times, a jump means multiplying, and the identity is one. So we ask: which power gives one?",
       r"With $\cdot$ the identity is $1$: *which power gives 1?*",
       (.25, hl("z", dur=2)), (.45, add("p", "tex", tex=r"a^k\equiv 1", x=870, y=560, size=110, align="center", color="cyan")))
V.line("Five squared is twenty-five, that's one. Seven squared is forty-nine: one again. Eleven squared, one hundred twenty-one: one.",
       r"Every square is already *$1$*.",
       (0, rm("p")), (.05, add("s", "steps", lines=[r"5^2&=25=2\cdot 12+1\equiv 1", r"7^2&=49=4\cdot 12+1\equiv 1", r"11^2&=121=10\cdot 12+1\equiv 1"], n=1, x=430, y=510, size=84)), (.38, set_("s", n=2)), (.72, set_("s", n=3)))
V.line("So their order is two. To reach all four numbers, we'd need an element of order four. There is none. Not cyclic.",
       r"4 elements, but every order is at most 2: *not cyclic*.",
       (.1, hl("s", dur=2)), (.88, add("nc", "text", text="not cyclic", x=1310, y=345, size=64, color=4)), (.92, pip("worried")), gap=1)
V.line("Compare mod ten. Take powers of three: three, nine, twenty-seven is seven, twenty-one is one.",
       r"$\Z_{10}^{\times}=\{1,3,7,9\}$: multiply by 3 each time.",
       (0, clear()), (.08, add("u", "tex", tex=r"\Z_{10}^{\times}=\{1,3,7,9\}", x=870, y=350, size=100, align="center")), (.4, add("w", "steps", lines=[r"3^1&=3", r"3^2&=9", r"3^3&=27\equiv 7", r"3^4&\equiv 7\cdot 3=21\equiv 1"], n=1, x=530, y=490, size=84)),
       (.52, set_("w", n=2)), (.62, set_("w", n=3)), (.82, set_("w", n=4)), head=("Compare", "This one is cyclic"))
V.line("Four steps, four numbers, all of them. So three is a generator, and this group is cyclic.",
       r"$\operatorname{ord}(3)=4=$ size, so *cyclic* with generator 3.",
       (.1, hl("w", dur=2)), (.5, hl("u", dur=2)), (.85, pip("cheer")), gap=1)

# ---- trap + takeaway
V.line("The trap: stopping at the wrong place. With plus, you wait for zero. With times, you wait for one.",
       r"The trap: $+$ waits for *$0$*, $\cdot$ waits for *$1$*.",
       (0, clear()), (.08, add("b1", "box", x=230, y=440, w=560, h=230, value=r"$a+\dots+a$", label="plus", color=0, size=68, ls=52)), (.14, add("b2", "box", x=950, y=440, w=560, h=230, value=r"$a\cdot a\cdots a$", label="times", color=2, size=68, ls=52)),
       (.1, pip("worried")), (.6, set_("b1", value=r"$a+\dots+a\equiv 0$")), (.92, set_("b2", value=r"$a^k\equiv 1$")), head=("Watch out", "Which identity?", 4), gap=.8)
V.line("So: count the steps back to the identity. If one order equals the size of the group, it's cyclic.",
       r"One element with *order = size* means *cyclic*.",
       (0, clear()), (.12, add("e1", "text", text="*order*  =  steps back to the identity", x=870, y=430, size=68, align="center")), (.4, add("e2", "text", text="the order divides the size", x=870, y=570, size=68, align="center")), (.65, add("e3", "text", text="order = size   means   *cyclic*", x=870, y=710, size=68, align="center")), (.9, pip("cheer")), head=("Remember", "Count the steps", 3))

V.notes(understand="The order of an element is how many steps it needs to come back to the identity. If one element visits the whole group on the way, the group is cyclic and that element is a generator.",
        remember=["**ord(a)** = smallest k > 0 with a∗a∗…∗a (k times) = identity. ⟨a⟩ is the set of places you visit.",
                  "**Lagrange:** the order of every element divides the size of the group.",
                  "**Cyclic** = some element has order equal to the size. (Zₙ, +) is always cyclic: 1 generates it."],
        trap="Waiting for 0 in a multiplicative group. In (Zₙ×, ·) you are back when the power is 1.",
        check=("List Z₈× and decide whether it is cyclic.", "Z₈× = {1, 3, 5, 7}, size 4. 3² = 9 ≡ 1, 5² = 25 ≡ 1, 7² = 49 ≡ 1, so no element has order 4. Not cyclic."))
V.save()
