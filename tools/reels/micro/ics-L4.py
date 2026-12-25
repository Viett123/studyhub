from dsl import *
V = Video("ics-L4", topic="L4", title="Circuits that remember", next="Next: what AI is", poster=12)
def wire(id, pts, c="dim", w=10): return add(id, "line", pts=pts, color=c, width=w)
def dot(id, x, y): return add(id, "shape", kind="circle", r=12, x=x, y=y, color="ink", fill=1, over=True)
def many(f, *ev): return [(f, e) for e in ev]
def col(f, c, *ids): return [(f, set_(i, color=c)) for i in ids]
def lab(id, t, x, y, **k): return add(id, "tex", tex=t, x=x, y=y + 26, size=88, **k)

# ---- hook
V.line("An adder forgets. Change the inputs, and the old answer is gone. So how can a circuit remember a bit?",
       r"An adder *forgets* the old answer. How can a circuit *remember*?",
       *many(.02, add("a", "box", x=320, y=310, w=170, h=150, value="1", size=90, color=0), add("b", "box", x=320, y=600, w=170, h=150, value="0", size=90, color=0), add("ad", "box", x=780, y=420, w=360, h=220, value="adder", size=84, color=1), wire("w1", [[490, 385], [630, 385], [630, 490], [780, 490]]), wire("w2", [[490, 675], [630, 675], [630, 570], [780, 570]]), wire("w3", [[1140, 530], [1330, 530]]), add("o", "box", x=1330, y=455, w=170, h=150, value="1", size=90, color=3)),
       (.35, set_("a", value="0")), (.5, set_("o", value="0")), (.05, pip("wave")), (.8, pip("think")), head=("The question", "How do you store one bit?"))
V.line("An adder is combinational: its output depends only on the inputs right now. A circuit that remembers is sequential. It has a state.",
       r"*Combinational*: only the inputs now. *Sequential*: inputs *and state*.",
       (0, clear()), *many(.08, add("c", "box", x=560, y=300, w=560, h=170, value="combinational", size=70, color=1), add("ci", "arrow", **{"from": [330, 385], "to": [550, 385]}, color="ink", width=9), add("co", "arrow", **{"from": [1130, 385], "to": [1350, 385]}, color="ink", width=9), add("cx", "text", text="inputs", x=290, y=403, size=56, align="right"), add("cy", "text", text="output", x=1380, y=403, size=56)),
       *many(.68, add("s", "box", x=560, y=590, w=560, h=170, value="sequential", size=70, color=2), add("si", "arrow", **{"from": [330, 645], "to": [550, 645]}, color="ink", width=9), add("so", "arrow", **{"from": [1130, 645], "to": [1350, 645]}, color="ink", width=9), add("sx", "text", text="inputs", x=290, y=663, size=56, align="right"), add("sy", "text", text="output", x=1380, y=663, size=56)),
       (.88, add("loop", "arrow", **{"from": [1125, 720], "to": [555, 720]}, via=[[1220, 720], [1220, 830], [450, 830], [450, 720]], color="cyan", width=9)), (.92, add("st", "text", text="state", x=1250, y=810, size=60, color="cyan")))

# ---- feedback
V.line("The trick is feedback. The output runs back into the input. So this OR gate hears its own answer.",
       r"*Feedback*: the output goes back into the input.",
       (0, clear()), *many(.02, add("or", "gate", kind="or", x=960, y=480, w=340, color=0), wire("s", [[500, 415], [821, 415]]), lab("sv", "0", 420, 415), wire("q", [[1133, 480], [1440, 480]]), lab("qv", "Q=0", 1470, 480)),
       (.35, dot("d", 1290, 480)), (.4, wire("fb", [[1290, 480], [1290, 760], [600, 760], [600, 545], [821, 545]])), (.45, hl("fb", dur=2)), (.85, hl("or", dur=1.5)),
       head=("Feedback", "A loop that holds a bit", 2))
V.line("Send in a short one. The output becomes one, runs around the loop, and holds itself at one. The input is gone, the bit stays.",
       r"A short 1 comes in. $Q$ becomes 1 and *holds itself*.",
       (.08, set_("sv", tex="1")), *col(.1, "yellow", "s"), *col(.26, "yellow", "q"), (.28, set_("qv", tex="Q=1")), *col(.42, "yellow", "fb"), (.76, set_("sv", tex="0")), *col(.78, "dim", "s"), (.88, hl("qv", dur=2)), (.9, pip("nod")), gap=.9)

# ---- SR, JK
V.line("But this loop can never go back to zero. So we need a flip-flop: a one-bit memory with two buttons.",
       r"A *flip-flop* is a one-bit memory you can also *reset*.",
       (.1, hl("fb", dur=1.5, color=4)), (.5, clear()), *many(.55, add("ff", "box", x=360, y=380, w=300, h=320, value="SR", size=100, color=2), wire("ws", [[250, 450], [360, 450]]), wire("wr", [[250, 630], [360, 630]]), lab("ls", "S", 160, 450), lab("lr", "R", 160, 630), wire("wq", [[660, 540], [770, 540]]), lab("lq", "Q", 795, 540)),
       head=("Flip-flops", "Set, reset, keep", 1))
V.line("S sets the output to one. R resets it to zero. Press nothing, and it keeps its bit. That's the SR flip-flop.",
       r"*SR flip-flop*: S sets, R resets, 00 keeps.",
       (.02, add("t", "table", x=960, y=280, rowh=104, colw=[110, 110, 440], size=54, vline=2, rows=[["$S$", "$R$", "$Q$ after the tick"], ["0", "0", ""], ["0", "1", ""], ["1", "0", ""], ["1", "1", ""]])),
       (.05, hl("ls", dur=1.2)), *col(.06, "yellow", "ws"), (.16, set_("t", cell=[3, 2], val="1 (set)")), *col(.2, "yellow", "wq"), (.3, hl("lr", dur=1.2)), *col(.3, "dim", "ws"), *col(.32, "yellow", "wr"), (.42, set_("t", cell=[2, 2], val="0 (reset)")), *col(.44, "dim", "wq"), *col(.55, "dim", "wr"), (.68, set_("t", cell=[1, 2], val="no change")))
V.line("But S and R together? Set and reset at once makes no sense. The result is undefined. That's the forbidden case.",
       r"$S=R=1$: *undefined*. This input is forbidden.",
       *col(.08, "yellow", "ws", "wr"), (.1, hl("t", row=4, dur=2)), (.3, pip("worried")), (.6, set_("t", cell=[4, 2], val="undefined")), (.63, set_("t", mark=[[4, 2]], color=4)), gap=.8)
V.line("The JK flip-flop repairs exactly that. Here, one and one means toggle: the output flips to its opposite.",
       r"*JK flip-flop*: 11 means *toggle*, $Q$ becomes $\overline{Q}$.",
       *many(.05, set_("ff", value="JK"), set_("ls", tex="J"), set_("lr", tex="K")), *many(.08, set_("t", cell=[0, 0], val="$J$")), *many(.1, set_("t", cell=[0, 1], val="$K$")), (.55, set_("t", cell=[4, 2], val="toggle")), (.58, set_("t", mark=[[4, 2]], color=3)), *col(.75, "yellow", "wq"), (.9, pip("nod")), gap=.9)

# ---- clock
X0, CW = 300, 95
CLK, D, Q = "00110011001100", "10011000111000", "11000000001111"
EDGE = [X0 + CW * k for k in (2, 6, 10)]
def edges(f, y0, y1): return [(f + .03 * i, add(f"e{i}", "line", pts=[[x, y0], [x, y1]], color="cyan", width=5, over=True)) for i, x in enumerate(EDGE)]
V.line("When does it change? Only when the clock ticks. The clock goes up and down all the time. Edge-triggered means: react only at the jump.",
       r"*Edge-triggered*: it reacts only at the *jump* of the clock.",
       (0, clear()), (.2, add("clk", "wave", bits=CLK, x=X0, y=430, cellw=CW, h=200, label="clock", n=1)), (.4, set_("clk", n=14)), *edges(.8, 380, 680), (.86, add("et", "text", text="rising edges", x=EDGE[1], y=770, size=60, align="center", color="cyan")),
       head=("The clock", "When may it change?", 0))
V.line("Now the one you need most: the D flip-flop. It's like a camera. At each rising edge it takes a photo of D, and Q shows that photo.",
       r"*D flip-flop*: at each rising edge, $Q$ takes a *photo* of $D$.",
       (0, clear()), (.22, add("d", "box", x=300, y=440, w=200, h=190, value="1", label="D", size=110, color=0, ls=56)), (.36, add("cam", "icon", name="camera", x=930, y=535, size=330, color=2)), (.6, set_("cam", color="yellow")), (.62, add("a1", "arrow", **{"from": [520, 535], "to": [730, 535]}, color="cyan", width=9)), (.72, set_("cam", color=2)), (.82, add("a2", "arrow", **{"from": [1125, 535], "to": [1340, 535]}, color="cyan", width=9)), (.88, add("q", "box", x=1360, y=440, w=200, h=190, value="1", label="Q", size=110, color=3, ls=56)), gap=.8,
       head=("D flip-flop", "A camera for one bit", 2))

# ---- wave example
V.line("An example. Q starts at one. At the first edge, D is zero. So Q becomes zero, and stays there until the next photo.",
       r"Edge 1: $D=0$, so *$Q=0$* until the next edge.",
       (0, clear()), *many(.02, add("clk", "wave", bits=CLK, x=X0, y=280, cellw=CW, h=110, label="clock"), add("d", "wave", bits=D, x=X0, y=475, cellw=CW, h=110, label="D", color=0)), (.08, add("q", "wave", bits=Q, x=X0, y=670, cellw=CW, h=110, label="Q", color=3, n=2)), *edges(.3, 260, 800),
       (.48, hl("d", cells=[1, 2], dur=1.5)), (.68, set_("q", n=3)), (.85, set_("q", n=4)), head=("Example", "Q after each tick", 3))
V.line("In between, D jumps to one and back. There's no edge here, so no photo. Q ignores it.",
       r"No edge, no photo: *$Q$ ignores* this jump.",
       (.08, hl("d", cells=[3, 4], dur=3)), (.45, pip("point", look=[680, 520])), (.75, set_("q", n=6)))
V.line("Second edge: D is zero, Q stays zero. Third edge: D is one, so Q becomes one.",
       r"Edge 2: $D=0$, $Q=0$. Edge 3: $D=1$, *$Q=1$*.",
       (.1, hl("d", cells=[5, 6], dur=1.5)), (.35, set_("q", n=10)), (.62, hl("d", cells=[9, 10], dur=1.5)), (.85, set_("q", n=14)), (.92, pip("nod")), gap=1)
V.line("The trap is to let Q follow D all the time. Only look where the clock goes up.",
       r"The trap: $Q$ does *not* follow $D$ all the time.",
       (.1, pip("worried")), (.3, hl("d", cells=[3, 4], dur=1.5)), *[(.6 + .05 * i, hl("clk", cells=[c, c + 1], dur=1.2)) for i, c in enumerate((1, 5, 9))], gap=.8)

# ---- register
V.line("Four of these side by side, on one clock, store four bits. That's a register.",
       r"4 D flip-flops on one clock = a *4-bit register*.",
       (0, clear()), *[(.05 + .08 * i, add(f"r{i}", "box", x=320 + 300 * i, y=390, w=220, h=210, value=b, label="D", size=110, color=2, ls=46)) for i, b in enumerate("1011")], (.45, wire("ck", [[260, 740], [1440, 740]], "cyan")), *[(.48, wire(f"k{i}", [[430 + 300 * i, 740], [430 + 300 * i, 602]], "cyan")) for i in range(4)], (.5, add("cl", "text", text="clock", x=1465, y=757, size=56, color="cyan")),
       head=("Memory", "One flip-flop per bit", 1))

# ---- exam
V.line("In the exam: combinational means only the current inputs, no memory, like an adder. Sequential means inputs and stored state, changing with the clock, like a flip-flop.",
       r"Full answer: *inputs only* or *inputs + state + clock*, with an example.",
       (0, clear()), (.05, add("t", "table", x=170, y=300, rowh=118, colw=[340, 540, 560], size=54, vline=1, rows=[["", "combinational", "sequential"], ["output from", "", ""], ["memory", "", ""], ["example", "", ""]])),
       (.2, set_("t", cell=[1, 1], val="inputs now")), (.33, set_("t", cell=[2, 1], val="none")), (.42, set_("t", cell=[3, 1], val="adder, MUX")), (.62, set_("t", cell=[1, 2], val="inputs + state")), (.8, set_("t", cell=[2, 2], val="yes, on the clock")), (.93, set_("t", cell=[3, 2], val="flip-flop, counter")),
       head=("In the exam", "Explain the difference", 3))
V.line("And for Q after each tick: copy D at the edge, and nothing else.",
       r"$Q$ after the tick = *$D$ at the edge*.",
       (0, clear()), (.1, add("f", "tex", tex=r"Q(t+1)=D", x=960, y=580, size=170, align="center", color="cyan")), (.7, pip("cheer")))

V.notes(understand="A sequential circuit remembers because its output is fed back into its input. A flip-flop holds one bit and changes it only when the clock ticks.",
        remember=["**Combinational**: output depends only on the current inputs (adder, MUX). **Sequential**: inputs and stored state, changes on the clock (flip-flop, register, counter).",
                  "SR: 10 sets, 01 resets, 00 keeps, **11 is undefined**. JK is the same, but **11 toggles**.",
                  "D flip-flop: **Q(t+1) = D**. Q copies D at the clock edge and holds it until the next one. n of them make an n-bit register."],
        trap="Letting Q follow D between two edges. Q can only change at the clock edge.",
        check=("A JK flip-flop starts with Q = 0. The clock ticks with (J, K) = (1, 1), (0, 0), (1, 1), (1, 0). What is Q after each tick?",
               "Toggle: 1. No change: 1. Toggle: 0. Set: 1. So **1, 1, 0, 1**."))
V.save()
