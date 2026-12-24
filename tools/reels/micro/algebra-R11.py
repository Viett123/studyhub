from dsl import *
V = Video("algebra-R11", topic="R11", title="Relations as matrices", next="Next: the four properties", poster=14)

# ---- hook: the past-paper question
V.line("This is from a real past exam. You get a matrix, and you have to list the relation.",
       r"Past exam (WS20/21): *list $R$*.",
       (.05, add("M", "table", rows=[["$M_R$", "black", "white", "orange"], ["mouse", "1", "0", "1"], ["case", "0", "1", "1"]], x=890, y=390, size=54, rowh=110, colw=[200, 210, 210, 230], vline=1)),
       (.1, add("g", "graph", nodes={"m": [230, 440], "c": [230, 680], "b": [660, 370], "w": [660, 560], "o": [660, 750]}, names={"m": "mouse", "c": "case", "b": "black", "w": "white", "o": "orange"}, color={"b": 2, "w": 2, "o": 2}, r=80, size=42)),
       (.05, pip("wave")), head=("The question", "Can you read this matrix?"))
V.line("A relation is a set of arrows, and a one means there's an arrow from the row to the column. So mouse goes to black, and to orange.",
       r"*1 = arrow* from row to column",
       (.05, hl("g", node=["m", "c"], dur=1.5)), (.15, hl("g", node=["b", "w", "o"], dur=1.5)), (.3, set_("M", mark=[[1, 1], [1, 3], [2, 2], [2, 3]], color="yellow")), (.72, set_("g", addEdge="m>b")), (.74, hl("g", edge="m>b", dur=1.6)), (.74, hl("M", row=1, col=1, dur=1.6)), (.92, set_("g", addEdge="m>o")), (.94, hl("g", edge="m>o", dur=1.6)), (.94, hl("M", row=1, col=3, dur=1.6)))
V.line("Case goes to white, and to orange. Four ones, four pairs. Done.",
       r"$(\text{mouse},\text{black}),(\text{mouse},\text{orange}),(\text{case},\text{white}),(\text{case},\text{orange})$",
       (.05, set_("g", addEdge="c>w")), (.08, hl("g", edge="c>w", dur=1.4)), (.08, hl("M", row=2, col=2, dur=1.4)), (.35, set_("g", addEdge="c>o")), (.38, hl("g", edge="c>o", dur=1.4)), (.38, hl("M", row=2, col=3, dur=1.4)), (.8, pip("nod")), gap=.9)

# ---- union, intersection
V.line("Why bother with matrices? Because every operation on arrows becomes easy work with zeros and ones. Take two relations, R and R prime.",
       r"Operations on arrows become *easy work with 0 and 1*.",
       (0, clear()), (.05, add("w0", "tex", tex=r"\cup\quad \cap\quad R^{-1}\quad S\circ R", x=960, y=560, size=120, align="center")), (.5, rm("w0")), (.62, add("a", "matrix", rows=[[1, 1], [0, 0], [1, 0]], x=150, y=330, size=92)), (.64, add("aa", "tex", tex="M_R", x=290, y=810, size=70, align="center", color=0)),
       (.8, add("b", "matrix", rows=[[1, 0], [0, 1], [1, 0]], x=720, y=330, size=92)), (.82, add("bb", "tex", tex="M_{R'}", x=860, y=810, size=70, align="center", color=0)),
       head=("The easy ones", "Place by place"))
cells = [[r, c] for r in range(3) for c in range(2)]
V.line("Union means the arrow is in R or in R prime. So go place by place, and take or.",
       r"$R\cup R'$: *or* at every place, $M_R\vee M_{R'}$",
       (.1, add("op", "tex", tex=r"\vee", x=575, y=560, size=90, align="center", color="cyan")), (.1, add("eq", "tex", tex="=", x=1150, y=560, size=90, align="center")),
       (.45, add("c", "matrix", rows=[[" ", " "], [" ", " "], [" ", " "]], x=1290, y=330, size=92, cellw=140)), 
       *[(.5 + .08 * k, set_("c", cell=[r, c], val=v)) for k, ((r, c), v) in enumerate(zip(cells, [1, 1, 0, 1, 1, 0]))],
       *[(.5 + .08 * k, hl(m, cell=[r, c], dur=.6)) for k, (r, c) in enumerate(cells) for m in ("a", "b")])
V.line("Intersection means in both. So now take and: a one only where both have a one.",
       r"$R\cap R'$: *and* at every place, $M_R\wedge M_{R'}$",
       (.05, set_("op", tex=r"\wedge")), (.45, set_("c", rows=[[1, 0], [0, 0], [1, 0]])), (.65, hl("a", cells=[[0, 0], [2, 0]], dur=2)), (.65, hl("b", cells=[[0, 0], [2, 0]], dur=2)), (.7, hl("c", cells=[[0, 0], [2, 0]], dur=2)), (.9, pip("nod")), gap=.8)
GI = dict(nodes={"a": [230, 400], "b": [230, 570], "c": [230, 740], "1": [530, 485], "2": [530, 655]}, names={k: f"${k}$" for k in "abc"}, color={"1": 2, "2": 2}, bend={"2>a": 0, "1>a": 0, "1>c": 0}, r=52, size=56)
V.line("The inverse turns every arrow around. Look at [a] to two: that's row one, column two.",
       r"$(a,2)$ sits in *row 1, column 2*.",
       (0, clear()), (.02, add("gi", "graph", edges=["a>1", "a>2", "c>1"], **GI)), (.05, add("a2", "matrix", rows=[[1, 1], [0, 0], [1, 0]], x=690, y=380, size=92)), (.08, add("aa2", "tex", tex="M_R", x=830, y=850, size=70, align="center", color=0)),
       (.5, hl("gi", edge="a>2", dur=3)), (.7, hl("a2", cell=[0, 1], dur=2.5)),
       head=("The inverse", "Swap rows and columns"))
V.line("Turned around, it's two to [a]: row two, column one. Rows and columns swap. That's the transpose.",
       r"$(2,a)$: *row 2, column 1*. So $M_{R^{-1}}=(M_R)^T$.",
       (.05, set_("gi", rmEdge=["a>1", "a>2", "c>1"])), (.08, set_("gi", addEdge=["1>a", "2>a", "1>c"], color="cyan")), (.1, hl("gi", edge="2>a", dur=3)),
       (.28, add("t", "matrix", rows=[[" ", " ", " "], [1, " ", " "]], x=1200, y=445, size=92, cellw=130)), (.3, hl("t", cell=[1, 0], dur=2)),
       (.55, set_("t", rows=[[1, 0, 1], [1, 0, 0]])), (.55, hl("a2", row=0, dur=1.5)), (.58, hl("t", col=0, dur=1.5)), (.8, add("tt", "tex", tex=r"(M_R)^T", x=1415, y=850, size=70, align="center", color="cyan")), (.9, pip("nod")), gap=.9)

# ---- composition
G = dict(nodes={"V": [140, 420], "N": [140, 660], "A": [365, 370], "O": [365, 540], "B": [365, 710], "So": [590, 420], "Sw": [590, 660]}, color={"A": 1, "O": 1, "B": 1, "So": 2, "Sw": 2}, r=50, size=46)
TR = [["$M_R$", "A", "O", "B"], ["V", "0", "0", "1"], ["N", "1", "1", "0"]]
TS = [["$M_S$", "So", "Sw"], ["A", "1", "1"], ["O", "1", "0"], ["B", "0", "1"]]
V.line("Now the big one: two steps in a row. People to fruits with R, then fruits to tastes with S.",
       r"$S\circ R$: people $\to$ fruits $\to$ tastes, *$R$ first*",
       (0, clear()), (.1, add("g", "graph", edges=["V>B", "N>A", "N>O"], **G)), (.4, add("R", "table", rows=TR, x=690, y=350, size=54, rowh=98, colw=[118, 86, 86, 86], vline=1)),
       (.7, set_("g", addEdge=["A>So", "A>Sw", "O>So", "B>Sw"])), (.72, add("S", "table", rows=TS, x=1136, y=350, size=54, rowh=98, colw=[118, 92, 92], vline=1)), (.05, pip("point", look=[1100, 500])),
       head=("Two steps", "Is there a middle stop?"))
V.line("Can N reach sour? Ask every fruit: does N go to it, and does it go on to sour?",
       r"$N$ to $So$? Ask *every fruit* in the middle.",
       (.02, add("P", "table", rows=[[" ", "So", "Sw"], ["V", " ", " "], ["N", " ", " "]], x=1508, y=350, size=54, rowh=98, colw=[90, 92, 92], vline=1)), (.08, hl("g", node=["N", "So"], dur=4)), (.4, hl("R", row=2, dur=3)), (.7, hl("S", col=1, dur=2)), (.1, set_("P", cell=[2, 1], val="?")), (.1, pip("think")))
V.line("Apple: one and one, yes. Orange: one and one, yes. Banana: zero and zero, no.",
       r"Apple *yes*, orange *yes*, banana no.",
       (.02, add("w", "tex", tex=r"\cssId{a}{(1\wedge 1)}\vee \cssId{b}{(1\wedge 1)}\vee \cssId{c}{(0\wedge 0)}", x=700, y=835, size=70, hide=["b", "c"])),
       (.02, hl("R", row=2, col=1, dur=1.7)), (.02, hl("S", row=1, col=1, dur=1.7)), (.02, hl("g", edge=["N>A", "A>So"], dur=1.7)),
       (.36, set_("w", show="b")), (.36, hl("R", row=2, col=2, dur=1.7)), (.36, hl("S", row=2, col=1, dur=1.7)), (.36, hl("g", edge=["N>O", "O>So"], dur=1.7)),
       (.7, set_("w", show="c")), (.7, hl("R", row=2, col=3, dur=1.7)), (.7, hl("S", row=3, col=1, dur=1.7)), (.7, hl("g", node="B")))
V.line("At least one yes, so write a one. Not two! We only ask if there's a way, not how many.",
       r"*1, not 2*: is there a way, yes or no?",
       (.15, set_("P", cell=[2, 1], val="1")), (.35, set_("P", mark=[[2, 1]], color="yellow")), (.45, pip("nod", say="1")), (.6, hl("P", row=2, col=1, dur=2.5)), gap=.9)
V.line("It's row times column like always, but with and for times, and or for plus. That's the Boolean product.",
       r"*Boolean product* $\odot$: $\wedge$ for $\cdot$, $\vee$ for $+$",
       (.1, hl("R", row=2, dur=2)), (.2, hl("S", col=1, dur=2)), (.45, set_("w", tex=r"\cdot\to\wedge\qquad +\to\vee")), (.45, add("o1", "tex", tex=r"\odot", x=1101, y=565, size=60, align="center", color="cyan")), (.8, add("o2", "tex", tex="=", x=1473, y=565, size=60, align="center")))
V.line("The rest: V only reaches banana, and banana is only sweet. So V gets zero, one. N reaches sweet through apple: one.",
       r"$V$: *0 1*. $N$: *1 1*.",
       (.08, hl("R", row=1, col=3, dur=2.5)), (.08, hl("g", edge=["V>B"], dur=2.8)), (.3, hl("S", row=3, col=2, dur=2)), (.3, hl("g", edge="B>Sw", dur=1.8)), (.5, set_("P", cell=[1, 1], val="0")), (.57, set_("P", cell=[1, 2], val="1")),
       (.78, hl("g", edge=["N>A", "A>Sw"], dur=2)), (.78, hl("R", row=2, col=1, dur=2)), (.78, hl("S", row=1, col=2, dur=2)), (.92, set_("P", cell=[2, 2], val="1")), gap=.9)

V.line("Watch the order. S circle R means R first. So the matrix of R comes first too, on the left.",
       r"$M_{S\circ R}=$ *$M_R\odot M_S$*, $R$ first",
       (0, clear()), (.05, add("bad", "tex", tex=r"M_{S\circ R}=M_S\odot M_R", x=960, y=430, size=110, align="center")), (.3, cross("bad")), (.3, pip("worried")),
       (.5, add("good", "tex", tex=r"M_{S\circ R}=\cssId{r}{M_R}\odot M_S", x=960, y=660, size=130, align="center", color="cyan")), (.8, hl("good", part="r", dur=2)), gap=.9,
       head=("Watch out", "The matrices keep the walking order", 4))
V.line("Remember: union is or, intersection is and, inverse is transpose.",
       r"*or*, *and*, *transpose*",
       (0, clear()), (.15, add("k", "table", rows=[["Relation", "Matrix"], [r"$R\cup S$", r"$M_R\vee M_S$"], [r"$R\cap S$", r"$M_R\wedge M_S$"], [r"$R^{-1}$", r"$(M_R)^T$"], [r"$S\circ R$", r"$M_R\odot M_S$"]], x=460, y=260, size=60, rowh=112, colw=[440, 560], vline=1, n=1)),
       (.2, set_("k", n=2)), (.5, set_("k", n=3)), (.8, set_("k", n=4)), head=("Remember", "One table for your sheet", 3))
V.line("And two steps is the Boolean product, with the first relation on the left.",
       r"Two steps: *Boolean product*, first relation on the left.",
       (.1, set_("k", n=5)), (.4, hl("k", row=4, dur=3)), (.7, pip("cheer")))
V.notes(understand="The matrix of a relation is a table of its arrows: 1 for an arrow, 0 for none. So every operation on arrows turns into a simple job with 0s and 1s.",
        remember=["Row = start, column = end. Union = OR, intersection = AND (place by place), inverse = transpose.",
                  "Boolean product ⊙: row times column with ∧ instead of · and ∨ instead of +. Entries are only 0 or 1.",
                  "M_{S∘R} = M_R ⊙ M_S: the relation you use first stands on the left."],
        trap="Writing M_S ⊙ M_R for S ∘ R. The matrices stand in walking order: R first. And 1 ∨ 1 is 1, never 2.",
        check=("Compute [1 0; 1 1] ⊙ [0 1; 1 0]. If the first matrix belongs to R and the second to S, both on {1, 2}, which relation did you find? List it.",
               "Row 1: (1∧0)∨(0∧1) = 0, (1∧1)∨(0∧0) = 1. Row 2: (1∧0)∨(1∧1) = 1, (1∧1)∨(1∧0) = 1. Result [0 1; 1 1] is the matrix of S ∘ R = {(1,2), (2,1), (2,2)}."))
V.save()
