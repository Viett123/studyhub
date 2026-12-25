from dsl import *
V = Video("ics-N3b", topic="N3", title="Stride, padding, pooling", part="Part 2 of 2", next="Next: what IoT is", poster=5)

def ar(id, a, b, **k): return add(id, "arrow", **{"from": a, "to": b}, **{"color": "dim", "width": 7, **k})
def tx(id, s, x, y, size=54, **k): return add(id, "text", text=s, x=x, y=y, size=size, **{"align": "center", **k})
def tq(id, s, x, y, size=80, **k): return add(id, "tex", tex=s, x=x, y=y, size=size, **{"align": "center", **k})
def grid(id, rows, x, y, C=88, size=50, **k): n = len(rows[0]); return add(id, "table", rows=rows, x=x, y=y, size=size, rowh=C, colw=[C] * n, head=False, vline=list(range(0, n + 1)), stagger=.03, **k)
X0, Y0, D = 370, 360, 140                                           # the row of pixels: 130 px cells, 10 px gaps
def fx(p): return X0 + D * (p + 1.5) - 5                              # window centre when it starts at pixel p
def win(id, p, **k): return add(id, "shape", kind="rect", w=428, h=146, x=fx(p), y=Y0 + 65, over=True, **{"color": "cyan", "fill": .16, **k})
def row(id, n): return add(id, "tiles", cells=[""] * n, x=X0, y=Y0, cell=130, gap=10, under=[str(i + 1) for i in range(n)])
def jump(id, p, y=315, **k): return add(id, "arrow", **{"from": [fx(p), Y0 - 22], "to": [fx(p + 2), Y0 - 22]}, via=[[fx(p), y - 45], [fx(p + 2), y - 45]], width=7, **{"color": "yellow", **k})

# ---- hook
V.line("A picture is seven pixels wide. The filter is three wide, and it jumps two pixels at a time. How wide is the output?",
       r"Width 7, filter 3, jumps of 2: *how wide is the output?*",
       (0, row("px", 7)), (.1, pip("wave")), (.3, win("w", 0)), (.55, jump("j1", 0)), (.8, tq("q", r"\text{output}=\,?", 860, 740, 96)), (.85, pip("think")),
       head=("The question", "How big is the output?"))
# ---- count
V.line("Every position of the filter gives one output number. So the question is really: how many positions fit?",
       r"One position = one output number. *How many positions fit?*",
       (.1, hl("w", dur=1.5)), (.3, rm("q", "j1")), (.35, add("ou", "tiles", cells=["", "", ""], x=1070, y=690, cell=110, gap=14, align="center")), (.35, tx("ot", "output", 700, 765, 60, color=3)), (.8, hl("w", dur=1.2)),
       head=("The idea", "Count the positions"))
V.line("It starts on the left: position one. Jump two pixels: position two. Jump again: position three. Now it touches the right end.",
       r"Start, jump, jump: *3 positions*.",
       (.05, hl("w", dur=1)), (.2, set_("ou", i=0, val="1")), (.32, jump("j1", 0)), (.38, move("w", x=fx(2))), (.5, set_("ou", i=1, val="2")), (.58, jump("j2", 2)), (.64, move("w", x=fx(4))), (.74, set_("ou", i=2, val="3")), (.92, hl("w", dur=1.2)))
V.line("So the output is three wide. The height works the same way: three by three.",
       r"Output: *$3\times 3$*",
       (.1, hl("ou", dur=1.6)), (.7, set_("ot", text="output: 3 by 3")), (.75, pip("nod")), (.7, move("ot", x=640)), gap=.9)

# ---- the formula
V.line("Now as a formula. W is the picture width, F is the filter width. The filter covers three pixels already. So W minus F, four pixels, are left to travel.",
       r"The filter covers $F=3$. Left to travel: *$W-F=4$*",
       (0, rm("ou", "ot", "j1", "j2")), (.02, move("w", x=fx(0))), (.4, add("l1", "line", pts=[[X0, 552], [X0 + 410, 552]], color="cyan", width=10)), (.42, tx("l1t", "$F=3$", X0 + 205, 610, 54, color="cyan")), (.75, add("l2", "line", pts=[[X0 + 422, 552], [X0 + 970, 552]], color=2, width=10)), (.78, tx("l2t", "$W-F=4$", X0 + 695, 610, 54, color=2)),
       head=("The formula", "Where it comes from"))
V.line("S is the stride, the size of one jump. Four divided by two makes two jumps. Plus one, because the start position counts too.",
       r"*Stride* $S$ = size of a jump. Two jumps, *plus 1* for the start.",
       (.1, tq("f", r"\frac{\color{orange}{W-F}}{\color{yellow}{S}}\cssId{o}{{}+\color{cyan}{1}}\cssId{n}{{}=\frac{4}{2}+1=3}", 860, 795, 92, hide=["o", "n"])), (.35, jump("j1", 0)), (.36, move("w", x=fx(2))), (.48, jump("j2", 2)), (.49, move("w", x=fx(4))), (.62, set_("f", show="o")), (.8, set_("f", show="n")), (.85, win("w0", 0, fill=.05, dash=True)), (.95, pip("nod")), gap=.9)
V.line("With eight pixels, five are left, and five over two is two and a half. Half a jump doesn't fit, so round down: still three.",
       r"Half a jump doesn't fit: *round down*, $\lfloor 2.5\rfloor=2$.",
       (0, rm("px", "w", "w0", "j1", "j2", "l1", "l1t", "l2", "l2t", "f")), (.02, row("p8", 8)), (.04, win("w", 0)), (.15, move("w", x=fx(2))), (.25, move("w", x=fx(4))), (.3, tq("f", r"\left\lfloor\frac{8-3}{2}\right\rfloor+1=\lfloor 2.5\rfloor+1\cssId{r}{{}=3}", 860, 740, 88, hide=["r"])),
       (.52, win("bad", 6, color=4)), (.6, pip("worried")), (.92, set_("f", show="r")), gap=.9)

# ---- padding
G = [["3", "1", "4", "2"], ["0", "5", "2", "6"], ["7", "1", "8", "3"], ["2", "4", "0", "1"]]
Z = [["0" if r in (0, 5) or c in (0, 5) else "" for c in range(6)] for r in range(6)]
V.line("So the picture shrinks. If you don't want that, put a frame of zeros around it. That's called padding.",
       r"*Padding*: a frame of zeros around the picture.",
       (0, clear()), (.05, grid("g", G, 340, 368)), (.5, grid("z", Z, 252, 280, over=True)), (.55, set_("z", mark=[[r, c] for r in range(6) for c in range(6) if Z[r][c]], color=2)), (.8, hl("z", dur=1.5)),
       head=("Padding", "A frame of zeros"))
V.line("P pixels on the left and P on the right. That's why the formula gets plus two P. Here, P is one.",
       r"$P$ on both sides, so *$+2P$*.",
       (.05, hl("z", col=0, dur=1.6)), (.22, hl("z", col=5, dur=1.6)), (.4, tq("f", r"\left\lfloor\frac{W-F+{\color{orange}{2P}}}{S}\right\rfloor+1", 1290, 500, 110)), (.8, tx("p1", "$P=1$: $4+2=6$ wide", 1290, 700, 64, color=2)), (.9, pip("nod")), gap=.9)

# ---- pooling
V.line("Pooling shrinks on purpose. Max pooling looks at two by two pixels and keeps only the largest. Width and height are halved. And there are no weights to learn.",
       r"*Max pooling* $2\times 2$: keep the largest. No weights.",
       (0, clear()), (.03, grid("g", [["1", "3", "0", "4"], ["2", "8", "6", "1"], ["5", "2", "7", "0"], ["1", "0", "3", "2"]], 330, 330, C=120, size=64)), (.12, ar("a", [860, 570], [1080, 570])), (.14, grid("o", [["", ""], ["", ""]], 1130, 450, C=120, size=64)),
       (.2, add("w", "shape", kind="rect", w=240, h=240, x=450, y=450, color="cyan", fill=.16, over=True)), (.36, set_("o", cell=[0, 0], val="8")), (.42, move("w", x=690)), (.48, set_("o", cell=[0, 1], val="6")), (.53, move("w", x=450, y=690)), (.58, set_("o", cell=[1, 0], val="5")), (.62, move("w", x=690)), (.67, set_("o", cell=[1, 1], val="7")), (.8, hl("o", dur=1.4)),
       head=("Pooling", "Keep the strongest"), gap=.8)

# ---- the chain
def sq(id, n, x, s, c): return [add(id, "shape", kind="rect", w=s, h=s, x=x, y=460, color=c), tx(id + "t", str(n), x, 482, 60, over=True)]
s0, s1, s2, s3 = sq("s0", 64, 260, 230, 0), sq("s1", 64, 740, 230, 0), sq("s2", 32, 1170, 115, 1), sq("s3", 28, 1520, 101, 3)
V.line("Now a chain. Start with sixty-four. A three by three filter, stride one, padding one: sixty-four minus three plus two, plus one. Still sixty-four.",
       r"$64-3+2\cdot 1+1=$ *64*",
       (0, clear()), (.08, s0[0]), (.1, s0[1]), (.28, ar("c1", [390, 460], [610, 460])), (.3, tx("n1", "$3\\times 3$, $S=1$, $P=1$", 500, 300, 50, color="cyan")), (.55, tq("k", r"\frac{64-3+2}{1}+1=64", 800, 740, 88)), (.9, s1[0]), (.92, s1[1]),
       head=("Exam example", "Follow the size"))
V.line("Next, two by two pooling with stride two. That halves it: thirty-two.",
       r"$\frac{64-2}{2}+1=$ *32*",
       (.05, ar("c2", [870, 460], [1098, 460])), (.1, tx("n2", "pool $2\\times 2$", 985, 300, 50, color="cyan")), (.5, set_("k", tex=r"\frac{64-2}{2}+1=32")), (.8, s2[0]), (.82, s2[1]))
V.line("Last, a five by five filter, stride one, no padding. Take the thirty-two, not the sixty-four. Minus five, plus one: twenty-eight.",
       r"$32-5+1=$ *28*, so the output is $28\times 28$.",
       (.05, ar("c3", [1242, 460], [1455, 460])), (.1, tx("n3", "$5\\times 5$, $P=0$", 1400, 300, 50, color="cyan")), (.45, hl("s2", dur=1.6)), (.65, set_("k", tex=r"\frac{32-5}{1}+1=28")), (.9, s3[0]), (.92, s3[1]), (.95, pip("nod")), gap=1)

# ---- trap, takeaway
V.line("The usual mistake is to forget the plus one, and write twenty-seven. The jumps are not all: the start position counts too.",
       r"Don't stop at 27: *the start position counts too*.",
       (0, clear()), (.02, pip("worried")), (.2, tq("bad", r"32-5=27", 860, 420, 110, color=4)), (.42, cross("bad")), (.75, tq("good", r"32-5+1=28", 860, 660, 110, color=3)),
       head=("Watch out", "Don't lose the plus one", 4), gap=.9)
V.line("So: the room that's left, divided by the jump, rounded down, plus one for the start.",
       r"*Room left / jump*, round down, *plus one*.",
       (0, clear()), (.05, tq("f", r"\left\lfloor\frac{\color{orange}{W-F+2P}}{\color{yellow}{S}}\right\rfloor+\color{cyan}{1}", 900, 480, 130)), (.15, tx("e1", "room left", 440, 760, 64, color=2)), (.4, tx("e2", "jump", 900, 760, 64, color="yellow")), (.8, tx("e3", "start", 1300, 760, 64, color="cyan")), (.9, pip("cheer")),
       head=("Remember", "Count the positions", 3))

V.notes(understand="The output has one number for each position of the filter. So its size is the number of positions that fit: the jumps you can make, plus the start.",
        remember=["Output size = **⌊(W − F + 2P) / S⌋ + 1** (W picture, F filter, P padding, S stride, ⌊ ⌋ round down).",
                  "**Same size** with stride 1: P = (F − 1) / 2, so P = 1 for a 3 × 3 filter and P = 2 for 5 × 5.",
                  "**Max pooling** 2 × 2 with stride 2 halves width and height, and has no weights."],
        trap="Forgetting the + 1, or using the first size again in a chain. Each step starts from the size that the step before gave you.",
        check=("A 32 × 32 picture goes through a 3 × 3 filter with stride 2 and no padding, then through 2 × 2 max pooling with stride 2. Which size comes out?",
               "Filter: (32 − 3) / 2 = 14.5, round down to 14, plus 1 = 15, so 15 × 15. Pooling: (15 − 2) / 2 = 6.5, round down to 6, plus 1 = 7. Result: **7 × 7**."))
V.save()
