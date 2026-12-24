from dsl import *
V = Video("algebra-R4", topic="R4", title="Set laws and how to prove them", next="Next: Cartesian product", poster=8)

LX, RX, CY = 480, 1440, 500                # two pictures side by side
L, Rr = r"\rlap{\kern.05em{\color{#EDE6D6}\rule[0.84em]{2.66em}{0.045em}}}X\cup Y", r"\bar{X}\cap\bar{Y}"
def venn(id, x, **k): return add(id, "venn", x=x, y=CY, r=150, u=True, labels=["$X$", "$Y$"], over=True, **k)

# ---- hook
V.line("Two students describe a group. One says: not in the tennis or the chess club. The other says: not in tennis, and not in chess.",
       r"*Not in (tennis or chess)*. Or: *not in tennis and not in chess*.",
       (.12, add("a", "text", text="not in ( tennis *or* chess )", x=960, y=430, size=84, align="center")), (.65, add("b", "text", text="not in tennis *and* not in chess", x=960, y=670, size=84, align="center")), (.05, pip("wave")),
       head=("The question", "Do they mean the same people?"))
V.line("Do they mean the same people? It sounds like yes. But in the exam, you have to prove it.",
       r"Same people? It sounds like it. But can you *prove* it?",
       (.1, add("eq", "text", text="= ?", x=960, y=555, size=84, align="center", color="yellow")), (.12, pip("think")), (.75, hl("a", dur=1.5)), (.75, hl("b", dur=1.5)), gap=.8)

# ---- intuition: the picture of De Morgan
V.line("Let's draw both. On the left, start with the union: X or Y. The complement is everything outside.",
       r"Left: the complement of $X\cup Y$ is *everything outside*.",
       (0, clear()), (.12, venn("v1", LX)), (.4, set_("v1", fill="or", color=0)), (.72, set_("v1", fill="nor", color="cyan")), (.75, add("l1", "tex", tex=L, x=LX, y=820, size=88, align="center")),
       head=("The idea", "Draw both sides"))
V.line("On the right: outside X. Then outside Y. Now keep only what is in both of those.",
       r"Right: outside $X$ *and* outside $Y$.",
       (0, venn("v2", RX)), (.18, set_("v2", fill="notA", color=0)), (.45, set_("v2", fill="notB", color=2)), (.8, set_("v2", fill="nor", color="cyan")), (.8, add("l2", "tex", tex=Rr, x=RX - 60, y=820, size=88, align="center")))
V.line("Same region! This is De Morgan's law. The bar goes onto each set, and the union flips to an intersection.",
       r"*De Morgan*: the bar goes to each set, and $\cup$ *flips* to $\cap$.",
       (.05, add("e", "tex", tex="=", x=960, y=820, size=100, align="center", color="yellow")), (.1, pip("wow")), (.5, hl("l2", dur=2)), (.75, hl("e", dur=1.5)), gap=.9)

# ---- explanation: laws are logic in disguise
V.line("Why does this look like logic? Because it is logic. Being in a union means: in X, or in Y.",
       r"Set laws are *logic laws* in disguise.",
       (0, clear()), (.45, add("t", "table", rows=[["sets", "logic"], [r"$\cup$", "or"], [r"$\cap$", "and"], [r"$\bar{X}$", "not"]], x=560, y=300, size=68, rowh=130, colw=[400, 400], n=1, vline=1)), (.6, set_("t", n=2)),
       head=("Why it works", "Translate sets into logic"))
V.line("Being in an intersection means and. Being in the complement means not. So every set law is a logic law.",
       r"$\cap$ is *and*, the complement is *not*.",
       (.2, set_("t", n=3)), (.55, set_("t", n=4)), (.85, pip("nod")), gap=.9)

# ---- the proof
V.line("That gives the proof. Take any x on the left side, and rewrite what it means, step by step.",
       r"Take *any* $x$ on the left and *rewrite* what it means.",
       (0, clear()), (.35, add("p", "steps", lines=[r"&x\in\rlap{\kern.05em{\color{#EDE6D6}\rule[0.84em]{2.66em}{0.045em}}}X\cup Y", [r"\Leftrightarrow\;\;&x\notin X\cup Y", "complement means not"], [r"\Leftrightarrow\;\;&x\notin X\ \text{and}\ x\notin Y", "not in either one"], [r"\Leftrightarrow\;\;&x\in\bar{X}\ \text{and}\ x\in\bar{Y}", "complement again"], [r"\Leftrightarrow\;\;&x\in\bar{X}\cap\bar{Y}", "and = intersection"]], n=1, x=150, y=330, size=74, lh=.62)), (.4, pip("write")),
       head=("Way 1: follow one element", "The proof in five lines"))
V.line("In the complement means: x is not in the union.",
       r"In the complement = *not in* the union.",
       (.35, set_("p", n=2)), (.6, hl("p", line=1, dur=2)))
V.line("Not in the union means it's not in X, and it's not in Y. If it were in one of them, it would be in the union.",
       r"Not in the union = not in $X$ *and* not in $Y$.",
       (.15, set_("p", n=3)), (.3, hl("p", line=2, dur=4)), (.65, pip("think")), gap=.8)
V.line("Not in X is the same as: in the complement of X. Same for Y.",
       r"$x\notin X$ is the same as $x\in\bar{X}$.",
       (.15, set_("p", n=4)), (.4, hl("p", line=3, dur=2.5)))
V.line("And in both means: in the intersection. That's the right side. Done.",
       r"In both = in the *intersection*. That is the right side.",
       (.1, set_("p", n=5)), (.5, hl("p", line=4, dur=2.5)), (.85, pip("cheer")))
V.line("Those double arrows matter. Each step works both ways, so both sets have exactly the same elements.",
       r"Every step is *$\Leftrightarrow$*: it works both ways, so the sets are *equal*.",
       (.05, hl("p", line=1, dur=1.2)), (.25, hl("p", line=2, dur=1.2)), (.45, hl("p", line=3, dur=1.2)), (.65, hl("p", line=4, dur=1.5)), gap=.9)

# ---- way 2
V.line("The second way: use laws you already have. Let's simplify this. Both brackets start with X union, so pull that part out front.",
       r"*Distributive law* backwards: pull out $X\,\cup$.",
       (0, clear()), (.35, add("q", "steps", lines=[r"&(X\cup Y)\cap(X\cup\bar{Y})", [r"=\;&X\cup(Y\cap\bar{Y})", "distributive law"], [r"=\;&X\cup\emptyset", r"nothing is in both $Y$ and $\bar{Y}$"], r"=\;&X"], n=1, x=200, y=370, size=84, lh=.62)), (.9, set_("q", n=2)),
       head=("Way 2: use known laws", "One law per line"))
V.line("Nothing is in Y and outside Y at the same time. So that part is empty, and only X is left.",
       r"$Y\cap\bar{Y}=\emptyset$, so only *$X$* is left.",
       (.05, hl("q", line=1, dur=2)), (.5, set_("q", n=3)), (.85, set_("q", n=4)), (.9, pip("nod")), gap=.9)

# ---- trap
V.line("The trap is forgetting the flip. Take a universe of one to four, X is one, two, and Y is two, three.",
       r"$U=\{1,2,3,4\}$, $X=\{1,2\}$, $Y=\{2,3\}$",
       (0, clear()), (.08, add("w", "tex", tex=r"\rlap{\kern.05em{\color{#EDE6D6}\rule[0.84em]{2.66em}{0.045em}}}X\cup Y=\bar{X}\cup\bar{Y}\;?", x=960, y=360, size=92, align="center")), (.12, pip("worried")), (.45, add("d", "tex", tex=r"X=\{1,2\}\quad Y=\{2,3\}", x=960, y=510, size=76, align="center", color="dim")),
       head=("Watch out", "Don't forget the flip", 4))
V.line("Outside the union, there's only four. But without the flip you get one, three and four. Wrong set.",
       r"Left: $\{4\}$. Right: $\{3,4\}\cup\{1,4\}=\{1,3,4\}$. *Not equal!*",
       (.2, add("g", "tex", tex=r"\rlap{\kern.05em{\color{#58BE95}\rule[0.84em]{2.66em}{0.045em}}}X\cup Y=\{4\}", x=500, y=690, size=80, align="center", color=3)), (.6, add("h", "tex", tex=r"\bar{X}\cup\bar{Y}=\{1,3,4\}", x=1260, y=690, size=80, align="center", color=4)), (.88, cross("w")), gap=.9)

# ---- takeaway
V.line("So to prove a set law: write x is in the left side, translate to or, and, not, and walk to the right side.",
       r"Start with $x\in$ left side, *translate to logic*, walk to the right side.",
       (0, clear()), (.12, add("r1", "text", text=r"1.  start: $x\in$ left side", x=200, y=400, size=76)), (.4, add("r2", "text", text="2.  translate: *or, and, not*", x=200, y=550, size=76)), (.75, add("r3", "text", text=r"3.  one $\Leftrightarrow$ per line, to the right side", x=200, y=700, size=76)), (.9, pip("cheer")),
       head=("Remember", "Translate, then walk across", 3))

V.notes(understand="Set laws are logic laws in disguise: ∪ is or, ∩ is and, complement is not. Two sets are equal when they have exactly the same elements, so a proof follows one element x from the left side to the right side.",
        remember=["De Morgan: the complement of X ∪ Y is X̄ ∩ Ȳ, and the complement of X ∩ Y is X̄ ∪ Ȳ.",
                  "Proof with ⇔ on every line, **or** show X ⊆ Y and Y ⊆ X. Give a reason for each step.",
                  "Distributive: X ∪ (Y ∩ Z) = (X ∪ Y) ∩ (X ∪ Z), and the same with ∪ and ∩ swapped."],
        trap="Moving the bar inside without flipping the sign. The complement of X ∪ Y is X̄ ∩ Ȳ, not X̄ ∪ Ȳ. One example with numbers can show that a law is wrong, but it never proves that a law is right.",
        check=("Prove that X \\ (Y ∪ Z) = (X \\ Y) ∩ (X \\ Z).",
               "x ∈ X \\ (Y ∪ Z) ⇔ x ∈ X and x ∉ Y ∪ Z ⇔ x ∈ X and x ∉ Y and x ∉ Z ⇔ (x ∈ X and x ∉ Y) and (x ∈ X and x ∉ Z) ⇔ x ∈ (X \\ Y) ∩ (X \\ Z). ∎"))
V.save()
