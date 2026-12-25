from dsl import *
V = Video("ics-L1b", topic="L1", title="From truth table to formula", part="Part 2 of 2", next="Next: gates", poster=9)
ONES = {"011", "101", "111"}
R = [format(i, "03b") for i in range(8)]
TY, RH = 250, 66
def ry(b): return TY + RH * (int(b, 2) + 1.5)
def table(f): return (f, add("t", "table", x=110, y=TY, rowh=RH, colw=[100, 100, 100, 130], size=46, vline=3, rows=[["$x$", "$y$", "$z$", "$F$"]] + [[*b, "1" if b in ONES else "0"] for b in R]))
def ones(f, c=3): return (f, set_("t", mark=[[int(b, 2) + 1, 3] for b in sorted(ONES)], color=c))
YE = lambda v: "yellow" if v else "dim"
AX, AY = 1230, 480                                   # the AND gate: pins in at x-190, y -57/0/+57, pin out at x+190
PIN = AX - 152
def bits(f, b):                                      # values at the three inputs of the guard for row 011
    x, y, z = (int(c) for c in b); o = (1 - x) & y & z
    return [(f, set_("vx", tex=f"x={x}")), (f, set_("vy", tex=f"y={y}")), (f, set_("vz", tex=f"z={z}")), (f, set_("wx", color=YE(x))), (f, set_("wx2", color=YE(1 - x))), (f, set_("wy", color=YE(y))), (f, set_("wz", color=YE(z))), (f + .05, set_("wo", color=YE(o)))]
def wire(id, pts, c="dim"): return add(id, "line", pts=pts, color=c, width=9)

# ---- hook
V.line("This table says when a door opens. One means open. You need a formula for it, so you can build the circuit.",
       r"$F=1$: the door opens. Which *formula* does this?",
       table(.02), (.1, add("dc", "icon", name="door-closed", x=1200, y=480, size=330, color="dim")), (.35, rm("dc")), (.37, add("do", "icon", name="door-open", x=1200, y=480, size=330, color=3)), (.6, add("f", "tex", tex=r"F=\;?", x=1200, y=780, size=110, align="center", color="cyan")), (.05, pip("wave")), (.8, pip("think")),
       head=("The question", "From table to formula"))
V.line("Look only at the rows with a one. There are three: zero one one, one zero one, and one one one.",
       r"Only the rows with *$F=1$*: 011, 101, 111.",
       ones(.15), (.48, hl("t", row=4, dur=1.2)), (.65, hl("t", row=6, dur=1.2)), (.85, hl("t", row=8, dur=1.2)))

# ---- a guard for one row
V.line("Now put a guard on each of these rows. A guard says yes to that one row, and no to every other.",
       r"One *guard* per row: yes to *its* row, no to all others.",
       (0, rm("do", "f")), *[(.15 + .1 * i, add(f"g{i}", "icon", name="shield-check", x=640, y=ry(b), size=62, color=3)) for i, b in enumerate(sorted(ONES))], (.5, hl("g0", dur=2)), (.5, add("y1", "text", text="011: yes", x=1100, y=460, size=84, align="center", color=3)), (.75, add("y2", "text", text="all others: no", x=1100, y=620, size=84, align="center", color=4)),
       head=("The idea", "One guard for one row", 2))
V.line("A guard is an AND, because AND is picky: it gives one only if every part is one.",
       r"The guard is an *AND*: it is 1 only if *every* input is 1.",
       (0, rm("y1", "y2", "g0", "g1", "g2")), (.12, add("and", "gate", kind="and", x=AX, y=AY, w=300, inputs=3, color=2)), (.25, wire("wy", [[856, AY], [PIN, AY]])), (.25, wire("wz", [[856, 640], [990, 640], [990, AY + 57], [PIN, AY + 57]])),
       (.3, wire("wo", [[AX + 152, AY], [1510, AY]])), (.35, add("dc", "icon", name="door-closed", x=1610, y=AY, size=190, color="dim")), (.6, hl("and", dur=2)))
V.line("Take row zero one one. y and z are one, so they go in just as they are.",
       r"Row *011*: $y$ and $z$ are 1, so they go in *as they are*.",
       (.1, hl("t", row=4, dur=3)), (.32, add("vy", "tex", tex="y=1", x=670, y=AY + 20, size=72)), (.4, add("vz", "tex", tex="z=1", x=670, y=660, size=72)), (.5, set_("wy", color="yellow")), (.55, set_("wz", color="yellow")))
V.line("But x is zero. A plain x would spoil the AND. So put in NOT x: that turns the zero into a one.",
       r"$x$ is 0 and would spoil the AND. So use *$\overline{x}$*, which is 1.",
       (.08, add("vx", "tex", tex="x=0", x=670, y=340, size=72)), (.1, wire("wx", [[856, 320], [1040, 320]])), (.3, pip("worried")), (.58, rm("wx")), (.6, wire("wx", [[856, 320], [898, 320]])), (.6, add("not", "gate", kind="not", x=950, y=320, w=100, text="", color=1)), (.66, wire("wx2", [[1002, 320], [1040, 320], [1040, AY - 57], [PIN, AY - 57]])), (.85, set_("wx2", color="yellow")), gap=.8)
V.line("So the guard for this row is NOT x, y, z. One, one, one: yes, the door opens.",
       r"Guard for 011: *$\overline{x}\,y\,z$* $=1\cdot 1\cdot 1=1$",
       (.2, add("term", "tex", tex=r"\overline{x}\,y\,z", x=AX, y=790, size=110, align="center", color="cyan")), (.75, set_("wo", color="yellow")), (.8, rm("dc")), (.82, add("do", "icon", name="door-open", x=1610, y=AY, size=190, color=3)), (.85, pip("nod")), gap=.9)
V.line("Try another row, one zero one. NOT x is zero now, so the AND gives zero. This guard says no.",
       r"Row 101: $\overline{x}\,y\,z=0\cdot 0\cdot 1=0$. This guard says *no*.",
       (.1, hl("t", row=6, dur=3)), *bits(.22, "101"), (.75, rm("do")), (.76, add("dc", "icon", name="door-closed", x=1610, y=AY, size=190, color="dim")), gap=.9)

# ---- method
V.line("So the rule: a one keeps the letter plain, a zero puts a bar on it. That gives NOT x, y, z.",
       r"*1: plain letter. 0: letter with a bar.*",
       (0, clear("t")), (.1, add("r1", "tex", tex=r"1\ \to\ x", x=1180, y=340, size=92, align="center", color=3)), (.4, add("r0", "tex", tex=r"0\ \to\ \overline{x}", x=1180, y=460, size=92, align="center", color=2)), (.7, hl("t", row=4, dur=2)), (.78, add("m0", "tex", tex=r"\overline{x}\,y\,z", x=620, y=ry("011") + 18, size=76)),
       head=("The method", "Table to formula"))
V.line("Row one zero one: x, NOT y, z. And row one one one: x, y, z.",
       r"101 gives *$x\,\overline{y}\,z$*, 111 gives *$x\,y\,z$*.",
       (.05, hl("t", row=6, dur=2)), (.3, add("m1", "tex", tex=r"x\,\overline{y}\,z", x=620, y=ry("101") + 18, size=76)), (.55, hl("t", row=8, dur=2)), (.8, add("m2", "tex", tex=r"x\,y\,z", x=620, y=ry("111") + 18, size=76)))
OX, OY = 1180, ry("101")
V.line("The door opens if the first guard says yes, or the second, or the third. So join them with OR.",
       r"Guard 1 *or* guard 2 *or* guard 3: join the terms with *OR*.",
       (.2, wire("a", [[790, ry("011")], [930, ry("011")], [930, OY - 57], [OX - 190, OY - 57]])), (.45, wire("b", [[790, OY], [OX - 190, OY]])), (.6, wire("c", [[790, ry("111")], [930, ry("111")], [930, OY + 57], [OX - 190, OY + 57]])),
       (0, rm("r1", "r0")), (.75, add("or", "gate", kind="or", x=OX, y=OY, w=300, inputs=3, color=0)), (.85, wire("o", [[OX + 190, OY], [1440, OY]])), (.87, add("F", "tex", tex="F", x=1460, y=OY + 28, size=84, color="cyan")))
V.line("That's the sum of products: the ANDs are products, the OR is the sum. Every variable in every term: that's the canonical form.",
       r"*Canonical sum of products* (SOP): every variable in every term.",
       (.05, add("Ff", "tex", tex=r"F=\overline{x}yz+x\overline{y}z+xyz", x=1180, y=400, size=92, align="center", color="cyan")), (.3, hl("m0", dur=1)), (.34, hl("m1", dur=1)), (.38, hl("m2", dur=1)), (.45, hl("or", dur=1.5)), (.7, hl("Ff", dur=2)), (.75, pip("nod")), gap=1)

# ---- trap
V.line("The trap is turning it around: x, NOT y, NOT z for row zero one one. That guard says yes to one zero zero instead.",
       r"The trap: bars on the *ones*. $x\,\overline{y}\,\overline{z}$ is the guard for 100.",
       (0, clear()), (.02, add("tl", "tiles", cells=["0", "1", "1"], bits=True, x=240, y=440, cell=150, under=["$x$", "$y$", "$z$"])), (.3, add("w", "tex", tex=r"x\,\overline{y}\,\overline{z}", x=1150, y=420, size=130, align="center", color=4)), (.55, cross("w")), (.55, pip("worried")),
       (.75, add("w1", "text", text="says yes to 100", x=1150, y=540, size=60, align="center", color=4)), (.9, add("ok", "tex", tex=r"\overline{x}\,y\,z", x=1150, y=740, size=130, align="center", color=3)), (.92, add("okm", "mark", kind="yes", x=1430, y=700, size=90)), gap=.8,
       head=("Watch out", "The bar goes on the zeros", 4))

# ---- POS
V.line("There's also the product of sums. It uses the rows with a zero. Each bracket is an OR that's zero only in its own row.",
       r"*Product of sums* (POS): use the rows with *$F=0$*.",
       (0, clear()), table(.02), (.35, set_("t", mark=[[int(b, 2) + 1, 3] for b in R if b not in ONES], color=2)), (.6, add("o", "gate", kind="or", x=1180, y=420, w=300, inputs=3, color=2, vals=["0", "0", "0"], out="0")),
       head=("The other way", "Product of sums", 1))
V.line("Take row zero one zero. An OR is zero only if every part is zero. So x and z stay plain, and y gets the bar.",
       r"Row 010: *$(x+\overline{y}+z)$* $=0+0+0=0$",
       (.05, hl("t", row=3, dur=4)), (.35, hl("o", dur=2)), (.75, add("b1", "tex", tex=r"(x+\overline{y}+z)", x=1180, y=660, size=110, align="center", color="cyan")), gap=.8)
V.line("So here the bar goes on the ones, and the brackets are joined with AND.",
       r"POS: bar on the *ones*, join the brackets with *AND*.",
       (.2, hl("b1", dur=1.5)), (.6, add("b2", "tex", tex=r"F=(x+\overline{y}+z)\cdot(\ldots)\cdots", x=1180, y=810, size=76, align="center")))

# ---- takeaway
V.line("Remember: take the rows with a one, write one AND per row with bars on the zeros, then OR them all.",
       r"Rows with 1, *one AND per row*, bars on the zeros, then *OR*.",
       (0, clear()), (.12, add("k1", "box", x=130, y=440, w=460, h=170, value="rows with $F=1$", size=60, color=3)), (.35, add("a1", "arrow", **{"from": [605, 525], "to": [715, 525]}, color="cyan")), (.38, add("k2", "box", x=730, y=440, w=460, h=170, value="one AND each", size=60, color=2)),
       (.75, add("a2", "arrow", **{"from": [1205, 525], "to": [1315, 525]}, color="cyan")), (.8, add("k3", "box", x=1330, y=440, w=460, h=170, value="OR them all", size=60, color=0)), (.55, add("k4", "text", text="bar on the zeros", x=960, y=690, size=56, align="center", color=2)), (.85, pip("cheer")),
       head=("Remember", "Table to formula in three steps", 3))

V.notes(understand="Each row with F = 1 gets its own AND term, a guard that is 1 in exactly that row. F is 1 when one of the guards says yes, so the terms are joined with OR.",
        remember=["**SOP**: rows with F = 1. A 1 keeps the letter plain, a 0 gives it a bar. AND inside a term, OR between the terms.",
                  "**Canonical** means: every variable appears in every term, one term per row. Don't simplify if the question asks for this form.",
                  "**POS**: rows with F = 0, bars the other way round (on the ones), OR inside a bracket, AND between the brackets."],
        trap="Writing xy'z' for row 011. That term is 1 for 100. Row 011 needs x'yz: the bar goes on the 0.",
        check=("F(x, y, z) is 1 exactly on the rows 000, 100 and 110. Write F in canonical SOP form. Which POS bracket belongs to row 001?",
               "F = **x'y'z' + xy'z' + xyz'**. Row 001 has F = 0; its bracket must be 0 there, so x and y stay plain and z gets the bar: **(x + y + z')**."))
V.save()
