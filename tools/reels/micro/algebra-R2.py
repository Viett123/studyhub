from dsl import *
V = Video("algebra-R2", topic="R2", title="Universe and complement", next="Next: set operations", poster=5)

CX, CY = 510, 550                          # the picture: universe box with the circle X inside
IN = {"2": (440, 500), "3": (580, 500), "5": (440, 650), "7": (580, 650)}
OUT = {"1": (215, 480), "4": (815, 480), "6": (215, 680), "8": (815, 680)}
def num(v, x, y): return add("n" + v, "text", text=v, x=x, y=y, size=68, align="center", over=True)
def row(id, cells, y, cell=130, **k): return add(id, "tiles", cells=cells, x=960, y=y, cell=cell, gap=16, align="center", **k)

# ---- hook
V.line("Here's a set X: two, three, five, seven. What is not in X?",
       r"$X=\{2,3,5,7\}$. What is *not* in $X$?",
       (0, add("X", "tex", tex=r"X=\{2,3,5,7\}", x=960, y=380, size=110, align="center")), (.1, pip("wave")), (.75, pip("think")),
       (.7, add("w", "text", text="not in $X$:", x=170, y=640, size=72, color="dim")),
       head=("The question", "What is NOT in the set?"))
V.line("One. Four. A hundred. Minus two. A banana! This list never ends.",
       r"One, four, a hundred, minus two, a banana ... it *never ends*.",
       (0, add("h1", "text", text="1", x=640, y=640, size=90, align="center")), (.12, add("h2", "text", text="4", x=800, y=640, size=90, align="center")),
       (.25, add("h3", "text", text="100", x=990, y=640, size=90, align="center")), (.4, add("h4", "text", text="-2", x=1190, y=640, size=90, align="center")),
       (.55, add("h5", "icon", name="banana", x=1390, y=610, size=130, color="yellow")), (.78, add("h6", "text", text="...", x=1540, y=640, size=90, align="center")), (.8, pip("worried")))
V.line("So the question has no answer yet. First we must agree: what are we talking about?",
       r"No answer yet. First: *what are we talking about?*",
       (.05, set_("w", fade=.3)), *[(.05, set_(h, fade=.3)) for h in ("h1", "h2", "h3", "h4", "h5", "h6")], (.6, hl("X", dur=1.5)), gap=.8)

# ---- intuition
V.line("That's the universal set, U. It holds every object we talk about today. Here: the numbers one to eight.",
       r"The *universal set* $U$: all the objects we talk about. Here $U=\{1,\dots,8\}$.",
       (0, clear()), (.12, add("v", "venn", x=CX, y=CY, r=205, one=True, u=True, labels=["$X$"], over=True)),
       *[(.62 + .045 * i, num(str(i + 1), *{**IN, **OUT}[str(i + 1)])) for i in range(8)],
       (.7, add("u", "tex", tex=r"U=\{1,2,\dots,8\}", x=1030, y=390, size=84)),
       head=("The idea", "Draw the big box first"))
V.line("X is the circle inside. Two, three, five and seven live there.",
       r"$X=\{2,3,5,7\}$ sits *inside* $U$.",
       (.05, set_("v", fill="A", color=0)), (.35, hl("n2", dur=1.4)), (.45, hl("n3", dur=1.4)), (.55, hl("n5", dur=1.4)), (.7, hl("n7", dur=1.4)), (.3, add("x", "tex", tex=r"X=\{2,3,5,7\}", x=1030, y=540, size=84)))
V.line("And the rest of the box is the complement of X. It's written X with a bar on top.",
       r"The rest of the box is the *complement* $\bar{X}$.",
       (.12, set_("v", fill="out", color="cyan")), (.6, add("c", "tex", tex=r"\bar{X}=\{1,4,6,8\}", x=1030, y=690, size=84, color="cyan")), (.75, pip("point", look=[1200, 660])), gap=.9)
V.line("Read the definition slowly. Take everything in U, and keep what is not in X. Both parts count.",
       r"*In $U$*, and *not in $X$*. Both parts count.",
       (0, rm("u", "x", "c")), (.1, add("d", "tex", tex=r"\bar{X}=\{u\in \cssId{a}{U}:\;\cssId{b}{u\notin X}\}", x=965, y=510, size=80)),
       (.38, hl("d", part="a", dur=1.8)), (.62, hl("d", part="b", dur=2)), (.9, pip("nod")), gap=.9)

# ---- method
V.line("On paper you do it like this. Write down the whole universe. Then cross out everything in X.",
       r"On paper: write *all of $U$*, then *cross out $X$*.",
       (0, clear()), (.3, row("t", [str(i) for i in range(1, 9)], 330)), (.3, add("tl", "text", text="$U$", x=240, y=420, size=72, color="dim")),
       *[(.72 + .06 * j, set_("t", mark={i: 4})) for j, i in enumerate((1, 2, 4, 6))], (.3, pip("write")),
       head=("How to find it", "Cross out, keep the rest"))
V.line("What's left is the answer: one, four, six, eight.",
       r"What is left: *$\bar{X}=\{1,4,6,8\}$*.",
       (.1, set_("t", mark={0: 3})), (.45, set_("t", mark={3: 3})), (.6, set_("t", mark={5: 3})), (.75, set_("t", mark={7: 3})), (.5, add("a", "tex", tex=r"\bar{X}=\{1,4,6,8\}", x=960, y=650, size=104, align="center")), (.9, pip("nod")))
V.line("Quick check: four numbers in X, four outside. Together that's eight, all of U.",
       r"Check: $|X|+|\bar{X}|=4+4=8=|U|$.",
       (.15, add("ck", "tex", tex=r"{\color{red}{4}}+{\color{green}{4}}=8", x=960, y=810, size=80, align="center")), (.7, hl("t", dur=2)), gap=.9)
V.line("Now keep X, but let U run up to ten. Nine and ten were never in X, so they join the complement.",
       r"Same $X$, but $U=\{1,\dots,10\}$: 9 and 10 *join* $\bar{X}$.",
       (0, clear()), (0, row("t", [str(i) for i in range(1, 11)], 330, cell=124, mark={1: 4, 2: 4, 4: 4, 6: 4, 0: 3, 3: 3, 5: 3, 7: 3})),
       (.4, hl("t", cells=[8, 9], dur=3)), (.8, set_("t", mark={8: 3, 9: 3})), (.85, add("a", "tex", tex=r"\bar{X}=\{1,4,6,8,{\color{cyan}{9,10}}\}", x=960, y=650, size=104, align="center")), (.9, pip("wow")),
       head=("Why U matters", "New universe, new complement"), gap=.9)

# ---- the lesson's example: N against Z
V.line("Another one. X is the even natural numbers. If U is the natural numbers, the complement is the odd ones.",
       r"$X=$ even natural numbers, $U=\N$: *$\bar{X}=$ the odd ones*.",
       (0, clear()), (.1, add("nl", "text", text=r"$U=\N$", x=100, y=400, size=68)), (.1, add("N", "tiles", cells=["0", "1", "2", "3", "4", "5", "..."], x=790, y=325, cell=120, gap=14)),
       (.3, set_("N", mark={0: 4, 2: 4, 4: 4})), (.85, set_("N", mark={1: 3, 3: 3, 5: 3})),
       head=("Example", "Even numbers, two universes"))
V.line("But if U is all integers, every negative number joins too. Even minus two! It's even, but it isn't a natural number.",
       r"$U=\Z$: every *negative* number joins, even $-2$, because $-2\notin X$.",
       (.05, add("zl", "text", text=r"$U=\Z$", x=100, y=655, size=68)), (.08, add("Z", "tiles", cells=["...", "-2", "-1", "0", "1", "2", "3", "4", "5", "..."], x=388, y=575, cell=120, gap=14, mark={3: 4, 5: 4, 7: 4, 4: 3, 6: 3, 8: 3})),
       (.35, set_("Z", mark={1: 3, 2: 3})), (.58, hl("Z", cells=[1], dur=3)), (.6, pip("think", dur=2)), gap=.9)

# ---- twice
V.line("What if you take the complement twice? Not in X, then flip again: you're back in X.",
       r"Flip twice and you are *back*: $\bar{\bar{X}}=X$.",
       (0, clear()), (.02, add("v", "venn", x=CX, y=CY, r=205, one=True, u=True, labels=["$X$"], over=True, fill="A", color=0)),
       (.42, set_("v", fill="out", color="cyan")), (.8, set_("v", fill="A", color=0)), (.8, add("dd", "tex", tex=r"\bar{\bar{X}}=X", x=1350, y=480, size=110, align="center")),
       head=("A quick law", "Not not = back again"))
V.line("And if X is the whole universe, nothing is left. The complement of U is the empty set.",
       r"Nothing left over: *$\bar{U}=\emptyset$*, and $\bar{\emptyset}=U$.",
       (.12, set_("v", fill=["A", "out"], color=0)), (.45, set_("v", fill="none")), (.7, add("ee", "tex", tex=r"\bar{U}=\emptyset\quad \bar{\emptyset}=U", x=1350, y=680, size=88, align="center")), (.8, pip("nod")), gap=.9)

# ---- trap + takeaway
V.line("The trap: with U from one to eight, someone adds nine. Nine isn't in X, true. But it isn't in U either.",
       r"$U=\{1,\dots,8\}$: *9 is not in $U$*, so it can't be in $\bar{X}$.",
       (0, clear()), (.2, add("bad", "tex", tex=r"\bar{X}=\{1,4,6,8,9\}", x=960, y=430, size=104, align="center")), (.35, pip("worried")), (.65, cross("bad")), (.85, add("good", "tex", tex=r"\bar{X}=\{1,4,6,8\}", x=960, y=670, size=104, align="center")),
       head=("Watch out", "Stay inside the universe", 4), gap=.9)
V.line("So always ask first: what is U? Then cross out X, and keep the rest.",
       r"First *what is $U$?* Then cross out $X$ and *keep the rest*.",
       (0, clear()), (.1, add("r1", "text", text="1.  What is $U$?  Write it down.", x=200, y=400, size=76)), (.5, add("r2", "text", text="2.  Cross out everything in $X$.", x=200, y=550, size=76)), (.78, add("r3", "text", text=r"3.  What is left is $\bar{X}$.", x=200, y=700, size=76)), (.85, pip("cheer")),
       head=("Remember", "Universe first", 3))

V.notes(understand="The complement X̄ is everything in the universal set U that is not in X. Without a U the question \"what is not in X?\" has no answer, and a different U gives a different complement.",
        remember=["X̄ = {u ∈ U : u ∉ X}: in U **and** not in X.",
                  "The complement of X̄ is X. The complement of U is ∅, the complement of ∅ is U.",
                  "Check for a finite U: |X| + |X̄| = |U|."],
        trap="Putting something in X̄ that is not in U at all. With U = {1, …, 8}, the number 9 is not in X, but it is not in X̄ either.",
        check=("U = {0, 1, …, 12} and X = the multiples of 3 in U. Find X̄ and check its size.",
               "X = {0, 3, 6, 9, 12}, so X̄ = {1, 2, 4, 5, 7, 8, 10, 11}. Check: 5 + 8 = 13 = |U| (0 counts too)."))
V.save()
