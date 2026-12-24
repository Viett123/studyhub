from dsl import *
V = Video("algebra-R3", topic="R3", title="Union, intersection, difference", next="Next: set laws", poster=11)

CX, CY = 480, 560                          # the Venn picture stays on the left the whole time
POS = {"2": (262, 520), "5": (262, 660), "1": (480, 520), "3": (480, 660), "4": (698, 520), "6": (698, 660)}
def num(v, color=None): return add("n" + v, "text", text=v, x=POS[v][0], y=POS[v][1], size=72, align="center", over=True)
def venn(**k): return add("v", "venn", x=CX, y=CY, r=215, labels=["$X$", "$Y$"], over=True, **k)
def lit(*v): return [(.5 + .1 * i, hl("n" + q, dur=2)) for i, q in enumerate(v)]
R1, R2, R3 = 370, 520, 670                 # baselines on the right

# ---- hook
V.line("You search for a job. Python or Java. Python and Java. Python, but not Java. Three searches, three different lists.",
       r"Three searches, three *different lists*.",
       (0, add("ic", "icon", name="search", x=430, y=540, size=330, color="cyan")), (.02, pip("wave")),
       (.2, add("s1", "text", text="Python *or* Java", x=800, y=410, size=80)), (.4, add("s2", "text", text="Python *and* Java", x=800, y=560, size=80)), (.58, add("s3", "text", text="Python, *but not* Java", x=800, y=710, size=80)),
       head=("The question", "Or, and, but not"))
V.line("Sets work just like those filters. Take these two sets, and draw one circle for each.",
       r"$X=\{1,2,3,5\}$ and $Y=\{1,3,4,6\}$: one *circle* each.",
       (0, clear()), (.35, add("x", "tex", tex=r"X=\{1,2,3,5\}", x=1000, y=R1, size=88, color=0)), (.5, add("y", "tex", tex=r"Y=\{1,3,4,6\}", x=1000, y=R2, size=88, color=2)), (.75, venn()),
       head=("The idea", "One picture, every operation"))
V.line("Who is in both? One and three. They go in the middle, where the circles overlap.",
       r"In both: 1 and 3. They go in the *middle*.",
       (.25, num("1")), (.35, num("3")), (.6, set_("v", fill="and", color="yellow")), (.3, pip("point", look=[480, 560])))
V.line("Two and five are only in X. Four and six are only in Y.",
       r"2 and 5 *only in $X$*, 4 and 6 *only in $Y$*.",
       (0, set_("v", fill="none")), (.05, num("2")), (.18, num("5")), (.55, num("4")), (.68, num("6")), (.9, pip("nod")), gap=.9)

# ---- the four operations: colour a region
V.line("Now every operation is just a region to colour. Union means or: in X, or in Y, or in both.",
       r"*Union* $X\cup Y$: in $X$ *or* in $Y$ (or both).",
       (0, rm("x", "y")), (.45, add("o", "tex", tex=r"X\cup Y", x=1000, y=R1, size=110)), (.55, add("w", "text", text="in $X$ *or* in $Y$", x=1000, y=R2, size=72)), (.6, set_("v", fill="A", color="cyan")), (.88, set_("v", fill="or", color="cyan")),
       head=("Union", "Or: colour both circles"))
V.line("So we take everybody: one to six. And we write one and three only once.",
       r"$X\cup Y=\{1,2,3,4,5,6\}$. 1 and 3 are written *once*.",
       (.3, add("r", "tex", tex=r"\{1,2,3,4,5,6\}", x=1000, y=R3, size=96, color="cyan")), (.68, hl("n1", dur=2)), (.75, hl("n3", dur=2)), gap=.8)
V.line("Intersection means and. In X and also in Y. Only the middle: one and three.",
       r"*Intersection* $X\cap Y$: in $X$ *and* in $Y$.",
       (0, rm("r")), (.03, set_("o", tex=r"X\cap Y")), (.1, set_("w", text="in $X$ *and* in $Y$")), (.35, set_("v", fill="and", color="cyan")), (.7, hl("n1", dur=2)), (.78, hl("n3", dur=2)), (.8, add("r", "tex", tex=r"\{1,3\}", x=1000, y=R3, size=96, color="cyan")),
       head=("Intersection", "And: only the overlap"), gap=.8)
V.line("Next, the difference: in X, but not in Y. Take X, and cut away the part that is also in Y.",
       r"*Difference* $X\setminus Y$: in $X$ *but not* in $Y$.",
       (0, rm("r")), (.08, set_("o", tex=r"X\setminus Y")), (.2, set_("w", text="in $X$ *and not* in $Y$")), (.5, set_("v", fill="A", color="cyan")), (.75, set_("v", fill="diff", color="cyan")),
       head=("Difference", "But not: cut the overlap away"))
V.line("Two and five are left. And the other way round, Y without X, you get four and six. So order matters.",
       r"$X\setminus Y=\{2,5\}$, but $Y\setminus X=\{4,6\}$: *order matters*.",
       (.05, add("r", "tex", tex=r"\{2,5\}", x=1000, y=R3, size=96, color="cyan")), (.3, set_("v", fill="rdiff", color="cyan")), (.4, set_("o", tex=r"Y\setminus X")), (.4, set_("w", text="in $Y$ *and not* in $X$")), (.65, set_("r", tex=r"\{4,6\}")), (.9, pip("nod")), gap=.8)
V.line("Last one: the symmetric difference. In exactly one of the two. That's the exclusive or from logic.",
       r"*Symmetric difference* $X\oplus Y$: in *exactly one* of them.",
       (0, rm("r")), (.15, set_("o", tex=r"X\oplus Y")), (.4, set_("w", text="in *exactly one* of them")), (.5, set_("v", fill="sym", color="cyan")), (.8, pip("point", look=[1200, 480])),
       head=("Symmetric difference", "Exactly one: both sides, no middle"))
V.line("So take everything, and throw out the middle. Two, four, five, six.",
       r"Union without the middle: $(X\cup Y)\setminus(X\cap Y)=\{2,4,5,6\}$.",
       (.1, set_("v", fill="or", color="cyan")), (.4, set_("v", fill="sym", color="cyan")), (.55, add("r", "tex", tex=r"\{2,4,5,6\}", x=1000, y=R3, size=96, color="cyan")), gap=.9)

# ---- counting
V.line("One more thing. How big is the union? Four in X plus four in Y makes eight. But we only saw six!",
       r"$|X|+|Y|=4+4=8$. But the union has only *6* elements!",
       (0, rm("o", "w", "r")), (0, set_("v", fill="none")), (.3, set_("v", fill="A", color=0)), (.42, set_("v", fill="B", color=2)), (.35, add("c1", "tex", tex=r"|X|+|Y|=4+4=8", x=930, y=R1, size=84)), (.6, set_("v", fill="none")), (.8, pip("worried")),
       head=("Counting", "Don't count the middle twice"))
V.line("One and three were counted twice, once in each circle. So subtract the middle once: eight minus two is six.",
       r"The middle was counted *twice*: subtract it *once*.",
       (.1, set_("v", fill="and", color=4)), (.12, hl("n1", dur=2, color=4)), (.15, hl("n3", dur=2, color=4)), (.6, add("c2", "tex", tex=r"|X\cup Y|=|X|+|Y|-{\color{red}{|X\cap Y|}}", x=930, y=R2, size=70)), (.8, add("c3", "tex", tex=r"=4+4-{\color{red}{2}}=6", x=1130, y=R3, size=84)), (.9, pip("nod")), gap=.9)

# ---- trap + takeaway
V.line("The trap: in daily life, or often means just one of them. In maths, the union keeps the middle.",
       r"The trap: the union *keeps the middle*. Leaving it out gives $X\oplus Y$.",
       (0, rm("c1", "c2", "c3")), (.02, set_("v", fill="sym", color=4)), (.12, add("b", "tex", tex=r"X\cup Y=\{2,4,5,6\}", x=950, y=430, size=84)), (.3, pip("worried")), (.45, cross("b")), (.65, set_("v", fill="or", color=3)), (.75, add("g", "tex", tex=r"X\cup Y=\{1,2,3,4,5,6\}", x=950, y=640, size=76)),
       head=("Watch out", "Or includes both", 4), gap=.9)
V.line("So, in the exam: sort the numbers into the picture first. Middle, left, right.",
       r"First sort the numbers: *middle*, then *left*, then *right*.",
       (0, rm("b", "g")), (0, set_("v", fill="none")), (.62, set_("v", fill="and", color="cyan")), (.75, set_("v", fill="diff", color="cyan")), (.88, set_("v", fill="rdiff", color="cyan")), (.2, add("t1", "text", text="1.  sort: middle, left, right", x=960, y=430, size=60)),
       head=("Remember", "Sort first, then read off", 3))
V.line("Then read off the region. Or, and, but not, exactly one.",
       r"Then read off: *or*, *and*, *but not*, *exactly one*.",
       (.1, add("t2", "text", text="2.  read off the region", x=960, y=580, size=60)), (.38, set_("v", fill="or", color="cyan")), (.52, set_("v", fill="and", color="cyan")), (.66, set_("v", fill="diff", color="cyan")), (.85, set_("v", fill="sym", color="cyan")), (.9, pip("cheer")))

V.notes(understand="Two sets cut the picture into three regions: only X, both, only Y. Each operation just says which regions you keep, and each has a logic twin: ∪ is or, ∩ is and, \\ is and-not, ⊕ is exclusive or.",
        remember=["X ∪ Y: in X or Y or both. X ∩ Y: in both. X \\ Y: in X and not in Y. X ⊕ Y: in exactly one.",
                  "X ⊕ Y = (X \\ Y) ∪ (Y \\ X) = (X ∪ Y) \\ (X ∩ Y).",
                  "|X ∪ Y| = |X| + |Y| − |X ∩ Y|, because the middle is counted twice."],
        trap="Leaving the common elements out of the union. \"Or\" in maths includes both; only ⊕ throws the middle away.",
        check=("A = {2, 4, 6, 8, 10} and B = {3, 6, 9, 10}. Find A ∪ B, A ∩ B, A \\ B and A ⊕ B, and check the size of the union.",
               "Middle: {6, 10}. A ∪ B = {2, 3, 4, 6, 8, 9, 10}, A ∩ B = {6, 10}, A \\ B = {2, 4, 8}, A ⊕ B = {2, 3, 4, 8, 9}. Size: 5 + 4 − 2 = 7 ✓."))
V.save()
