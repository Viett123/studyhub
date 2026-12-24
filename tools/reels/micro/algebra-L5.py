from dsl import *
V = Video("algebra-L5", topic="L5", title="Boolean functions", next="Next: equivalence and De Morgan", poster=10)
def c(r, k, v, t="t"): return set_(t, cell=[r, k], val=v)
ar = lambda a, b, y=530: dict(**{"from": [a, y], "to": [b, y]}, color="cyan", width=9)

# ---- hook
V.line("One switch. A box with hidden wires. One lamp. In how many different ways can that box behave?",
       r"One switch, one lamp. How many *different boxes*?",
       (.02, add("sw", "icon", name="toggle-right", x=390, y=530, size=280, color=3)), (.12, add("a1", "arrow", **ar(560, 740))), (.16, add("b", "box", x=760, y=400, w=400, h=260, value="?", size=140, color="cyan")),
       (.4, add("a2", "arrow", **ar(1180, 1340))), (.42, add("l", "icon", name="lightbulb", x=1500, y=530, size=270, color="yellow")), (.04, pip("wave")), (.85, pip("think", say="?")),
       head=("The question", "What can one box do?"))
V.line("The switch is on or off. Call that p, true or false. The lamp is on or off too. True or false goes in, true or false comes out.",
       r"T or F goes *in*, T or F comes *out*.",
       (.02, hl("sw")), (.12, set_("sw", name="toggle-left", color=4)), (.3, add("p", "text", text="$p$ = T or F", x=390, y=770, size=68, align="center")), (.42, set_("l", name="lightbulb-off", color=4)), (.55, add("o", "text", text="T or F", x=1500, y=770, size=68, align="center")),
       (.66, pulse("a1")), (.82, pulse("a2")))
V.line("A box like that is called a Boolean function. You already know some: not, for example, or the arrow.",
       r"*Boolean function* $f$: truth values in, one truth value out.",
       (.3, set_("b", value="$f$")), (.65, set_("b", value=r"$\neg p$")), (.72, set_("sw", name="toggle-right", color=3)), (.9, pip("nod")), gap=.9)

# ---- one letter
V.line("To know the box, test it. Switch on: what does the lamp do? Switch off: what does it do? Two rows tell you everything.",
       r"The *table* is the whole function.",
       (0, clear()), (.02, add("t", "table", tf=True, rows=[["$p$", "$f_1$", "$f_2$", "$f_3$", "$f_4$"], ["T"] + [""] * 4, ["F"] + [""] * 4], n=1, x=290, y=300, colw=[220, 280, 280, 280, 280], rowh=130, size=74, vline=1)),
       (.22, set_("t", n=2)), (.52, set_("t", n=3)), (.85, hl("t", dur=1.5)), head=("One switch", "Count the possible tables"))
V.line("Lamp on both times: it's always on. On, then off: the lamp copies the switch. That's p itself.",
       r"$T,T$: always on. $T,F$: this is *$p$*.",
       (.05, c(1, 1, "T")), (.15, c(2, 1, "T")), (.3, add("n1", "text", text="always T", x=650, y=780, size=52, align="center", color="yellow")), (.45, c(1, 2, "T")), (.55, c(2, 2, "F")), (.9, add("n2", "text", text="$p$", x=930, y=780, size=72, align="center", color="yellow")))
V.line("Off, then on: the lamp does the opposite. That's not p. And off both times: never on.",
       r"$F,T$: this is *$\neg p$*. $F,F$: never on.",
       (.02, c(1, 3, "F")), (.14, c(2, 3, "T")), (.5, add("n3", "text", text=r"$\neg p$", x=1210, y=780, size=72, align="center", color="yellow")), (.7, c(1, 4, "F")), (.76, c(2, 4, "F")), (.88, add("n4", "text", text="always F", x=1490, y=780, size=52, align="center", color="yellow")))
V.line("There's no fifth way. Two choices in row one, times two choices in row two. That makes four functions.",
       r"2 choices per row: $2\cdot 2=$ *4 functions*.",
       (.28, hl("t", row=1, dur=1.8)), (.58, hl("t", row=2, dur=1.8)), (.85, pip("nod")), gap=1)

# ---- two letters
V.line("Now take two switches, p and q. That gives four cases. So the table has four rows.",
       r"$p$ and $q$: $2^2=4$ rows.",
       (0, clear()), (.05, add("t", "table", tf=True, rows=[["$p$", "$q$", "$f$"], ["T", "T", ""], ["T", "F", ""], ["F", "T", ""], ["F", "F", ""]], n=1, x=200, y=280, colw=[190, 190, 240], rowh=108, size=66, vline=2)),
       (.35, set_("t", n=2)), (.45, set_("t", n=3)), (.55, set_("t", n=4)), (.65, set_("t", n=5)), head=("Two switches", "Every row is a free choice"))
V.line("In every row the lamp can be on or off. Two choices, times two, times two, times two. Sixteen functions.",
       r"$2\cdot 2\cdot 2\cdot 2=2^4=$ *16 functions*",
       *[(f, add(f"k{i}", "text", text="T or F: *2*", x=890, y=465 + 108 * i, size=62)) for i, f in enumerate([.3, .48, .6, .72])], *[(f, c(i + 1, 2, "?")) for i, f in enumerate([.3, .48, .6, .72])],
       (.85, add("s", "tex", tex=r"2^4=16", x=1530, y=600, size=100, align="center", color=3)), (.9, pip("wow")), gap=.9)
V.line("Here's the pattern. n letters give two to the n rows. Every row doubles the count. So we get two to the power of the number of rows.",
       r"$2^n$ rows, 2 choices each: *$2^{(2^n)}$ functions*",
       (0, clear()), (.18, add("a", "text", text="$n$ letters", x=230, y=430, size=84)), (.28, add("x1", "arrow", **ar(660, 800, 405))), (.32, add("bb", "text", text="$2^n$ rows", x=850, y=430, size=84)), (.6, hl("bb")),
       (.72, add("cc", "tex", tex=r"2^{(\cssId{k}{2^n})}\text{ functions}", x=960, y=690, size=150, align="center", color="cyan")), (.9, hl("cc", part="k", dur=2)), head=("The formula", "Two to the number of rows"))
V.line("Try three letters. Eight rows. Two to the eighth: two hundred fifty-six functions.",
       r"$n=3$: $2^3=8$ rows, $2^8=$ *256 functions*",
       (.1, set_("a", text="$3$ letters")), (.3, set_("bb", text="$2^3=8$ rows")), (.7, set_("cc", tex=r"2^{\cssId{k}{8}}=256\text{ functions}")), (.9, pip("nod")), gap=1)

# ---- read a table
V.line("Now read one from its table. The lamp is off in just one row: p true, q false. Which function is that?",
       r"One single F, at $p=T$, $q=F$. Which function?",
       (0, clear()), (.03, add("t", "table", tf=True, rows=[["$p$", "$q$", "$f$"], ["T", "T", "T"], ["T", "F", "F"], ["F", "T", "T"], ["F", "F", "T"]], x=200, y=280, colw=[190, 190, 240], rowh=108, size=66, vline=2)), (.35, hl("t", row=2, dur=4)), (.85, pip("think", say="?")),
       head=("Example", "Name the function"))
V.line("The broken promise! It's p implies q. False only for true, then false.",
       r"F only for $T\to F$: it is *$p\to q$*.",
       (.3, add("f1", "tex", tex=r"p\to q", x=1270, y=440, size=120, align="center", color=3)), (.6, hl("t", row=2, dur=2)), (.85, pip("nod")))
V.line("Now test not p, or q. In that row, not p is false, and q is false. So it fails there too, and nowhere else. Two formulas, one function.",
       r"*$\neg p\lor q$* has the same table: two formulas, *one* function.",
       (.08, add("f2", "tex", tex=r"\neg p\lor q", x=1270, y=680, size=120, align="center", color=3)), (.3, hl("t", row=2, dur=2.5)), (.45, set_("f2", tex=r"\neg T\lor F")), (.62, set_("f2", tex=r"F\lor F=F")), (.8, set_("f2", tex=r"\neg p\lor q")), (.88, hl("t", col=2, dur=2)), (.9, hl("f1")), (.9, hl("f2")), gap=.9)

# ---- trap
V.line("The trap in true or false questions: mixing up rows and functions. For three letters, eight is the number of rows. Not of functions.",
       r"8 is the number of *rows*, not of functions.",
       (0, clear()), (.35, add("q", "text", text="How many functions of 3 letters?", x=960, y=370, size=76, align="center")), (.5, add("bad", "tex", tex=r"2^3=8", x=530, y=630, size=130, align="center")), (.6, pip("worried")), (.72, cross("bad")), (.88, add("good", "tex", tex=r"2^{8}=256", x=1350, y=630, size=130, align="center", color=3)),
       head=("Watch out", "Rows are not functions", 4), gap=.9)

# ---- takeaway
V.line("So do it in two steps. First count the rows. Then take two to that number.",
       r"*Count the rows*, then take *2 to that number*.",
       (0, clear()), (.3, add("r1", "text", text="1.  rows: $2^n$", x=200, y=440, size=84)), (.7, add("r2", "text", text="2.  functions: 2 to the number of rows, $2^{(2^n)}$", x=200, y=630, size=72)), (.9, pip("cheer")), head=("Remember", "First rows, then functions", 3))

V.notes(understand="A Boolean function is a box: truth values go in, one truth value comes out. Its truth table is the whole function, because every row is one free choice between T and F.",
        remember=["n variables: 2ⁿ rows, and 2^(2ⁿ) different Boolean functions. n = 1: 4, n = 2: 16, n = 3: 256.",
                  "Same table = same function, even if the formulas look different.",
                  "There are infinitely many formulas, but only finitely many functions of n variables."],
        trap="Answering 2ⁿ when the question asks for functions. 2ⁿ is only the number of rows.",
        check=("How many Boolean functions of p and q are T in exactly one row? Name the one that is T only for p = T, q = F.",
               "Choose the one T row out of 4: **4 functions**. The one for p = T, q = F is **p ∧ ¬q**."))
V.save()
