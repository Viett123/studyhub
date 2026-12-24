from dsl import *
V = Video("algebra-R6", topic="R6", title="Sets as bit strings", next="Next: the power set", poster=8)

X0, C, P = 440, 122, 136                   # tiles: left edge, cell, pitch
U = ["1", "3", "5", "7", "9"]
XB, YB = list("10101"), list("11001")
def bits(id, cells, y, **k): return add(id, "tiles", cells=cells, x=X0, y=y, cell=C, gap=P - C, bits=True, **k)
def lab(id, t, y): return add(id, "text", text=t, x=X0 - 32, y=y + 82, size=66, align="right")
def setx(id, t, y, **k): return add(id, "tex", tex=t, x=1180, y=y + 86, size=80, **k)
YX, YY, YR = 330, 480, 680

# ---- hook
V.line("Your computer only knows zeros and ones. So how does it remember a set, like one, five, nine?",
       r"Only zeros and ones. How do you store *$\{1,5,9\}$*?",
       (0, add("c", "icon", name="cpu", x=480, y=540, size=320, color=0)), (.02, pip("wave")), (.7, add("s", "tex", tex=r"\{1,5,9\}\;?", x=880, y=580, size=140)), (.85, pip("think")),
       head=("The question", "Can zeros and ones hold a set?"))

# ---- intuition: switches
V.line("Give every element a light switch. On means it's in the set. Off means it's out.",
       r"One *switch* per element: on = in, off = out.",
       (0, clear()), (.25, add("on", "icon", name="lightbulb", x=620, y=470, size=260, color="yellow")), (.45, add("ont", "text", text="on = in = *1*", x=620, y=730, size=68, align="center")),
       (.65, add("off", "icon", name="lightbulb-off", x=1280, y=470, size=260, color="dim")), (.8, add("offt", "text", text="off = out = *0*", x=1280, y=730, size=68, align="center")),
       head=("The idea", "One switch per element"))
V.line("First we fix the universe, in a fixed order: one, three, five, seven, nine. Five elements, so five switches.",
       r"Fix the *order* of $U=\{1,3,5,7,9\}$: five elements, five switches.",
       (0, clear()), *[(.42 + .07 * i, add(f"u{i}", "text", text=v, x=X0 + C / 2 + i * P, y=300, size=64, align="center", color="yellow")) for i, v in enumerate(U)],
       (.42, add("ul", "text", text="$U$", x=X0 - 24, y=300, size=60, align="right", color="yellow")), (.85, bits("x", ["", "", "", "", ""], YX)), (.85, lab("lx", "$X$", YX)),
       head=("From set to string", "Ask: in or out?"))
V.line("Now X is one, five, nine. Is one in X? Yes, so write a one. Is three in X? No, so write a zero.",
       r"$1\in X$: write 1. $3\notin X$: write 0.",
       (.05, setx("xs", r"\{1,5,9\}", YX)), (.3, hl("u0", dur=1.4)), (.5, set_("x", i=0, val="1")), (.65, hl("u1", dur=1.4)), (.92, set_("x", i=1, val="0")))
V.line("Five is in. Seven is out. Nine is in. So the whole set is one string: one, zero, one, zero, one.",
       r"$X=\{1,5,9\}$ becomes *10101*.",
       (.08, set_("x", i=2, val="1")), (.22, set_("x", i=3, val="0")), (.34, set_("x", i=4, val="1")), (.6, hl("x", dur=2.5)), (.7, pip("nod")), gap=.8)
V.line("It works backwards too. Y is one, one, zero, zero, one. Look at which switches are on: one, three and nine.",
       r"Backwards: *11001* means $\{1,3,9\}$.",
       (.22, bits("y", YB, YY)), (.22, lab("ly", "$Y$", YY)), (.75, hl("y", cells=[0, 1, 4], dur=2.5)), (.78, setx("ys", r"\{1,3,9\}", YY)), gap=.9)

# ---- operations
V.line("Now the nice part. For the union, ask in every column: on in X, or on in Y? That's just or.",
       r"*Union = OR*: is at least one bit a 1?",
       (.15, add("ln", "line", pts=[[X0 - 130, 641], [1560, 641]], width=3, color="dim")), (.3, bits("r", ["", "", "", "", ""], YR)), (.25, lab("lr", r"$X\cup Y$", YR)), (.4, hl("x", cells=[0], dur=1.5)), (.4, hl("y", cells=[0], dur=1.5)), (.5, set_("r", i=0, val="1")), (.6, set_("r", i=1, val="1")), (.68, set_("r", i=2, val="1")), (.76, set_("r", i=3, val="0")), (.84, set_("r", i=4, val="1")), (.35, pip("point", look=[800, 560])),
       head=("The operations", "Work column by column"))
V.line("Only seven is off in both, so only seven stays off. The union is one, three, five, nine.",
       r"$X\cup Y$ = 11101 = *$\{1,3,5,9\}$*",
       (.08, hl("r", cells=[3], dur=2)), (.08, hl("u3", dur=2)), (.6, setx("rs", r"\{1,3,5,9\}", YR, color="cyan")))
V.line("The intersection is and: both bits must be one. That happens at one and at nine.",
       r"*Intersection = AND*: $X\cap Y$ = 10001 = $\{1,9\}$",
       (0, rm("rs")), (0, rm("r")), (.05, bits("a", ["", "", "", "", ""], YR)), (.02, set_("lr", text=r"$X\cap Y$")), (.4, set_("a", cells=list("10001"))), (.65, hl("x", cells=[0, 4], dur=2)), (.65, hl("y", cells=[0, 4], dur=2)), (.85, setx("as", r"\{1,9\}", YR, color="cyan")), gap=.8)
V.line("The symmetric difference is exclusive or: a one where the two bits are different. Here, three and five.",
       r"*Symmetric difference = XOR*: 01100 = $\{3,5\}$",
       (0, rm("as")), (0, rm("a")), (.05, bits("d", ["", "", "", "", ""], YR)), (.02, set_("lr", text=r"$X\oplus Y$")), (.55, set_("d", cells=list("01100"))), (.7, hl("x", cells=[1, 2], dur=2)), (.7, hl("y", cells=[1, 2], dur=2)), (.85, setx("ds", r"\{3,5\}", YR, color="cyan")), (.9, pip("nod")), gap=.8)
V.line("And the complement of X? In becomes out, and out becomes in. So flip every bit. Three and seven.",
       r"*Complement = flip every bit*: 01010 = $\{3,7\}$",
       (0, rm("ds")), (0, rm("d")), (.02, set_("y", fade=.2)), (.02, set_("ys", fade=.2)), (.08, bits("n", XB, YR)), (.02, set_("lr", text=r"$\bar{X}$")), (.02, set_("ly", fade=.2)), (.65, set_("n", cells=list("01010"))), (.88, setx("ns", r"\{3,7\}", YR, color="cyan")), gap=.9)
V.line("Why do computers like this? No searching, no loop over the elements. One instruction does all the columns at once.",
       r"Why? *No loop*: one instruction does all columns *at once*.",
       (0, clear()), (.05, add("cp", "icon", name="cpu", x=380, y=540, size=280, color="cyan")), (.3, add("w1", "tex", tex=r"10101\ \text{or}\ 11001", x=760, y=470, size=110)), (.65, add("w2", "tex", tex=r"=\;11101", x=760, y=660, size=110, color="cyan")), (.75, hl("w2", dur=2)), (.7, pip("wow")),
       head=("Why it's useful", "All columns in one go"), gap=.9)

# ---- trap + takeaway
V.line("The trap: reading the position instead of the element. Zero, one, one, zero, zero is not the set two, three.",
       r"The trap: 01100 is *not* $\{2,3\}$.",
       (0, clear()), (.1, add("t", "tiles", cells=list("01100"), x=X0 - 240, y=410, cell=C, gap=P - C, bits=True)), (.2, pip("worried")), (.85, add("b", "tex", tex=r"\{2,3\}", x=1180, y=500, size=110)), (1, cross("b")),
       head=("Watch out", "Position is not the element", 4))
V.line("Write the universe above it. The second switch belongs to three, the third one to five. So it's three, five.",
       r"Write $U$ *above* the string: it is $\{3,5\}$.",
       *[(.08 + .04 * i, add(f"u{i}", "text", text=v, x=X0 - 240 + C / 2 + i * P, y=375, size=64, align="center", color="yellow")) for i, v in enumerate(U)],
       (.42, hl("u1", dur=2)), (.42, hl("t", cells=[1], dur=2)), (.68, hl("u2", dur=2)), (.68, hl("t", cells=[2], dur=2)), (.85, add("g", "tex", tex=r"\{3,5\}", x=1180, y=700, size=110, color=3)), gap=.9)
V.line("So: write U on top, one for in, zero for out. Then work column by column: or, and, exclusive or, flip.",
       r"$U$ on top, 1 = in, 0 = out. Then *column by column*.",
       (0, clear()), (.12, add("k", "table", rows=[["sets", "bits"], [r"$X\cup Y$", "OR"], [r"$X\cap Y$", "AND"], [r"$X\oplus Y$", "XOR"], [r"$\bar{X}$", "flip"]], x=560, y=265, size=62, rowh=116, colw=[400, 400], n=1, vline=1)), (.7, set_("k", n=2)), (.76, set_("k", n=3)), (.84, set_("k", n=4)), (.95, set_("k", n=5)), (.92, pip("cheer")),
       head=("Remember", "One column, one element", 3))

V.notes(understand="Fix an order of the universe and give every element one position. A 1 means the element is in the set, a 0 means it is out. Then every set operation is a logic operation done column by column.",
        remember=["∪ is OR, ∩ is AND, ⊕ is XOR (1 where the bits differ), complement is flipping every bit.",
                  "The string always has |U| bits: write the zeros too.",
                  "There are 2ⁿ bit strings of length n, one for each subset of an n-element U."],
        trap="Reading positions as elements. With U = {1, 3, 5, 7, 9}, the string 01100 is {3, 5}, not {2, 3}. Write U above the string.",
        check=("U = {a, b, c, d, e, f}, X = {a, c, d}, Y = {c, f}. Write both bit strings and use them to find X ∪ Y, X ∩ Y, X ⊕ Y and X̄.",
               "X = 101100, Y = 001001. OR 101101 = {a, c, d, f}. AND 001000 = {c}. XOR 100101 = {a, d, f}. Flip X: 010011 = {b, e, f}."))
V.save()
