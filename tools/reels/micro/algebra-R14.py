from dsl import *
V = Video("algebra-R14", topic="R14", title="Closures of a relation", next="Next: Warshall's algorithm", poster=7)
N = {"a": [560, 420], "b": [330, 690], "c": [790, 690]}; NM = {k: f"${k}$" for k in N}
G = lambda id: add(id, "graph", nodes=N, names=NM, edges=["a>b", "b>a", "a>c"], stagger=.02, r=62, size=70)

# ---- hook
V.line("Three cities and three train lines. From [a] to b, from b back to [a], and from [a] to c.",
       r"Three train lines: $R=\{(a,b),(b,a),(a,c)\}$.",
       (0, add("g", "graph", nodes=N, names=NM, r=62, size=70)), (.38, set_("g", addEdge="a>b")), (.58, set_("g", addEdge="b>a")), (.8, set_("g", addEdge="a>c")), (.1, pip("wave")),
       head=("The question", "Which lines are missing?"))
V.line("New rule: every line must also run back. Tracks are expensive. What is the least you have to build?",
       r"New rule: every line also runs *back*. Build as *little* as possible.",
       (.1, add("q", "icon", name="train-front", x=1350, y=540, size=300, color="cyan")), (.75, pip("think")))
V.line("Just one line: from c back to [a]. That is a closure.",
       r"Just one: *$c\to a$*. That is a *closure*.",
       (.2, set_("g", addEdge="c>a", color=2, dash=True)), (.3, hl("g", edge="c>a")), (.8, pip("nod")), gap=.8)

# ---- intuition
V.line("A closure keeps every arrow you have, and adds the fewest arrows that make a property true.",
       r"*Closure*: keep all arrows, add the *fewest* to get the property.",
       (.05, rm("q")), (.2, add("i1", "text", text="keep every arrow", x=1080, y=490, size=64)), (.6, add("i2", "text", text="add only what is *forced*", x=1080, y=620, size=64)), (.75, pip("nod")),
       head=("The idea", "Add only what is forced"))
V.line("So for each property, ask one question: which arrows are forced?",
       r"For each property ask: which arrows are *forced*?",
       (0, clear()), (.02, G("g")), (.5, add("q", "tex", tex=r"R=\{(a,b),(b,a),(a,c)\}", x=1000, y=390, size=72)))

# ---- the three closures
V.line("Reflexive closure. Every point needs a loop. So add the three loops, and nothing else.",
       r"*Reflexive*: add every missing loop.",
       (.3, set_("g", addEdge="a>a", color=3, dash=True)), (.4, set_("g", addEdge="b>b", color=3, dash=True)), (.5, set_("g", addEdge="c>c", color=3, dash=True)),
       (.65, add("f", "tex", tex=r"+\,(a,a),(b,b),(c,c)", x=1000, y=560, size=72, color=3)),
       head=("Reflexive, symmetric", "Loops, or arrows back"))
V.line("Symmetric closure. Start again from the original. Every arrow needs its reverse. Only c to [a] is missing.",
       r"*Symmetric*: add every missing reverse arrow.",
       (.15, rm("g", "f")), (.17, G("h")), (.75, set_("h", addEdge="c>a", color=2, dash=True)), (.85, add("f2", "tex", tex=r"+\,(c,a)", x=1000, y=560, size=72, color=2)), (.9, pip("nod")), gap=.8)
V.line("Transitive closure. Start again. If you can go in two steps, there must be a direct arrow. So hunt for two-step trips.",
       r"*Transitive*: every two-step trip needs a *direct arrow*.",
       (.1, rm("h", "f2")), (.12, G("t")), (.45, hl("t", edge="b>a")), (.62, hl("t", edge="a>c")), (.85, pip("think")),
       head=("Transitive", "Every trip gets a direct arrow"))
V.line("b to [a], then [a] to c. So b to c is forced.",
       r"$b\to a\to c$ forces *$b\to c$*.",
       (.02, hl("t", edge="b>a")), (.25, hl("t", edge="a>c")), (.65, set_("t", addEdge="b>c", color="cyan", dash=True)), (.75, add("f3", "tex", tex=r"+\,(b,c)", x=1000, y=520, size=72, color="cyan")))
V.line("Now look closely. [a] to b, and back to [a]. That's a trip from [a] to [a]. So [a] needs a loop.",
       r"$a\to b\to a$ forces the *loop* $(a,a)$.",
       (.25, hl("t", edge="a>b")), (.4, hl("t", edge="b>a")), (.8, set_("t", addEdge="a>a", color="yellow", dash=True)), (.88, add("f4", "tex", tex=r"+\,(a,a)", x=1000, y=640, size=72, color="yellow")), (.1, pip("point", look=[450, 560])))
V.line("The same from b: to [a] and back. So b needs a loop too.",
       r"$b\to a\to b$ forces $(b,b)$.",
       (.25, hl("t", edge="b>a")), (.45, hl("t", edge="a>b")), (.75, set_("t", addEdge="b>b", color="yellow", dash=True)), (.8, set_("f4", tex=r"+\,(a,a),(b,b)")))
V.line("Check once more: no new trips. We're done. Notice that c gets no loop, because no line leaves c.",
       r"No new trips: done. *No loop at $c$*: nothing leaves $c$.",
       (.4, pip("nod", say="OK")), (.55, hl("t", node="c", dur=3)), (.4, add("f5", "tex", tex=r"6\text{ pairs in total}", x=1000, y=760, size=72)), gap=.95)

# ---- one round is not enough
V.line("One round isn't always enough. Take a chain: one, two, three, four.",
       r"A chain: $1\to 2\to 3\to 4$.",
       (0, clear()), (.02, add("ch", "graph", nodes={"1": [300, 580], "2": [740, 580], "3": [1180, 580], "4": [1620, 580]}, edges=["1>2", "2>3", "3>4"], stagger=.3, bend={"1>3": -.17, "2>4": .17, "1>4": -.25}, r=62, size=62)),
       head=("Careful", "One round is not enough"))
V.line("Round one adds the two-step trips. One to three, and two to four.",
       r"Round 1: $1\to 3$ and $2\to 4$.",
       (.5, set_("ch", addEdge="1>3", color="cyan")), (.8, set_("ch", addEdge="2>4", color="cyan")))
V.line("But the new arrows make a new trip: one to three to four. So one to four is forced as well.",
       r"New trip $1\to 3\to 4$ forces *$1\to 4$*.",
       (.4, hl("ch", edge="1>3")), (.52, hl("ch", edge="3>4")), (.75, set_("ch", addEdge="1>4", color=2)), (.8, pip("wow")))
V.line("So repeat until a round adds nothing new. In symbols: R, plus the two-step trips, plus the three-step trips, and so on.",
       r"$R^2$: two-step trips, $R^3$: three-step trips. *Collect them all*.",
       (.03, pip("nod")), (.3, add("F", "tex", tex=r"R^*=R\cup R^2\cup R^3\cup\dots\cup R^n", x=960, y=850, size=76, align="center")))
V.line("With n points you can stop at n steps. A longer trip visits a point twice, and you can cut that loop out.",
       r"$n$ points: *stop at $R^n$*. Longer trips visit a point twice.",
       (.1, hl("F", dur=3)), (.8, pip("nod")), gap=.9)

# ---- trap + takeaway
V.line("The classic mistake: forgetting the loops. There and back again is a trip too.",
       r"The trap: *there and back* is a trip too.",
       (0, clear()), (.1, add("bad", "tex", tex=r"R^*=\{(a,b),(a,c),(b,a),(b,c)\}", x=960, y=400, size=84, align="center")), (.4, cross("bad")), (.4, pip("worried")),
       (.6, add("good", "tex", tex=r"R^*=\{(a,b),(a,c),(b,a),(b,c),\color{yellow}{(a,a),(b,b)}\}", x=960, y=640, size=84, align="center")),
       head=("Watch out", "Don't forget the loops", 4), gap=.9)
V.line("Remember. Reflexive: add loops. Symmetric: add reverse arrows. Transitive: add shortcuts, until nothing new appears.",
       r"*Loops. Reverse arrows. Shortcuts*, until nothing is new.",
       (0, clear()), (.1, add("r1", "text", text="reflexive:  add *loops*", x=200, y=390, size=68)), (.32, add("r2", "text", text="symmetric:  add *reverse arrows*", x=200, y=520, size=68)),
       (.58, add("r3", "text", text="transitive:  add *shortcuts*, and repeat", x=200, y=650, size=68)),
       head=("Remember", "Add only what is forced", 3))
V.line("And if the exam says R star, it means the transitive closure: all the trips you can make.",
       r"*$R^*$* = transitive closure = all trips you can make.",
       (.2, add("r4", "text", text=r"$R^*$ :  every trip you can make", x=200, y=780, size=68)), (.7, pip("cheer")))

V.notes(understand="The closure of R is the smallest relation that contains R and has the property you want. You keep every arrow and add only the arrows that are forced.",
        remember=["Reflexive: R ∪ {(x, x)}. Symmetric: R ∪ R⁻¹.",
                  "Transitive: R* = R ∪ R² ∪ … ∪ Rⁿ with n = |X|. (x, y) is in R* exactly when there is a path from x to y.",
                  "Repeat the search for two-step trips until a round adds nothing new."],
        trap="Forgetting loops: x → y → x forces (x, x) in the transitive closure. But a point with no way back to itself gets no loop.",
        check=("R = {(1, 2), (1, 4), (3, 3), (4, 1)} on {1, 2, 3, 4}. Find the transitive closure.",
               "1 → 4 → 1 gives (1, 1). 4 → 1 → 4 gives (4, 4). 4 → 1 → 2 gives (4, 2). Nothing else is new. **R* = {(1,1), (1,2), (1,4), (3,3), (4,1), (4,2), (4,4)}**."))
V.save()
