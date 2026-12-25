from dsl import *
V = Video("ics-L3b", topic="L3", title="Decoder and multiplexer", part="Part 2 of 2", next="Next: flip-flops", poster=5)
def wire(id, pts, c="dim", w=9): return add(id, "line", pts=pts, color=c, width=w)
def dot(id, x, y): return add(id, "shape", kind="circle", r=10, x=x, y=y, color="ink", fill=1, over=True)
def many(f, *ev): return [(f, e) for e in ev]
def col(f, c, *ids): return [(f, set_(i, color=c)) for i in ids]

# ---- hook: an address wakes up one chip
CY = [330, 475, 620, 765]
V.line("A memory has many chips. The CPU sends an address, just a few bits. How do those bits wake up exactly one chip?",
       r"A few address bits, many chips. How is *exactly one* chip chosen?",
       *[(.05 + .04 * i, add(f"m{i}", "icon", name="memory-stick", x=1480, y=y, size=120, color="dim")) for i, y in enumerate(CY)], (.4, add("ad", "tiles", cells=["1", "0"], bits=True, x=180, y=485, cell=125)), (.4, add("adl", "text", text="address", x=310, y=450, size=60, align="center", color="cyan")),
       (.05, pip("wave")), (.8, pip("think")), head=("The question", "Which chip is meant?"))
V.line("With a decoder. A few bits go in. Many lines come out, and exactly one of them is on.",
       r"*Decoder*: a few bits in, many lines out, *exactly one* is 1.",
       (.1, add("d", "box", x=700, y=270, w=330, h=560, value="decoder", size=62, color=0)), (.3, wire("in", [[450, 548], [700, 548]])), *[(.5 + .04 * i, wire(f"o{i}", [[1030, y], [1400, y]])) for i, y in enumerate(CY)], (.9, set_("o2", color="yellow")), (.92, set_("m2", color="yellow")))
V.line("Which one? The line with that number. It works like a room number: one zero is two, so line two is on.",
       r"The line with *that number*: $10_2=2$, so line 2.",
       *[(.12 + .03 * i, add(f"n{i}", "text", text=str(i), x=1215, y=y - 18, size=56, align="center")) for i, y in enumerate(CY)], (.6, hl("ad", dur=1.5)), (.75, set_("n2", color="yellow")), (.8, hl("n2", dur=1.5)), (.9, pip("nod")), gap=.9)

# ---- inside: 2-to-4 decoder at gate level
GY, GX, L = [330, 465, 600, 735], 1200, 1125
X, XN, Y, YN = 520, 680, 800, 960
def tap(id, rail, y): return wire(id, [[rail, y], [L, y]])
V.line("Look inside a small one. Two bits in, four lines out. Each line has its own AND gate, made for one number.",
       r"Inside: *one AND gate per line*, each made for one number.",
       (0, clear()), *many(.12, add("ix", "tex", tex="x", x=120, y=280, size=72), wire("x", [[190, 262], [X, 262], [X, 707]]), add("nx", "gate", kind="not", x=600, y=262, w=60, text="", color=1), wire("xa", [[X, 262], [568, 262]]), wire("xn", [[632, 262], [XN, 262], [XN, 437]]), dot("e1", X, 262)),
       *many(.2, add("iy", "tex", tex="y", x=120, y=848, size=72), wire("y", [[190, 830], [Y, 830], [Y, 493]]), add("ny", "gate", kind="not", x=880, y=830, w=60, text="", color=1), wire("ya", [[Y, 830], [848, 830]]), wire("yn", [[912, 830], [YN, 830], [YN, 358]]), dot("e2", Y, 830)),
       *[e for i, y in enumerate(GY) for e in many(.35 + .1 * i, add(f"g{i}", "gate", kind="and", x=GX, y=y, w=150, color=2), tap(f"a{i}", X if i > 1 else XN, y - 28), tap(f"b{i}", Y if i % 2 else YN, y + 28), wire(f"o{i}", [[1275, y], [1470, y]]), add(f"l{i}", "text", text=f"line {i}", x=1495, y=y + 18, size=54))],
       *many(.75, dot("t1", X, 572), dot("t2", XN, 302), dot("t3", Y, 763), dot("t4", YN, 628)), head=("Inside", "One gate for each number", 2))
V.line("Two is one zero in binary. So the gate for line two takes x and NOT y.",
       r"Line 2 is $10_2$: its gate takes *$x$* and *$\overline{y}$*.",
       (.05, hl("l2", dur=1.5)), (.45, hl("g2", dur=2.5)), (.62, hl("a2", dur=1.5)), (.8, hl("b2", dur=1.5)))
V.line("Now send in one zero. Only this gate gets two ones. So line two is on, and the others stay off.",
       r"$x=1,\ y=0$: only *line 2* gets two ones.",
       (.12, set_("ix", tex="1")), (.18, set_("iy", tex="0")), *col(.2, "yellow", "x", "xa", "a2", "a3", "yn", "b0", "b2"), (.42, hl("g2", dur=1.5)), *col(.58, "yellow", "o2", "l2"), (.8, pip("nod")), gap=.9)
V.line("How many lines? Two bits make four patterns, three bits make eight. n bits make two to the n.",
       r"$n$ bits $\to$ *$2^n$ lines*",
       (0, clear()), (.2, add("s", "steps", lines=[r"2\text{ bits} &\to 2^2=4\text{ lines}", r"3\text{ bits} &\to 2^3=8\text{ lines}", r"n\text{ bits} &\to 2^n\text{ lines}"], n=1, x=560, y=400, size=96)), (.45, set_("s", n=2)), (.75, set_("s", n=3)), (.85, hl("s", line=2)))

# ---- example 3-to-8
EY = [290 + 74 * i for i in range(8)]
V.line("An exam example. A three to eight decoder gets one one zero. Read it as a number: four plus two is six.",
       r"3-to-8 decoder, input 110: $4+2=$ *6*",
       (0, clear()), (.1, add("d", "box", x=760, y=255, w=330, h=590, value="3-to-8 decoder", size=60, color=0)), *many(.15, *[wire(f"o{i}", [[1090, y], [1330, y]]) for i, y in enumerate(EY)], *[add(f"n{i}", "text", text=str(i), x=1355, y=y + 17, size=50) for i, y in enumerate(EY)]),
       (.35, add("ad", "tiles", cells=["1", "1", "0"], bits=True, x=170, y=490, cell=115, over=["4", "2", "1"])), (.36, wire("in", [[545, 548], [760, 548]])), (.68, hl("ad", cells=[0, 1], dur=2)), (.88, add("six", "tex", tex="=6", x=250, y=740, size=100, color="cyan")),
       head=("Example 1", "Decoder with input 110", 3))
V.line("So output six is one, and all the others are zero. Careful: we count from zero, so it's the seventh line, not the sixth.",
       r"*Output 6* is 1, all others 0. Count from *0*.",
       *col(.08, "yellow", "o6", "n6"), (.12, add("b6", "icon", name="lightbulb", x=1500, y=EY[6], size=90, color="yellow")), *[(.45 + .05 * i, hl(f"n{i}", dur=.5)) for i in range(7)], (.5, pip("point", look=[1400, 500])), gap=1)

# ---- multiplexer
TY, OUT = [272 + 62 * i for i in range(8)], 489
V.line("Now the multiplexer, or MUX. Think of a railway switch. Eight tracks come in, but only one track goes out.",
       r"*Multiplexer (MUX)*: many tracks in, *one* track out.",
       (0, clear()), (.12, add("mx", "shape", kind="rect", x=900, y=OUT, w=360, h=500, color=1)), (.14, add("mt", "text", text="MUX", x=900, y=300, size=56, align="center", color=1)),
       *[(.45 + .03 * i, wire(f"t{i}", [[230, y], [720, y]])) for i, y in enumerate(TY)], *[(.45 + .03 * i, add(f"i{i}", "tex", tex=f"I_{i}", x=130, y=y + 15, size=54)) for i, y in enumerate(TY)], (.85, wire("o", [[1080, OUT], [1560, OUT]])),
       head=("Multiplexer", "Many in, one out", 1))
V.line("The select lines set the switch. They say which input may pass. Here they are one zero one: that's five.",
       r"The *select lines* choose: $101_2=4+1=5$",
       (.05, add("se", "tiles", cells=["1", "0", "1"], bits=True, x=755, y=775, cell=88)), (.06, add("sl", "text", text="select", x=560, y=838, size=52, color="cyan")), *many(.1, *[wire(f"s{i}", [[803 + 96 * i, 773], [803 + 96 * i, 741]]) for i in range(3)]), (.6, hl("se", dur=2)), (.88, hl("i5", dur=1.5)), (.92, wire("sw", [[720, TY[5]], [1080, OUT]], "cyan", 13)))
V.line("So input five is connected to the output. Whatever bit waits on that track comes out.",
       r"*Input $I_5$* goes to the output. The others are blocked.",
       (.05, hl("sw", dur=2)), (.3, add("tr", "icon", name="train-front", x=330, y=TY[5], size=100, color="yellow", over=True)), *col(.35, "yellow", "t5"), (.45, move("tr", x=720, y=TY[5])), (.62, move("tr", x=1080, y=OUT)), (.78, move("tr", x=1480, y=OUT)), *col(.8, "yellow", "sw", "o"), gap=.8)
V.line("If input five is one, the output is one. If it's zero, the output is zero.",
       r"The output *copies* $I_5$: 1 gives 1, 0 gives 0.",
       (0, rm("tr")), (.1, set_("i5", tex="1")), (.35, add("ov", "text", text="1", x=1595, y=OUT + 28, size=84, color="yellow")), (.58, set_("i5", tex="0")), *col(.6, "cyan", "t5", "sw", "o"), (.85, set_("ov", text="0")), gap=.8)
V.line("How many select lines? Enough to count all inputs. Eight inputs need three, because two to the three is eight.",
       r"8 inputs need *3 select lines*: $2^3=8$, so $\log_2 8=3$.",
       (.15, hl("se", dur=2.5)), (.4, add("lg", "tex", tex=r"\log_2 8=3", x=1350, y=330, size=88, align="center", color="cyan")), (.6, hl("lg", dur=1.5)), gap=.9)

# ---- trap
V.line("Don't mix them up. A decoder turns a number into one active line. No data comes in, just the number.",
       r"*Decoder*: number in, *one line* switched on.",
       (0, clear()), (.15, add("d", "box", x=430, y=270, w=330, h=230, value="decoder", size=60, color=0)), (.3, add("da", "arrow", **{"from": [270, 385], "to": [420, 385]}, color="cyan", width=9)), (.3, add("dn", "text", text="10", x=205, y=405, size=64, align="center", color="cyan")),
       *many(.45, *[wire(f"q{i}", [[760, y], [960, y]]) for i, y in enumerate([300, 356, 412, 468])]), (.5, set_("q2", color="yellow")), (.6, add("dt", "text", text="one line is on", x=1010, y=405, size=64, color="yellow")), (.05, pip("worried")),
       head=("Watch out", "Decoder or multiplexer?", 4))
V.line("A MUX has data coming in. The number only chooses which data gets through.",
       r"*MUX*: data in, the number *chooses one* input.",
       (.05, add("m", "box", x=430, y=570, w=330, h=230, value="MUX", size=60, color=1)), *many(.2, *[wire(f"r{i}", [[270, y], [430, y]]) for i, y in enumerate([600, 656, 712, 768])], add("rt", "text", text="data", x=175, y=702, size=60, align="center")), (.5, add("ra", "text", text="01", x=595, y=870, size=56, align="center", color="cyan")),
       (.6, set_("r1", color="yellow")), (.65, wire("ro", [[760, 685], [960, 685]], "yellow")), (.75, add("mt", "text", text="one input passes", x=1010, y=705, size=64, color="yellow")), gap=.8)
V.line("But both start the same way. Read the bits as a number, and count the lines from zero.",
       r"Both: *read the bits as a number*, count *from 0*.",
       (.4, hl("dn", dur=2)), (.45, hl("ra", dur=2)), (.85, pip("cheer")))

V.notes(understand="A decoder takes a number in bits and switches on exactly the output line with that number. A multiplexer takes many data inputs and uses the number on its select lines to let exactly one of them through.",
        remember=["Decoder: **n inputs, 2ⁿ outputs**, exactly one is 1. Used to pick a memory location from an address.",
                  "MUX: **n data inputs, log₂ n select lines, one output**. It passes on the chosen input, whether that is 0 or 1.",
                  "Read the bits as a number, first bit = high bit, and count from 0: 110 is line 6, 101 is input I₅."],
        trap="Saying a MUX output is 1 because an input was chosen. The output copies the chosen input, so it can also be 0.",
        check=("A decoder has 4 inputs and gets 1001. How many outputs does it have, and which one is 1? How many select lines does a 16-to-1 MUX need?",
               "2⁴ = **16 outputs**. 1001₂ = 8 + 1 = 9, so **output 9** is 1. The MUX needs log₂ 16 = **4 select lines**."))
V.save()
