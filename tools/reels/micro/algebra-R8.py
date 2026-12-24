from dsl import *
V = Video("algebra-R8", topic="R8", title="What is a relation?", next="Next: operations on relations", poster=12)

# ---- hook: arrows between people and fruits
P = {"An": [250, 380], "Be": [250, 560], "Ch": [250, 740], "f1": [760, 380], "f2": [760, 560], "f3": [760, 740]}
NM = {"An": "Anna", "Be": "Ben", "Ch": "Chloe", "f1": " ", "f2": " ", "f3": " "}
OR = {k: 2 for k in ("f1", "f2", "f3")}
V.line("Anna likes apples and bananas. Chloe likes bananas. And Ben? Ben likes nothing.",
       r"Who likes what? *Arrows* show it.",
       (0, add("g", "graph", nodes=P, names=NM, color=OR, r=66, size=38)),
       (.02, add("i1", "icon", name="apple", x=760, y=380, size=74)), (.04, add("i2", "icon", name="citrus", x=760, y=560, size=74)), (.06, add("i3", "icon", name="banana", x=760, y=740, size=74)),
       (.2, set_("g", addEdge="An>f1")), (.36, set_("g", addEdge="An>f3")), (.55, set_("g", addEdge="Ch>f3")), (.8, hl("g", node="Be", dur=2)), (.05, pip("wave")),
       head=("The question", "Who goes with what?"))
V.line("The picture is clear. But how do you write it down exactly? Turn each arrow into a pair.",
       r"Turn each arrow into a *pair*.",
       (.35, pip("think")), (.75, add("p0", "text", text=r"(start, end)", x=1330, y=330, size=62, align="center", color="cyan")))
V.line("Start first, then end. Anna, apple. Anna, banana. Chloe, banana. Three arrows, three pairs.",
       r"3 arrows, *3 pairs*.",
       (.05, hl("p0", dur=2)),
       (.25, add("p1", "text", text="(Anna, apple)", x=1330, y=460, size=64, align="center")), (.25, hl("g", edge="An>f1")),
       (.43, add("p2", "text", text="(Anna, banana)", x=1330, y=570, size=64, align="center")), (.43, hl("g", edge="An>f3")),
       (.6, add("p3", "text", text="(Chloe, banana)", x=1330, y=680, size=64, align="center")), (.6, hl("g", edge="Ch>f3")), (.85, pip("nod")))
V.line("That's the whole idea. A relation is a set of pairs. One pair for every arrow.",
       r"A *relation* is a *set of pairs*.",
       (.4, set_("p0", text=r"$R=\{$ these pairs $\}$")), (.75, hl("g", edge=["An>f1", "An>f3", "Ch>f3"], dur=2)), gap=.9,
       head=("The idea", "A relation is a set of arrows"))
allE = [f"{a}>{b}" for a in ("An", "Be", "Ch") for b in ("f1", "f2", "f3")]
rest = [e for e in allE if e not in ("An>f1", "An>f3", "Ch>f3")]
V.line("In symbols: the left set is X, the right set is Y. X cross Y holds every arrow you could draw. Three times three, so nine.",
       r"$X\times Y$: *every possible* arrow, $3\cdot 3=9$.",
       (0, rm("p0", "p1", "p2", "p3")), (.15, add("x", "tex", tex="X", x=100, y=585, size=84, align="center", color=0)), (.25, add("y", "tex", tex="Y", x=910, y=585, size=84, align="center", color=2)),
       (.45, add("t1", "tex", tex=r"X\times Y", x=1390, y=440, size=110, align="center")), (.55, set_("g", addEdge=rest, dash=True, color="dim")),
       (.85, add("t2", "tex", tex=r"3\cdot 3=9\text{ arrows}", x=1390, y=570, size=76, align="center")))
V.line("A relation from X to Y picks some of those arrows. It's a subset of X cross Y. Even none, or all of them, is allowed.",
       r"$R\subseteq X\times Y$: *pick some* of the arrows.",
       (.1, set_("g", rmEdge=rest)), (.2, hl("g", edge=["An>f1", "An>f3", "Ch>f3"], dur=2.5)), (.45, rm("t2")), (.47, set_("t1", tex=r"R\subseteq X\times Y")), (.55, pip("nod")), gap=.9)

# ---- three views on the lesson's example a > b
Q = {**{f"a{i}": [230, 170 + 155 * i] for i in range(1, 5)}, **{f"b{i}": [700, 247 + 155 * i] for i in range(1, 4)}}
QN = {k: k[1] for k in Q}
V.line("Now an exam style one. Take the numbers one to four on the left, one to three on the right. Draw an arrow when the left number is bigger.",
       r"$(a,b)\in R$ when *$a>b$*.",
       (0, clear()), (.1, add("G", "graph", nodes=Q, names=QN, color={f"b{i}": 2 for i in range(1, 4)}, r=52, size=54)),
       (.7, add("rule", "tex", tex=r"a>b", x=1330, y=560, size=130, align="center")), (.7, pip("point", look=[1330, 560])),
       head=("Example", "One relation, three views"))
rows = [[" ", "1", "2", "3"], ["1", "0", "0", "0"], ["2", "1", "0", "0"], ["3", "1", "1", "0"], ["4", "1", "1", "1"]]
V.line("Next to it we build a matrix: a table of zeros and ones. Each row is a start, each column is an end. One means arrow, zero means no arrow.",
       r"Matrix: row = start, column = end, *1 = arrow*.",
       (0, rm("rule")), (.08, add("M", "table", rows=rows, x=960, y=250, size=54, rowh=88, colw=[130, 130, 130, 130], vline=1, n=1)),
       (.45, hl("G", node=["a1", "a2", "a3", "a4"])), (.62, hl("G", node=["b1", "b2", "b3"])), (.62, hl("M", row=0)), gap=.7)
V.line("One isn't bigger than one, two or three. No arrows, so a row of zeros.",
       r"Start 1: no arrows, so *0 0 0*.",
       (.05, hl("G", node="a1", dur=3)), (.7, set_("M", n=2)))
V.line("Two is bigger than one, and nothing else. One arrow, and a one in column one.",
       r"$2>1$: one arrow, *one 1*.",
       (.1, set_("G", addEdge="a2>b1")), (.55, set_("M", n=3)), (.62, hl("G", edge="a2>b1", dur=2.2)), (.62, hl("M", row=2, col=1, dur=2.2)), (.7, pip("nod")))
V.line("Three is bigger than one and two. Four is bigger than all three.",
       r"$3>1,2$ and $4>1,2,3$",
       (.08, set_("G", addEdge=["a3>b1", "a3>b2"])), (.3, set_("M", n=4)), (.32, hl("M", row=3)), (.32, hl("G", edge=["a3>b1", "a3>b2"])),
       (.58, set_("G", addEdge=["a4>b1", "a4>b2", "a4>b3"])), (.8, set_("M", n=5)), (.85, hl("M", row=4)), (.85, hl("G", edge=["a4>b1", "a4>b2", "a4>b3"])), gap=.8)
V.line("Now list the pairs. Read each one in the matrix as row, then column.",
       r"Each 1 is a pair *(row, column)*.",
       (.3, add("L", "steps", lines=[r"R=\{&(2,1),(3,1),(3,2),", r"&(4,1),(4,2),(4,3)\}"], n=2, x=960, y=765, size=56, lh=.3)),
       *[(.35 + .1 * k, hl("M", row=r, col=c, dur=.8)) for k, (r, c) in enumerate([(2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (4, 3)])],
       *[(.35 + .1 * k, hl("G", edge=f"a{r}>b{c}", dur=.8)) for k, (r, c) in enumerate([(2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (4, 3)])], gap=.8)
V.line("Six arrows, six ones, six pairs. Three views of the same relation.",
       r"6 arrows = 6 ones = 6 pairs: *the same relation*.",
       (.05, hl("G", edge=["a2>b1", "a3>b1", "a3>b2", "a4>b1", "a4>b2", "a4>b3"], dur=1.2)), (.25, set_("M", mark=[[2, 1], [3, 1], [3, 2], [4, 1], [4, 2], [4, 3]], color="yellow")), (.4, hl("L")), (.7, pip("cheer")), gap=1)

# ---- counting
V.line("How many relations are there from a two element set to a three element set? The matrix tells you.",
       r"How many relations with $|X|=2$, $|Y|=3$?",
       (0, clear()), (.25, add("C", "matrix", rows=[["?", "?", "?"], ["?", "?", "?"]], x=230, y=340, size=130)), (.4, pip("think")),
       head=("How many?", "Count the matrices"))
V.line("Two rows, three columns, so six places. Each place is a free choice: zero or one, arrow or no arrow.",
       r"6 places, each one *0 or 1*.",
       (.1, hl("C", row=0)), (.25, hl("C", col=0)), (.4, add("c1", "tex", tex=r"2\cdot 3=6\text{ places}", x=1000, y=430, size=84)),
       (.55, set_("C", rows=[["1", "0", "1"], ["0", "1", "1"]])), (.75, set_("C", rows=[["0", "0", "1"], ["1", "0", "0"]])), (.92, set_("C", rows=[["1", "1", "0"], ["0", "0", "1"]])))
V.line("Two choices, six times. Two to the power six, that's sixty-four relations.",
       r"$2^6=$ *64 relations*",
       (.05, add("c2", "tex", tex=r"2\cdot 2\cdot 2\cdot 2\cdot 2\cdot 2", x=1000, y=570, size=84)), (.45, add("c3", "tex", tex=r"=2^6=64", x=1000, y=710, size=100, color="cyan")), (.8, pip("nod", say="64")), gap=1)

# ---- trap + takeaway
V.line("The usual mistake is to answer six. Six is the number of possible arrows. Each arrow can be in or out, and that's what gives sixty-four.",
       r"6 counts the *arrows*, $2^6$ counts the *relations*.",
       (0, clear()), (.08, add("b", "tex", tex=r"2\cdot 3=6", x=480, y=500, size=130, align="center")), (.22, cross("b")), (.24, pip("worried")),
       (.45, add("bt", "text", text="possible arrows", x=480, y=640, size=60, align="center")),
       (.75, add("ok", "tex", tex=r"2^{2\cdot 3}=64", x=1330, y=500, size=130, align="center", color="cyan")), (.85, add("ot", "text", text="relations", x=1330, y=640, size=60, align="center")),
       head=("Watch out", "Arrows or relations?", 4), gap=.9)
V.line("So: an arrow, a pair, and a one in the matrix are the same thing. A relation is just the set of them.",
       r"arrow = pair = 1. A relation is *a set of pairs*.",
       (0, clear()), (.1, add("e1", "graph", nodes={"x": [230, 440], "y": [530, 440]}, names={"x": "$x$", "y": "$y$"}, color={"y": 2}, edges=["x>y"], r=62, size=64)),
       (.2, add("q1", "text", text="=", x=690, y=462, size=80, align="center")), (.22, add("e2", "tex", tex=r"(x,y)\in R", x=980, y=465, size=100, align="center")),
       (.36, add("q2", "text", text="=", x=1270, y=462, size=80, align="center")), (.4, add("e3", "matrix", rows=[["1"]], x=1510, y=365, size=110, align="center")),
       head=("Remember", "Three ways to say it", 3))
V.line("And with m starts and n ends, there are two to the power m times n relations.",
       r"$|X|=m$, $|Y|=n$: *$2^{m\cdot n}$ relations*.",
       (.45, add("f", "tex", tex=r"2^{\,m\cdot n}\text{ relations}", x=870, y=720, size=110, align="center", color="cyan")), (.75, pip("cheer")))
V.notes(understand="A relation from X to Y is just a set of pairs (x, y): the arrows you decide to draw. Pairs, arrows and a 0/1 matrix are three ways to write the same thing.",
        remember=["R ⊆ X × Y. (x, y) ∈ R means: there is an arrow from x to y.",
                  "Matrix: row = start, column = end, 1 = arrow. The number of 1s is the number of pairs.",
                  "From m elements to n elements there are 2^(m·n) relations, because each possible arrow is in or out."],
        trap="Answering m·n for the number of relations. That is only the number of possible arrows; each one can be in or out, so the answer is 2^(m·n).",
        check=("On X = {2, 3, 6} let (x, y) ∈ R when x divides y. (a) List R. (b) How many relations on X are there in total?",
               "(a) R = {(2,2), (2,6), (3,3), (3,6), (6,6)}. (b) X × X has 3·3 = 9 pairs, so there are 2⁹ = 512 relations."))
V.save()
