from dsl import *
V = Video("ics-S1", topic="S1", title="Organisation vs architecture", next="Next: the level hierarchy", poster=7)
LX, RX = 520, 1400
def panels(f=0): return [(f, add("L", "shape", kind="rect", w=800, h=490, x=LX, y=497, color=0)), (f + .02, add("R", "shape", kind="rect", w=800, h=490, x=RX, y=497, color=2))]
def head(id, t, x, c): return add(id, "text", text=t, x=x, y=335, size=64, align="center", color=c)
def item(id, t, x, y, **k): return add(id, "box", x=x - 330, y=y, w=660, h=100, value=t, size=54, **k)

# ---- hook
V.line("A likely exam question: what's the difference between computer organisation and computer architecture? They sound alike. A car makes it easy.",
       r"*Architecture* or *organisation*? A car makes it easy.",
       (.02, pip("wave")), (0, add("a", "text", text="architecture", x=430, y=470, size=96, align="center", color=0)), (.12, add("o", "text", text="organisation", x=1490, y=470, size=96, align="center", color=2)), (.3, hl("o", dur=1.2)), (.45, hl("a", dur=1.2)), (.68, pip("think")), (.8, add("car", "icon", name="car", x=960, y=600, size=330, color="cyan")),
       head=("The question", "Two words that sound alike"))

# ---- the car
V.line("A driver uses the steering wheel and the pedals. That's all you need to know to drive.",
       r"What the driver *sees and uses*: wheel, pedals",
       (0, clear()), (.02, panels()[0][1]), (.05, head("Lh", "what the driver uses", LX, 0)), (.3, add("w", "shape", kind="ellipse", r=108, x=340, y=525, color="ink", fill=.04)), (.32, add("w1", "shape", kind="ellipse", r=30, x=340, y=525, color="ink", fill=.25, over=True)), *[(.34, add(f"w{i+2}", "line", pts=q, color="ink", width=12, over=True)) for i, q in enumerate(([[235, 525], [310, 525]], [[370, 525], [445, 525]], [[340, 555], [340, 630]]))], (.36, add("wl", "text", text="steering wheel", x=340, y=699, size=46, align="center", color="dim")), (.5, add("p1", "box", x=590, y=440, w=70, h=170, color=0)), (.52, add("p2", "box", x=710, y=440, w=70, h=170, color=0)), (.55, add("pl", "text", text="pedals", x=685, y=699, size=46, align="center", color="dim")), (.8, hl("w", dur=1)), (.8, pip("nod")),
       head=("The idea", "Outside and inside"))
V.line("Under the hood sits the engine. It does the real work, and the driver never touches it.",
       r"Under the hood: *how it really works*",
       (.05, panels()[1][1]), (.08, head("Rh", "under the hood", RX, 2)), (.3, add("e", "icon", name="cog", x=RX, y=530, size=240)), (.35, add("el", "text", text="petrol engine", x=RX, y=712, size=50, align="center")), (.6, hl("R", dur=1.8)))
V.line("Now swap the petrol engine for an electric one. The wheel and the pedals stay, so you drive exactly as before.",
       r"New engine inside, *same wheel and pedals* outside",
       (.15, rm("e", "el")), (.32, add("e2", "icon", name="zap", x=RX, y=530, size=240, color="yellow")), (.36, add("el2", "text", text="electric engine", x=RX, y=712, size=50, align="center")), (.58, hl("w", dur=1.5)), (.64, hl("p1", dur=1.5)), (.66, hl("p2", dur=1.5)), (.9, pip("wow")), gap=.9)

# ---- the computer
V.line("In a computer, the driver is the programmer. Everything the programmer sees is the architecture.",
       r"*Architecture*: what the *programmer* sees",
       (0, clear("L", "R")), (.1, head("Lh", "what the programmer sees", LX, 0)), (.1, head("Rh", "?", RX, 2)), (.75, set_("Lh", text="Architecture", color=0)), (.8, hl("L", dur=1.8)),
       head=("In a computer", "The driver is the programmer"))
V.line("First, the instruction set: all the commands this machine understands. Then how many bits a number has, and how memory is addressed.",
       r"*Instruction set*, number of bits for data, addressing",
       (.06, item("i1", "instruction set", LX, 385, color=0)), (.58, item("i2", "bits for data", LX, 505, color=0)), (.82, item("i3", "addressing", LX, 625, color=0)))
V.line("How the hardware does it is the organisation: control signals, and the kind of memory chips. The programmer doesn't see any of that.",
       r"*Organisation*: how the *hardware* does it, invisible to the programmer",
       (.05, hl("R", dur=1.6)), (.2, set_("Rh", text="Organisation", color=2)), (.36, item("j1", "control signals", RX, 385, color=2)), (.52, item("j2", "kind of memory", RX, 505, color=2)), (.85, pip("nod")), gap=.9)
V.line("Take one command: multiply. That the command exists is architecture. One chip has a special circuit for it, another just adds again and again. That's organisation.",
       r"The command *exists*: architecture. *How* it is done: organisation",
       (0, clear("L", "R", "Lh", "Rh")), (.1, add("m", "text", text="4 × 3", x=LX, y=590, size=150, align="center")), (.28, hl("Lh", dur=1.5)), (.48, add("c1", "icon", name="cpu", x=1230, y=510, size=190, color=2, label="circuit", ls=48)), (.68, add("c2", "text", text="3+3+3+3", x=1590, y=530, size=72, align="center", color=2)), (.72, add("c3", "text", text="adding", x=1590, y=650, size=48, align="center", color="dim")), (.92, hl("Rh", dur=1.5)),
       gap=1)

# ---- equivalence
V.line("And a program could do that adding too. Whatever hardware can do, software can do, and the other way round.",
       r"What hardware can do, *software* can do, and vice versa",
       (0, clear()), (.1, add("S", "box", x=200, y=350, w=560, h=250, value="software: a loop that adds", size=62, color=1)), (.42, add("H", "box", x=1160, y=350, w=560, h=250, value="hardware: a circuit", size=62, color=2)), (.6, add("x1", "arrow", **{"from": [785, 430], "to": [1135, 430]}, width=9)), (.82, add("x2", "arrow", **{"from": [1135, 520], "to": [785, 520]}, width=9)),
       head=("A principle", "Hardware and software can swap"))
V.line("That's the equivalence of hardware and software. You choose: hardware is faster, software is cheaper to change.",
       r"*Equivalence of hardware and software*: choose by speed, cost, flexibility",
       (.45, pip("nod")), (.6, add("ht", "text", text="faster", x=1440, y=700, size=68, align="center", color=2)), (.82, add("st", "text", text="easier to change", x=480, y=700, size=68, align="center", color=1)), gap=.9)

# ---- clock
V.line("One small calculation belongs here. A clock ticks inside the computer, and the frequency says how many ticks fit in one second.",
       r"*Frequency*: clock ticks per second (Hz)",
       (0, clear()), (.25, add("k", "wave", bits="0101010101", cellw=130, h=120, x=310, y=330, label="clock", n=1, grid=False)), *[(.28 + .06 * i, set_("k", n=i + 2)) for i in range(9)], (.85, hl("k", cells=[1, 2], dur=1.5)),
       head=("Calculation", "How long is one tick?"))
assert 1 / 4 == .25 and 1 / 1.6 == .625
V.line("Four gigahertz is four billion ticks per second. So one tick takes one second, divided by four billion.",
       r"Cycle time = 1 / frequency",
       (.35, add("br", "line", pts=[[440, 480], [440, 500], [700, 500], [700, 480]], color=2, width=6)), (.4, add("brt", "text", text="1 cycle", x=570, y=560, size=50, align="center", color=2)), (.55, add("s", "tex", tex=r"T=\frac{1}{f}=\frac{1}{4\times 10^{9}}\ \text{s}", x=900, y=720, size=92, align="center")))
V.line("One divided by four is zero point two five. And a billionth of a second is a nanosecond. So: zero point two five nanoseconds.",
       r"$\frac{1}{4\times10^9}$ s $=0.25\times10^{-9}$ s $=$ *0.25 ns*",
       (.2, set_("s", tex=r"T=0.25\times 10^{-9}\ \text{s}")), (.72, set_("s", tex=r"T=0.25\times 10^{-9}\ \text{s}=\color{green}{0.25\ \text{ns}}")), (.95, pip("nod")), gap=1)
V.line("Careful with giga. For speeds it's ten to the nine. For memory, it's two to the thirty, a bit more.",
       r"*Giga*: $10^9$ for speed, $2^{30}$ for memory",
       (0, clear()), (.05, add("t", "table", rows=[["", "speeds, disks", "memory"], ["Kilo", r"$10^3$", r"$2^{10}$"], ["Mega", r"$10^6$", r"$2^{20}$"], ["Giga", r"$10^9$", r"$2^{30}$"]], x=360, y=300, size=68, rowh=116, colw=[360, 420, 420])), (.4, hl("t", row=3, col=1, dur=1.6)), (.72, hl("t", row=3, col=2, dur=1.6)), (.1, pip("worried")), head=("Watch out", "Two kinds of giga", 4), gap=.8)

# ---- takeaway
V.line("So, architecture is what the programmer sees. Organisation is how it works inside. Give one example of each, and you have the full answer.",
       r"Architecture: *what you see*. Organisation: *how it works inside*",
       (0, clear()), *panels(.02), (.08, head("Lh", "Architecture", LX, 0)), (.18, add("a", "text", text="what you see", x=LX, y=500, size=72, align="center")), (.38, head("Rh", "Organisation", RX, 2)), (.45, add("b", "text", text="how it works inside", x=RX, y=500, size=72, align="center")), (.72, item("i1", "e.g. instruction set", LX, 580, color=0)), (.76, item("j1", "e.g. control signals", RX, 580, color=2)), (.95, pip("cheer")),
       head=("Remember", "Seen, or hidden inside", 3))

V.notes(understand="Architecture is the machine as the programmer sees it (like wheel and pedals). Organisation is how the hardware makes that work (like the engine). Two computers can share one architecture and have a different organisation.",
        remember=["Architecture: instruction set, number of bits for data, addressing. Organisation: control signals, memory technology.",
                  "Equivalence of hardware and software: anything one can do, the other can do too. The choice depends on speed, cost and flexibility.",
                  "Cycle time = 1 / frequency. 1 GHz → 1 ns, 4 GHz → 0.25 ns."],
        trap="Swapping the two words. Ask: does the programmer have to know it? Yes = architecture, no = organisation.",
        check=("Architecture or organisation: (a) the machine has a divide instruction, (b) the main memory uses a new kind of chip? And how long is one cycle of a 1.6 GHz processor?",
               "(a) **Architecture**: the programmer can use it. (b) **Organisation**: the programmer does not see it. Cycle time = 1 / (1.6 × 10⁹) s = 0.625 × 10⁻⁹ s = **0.625 ns**."))
V.save()
