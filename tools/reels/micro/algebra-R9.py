from dsl import *
V = Video("algebra-R9", topic="R9", title="Operations and the inverse relation", next="Next: composition", poster=6)
def bip(xl, xr):
    return dict(nodes={"a": [xl, 400], "b": [xl, 570], "c": [xl, 740], "1": [xr, 485], "2": [xr, 655]}, names={k: f"${k}$" for k in "abc"}, color={"1": 2, "2": 2}, r=52, size=56, bend={"1>a": 0, "2>a": 0, "1>c": 0})
R, S = ["a>1", "a>2", "c>1"], ["c>1", "b>2", "a>1"]
U, I = ["a>1", "a>2", "c>1", "b>2"], ["a>1", "c>1"]
def ttl(id, t, x, **k): return add(id, "tex", tex=t, x=x, y=310, size=72, align="center", **k)

V.line("Anna follows Ben. So Ben is followed by Anna. It's the same fact, only the arrow is turned around.",
       r"Same fact, *arrow turned around*.",
       (0, add("h", "graph", nodes={"A": [620, 520], "B": [1300, 520]}, names={"A": "Anna", "B": "Ben"}, color={"B": 2}, bend={"B>A": 0}, r=110, size=62)),
       (.12, set_("h", addEdge="A>B")), (.14, add("w1", "text", text="follows", x=960, y=470, size=60, align="center")), (.05, pip("wave")),
       (.4, set_("h", rmEdge="A>B")), (.42, set_("h", addEdge="B>A", color="cyan")), (.42, set_("w1", text="is followed by")),
       head=("The question", "What can you do with arrows?"))
V.line("Turning arrows is called the inverse. We'll get there. First, what do you do with two sets of arrows?",
       r"First: what can you do with *two sets of arrows*?",
       (.05, set_("w1", text="*inverse*")), (.7, pip("think")), gap=.8)
V.line("A relation is a set of pairs, and every pair is an arrow. So everything you can do with sets, you can do with relations.",
       r"Relations *are sets*, so *set operations* work.",
       (0, clear()), (.05, add("g1", "graph", edges=[], **bip(170, 470))), (.1, ttl("t1", "R", 320, color=0)),
       (.3, set_("g1", addEdge="a>1")), (.36, set_("g1", addEdge="a>2")), (.42, set_("g1", addEdge="c>1")),
       head=("The idea", "A relation is a set of arrows"))
V.line("Here's the example from class. R has [a] to one, [a] to two, and c to one.",
       r"$R=\{(a,1),(a,2),(c,1)\}$",
       (.38, hl("g1", edge="a>1")), (.6, hl("g1", edge="a>2")), (.82, hl("g1", edge="c>1")))
V.line("The second relation is called R prime. It has c to one, b to two, and [a] to one.",
       r"$R'=\{(c,1),(b,2),(a,1)\}$",
       (.05, add("g2", "graph", **bip(730, 1030))), (.2, ttl("t2", "R'", 880, color=0)),
       (.45, set_("g2", addEdge="c>1")), (.62, set_("g2", addEdge="b>2")), (.85, set_("g2", addEdge="a>1")), gap=.8)
V.line("Union means in R or in R prime. So take every arrow you can see in either picture.",
       r"$R\cup R'$: in $R$ *or* in $R'$.",
       (.02, add("g3", "graph", **bip(1290, 1590))), (.05, ttl("t3", r"R\cup R'", 1440, color="cyan")),
       (.6, hl("g1", edge=R, dur=2)), (.6, hl("g2", edge=S, dur=2)), head=("Or, and", "Union and intersection"))
V.line("Three arrows from R. Then b to two from R prime. The other two we already have, and a set never counts twice.",
       r"$\{(a,1),(a,2),(c,1),(b,2)\}$: *no doubles*.",
       (.05, set_("g3", addEdge=R)), (.05, hl("g1", edge=R)), (.35, set_("g3", addEdge="b>2")), (.35, hl("g2", edge="b>2")), (.65, hl("g2", edge=I)), (.65, hl("g3", edge=I)), (.9, pip("nod")), gap=.9)
V.line("Intersection means in R and in R prime. Only the shared arrows stay: [a] to one, and c to one.",
       r"$R\cap R'$: in *both*. $\{(a,1),(c,1)\}$",
       (.03, set_("t3", tex=r"R\cap R'")), (.4, set_("g3", rmEdge=["a>2", "b>2"])), (.65, hl("g1", edge="a>1")), (.65, hl("g2", edge="a>1")), (.65, hl("g3", edge="a>1")),
       (.85, hl("g1", edge="c>1")), (.85, hl("g2", edge="c>1")), (.85, hl("g3", edge="c>1")), gap=.9)
V.line("Difference: R without R prime. Start with R, and throw out whatever R prime has too. Only [a] to two is left.",
       r"$R\setminus R'$: in $R$ *but not* in $R'$. $\{(a,2)\}$",
       (.02, set_("t3", tex=r"R\setminus R'")), (.03, set_("g3", rmEdge=I)), (.28, set_("g3", addEdge=R)), (.5, hl("g2", edge=I)), (.55, set_("g3", rmEdge=I)), (.8, hl("g3", edge="a>2")), (.8, hl("g1", edge="a>2")),
       head=("But not", "The two differences"))
V.line("Symmetric difference: arrows in exactly one of the two. [a] to two is only in R, b to two only in R prime.",
       r"$R\oplus R'$: in *exactly one*. $\{(a,2),(b,2)\}$",
       (.02, set_("t3", tex=r"R\oplus R'")), (.45, hl("g1", edge="a>2")), (.45, hl("g3", edge="a>2")), (.72, set_("g3", addEdge="b>2")), (.72, hl("g2", edge="b>2")), (.9, pip("nod")), gap=.9)

# complement: arrows + matrix
V.line("The complement of R is every arrow that's possible, but missing. Three starts times two ends, so six are possible.",
       r"$\overline{R}$: *possible, but not in $R$*. Possible: $3\cdot 2=6$.",
       (0, clear("g1", "t1")), (.4, add("m", "table", rows=[["$R$", "1", "2"], ["$a$", "1", "1"], ["$b$", "0", "0"], ["$c$", "1", "0"]], x=690, y=350, size=56, rowh=100, colw=[120, 120, 120], vline=1)),
       (.42, hl("g1", node=["a", "b", "c"])), (.6, hl("g1", node=["1", "2"])), (.7, pip("think")),
       head=("What's missing?", "The complement"))
V.line("R uses three. The other three are b to one, b to two, and c to two. In the matrix, just flip every zero and one.",
       r"$\overline{R}=\{(b,1),(b,2),(c,2)\}$: *flip* every 0 and 1.",
       (.2, set_("g1", addEdge="b>1", dash=True, color="yellow")), (.2, hl("m", row=2, col=1)), (.35, set_("g1", addEdge="b>2", dash=True, color="yellow")), (.35, hl("m", row=2, col=2)),
       (.5, set_("g1", addEdge="c>2", dash=True, color="yellow")), (.5, hl("m", row=3, col=2)),
       (.72, add("m2", "table", rows=[[r"$\overline{R}$", "1", "2"], ["$a$", "0", "0"], ["$b$", "1", "1"], ["$c$", "0", "1"]], x=1230, y=350, size=56, rowh=100, colw=[120, 120, 120], vline=1)),
       (.76, set_("m2", mark=[[2, 1], [2, 2], [3, 2]], color="yellow")), gap=.9)

# inverse
V.line("Now the inverse. Turn every arrow around. [a] to one becomes one to [a].",
       r"$R^{-1}$: $(a,1)$ becomes *$(1,a)$*.",
       (0, rm("m", "m2")), (0, set_("g1", rmEdge=["b>1", "b>2", "c>2"])), (.1, add("g4", "graph", edges=R, **bip(730, 1030))), (.1, ttl("t4", "R^{-1}", 880, color="cyan")),
       (.6, hl("g1", edge="a>1", dur=2)), (.7, set_("g4", rmEdge="a>1")), (.72, set_("g4", addEdge="1>a", color="cyan")),
       (.75, add("s", "steps", lines=[r"(a,1)&\to(1,a)", r"(a,2)&\to(2,a)", r"(c,1)&\to(1,c)"], n=1, x=1220, y=480, size=66)),
       head=("Turn around", "The inverse"))
V.line("Same for the other two. In pairs, you swap the two entries. So the inverse goes from the numbers back to the letters.",
       r"*Swap every pair*: $R^{-1}$ goes from the numbers back to the letters.",
       (.08, set_("g4", rmEdge=["a>2", "c>1"])), (.1, set_("g4", addEdge=["2>a", "1>c"], color="cyan")), (.12, set_("s", n=2)), (.2, set_("s", n=3)),
       (.7, hl("g4", node=["1", "2"], dur=1.5)), (.88, hl("g4", node=["a", "b", "c"], dur=1.5)), (.5, pip("nod")), gap=.9)

# trap
V.line("People mix up the last two. Take less than. Its inverse swaps the sides, and that gives greater than.",
       r"Inverse of $x<y$: *$x>y$*, sides swapped.",
       (0, clear()), (.3, add("l", "tex", tex=r"x<y", x=960, y=360, size=110, align="center")), (.05, pip("worried")),
       (.52, add("a1", "arrow", **{"from": [860, 410], "to": [560, 530]}, color="cyan")), (.55, add("i", "text", text="inverse", x=520, y=600, size=60, align="center")),
       (.85, add("iv", "tex", tex=r"x>y", x=520, y=720, size=110, align="center", color="cyan")),
       head=("Watch out", "Inverse is not complement", 4))
V.line("Its complement is where less than is false. That's greater or equal, because equal numbers count too.",
       r"Complement of $x<y$: *$x\geq y$*, where it's false.",
       (.05, add("a2", "arrow", **{"from": [1060, 410], "to": [1320, 530]}, color="yellow")), (.1, add("k", "text", text="complement", x=1350, y=600, size=60, align="center")),
       (.5, add("kv", "tex", tex=r"x\geq y", x=1350, y=720, size=110, align="center", color="yellow")), (.75, hl("kv")), gap=.9)
V.line("So: union is or, intersection is and, difference is but not.",
       r"$\cup$ *or*, $\cap$ *and*, $\setminus$ *but not*",
       (0, clear()), (.1, add("r1", "tex", tex=r"\cup\ \text{ or}", x=230, y=430, size=92)), (.35, add("r2", "tex", tex=r"\cap\ \text{ and}", x=730, y=430, size=92)), (.65, add("r3", "tex", tex=r"\setminus\ \text{ but not}", x=1270, y=430, size=92)),
       head=("Remember", "Other arrows, or turned arrows?", 3))
V.line("The complement changes which arrows you have. The inverse keeps them all, and swaps every pair.",
       r"Complement: *other arrows*. Inverse: *same arrows, turned*.",
       (.08, add("r4", "text", text=r"$\overline{R}$   the missing arrows", x=230, y=600, size=72)), (.55, add("r5", "text", text=r"$R^{-1}$   the same arrows, turned around", x=230, y=750, size=72)), (.8, pip("cheer")))
V.notes(understand="A relation is a set of arrows, so you can unite, intersect and subtract relations like any sets. The inverse is new: it keeps every arrow and turns it around.",
        remember=["R ∪ R′ = or, R ∩ R′ = and, R \\ R′ = but not, R ⊕ R′ = in exactly one of them.",
                  "Complement: all pairs of A × B that are not in R (flip every 0 and 1 in the matrix).",
                  "Inverse: swap the entries of every pair. R from A to B gives R⁻¹ from B to A."],
        trap="Mixing up inverse and complement. For x < y the inverse is x > y, but the complement is x ≥ y.",
        check=("On X = {1, 2, 3}: R₁ = {(1,1), (1,3), (2,2)} and R₂ = {(1,3), (2,1), (3,3)}. Find R₁ ∩ R₂, R₁ \\ R₂ and R₁⁻¹.",
               "R₁ ∩ R₂ = {(1,3)}. R₁ \\ R₂ = {(1,1), (2,2)}. R₁⁻¹ = {(1,1), (3,1), (2,2)}."))
V.save()
