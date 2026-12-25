from dsl import *
V = Video("ics-S3", topic="S3", title="The von Neumann model", next="Next: bits and bytes", poster=12)

# memory table: x 1150-1610, header + 6 rows of 84 from y 262. Row r has its centre at 262+84*(r+.5)
MX, MY, RH = 1150, 262, 84
def rowy(r): return MY + RH * (r + .5)
def packet(id, v, r, w=250, **k): return add(id, "box", x=1445 - w / 2, y=rowy(r) - 35, w=w, h=70, value=v, size=42, over=True, **k)
def on_path(id, w=250): return move(id, x=955 - w / 2, y=437)
WIRE = dict(width=22)

# ---- hook
V.line("Your laptop plays music, then it runs a game. Nobody rewires it in between. Why does that work?",
       r"Music, then a game. *Nobody rewires* the laptop. Why not?",
       (0, add("lap", "icon", name="laptop", x=960, y=560, size=560, color="dim")), (.08, add("mu", "icon", name="music", x=960, y=500, size=190, color=1, over=True)),
       (.35, rm("mu")), (.42, add("ga", "icon", name="gamepad-2", x=960, y=500, size=210, color=3, over=True)), (.05, pip("wave")), (.85, pip("think")),
       head=("The question", "New program, same machine"))
SX = [420, 690, 960, 1230, 1500]
def cable(i, a, b, c): return add(f"c{i}", "line", pts=[[SX[a], 400], [SX[b], 700]], color=c, width=12, over=True)
V.line("On ENIAC, an early computer, every new program meant moving plugs and wires. That took days.",
       r"On *ENIAC*, a new program meant moving *plugs and wires*: days of work.",
       (0, clear()), *[(.02, add(f"t{i}", "shape", kind="circle", r=34, x=x, y=366, color="dim", fill=.2)) for i, x in enumerate(SX)],
       *[(.02, add(f"b{i}", "shape", kind="circle", r=34, x=x, y=734, color="dim", fill=.2)) for i, x in enumerate(SX)],
       (.1, cable(0, 0, 1, 2)), (.14, cable(1, 1, 3, 0)), (.18, cable(2, 3, 2, 1)), (.22, cable(3, 4, 4, 3)),
       (.55, rm("c0", "c1")), (.62, cable(4, 0, 3, 2)), (.68, cable(5, 1, 0, 0)), (.76, rm("c2")), (.82, cable(6, 3, 1, 1)), (.85, pip("worried", say="days")))
V.line("The fix: write the program down as instructions, and keep them in memory, right next to the data.",
       r"The fix: keep the *program in memory*, next to the *data*.",
       (0, clear()), (.1, add("pr", "box", x=110, y=480, w=420, h=150, value="program", color=1, size=72)), (.1, add("da", "box", x=1390, y=480, w=420, h=150, value="data", color=2, size=72)),
       (.45, add("me", "shape", kind="rect", x=960, y=560, w=620, h=560, color=0)), (.45, add("mel", "text", text="memory", x=960, y=345, size=60, align="center", color=0)),
       (.55, move("pr", x=750, y=385)), (.75, move("da", x=750, y=605)), (.9, pip("nod")))
V.line("That's a stored-program computer, or von Neumann machine. New program? Just load other instructions.",
       r"*Stored program* = *von Neumann machine*. New program: load other instructions.",
       (.1, hl("me", dur=2)), (.6, set_("pr", value="program 2", color=3)), (.75, hl("pr", dur=1.5)), gap=.9)

# ---- parts
V.line("It has three parts. Main memory is a column of numbered boxes. Three hold instructions here, and two hold data.",
       r"*Main memory*: numbered boxes. Some hold instructions, some hold data.",
       (0, clear()), (.02, add("cpu", "shape", kind="rect", x=425, y=556, w=670, h=588, color=0)), (.03, add("cl", "text", text="CPU", x=120, y=326, size=56, align="left", color=0)), (.08, add("io", "box", x=850, y=690, w=250, h=140, value="", label="input/output", color="dim")), (.08, add("wio", "line", pts=[[760, 760], [850, 760]], color="dim", width=8)),
       (.18, add("mem", "table", x=MX, y=MY, rowh=RH, colw=[130, 330], size=44, vline=1, n=1,
                               rows=[["box", "main memory"], ["10", "ADD 13, 14"], ["11", "STORE 15"], ["12", "STOP"], ["13", "6"], ["14", "3"], ["15", ""]])),
       (.4, set_("mem", n=7)), (.62, set_("mem", mark=[[1, 1], [2, 1], [3, 1]], color=1)), (.64, add("lp", "text", text="program", x=1632, y=rowy(2) + 14, size=44, align="left", color=1)),
       (.82, set_("mem", mark=[[4, 1], [5, 1]], color=2)), (.84, add("ld", "text", text="data", x=1632, y=rowy(5) + 14, size=44, align="left", color=2)),
       head=("The parts", "Three systems, one path"))
V.line("The CPU does the work. Its control unit gives the orders, its ALU calculates, and its registers hold a few values.",
       r"*CPU*: control unit (orders), *ALU* (calculates), *registers* (hold a few values).",
       (.04, hl("cpu", dur=2)), (.25, add("cu", "box", x=120, y=395, w=610, h=100, value="", label="control unit", size=50, color=1)),
       (.5, add("alu", "box", x=120, y=725, w=610, h=100, value="", label="ALU: arithmetic logic unit", size=56, color=3)),
       (.72, add("r1", "box", x=440, y=560, w=130, h=95, value="", label="registers", size=54, color=0)), (.76, add("r2", "box", x=600, y=560, w=130, h=95, value="", size=54, color=0)))
V.line("Input and output is the link to you: keyboard, screen, disk.",
       r"*Input/output*: keyboard, screen, disk.",
       (.03, hl("io", dur=2)), (.55, add("k1", "icon", name="keyboard", x=912, y=760, size=92, over=True)), (.75, add("k2", "icon", name="monitor", x=1038, y=760, size=92, over=True)))
V.line("And between CPU and memory there is one single path. Keep an eye on it.",
       r"Between CPU and memory: *one single path*.",
       (.3, add("path", "line", pts=[[762, 472], [1148, 472]], color="yellow", **WIRE)), (.5, add("pl", "text", text="one path", x=955, y=440, size=52, align="center", color="yellow")), (.7, hl("path", dur=2)), (.6, pip("point", look=[955, 472])), gap=.9)

# ---- the cycle
V.line("Where does the CPU start? One register, the program counter, holds the address, the box number, of the next instruction: ten.",
       r"The *program counter* holds the *address* of the next instruction.",
       (.28, add("pc", "box", x=120, y=560, w=290, h=95, value="", label="program counter", size=56, color="cyan")), (.9, set_("pc", value="10")), (.92, hl("mem", row=1, dur=1.6)), (.05, pip("think")),
       head=("The cycle", "Fetch, decode, execute"))
V.line("Step one, fetch. The instruction in box ten travels to the control unit. The counter moves on to eleven.",
       r"*1 Fetch* the instruction from box 10. The counter moves on to 11.",
       (.03, add("st", "text", text="1 fetch", x=955, y=326, size=60, align="center", color="cyan")), (.12, hl("mem", row=1, dur=2)), (.2, packet("p1", "ADD 13, 14", 1, color=1)), (.36, on_path("p1")), (.4, add("tr", "text", text="trips: 1", x=955, y=570, size=56, align="center", color="ink")), (.52, move("p1", x=300, y=410)),
       (.66, rm("p1")), (.66, set_("cu", value="ADD 13, 14")), (.9, set_("pc", value="11")), (.92, hl("pc", dur=1.5)))
V.line("Step two, decode. The control unit works out what it means: add the values from box thirteen and box fourteen.",
       r"*2 Decode*: add the values from box 13 and box 14.",
       (.05, set_("st", text="2 decode")), (.15, hl("cu", dur=2.5)), (.7, hl("mem", row=4, dur=1.6)), (.85, hl("mem", row=5, dur=1.6)))
V.line("Step three, fetch the operands, the values it needs. The six comes over. Then the three.",
       r"*3 Fetch the operands* (the values it needs) into registers.",
       (.05, set_("st", text="3 operands")), (.4, packet("p2", "6", 4, w=110, color=2)), (.5, on_path("p2", 110)), (.52, set_("tr", text="trips: 2")), (.62, move("p2", x=450, y=572)), (.7, rm("p2")), (.7, set_("r1", value="6")),
       (.72, packet("p3", "3", 5, w=110, color=2)), (.8, on_path("p3", 110)), (.82, set_("tr", text="trips: 3")), (.89, move("p3", x=610, y=572)), (.97, rm("p3")), (.97, set_("r2", value="3")), gap=1)
V.line("Step four, execute. The ALU adds them. Nine goes into a register.",
       r"*4 Execute*: the ALU calculates $6+3=9$.",
       (.05, set_("st", text="4 execute")), (.4, set_("alu", value="6 + 3 = 9")), (.45, hl("alu", dur=2)), (.8, set_("r1", value="9")), (.82, set_("r2", value="")), (.9, pip("nod")), gap=1)
V.line("Then it starts again. The counter says eleven, so fetch that one: store in box fifteen.",
       r"Again: the counter says 11, so fetch *STORE 15*.",
       (.02, set_("alu", value="")), (.03, set_("st", text="1 fetch")), (.25, hl("pc", dur=1.5)), (.42, packet("p4", "STORE 15", 2, color=1)), (.52, on_path("p4")), (.56, set_("tr", text="trips: 4")), (.68, move("p4", x=300, y=410)), (.8, rm("p4")), (.8, set_("cu", value="STORE 15")), (.9, set_("pc", value="12")))
V.line("So the nine goes back to memory. One instruction after another: that's sequential.",
       r"9 goes back to memory. *Sequential*: one instruction after another.",
       (.03, set_("st", text="4 execute")), (.05, add("p5", "box", x=450, y=572, w=110, h=70, value="9", size=42, color=2, over=True)), (.14, on_path("p5", 110)), (.18, set_("tr", text="trips: 5")), (.28, move("p5", x=1390, y=rowy(6) - 35)), (.4, rm("p5")), (.4, set_("mem", cell=[6, 1], val="9")),
       (.6, hl("mem", row=1, dur=.9)), (.75, hl("mem", row=2, dur=.9)), (.9, hl("mem", row=3, dur=.9)), gap=.9)

# ---- the bottleneck
V.line("Now count. One little addition, and five trips over the same path.",
       r"One small addition: *5 trips* over the same path.",
       (.15, hl("tr", dur=2.5)), (.6, set_("path", color=4)), (0, rm("st")), (.6, set_("tr", color=4)), (.8, pip("worried", say="5 !")),
       head=("The bottleneck", "One narrow door", 4))
FOOD = [("carrot", 1220, 420), ("egg", 1400, 420), ("fish", 1220, 600), ("milk", 1400, 600)]
V.line("Picture a fast cook whose storeroom has one narrow door. The cook mostly waits for things to come through.",
       r"A fast cook, a storeroom, *one narrow door*. The cook mostly waits.",
       (0, clear()), (.12, add("ck", "icon", name="chef-hat", x=300, y=480, size=260, color=0)), (.14, add("ckl", "text", align="center", text="fast cook", x=300, y=720, size=60, color=0)),
       (.28, add("sr", "shape", kind="rect", x=1340, y=510, w=560, h=430, color=2)), (.3, add("srl", "text", align="center", text="storeroom", x=1340, y=800, size=60, color=2)),
       *[(.3, add(f"f{i}", "icon", name=n, x=x + 30, y=y, size=130, over=True)) for i, (n, x, y) in enumerate(FOOD)],
       (.44, add("w1", "line", pts=[[860, 260], [860, 440]], color="ink", width=18)), (.44, add("w2", "line", pts=[[860, 600], [860, 760]], color="ink", width=18)), (.47, add("dl", "text", align="center", text="narrow door", x=860, y=830, size=56, color="yellow")),
       (.62, move("f0", x=860, y=520)), (.74, move("f0", x=560, y=520)), (.84, move("f2", x=860, y=520)), (.95, move("f2", x=560, y=670)))
V.line("That's the von Neumann bottleneck. The one path between CPU and memory limits the speed.",
       r"*Von Neumann bottleneck*: the one CPU-memory path limits the speed.",
       (.1, hl("w1", dur=2)), (.1, hl("w2", dur=2)), (.4, set_("dl", text="one path")), (.55, set_("ckl", text="CPU")), (.68, set_("srl", text="memory")), (.7, pip("point", look=[860, 520])), gap=.9)
V.line("A faster cook doesn't help. A small shelf next to the cook does. In a computer, that's the cache.",
       r"A faster cook doesn't help. A small shelf nearby does: the *cache*.",
       (.05, hl("ck", dur=1.2)), (.35, add("sh", "shape", kind="rect", x=560, y=590, w=200, h=330, color=3)), (.88, add("shl", "text", align="center", text="cache", x=560, y=400, size=56, color=3)), (.9, hl("sh", dur=1.5)), (.92, pip("nod")), gap=.9)

# ---- exam
V.line("One trap. The program counter doesn't hold the instruction. It holds the address of the next one.",
       r"The *program counter* holds the *address*, not the instruction.",
       (0, clear()), (.12, add("x1", "box", x=260, y=460, w=560, h=190, value="ADD 13, 14", label="program counter", size=80, color=4, ls=46)), (.42, cross("x1")), (.4, pip("worried")),
       (.6, add("x2", "box", x=1040, y=460, w=560, h=190, value="10", label="program counter", size=100, color=3, ls=46)), (.8, add("x2m", "mark", kind="yes", x=1320, y=740, size=100)),
       head=("In the exam", "Address, not instruction", 4))
def point(i, t, f): return [(f, add(f"n{i}", "text", text=str(i), x=230, y=340 + 145 * (i - 1), size=84, color="cyan")), (f + .04, add(f"l{i}", "text", text=t, x=320, y=336 + 145 * (i - 1), size=64, align="left"))]
V.line("If they ask for the characteristics, write four things. Three systems: CPU, main memory, input and output.",
       r"Characteristics: *three systems*: CPU, main memory, I/O.",
       (0, clear()), *point(1, "three systems: CPU, main memory, I/O", .5), head=("In the exam", "Four things to write", 3))
V.line("Program and data in the same memory. Instructions run one after another.",
       r"*Same memory* for program and data. *Sequential* instructions.",
       *point(2, "program and data in the same memory", .02), *point(3, "one instruction after another: sequential", .55))
V.line("And one path between CPU and memory: that's the bottleneck.",
       r"*One path* between CPU and memory: the *bottleneck*.",
       *point(4, "one path to memory: the bottleneck", .05), (.7, hl("l4", dur=1.5)), (.7, pip("cheer")))

V.notes(understand="A von Neumann computer keeps its program in the same memory as its data. The CPU takes the instructions out one by one, and everything has to cross the one path between CPU and memory.",
        remember=["Four characteristics: **three systems** (CPU, main memory, I/O), **program and data in the same memory**, **sequential** instructions, **one path** between CPU and memory (the bottleneck).",
                  "The cycle: **fetch** the instruction (program counter), **decode** it, **fetch the operands** into registers, **execute** it in the ALU and store the result.",
                  "A **cache**, a small fast memory next to the CPU, eases the bottleneck. A faster CPU does not."],
        trap="Saying the program counter holds the instruction. It holds the **address** of the next instruction, for example 10, not ADD 13, 14.",
        check=("Box 20 holds SUB 22, 23 (box 22 minus box 23), box 22 holds 8, box 23 holds 5, and the program counter is 20. Go through the four steps. How often is the path between CPU and memory used, if the result stays in a register?",
               "1) Fetch SUB 22, 23 from box 20; the counter becomes 21. 2) Decode: subtract box 23 from box 22. 3) Fetch the operands 8 and 5 into registers. 4) The ALU calculates 8 − 5 = **3** and puts it in a register. The path is used **3 times**: one instruction and two operands."))
V.save()
