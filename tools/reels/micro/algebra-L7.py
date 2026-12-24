from dsl import *
V = Video("algebra-L7", topic="L7", title="DNF and CNF", next="Next: satisfiable or not", poster=16)
H = [r"$p$", r"$q$", r"$f$", "", ""]
R = [["T", "T", "T", "", ""], ["T", "F", "F", "", ""], ["F", "T", "F", "", ""], ["F", "F", "T", "", ""]]
CW = [105, 105, 125, 225, 225]
TB = dict(x=130, y=300, size=54, rowh=92, colw=CW, tf=True, vline=2)

# ---- hook
V.line("Here is a truth table. But the formula that made it is lost.",
       r"A truth table, but its *formula is lost*.",
       (0, add("t", "table", rows=[H[:3]] + [r[:3] for r in R], n=1, **{**TB, "colw": [150, 150, 170], "x": 300})),
       (.15, set_("t", n=3)), (.35, set_("t", n=5)), (.4, pip("wave")),
       (.62, add("q", "tex", tex=r"f=\;?", x=1150, y=570, size=150, color="cyan")),
       head=("The question", "Can you rebuild the formula?"))
V.line("You can always rebuild one, just from the table. There are even two ways.",
       r"You can always rebuild one. *Two ways*:",
       (.1, hl("t", col=2, dur=2)), (.3, pip("think")))
V.line("Way one: describe the true rows. Way two: forbid the false rows.",
       r"Describe the *true rows*, or forbid the *false rows*.",
       (0, rm("q")), (.12, add("w1", "text", text=r"1.  describe the T rows", x=960, y=470, size=66, color=3)), (.15, hl("t", row=1, color=3)), (.15, hl("t", row=4, color=3)),
       (.58, add("w2", "text", text=r"2.  forbid the F rows", x=960, y=620, size=66, color=4)), (.62, hl("t", row=2, color=4)), (.62, hl("t", row=3, color=4)), gap=.9)

# ---- DNF
V.line("Start with the first true row. Here p is true and q is true.",
       r"First T row: $p=\T$, $q=\T$.",
       (0, clear()), (0, add("t", "table", rows=[H] + R, **TB)), (.3, hl("t", row=1, color=3, dur=3)), (.3, pip("point", look=[500, 440])),
       head=("Way 1: DNF", "Describe the true rows", 3))
V.line("So write: p and q. An and is picky. It is true only when every part is true.",
       r"*$p\land q$*: an *and* is true only if every part is true.",
       (.12, set_("t", cell=[0, 3], val=r"$p\land q$")), (.5, set_("t", cell=[1, 3], val="T")),
       (.65, set_("t", cell=[2, 3], val="F")), (.75, set_("t", cell=[3, 3], val="F")), (.85, set_("t", cell=[4, 3], val="F")))
V.line("So it catches this row, and no other row.",
       r"It catches *this row only*.", (.2, hl("t", cell=[1, 3], color=3, dur=2.5)), (.6, hl("t", col=3, dur=2)), (.7, pip("nod")))
V.line("The other true row is false, false. Which and is true there? Not p, and not q.",
       r"T row (F, F): *$\neg p\land\neg q$*",
       (.1, hl("t", row=4, color=3, dur=3)), (.65, set_("t", cell=[0, 4], val=r"$\neg p\land\neg q$")),
       (.8, set_("t", cell=[1, 4], val="F")), (.84, set_("t", cell=[2, 4], val="F")), (.88, set_("t", cell=[3, 4], val="F")), (.95, set_("t", cell=[4, 4], val="T")))
V.line("Our f is true in the first row, or in the last row. So join the pieces with or.",
       r"First row *or* last row: join with *$\lor$*.",
       (.1, hl("t", cell=[1, 3], color=3, dur=3)), (.35, hl("t", cell=[4, 4], color=3, dur=3)),
       (.6, add("d", "tex", tex=r"(p\land q)\;{\color{green}\lor}\;(\neg p\land\neg q)", x=1385, y=470, size=70, align="center")), gap=.8)
V.line("That is the DNF, the disjunctive normal form. Disjunction is just the formal word for or.",
       r"*DNF* (disjunctive normal form): an *or* of ands.",
       (.05, add("dl", "text", text="DNF:  or of ands", x=1385, y=360, size=64, color=3, align="center")), (.4, pip("nod", say="OR")), (.6, hl("d")), gap=.9)

# ---- CNF
V.line("Way two looks only at the false rows. We want a formula that forbids them.",
       r"Now only the *false rows*: forbid them.",
       (0, clear("d", "dl")), (0, set_("d", fade=.35)), (0, set_("dl", fade=.35)), (0, add("u", "table", rows=[H] + R, **TB)),
       (.25, hl("u", row=2, color=4, dur=3)), (.3, hl("u", row=3, color=4, dur=3)), head=("Way 2: CNF", "Forbid the false rows", 4))
V.line("For that we need an or. An or is false only when every part is false.",
       r"An *or* is false only if *every part is false*.",
       (.2, pip("think")), (.5, add("o", "tex", tex=r"\F\lor\F=\F", x=1385, y=690, size=80, align="center", color=4)))
V.line("Take the row true, false. We want both parts to be false here.",
       r"Row (T, F): make *both parts false* here.",
       (0, rm("o")), (.15, hl("u", row=2, color=4, dur=4)), (.6, pip("point", look=[300, 520])))
V.line("p is true, so flip it: not p. q is already false, so keep q.",
       r"$p=\T$: flip, *$\neg p$*. $q=\F$: keep, *$q$*.",
       (.1, hl("u", cell=[2, 0], dur=2)), (.35, set_("u", cell=[0, 3], val=r"$\neg p\lor q$")), (.6, hl("u", cell=[2, 1], dur=2)),
       (.9, set_("u", cell=[2, 3], val="F")))
V.line("In the other three rows, not p or q is true. So it kills exactly one row.",
       r"$\neg p\lor q$ kills *exactly this row*.",
       (.1, set_("u", cell=[1, 3], val="T")), (.2, set_("u", cell=[3, 3], val="T")), (.3, set_("u", cell=[4, 3], val="T")),
       (.7, hl("u", cell=[2, 3], color=4, dur=2.5)), (.8, pip("nod")))
V.line("Same for the row false, true. Keep p, flip q: p or not q.",
       r"Row (F, T): *$p\lor\neg q$*",
       (.1, hl("u", row=3, color=4, dur=3)), (.6, set_("u", cell=[0, 4], val=r"$p\lor\neg q$")),
       (.75, set_("u", cell=[1, 4], val="T")), (.79, set_("u", cell=[2, 4], val="T")), (.88, set_("u", cell=[3, 4], val="F")), (.94, set_("u", cell=[4, 4], val="T")))
V.line("f must avoid the first bad row and the second one. So join with and. That is the CNF, an and of ors.",
       r"Join with *$\land$*. *CNF* (conjunctive normal form): an *and* of ors.",
       (.35, add("c", "tex", tex=r"(\neg p\lor q)\;{\color{red}\land}\;(p\lor\neg q)", x=1385, y=730, size=70, align="center")),
       (.7, add("cl", "text", text="CNF:  and of ors", x=1385, y=620, size=64, color=4, align="center")), (0, set_("d", fade=1)), (0, set_("dl", fade=1)), (.85, pip("cheer")), gap=1.0)

# ---- three variables + trap
V.line("Three variables work the same way. Say f is false in the row true, true, false.",
       r"Three variables: $f$ is F in row *(T, T, F)*.",
       (0, clear()), (.45, add("b", "table", rows=[[r"$p$", r"$q$", r"$r$", r"$f$"], ["T", "T", "F", "F"]], x=250, y=330, size=64, rowh=110, colw=[150] * 4, tf=True, vline=3)),
       head=("Exam style", "Three variables, one row"))
V.line("CNF: flip the true ones, keep the false one. Not p, or not q, or r.",
       r"Flip T, keep F: *$\neg p\lor\neg q\lor r$*",
       (.1, hl("b", row=1, color=4, dur=3)),
       (.45, add("g", "tex", tex=r"\cssId{a}{\neg p}\cssId{b}{\lor\neg q}\cssId{c}{\lor r}", x=1000, y=505, size=100, hide=["a", "b", "c"])),
       (.55, set_("g", show="a")), (.7, set_("g", show="b")), (.88, set_("g", show="c")), (.95, pip("nod")), gap=.8)
V.line("The usual mistake is to forget the flip. p and q and not r describes this row. It doesn't forbid it.",
       r"The trap: *forgetting the flip*. This describes the row, it doesn't forbid it.",
       (.05, pip("worried")), (.35, add("bad", "tex", tex=r"p\land q\land\neg r", x=1000, y=690, size=100, color=4)), (.65, cross("bad")),
       head=("Watch out", "False rows need the flip", 4), gap=.9)
V.line("So: true rows, copy the row with and, then join with or.",
       r"*T rows*: copy with $\land$, join with $\lor$ (DNF).",
       (0, clear()), (.1, add("k", "table", rows=[["", "rows", "inside", "between"], ["DNF", "T", "copy, $\\land$", "$\\lor$"], ["CNF", "F", "flip, $\\lor$", "$\\land$"]], n=2, x=270, y=330, size=64, rowh=130, colw=[260, 260, 500, 330], tf=True, vline=1)),
       (.3, hl("k", row=1, color=3, dur=3)), head=("Remember", "Copy or flip?", 3))
V.line("False rows, flip the row with or, then join with and.",
       r"*F rows*: flip with $\lor$, join with $\land$ (CNF).",
       (.05, set_("k", n=3)), (.2, hl("k", row=2, color=4, dur=3)), (.7, pip("cheer")))

V.notes(understand="A DNF describes the rows where f is T: one “and” per T row. A CNF forbids the rows where f is F: one “or” per F row, built to be false on exactly that row.",
        remember=["DNF: T rows, copy the row (p if T, ¬p if F) with ∧, join the rows with ∨.",
                  "CNF: F rows, flip the row (¬p if T, p if F) with ∨, join the rows with ∧.",
                  "Both formulas have the same truth table as f, so they are equivalent."],
        trap="Using the F rows without flipping. For the F row (T, F) the clause is ¬p ∨ q, not p ∨ ¬q.",
        check=("Find a DNF and a CNF of p ⊕ q (true when exactly one of p, q is true).", "T rows (T,F) and (F,T): DNF (p ∧ ¬q) ∨ (¬p ∧ q). F rows (T,T) and (F,F): CNF (¬p ∨ ¬q) ∧ (p ∨ q)."))
V.save()
