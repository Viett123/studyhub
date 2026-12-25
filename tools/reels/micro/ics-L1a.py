from dsl import *
V = Video("ics-L1a", topic="L1", title="Boolean algebra and DeMorgan", part="Part 1 of 2", next="Next: from table to formula", poster=8)
B = r"\overline"

# ---- a lamp circuit: battery, switches, lamp, wire back
def wire(id, pts, c="dim"): return add(id, "line", pts=pts, color=c, width=9)
def arm(id, x, y, on): return add(id, "line", pts=[[x, y], [x + 150, y]] if on else [[x, y], [x + 128, y - 82]], color="yellow" if on else "ink", width=13, over=True)
def dots(id, x, y): return [add(id + "l", "shape", kind="circle", r=11, x=x, y=y, color="ink", fill=1, over=True), add(id + "r", "shape", kind="circle", r=11, x=x + 150, y=y, color="ink", fill=1, over=True)]
def name(id, t, x, y): return add(id, "tex", tex=t, x=x + 75, y=y - 105, size=76, align="center")
def base(f): return [(f, add("bat", "icon", name="battery-full", x=200, y=520, size=150, over=True)), (f, wire("wb", [[1180, 610], [1180, 770], [200, 770], [200, 570]])), (f, add("lamp", "icon", name="lightbulb", x=1180, y=500, size=220, color="dim", over=True))]
def series(f): return base(f) + [(f, wire("w1", [[270, 520], [400, 520]])), (f, wire("w2", [[550, 520], [750, 520]])), (f, wire("w3", [[900, 520], [1090, 520]]))] + [(f, d) for d in dots("dx", 400, 520) + dots("dy", 750, 520)] + [(f, name("nx", "x", 400, 520)), (f, name("ny", "y", 750, 520))]
def para(f): return base(f) + [(f, wire("w1", [[270, 520], [400, 520]])), (f, wire("w2", [[575, 410], [400, 410], [400, 650], [575, 650]])), (f, wire("w3", [[725, 410], [900, 410], [900, 650], [725, 650]])), (f, wire("w4", [[900, 520], [1090, 520]]))] + [(f, d) for d in dots("dx", 575, 410) + dots("dy", 575, 650)] + [(f, name("nx", "x", 575, 425)), (f, name("ny", "y", 575, 665))]
def lamp(f, on, n=3): return [(f, set_(i, color="yellow" if on else "dim")) for i in ["lamp", "wb"] + [f"w{j}" for j in range(1, n + 1)]]
def swap(f, old, new): return [(f, rm(old)), (f + .01, new)]
S, P = (400, 750, 520), (575, 410, 650)

# ---- hook
V.line("A lamp and two switches, one behind the other. When is the lamp off? Answer that, and you know DeMorgan's law.",
       r"Two switches in a row. *When is the lamp off?*",
       *series(.02), (.03, arm("x0", 400, 520, False)), (.03, arm("y0", 750, 520, False)), (.05, pip("wave")), (.4, hl("lamp", dur=1.5)), (.5, pip("think")),
       head=("The question", "When is the lamp off?"))
V.line("Call the switches x and y. One means closed, zero means open. The lamp needs x and y: that's AND, written like a product.",
       r"1 = closed, 0 = open. Lamp on: x *and* y. *AND* is written $x\cdot y$ or $xy$.",
       (.12, hl("nx", dur=1)), (.17, hl("ny", dur=1)), *swap(.3, "x0", arm("x1", 400, 520, True)), *swap(.52, "y0", arm("y1", 750, 520, True)), *lamp(.56, True), (.78, add("f", "tex", tex=r"x\cdot y", x=1560, y=550, size=120, align="center", color="cyan")),
       head=("Three operations", "AND, OR, NOT"))
V.line("Side by side, one closed switch is enough. That's OR, written with a plus.",
       r"Side by side, *one* closed switch is enough: *OR*, $x+y$.",
       (0, clear()), *para(.02), (.03, arm("x0", 575, 410, False)), (.03, arm("y0", 575, 650, False)), *swap(.35, "y0", arm("y1", 575, 650, True)), *lamp(.4, True, 4), (.8, add("f", "tex", tex=r"x+y", x=1560, y=550, size=120, align="center", color="cyan")), gap=.8)
V.line("And NOT flips a value: one becomes zero, zero becomes one. You write a bar, or a little prime.",
       r"*NOT* flips the value. Written $\overline{x}$ or $x'$.",
       (0, clear()), (.05, add("n1", "box", x=330, y=300, w=170, h=150, value="1", size=90, color="yellow")), (.2, add("a1", "arrow", **{"from": [540, 375], "to": [760, 375]}, color="cyan", label="NOT")), (.32, add("n2", "box", x=800, y=300, w=170, h=150, value="0", size=90, color="dim")),
       (.42, add("n3", "box", x=330, y=600, w=170, h=150, value="0", size=90, color="dim")), (.45, add("a2", "arrow", **{"from": [540, 675], "to": [760, 675]}, color="cyan", label="NOT")), (.52, add("n4", "box", x=800, y=600, w=170, h=150, value="1", size=90, color="yellow")),
       (.72, add("b", "tex", tex=r"\overline{x}", x=1300, y=580, size=170, align="center", color="cyan")), (.92, add("b2", "tex", tex=r"=x'", x=1500, y=580, size=130, align="center")))
V.line("Without brackets, do NOT first, then AND, then OR. Just like times before plus.",
       r"Order: *NOT*, then *AND*, then *OR*.",
       (0, clear()), (.02, add("e", "tex", tex=r"x+\overline{y}\,z", x=960, y=420, size=150, align="center")), (.22, add("s1", "box", x=330, y=600, w=340, h=130, value="1. NOT", size=68, color=0)), (.42, add("s2", "box", x=790, y=600, w=340, h=130, value="2. AND", size=68, color=1)), (.57, add("s3", "box", x=1250, y=600, w=340, h=130, value="3. OR", size=68, color=2)),
       (.8, set_("e", tex=r"x+(\overline{y}\cdot z)")), gap=.9)

# ---- a law with its reason
V.line("Now a law. One plus y is one. One branch is always closed, so the lamp is on, whatever y does.",
       r"*$1+y=1$*: one branch is always closed.",
       (0, clear()), *para(.02), (.03, arm("x1", 575, 410, True)), (.03, arm("y0", 575, 650, False)), *lamp(.06, True, 4), (.04, set_("nx", tex="1")), (.15, add("f", "tex", tex=r"1+y=1", x=1560, y=550, size=100, align="center", color="cyan")),
       *swap(.72, "y0", arm("y1", 575, 650, True)), *swap(.88, "y1", arm("y2", 575, 650, False)), head=("Simplify", "A law is a fact about lamps"))
V.line("Use it on x plus x y. Take out the x: the bracket is one plus y, and that's one. Only x is left.",
       r"Take out $x$, the bracket is 1: *$x+xy=x$*.",
       (0, clear()), (.03, add("st", "steps", lines=[r"x+xy &= x\cdot 1+x\cdot y", r"&= x\,(1+y)", r"&= x\cdot 1", r"&= x"], n=1, x=560, y=360, size=96)), (.35, set_("st", n=2)), (.65, set_("st", n=3)), (.88, set_("st", n=4)), (.92, hl("st", line=3)), (.92, pip("nod")), gap=1)

# ---- DeMorgan
V.line("Back to the two switches in a row. When is the lamp off? When x is open, or y is open. One is enough.",
       r"In a row: off when $x$ is open *or* $y$ is open.",
       (0, clear()), *series(.02), (.03, arm("x1", 400, 520, True)), (.03, arm("y1", 750, 520, True)), *lamp(.06, True), *swap(.52, "x1", arm("x0", 400, 520, False)), *lamp(.53, False),
       *swap(.66, "x0", arm("x2", 400, 520, True)), *lamp(.67, True), *swap(.74, "y1", arm("y0", 750, 520, False)), *lamp(.75, False), (.35, pip("think")),
       head=("DeMorgan", "When is the lamp off?", 2))
V.line("So NOT, x and y, is the same as: NOT x, or NOT y. That's DeMorgan's law.",
       r"*DeMorgan*: $\overline{xy}=\overline{x}+\overline{y}$",
       (.1, add("f1", "tex", tex=r"\overline{x\,y}", x=1560, y=420, size=110, align="center", color=2)), (.45, add("f2", "tex", tex=r"=\ \overline{x}+\overline{y}", x=1560, y=590, size=100, align="center", color=2)), (.8, hl("f2", dur=1.5)), (.85, pip("nod")), gap=.9)
V.line("Side by side it's the other way round. The lamp is off only when both are open: NOT x and NOT y.",
       r"Side by side: off only when *both* are open: $\overline{x+y}=\overline{x}\cdot\overline{y}$",
       (0, clear()), *para(.02), (.03, arm("x1", 575, 410, True)), (.03, arm("y1", 575, 650, True)), *lamp(.06, True, 4), *swap(.35, "x1", arm("x0", 575, 410, False)), *swap(.62, "y1", arm("y0", 575, 650, False)), *lamp(.64, False, 4),
       (.4, add("f1", "tex", tex=r"\overline{x+y}", x=1560, y=420, size=110, align="center", color=2)), (.78, add("f2", "tex", tex=r"=\ \overline{x}\cdot\overline{y}", x=1560, y=590, size=100, align="center", color=2)), gap=.9)
V.line("So the rule is: break the bar, change the sign. AND becomes OR, OR becomes AND.",
       r"*Break the bar, change the sign.*",
       (0, clear()), (.05, add("g1", "tex", tex=r"\overline{x{\color{cyan}{\,\cdot\,}}y}", x=600, y=440, size=130, align="center")), (.05, add("g2", "tex", tex=r"\overline{x{\color{cyan}{\,+\,}}y}", x=600, y=720, size=130, align="center")),
       (.3, add("h1", "tex", tex=r"=\ \overline{x}{\color{cyan}{\,+\,}}\overline{y}", x=1120, y=440, size=130, align="center")), (.62, hl("h1", dur=1.5)), (.72, add("h2", "tex", tex=r"=\ \overline{x}{\color{cyan}{\,\cdot\,}}\overline{y}", x=1120, y=720, size=130, align="center")), (.85, hl("h2", dur=1.5)))

# ---- trap
V.line("The usual mistake is to break the bar and keep the sign. Test it with x zero and y one.",
       r"The trap: breaking the bar but *keeping the sign*.",
       (0, clear()), (.05, add("t", "table", x=330, y=300, rowh=104, colw=[130, 130, 260, 320, 320], size=58, vline=2, n=5, rows=[["$x$", "$y$", r"$\overline{xy}$", r"$\overline{x}+\overline{y}$", r"$\overline{x}\cdot\overline{y}$"], ["0", "0", "1", "1", "1"], ["0", "1", "", "", ""], ["1", "0", "", "", ""], ["1", "1", "0", "0", "0"]])),
       (.4, set_("t", mark=[[0, 4]], color=4)), (.65, hl("t", row=2, dur=2.5)), (.3, pip("worried")), head=("Watch out", "The sign must change", 4))
V.line("x and y is zero, so NOT makes it one. NOT x or NOT y: one. But NOT x and NOT y gives zero. Wrong.",
       r"$x=0,\ y=1$: $\overline{xy}=1$ but $\overline{x}\cdot\overline{y}=0$.",
       (.25, set_("t", cell=[2, 2], val="1")), (.48, set_("t", cell=[2, 3], val="1")), (.52, set_("t", mark=[[2, 2], [2, 3]], color=3)), (.8, set_("t", cell=[2, 4], val="0")), (.84, set_("t", mark=[[2, 4]], color=4)),
       (.9, set_("t", cell=[3, 2], val="1")), (.92, set_("t", cell=[3, 3], val="1")), (.94, set_("t", cell=[3, 4], val="0")), gap=.9)

# ---- exam example
V.line("Exam question: find the complement of F. So put a bar over everything.",
       r"Find $\overline{F}$ for $F=xy+\overline{z}$: a *bar over everything*.",
       (0, clear()), (.15, add("q", "steps", lines=[r"F &= xy+\overline{z}", r"\overline{F} &= \overline{xy+\overline{z}}", r"&= \overline{xy}\cdot\overline{\overline{z}}", r"&= (\overline{x}+\overline{y})\cdot z"], n=1, x=560, y=350, size=96)), (.75, set_("q", n=2)),
       head=("Example", "Complement a function", 3))
V.line("Which operation comes last? The plus. So break the bar there, and the plus becomes AND.",
       r"Break it at the *last operation*: OR becomes AND",
       (.15, pip("think")), (.3, hl("q", line=1)), (.65, set_("q", n=3)))
V.line("Two bars over z cancel. And the bar over x y breaks too: NOT x or NOT y.",
       r"$\overline{\overline{z}}=z$ and $\overline{xy}=\overline{x}+\overline{y}$",
       (.05, hl("q", line=2)), (.6, set_("q", n=4)), (.9, pip("nod")))
V.line("Keep the brackets, because this OR has to happen before the AND.",
       r"*Keep the brackets*: the OR must come first.",
       (.1, hl("q", line=3, dur=2.5)), (.2, pip("point", look=[900, 780])))
V.line("Check one row: x and y one, z zero. F is one, and our answer is zero. Good.",
       r"Check $x=y=1,\ z=0$: $F=1$, $\overline{F}=0$. Opposite, good.",
       (.1, add("c0", "text", text="$x=y=1,\\ z=0$", x=1500, y=340, size=60, align="center")), (.55, add("c1", "tex", tex=r"F=1", x=1500, y=470, size=84, align="center", color=3)), (.75, add("c2", "tex", tex=r"\overline{F}=0", x=1500, y=610, size=84, align="center", color=3)), gap=.9)
V.line("Remember: start at the operation that comes last. Break the bar, change the sign.",
       r"Last operation first: *break the bar, change the sign*.",
       (0, clear()), (.1, add("z1", "tex", tex=r"\overline{x\cdot y}=\overline{x}+\overline{y}", x=960, y=440, size=130, align="center", color="cyan")), (.4, add("z2", "tex", tex=r"\overline{x+y}=\overline{x}\cdot\overline{y}", x=960, y=680, size=130, align="center", color="cyan")), (.8, pip("cheer")),
       head=("Remember", "Break the bar, change the sign", 3))

V.notes(understand="AND is two switches in a row, OR is two switches side by side, NOT flips the value. DeMorgan answers when the lamp is off: in a row one open switch is enough, side by side both must be open.",
        remember=["Order without brackets: **NOT, then AND, then OR**.",
                  "DeMorgan: **(xy)' = x' + y'** and **(x + y)' = x'y'**. Break the bar, change the sign.",
                  "Useful laws: 1 + y = 1, x + x' = 1, xx' = 0, **x + xy = x** (absorption)."],
        trap="Writing (xy)' = x'y'. With x = 0, y = 1 the left side is 1 and the right side is 0. The sign must change: x' + y'.",
        check=("Find the complement of G = (x + y')z and simplify it as far as DeMorgan lets you.",
               "The last operation is the AND, so break there: G' = (x + y')' + z'. Then (x + y')' = x' · y'' = x'y. So **G' = x'y + z'**. Check with x = 1, y = 1, z = 1: G = 1 and G' = 0 + 0 = 0."))
V.save()
