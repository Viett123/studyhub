from dsl import *
V = Video("ics-T3", topic="T3", title="IoT architectures and fog computing", next="Next: how things connect", poster=12)

def ic(id, name, x, y, size=130, **k): return add(id, "icon", name=name, x=x, y=y, size=size, **k)
# the seven floors, bottom (1) to top (7)
N = ["Physical devices", "Connectivity", "Edge (fog) computing", "Data accumulation", "Data abstraction", "Application", "Collaboration"]
C = [2, 0, "yellow", 1, "cyan", 3, 4]
FX, FW, FH = 200, 700, 84
fy = lambda i: 790 - 91 * (i - 1)          # top edge of floor i: 790 .. 244
def floor(i): return add(f"f{i}", "box", x=FX, y=fy(i), w=FW, h=FH, value=f"{i}  {N[i-1]}", size=46, color=C[i - 1])
def up(i): return move("pk", x=930, y=fy(i) + 2)
R = 1360                                   # centre of the picture on the right

# ---- hook
V.line("A sensor in a factory measures ninety degrees. A machine is overheating. Who has to know, and how fast?",
       r"A sensor reads *90 °C*. Who has to know, and how fast?",
       (0, ic("fa", "factory", 420, 520, 300, color=1, label="factory", ls=46)), (.2, ic("th", "thermometer", 700, 520, 170, color=2)), (.3, add("v", "text", text="90 °C", x=960, y=550, size=110, align="center", color=4)), (.75, ic("us", "users", 1380, 520, 230, color=0, label="?", ls=60)),
       (.1, pip("wave")), (.8, pip("think")), head=("The question", "From a sensor to a decision"))
V.line("Between the sensor and the people lie many jobs. An architecture is the plan: who does which job, in which order.",
       r"An *architecture* is the plan: who does which job, in which order.",
       (0, rm("v")), (.05, add("a", "arrow", **{"from": [800, 520], "to": [1230, 520]}, color="yellow", width=8)), (.15, pulse("a")), (.35, pulse("a")), (.6, hl("a", dur=1.5)), gap=.8)

# ---- three layers
V.line("The basic plan has three layers. Perception: sensors gather data. Network: it carries the data. Application: it does something useful for the user.",
       r"Three layers: *perception*, *network*, *application*",
       (0, clear()), (.22, add("p1", "box", x=250, y=700, w=640, h=130, value="Perception", size=60, color=2)), (.27, ic("q1", "thermometer", 1080, 765, 110, color=2)), (.3, add("w1", "text", text="gather data", x=1170, y=785, size=52)),
       (.45, add("p2", "box", x=250, y=500, w=640, h=130, value="Network", size=60, color=0)), (.48, ic("q2", "wifi", 1080, 565, 110, color=0)), (.5, add("w2", "text", text="carry data", x=1170, y=585, size=52)),
       (.68, add("p3", "box", x=250, y=300, w=640, h=130, value="Application", size=60, color=3)), (.72, ic("q3", "smartphone", 1080, 365, 110, color=3)), (.76, add("w3", "text", text="help the user", x=1170, y=385, size=52)),
       head=("The simple plan", "Three layers"))
V.line("Good start, but too rough. Every company built its own closed system, and they couldn't work together. These are called silos.",
       r"Every company built its own closed system: *silos*.",
       (0, clear()), *[(.3 + .08 * i, add(f"s{i}", "shape", kind="rect", w=330, h=400, x=x, y=550, color=c)) for i, (x, c) in enumerate([(380, 2), (900, 0), (1420, 3)])], *[(.34 + .08 * i, ic(f"t{i}", n, x, 480, 150, color=c)) for i, (n, x, c) in enumerate([("factory", 380, 2), ("house", 900, 0), ("car", 1420, 3)])],
       *[(.36 + .08 * i, add(f"u{i}", "text", text=n, x=x, y=670, size=52, align="center")) for i, (n, x) in enumerate([("company A", 380), ("company B", 900), ("company C", 1420)])],
       (.65, add("x1", "mark", kind="no", x=640, y=550, size=84)), (.7, add("x2", "mark", kind="no", x=1160, y=550, size=84)), (.8, pip("worried")), gap=.9)

# ---- seven layers
V.line("So the IoT World Forum split the work into seven layers. Let's send our ninety degrees up, floor by floor.",
       r"The *IoT World Forum* model: *seven* layers, one job each.",
       (0, clear()), *[(.25 + .05 * i, add(f"e{i}", "shape", kind="rect", w=FW, h=FH, x=FX + FW / 2, y=fy(i) + FH / 2, color="dim", dash=True, over=True)) for i in range(1, 8)], (.75, add("pk", "box", x=930, y=fy(1) + 2, w=160, h=80, value="90 °C", size=46, color="yellow", over=True)),
       head=("The full plan", "Seven floors, one reading"))
V.line("One, the physical device: the thing itself measures. Two, connectivity: the reading has to travel, safely and on time.",
       r"1 *Physical devices* measure. 2 *Connectivity* transports.",
       (.03, rm("e1")), (.04, floor(1)), (.1, ic("g", "thermometer", R, 540, 260, color=2)), (.45, rm("e2", "g")), (.46, floor(2)), (.5, up(2)), (.52, ic("g2", "wifi", R, 540, 260, color=0)))
V.line("Three, edge or fog computing. The sensor repeats itself every second. So a small computer nearby throws away the copies, and raises the alarm at once.",
       r"3 *Edge (fog)*: filter the data nearby, raise the *alarm* at once.",
       (0, rm("g2", "e3")), (.02, floor(3)), (.08, up(3)), (.12, add("ti", "tiles", cells=["90", "90", "90", "90"], x=R, y=330, cell=96, align="center")), (.35, ic("gw", "router", R, 590, 180, color="yellow", label="nearby", ls=44)), (.58, set_("ti", cells=["90", "", "", ""])), (.8, ic("bl", "bell-ring", R + 230, 590, 130, color=4)), (.85, hl("bl", dur=1.5)), (.9, pip("wow", say="!")), gap=.9)
V.line("Four, accumulation: what's left is stored, so we can look things up later.",
       r"4 *Accumulation*: store it, so we can look it up later.",
       (0, rm("ti", "gw", "bl", "e4")), (.02, floor(4)), (.1, up(4)), (.2, ic("g4", "database", R, 540, 260, color=1)))
V.line("Five, abstraction. Another sensor stores Fahrenheit. Bring everything into one format, or you can't compare.",
       r"5 *Abstraction*: bring different data into *one format*.",
       (0, rm("g4", "e5")), (.02, floor(5)), (.08, up(5)), (.12, add("z1", "text", text="90 °C", x=1265, y=460, size=76, align="center")), (.3, add("z2", "text", text="194 °F", x=1555, y=460, size=76, align="center", color=2)), (.6, add("z3", "arrow", **{"from": [1410, 500], "to": [1410, 610]}, color="dim")), (.68, add("z4", "text", text="90 °C  =  90 °C", x=1410, y=700, size=76, align="center", color="cyan")))
V.line("Six, application: a program shows it on a screen. Seven, collaboration: people decide together and plan the repair.",
       r"6 *Application* shows it. 7 *Collaboration*: people act on it.",
       (0, rm("z1", "z2", "z3", "z4", "e6")), (.02, floor(6)), (.08, up(6)), (.12, ic("g6", "monitor-check", R, 540, 260, color=3)), (.5, rm("g6", "e7")), (.51, floor(7)), (.56, up(7)), (.6, ic("g7", "users", R - 120, 540, 220, color=4)), (.85, ic("g8", "wrench", R + 150, 540, 170, color="yellow")), (.9, pip("nod")), gap=1)

# ---- fog
V.line("Now look at fog again, because the exam loves it. Why not send everything to the cloud?",
       r"Why not send *everything* to the cloud?",
       (0, clear()), (.05, ic("m", "factory", 300, 600, 220, color=1, label="machine", ls=44)), (.6, ic("c", "cloud", 1430, 400, 300, color="cyan", label="cloud, far away", ls=44)), (.8, add("r1", "arrow", **{"from": [430, 560], "to": [1250, 400]}, color=4, width=8)), (.85, pip("think")), (.9, pulse("r1")),
       head=("Fog computing", "Work near the thing"))
V.line("The way is long, and millions of sensors would flood it. Fog means: process the data as close to the thing as possible.",
       r"*Fog*: process the data *as close to the thing as possible*.",
       (.05, pulse("r1")), (.2, pulse("r1")), (.4, rm("r1")), (.42, ic("fg", "cloud-fog", 740, 600, 220, color="yellow", label="fog, nearby", ls=44)), (.55, add("r2", "arrow", **{"from": [430, 600], "to": [610, 600]}, color="yellow", width=8)), (.65, pulse("r2")), gap=.8)
V.line("It does three things. It filters, it compresses, and it gives early alarms. Only the useful rest goes up to the cloud.",
       r"Fog *filters*, *compresses*, gives *early alarms*.",
       (.2, add("k1", "text", text="1 filter", x=960, y=600, size=58, color="yellow")), (.32, add("k2", "text", text="2 compress", x=960, y=690, size=58, color="yellow")), (.5, add("k3", "text", text="3 early alarm", x=960, y=780, size=58, color="yellow")), (.52, pulse("r2")),
       (.7, add("r3", "arrow", **{"from": [830, 520], "to": [1250, 420]}, color="dim")), (.78, pulse("r3")), (.9, pip("nod")), gap=1)

# ---- oneM2M, trap
V.line("One more name: oneM2M, a standard from ETSI. It puts one common services layer between any device and any application.",
       r"*oneM2M* (ETSI): one *common services layer* for all devices",
       (0, clear()), (.1, add("o3", "box", x=360, y=290, w=1100, h=130, value="applications", size=60, color=3)), (.6, add("o2", "box", x=360, y=480, w=1100, h=130, value="common services layer", size=60, color="cyan")), (.3, add("o1", "box", x=360, y=670, w=1100, h=130, value="devices and network", size=60, color=2)), (.75, hl("o2", dur=1.6)),
       head=("Another standard", "oneM2M"))
V.line("The usual mistake is to swap four and five. First the data is stored, then it gets one format. So think: pile up, then tidy up.",
       r"4 before 5: *pile up*, then *tidy up*.",
       (0, clear()), (.1, add("t4", "box", x=300, y=360, w=760, h=130, value="4  Accumulation", size=60, color=1)), (.12, add("t5", "box", x=300, y=600, w=760, h=130, value="5  Abstraction", size=60, color="cyan")), (.3, ic("i4", "database", 1210, 425, 120, color=1)), (.45, ic("i5", "list-checks", 1210, 665, 120, color="cyan")), (.8, add("u4", "text", text="pile up", x=1310, y=445, size=64)), (.9, add("u5", "text", text="tidy up", x=1310, y=685, size=64)), (.15, pip("worried")),
       head=("Watch out", "Four or five?", 4), gap=.9)

# ---- takeaway
V.line("To list all seven, tell the story: measure, send, filter nearby, store, tidy, show, decide.",
       r"*measure, send, filter, store, tidy, show, decide*",
       (0, clear()), *[(.02 + .01 * i, floor(i)) for i in range(1, 8)], *[(f, add(f"h{i+1}", "text", text=w, x=960, y=fy(i + 1) + 60, size=56, color=C[i])) for i, (f, w) in enumerate([(.38, "measure"), (.47, "send"), (.56, "filter nearby"), (.66, "store"), (.74, "tidy"), (.82, "show"), (.92, "decide")])],
       head=("Remember", "Seven jobs, one story", 3))
V.line("And fog is layer three: work close to the thing, before the data is stored.",
       r"*Fog = layer 3*: close to the thing, before storage.",
       (.15, hl("f3", dur=3)), (.7, hl("f4", dur=1.5)), (.8, pip("cheer")))

V.notes(understand="An architecture says which job is done where on the way from a sensor to a decision. The 7-layer model splits this way into small jobs, and fog computing does the first processing close to the device instead of in the distant cloud.",
        remember=["3 layers: **perception, network, application**. It ignored compatibility, security and reuse, so vendors built isolated silos.",
                  "7 layers, bottom to top: Physical devices and controllers, Connectivity, Edge (fog) computing, Data accumulation, Data abstraction, Application, Collaboration and processes.",
                  "**Fog**: process data as early and as close to the edge as possible: filter and clean, reformat and compress, first alerts and validation."],
        trap="Swapping layers 4 and 5. Accumulation (store) comes before abstraction (one common format).",
        check=("A smart home hub gets 50 motion messages per minute. It ignores repeats and switches the light on by itself. Every evening it sends a summary to the cloud, where it is saved. Which layers are the two bold jobs: **ignoring repeats** and **saving in the cloud**? Why is the first one done in the hub?",
               "Ignoring repeats is **layer 3, edge (fog) computing**. Saving is **layer 4, data accumulation**. The hub is close to the sensors, so the light reacts at once and far less data travels to the cloud."))
V.save()
