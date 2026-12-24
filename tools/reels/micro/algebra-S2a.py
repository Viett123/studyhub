from dsl import *
V = Video("algebra-S2a", topic="S2", title="Gaussian elimination", part="Part 1 of 2", next="Next: free variables and parameters", poster=11)

# ---- hook: why should I care
V.line("Three equations, three unknowns, and everything is tangled. X, Y and Z sit in every line.",
       r"Everything is *tangled*: $x$, $y$ and $z$ sit in every line.",
       (0, add("sys", "steps", lines=[r"x+y+2z&=0", r"2x+4y-3z&=1", r"3x+6y-5z&=0"], n=3, x=150, y=420, size=84)),
       (.2, pip("wave")), (.75, pip("worried", dur=2)),
       head=("The question", "How do you untangle a system?"))
V.line("Now look at this one. The last line just tells you: Z is three.",
       r"Here the last line just tells you: *$z=3$*.",
       (.05, add("easy", "steps", lines=[r"x+y+2z&=0", r"2y-7z&=1", r"z&=3"], n=3, x=1080, y=420, size=84)),
       (.6, hl("easy", line=2, dur=2.5)), (.6, pip("point", look=[1200, 600])))
V.line("Gaussian elimination turns the first system into the second. The answer stays the same.",
       r"*Gaussian elimination*: left system into right system, *same answer*.",
       (.1, add("ar", "arrow", **{"from": [830, 545], "to": [1020, 545]}, color="cyan", width=8)), (.5, pulse("ar")), gap=.9)

# ---- intuition: why is it allowed
V.line("Why is that allowed? An equation is a balance. Both sides weigh the same.",
       r"An equation is a *balance*: both sides weigh the same.",
       (0, clear()), (.15, add("sc", "icon", name="scale", x=360, y=540, size=330, color="cyan")),
       head=("The idea", "Keep the balance"))
V.line("So three moves are safe. Swap two rows. Multiply a row by a number that isn't zero. Or add a multiple of one row to another.",
       r"Three safe moves: *swap*, *scale* (not by 0), *add a multiple*.",
       (.16, add("m1", "text", text=r"1.  swap two rows", x=680, y=430, size=64)),
       (.4, add("m2", "text", text=r"2.  multiply a row by $c\neq 0$", x=680, y=560, size=64)),
       (.75, add("m3", "text", text=r"3.  add a multiple of *another row*", x=680, y=690, size=64)), (.8, pip("nod")), gap=.8)

# ---- explanation + worked example
V.line("We only write the numbers. This is the augmented matrix, and the bar is the equals sign.",
       r"Only the numbers: the *augmented matrix*. The bar means $=$.",
       (0, clear()), (.1, add("M", "matrix", rows=[[1, 1, 2, 0], [2, 4, -3, 1], [3, 6, -5, 0]], aug=3, x=170, y=330, size=100)),
       (.75, hl("M", col=3)), head=("Step 1", "Zeros below the first pivot"))
V.line("The top left number is our pivot. We use it to make zeros below.",
       r"Top left: our *pivot*. Use it to make zeros below.",
       (.15, set_("M", mark=[[0, 0]])), (.7, hl("M", cells=[[1, 0], [2, 0]], color=4)))
V.line("Row two starts with two, so take away two times row one.",
       r"$R_2-2R_1$",
       (.35, set_("M", op=[1, r"$R_2-2R_1$"])), (.8, set_("M", row=1, vals=[0, 2, -7, 1])), (.2, pip("write")))
V.line("Row three starts with three, so take away three times row one.",
       r"$R_3-3R_1$",
       (.35, set_("M", op=[2, r"$R_3-3R_1$"])), (.8, set_("M", row=2, vals=[0, 3, -11, 0])), (.95, pip("nod", say="0 0")), gap=.8)
V.line("Column one is done. Cover row one and repeat. The new pivot is this two.",
       r"Column 1 is done. Cover row 1 and *repeat*.",
       (0, set_("M", op=[])), (.3, set_("M", dim={"row": 0})), (.8, set_("M", mark=[[1, 1]])),
       head=("Step 2", "Repeat on the smaller part"))
V.line("To remove the three without fractions, take two times row three, minus three times row two.",
       r"No fractions: *$2R_3-3R_2$*",
       (.35, set_("M", op=[2, r"$2R_3-3R_2$"])), (.9, set_("M", row=2, vals=[0, 0, -1, -3])), (.2, pip("write")), gap=.7)
V.line("See the staircase? That is row echelon form.",
       r"The staircase: *row echelon form*.",
       (0, set_("M", dim=None)), (0, set_("M", op=[])), (.2, set_("M", mark=[[2, 2]])), (.4, pip("cheer")), gap=.9)
V.line("Now read from the bottom up. Minus Z equals minus three, so Z is three.",
       r"Bottom up: $-z=-3$, so *$z=3$*.",
       (.1, hl("M", row=2, dur=3)), (.55, add("s", "steps", lines=[r"z&=3", r"2y-7\cdot 3&=1\;\Rightarrow\;y=11", r"x+11+2\cdot 3&=0\;\Rightarrow\;x=-17"], n=1, x=950, y=420, size=64)),
       head=("Step 3", "Solve from the bottom up"))
V.line("One row up. Two Y minus twenty-one is one, so Y is eleven.",
       r"$2y-21=1$, so *$y=11$*.", (.05, hl("M", row=1, dur=3)), (.3, set_("s", n=2)))
V.line("And the top row gives X equals minus seventeen.",
       r"Top row: *$x=-17$*.", (.05, hl("M", row=0, dur=3)), (.3, set_("s", n=3)), (.9, pip("nod", say="OK")), gap=.9)

# ---- trap + takeaway
V.line("The classic mistake: changing only the left side. A row operation hits the whole row, behind the bar too.",
       r"The trap: a row operation hits the *whole row*, behind the bar too.",
       (0, clear()), (.1, add("bad", "matrix", rows=[[1, 1, 2, 0], [0, 2, -7, 1], [0, 0, -1, 0]], aug=3, x=160, y=360, size=84)),
       (.25, hl("bad", cell=[2, 3], color=4, dur=3)), (.35, pip("worried")), (.45, cross("bad")),
       (.6, add("good", "matrix", rows=[[1, 1, 2, 0], [0, 2, -7, 1], [0, 0, -1, -3]], aug=3, x=960, y=360, size=84)), (.85, hl("good", cell=[2, 3], dur=3)),
       head=("Watch out", "Don't forget the right side", 4), gap=.9)
V.line("So: make zeros below each pivot, left to right. Then solve from the bottom up.",
       r"*Zeros below each pivot*, then solve from the *bottom up*.",
       (0, clear()), (.1, add("r1", "text", text="1.  zeros below each pivot, left to right", x=200, y=400, size=68)),
       (.65, add("r2", "text", text="2.  solve from the bottom row up", x=200, y=530, size=68)), head=("Remember", "Two passes", 3))
V.line("And write every operation next to its row. Those steps earn marks.",
       r"Write *every row operation*: those steps earn marks.",
       (.15, add("r3", "text", text=r"3.  write each operation, like $R_2-2R_1$", x=200, y=660, size=68)), (.7, pip("cheer")))

V.notes(understand="Row operations rewrite a system into an easier one with the same solutions. The goal is a staircase of pivots with zeros below, so the last row can be read straight away.",
        remember=["Three allowed moves: swap two rows, multiply a row by c ≠ 0, add a multiple of one row to another.",
                  "Forward: zeros below each pivot, from left to right. Backward: solve from the bottom row up.",
                  "Write every operation next to its row (R₂ − 2R₁): the steps earn marks."],
        trap="Applying the operation only to the left side. The number behind the bar changes too.",
        check=("Reduce [1 4 | 3; 2 9 | 5] to row-echelon form and solve.", "R₂ − 2R₁ gives [1 4 | 3; 0 1 | −1]. So y = −1 and x = 3 − 4·(−1) = 7."))
V.save()
