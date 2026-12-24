from dsl import *
V = Video("algebra-L8", topic="L8", title="Satisfiable, tautology, contradiction", next="Next: valid arguments", poster=6)

# ---- hook
V.line("A real exam question. If p, then q. And also: if p, then not q.",
       r"From a real exam: *$p\to q$* and also *$p\to\neg q$*.",
       (.05, add("f", "tex", tex=r"\cssId{a}{(p\to q)}\cssId{b}{\;\land\;(p\to\neg q)}", x=960, y=470, size=120, align="center", hide=["a", "b"])),
       (.35, set_("f", show="a")), (.7, set_("f", show="b")), (.2, pip("wave")),
       head=("The question", "Can this ever be true?"))
V.line("It looks impossible. p seems to lead to q, and to not q. Can it ever be true?",
       r"It looks *impossible*. Can it ever be true?",
       (.3, hl("f", part="a", dur=2)), (.6, hl("f", part="b", color=4, dur=2)), (.3, pip("worried")),
       (.8, add("s", "text", text=r"Show that it is *satisfiable*.", x=960, y=670, size=68, align="center")), gap=.9)

# ---- three words
V.line("Every formula gives a last column in its truth table. That column decides the name.",
       r"The *last column* decides the name.",
       (0, clear()), (.1, add("t", "table", rows=[[r"$p$", r"$q$", "", "", ""], ["T", "T", "", "", ""], ["T", "F", "", "", ""], ["F", "T", "", "", ""], ["F", "F", "", "", ""]],
                             x=150, y=265, size=56, rowh=90, colw=[130, 130, 385, 385, 385], tf=True, vline=2)),
       head=("The idea", "Look down the last column"))
V.line("p or not p. One of the two always holds. So it's true, true, true, true: a tautology.",
       r"All T: a *tautology*.",
       (.05, set_("t", cell=[0, 2], val=r"$p\lor\neg p$")), (.5, set_("t", cell=[1, 2], val="T")), (.58, set_("t", cell=[2, 2], val="T")), (.66, set_("t", cell=[3, 2], val="T")), (.74, set_("t", cell=[4, 2], val="T")),
       (.86, add("n1", "text", text="tautology", x=602, y=790, size=56, align="center", color=3)))
V.line("p and not p. Never both. All false: a contradiction.",
       r"No T at all: a *contradiction*.",
       (.05, set_("t", cell=[0, 4], val=r"$p\land\neg p$")), (.5, set_("t", cell=[1, 4], val="F")), (.56, set_("t", cell=[2, 4], val="F")), (.62, set_("t", cell=[3, 4], val="F")), (.68, set_("t", cell=[4, 4], val="F")),
       (.85, add("n3", "text", text="contradiction", x=1372, y=790, size=56, align="center", color=4)))
V.line("And p implies q has at least one true row. That is all satisfiable means: you can make it true.",
       r"At least one T: *satisfiable*. You *can* make it true.",
       (.05, set_("t", cell=[0, 3], val=r"$p\to q$")), (.25, set_("t", cell=[1, 3], val="T")), (.3, set_("t", cell=[2, 3], val="F")), (.35, set_("t", cell=[3, 3], val="T")), (.4, set_("t", cell=[4, 3], val="T")),
       (.62, add("n2", "text", text="satisfiable", x=987, y=790, size=56, align="center", color="cyan")), (.8, hl("t", cell=[1, 3], dur=2)), (.85, pip("nod")))
V.line("So a tautology is satisfiable too. It has plenty of true rows.",
       r"A tautology is satisfiable *too*.",
       (.2, hl("t", col=2, color=3, dur=3)), (.35, add("n1b", "text", text="also satisfiable", x=602, y=862, size=48, align="center", color="cyan")), (.6, pip("point", look=[700, 500])), gap=.9)

# ---- worked example
V.line("Back to the exam question. We don't need the whole table. One true row is enough, so let's hunt for it.",
       r"No full table needed: *hunt for one true row*.",
       (0, clear()), (.05, add("g", "tex", tex=r"\cssId{a}{(p\to q)}\;\land\;\cssId{b}{(p\to\neg q)}", x=960, y=340, size=104, align="center")), (.6, pip("think")),
       head=("Exam question", "Hunt for one true row"))
V.line("It's an and, so both parts must be true. Try p true first.",
       r"Both parts must be T. *Try $p=\T$.*",
       (.1, hl("g", part="a", dur=2)), (.3, hl("g", part="b", dur=2)), (.7, add("a", "text", text=r"$p=\T$:", x=250, y=500, size=76)))
V.line("Then the first part needs q true. The second part needs q false. That's a clash.",
       r"$q=\T$ and $q=\F$: *clash*.",
       (.2, add("a1", "text", text=r"$q=\T$", x=560, y=500, size=76, color=3)), (.2, hl("g", part="a", dur=2)), (.58, add("a2", "text", text=r"and  $q=\F$", x=800, y=500, size=76, color=4)), (.58, hl("g", part="b", dur=2)),
       (.88, add("no", "mark", kind="no", x=1260, y=478, size=80)), (.88, pip("worried")))
V.line("Now try p false. If p is false, the promise p implies something is never broken. It counts as true.",
       r"*Try $p=\F$*: then $\F\to$ anything is T.",
       (.1, add("b", "text", text=r"$p=\F$:", x=250, y=640, size=76)), (.45, add("b1", "tex", tex=r"(\F\to q)\land(\F\to\neg q)", x=560, y=640, size=76)),
       (.9, add("b2", "tex", tex=r"=\T\land\T", x=1230, y=640, size=76, color=3)))
V.line("So both parts are true, whatever q is. Found it.",
       r"Both parts are T, *whatever $q$ is*.",
       (.1, hl("g", part="a", color=3, dur=2)), (.25, hl("g", part="b", color=3, dur=2)), (.6, add("yes", "mark", kind="yes", x=1690, y=618, size=80)), (.7, pip("cheer")))
V.line("Write this: for p false and q true, the formula is true. So it is satisfiable. Done.",
       r"The answer: one row, and the word *satisfiable*.",
       (.1, add("w", "text", text=r"For $p=\F$, $q=\T$ the formula is T, so it is *satisfiable*.", x=250, y=800, size=50)), (.15, pip("write")), gap=1.0)

# ---- contradiction by force
V.line("What if no row works? Take this one. p or q, and not p, and not q.",
       r"What if *no row* works?",
       (0, clear()), (.3, add("c", "tex", tex=r"\cssId{a}{(p\lor q)}\;\land\;\cssId{b}{\neg p}\;\land\;\cssId{c}{\neg q}", x=960, y=370, size=104, align="center")), (.2, pip("think")),
       head=("The other case", "When every try is forced to fail"))
V.line("Not p forces p false. Not q forces q false. But then p or q is false. No choice is left: a contradiction.",
       r"Forced: $p=\F$, $q=\F$. Then $p\lor q=\F$: *contradiction*.",
       (.03, hl("c", part="b", dur=2)), (.1, add("c1", "tex", tex=r"p=\F", x=330, y=560, size=90)), (.25, hl("c", part="c", dur=2)), (.32, add("c2", "tex", tex=r"q=\F", x=680, y=560, size=90)),
       (.52, hl("c", part="a", color=4, dur=3)), (.58, add("c3", "tex", tex=r"p\lor q=\F", x=1050, y=560, size=90, color=4)), (.82, add("c4", "text", text="not satisfiable: a contradiction", x=960, y=740, size=68, align="center", color=4)), (.9, pip("nod")), gap=.9)

# ---- SAT, trap, takeaway
V.line("Checking every row works, but ten variables already mean over a thousand rows. For big formulas no efficient method is known. That is the SAT problem.",
       r"*SAT problem*: is it satisfiable? No efficient method is known.",
       (0, clear()), (.15, add("k", "steps", lines=[r"n\text{ variables} &: \;2^n\text{ rows}", r"n=10 &: \;1024\text{ rows}"], n=1, x=480, y=480, size=96)), (.32, set_("k", n=2)), (.6, pip("worried")),
       head=("Good to know", "The SAT problem", 1))
V.line("One trap. Finding one false row does not make a formula unsatisfiable. It only shows: not a tautology.",
       r"One F row only shows: *not a tautology*.",
       (0, clear()), (.2, add("x1", "text", text=r"one F row  $\Rightarrow$  not satisfiable", x=960, y=430, size=76, align="center", color=4)), (.5, cross("x1")), (.45, pip("worried")),
       (.68, add("x2", "text", text=r"one F row  $\Rightarrow$  *not a tautology*", x=960, y=620, size=76, align="center")),
       head=("Watch out", "What one false row tells you", 4), gap=.9)
V.line("Satisfiable: show one true row. Not a tautology: show one false row.",
       r"One row is a full answer: *one T* or *one F*.",
       (0, clear()), (.05, add("r", "table", rows=[["to show", "you need"], ["satisfiable", "one T row"], ["not a tautology", "one F row"], ["tautology", "all rows T"], ["contradiction", "all rows F"]], n=1, x=360, y=270, size=60, rowh=104, colw=[620, 580], vline=1)),
       (.1, set_("r", n=2)), (.6, set_("r", n=3)), head=("Remember", "One row, or all rows?", 3))
V.line("Tautology or contradiction: argue for all rows. Hunt first, and only then draw the table.",
       r"Tautology, contradiction: *all rows*. Hunt first, table second.",
       (.05, set_("r", n=4)), (.2, set_("r", n=5)), (.8, pip("cheer")))

V.notes(understand="A formula is satisfiable if at least one choice of T and F makes it true. A tautology is true for every choice, a contradiction for none.",
        remember=["Satisfiable: write down one row that gives T. That is the whole proof.",
                  "Not a tautology: write down one row that gives F.",
                  "Contradiction: show that every choice is forced to fail (or give the full table)."],
        trap="One F row does not mean “not satisfiable”. It only shows that the formula is not a tautology.",
        check=("Is (p ∨ q) ∧ (¬p ∨ q) ∧ ¬q satisfiable?", "No. ¬q forces q = F. Then p ∨ q needs p = T, but ¬p ∨ q needs p = F. Clash, so it is a contradiction."))
V.save()
