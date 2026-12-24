from dsl import *
V = Video("algebra-R13a", topic="R13", title="Equivalence relations", part="Part 1 of 2", next="Next: classes and partitions", poster=7)

# ---- hook: sort by kind
V.line("Two, seven, twelve, four and nine. Which of these numbers are the same kind?",
       r"$2,\ 7,\ 12,\ 4,\ 9$: which ones are the *same kind*?",
       (0, add("A", "graph", nodes={"2": [330, 690], "7": [560, 420], "12": [790, 690]}, r=62, size=58)),
       (.3, add("B", "graph", nodes={"4": [1200, 560], "9": [1500, 560]}, r=62, size=58)),
       (.2, pip("wave")), (.75, pip("think")),
       head=("The question", "What does \"same kind\" mean?"))
V.line("Divide each one by five. Two, seven and twelve all leave remainder two.",
       r"Divide by 5: $2,\ 7,\ 12$ leave *remainder 2*.",
       (.3, hl("A", node="2")), (.42, hl("A", node="7")), (.55, hl("A", node="12")),
       (.7, add("SA", "shape", kind="rect", x=560, y=572, w=840, h=610, color=0, label="remainder 2", lx=-270, ly=-245, size=44)))
V.line("Four and nine leave remainder four. So here we have two kinds.",
       r"$4$ and $9$ leave *remainder 4*. Two kinds.",
       (.05, hl("B", node="4")), (.2, hl("B", node="9")),
       (.4, add("SB", "shape", kind="rect", x=1350, y=572, w=640, h=400, color=2, label="remainder 4", lx=-165, ly=-140, size=44)), (.8, pip("nod")), gap=.8)

# ---- intuition: the three properties fall out
V.line("Now draw an arrow whenever two numbers are the same kind. What must these arrows do?",
       r"Arrow $a\to b$: *same kind*. What must these arrows do?",
       (.25, set_("A", addEdge="2>7", color="cyan")), (.75, pip("think")),
       head=("The idea", "Three things that must be true"))
V.line("First: every number is the same kind as itself. So everyone gets a loop. That is reflexive.",
       r"Everyone is like itself: *reflexive*.",
       (.3, set_("A", addEdge="2>2", color=3)), (.4, set_("A", addEdge="7>7", color=3)), (.5, set_("A", addEdge="12>12", color=3)),
       (.6, set_("B", addEdge=["4>4", "9>9"], color=3)), (.75, pip("nod")))
V.line("Second: if two is like seven, then seven is like two. Every arrow comes with one back. That is symmetric.",
       r"$2\to 7$ forces $7\to 2$: *symmetric*.",
       (.15, hl("A", edge="2>7")), (.38, set_("A", addEdge="7>2", color="yellow")), (.65, set_("B", addEdge="4>9", color="cyan")), (.72, set_("B", addEdge="9>4", color="yellow")))
V.line("Third: two is like seven, and seven is like twelve. Then two is like twelve. That is transitive.",
       r"$2\to 7\to 12$ forces $2\to 12$: *transitive*.",
       (.12, hl("A", edge="2>7")), (.32, set_("A", addEdge=["7>12", "12>7"], color="cyan")), (.6, set_("A", addEdge=["2>12", "12>2"], color=2)), (.85, pip("nod")))
V.line("A relation with all three is called an equivalence relation. It is the exact way to say: same kind.",
       r"All three: *equivalence relation*, the exact way to say same kind.",
       (.2, hl("SA", dur=3)), (.35, hl("SB", dur=3)), (.8, pip("cheer")), gap=.95)

# ---- the proof
V.line("In the exam you must prove it. Same remainder? Subtract, and it cancels. So five divides the difference, like seven minus two.",
       r"The remainder cancels: $5\mid (a-b)$, read *5 divides $a-b$*.",
       (0, clear()), (.35, add("def", "tex", tex=r"a\sim b\iff 5\mid (a-b)", x=960, y=430, size=110, align="center")),
       (.82, add("ex", "tex", tex=r"7-2=5\cdot 1", x=960, y=640, size=90, align="center", color="cyan")), (.8, pip("point", look=[1000, 600])),
       head=("Exam task", "Show it is an equivalence relation"))
V.line("You can't test every number. So take letters that can be any number, and write three short proofs.",
       r"Not every number: *any letters* $a,\ b,\ c\in\Z$. Three short proofs.",
       (0, rm("ex")), (0, move("def", x=960, y=330, s=.72)),
       (.55, add("t1", "text", text="Reflexive", x=130, y=455, size=56, color=3)), (.65, add("t2", "text", text="Symmetric", x=130, y=580, size=56, color="yellow")), (.75, add("t3", "text", text="Transitive", x=130, y=705, size=56, color=2)))
V.line("Reflexive. We need a minus a. That is zero, and zero is five times zero. So a is related to itself.".replace(" a minus a", " [a] minus [a]").replace("So a is", "So [a] is"),
       r"$a-a=0=5\cdot 0$, so *$a\sim a$*.",
       (.25, add("p1", "tex", tex=r"a-a=0=5\cdot 0\;\Rightarrow\; a\sim a", x=560, y=455, size=66)), (.85, pip("nod")))
V.line("Symmetric. Start with what you know: a minus b is five times some whole number k.".replace(": a ", ": [a] "),
       r"Start from what you *know*: $a-b=5k$.",
       (0, hl("t2", dur=2)), (.45, add("p2", "tex", tex=r"a-b=5k", x=560, y=580, size=66)), (.2, pip("write")))
V.line("Turn it around: b minus a is five times minus k. Still a multiple of five. So b is related to a.".replace("minus a is", "minus [a] is").replace("to a.", "to [a]."),
       r"Turn it around: $b-a=5\cdot(-k)$, so *$b\sim a$*.",
       (.1, set_("p2", tex=r"a-b=5k\;\Rightarrow\; b-a=5(-k)\;\Rightarrow\; b\sim a")), (.85, pip("nod")))
V.line("Transitive. Now you know two things: a minus b is five k, and b minus c is five m.".replace(": a ", ": [a] "),
       r"You know *two* things: $a-b=5k$ and $b-c=5m$.",
       (0, hl("t3", dur=2)), (.35, add("p3", "tex", tex=r"a-b=5k,\quad b-c=5m", x=560, y=705, size=66)))
V.line("Add them, and the b disappears. a minus c is five times the sum of k and m. So a is related to c.".replace(". a ", ". [a] ").replace("So a", "So [a]"),
       r"*Add*: the $b$ cancels. $a-c=5(k+m)$, so *$a\sim c$*.",
       (.25, add("p4", "tex", tex=r"\text{add: }\; a-c=5(k+m)\;\Rightarrow\; a\sim c", x=560, y=825, size=66)), (.15, hl("p3")), (.9, pip("cheer")), gap=1)

# ---- recognise
V.line("Another real exam rule: two bit strings are related when they have the same number of ones.",
       r"Exam rule: $s\sim t$ when they have the *same number of 1s*.",
       (0, clear()), (.3, add("s1", "tiles", cells=["0", "1", "1"], x=330, y=330, cell=120, mark={1: 3, 2: 3})), (.4, add("s2", "tiles", cells=["1", "0", "1"], x=1160, y=330, cell=120, mark={0: 3, 2: 3})),
       (.5, add("sim", "tex", tex=r"\sim", x=930, y=430, size=130, align="center")),
       head=("Recognise it", "The rule says \"the same ...\""))
V.line("Same count is about equal numbers. So the three proofs are one line each.",
       r"Write $w(s)$ for the number of 1s: only *equal numbers*.",
       (.15, add("w", "steps", lines=[r"&w(s)=w(s)", r"&w(s)=w(t)\Rightarrow w(t)=w(s)", r"&w(s)=w(t),\; w(t)=w(u)\Rightarrow w(s)=w(u)"], n=1, x=330, y=590, size=64)),
       (.5, set_("w", n=2)), (.7, set_("w", n=3)), (.9, pip("nod")), gap=.8)

# ---- trap + takeaway
V.line("The trap: proving it with examples. Seven and two work both ways. That says nothing about the other numbers.",
       r"The trap: an *example* is not a proof.",
       (0, clear()), (.15, add("bad", "tex", tex=r"7\sim 2\text{ and }2\sim 7\text{, so symmetric}", x=960, y=430, size=84, align="center")),
       (.6, cross("bad")), (.4, pip("worried")),
       head=("Watch out", "Use letters, not examples", 4))
V.line("Write it with letters. Assume a is related to b, and show that b is related to a.".replace("Assume a", "Assume [a]").replace("to a.", "to [a]."),
       r"*Assume* $a\sim b$. *Show* $b\sim a$.",
       (.25, add("good", "tex", tex=r"\text{Let }a\sim b.\;\text{ Then }\dots\text{ so }b\sim a.", x=960, y=650, size=84, align="center", color=3)), gap=.9)
V.line("So remember. Same kind means three proofs: to itself, back again, and the shortcut. Then write: so it is an equivalence relation.",
       r"*Itself, back again, shortcut*. Then write the conclusion.",
       (0, clear()), (.3, add("r1", "tex", tex=r"a\sim a", x=560, y=380, size=92)), (.3, add("q1", "text", text="itself", x=1080, y=380, size=64, color=3)),
       (.42, add("r2", "tex", tex=r"a\sim b\Rightarrow b\sim a", x=290, y=540, size=92)), (.42, add("q2", "text", text="back again", x=1080, y=540, size=64, color="yellow")),
       (.55, add("r3", "tex", tex=r"a\sim b,\; b\sim c\Rightarrow a\sim c", x=130, y=700, size=92)), (.55, add("q3", "text", text="shortcut", x=1080, y=700, size=64, color=2)),
       (.8, pip("cheer")), head=("Remember", "Three proofs, one conclusion", 3))

V.notes(understand="An equivalence relation is the exact way to say \"these two are the same kind\". Same kind always works with itself, in both directions, and in chains: that is reflexive, symmetric and transitive.",
        remember=["Reflexive: show a ~ a. Symmetric: assume a ~ b, show b ~ a. Transitive: assume a ~ b and b ~ c, show a ~ c.",
                  "For a ≡ b (mod n) write the difference as n·k. Then flip the sign (symmetric) and add the two equations (transitive).",
                  "A rule \"a and b have the same ...\" is an equivalence relation. Finish with: all three hold, so R is an equivalence relation."],
        trap="Checking examples instead of proving it for any letters. An example can only show that a property fails, never that it always holds.",
        check=("On X = {1, 2, 3}, let R = {(1,1), (2,2), (3,3), (1,2), (2,1), (2,3), (3,2)}. Is R an equivalence relation?",
               "No. It is reflexive (all three loops) and symmetric (every pair also appears reversed). But (1,2) and (2,3) are in R and (1,3) is not, so it is **not transitive**."))
V.save()
