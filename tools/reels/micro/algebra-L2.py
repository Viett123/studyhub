from dsl import *
V = Video("algebra-L2", topic="L2", title="Not, and, or", next="Next: if ... then", poster=11)
def c(r, k, v): return set_("t", cell=[r, k], val=v)

# ---- hook
V.line("Linh says: I'll bring cake or drinks. Then Linh turns up with both. Was the sentence true?",
       r"“I'll bring cake *or* drinks.” Linh brings *both*. True?",
       (.02, pip("wave")), (0, add("cake", "icon", name="cake", x=520, y=530, size=300, color=2)), (.3, add("or", "text", text="or", x=960, y=560, size=110, align="center")), (.38, add("cup", "icon", name="cup-soda", x=1400, y=530, size=300, color=0)),
       (.7, set_("or", text="and", color="yellow")), (.9, pip("think", say="?")),
       head=("The question", "Did Linh keep their word?"))
V.line("In daily talk, people argue about that. In logic, small words get one fixed meaning. Let's fix three of them: not, and, or.",
       r"Logic gives *not*, *and*, *or* one fixed meaning each.",
       (.2, clear()), (.65, add("w1", "text", text="not", x=430, y=500, size=120, align="center")), (.65, add("s1", "tex", tex=r"\neg", x=430, y=690, size=130, align="center", color="cyan")),
       (.78, add("w2", "text", text="and", x=960, y=500, size=120, align="center")), (.78, add("s2", "tex", tex=r"\land", x=960, y=690, size=130, align="center", color="cyan")),
       (.9, add("w3", "text", text="or", x=1490, y=500, size=120, align="center")), (.9, add("s3", "tex", tex=r"\lor", x=1490, y=690, size=130, align="center", color="cyan")), gap=.9)

# ---- not
V.line("Not is a flip. Let p be: the wifi is on. Then not p is: the wifi is not on.",
       r"*Not* flips: $p$ becomes $\neg p$.",
       (0, clear()), (.02, add("i1", "icon", name="wifi", x=480, y=430, size=220, color=3)), (.3, add("p1", "tex", tex=r"p", x=480, y=680, size=120, align="center")),
       (.62, add("i2", "icon", name="wifi-off", x=860, y=430, size=220, color=4)), (.65, add("p2", "tex", tex=r"\neg p", x=860, y=680, size=120, align="center")),
       (.1, pip("point")), head=("Not", "Flip the value"))
V.line("If p is true, not p is false. If p is false, not p is true. This little list is a truth table: one row for every case.",
       r"A *truth table*: one row for *every* case.",
       (.02, add("t", "table", tf=True, rows=[["$p$", r"$\neg p$"], ["T", ""], ["F", ""]], n=1, x=1160, y=370, colw=[200, 220], rowh=110, size=66, vline=1)),
       (.05, set_("t", n=2)), (.18, c(1, 1, "F")), (.3, set_("t", n=3)), (.45, c(2, 1, "T")), (.7, hl("t", row=1, dur=1.2)), (.85, hl("t", row=2, dur=1.2)), gap=.9)

# ---- and
V.line("Now and. To get online, two things must hold. p: the wifi is on. And q: you know the password.",
       r"Online means: *$p$ and $q$*, written $p\land q$.",
       (0, clear()), (.35, add("i1", "icon", name="wifi", x=390, y=430, size=200, color=0)), (.45, add("p1", "tex", tex=r"p", x=390, y=660, size=100, align="center")),
       (.72, add("i2", "icon", name="key-round", x=710, y=430, size=200, color=2)), (.85, add("p2", "tex", tex=r"q", x=710, y=660, size=100, align="center")),
       head=("And", "Both must be true"))
V.line("Two statements, each true or false. That makes four cases, so four rows.",
       r"$2\cdot 2=4$ cases, so *4 rows*.",
       (.05, add("t", "table", tf=True, rows=[["$p$", "$q$", r"$p\land q$"], ["T", "T", ""], ["T", "F", ""], ["F", "T", ""], ["F", "F", ""]], n=1, x=970, y=290, colw=[170, 170, 260], rowh=104, size=62, vline=2)),
       (.3, set_("t", n=2)), (.5, set_("t", n=3)), (.68, set_("t", n=4)), (.85, set_("t", n=5)))
V.line("Wifi on, and you know the password: you're online. True.",
       r"Both true: *T*",
       (.05, hl("t", row=1)), (.75, c(1, 2, "T")), (.85, pip("nod")))
V.line("Wifi, but no password? False. Password, but no wifi? False. Neither one? False.",
       r"One is missing: *F*",
       (.02, hl("t", row=2)), (.02, hl("i2", color=4)), (.25, c(2, 2, "F")), (.38, hl("t", row=3)), (.6, c(3, 2, "F")), (.72, hl("t", row=4)), (.9, c(4, 2, "F")), (.95, pip("worried")))
V.line("So and is picky. It has only one true row: the one where both are true.",
       r"*And*: only *one* true row.",
       (.4, set_("t", mark=[[1, 2]])), (.4, hl("t", row=1, dur=2.5)), gap=1)

# ---- or
V.line("Now back to Linh. p: Linh brings cake. q: Linh brings drinks. The sentence is p or q.",
       r"The sentence: *$p$ or $q$*, written $p\lor q$.",
       (0, clear()), (.28, add("i1", "icon", name="cake", x=390, y=430, size=200, color=2)), (.32, add("p1", "tex", tex=r"p", x=390, y=660, size=100, align="center")),
       (.55, add("i2", "icon", name="cup-soda", x=710, y=430, size=200, color=0)), (.6, add("p2", "tex", tex=r"q", x=710, y=660, size=100, align="center")),
       (.8, add("t", "table", tf=True, rows=[["$p$", "$q$", r"$p\lor q$"], ["T", "T", ""], ["T", "F", ""], ["F", "T", ""], ["F", "F", ""]], x=970, y=290, colw=[170, 170, 260], rowh=104, size=62, vline=2)),
       head=("Or", "At least one is true"))
V.line("Only cake? Fine, true. Only drinks? Also true. Empty hands? Now it's false.",
       r"One is enough. Empty hands: *F*",
       (.02, hl("t", row=2)), (.25, c(2, 2, "T")), (.38, hl("t", row=3)), (.6, c(3, 2, "T")), (.72, hl("t", row=4)), (.92, c(4, 2, "F")))
V.line("And both? In logic, or means at least one. Both is at least one. So it's true. Linh kept the promise.",
       r"*Or* = *at least one*. Both true gives T.",
       (.02, hl("t", row=1, dur=3)), (.05, pip("think")), (.65, c(1, 2, "T")), (.7, set_("t", mark=[[1, 2]])), (.85, pip("cheer")), gap=1)

# ---- worked example
V.line("Try an exam step. It is not raining, or I have an umbrella. With p for raining and q for umbrella, that's not p, or q.",
       r"“Not raining, or I have an umbrella”: *$\neg p\lor q$*",
       (0, clear()), (.25, add("i1", "icon", name="cloud-rain", x=380, y=430, size=200, color=0)), (.42, add("i2", "icon", name="umbrella", x=720, y=430, size=200, color=2)),
       (.55, add("p1", "tex", tex=r"p", x=380, y=660, size=100, align="center")), (.65, add("p2", "tex", tex=r"q", x=720, y=660, size=100, align="center")),
       (.85, add("s", "steps", lines=[r"&\neg p\lor q", r"&\neg \color{green}{T}\lor \color{red}{F}", r"&\color{red}{F}\lor \color{red}{F}", r"&\color{red}{F}"], x=1080, y=390, size=100)), head=("Example", "Put in the values"))
V.line("Say it is raining, and you have no umbrella. So p is true, and q is false.",
       r"$p=T$, $q=F$",
       (.1, hl("p1", dur=1.5)), (.35, hl("p2", dur=1.5)), (.55, set_("p1", tex=r"p=\color{green}{T}")), (.8, set_("p2", tex=r"q=\color{red}{F}")), (.88, set_("s", n=2)))
V.line("Do the not first. Not true is false. Then false or false: nobody is true, so the whole thing is false.",
       r"$\neg T=F$, then $F\lor F=$ *F*",
       (.05, pip("write")), (.3, set_("s", n=3)), (.88, set_("s", n=4)), (.95, pip("nod")), gap=.9)

# ---- trap
V.line("One trap. Negation means: the sentence with a not. Take: it's ten p.m. now. The negation isn't: it's ten a.m. It could be noon! The negation is: it's not ten p.m.",
       r"Negation is not “the opposite”. It covers *every other case*.",
       (0, clear()), (.28, add("a", "text", text="It's 10 pm now.", x=960, y=340, size=76, align="center")), (.52, add("b", "text", text="It's 10 am now.", x=530, y=580, size=76, align="center")), (.54, pip("worried")), (.68, cross("b")),
       (.86, add("d", "text", text="It's *not* 10 pm now.", x=1330, y=580, size=76, align="center")), (.94, hl("d")),
       head=("Watch out", "Not is not “the opposite”", 4), gap=.9)

# ---- takeaway
V.line("In the exam, look for the rare row. And has a single true: both true. Or has a single false: both false.",
       r"*And*: a single T. *Or*: a single F.",
       (0, clear()), (.02, add("t", "table", tf=True, rows=[["$p$", "$q$", r"$p\land q$", r"$p\lor q$"], ["T", "T", "", ""], ["T", "F", "", ""], ["F", "T", "", ""], ["F", "F", "", ""]], x=500, y=290, colw=[180, 180, 280, 280], rowh=104, size=62, vline=[2, 3])),
       (.38, c(1, 2, "T")), (.4, set_("t", mark=[[1, 2]])), (.68, c(4, 3, "F")), (.7, set_("t", mark=[[4, 3]])),
       head=("Remember", "Find the rare row", 3))
V.line("Write that one first. Then fill all the others with the opposite letter.",
       r"Write the *rare row first*, then fill the rest.",
       (.1, hl("t", row=1, col=2, dur=1.5)), (.2, hl("t", row=4, col=3, dur=1.5)), (.5, c(2, 2, "F")), (.56, c(3, 2, "F")), (.62, c(4, 2, "F")), (.72, c(1, 3, "T")), (.78, c(2, 3, "T")), (.84, c(3, 3, "T")), (.95, pip("cheer")))

V.notes(understand="Not flips a value. “p and q” needs both parts true. “p or q” needs at least one part true, so both true is fine.",
        remember=["p ∧ q is T in exactly one row: p = T, q = T.",
                  "p ∨ q is F in exactly one row: p = F, q = F. The logical “or” includes both.",
                  "¬p means “it is not the case that p”. In English, “but” is an “and”."],
        trap="Reading “or” as “one but not both”, or writing the opposite instead of the negation: the negation of “it's 10 pm” is “it's not 10 pm”.",
        check=("p = “It is raining”, q = “Linh takes the bus”. Write “It is raining but Linh does not take the bus” in symbols. What is its value for p = T, q = F?",
               "“But” means “and”: **p ∧ ¬q**. With q = F, ¬q = T, so T ∧ T = **T**."))
V.save()
