from dsl import *
V = Video("ics-T4", topic="T4", title="How things connect", next="Next: serial communication", poster=12)

def ic(id, name, x, y, size=130, **k): return add(id, "icon", name=name, x=x, y=y, size=size, **k)
def ar(id, a, b, **k): return add(id, "arrow", **{"from": a, "to": b}, **{"color": "dim", **k})
Q = ["1  range", "2  band", "3  power", "4  topology"]; QY = [260, 415, 570, 725]
def q(i, v=None, c="dim"): return add(f"q{i}", "box", x=95, y=QY[i], w=390, h=110, value=v or Q[i], size=44, color=c)
KEEP = ["q0", "q1", "q2", "q3"]
def tx(id, s, x, y, size=52, **k): return add(id, "text", text=s, x=x, y=y, size=size, **{"align": "center", **k})

# ---- hook
V.line("A water meter hangs in a cellar, three kilometres from the waterworks. There's no socket. It sends one small number a day. How should it connect?",
       r"A water meter, 3 km away, no socket, one number a day.",
       (0, ic("ho", "house", 380, 440, 280, color=0)), (.05, ic("me", "gauge", 380, 700, 150, color="cyan", label="water meter", ls=44)), (.22, ic("ww", "factory", 1450, 440, 280, color=1, label="waterworks", ls=44)), (.28, ar("d", [560, 480], [1270, 480], color="yellow")), (.3, tx("dt", "3 km", 915, 440, 84, color="yellow")),
       (.45, ic("so", "plug", 800, 680, 120, color="dim")), (.5, add("nx", "mark", kind="no", x=800, y=680, size=110, over=True)), (.65, tx("n1", "1 number a day", 1160, 700, 60)), (.05, pip("wave")), (.9, pip("think")), head=("The question", "A meter in the cellar"))
V.line("There are many radio technologies. Don't guess. Ask four questions, in this order: range, band, power, topology.",
       r"Four questions: *range, band, power, topology*.",
       (0, clear()), (.45, q(0)), (.62, q(1)), (.74, q(2)), (.86, q(3)), (.02, ic("r1", "bluetooth", 800, 420, 130, color=0)), (.06, ic("r2", "wifi", 1130, 420, 130, color=3)), (.1, ic("r3", "radio-tower", 1460, 420, 130, color=2)), (.14, ic("r4", "smartphone", 960, 660, 130, color=1)), (.18, ic("r5", "satellite-dish", 1300, 660, 130, color="cyan")), head=("The method", "Four questions, one answer"), gap=.8)

# ---- 1 range
V.line("One: how far? Short range is tens of metres, like Bluetooth. Medium is up to hundreds of metres, like Wi-Fi or Zigbee. Long is more than one point six kilometres.",
       r"*Short*: tens of m. *Medium*: hundreds of m. *Long*: over 1.6 km.",
       (0, clear(*KEEP)), (.02, set_("q0", color="yellow")), (.12, add("b1", "box", x=570, y=520, w=230, h=110, value="short", size=50, color=0)), (.2, tx("e1", "Bluetooth", 685, 480, 46)), (.17, tx("m1", "tens of m", 685, 690, 44, color="dim")),
       (.38, add("b2", "box", x=815, y=520, w=330, h=110, value="medium", size=50, color=3)), (.55, tx("e2", "Wi-Fi, Zigbee", 980, 480, 46)), (.44, tx("m2", "hundreds of m", 980, 690, 44, color="dim")),
       (.7, add("b3", "box", x=1160, y=520, w=600, h=110, value="long", size=50, color=2)), (.8, tx("m3", "over 1.6 km", 1460, 690, 44, color="dim")))
V.line("Our meter needs three kilometres. So only long range is left: LoRaWAN, Sigfox, or the mobile network.".replace("LoRaWAN", "Lora wan").replace("Sigfox", "Sig fox"),
       r"3 km: only *long range* is left.",
       (.05, tx("mk", "3 km", 1330, 350, 64, color="yellow")), (.08, ar("ma", [1330, 375], [1330, 505], color="yellow", width=8)), (.4, cross("b1")), (.45, cross("b2")), (.6, tx("e3", "LoRaWAN, Sigfox, 4G", 1575, 480, 40)), (.85, set_("q0", value="range: *long*", color=3)), (.9, pip("nod")))
V.line("Why do they reach so far? They send slowly, on a low frequency. Far or fast: on a small battery, you can't have both.",
       r"*Far or fast*: on a small battery, never both.",
       (0, clear(*KEEP)), (.1, add("t", "table", rows=[["", "speed", "range"], ["Wi-Fi", "72 Mbps", "100 m"], ["LoRa", "50 kbps", "10 km"], ["Sigfox", "100 bps", "25 km"]], x=620, y=310, size=54, rowh=105, colw=[300, 380, 340], n=1)), (.2, set_("t", n=2)), (.35, set_("t", n=3)), (.5, set_("t", n=4)), (.65, hl("t", col=2, dur=1)), (.8, hl("t", col=1, dur=1.2)), gap=.9)

# ---- 2 band
V.line("Two: which band? A licensed band costs money, but it's protected from interference. Mobile networks use it. An unlicensed band is free, but without protection. Wi-Fi and LoRa use it.".replace("LoRa", "Lora"),
       r"*Licensed*: paid, protected. *Unlicensed*: free, no protection.",
       (0, clear(*KEEP)), (.02, set_("q1", color="yellow")), (.1, ic("l1", "lock", 860, 370, 150, color=1)), (.12, tx("l2", "licensed", 860, 530, 64, color=1)), (.2, tx("l3", "paid, protected", 860, 620, 52)), (.42, tx("l4", "4G, NB-IoT", 860, 700, 52, color="dim")),
       (.55, ic("u1", "lock-open", 1430, 370, 150, color=3)), (.57, tx("u2", "unlicensed", 1430, 530, 64, color=3)), (.65, tx("u3", "free, not protected", 1430, 620, 52)), (.85, tx("u4", "Wi-Fi, LoRa: 2.4 GHz, 868 MHz", 1430, 700, 44, color="dim")))
V.line("One lost number is no disaster. The meter just sends again. So the free band is fine.",
       r"One number a day: the *free* band is fine.",
       (.1, set_("l1", fade=.3)), (.1, set_("l2", fade=.3)), (.1, set_("l3", fade=.3)), (.1, set_("l4", fade=.3)), (.55, hl("u2", dur=1.5)), (.7, set_("q1", value="band: *free*", color=3)), (.8, pip("nod")))

# ---- 3 power
V.line("Three: power. No socket means a battery, for years. So the meter sleeps almost all the time. What counts is the current while it sleeps.",
       r"Battery for years: look at the current *while it sleeps*.",
       (0, clear(*KEEP)), (.02, set_("q2", color="yellow")), (.2, ic("ba", "battery-full", 900, 540, 220, color=3, label="for years", ls=48)), (.5, ic("mo", "moon", 1380, 540, 190, color=1, label="asleep", ls=48)), (.6, set_("ba", name="battery-medium")), (.85, hl("mo", dur=1.2)))
V.line("Asleep, LoRaWAN takes a tenth of a microamp. Wi-Fi takes thirty. That's three hundred times more.".replace("LoRaWAN", "Lora wan"),
       r"Asleep: LoRaWAN 0.1 $\mu$A, Wi-Fi 30 $\mu$A: *300 times* more",
       (0, rm("ba", "mo")), (.12, tx("p1", "LoRaWAN  0.1 $\\mu$A", 580, 370, 60, align="left")), (.2, add("g1", "line", pts=[[583, 420], [586.5, 420]], color=3, width=50)), (.45, tx("p2", "Wi-Fi  30 $\\mu$A", 580, 600, 60, align="left")), (.5, add("g2", "line", pts=[[583, 650], [1633, 650]], color=4, width=50)), (.8, tx("p3", "300 x", 1500, 590, 76, color=4)), (.9, set_("q2", value="power: *battery*", color=3)), gap=.9)

# ---- 4 topology
V.line("Four: the topology, the shape of the network. In a star, everybody talks to one centre. In a mesh, nodes pass messages on for their neighbours. Peer to peer: two talk directly.",
       r"*Star*: one centre. *Mesh*: pass it on. *Peer-to-peer*: direct.",
       (0, clear(*KEEP)), (.02, set_("q3", color="yellow")), (.25, add("s", "graph", nodes={"c": [760, 470], "1": [640, 370], "2": [880, 370], "3": [640, 570], "4": [880, 570]}, edges=["c-1", "c-2", "c-3", "c-4"], names={k: "" for k in "c1234"}, r=26)), (.26, tx("s1", "star", 760, 690, 56)), (.35, set_("s", node="c", color=2)),
       (.48, add("k", "graph", nodes={"1": [1060, 370], "2": [1280, 370], "3": [1010, 510], "4": [1180, 470], "5": [1330, 540], "6": [1120, 590]}, edges=["1-2", "1-3", "1-4", "2-4", "2-5", "4-5", "3-6", "4-6", "5-6"], names={k: "" for k in "123456"}, r=26)), (.49, tx("k1", "mesh", 1170, 690, 56)), (.6, hl("k", edge="1-3", dur=1)), (.65, hl("k", edge="3-6", dur=1)), (.7, hl("k", edge="5-6", dur=1)),
       (.8, add("p", "graph", nodes={"1": [1500, 470], "2": [1720, 470]}, edges=["1-2"], names={"1": "", "2": ""}, r=26)), (.81, tx("pp", "peer to peer", 1610, 690, 52)))
V.line("Passing on needs a strong node, a full function device, FFD. A small one is a reduced function device, RFD. It talks only to its coordinator.",
       r"*FFD*: does everything, can pass on. *RFD*: talks only to its coordinator.",
       (.05, hl("k", node="4", dur=1)), (.15, set_("k", node="4", color=2)), (.25, tx("f1", "FFD", 1170, 800, 60, color=2)), (.5, set_("s", node="1", color=0)), (.52, set_("s", node="2", color=0)), (.54, set_("s", node="3", color=0)), (.56, set_("s", node="4", color=0)), (.65, tx("f2", "RFD", 760, 800, 60, color=0)), (.85, hl("s", edge="c-1", dur=1.2)))
V.line("Our meter only wants to talk to one station and sleep again. So: a star.",
       r"One station in the middle: a *star*.",
       (.05, set_("k", fade=.25)), (.05, set_("p", fade=.25)), (.3, hl("s", dur=1.8)), (.75, set_("q3", value="topology: *star*", color=3)), (.8, pip("nod")), gap=.9)

# ---- answer
V.line("Read the list: long range, free band, battery, star. That's LoRaWAN. It's slow, but one number a day is enough.".replace("LoRaWAN", "Lora wan"),
       r"Long range, free band, battery, star: *LoRaWAN*",
       (0, clear(*KEEP)), (.12, hl("q0", dur=.8)), (.22, hl("q1", dur=.8)), (.3, hl("q2", dur=.8)), (.37, hl("q3", dur=.8)), (.5, ic("a", "radio-tower", 1130, 440, 260, color=2)), (.52, tx("a1", "LoRaWAN", 1130, 690, 110, color="cyan")), (.85, tx("a2", "slow, but far on a battery", 1100, 800, 56, color="dim")),
       head=("The answer", "The list decides", 3), gap=1)
V.line("Small nodes like this are called constrained: little power, little memory, tiny packets. An IPv6 packet must be compressed and cut into pieces first.".replace("IPv6", "I P version six"),
       r"*Constrained* nodes: IPv6 is compressed and cut (6LoWPAN).",
       (0, clear()), (.1, ic("cn", "cpu", 260, 400, 150, color="cyan")), (.25, tx("c1", "little power, little memory, tiny packets", 960, 425, 60)), (.55, add("v6", "box", x=360, y=560, w=1200, h=100, value="IPv6 packet: 1280 bytes", size=52, color=1)), (.8, rm("v6")), *[(.82 + .015 * i, add(f"v{i}", "box", x=360 + 205 * i, y=560, w=119, h=100, value="", color=1)) for i in range(6)], (.93, tx("v7", "at most 127 bytes each", 960, 745, 52, color="dim")),
       head=("Small nodes", "What constrained means"))

# ---- trap, takeaway
V.line("Don't answer Wi-Fi just because everybody knows it. It fits a camera at home: much data, a short way, and a socket.",
       r"Wi-Fi fits a *camera at home*, not our meter.",
       (0, clear()), (.05, ic("x1", "gauge", 480, 420, 200, color="cyan", label="meter, 3 km away", ls=46)), (.1, ic("x2", "wifi", 480, 690, 120, color="dim")), (.25, add("x3", "mark", kind="no", x=640, y=690, size=100)), (.25, pip("worried")), (.45, ic("y1", "cctv", 1240, 420, 200, color=0, label="camera at home", ls=46)), (.55, ic("y2", "wifi", 1240, 690, 120, color="dim")), (.8, add("y3", "mark", kind="yes", x=1400, y=690, size=100)),
       head=("Watch out", "The popular answer", 4), gap=.9)
V.line("For full marks, name the technology and give one reason per question: range, band, power, topology.",
       r"Name it, then one reason each: *range, band, power, topology*.",
       (0, clear()), (.1, tx("z", "*LoRaWAN*, because ...", 500, 340, 84, align="left")), *[(f, tx(f"z{i}", s, 500, 470 + 105 * i, 60, align="left")) for i, (f, s) in enumerate([(.55, "it reaches 3 km"), (.66, "a free band is good enough"), (.76, "it sleeps on 0.1 $\\mu$A"), (.88, "one station, a star")])],
       *[(f, add(f"zt{i}", "mark", kind="yes", x=420, y=450 + 105 * i, size=56)) for i, f in enumerate([.57, .68, .78, .9])], (.92, pip("cheer")), head=("Remember", "A choice needs reasons", 3))

V.notes(understand="No technology is the best one. The place, the amount of data and the battery decide. Lower frequency and lower data rate give more range and need less power.",
        remember=["Range: short = tens of metres (Bluetooth), medium = tens to hundreds of metres (Wi-Fi, Zigbee), long = over 1.6 km (LoRaWAN, Sigfox, NB-IoT, 4G).",
                  "Licensed = paid and protected (cellular, NB-IoT). Unlicensed ISM = free, no protection (2.4 GHz, 5 GHz, 868/915 MHz).",
                  "Star, mesh, peer-to-peer. **FFD** can do all network functions, **RFD** talks only to its coordinator."],
        trap="Choosing Wi-Fi because it is well known. It reaches about 100 m, and asleep it draws 30 µA against 0.1 µA for LoRaWAN.",
        check=("20 light switches in one house run on small batteries and send a few bytes to the lamps, which have mains power. The walls are thick, so messages must be passed on. Which technology and which topology do you choose, and why not LoRaWAN or Wi-Fi?",
               "**Zigbee** (or Thread) in a **mesh**: medium range is enough, the lamps (FFDs, mains power) pass messages on, and 250 kbps is plenty. LoRaWAN is made for kilometres and is no mesh. Wi-Fi draws too much current for small batteries."))
V.save()
