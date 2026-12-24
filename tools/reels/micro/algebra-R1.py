from dsl import *
V = Video("algebra-R1", topic="R1", title="Sets, elements, subsets", next="Next: universe and complement", poster=9)

BX = 470                                   # the big box B sits top left, the small box {2} below it
def tile(id, v, x, y, **k): return add(id, "box", x=x, y=y, w=130, h=130, value=v, size=76, **k)

# ---- hook
V.line("Two is in B. The set with two is in B. True or false?",
       r"$2\in B$ and $\{2\}\in B$: *true or false*?",
       (0, add("B0", "tex", tex=r"B=\{2,3\}", x=860, y=370, size=110, align="center")),
       (.02, add("q1", "tex", tex=r"2\in B\;?", x=480, y=610, size=110, align="center")), (.35, add("q2", "tex", tex=r"\{2\}\in B\;?", x=1240, y=610, size=110, align="center")),
       (.1, pip("wave")), (.85, pip("think")), head=("The question", "Same thing, or not?"))
V.line("They look almost the same. But one is true and one is false. The curly brackets make the difference.",
       r"One is true, one is false. The *curly brackets* make the difference.",
       (.1, hl("q1", dur=1.5)), (.35, hl("q2", dur=1.5)), (.7, set_("q2", tex=r"{\color{orange}{\{}}2{\color{orange}{\}}}\in B\;?")), gap=.8)

# ---- intuition: a set is a box
V.line("Think of a set as a box with things inside. This is box B. It holds a two and a three.",
       r"A *set* is a box with things inside.",
       (0, clear()), (.1, add("B", "shape", kind="rect", w=620, h=270, x=BX, y=410, color=0)), (.42, add("Bl", "tex", tex=r"B", x=105, y=440, size=90, align="center", color=0)),
       (.7, tile("b2", "2", 270, 345)), (.87, tile("b3", "3", 540, 345)), (.95, add("o0", "tex", tex=r"B=\{2,3\}", x=960, y=440, size=104)),
       head=("The idea", "A set is a box"))
V.line("The things inside are its elements. Order doesn't matter, and repeats don't count.",
       r"The things inside are the *elements*. No order, no repeats.",
       (.1, hl("b2", dur=1.6)), (.18, hl("b3", dur=1.6)), (.35, rm("o0")), (.4, add("o1", "tex", tex=r"\{2,3\}=\{3,2\}", x=960, y=400, size=88)),
       (.42, move("b2", x=540)), (.42, move("b3", x=270)), (.75, add("o2", "tex", tex=r"\{2,2,3\}=\{2,3\}", x=960, y=560, size=88)), gap=.8)

# ---- element
V.line("The sign that looks like an E means: is an element of. So open the box. Do you see a two? Yes.",
       r"*$\in$* asks: open the box, do you see *exactly this*?",
       (0, rm("o1", "o2")), (0, move("b2", x=270)), (0, move("b3", x=540)), (.12, add("s1", "tex", tex=r"2\in B", x=980, y=390, size=100)), (.2, pip("point", look=[1100, 360])),
       (.7, hl("b2", dur=2)), (.92, add("m1", "mark", kind="yes", x=1480, y=360, size=84)),
       head=("Element", "Do I see exactly this thing?"))
V.line("Now the set with two. The brackets make a new box, a small one, and the two sits in it.",
       r"$\{2\}$ is *a box* with a 2 in it, not the number 2.",
       (.1, add("S", "shape", kind="rect", w=230, h=210, x=BX, y=725, color=2)), (.1, add("Sl", "tex", tex=r"\{2\}", x=230, y=755, size=84, align="center", color=2)), (.8, tile("s2", "2", BX - 65, 660)))
V.line("Open B again. Is there a small box in there? No, just loose numbers. So this one is false.",
       r"Is there a *small box* inside $B$? No. So $\{2\}\notin B$.",
       (.02, add("s2t", "tex", tex=r"\{2\}\in B", x=980, y=550, size=100)), (.12, hl("B", dur=2)), (.4, pip("think")), (.55, hl("b2", dur=1.2)), (.55, hl("b3", dur=1.2)), (.9, add("m2", "mark", kind="no", x=1480, y=520, size=78)), gap=.9)

# ---- subset
V.line("But you can compare two boxes. Subset means: everything in the small box is also in the big box.",
       r"*$\subseteq$* asks: is *everything* in this box also in that box?",
       (.1, hl("S", dur=2.5)), (.35, add("s3t", "tex", tex=r"\{2\}\subseteq B", x=980, y=710, size=100)), (.75, hl("B", dur=2)),
       head=("Subset", "Tip out the small box"))
V.line("So tip out the small box. Out comes a two. Is two in B? Yes. So this is true.",
       r"Tip it out: a 2. Is $2\in B$? Yes. So *$\{2\}\subseteq B$*.",
       (.15, add("t2", "box", x=BX - 65, y=660, w=130, h=130, value="2", size=76, color=2, over=True)), (.32, move("t2", x=270, y=345)), (.6, hl("b2", dur=2)), (.85, add("m3", "mark", kind="yes", x=1480, y=680, size=84)), (.9, pip("nod")), gap=1)

V.line("Another pair: [A] holds one, two, three. Is B a subset of A? The two is there, the three is there. Yes.",
       r"$B\subseteq A$: 2 is there, 3 is there.",
       (0, clear()), (.08, add("A", "shape", kind="rect", w=700, h=230, x=560, y=375, color=1)), (.08, add("Al", "tex", tex=r"A", x=135, y=405, size=90, align="center", color=1)),
       (.18, tile("a1", "1", 270, 310)), (.23, tile("a2", "2", 495, 310)), (.29, tile("a3", "3", 720, 310)),
       (.4, add("B", "shape", kind="rect", w=700, h=230, x=560, y=725, color=0)), (.4, add("Bl", "tex", tex=r"B", x=135, y=755, size=90, align="center", color=0)), (.42, tile("b2", "2", 495, 660)), (.44, tile("b3", "3", 720, 660)),
       (.5, add("t1", "tex", tex=r"B\subseteq A", x=1100, y=430, size=104)),
       (.66, add("u2", "arrow", **{"from": [560, 652], "to": [560, 448]}, color=3, width=8)), (.84, add("u3", "arrow", **{"from": [785, 652], "to": [785, 448]}, color=3, width=8)), (.95, add("n1", "mark", kind="yes", x=1580, y=395, size=84)))
V.line("Is A a subset of B? The one is not in B. A single missing element is enough: false.",
       r"*One* missing element is enough: $1\notin B$, so $A\not\subset B$.",
       (0, rm("u2", "u3")), (.05, add("t2", "tex", tex=r"A\subseteq B", x=1100, y=640, size=104)), (.36, hl("a1", dur=3)), (.4, set_("a1", color=4)), (.45, add("d1", "arrow", **{"from": [335, 448], "to": [335, 652]}, color=4, width=8)), (.62, pip("worried", say="1 !")), (.92, add("n2", "mark", kind="no", x=1580, y=605, size=78)), gap=.9)

# ---- the empty set
V.line("And the empty set? That's an empty box. Is it a subset of B?",
       r"The *empty set* $\emptyset$ is an empty box. Is $\emptyset\subseteq B$?",
       (0, clear()), (.02, add("B", "shape", kind="rect", w=620, h=270, x=BX, y=410, color=0)), (.02, add("Bl", "tex", tex=r"B", x=105, y=440, size=90, align="center", color=0)), (.02, tile("b2", "2", 270, 345)), (.02, tile("b3", "3", 540, 345)),
       (.3, add("S", "shape", kind="rect", w=230, h=210, x=BX, y=725, color=2, dash=True)), (.1, add("Sl", "tex", tex=r"\emptyset", x=260, y=755, size=90, align="center", color=2)), (.75, add("t", "tex", tex=r"\emptyset\subseteq B", x=1040, y=430, size=110)),
       (.8, pip("think")), head=("A special case", "The empty box"))
V.line("Tip it out: nothing falls out. So nothing can be missing from B. The empty set is a subset of every set.",
       r"Nothing falls out, so nothing is missing: *$\emptyset$ is a subset of every set*.",
       (.05, hl("S", dur=2.5)), (.45, hl("B", dur=1.5)), (.6, add("m", "mark", kind="yes", x=1590, y=395, size=84)), (.75, add("tt", "tex", tex=r"\emptyset\subseteq X\ \text{for every }X", x=940, y=640, size=80)), (.85, pip("nod")), gap=.9)

# ---- trap
V.line("Now the exam trap: a small box can itself lie inside a set. This C holds a one, and a box with a one.",
       r"The trap: $C=\{1,\{1\}\}$ really holds *a small box*.",
       (0, clear()), (.18, add("C", "shape", kind="rect", w=700, h=330, x=540, y=550, color=0)), (.18, add("Cl", "tex", tex=r"C", x=125, y=580, size=90, align="center", color=0)),
       (.6, tile("c1", "1", 260, 485)), (.76, add("K", "shape", kind="rect", w=220, h=220, x=700, y=550, color=2)), (.88, tile("k1", "1", 635, 485)), (.1, pip("worried")),
       head=("Watch out", "A box inside a box", 4))
V.line("So here the set with one is an element: you see that small box. And it's a subset too, because one is in C.",
       r"Here $\{1\}\in C$ *and* $\{1\}\subseteq C$: both true.",
       (.15, add("e1", "tex", tex=r"\{1\}\in C", x=1050, y=470, size=100)), (.4, hl("K", dur=2)), (.45, add("em1", "mark", kind="yes", x=1570, y=435, size=84)),
       (.62, add("e2", "tex", tex=r"\{1\}\subseteq C", x=1050, y=680, size=100)), (.85, hl("c1", dur=2)), (.9, add("em2", "mark", kind="yes", x=1570, y=645, size=84)), gap=.9)

# ---- takeaway
V.line("So, element: open the box and look for exactly that thing.",
       r"*$\in$*: look for *exactly that thing* in the box.",
       (0, clear()), (.1, add("r1", "tex", tex=r"\in", x=260, y=440, size=150, align="center", color="cyan")), (.3, add("r1t", "text", text="is exactly this thing in the box?", x=420, y=430, size=68)),
       head=("Remember", "Two different questions", 3))
V.line("Subset: tip out the first box and check every thing that falls out.",
       r"*$\subseteq$*: tip it out and *check every element*.",
       (.05, add("r2", "tex", tex=r"\subseteq", x=260, y=660, size=150, align="center", color="cyan")), (.3, add("r2t", "text", text="is everything from it in the other box?", x=420, y=650, size=68)), (.75, pip("cheer")))

V.notes(understand="A set is a box with things inside. x ∈ B asks whether exactly that thing lies in the box. A ⊆ B compares two boxes: is everything from the first also in the second?",
        remember=["x ∈ B: x itself is listed in B. A ⊆ B: every element of A is in B.",
                  "To show A ⊄ B, name **one** element of A that is not in B.",
                  "∅ ⊆ X and X ⊆ X for every set X. Order and repeats do not matter."],
        trap="Writing {2} ∈ {2, 3}. The box {2} is not in there, only the number 2. Correct: 2 ∈ {2, 3} and {2} ⊆ {2, 3}.",
        check=("D = {4, {5}}. True or false: 5 ∈ D, {5} ∈ D, {5} ⊆ D, {4} ⊆ D, ∅ ⊆ D?",
               "5 ∈ D is **F** (only the box {5} is in D). {5} ∈ D is **T**. {5} ⊆ D is **F**, because 5 ∉ D. {4} ⊆ D is **T**. ∅ ⊆ D is **T**."))
V.save()
