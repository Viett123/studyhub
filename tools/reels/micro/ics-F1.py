from dsl import *
V = Video("ics-F1", topic="F1", title="Six computing disciplines", next="Next: history", poster=8)
def many(f, *ev): return [(f, e) for e in ev]
K = ["EE", "CE", "CS", "SE", "IT", "IS"]
NAME = ["Electrical Engineering", "Computer Engineering", "Computer Science", "Software Engineering", "Information Technology", "Information Systems"]
ICON = ["circuit-board", "monitor", "scan-search", "layers", "router", "target"]
WHAT = ["circuits and signals", "devices: hardware + software", "algorithms: how to solve it", "large, reliable software", "technology that keeps running", "information for business goals"]
C = [2, 2, 1, 1, 0, 3]
def sx(i): return 190 + 268 * i
TY = 660
def track(f): return many(f, add("tr", "line", pts=[[sx(0), TY], [sx(5), TY]], color="dim", width=9), *[add(f"d{i}", "shape", kind="circle", r=20, x=sx(i), y=TY, color="dim", fill=.3, over=True) for i in range(6)])
def stop(i, f0, f1, f2):                              # arrive (picture), name of the discipline, its focus
    prev = [(0, rm("ic", "nm", "wh"))] if i else []
    return prev + [(.02, add("hb", "icon", name="heart-pulse", x=sx(0), y=TY - 1, size=84, color=4, over=True)) if i == 0 else (.03, move("hb", x=sx(i), y=TY - 1)),
                   (f0, add("ic", "icon", name=ICON[i], x=430, y=415, size=250, color=C[i])), (f1, add("nm", "text", text=NAME[i], x=640, y=400, size=80, color=C[i])), (f1, add(f"k{i}", "text", text=K[i], x=sx(i), y=TY + 105, size=68, align="center", color=C[i])),
                   (f1, set_(f"d{i}", color=C[i])), (f2, add("wh", "text", text=WHAT[i], x=640, y=505, size=64))]

# ---- hook
V.line("A patient's heart beats. A screen shows it, and an alarm rings when something is wrong. Which kind of engineer built that?",
       r"Heartbeat, screen, alarm. *Who* built all this?",
       (.03, add("h", "icon", name="heart-pulse", x=430, y=530, size=300, color=4)), (.25, add("a1", "arrow", **{"from": [610, 530], "to": [780, 530]}, color="cyan", width=9)), (.27, add("m", "icon", name="monitor", x=960, y=540, size=300, color=0)), (.5, add("a2", "arrow", **{"from": [1140, 530], "to": [1310, 530]}, color="cyan", width=9)), (.52, add("b", "icon", name="bell-ring", x=1470, y=530, size=240, color="yellow")),
       (.05, pip("wave")), (.85, pip("think")), head=("The question", "Who builds a hospital's computers?"))
V.line("Not one kind, but six. Let's follow the heartbeat through the hospital, from the wire to the boss's office. Every stop is one discipline.",
       r"*Six disciplines*: follow the heartbeat from the wire to the office.",
       (0, clear()), *track(.05), (.3, add("hb", "icon", name="heart-pulse", x=sx(0), y=TY - 1, size=84, color=4, over=True)), (.45, add("l", "icon", name="circuit-board", x=sx(0), y=430, size=190, color=2)), (.6, add("r", "icon", name="building-2", x=sx(5), y=430, size=190, color=3)), *[(.5 + .07 * i, move("hb", x=sx(i), y=TY - 1)) for i in range(1, 6)])

# ---- six stops
V.line("First, a heartbeat is a tiny voltage. Somebody must build the circuit that picks it up. That's electrical engineering, E E: circuits and signals.",
       r"*EE*, Electrical Engineering: *circuits and signals*.",
       (0, rm("hb", "l", "r")), *stop(0, .3, .62, .85), head=("Six stops", "One heartbeat, six jobs"))
V.line("That circuit goes into a small computer by the bed. Computer engineering, C E, builds such devices: hardware and software together.",
       r"*CE*, Computer Engineering: builds devices, *hardware and software* together.",
       *stop(1, .2, .42, .8))
V.line("Now the device has the data. But is this heartbeat dangerous? It needs an algorithm that finds out. That's computer science, C S: finding good ways to solve problems.",
       r"*CS*, Computer Science: *algorithms*, from theory to programming.",
       *stop(2, .25, .68, .85), (.3, pip("think")))
V.line("One algorithm isn't a whole system. Thousands of patient records need a big program that must not fail. That's software engineering, S E.",
       r"*SE*, Software Engineering: *large* software, *reliable* and affordable.",
       *stop(3, .4, .82, .92))
V.line("The software needs computers and a network that work every day. Information technology, I T, sets them up and keeps them running.",
       r"*IT*, Information Technology: sets up the *technology*, keeps it running.",
       *stop(4, .2, .52, .8))
V.line("And what's it all for? The hospital wants shorter waiting times. Information systems, I S, uses the information to reach goals like that.",
       r"*IS*, Information Systems: uses *information* to reach *business goals*.",
       *stop(5, .3, .55, .8), (.95, pip("nod")), gap=.9)

# ---- the line
V.line("See the line? On the left is the hardware, on the right the organisation. The further right, the less it's about wires, and the more about people.",
       r"From *hardware* (left) to *organisation* (right).",
       (0, rm("ic", "nm", "wh", "hb")), *[(.03 + .04 * i, add(f"i{i}", "icon", name=ICON[i], x=sx(i), y=520, size=150, color=C[i])) for i in range(6)], (.28, add("hw", "text", text="hardware", x=sx(0) - 75, y=340, size=68, color=2)), (.42, add("og", "text", text="organisation", x=sx(5) + 90, y=340, size=68, align="right", color=3)), (.6, add("ax", "arrow", **{"from": [500, 320], "to": [1090, 320]}, color="cyan", width=10)),
       head=("The line", "From wires to people", 3), gap=.9)

# ---- IT vs IS
V.line("The pair that gets mixed up is I T and I S. In I T, the technology comes first. In I S, the information and the business come first.",
       r"*IT*: technology first. *IS*: information and business first.",
       (0, clear()), (.15, add("t", "box", x=150, y=280, w=720, h=170, value="Information *Technology*", size=54, color=0)), (.2, add("s", "box", x=950, y=280, w=720, h=170, value="*Information* Systems", size=54, color=3)), (.3, pip("worried")), (.42, hl("t", dur=1.5)), (.45, add("t1", "icon", name="router", x=510, y=570, size=170, color=0)), (.72, hl("s", dur=1.5)), (.75, add("s1", "icon", name="target", x=1310, y=570, size=170, color=3)),
       head=("Watch out", "IT or IS?", 4))
V.line("Setting up the hospital's network? That's I T. Planning how patient data gets from the front desk to the doctor? That's I S.",
       r"Set up the network: *IT*. Plan how the data flows: *IS*.",
       (.1, add("t2", "text", text="set up the network", x=510, y=750, size=60, align="center")), (.35, hl("t", dur=1.2)), (.5, add("s2", "text", text="plan the flow of data", x=1290, y=750, size=60, align="center")), (.9, hl("s", dur=1.2)), gap=.9)
V.line("C S and S E also look alike. C S asks: how can we solve this at all? S E asks: how do we build it big, safe, and on budget?",
       r"*CS*: how can we solve it? *SE*: how do we build it *big and reliable*?",
       (0, clear()), (.1, add("c", "box", x=150, y=280, w=720, h=170, value="Computer *Science*", size=60, color=1)), (.14, add("e", "box", x=950, y=280, w=720, h=170, value="Software *Engineering*", size=60, color=1)), (.32, add("c1", "icon", name="scan-search", x=510, y=570, size=170, color=1)), (.45, add("c2", "text", text="solve it", x=510, y=750, size=60, align="center")), (.68, add("e1", "icon", name="layers", x=1310, y=570, size=170, color=1)), (.85, add("e2", "text", text="build it big and safe", x=1290, y=750, size=60, align="center")),
       head=("Watch out", "CS or SE?", 4), gap=.9)

# ---- exam
V.line("An exam question: flight software for aircraft. Which discipline is that? Ask yourself: what's the main worry here?",
       r"*Flight software*: which discipline? Find the *main worry*.",
       (0, clear()), (.12, add("pl", "icon", name="plane", x=470, y=520, size=330, color=0)), (.45, add("q", "text", text="main worry?", x=800, y=430, size=84, color="cyan")), (.45, pip("think")),
       head=("In the exam", "Which discipline?", 3))
V.line("It's a large program, and it must never fail. So the answer is software engineering.",
       r"Large and *safety-critical*: *Software Engineering*.",
       (.1, add("w", "text", text="large, must never fail", x=800, y=560, size=76)), (.7, add("an", "text", text="Software Engineering", x=800, y=700, size=84, color=3)), (.75, hl("an", dur=1.5)), (.85, pip("nod")), gap=.9)
V.line("The trap is to pick computer engineering, just because a plane has hardware. The question is about the software.",
       r"Not *CE* just because there's hardware in a plane.",
       (0, rm("q")), (.15, add("ce", "text", text="Computer Engineering", x=800, y=420, size=76, color=4)), (.5, cross("ce")), (.3, pip("worried")), (.8, hl("w", dur=1.5)))
V.line("So write the discipline and the reason. And remember the line: E E, C E, C S, S E, I T, I S.",
       r"Discipline *+ reason*. The line: EE, CE, CS, SE, IT, IS.",
       (0, clear()), *track(.05), *[(.5 + .075 * i, add(f"i{i}", "icon", name=ICON[i], x=sx(i), y=470, size=160, color=C[i])) for i in range(6)], *[(.5 + .075 * i, add(f"k{i}", "text", text=K[i], x=sx(i), y=TY + 105, size=72, align="center", color=C[i])) for i in range(6)], (.93, pip("cheer")),
       head=("Remember", "From hardware to organisation", 3))

V.notes(understand="Six disciplines share the work along one line, from hardware to organisation. Each one starts where the one before stops: circuit, device, algorithm, large software, running technology, use for the organisation.",
        remember=["**EE** circuits and signals. **CE** builds computers and devices, hardware plus software. **CS** algorithms, new ways to solve problems.",
                  "**SE** large software that is reliable, efficient, affordable and meets the requirements. **IT** meets an organisation's technology needs. **IS** joins IT and business processes to reach business goals.",
                  "**IT = technology first. IS = information and business first.**"],
        trap="Choosing by a single word in the question, for example CE because a plane contains hardware. Choose by the main worry, and give the reason.",
        check=("A supermarket chain. Which discipline fits best, and why? (a) Designing the chip in the self-checkout machine. (b) Repairing the shop's Wi-Fi and tills. (c) Using sales data to decide what each shop should order.",
               "(a) **CE**: builds computer-based devices. (b) **IT**: keeps the technology running. (c) **IS**: uses information to reach a business goal."))
V.save()
