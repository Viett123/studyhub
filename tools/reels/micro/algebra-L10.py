from dsl import *
V = Video("algebra-L10", topic="L10", title="For all, there exists", next="Next: order and negation", poster=8)
TB = dict(x=200, y=300, size=60, rowh=120, colw=[380, 190, 190, 190, 190, 190], tf=True, vline=1)

# ---- hook
V.line("x plus two equals five. True or false? You can't say. It depends on x.",
       r"$x+2=5$: true or false? It *depends on $x$*.",
       (0, add("e", "tex", tex=r"x+2=5", x=960, y=520, size=170, align="center")), (.1, pip("wave")), (.4, pip("think", say="T/F?")), (.8, hl("e", dur=2)),
       head=("The question", "True or false?"))
V.line("So it isn't a statement yet. We have to say which x we mean: every x, or just some x.",
       r"Say which $x$: *every $x$*, or *some $x$*.",
       (.6, add("a", "text", text=r"every $x$ ?", x=560, y=740, size=76, align="center", color=0)), (.8, add("b", "text", text=r"some $x$ ?", x=1300, y=740, size=76, align="center", color=2)), gap=.9)

# ---- picture
V.line("Take a small world: x can be one, two, three, four or five. That's called the domain.",
       r"The *domain*: which values $x$ may take.",
       (0, clear()), (.15, add("t", "table", rows=[[r"$x$", "1", "2", "3", "4", "5"], [r"$x+2=5$", "", "", "", "", ""]], n=1, **TB)), (.8, hl("t", row=0, dur=2)),
       head=("The idea", "Check every value"))
V.line("Now check each one. One plus two is three, not five: false. Two: false. Three: true. Four and five: false.",
       r"Check each $x$: only *$x=3$* works.",
       (.02, set_("t", n=2)), (.35, set_("t", cell=[1, 1], val="F")), (.5, set_("t", cell=[1, 2], val="F")), (.65, set_("t", cell=[1, 3], val="T")), (.82, set_("t", cell=[1, 4], val="F")), (.9, set_("t", cell=[1, 5], val="F")), (.66, pip("point", look=[1000, 470])))
V.line("For all x means: every answer must be true. It's one long and. One false kills it.",
       r"*$\forall x$* (for all): a long *and*. One F kills it.",
       (.02, add("f", "tex", tex=r"\forall x:\;\F\land\F\land\T\land\F\land\F=\cssId{r}{\color{red}{\F}}", x=200, y=660, size=80, hide=["r"])), (.75, hl("t", cell=[1, 1], color=4, dur=2)), (.88, set_("f", show="r")))
V.line("There exists x means: at least one answer is true. It's one long or. One true is enough.",
       r"*$\exists x$* (there exists): a long *or*. One T is enough.",
       (.02, add("g", "tex", tex=r"\exists x:\;\F\lor\F\lor\T\lor\F\lor\F=\cssId{r}{\color{green}{\T}}", x=200, y=800, size=80, hide=["r"])), (.75, hl("t", cell=[1, 3], color=3, dur=2)), (.88, set_("g", show="r")), (.92, pip("nod")), gap=.9)

# ---- how to answer
V.line("That tells you what to write. To disprove a for all, one counterexample is the whole answer.",
       r"Disprove $\forall$: *one counterexample*.",
       (0, clear()), (.2, add("h", "table", rows=[["", "to show it's T", "to show it's F"], [r"$\forall x$", "", ""], [r"$\exists x$", "", ""]], x=200, y=290, size=56, rowh=140, colw=[220, 620, 640], vline=1)), (.55, set_("h", cell=[1, 2], val="one counterexample")), (.6, hl("h", cell=[1, 2], dur=2.5)),
       head=("How to answer", "One value, or an argument?"))
V.line("To prove a there exists, one example is enough. It's called a witness.",
       r"Prove $\exists$: *one witness*.",
       (.4, set_("h", cell=[2, 1], val="one witness")), (.45, hl("h", cell=[2, 1], dur=2.5)), (.8, pip("nod")))
V.line("The other two need a reason that covers every x, not just some examples.",
       r"The other two: *a reason for every $x$*.",
       (.3, set_("h", cell=[1, 1], val=r"reason for every $x$")), (.45, set_("h", cell=[2, 2], val=r"reason for every $x$")), (.8, pip("point", look=[900, 500])), gap=.9)

# ---- example
V.line("Exam style, with x a real number. For all x, x squared is at least zero.",
       r"$x$ real: *$\forall x,\ x^2\geq 0$*",
       (0, clear()), (.5, add("p1", "tex", tex=r"\forall x:\; x^2\ge 0", x=200, y=370, size=84)),
       head=("Exam style", r"True or false, and why? ($x\in\R$)"))
V.line("True. A square is never negative: minus times minus is plus. That reason covers every x.",
       r"*T*: a square is never negative.",
       (0, add("a1", "text", text="T:  a square is never negative", x=880, y=370, size=60, color=3)), (.5, pip("nod")), (.75, hl("a1", color=3, dur=2)))
V.line("There exists x with x squared equal to minus one. False, for the same reason. No real x can do it.",
       r"*$\exists x,\ x^2=-1$*: *F*, same reason.",
       (.1, add("p2", "tex", tex=r"\exists x:\; x^2=-1", x=200, y=530, size=84)), (.55, add("a2", "text", text="F:  a square is never negative", x=880, y=530, size=60, color=4)))
V.line("For all x, x squared is bigger than x. Try some. Two: four is bigger. Three: nine is bigger. Looks true.",
       r"*$\forall x,\ x^2>x$*. $4>2$, $9>3$. Looks true...",
       (.1, add("p3", "tex", tex=r"\forall x:\; x^2>x", x=200, y=690, size=84)), (.5, add("t1", "tex", tex=r"4>2", x=880, y=690, size=76)), (.72, add("t2", "tex", tex=r"9>3", x=1180, y=690, size=76)), (.85, pip("think")))
V.line("But try one half. One half squared is one quarter, and that's smaller. A counterexample, so it's false.",
       r"$x=\tfrac12$: $\tfrac14>\tfrac12$ is false. *Counterexample.*",
       (0, rm("t1", "t2")), (.1, add("a3", "text", text=r"F:  $x=\frac12$ gives $\frac14>\frac12$, false", x=880, y=690, size=60, color=4)), (.6, hl("a3", color=4, dur=2.5)), (.7, pip("wow")), gap=1.0)

# ---- domain + trap
V.line("And here the domain decides. If x may only be two, three, four and so on, the same sentence is true.",
       r"The *domain* decides: for $x\in\{2,3,4,\dots\}$ it is true.",
       (0, clear()), (.02, add("s", "tex", tex=r"\forall x:\; x^2>x", x=960, y=350, size=110, align="center")), (.12, add("d1", "text", text=r"$x\in\R$:   *F*", x=560, y=560, size=80, align="center")), (.45, add("d2", "text", text=r"$x\in\{2,3,4,\dots\}$:   *T*", x=1300, y=560, size=80, align="center")), (.8, pip("nod")),
       head=("Watch out", "Domain and examples", 4))
V.line("So the trap: a few good examples never prove a for all. Try zero, one half and minus one first.",
       r"Examples *never prove* $\forall$. Test $0$, $\tfrac12$, $-1$ first.",
       (.1, pip("worried")), (.2, add("b", "text", text=r"works for 2 and 3  $\Rightarrow$  true for all", x=960, y=730, size=68, align="center", color=4)), (.45, cross("b")), gap=.9)
V.line("For all: hunt for one counterexample. There exists: hunt for one witness.",
       r"$\forall$: hunt a *counterexample*. $\exists$: hunt a *witness*.",
       (0, clear()), (.05, add("r1", "text", text=r"$\forall$   every, all, each:   look for one *counterexample*", x=200, y=440, size=64)), (.5, add("r2", "text", text=r"$\exists$   some, there is:   look for one *witness*", x=200, y=600, size=64)),
       head=("Remember", "Read it, then hunt", 3))
V.line("If your hunt fails, write a reason that works for every x.",
       r"Hunt fails? Write *a reason for every $x$*.",
       (.3, add("r3", "text", text=r"not found?   write a reason for every $x$", x=200, y=760, size=64)), (.7, pip("cheer")))

V.notes(understand="∀x f(x) says that f(x) is true for every x in the domain (a long “and”). ∃x f(x) says it is true for at least one x (a long “or”).",
        remember=["Disprove ∀: one counterexample. Prove ∃: one witness.",
                  "Prove ∀, or disprove ∃: a reason that covers every x in the domain.",
                  "“Every, all, each” is ∀. “Some, there is, at least one” is ∃. Always check the domain."],
        trap="Trying a few values and concluding ∀. Test 0, ½ and a negative number before you believe it.",
        check=("x is a real number. True or false, with reason: (a) ∀x, x² ≥ x   (b) ∃x, x² = x.", "(a) False: x = ½ gives ¼ ≥ ½, which is false. (b) True: x = 1 is a witness, since 1² = 1 (x = 0 works too)."))
V.save()
