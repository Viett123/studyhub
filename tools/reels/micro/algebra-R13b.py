from dsl import *
V = Video("algebra-R13b", topic="R13", title="Classes and partitions", part="Part 2 of 2", next="Next: closures", poster=9)
L3 = ["1>1", "3>3", "5>5", "1>3", "3>1", "3>5", "5>3", "1>5", "5>1"]; L2 = ["2>2", "4>4", "2>4", "4>2"]

# ---- hook
V.line("Here is an equivalence relation on the numbers one to five. Thirteen arrows. It looks like a mess.",
       r"An equivalence relation on $\{1,2,3,4,5\}$: 13 arrows, a *mess*.",
       (0, add("m", "graph", nodes={"1": [960, 375], "2": [1290, 505], "3": [1160, 740], "4": [760, 740], "5": [630, 505]}, edges=L3 + L2, stagger=.16, r=54, size=54)),
       (.15, pip("wave")), (.8, pip("worried")),
       head=("The question", "What is hiding in these arrows?"))
V.line("Now move the points, and keep every arrow. The mess falls apart into two islands.",
       r"Same arrows, points moved: *two islands*.",
       (.05, rm("m")), (.12, add("A", "graph", nodes={"1": [560, 420], "3": [330, 690], "5": [790, 690]}, edges=L3, stagger=.03, r=62, size=58)),
       (.12, add("B", "graph", nodes={"2": [1200, 560], "4": [1500, 560]}, edges=L2, stagger=.03, r=62, size=58)),
       (.6, add("SA", "shape", kind="rect", x=560, y=572, w=840, h=610, color=0)), (.75, add("SB", "shape", kind="rect", x=1350, y=572, w=640, h=400, color=2)), (.85, pip("wow")), gap=.8)

# ---- intuition: classes
V.line("That always happens. An equivalence relation means same kind. So it sorts the set into boxes, one box for each kind.",
       r"\"Same kind\" sorts the set into *boxes*, one per kind.".replace('\\"', '"'),
       (.55, hl("SA", dur=2)), (.75, hl("SB", dur=2)), (.3, pip("nod")),
       head=("The idea", "One box for each kind"))
V.line("The box of one is called its equivalence class. It holds everything related to one: that's one, three and five.",
       r"The *class* of 1, everything related to 1: $[1]=\{1,3,5\}$.",
       (.05, hl("A", node="1")), (.25, add("c1", "tex", tex=r"[1]=\{1,3,5\}", x=1350, y=320, size=80, align="center")), (.75, hl("A", node="1")), (.82, hl("A", node="3")), (.9, hl("A", node="5")))
V.line("Three sits in the same box. So the class of three is the same set. One box, with three names.",
       r"One box, three names: *$[1]=[3]=[5]$*.",
       (.05, hl("A", node="3")), (.4, set_("c1", tex=r"[1]=[3]=[5]")), (.85, pip("nod")), gap=.8)

# ---- why boxes never overlap
V.line("But why can two boxes never overlap? Let's try it. The box of [a] and the box of b share one element, c.",
       r"Try it: $[a]$ and $[b]$ share one element $c$.",
       (0, clear()), (.02, add("E1", "shape", rx=400, ry=230, x=680, y=570, color=0)), (.05, add("g", "graph", nodes={"a": [460, 610], "c": [960, 610], "b": [1460, 610]}, names={"a": "$a$", "b": "$b$", "c": "$c$"}, bend={"a>b": -.2}, r=60, size=70)),
       (.35, add("E2", "shape", rx=400, ry=230, x=1240, y=570, color=2)), (.1, pip("think")), (.9, hl("g", node="c")),
       head=("Why", "Can two boxes overlap?"))
V.line("c is in the box of [a], so [a] is related to c. c is also in the box of b, so b is related to c.",
       r"$c\in[a]$ means $a\sim c$. And $c\in[b]$ means $b\sim c$.",
       (.3, set_("g", addEdge="a>c", color="cyan")), (.8, set_("g", addEdge="b>c", color="cyan")))
V.line("Symmetric: the second arrow also runs back, from c to b.",
       r"*Symmetric*: also $c\sim b$.",
       (.4, set_("g", addEdge="c>b", color="yellow")))
V.line("Now go from [a] to c to b. Transitive gives the shortcut: [a] is related to b.",
       r"$a\to c\to b$. *Transitive*: $a\sim b$.",
       (.1, hl("g", edge="a>c")), (.25, hl("g", edge="c>b")), (.55, set_("g", addEdge="a>b", color=3)), (.8, pip("wow")))
V.line("So [a] and b are the same kind. The two boxes were one box all along.",
       r"Same kind, so *$[a]=[b]$*: it was one box all along.",
       (.4, rm("E1", "E2")), (.42, add("E3", "shape", kind="rect", x=960, y=560, w=1300, h=540, color=3)), (.75, pip("cheer")))
V.line("Two classes that touch are equal. Otherwise they share nothing.",
       r"Two classes are *equal* or *disjoint* (share nothing).",
       (.1, hl("E3", dur=2.5)), gap=.95)

# ---- partition, back and forth
V.line("Boxes that cover everything, never overlap, and are never empty: that is called a partition.",
       r"*Partition*: covers everything, no overlap, no empty box.",
       (0, clear()), (.1, add("P", "tex", tex=r"\{1,2,3,4,5\}=\color{blue}{\{1,3,5\}}\;\cup\;\color{orange}{\{2,4\}}", x=960, y=350, size=84, align="center")),
       (.2, add("k1", "text", text="covers everything", x=960, y=510, size=64, align="center")), (.42, add("k2", "text", text="no overlap", x=960, y=630, size=64, align="center")), (.65, add("k3", "text", text="no empty box", x=960, y=750, size=64, align="center")), (.85, pip("nod")),
       head=("Exam task", "From the boxes back to the pairs"))
V.line("It works backwards too. If you get the boxes, the relation is every pair inside a box. How many pairs is that?",
       r"Backwards: the relation is *every pair inside a box*. How many?",
       (0, rm("k1", "k2", "k3")), (.2, move("P", y=300, s=.75)), (.35, add("M", "matrix", rows=[[0] * 5 for _ in range(5)], x=240, y=425, size=60)),
       *[(.4, add(f"h{j}", "text", text=v, x=304 + 91.2 * j, y=405, size=46, align="center", color=0 if j < 3 else 2)) for j, v in enumerate("13524")],
       *[(.4, add(f"v{j}", "text", text=v, x=200, y=484 + 85.2 * j, size=46, align="center", color=0 if j < 3 else 2)) for j, v in enumerate("13524")], (.8, pip("think")))
V.line("In the first box, each of the three numbers is related to all three. Three times three is nine.",
       r"Box 1: $3$ numbers, each related to all $3$: *$3\cdot 3=9$*.",
       *[(.15 + .15 * i, set_("M", row=i, vals=[1, 1, 1, 0, 0])) for i in range(3)],
       (.62, set_("M", mark=[[i, j] for i in range(3) for j in range(3)], color=0)), (.7, add("s", "steps", lines=[r"3\cdot 3&=9", r"2\cdot 2&=4", r"9+4&=13"], n=1, x=1080, y=510, size=96)))
V.line("In the second box: two times two is four. Together, thirteen. Our thirteen arrows.",
       r"Box 2: $2\cdot 2=4$. Together *13 pairs*.",
       (.05, set_("M", row=3, vals=[0, 0, 0, 1, 1])), (.15, set_("M", row=4, vals=[0, 0, 0, 1, 1])), (.25, set_("M", mark=[[i, j] for i in (3, 4) for j in (3, 4)], color=2)), (.35, set_("s", n=2)), (.6, set_("s", n=3)), (.85, pip("cheer", say="13")), gap=.95)

# ---- classes mod 5
X = lambda i: 290 + 335 * i
V.line("For remainders mod five there are five kinds. So five boxes, and every whole number lands in exactly one.",
       r"Mod 5: five remainders, so *five classes*.",
       (0, clear()), *[(.12 + .07 * i, add(f"b{i}", "shape", kind="rect", x=X(i), y=530, w=300, h=350, color=i)) for i in range(5)],
       *[(.14 + .07 * i, add(f"l{i}", "tex", tex=rf"[{i}]", x=X(i), y=325, size=64, align="center")) for i in range(5)],
       *[(.55 + .03 * i, add(f"n{i}", "text", text=str(i), x=X(i), y=440, size=60, align="center")) for i in range(5)],
       *[(.75 + .03 * i, add(f"n{i+5}", "text", text=str(i + 5), x=X(i), y=545, size=60, align="center")) for i in range(5)],
       head=("Classes mod 5", "Sort by remainder"))
V.line("Where does minus three go? Minus three is minus one times five, plus two. Remainder two, so box two.",
       r"$-3=(-1)\cdot 5+2$, so *$-3\in[2]$*.",
       (.1, add("q", "tex", tex=r"-3=(-1)\cdot 5+\cssId{r}{2}", x=960, y=825, size=84, align="center")), (.05, pip("think")),
       (.7, hl("q", part="r")), (.8, add("n10", "text", text="$-3$", x=X(2), y=650, size=60, align="center", color="yellow")), (.85, hl("b2", dur=2)), gap=.9)

# ---- trap + takeaway
V.line("The trap. Is this a partition of one to six? No. Two sits in two boxes.",
       r"The trap: $2$ sits in *two* boxes, so no partition.",
       (0, clear()), (.12, add("t", "tex", tex=r"\{1,2\},\;\{2,3\},\;\{4,5,6\}", x=960, y=340, size=96, align="center")),
       (.3, add("e1", "shape", rx=215, ry=140, x=510, y=620, color=0)), (.3, add("e2", "shape", rx=215, ry=140, x=770, y=620, color=2)), (.3, add("e3", "shape", rx=250, ry=140, x=1310, y=620, color=3)),
       (.35, add("u", "graph", nodes={"1": [420, 620], "2": [640, 620], "3": [860, 620], "4": [1160, 620], "5": [1310, 620], "6": [1460, 620]}, r=48, size=50)),
       (.65, set_("u", node="2", color=4)), (.7, cross("t")), (.7, pip("worried")),
       head=("Watch out", "Every element in exactly one box", 4), gap=.9)
V.line("So: same kind, same box. To find the partition, ask which kinds there are.",
       r"*Same kind, same box.* Ask: which kinds are there?",
       (0, clear()), (.05, add("r1", "text", text="1.  which kinds are there? one box each", x=200, y=400, size=68)),
       head=("Remember", "Same kind, same box", 3))
V.line("And to count the pairs, square the size of each box and add.",
       r"Pairs: *square each box size and add*.",
       (.1, add("r2", "text", text="2.  every element in exactly one box", x=200, y=530, size=68)), (.35, add("r3", "text", text=r"3.  pairs: $3^2+2^2=13$", x=200, y=660, size=68)), (.75, pip("cheer")))

V.notes(understand="An equivalence relation sorts a set into boxes of the same kind, called classes. Two classes that share one element are the same class, so the boxes never overlap: they form a partition.",
        remember=["[a] = all elements related to a. For an equivalence relation, a ~ b means exactly [a] = [b].",
                  "Partition: the blocks cover the whole set, never overlap and are never empty.",
                  "Number of pairs in the relation = sum of the squared block sizes."],
        trap="Listing blocks that overlap or leave an element out. Check that every element appears exactly once.",
        check=("A₃ is the set of bit strings of length 3, and s ~ t when s and t have the same number of 1s. Give the partition of A₃ and the number of pairs in the relation.",
               "Kinds: zero, one, two or three 1s. Blocks: {000}, {001, 010, 100}, {011, 101, 110}, {111}. Pairs: 1² + 3² + 3² + 1² = **20**."))
V.save()
