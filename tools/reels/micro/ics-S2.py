from dsl import *
V = Video("ics-S2", topic="S2", title="The seven levels of a computer", next="Next: the von Neumann model", poster=8)
def many(f, *ev): return [(f, e) for e in ev]
def wire(id, pts, c="dim"): return add(id, "line", pts=pts, color=c, width=10)
NAMES = {6: "User", 5: "High-level language", 4: "Assembly language", 3: "System software", 2: "Machine (ISA)", 1: "Control", 0: "Digital logic"}
COL = {6: 0, 5: 1, 4: 1, 3: 3, 2: 2, 1: 2, 0: 4}
def ly(n): return 245 + 86 * (6 - n)
def bar(n, x=110): return add(f"L{n}", "box", x=x + 100, y=ly(n), w=570, h=76, value=NAMES[n], size=46, color=COL[n])
def num(n, x=110): return add(f"N{n}", "text", text=str(n), x=x + 45, y=ly(n) + 56, size=60, align="center", color=COL[n])
def level(f, n): return [(f, bar(n)), (f, num(n))]
def down(f, n): return (f, move("click", x=845, y=ly(n) + 38))
PX = 1280                                             # centre of the picture on the right

# ---- hook
V.line("You click Save. In the end, that's just current running through tiny circuits. How does a click get down there?",
       r"You click *Save*. How does the click reach the *circuits*?",
       (.02, add("app", "icon", name="app-window", x=960, y=390, size=270, color=0)), (.08, add("mp", "icon", name="mouse-pointer-click", x=1010, y=430, size=110, color="yellow", over=True)), (.45, add("cb", "icon", name="circuit-board", x=960, y=750, size=200, color=4)), (.75, add("ar", "arrow", **{"from": [960, 545], "to": [960, 635]}, color="cyan", width=9)), (.05, pip("wave")), (.85, pip("think")),
       head=("The question", "From a click to the circuits"))
V.line("In seven steps, like floors in a building. Each floor gives orders to the floor below, and doesn't care how they're carried out.",
       r"Seven *levels*. Each gives orders to the level *below*.",
       (0, clear()), *[(.08 + .04 * i, add(f"e{n}", "shape", kind="rect", x=960, y=ly(n) + 38, w=570, h=76, rad=12, color=COL[n])) for i, n in enumerate(range(6, -1, -1))], (.45, add("click", "shape", kind="circle", r=20, x=960, y=ly(6) + 38, color="yellow", fill=1, over=True)), *[(.5 + .07 * i, move("click", x=960, y=ly(n) + 38)) for i, n in enumerate(range(5, -1, -1))])

# ---- the way down
V.line("Top floor, level six: the user. That's you, with your app and its buttons.",
       r"*Level 6, User*: you, the app, the Save button.",
       (0, clear()), *level(.12, 6), (.2, add("click", "icon", name="mouse-pointer-click", x=845, y=ly(6) + 38, size=74, color="yellow")), (.45, add("p", "icon", name="app-window", x=PX, y=500, size=300, color=0)), (.75, add("pb", "text", text="Save", x=PX, y=560, size=60, align="center", over=True, color="yellow")),
       head=("The way down", "One click, seven levels"))
V.line("The button needs a program behind it. That's level five, the high-level language, like C or Java.",
       r"*Level 5, High-level language*: the program, in C or Java.",
       (.1, rm("p", "pb")), *level(.4, 5), down(.42, 5), (.6, add("p", "code", lines=["if (saveClicked)", "    save(document);"], x=960, y=480, size=60)))
V.line("But the processor doesn't speak C. So the program is translated into short, simple commands. That's level four, assembly language.",
       r"*Level 4, Assembly language*: short commands for the processor.",
       (.3, rm("p")), (.42, add("p", "code", lines=["LOAD  R1, 40", "ADD   R1, 1", "STORE R1, 41"], x=1040, y=440, size=66)), *level(.75, 4), down(.77, 4))
V.line("But many programs want the disk and the memory. Somebody has to share them out and protect them. Level three, system software: the operating system.",
       r"*Level 3, System software*: the *operating system* shares and protects.",
       (.03, rm("p")), *many(.06, add("p1", "icon", name="hard-drive", x=1140, y=600, size=190, color="ink"), add("p2", "icon", name="memory-stick", x=1430, y=600, size=190, color="ink")), (.45, add("p3", "icon", name="shield-check", x=1285, y=360, size=200, color=3)), *level(.72, 3), down(.74, 3))
V.line("Now the commands reach the processor, as zeros and ones. Level two, the machine level: all the instructions this processor understands.",
       r"*Level 2, Machine (ISA)*: the instructions this processor understands.",
       (.03, rm("p1", "p2", "p3")), (.25, add("p", "tiles", cells=list("1011"), bits=True, x=1070, y=380, cell=105)), (.32, add("pp", "tiles", cells=list("0010"), bits=True, x=1070, y=520, cell=105)), *level(.5, 2), down(.52, 2))
V.line("Who carries them out? Level one, control. The control unit decodes each instruction and sends signals to the right parts.",
       r"*Level 1, Control*: decodes instructions, sends signals.",
       (.03, rm("p", "pp")), *level(.2, 1), down(.22, 1), (.4, add("p", "box", x=1110, y=300, w=360, h=130, value="control unit", size=54, color=2)), *[(.72 + .06 * i, add(f"s{i}", "arrow", **{"from": [1290, 440], "to": [1050 + 240 * i, 600]}, color="yellow", width=9)) for i in range(3)], *[(.74 + .06 * i, add(f"q{i}", "box", x=950 + 240 * i, y=615, w=200, h=110, value=t, size=42, color=0)) for i, t in enumerate(["ALU", "registers", "memory"])])
V.line("And the signals run through gates and wires. That's level zero, digital logic. Here the work really happens.",
       r"*Level 0, Digital logic*: gates and wires do the *real work*.",
       (.03, rm("p", "s0", "s1", "s2", "q0", "q1", "q2")), *many(.1, add("g1", "gate", kind="and", x=1140, y=400, w=200, color=0), add("g2", "gate", kind="xor", x=1140, y=640, w=200, color=1), add("g3", "gate", kind="or", x=1460, y=520, w=200, color=3), wire("a", [[1243, 400], [1310, 400], [1310, 482], [1375, 482]]), wire("b", [[1243, 640], [1310, 640], [1310, 558], [1375, 558]])),
       *level(.45, 0), down(.47, 0), (.6, set_("a", color="yellow")), (.7, set_("g3", out="1")), (.9, pip("nod")), gap=1)

# ---- virtual machine
V.line("Now the exam word. Each level is a virtual machine. It acts like a machine with its own instructions.",
       r"Each level is a *virtual machine* with its own instructions.",
       (0, rm("g1", "g2", "g3", "a", "b", "click")), (.3, add("vm", "text", text="virtual machine", x=PX, y=330, size=76, align="center", color="cyan")), (.75, hl("L5", dur=1)), (.7, add("v1", "code", lines=["save(document);"], x=990, y=480, size=62)),
       head=("Virtual machine", "Use the level below, hide it", 1))
V.line("On level five, you just write: save. You don't see the gates. The level uses everything below, and hides it.",
       r"It *uses* the levels below and *hides* their details.",
       (.05, hl("v1", dur=2)), *[(.42, set_(f"L{n}", fade=.2)) for n in range(5)], *[(.42, set_(f"N{n}", fade=.2)) for n in range(5)], (.62, add("v2", "text", text="uses what is below", x=PX, y=620, size=64, align="center")), (.88, add("v3", "text", text="hides the details", x=PX, y=720, size=64, align="center")), gap=.8)
V.line("Only level zero is real hardware doing the work.",
       r"Only *level 0* is real hardware at work.",
       (.1, set_("L0", fade=1)), (.1, set_("N0", fade=1)), (.3, hl("L0", dur=2)))

# ---- control unit, two ways
V.line("One detail about level one. You can build it in two ways. Hardwired means fixed circuits: fast, but hard to change.",
       r"*Hardwired* control: fixed circuits. Fast, hard to change.",
       (0, clear()), (.45, add("h", "box", x=200, y=300, w=640, h=130, value="hardwired", size=72, color=2)), (.6, add("hi", "icon", name="circuit-board", x=520, y=550, size=170, color=2)), (.75, add("h1", "text", text="fast", x=520, y=730, size=64, align="center", color=3)), (.88, add("h2", "text", text="hard to change", x=520, y=820, size=64, align="center", color=4)),
       head=("Level 1", "Two ways to build control", 2))
V.line("Microprogrammed means a small stored program does the job: easy to change, but slower.",
       r"*Microprogrammed*: a small stored program. Flexible, slower.",
       (.05, add("m", "box", x=960, y=300, w=640, h=130, value="microprogrammed", size=66, color=1)), (.35, add("mi", "icon", name="file-code", x=1280, y=550, size=170, color=1)), (.68, add("m1", "text", text="easy to change", x=1280, y=730, size=64, align="center", color=3)), (.88, add("m2", "text", text="slower", x=1280, y=820, size=64, align="center", color=4)), gap=.9)

# ---- exam
V.line("Exam question: at which level? The operating system is system software: level three. Java, level five. Gates, level zero.",
       r"OS: *3*. Java: *5*. Gates: *0*.",
       (0, clear()), *[e for n in range(7) for e in many(.02, bar(n), num(n))], (.28, add("x1", "text", text="operating system: 3", x=930, y=360, size=64)), (.45, hl("L3", dur=1.2)), (.62, add("x2", "text", text="Java: 5", x=930, y=480, size=64)), (.64, hl("L5", dur=1.2)), (.84, add("x3", "text", text="gates and wires: 0", x=930, y=600, size=64)), (.86, hl("L0", dur=1.2)),
       head=("In the exam", "At which level?", 3))
V.line("The trap is to put the operating system near the top. The app and the languages are all above it.",
       r"The trap: the *OS* is level 3, *below* the languages.",
       (.1, hl("x1", dur=1.5, color=4)), (.15, pip("worried")), (.2, hl("L3", dur=1.5)), (.55, hl("L6", dur=1.2)), (.7, hl("L5", dur=1.2)), (.75, hl("L4", dur=1.2)))
V.line("For the order, from the top: Users Hate All Slow Machines, Complain Daily.",
       r"*U*sers *H*ate *A*ll *S*low *M*achines, *C*omplain *D*aily",
       (0, rm("x1", "x2", "x3")), *[(.35 + .08 * i, add(f"k{i}", "text", text=t, x=930, y=ly(6 - i) + 56, size=56, color=COL[6 - i])) for i, t in enumerate(["Users", "Hate", "All", "Slow", "Machines,", "Complain", "Daily"])], *[(.36 + .08 * i, hl(f"L{6 - i}", dur=.6)) for i in range(7)])
V.line("And the idea behind it: each level uses the one below, and hides how it works.",
       r"Each level *uses* the one below and *hides* how it works.",
       (.3, hl("L4", dur=1.5)), (.45, hl("L3", dur=1.5)), (.8, pip("cheer")))

V.notes(understand="A computer is a stack of seven levels. You give an order at the top, each level passes it on to the one below in simpler steps, and at the bottom the gates do the real work.",
        remember=["6 User, 5 High-level language, 4 Assembly language, 3 System software (OS), 2 Machine (ISA, instruction set architecture), 1 Control, 0 Digital logic.",
                  "**Virtual machine**: each level acts like a machine with its own instructions, uses the levels below and hides their details.",
                  "Control unit: **hardwired** = fast, hard to change. **Microprogrammed** = flexible, slower."],
        trap="Putting the operating system at the top or above assembly. System software is level 3, below the languages.",
        check=("At which level do these live: a C++ program, a NAND gate, the control unit, the set of machine instructions of a processor? What does level 4 hide from level 5?",
               "C++ program: **5**. NAND gate: **0**. Control unit: **1**. Machine instructions (ISA): **2**. Level 4 hides the details below: someone who writes C++ doesn't need to know the assembly commands, the machine code or the gates."))
V.save()
