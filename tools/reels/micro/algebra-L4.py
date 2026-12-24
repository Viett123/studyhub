from dsl import *
V = Video("algebra-L4", topic="L4", title="Building truth tables", next="Next: Boolean functions", poster=13)
def c(r, k, v, t="t"): return set_(t, cell=[r, k], val=v)

# ---- hook
V.line("Two plus three times four. That's fourteen, not twenty, because times goes first. Logic has an order like that too.",
       r"$2+3\cdot 4=14$, not 20: *times goes first*.",
       (0, add("a", "tex", tex=r"2+3\cdot 4", x=960, y=430, size=150, align="center")), (.02, pip("wave")), (.3, set_("a", tex=r"2+3\cdot 4=14")), (.5, set_("a", tex=r"2+(3\cdot 4)=14")),
       (.72, add("b", "tex", tex=r"\neg p\land (p\to q)", x=960, y=690, size=130, align="center", color="cyan")), (.9, pip("think", say="?")),
       head=("The question", "What do you do first?"))
V.line("Here it is. Not comes first. Then and, then or. Then the arrow, which we read as: implies. The double arrow comes last.",
       r"Order: *$\neg,\ \land,\ \lor,\ \to,\ \leftrightarrow$* (iff: if and only if)",
       (0, clear()), *[(f, add(f"b{i}", "box", x=180 + 320 * i, y=430, w=260, h=230, value=v, size=120, color=[3, 0, 0, 1, 1][i], label=l, ls=44))
                       for i, (f, v, l) in enumerate([(.1, r"$\neg$", "1. not"), (.24, r"$\land$", "2. and"), (.34, r"$\lor$", "3. or"), (.44, r"$\to$", "4. then"), (.76, r"$\leftrightarrow$", "5. iff")])],
       head=("The order", "Not first, double arrow last"))
V.line("If there are brackets, they beat everything. The inside of a bracket goes first.",
       r"*Brackets* beat everything.",
       (.05, add("br", "text", text="( ... )  always first", x=960, y=800, size=72, align="center", color="yellow")), (.5, hl("br")), (.6, pip("nod")), gap=.8)

# ---- rows
V.line("Next: how many rows? One letter has two cases. Each new letter doubles that. So two letters give four rows, three letters give eight.",
       r"$n$ letters: *$2^n$ rows*",
       (0, clear()), (.3, add("r", "steps", lines=[r"1\text{ letter}:&\quad 2", r"2\text{ letters}:&\quad 2\cdot 2=4", r"3\text{ letters}:&\quad 2\cdot 2\cdot 2=8"], x=520, y=390, size=100, lh=.8)), (.75, set_("r", n=2)), (.92, set_("r", n=3)), (.4, pip("point", look=[900, 400])),
       head=("The rows", "Every case, none missing"), gap=.8)
R8 = [["$p$", "$q$", "$r$"]] + [["", "", ""] for _ in range(8)]
V.line("To miss none, fill by halves. The first column: half true, half false. So four and four.",
       r"Column 1: *4 T, then 4 F*.",
       (0, clear()), (.02, add("t", "table", tf=True, rows=R8, x=600, y=250, colw=[240, 240, 240], rowh=68, size=50, vline=[1, 2])),
       *[(.45 + .035 * i, c(i + 1, 0, "T")) for i in range(4)], *[(.75 + .05 * i, c(i + 5, 0, "F")) for i in range(4)])
V.line("Second column: half of that. Two true, two false, and again.",
       r"Column 2: *in twos*.",
       *[(.25 + .09 * i, c(i + 1, 1, "TTFFTTFF"[i])) for i in range(8)])
V.line("Last column: true, false, true, false. Now every case is there exactly once.",
       r"Column 3: *T, F, T, F, ...*",
       *[(.1 + .06 * i, c(i + 1, 2, "TFTFTFTF"[i])) for i in range(8)], (.8, hl("t", dur=2)), (.85, pip("nod", say="8")), gap=1)

# ---- example
V.line("Now an exercise from your sheet. Not p, and, p implies q. Two letters, so four rows.",
       r"$\neg p\land(p\to q)$: two letters, *4 rows*.",
       (0, clear()), (.03, add("t", "table", tf=True, rows=[["$p$", "$q$", "", "", ""], ["T", "T", "", "", ""], ["T", "F", "", "", ""], ["F", "T", "", "", ""], ["F", "F", "", "", ""]], n=1, x=225, y=270, colw=[160, 160, 240, 290, 500], rowh=104, size=60, vline=[2, 3, 4])),
       (.35, c(0, 4, r"$\neg p\land(p\to q)$")), (.7, set_("t", n=2)), (.76, set_("t", n=3)), (.82, set_("t", n=4)), (.88, set_("t", n=5)), (.2, pip("write")),
       head=("Example", "One column per small step"))
V.line("The answer goes in the last column. Before it, we need two small pieces: not p, and p implies q.",
       r"First the small pieces: *$\neg p$* and *$p\to q$*.",
       (.08, hl("t", col=4, dur=2)), (.65, c(0, 2, r"$\neg p$")), (.82, c(0, 3, r"$p\to q$")))
V.line("Not p: just flip the p column. False, false, true, true.",
       r"$\neg p$: *flip* the $p$ column.",
       (.1, hl("t", col=0, dur=2)), (.5, c(1, 2, "F")), (.62, c(2, 2, "F")), (.76, c(3, 2, "T")), (.9, c(4, 2, "T")))
V.line("p implies q: false only where p is true and q is false. That's row two. All the others are true.",
       r"$p\to q$: F only for $p=T$, $q=F$.",
       (.35, hl("t", row=2, dur=2)), (.6, c(2, 3, "F")), (.8, c(1, 3, "T")), (.86, c(3, 3, "T")), (.92, c(4, 3, "T")))
V.line("Now join these two columns with and. We only look at them. True needs both to be true.",
       r"Join the two columns with *$\land$*: both must be T.",
       (.2, hl("t", col=2, dur=3)), (.2, hl("t", col=3, dur=3)), (.6, pip("think")))
V.line("Row one: false and true, so false. Row two: false. Row three: true and true, so true. Row four: true again.",
       r"Last column: *F, F, T, T*",
       (.02, hl("t", row=1, dur=1.8)), (.25, c(1, 4, "F")), (.33, hl("t", row=2, dur=1)), (.44, c(2, 4, "F")), (.5, hl("t", row=3, dur=1.8)), (.76, c(3, 4, "T")), (.82, hl("t", row=4, dur=1.4)), (.95, c(4, 4, "T")), (.97, pip("cheer")), gap=.8)
V.line("See? The last column is the same as not p. So this long formula just says: not p.",
       r"Same column as $\neg p$: the formula just says *$\neg p$*.",
       (.1, hl("t", col=4, dur=4)), (.35, hl("t", col=2, dur=3)), (.85, pip("wow")), gap=1)

# ---- trap
V.line("The trap: reading not p or q as not, of the whole thing. Not only grabs the p next to it, unless there's a bracket.",
       r"*$\neg$ grabs only what stands next to it*.",
       (0, clear()), (.1, add("x", "tex", tex=r"\neg p\lor q", x=960, y=370, size=130, align="center")), (.3, add("bad", "tex", tex=r"\neg(p\lor q)", x=520, y=640, size=120, align="center")), (.4, pip("worried")), (.5, cross("bad")),
       (.68, add("good", "tex", tex=r"(\neg p)\lor q", x=1390, y=640, size=120, align="center", color=3)), (.8, hl("good")),
       head=("Watch out", "How far does “not” reach?", 4), gap=.9)

# ---- takeaway
V.line("So: count the rows. Fill them by halves. Then one column for every small step, from the inside out.",
       r"Rows, halves, then *one column per step*.",
       (0, clear()), (.08, add("r1", "text", text="1.  $2^n$ rows", x=200, y=390, size=72)), (.32, add("r2", "text", text="2.  fill by halves: 4 and 4, in twos, T F T F", x=200, y=530, size=72)), (.65, add("r3", "text", text="3.  one column per small step", x=200, y=670, size=72)), head=("Remember", "Slow columns, safe marks", 3))
V.line("If you're not sure about the order, write brackets first.",
       r"Not sure? *Write brackets first.*",
       (.45, add("r4", "text", text="4.  not sure? add brackets", x=200, y=810, size=72)), (.85, pip("cheer")))

V.notes(understand="A truth table lists every possible case once and works out the formula piece by piece. Each small piece gets its own column, so you never have to do two steps in your head.",
        remember=["n letters give 2ⁿ rows. First column half T, half F; each next column halves the blocks.",
                  "Order: ¬, then ∧, ∨, →, and ↔ last. Brackets beat everything.",
                  "Work from the inside out, one column per step."],
        trap="Letting ¬ reach too far: ¬p ∨ q means (¬p) ∨ q, not ¬(p ∨ q).",
        check=("Put brackets into p ∨ q → ¬p ∧ q and find its value for p = F, q = T.",
               "(p ∨ q) → ((¬p) ∧ q). Left: F ∨ T = T. Right: T ∧ T = T. So T → T = **T**."))
V.save()
