from dsl import *
V = Video("algebra-L6", topic="L6", title="Equivalence and De Morgan", next="Next: DNF and CNF", poster=5)
def c(r, k, v, t="t"): return set_(t, cell=[r, k], val=v)

# ---- hook
V.line("Somebody says: I'm rich and famous. You say: that's not true. What exactly did you just claim?",
       r"“I'm rich *and* famous.” Not true! So what *is* true?",
       (.02, add("r", "icon", name="banknote", x=520, y=500, size=300, color=3)), (.02, add("rt", "text", text="rich", x=520, y=750, size=80, align="center")), (.22, add("an", "text", text="and", x=960, y=525, size=100, align="center")), (.28, add("f", "icon", name="star", x=1400, y=490, size=280, color="yellow")), (.3, add("ft", "text", text="famous", x=1400, y=750, size=80, align="center")),
       (.05, pip("wave")), (.85, pip("think", say="?")), head=("The question", "What does “not” do to “and”?"))
V.line("Not rich and not famous? That's too much. Maybe they have the money, but nobody knows them. Then the sentence is already wrong.",
       r"One missing part is *already enough*.",
       (.05, set_("r", color=4)), (.15, set_("f", color=4)), (.3, pip("worried")), (.48, set_("r", color=3)), (.62, hl("ft", dur=2.5)), gap=.8)
V.line("So you only claim: not rich, or not famous. At least one part fails. The and has turned into an or.",
       r"Not rich *or* not famous.",
       (.18, set_("rt", text="*not* rich")), (.3, set_("ft", text="*not* famous")), (.25, set_("an", text="or", color="yellow")), (.8, hl("an")), (.9, pip("nod")), gap=.9)

# ---- the law + table
V.line("In symbols: not, p and q, is the same as not p, or not q. This is De Morgan's law.",
       r"*De Morgan*: $\neg(p\land q)\equiv\neg p\lor\neg q$",
       (0, clear()), (.1, add("l", "tex", tex=r"\neg(p\land q)", x=500, y=560, size=130, align="center")),
       (.38, add("m", "tex", tex=r"\equiv", x=945, y=560, size=130, align="center", color="cyan")), (.5, add("rr", "tex", tex=r"\neg p\lor\neg q", x=1390, y=560, size=130, align="center")), (.85, hl("l", dur=1.5)), (.85, hl("rr", dur=1.5)),
       head=("The law", "Same meaning, same table"))
V.line("Let's prove it with a table. p and q is true only in row one. Not flips that: false, true, true, true.",
       r"$\neg(p\land q)$: *F, T, T, T*",
       (0, clear()), (.02, add("t", "table", tf=True, rows=[["$p$", "$q$", r"$\neg(p\land q)$", r"$\neg p\lor\neg q$"], ["T", "T", "", ""], ["T", "F", "", ""], ["F", "T", "", ""], ["F", "F", "", ""]], x=350, y=285, colw=[180, 180, 400, 400], rowh=106, size=64, vline=[2, 3])),
       (.35, hl("t", row=1, dur=2)), (.7, c(1, 2, "F")), (.78, c(2, 2, "T")), (.86, c(3, 2, "T")), (.94, c(4, 2, "T")))
V.line("Now the other side. Row one: both are true, so no not holds. False. In every other row at least one is false, so its not is true.",
       r"$\neg p\lor\neg q$: *F, T, T, T*",
       (.12, hl("t", row=1, dur=2.5)), (.45, c(1, 3, "F")), (.52, hl("t", row=2, dur=1.2)), (.62, c(2, 3, "T")), (.76, c(3, 3, "T")), (.88, c(4, 3, "T")))
V.line("The columns match in every row. That's what equivalent means. We write three bars.",
       r"*Equivalent* ($\equiv$): the same value in *every* row.",
       (.05, hl("t", col=2, dur=4)), (.05, hl("t", col=3, dur=4)), (.8, pip("nod")), gap=.9)
V.line("And a formula that is true in every row is called a tautology. Like: it rains, or it doesn't rain.",
       r"*Tautology*: T in every row, like $p\lor\neg p$.",
       (0, clear()), (.02, add("t", "table", tf=True, rows=[["$p$", r"$\neg p$", r"$p\lor\neg p$"], ["T", "F", ""], ["F", "T", ""]], x=560, y=350, colw=[220, 220, 360], rowh=130, size=76, vline=[1, 2])), (.3, c(1, 2, "T")), (.42, c(2, 2, "T")), (.6, hl("t", col=2, dur=2.5)), gap=.9)
V.line("Or works the same way. No, tea or coffee, means: no tea, and no coffee. So not goes inside, and the sign flips.",
       r"$\neg(p\lor q)\equiv\neg p\land\neg q$: *the sign flips*",
       (0, clear()), (.08, add("i1", "icon", name="leaf", x=640, y=400, size=190, color=3)), (.16, add("or", "text", text="or", x=960, y=430, size=90, align="center")), (.24, add("i2", "icon", name="coffee", x=1280, y=400, size=190, color=2)),
       (.42, set_("i1", color=4)), (.48, set_("or", text="and", color="yellow")), (.56, set_("i2", color=4)),
       (.62, add("d", "tex", tex=r"\neg(p\lor q)\equiv\neg p\,\cssId{s}{\land}\,\neg q", x=960, y=720, size=120, align="center")), (.9, hl("d", part="s", dur=2.5)), gap=.9)

# ---- implication as or
V.line("One more tool: how to remove an arrow. If you do your homework, you can play. That holds when you skip the homework, or when you play.",
       r"$p\to q\equiv$ *$\neg p\lor q$*",
       (0, clear()), (.05, add("a", "tex", tex=r"p\to q", x=530, y=430, size=130, align="center")), (.12, add("ae", "tex", tex=r"\equiv", x=930, y=430, size=130, align="center", color="cyan")), (.6, add("b", "tex", tex=r"\cssId{n}{\neg p}\lor \cssId{q}{q}", x=1330, y=430, size=130, align="center")),
       (.3, add("h", "text", text=r"homework $\to$ play", x=530, y=660, size=68, align="center")), (.62, hl("b", part="n", dur=2)), (.66, add("g", "text", text="*no* homework", x=1160, y=660, size=68, align="center")), (.82, add("g2", "text", text="or play", x=1540, y=660, size=68, align="center", color="yellow")), (.85, hl("b", part="q", dur=2)),
       head=("One more tool", "Turn an arrow into an or"), gap=.9)

# ---- exam example
V.line("Now an exam question. Negate: p or q, implies r, and leave no arrow. First, put a not in front of everything.",
       r"Negate $(p\lor q)\to r$, *no arrow* left.",
       (0, clear()), (.1, add("q", "tex", tex=r"(p\lor q)\to r", x=960, y=560, size=150, align="center", color="yellow")),
       (.72, rm("q")), (.75, add("s", "steps", lines=[r"&\neg\big((p\lor q)\to r\big)", [r"\equiv\ &\neg\big(\neg(p\lor q)\lor r\big)", "arrow into or"], [r"\equiv\ &\neg\neg(p\lor q)\land\neg r", "De Morgan"], [r"\equiv\ &(p\lor q)\land\neg r", "double negation"]], x=200, y=360, size=96, lh=.62)), (.3, pip("write")),
       head=("Exam question", "Negate it, step by step"))
V.line("Step one: remove the arrow. Negate the left part, and write or.",
       r"*Arrow into or*: $x\to r\equiv\neg x\lor r$",
       (.05, hl("s", line=0, dur=2)), (.45, set_("s", n=2)))
V.line("Step two: De Morgan. The not goes inside. The left part gets a second not, or becomes and, and r becomes not r.",
       r"*De Morgan*: $\lor$ becomes $\land$",
       (.05, hl("s", line=1, dur=2)), (.45, set_("s", n=3)))
V.line("Step three: two nots cancel. So we get: p or q, and not r. The condition came true, but the promise didn't.",
       r"*Double negation*: $(p\lor q)\land\neg r$",
       (.15, set_("s", n=4)), (.45, hl("s", line=3, dur=4)), (.9, pip("cheer")), gap=1)

# ---- trap
V.line("The trap: to negate an if, people write another if. Wrong! A broken promise is an and: p is true, and q is not.",
       r"$\neg(p\to q)\equiv$ *$p\land\neg q$*, never another arrow.",
       (0, clear()), (.05, add("x", "tex", tex=r"\neg(p\to q)", x=960, y=370, size=130, align="center")), (.32, add("bad", "tex", tex=r"\neg p\to\neg q", x=510, y=640, size=120, align="center")), (.42, pip("worried")), (.46, cross("bad")), (.72, add("good", "tex", tex=r"p\land\neg q", x=1390, y=640, size=120, align="center", color=3)), (.85, hl("good")),
       head=("Watch out", "Not (if) is an “and”", 4), gap=.9)

# ---- takeaway
V.line("So: when not goes into a bracket, every part gets a not, and the sign flips.",
       r"*Not goes in, the sign flips.*",
       (0, clear()), (.25, add("r1", "tex", tex=r"\neg(p\land q)\equiv\neg p\lor\neg q", x=200, y=400, size=90)), (.7, add("r2", "tex", tex=r"\neg(p\lor q)\equiv\neg p\land\neg q", x=200, y=550, size=90)), head=("Remember", "Not goes in, the sign flips", 3))
V.line("And write the name of the law next to each step.",
       r"*Name the law* at each step.",
       (.2, add("r3", "text", text="write the law next to each step", x=200, y=700, size=72, color="yellow")), (.75, pip("cheer")))

V.notes(understand="Two formulas are equivalent (≡) when they have the same value in every row of the truth table. De Morgan says what “not” does to a bracket: every part is negated and the sign flips.",
        remember=["¬(p ∧ q) ≡ ¬p ∨ ¬q and ¬(p ∨ q) ≡ ¬p ∧ ¬q.",
                  "p → q ≡ ¬p ∨ q, so ¬(p → q) ≡ p ∧ ¬q.",
                  "A tautology is T in every row, like p ∨ ¬p. A ≡ B means that A ↔ B is a tautology."],
        trap="Negating “if p, then q” with another “if”. The negation is “p **and not** q”.",
        check=("Negate without “if”: “If it is cold, then Lan wears a hat and a coat.”",
               "¬(c → (h ∧ m)) ≡ c ∧ ¬(h ∧ m) ≡ c ∧ (¬h ∨ ¬m): **“It is cold, and Lan wears no hat or no coat.”**"))
V.save()
