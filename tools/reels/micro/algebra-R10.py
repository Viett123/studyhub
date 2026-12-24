from dsl import *
V = Video("algebra-R10", topic="R10", title="Composition of relations", next="Next: relation matrices", poster=9)

# ---- hook
V.line("You fly from Ho Chi Minh City to Hanoi. From there, a bus takes you to Ha Long.",
       r"First *fly*, then take the *bus*.",
       (0, add("h", "graph", nodes={"a": [340, 600], "b": [960, 600], "c": [1580, 600]}, names={"a": "HCM", "b": "Hanoi", "c": "Ha Long"}, bend={"a>c": -.22}, r=110, size=48)),
       (.15, set_("h", addEdge="a>b")), (.17, add("pl", "icon", name="plane", x=650, y=520, size=100, color=0)), (.7, set_("h", addEdge="b>c")), (.72, add("bu", "icon", name="bus", x=1270, y=520, size=100, color=2)), (.05, pip("wave")),
       head=("The question", "Two steps in a row"))
V.line("So you can get from Ho Chi Minh City to Ha Long. Two steps became one connection. That's composition.",
       r"Two steps, one connection: *composition*.",
       (.1, set_("h", addEdge="a>c", color="cyan")), (.4, hl("h", edge=["a>b", "b>c"])), (.6, hl("h", edge="a>c", dur=2.5)), (.85, pip("nod")), gap=.9)

# ---- the lesson's example
N = {"V": [170, 460], "N": [170, 680], "A": [610, 390], "O": [610, 570], "B": [610, 750], "So": [1050, 460], "Sw": [1050, 680]}
C = {"A": 1, "O": 1, "B": 1, "So": 2, "Sw": 2}
V.line("Here's the lecture's example. A relation is a set of arrows. The first one, R, goes from people to fruits.",
       r"$R$: arrows from *people* to *fruits*",
       (0, clear()), (.1, add("g", "graph", nodes=N, color=C, r=58, size=54)), (.62, add("n1", "text", text="people", x=170, y=295, size=52, align="center", color=0)), (.75, add("n2", "text", text="fruits", x=610, y=295, size=52, align="center", color=1)),
       (.3, pip("point", look=[600, 560])), head=("The idea", "Meet in the middle"))
V.line("V likes the banana. N likes the apple and the orange.",
       r"$R=\{(V,B),(N,A),(N,O)\}$",
       (.02, add("nR", "tex", tex="R", x=390, y=300, size=76, align="center")), (.15, set_("g", addEdge="V>B")), (.55, set_("g", addEdge="N>A")), (.85, set_("g", addEdge="N>O")))
V.line("The second one, S, goes from fruits to tastes. Apple is sour and sweet, orange is sour, banana is sweet.",
       r"$S=\{(A,So),(A,Sw),(O,So),(B,Sw)\}$",
       (.12, add("nS", "tex", tex="S", x=830, y=300, size=76, align="center")), (.3, add("n3", "text", text="tastes", x=1050, y=295, size=52, align="center", color=2)),
       (.45, set_("g", addEdge="A>So")), (.55, set_("g", addEdge="A>Sw")), (.7, set_("g", addEdge="O>So")), (.88, set_("g", addEdge="B>Sw")), gap=.8)
V.line("Which person gets which taste? You can only go through a fruit. So follow the arrows, one person at a time.",
       r"Which person gets which *taste*? Go through a *fruit*.",
       (.05, hl("g", node=["V", "N"])), (.2, hl("g", node=["So", "Sw"])), (.5, hl("g", node=["A", "O", "B"], dur=2)), (.1, pip("think")), gap=.8,
       head=("Example", "Follow the arrows"))
V.line("V goes to banana, and banana goes to sweet. So V is linked to sweet.",
       r"$V\to B\to Sw$, so *$(V,Sw)$*",
       (.05, hl("g", edge="V>B", dur=3.6)), (.4, hl("g", edge="B>Sw", dur=2.4)), (.7, add("r1", "tex", tex=r"(V,Sw)", x=1500, y=440, size=88, align="center")), (.8, pip("nod")))
V.line("N goes to apple, and apple goes to sour and to sweet. That's two new pairs.",
       r"$N\to A\to So$ and $N\to A\to Sw$",
       (.05, hl("g", edge="N>A", dur=4)), (.42, hl("g", edge=["A>So", "A>Sw"], dur=2.6)), (.55, add("r2", "tex", tex=r"(N,So)", x=1500, y=560, size=88, align="center")), (.72, add("r3", "tex", tex=r"(N,Sw)", x=1500, y=680, size=88, align="center")))
V.line("N also goes to orange, and orange is sour. We already have N sour. A set never counts twice, so nothing new.",
       r"$N\to O\to So$: we *already have* $(N,So)$.",
       (.03, hl("g", edge="N>O", dur=3.5)), (.25, hl("g", edge="O>So", dur=3)), (.48, hl("r2", dur=2.5)), (.9, pip("nod")), gap=.9)
V.line("So here's the rule. X is linked to z when there's at least one y in the middle that connects them. One is enough.",
       r"$(x,z)$ is in when *some $y$ in the middle* connects them.",
       (0, clear()), (.12, add("k", "graph", nodes={"x": [420, 440], "y": [960, 440], "z": [1500, 440]}, names={"x": "$x$", "y": "$y$", "z": "$z$"}, color={"y": 1, "z": 2}, r=80, size=76)),
       (.5, set_("k", addEdge="x>y")), (.56, set_("k", addEdge="y>z")), (.6, add("eR", "tex", tex="R", x=690, y=410, size=76, align="center")), (.62, add("eS", "tex", tex="S", x=1230, y=410, size=76, align="center")),
       (.75, add("d", "tex", tex=r"\exists\, y:\ (x,y)\in R\ \text{ and }\ (y,z)\in S", x=960, y=700, size=88, align="center")), gap=.9,
       head=("The rule", "One middle stop is enough"))

# ---- order
V.line("Now the notation. First R, then S is written S circle R. You read it from right to left.",
       r"First $R$, then $S$: written *$S\circ R$*.",
       (0, clear()), (.35, add("o", "tex", tex=r"\cssId{s}{S}\circ \cssId{r}{R}", x=960, y=450, size=190, align="center")),
       (.7, add("oa", "arrow", **{"from": [1150, 530], "to": [770, 530]}, color="cyan", width=9)), (.75, hl("o", part="r")), (.9, hl("o", part="s")),
       head=("The order", "Read it from right to left"))
V.line("Why backwards? It's the same as with functions. In g of f of x, the f sits next to x, so f goes first.",
       r"Like $g(f(x))$: the one *next to $x$* goes first.",
       (.35, add("f", "tex", tex=r"g(\cssId{f}{f(}\cssId{x}{x}))", x=960, y=720, size=130, align="center")), (.6, hl("f", part="f", dur=2.5)), (.85, hl("o", part="r", dur=2)), (.05, pip("think")), gap=.8)
V.line("The trap is to turn it round. R circle S would start with S. Then you hold a taste, but R needs a person. The chain breaks.",
       r"$R\circ S$: $S$ ends at a *taste*, $R$ needs a *person*.",
       (0, clear()), (.12, add("w", "tex", tex=r"R\circ S", x=960, y=350, size=120, align="center")),
       (.3, add("c1", "graph", nodes={"p": [260, 620], "q": [760, 620]}, names={"p": "fruit", "q": "taste"}, color={"p": 1, "q": 2}, edges=["p>q"], r=95, size=48)), (.32, add("cs", "tex", tex="S", x=510, y=590, size=76, align="center")),
       (.62, add("c2", "graph", nodes={"p": [1130, 620], "q": [1600, 620]}, names={"p": "person", "q": "fruit"}, color={"q": 1}, edges=["p>q"], r=95, size=48)), (.64, add("cr", "tex", tex="R", x=1365, y=590, size=76, align="center")),
       (.85, add("br", "mark", kind="no", x=945, y=620, size=100)), (.87, cross("w")), (.3, pip("worried")), gap=.9,
       head=("Watch out", "The order matters", 4))

# ---- powers
V.line("If R stays on one set, you can use it twice. R circle R is called R squared.",
       r"$R\circ R=$ *$R^2$*: two steps of $R$",
       (0, clear()), (.1, add("t", "graph", nodes={"1": [260, 600], "2": [640, 600], "3": [1020, 600]}, edges=["1>2", "2>3"], bend={"1>3": -.24}, r=76, size=76)),
       (.6, add("t2", "tex", tex=r"R^2=R\circ R", x=1510, y=430, size=84, align="center")),
       head=("Same set twice", "R squared means two steps"))
V.line("One goes to two, two goes to three. So in two steps you get from one to three. No other start gets two steps.",
       r"$R=\{(1,2),(2,3)\}$, so $R^2=\{(1,3)\}$",
       (.03, hl("t", edge="1>2", dur=2)), (.2, hl("t", edge="2>3", dur=2)), (.5, set_("t", addEdge="1>3", color="cyan")), (.62, add("t3", "tex", tex=r"R^2=\{(1,3)\}", x=1510, y=570, size=84, align="center", color="cyan")), (.8, hl("t", node=["2", "3"])), gap=.8)
V.line("One to two isn't in there. R squared means exactly two steps. With direct flights, it's every trip with exactly two flights.",
       r"$R^2$: *exactly two* steps, never just one.",
       (.05, hl("t", edge="1>2", dur=2)), (.05, add("t4", "tex", tex=r"(1,2)\notin R^2", x=1510, y=710, size=84, align="center", color=4)), (.6, add("pp", "icon", name="plane", x=450, y=690, size=80, color=0)), (.62, add("pq", "icon", name="plane", x=830, y=690, size=80, color=0)), (.8, pip("nod")), gap=.9)

V.line("So in the exam: take each pair of the first relation, and follow its end into the second.",
       r"Take each pair of the *first*, follow its end into the *second*.",
       (0, clear()), (.25, add("z", "tex", tex=r"(x,{\color{violet}{y}})\ \ ({\color{violet}{y}},z)\ \Rightarrow\ (x,z)", x=960, y=480, size=120, align="center")),
       head=("Remember", "Follow, and right to left", 3))
V.line("And S circle R always means: R first, then S.",
       r"*$S\circ R$*: $R$ first, then $S$.",
       (.1, add("z2", "tex", tex=r"S\circ R:\ \text{ first }R,\text{ then }S", x=960, y=690, size=100, align="center", color="cyan")), (.6, pip("cheer")))
V.notes(understand="Composition joins two relations into one: x is linked to z when you can go from x to some middle y with R, and on from y to z with S.",
        remember=["S ∘ R means R first, then S (read right to left, like g(f(x))).",
                  "(x, z) ∈ S ∘ R ⇔ there is a y with (x, y) ∈ R and (y, z) ∈ S. One such y is enough.",
                  "R² = R ∘ R: exactly two steps of R."],
        trap="Starting with the left letter. S ∘ R starts with R. In general S ∘ R ≠ R ∘ S, and R ∘ S may not even be defined.",
        check=("On {1, 2, 3}: R = {(1,2), (2,3), (3,1)} and S = {(1,1), (2,1), (3,2)}. Find S ∘ R and R ∘ S.",
               "S ∘ R (R first): 1→2→1, 2→3→2, 3→1→1, so {(1,1), (2,2), (3,1)}. R ∘ S (S first): 1→1→2, 2→1→2, 3→2→3, so {(1,2), (2,2), (3,3)}. They are different."))
V.save()
