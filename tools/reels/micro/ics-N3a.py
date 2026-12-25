from dsl import *
V = Video("ics-N3a", topic="N3", title="What a convolution does", part="Part 1 of 2", next="Next: output sizes", poster=7)

def bx(id, v, cx, y, w=240, h=120, size=60, **k): return add(id, "box", x=cx - w / 2, y=y, w=w, h=h, value=v, size=size, **k)
def ar(id, a, b, **k): return add(id, "arrow", **{"from": a, "to": b}, **{"color": "dim", "width": 7, **k})
def tx(id, s, x, y, size=50, **k): return add(id, "text", text=s, x=x, y=y, size=size, **{"align": "center", **k})
def tq(id, s, x, y, size=80, **k): return add(id, "tex", tex=s, x=x, y=y, size=size, **{"align": "center", **k})
def grid(id, rows, x, y, size=50, **k): n = len(rows[0]); return add(id, "table", rows=rows, x=x, y=y, size=size, rowh=C, colw=[C] * n, head=False, vline=list(range(0, n + 1)), stagger=.03, **k)
C, IX, IY = 88, 130, 290
def W(r, c): return dict(x=IX + C * (c + 1.5), y=IY + C * (r + 1.5))          # centre of the window at row r, column c
def cell(id, r, c, f, **k): return [(f, hl(id, row=r, col=c, **k))]

# ---- hook
V.line("To a computer, a picture is just numbers. Here zero is dark, and one is bright. How can it find the edge between them?",
       r"A picture is *numbers*: 0 dark, 1 bright. Where is the *edge*?",
       (0, grid("im", [["0", "0", "0", "1", "1", "1"]] * 6, IX, IY)), (.05, tx("it", "picture", IX + 264, 265, color="dim")), (.1, pip("wave")), (.45, add("br", "shape", kind="rect", w=264, h=528, x=IX + 396, y=IY + 264, color="yellow", fill=.28, over=True)),
       (.75, add("ed", "line", pts=[[IX + 264, IY - 10], [IX + 264, IY + 538]], color=4, width=10, over=True)), (.8, tx("eq", "How to find this line?", 1180, 520, 66)), (.85, pip("think")),
       head=("The question", "Where is the edge?"))

# ---- the idea
V.line("Think of a small window. You look at one little piece of the picture, then slide it along. This window is called a filter.",
       r"A small window slides over the picture: the *filter*.",
       (0, rm("ed", "eq")), (.12, add("w", "shape", kind="rect", w=264, h=264, color="cyan", fill=.12, over=True, **W(0, 0))), (.45, move("w", **W(0, 1))), (.53, move("w", **W(0, 2))), (.61, move("w", **W(0, 3))), (.72, move("w", **W(1, 0))), (.9, hl("w", dur=1.2)),
       head=("The idea", "A small window that slides"))
V.line("Our filter has nine numbers, its weights. Minus one on the left, plus one on the right. So it compares right with left.",
       r"Nine *weights*. Left minus, right plus: it *compares right with left*.",
       (.05, grid("fi", [["-1", "0", "1"]] * 3, 800, 370)), (.08, tx("ft", "filter", 932, 345, color="cyan")), (.08, move("w", **W(0, 0))), *[e for r in range(3) for e in cell("fi", r, 0, .42 + .02 * r, dur=1.2, color="red")], *[e for r in range(3) for e in cell("fi", r, 2, .6 + .02 * r, dur=1.4, color="green")], (.9, pip("nod")), gap=.8)

# ---- example
V.line("Put it on the top left corner. Multiply each pixel by the weight that sits on it, and add everything up.",
       r"Multiply *pixel $\times$ weight*, then *add* all nine.",
       (.1, hl("w", dur=1.5)), *[(.35 + .035 * (3 * r + c), hl("im", row=r, col=c, dur=.5)) for r in range(3) for c in range(3)], *[(.35 + .035 * (3 * r + c), hl("fi", row=r, col=c, dur=.5)) for r in range(3) for c in range(3)],
       head=("Example", "Multiply and add"))
V.line("All nine pixels are zero, so the sum is zero. No edge here. We write that down as the first output.",
       r"All pixels 0: the sum is *0*. No edge.",
       (.2, tq("s", r"0+0+0=0", 1180, 780, 84)), (.6, grid("ou", [["", "", "", ""]] * 4, 1290, 290)), (.62, tx("ot", "output", 1466, 265, color=3)), (.8, set_("ou", cell=[0, 0], val="0")))
V.line("Now slide one step to the right. The right column is bright. So the first row gives zero, plus zero, plus one.",
       r"First row: $0\cdot(-1)+0\cdot 0+1\cdot 1=$ *1*",
       (.05, rm("s")), (.1, move("w", **W(0, 1))), (.4, hl("im", row=0, col=3, dur=2)), (.45, hl("im", row=1, col=3, dur=2)), (.5, hl("im", row=2, col=3, dur=2)), (.62, add("s1", "tex", tex=r"0\cdot(-1)+0\cdot 0+1\cdot 1=1", x=1180, y=780, size=72, align="center")))
V.line("All three rows are the same. One plus one plus one is three. A big number says: here is an edge.",
       r"Three rows: $1+1+1=$ *3*. Big number: *edge!*",
       (.02, rm("s1")), (.25, tq("s", r"1+1+1=3", 1180, 780, 84)), (.55, set_("ou", cell=[0, 1], val="3")), (.6, hl("s", dur=1.2)), (.9, pip("wow")), gap=.9)
V.line("Further right, everything is bright. Plus and minus cancel, and we're back at zero. Keep sliding, and the output fills up.",
       r"All bright: $+$ and $-$ cancel, so *0*. That's a *convolution*.",
       (.02, rm("s")), (.04, move("w", **W(0, 2))), (.1, set_("ou", cell=[0, 2], val="3")), (.16, move("w", **W(0, 3))), (.36, tq("s", r"-3+0+3=0", 1180, 780, 84)), (.55, set_("ou", cell=[0, 3], val="0")),
       *[e for i in range(12) for e in [(.62 + .03 * i, move("w", **W(1 + i // 4, i % 4))), (.63 + .03 * i, set_("ou", cell=[1 + i // 4, i % 4], val=["0", "3", "3", "0"][i % 4]))]], gap=.9)

# ---- weight sharing
V.line("Now the key idea. At every position, we used the same nine weights. That's called weight sharing.",
       r"The *same nine weights* at every position: *weight sharing*",
       (0, rm("s")), *[(.2 + .06 * i, move("w", **W(*q))) for i, q in enumerate([(0, 0), (0, 3), (3, 3), (3, 0), (1, 1)])], (.45, hl("fi", dur=3)), (.75, pip("nod")),
       head=("The key idea", "Weight sharing"))
V.line("Why is that smart? An edge looks the same in every corner. Learn it once, and you can find it anywhere.",
       r"An edge looks the same everywhere: *learn once, find anywhere*.",
       (.05, pip("think")), (.35, add("w2", "shape", kind="rect", w=264, h=264, color=3, fill=.12, over=True, **W(3, 2))), (.35, move("w", **W(0, 1))), (.6, hl("fi", dur=2)), (.8, hl("w", dur=1.3)), (.85, hl("w2", dur=1.3)))
V.line("And it saves weights. Give each of the sixteen outputs its own line to all thirty-six pixels: that's five hundred seventy-six weights. The filter needs nine.",
       r"All connected: $36\cdot 16=576$ weights. One filter: *9*.",
       (0, rm("w2")), (.3, hl("ou", dur=1.5)), (.45, hl("im", dur=1.5)), (.6, tq("k", r"{\color{red}{576}}", 1130, 790, 96)), (.88, tq("k2", r"\to\ {\color{green}{9}}", 1330, 790, 96)), (.9, hl("fi", dur=1.6)), gap=.9)

# ---- many filters
V.line("Nobody types in these weights. Training finds them. And one layer has many filters: for edges, for corners, for colours.",
       r"*Training* finds the weights. A layer has *many filters*.",
       (0, clear()), (.02, add("pic", "icon", name="image", x=290, y=520, size=280, color="dim")), *[e for i, (n, c) in enumerate([("edges", 0), ("corners", 2), ("colours", 3)]) for e in [(.55 + .13 * i, ar(f"p{i}", [450, 520], [628, 370 + 150 * i])), (.57 + .13 * i, bx(f"b{i}", n, 780, 315 + 150 * i, 280, 110, 56, color=c))]],
       head=("In a network", "Many filters, stacked"))
V.line("Every filter makes its own output sheet. Stack them, and the result has width, height and depth. These are the three D activations.",
       r"Outputs stacked: width $\times$ height $\times$ depth, the *3-D activations*",
       *[e for i, c in enumerate([3, 2, 0]) for e in [(.08 + .1 * i, ar(f"q{i}", [930, 670 - 150 * i], [1160, 570 - 50 * i])), (.12 + .1 * i, add(f"sh{i}", "shape", kind="rect", w=280, h=280, x=1440 - 55 * i, y=460 + 45 * i, color=c, fill=.9, over=True))]],
       (.55, tx("d1", "width", 1330, 750, 48)), (.65, tx("d2", "height", 1625, 660, 48)), (.75, tx("d3", "depth", 1670, 325, 48)), gap=.9)

# ---- trap, takeaway
V.line("Careful in the exam: weight sharing doesn't mean that two layers share weights. It's one filter, reused at every position.",
       r"Not two layers: *one filter, every position*.",
       (0, clear()), (.02, pip("worried")), (.2, tx("bad", "two layers share weights", 900, 430, 80, color=4)), (.5, cross("bad")), (.68, tx("good", "one filter, every position", 900, 650, 80, color=3)), (.85, add("mk", "mark", kind="yes", x=1500, y=625, size=90)),
       head=("Watch out", "What is shared?", 4), gap=.9)
V.line("So a convolution means: slide a small filter, multiply, add, and write down one number per position.",
       r"*Slide, multiply, add*: one number per position.",
       (0, clear()), *[e for i, (f, t, c) in enumerate([(.28, "slide", 0), (.48, "multiply", 1), (.58, "add", 2), (.7, "one number", 3)]) for e in ([(f, bx(f"k{i}", t, 280 + 430 * i, 440, 330, 150, 52, color=c))] + ([(f, ar(f"j{i}", [453 + 430 * (i - 1), 515], [537 + 430 * (i - 1), 515]))] if i else []))], (.9, pip("cheer")),
       head=("Remember", "Slide, multiply, add", 3))

V.notes(understand="A convolution slides a small filter over the picture. At each position it multiplies pixels by weights and adds them up. A big result means: the pattern of this filter is here.",
        remember=["**Weight sharing**: one filter uses the same weights at every position. So it needs far fewer weights, and finds its pattern anywhere in the picture.",
                  "**3-D activations**: each filter gives one output sheet. Stacked: width × height × depth (depth = number of filters).",
                  "The weights in the filter are **learned** in training, not written by hand."],
        trap="Saying that weight sharing means two layers use the same weights. It is one filter that is reused at all positions of the image.",
        check=("The filter has three rows (−1, 0, 1). It lies on three picture rows (1, 1, 0). What is the output number, and what does its sign tell you?",
               "Each row: 1 · (−1) + 1 · 0 + 0 · 1 = −1. Three rows: **−3**. It is big but negative, so there is an edge the other way round: bright on the left, dark on the right."))
V.save()
