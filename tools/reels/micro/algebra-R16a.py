from dsl import *
V = Video("algebra-R16a", topic="R16", title="Partial orders", part="Part 1 of 2", next="Next: Hasse diagrams", poster=12)

# ---- hook
V.line("Getting dressed has an order. First the sock, then the shoe, then the laces.",
       r"Sock *before* shoe *before* laces.",
       (0, add("g", "graph", nodes={"sock": [460, 450], "shoe": [940, 450], "laces": [1420, 450]}, bend={"sock>laces": .2}, r=82, size=46)),
       (.1, add("s", "graph", nodes={"shirt": [460, 770]}, r=82, size=46)),
       (.5, set_("g", addEdge="sock>shoe")), (.8, set_("g", addEdge="shoe>laces")), (.1, pip("wave")),
       head=("The question", "What comes before what?"))
V.line("And the shirt? Before or after the sock, it doesn't matter. So some things have an order, and some don't.",
       r"Shirt and sock: *no order* between them.",
       (.05, hl("s", node="shirt", dur=2.5)), (.35, hl("g", node="sock", dur=2)), (.12, pip("think")), (.85, pip("nod")), gap=.8)

# ---- intuition
V.line("That is a partial order. Read the arrow as: comes before, or is the same.",
       r"*Partial order*: the arrow means \"comes before, or is the same\".".replace('\\"', '"'),
       (.5, hl("g", edge="sock>shoe", dur=2.5)), (.7, hl("g", edge="shoe>laces", dur=2.5)),
       head=("The idea", "Comes before, or is the same"))
V.line("What must such an arrow do? Everything is the same as itself. So it is reflexive.",
       r"Everything is the same as itself: *reflexive*.",
       *[(.45 + .08 * i, set_("g", addEdge=f"{n}>{n}", color=3)) for i, n in enumerate(["sock", "shoe", "laces"])], (.7, set_("s", addEdge="shirt>shirt", color=3)), (.85, pip("nod")))
V.line("Sock before shoe, and shoe before laces. So sock before laces. It is transitive.",
       r"Sock, shoe, laces: so sock before laces. *Transitive*.",
       (.05, hl("g", edge="sock>shoe")), (.3, hl("g", edge="shoe>laces")), (.6, set_("g", addEdge="sock>laces", color=2)))
V.line("And here is the new one. Could the shoe also come before the sock? No. Two different things never point at each other.",
       r"Two *different* things never point at *each other*.",
       (.35, add("bk", "arrow", **{"from": [868, 412], "to": [532, 412]}, via=[[868 - 336 * i / 12, 412 - 75 * (1 - (i / 6 - 1) ** 2)] for i in range(1, 12)], color=4, dash=True, over=True)), (.4, pip("worried")), (.6, add("no", "mark", kind="no", x=700, y=337, size=90, over=True)), (.95, rm("bk", "no")), (.8, hl("g", edge="sock>shoe", dur=2)))
V.line("That is antisymmetric. If there are arrows both ways, it must be one and the same element.",
       r"*Antisymmetric*: arrows both ways only if $x=y$.",
       (0, clear()), (.05, add("as", "tex", tex=r"x\,R\,y\;\text{ and }\;y\,R\,x\;\Rightarrow\; x=y", x=960, y=430, size=104, align="center")), (.8, pip("nod")), gap=.8)
V.line("So compare. Equivalence relation: symmetric. Partial order: antisymmetric. The other two properties stay.",
       r"Only *one* property changes.",
       (.05, move("as", y=300, s=.62)), (.1, add("tb", "table", rows=[["", "equivalence", "partial order"], ["reflexive", "yes", "yes"], ["arrows back", "symmetric", "*antisymmetric*"], ["transitive", "yes", "yes"]], x=270, y=400, size=50, rowh=100, colw=[380, 440, 520], n=1)),
       (.12, set_("tb", n=2)), (.35, set_("tb", n=3)), (.4, hl("tb", row=2, dur=4)), (.78, set_("tb", n=4)), gap=.9)

# ---- divides
V.line("Now the exam's favourite: divides, on the numbers three, four, six and twelve.",
       r"Exam favourite: $a\mid b$ on $\{3,4,6,12\}$.",
       (0, clear()), (.05, add("d", "graph", nodes={"3": [430, 750], "6": [430, 540], "4": [880, 540], "12": [640, 365]}, r=50, size=52)),
       (.6, set_("d", addEdge="3>6")), (.68, set_("d", addEdge="3>12")), (.76, set_("d", addEdge="6>12")), (.84, set_("d", addEdge="4>12")),
       head=("Example", "Show that \"divides\" is a partial order"))
V.line("Reflexive: [a] is one times [a], so every number divides itself.",
       r"$a=1\cdot a$, so *$a\mid a$*.",
       (.2, add("p1", "tex", tex=r"a=1\cdot a\;\Rightarrow\; a\mid a", x=1100, y=390, size=64, color=3)), (.6, set_("d", addEdge=["3>3", "6>6", "4>4", "12>12"], color=3)))
V.line("Antisymmetric: if [a] divides b, then [a] isn't bigger than b. If b also divides [a], then b isn't bigger. So they are equal.",
       r"$a\mid b$ gives $a\leq b$, $b\mid a$ gives $b\leq a$. So *$a=b$*.",
       (.25, add("p2", "tex", tex=r"a\mid b\;\Rightarrow\; a\leq b", x=1100, y=500, size=64, color="yellow")), (.55, add("p3", "tex", tex=r"b\mid a\;\Rightarrow\; b\leq a", x=1100, y=585, size=64, color="yellow")), (.85, add("p5", "tex", tex=r"\text{both: }\; a=b", x=1100, y=670, size=64, color="yellow")), (.85, pip("nod", say="a=b")))
V.line("Transitive: b is k times [a], and c is m times b. So c is m times k times [a], and [a] divides c. Like three, six, twelve.",
       r"$b=ka$, $c=mb$, so $c=(mk)\,a$: *$a\mid c$*.",
       (.1, add("p4", "tex", tex=r"b=ka,\; c=mb", x=1100, y=780, size=64, color=2)), (.42, set_("p4", tex=r"c=(mk)\,a")), (.65, set_("p4", tex=r"c=(mk)\,a\;\Rightarrow\; a\mid c")),
       (.8, hl("d", edge="3>6")), (.86, hl("d", edge="6>12")), (.92, hl("d", edge="3>12")), (.5, pip("write")), gap=.9)
V.line("So divides is a partial order here. The set together with its order is called a poset.",
       r"A set with its partial order: a *poset*, like $(\{3,4,6,12\},\ |)$.",
       (.1, hl("p1")), (.18, hl("p5")), (.26, hl("p4")), (.7, hl("d", node="12")), (.35, pip("cheer")), gap=.8)
V.line("Look at three and four. Neither divides the other. They are incomparable, and that is allowed.",
       r"$3\nmid 4$ and $4\nmid 3$: *incomparable*. That's allowed.",
       (.02, rm("p1", "p2", "p3", "p4", "p5")), (.1, set_("d", node=["3", "4"], color=2)), (.15, add("i1", "tex", tex=r"3\nmid 4,\quad 4\nmid 3", x=1100, y=460, size=84)), (.6, add("i2", "text", text="*incomparable*", x=1100, y=600, size=68)), (.2, pip("point", look=[880, 540])),
       head=("The word \"partial\"", "Not everything can be compared"))
V.line("If every two elements can be compared, like less or equal on numbers, we call it a total order.",
       r"Every two comparable, like $\leq$ on $\R$: *total order*.",
       (.02, clear()), (.05, add("ln", "graph", nodes={str(i): [135 + 330 * i, 500] for i in range(1, 5)}, edges=["1>2", "2>3", "3>4"], stagger=.4, r=62, size=62)),
       (.6, add("tot", "tex", tex=r"x\leq y\;\text{ or }\; y\leq x\quad\text{always}", x=960, y=730, size=84, align="center")), gap=.9)

# ---- trap + takeaway
V.line("The trap: divides on all integers. Two divides minus two, and minus two divides two. But they aren't equal.",
       r"On all of $\Z$: $2\mid -2$ and $-2\mid 2$, but $2\neq -2$.",
       (0, clear()), (.12, add("z", "tex", tex=r"(\Z,\ |)", x=480, y=400, size=110, align="center")), (.3, add("z2", "tex", tex=r"2\mid -2,\quad -2\mid 2,\quad 2\neq -2", x=1230, y=400, size=80, align="center")), (.8, cross("z")), (.6, pip("worried")),
       head=("Watch out", "Which set are we on?", 4))
V.line("So antisymmetric fails there. On the positive integers, it works.",
       r"Not antisymmetric. On the *positive integers* it works.",
       (.45, add("n", "tex", tex=r"(\{1,2,3,\dots\},\ |)", x=480, y=660, size=96, align="center", color=3)), (.65, add("n2", "text", text="partial order", x=1230, y=655, size=68, align="center", color=3)), (.8, pip("nod")), gap=.9)
V.line("So remember. The rule says same? Think equivalence. It says before, divides, or contained in? Think partial order.",
       r"\"Same\": equivalence. \"Before, divides, contained in\": *partial order*.".replace('\\"', '"'),
       (0, clear()), (.15, add("r1", "text", text="\"same ...\":  equivalence relation", x=200, y=400, size=68)), (.45, add("r2", "text", text="\"before, divides, contained in\":  *partial order*", x=200, y=530, size=68)),
       head=("Remember", "Never both ways", 3))
V.line("Then prove three things: reflexive, antisymmetric, transitive.",
       r"Prove: *reflexive, antisymmetric, transitive*.",
       (.25, add("r3", "text", text="prove: reflexive, *antisymmetric*, transitive", x=200, y=660, size=68)), (.75, pip("cheer")))

V.notes(understand="A partial order says \"comes before, or is the same\". Different elements never point at each other, and some pairs may have no order at all.",
        remember=["Partial order = reflexive + antisymmetric + transitive. Equivalence relation = reflexive + symmetric + transitive.",
                  "The set together with its partial order is called a poset, for example (P(X), ⊆) or divides on the positive integers.",
                  "Total order: a partial order in which every two elements can be compared, like ≤ on ℝ."],
        trap="Calling (ℤ, |) a partial order. 2 | −2 and −2 | 2 but 2 ≠ −2, so it is not antisymmetric. Use the positive integers.",
        check=("R on {a, b, c} has the matrix with rows (1 1 1), (1 1 0), (0 0 1). Is R a partial order?",
               "No. (a, b) and (b, a) are both in R with a ≠ b, so R is **not antisymmetric**. (It is reflexive: the diagonal is all 1.)"))
V.save()
