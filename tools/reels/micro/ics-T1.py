from dsl import *
V = Video("ics-T1", topic="T1", title="What the Internet of Things is", next="Next: sensors, actuators, smart objects", poster=10)

def lvl(x, y, w, h, p):                    # corner points of the rubbish in a bin (top width w, bottom .8 w), p = how full
    s = .1 * w * p; b = .4 * w; Y = y + h - h * p
    return [x - b - s, Y, x + b + s, Y, x + b, y + h, x - b, y + h]
def pairs(f): return [[f[i], f[i + 1]] for i in range(0, 8, 2)]
def bin_(id, x, y, w, h, p, f=0, col=2):
    return [(f, add(id, "poly", pts=pairs(lvl(x, y, w, h, 1)), color="dim", over=True)), (f + .01, add(id + "l", "poly", pts=pairs(lvl(x, y, w, h, p)), color=col, over=True)),
            (f + .01, add(id + "c", "line", pts=[[x - w * .6, y - 14], [x + w * .6, y - 14]], color="dim", width=12))]
def ic(id, name, x, y, size=130, **k): return add(id, "icon", name=name, x=x, y=y, size=size, **k)

# ---- hook
V.line("Every morning a truck drives to every bin in the city. But many of them are nearly empty.",
       r"The truck visits *every bin*, full or not.",
       *bin_("p", 420, 540, 230, 260, .1), *bin_("q", 860, 540, 230, 260, .9), *bin_("r", 1300, 540, 230, 260, .2), (.02, ic("tr", "truck", 230, 370, 190, color=0)),
       (.15, move("tr", x=420)), (.4, move("tr", x=860)), (.65, move("tr", x=1300)), (.1, pip("wave")), head=("The question", "Why can't the bin just tell us?"))
V.line("Why can't a full bin just say so? Because it can't feel anything, and it can't talk.",
       r"A normal bin *can't sense* and *can't talk*.",
       (.05, hl("q", dur=1.5)), (.12, add("say", "text", text="full!", x=860, y=490, size=80, align="center", color="yellow")), (.55, cross("say")), (.6, pip("think")), gap=.8)

# ---- idea
V.line("So let's build a smart bin. A sensor in the lid measures how full it is. Now it can feel.",
       r"A *sensor* in the lid measures how full it is.",
       (0, clear()), *bin_("b", 420, 420, 360, 400, .5, .05), (.4, ic("s1", "radar", 420, 325, 110, color="cyan")), (.55, add("ry", "arrow", **{"from": [420, 425], "to": [420, 600]}, color="cyan")), (.6, pulse("ry")),
       (.45, ic("i1", "radar", 860, 400, 140, color="cyan", label="sensor", ls=44)), head=("The idea", "Give the object senses and a voice"))
V.line("It also gets a small computer, some memory, a battery, and a radio for the network. Now it can talk.",
       r"Plus a *computer*, *memory*, *power* and a *network* link.",
       (.18, ic("i2", "cpu", 1160, 400, 140, color=0, label="computer", ls=44)), (.32, ic("i3", "memory-stick", 1460, 400, 140, color=1, label="memory", ls=44)), (.46, ic("i4", "battery-full", 1010, 680, 140, color=3, label="power", ls=44)), (.62, ic("i5", "wifi", 1310, 680, 140, color=2, label="network", ls=44)), (.9, pip("nod")), gap=.9)
V.line("Do that with bins, cars, houses and machines, and connect them all. That's the Internet of Things.",
       r"Many smart things, connected: the *Internet of Things*.",
       (0, clear()), (.05, ic("c", "cloud", 900, 540, 260, color="cyan", label="Internet", ls=48)), (.12, ic("t1", "trash-2", 330, 380, 150, color=2)), (.2, ic("t2", "car", 1470, 380, 150, color=0)), (.27, ic("t3", "house", 330, 740, 150, color=3)), (.34, ic("t4", "factory", 1470, 700, 150, color=1)),
       (.45, add("l1", "arrow", **{"from": [430, 410], "to": [740, 500]}, color="dim")), (.48, add("l2", "arrow", **{"from": [1370, 410], "to": [1060, 500]}, color="dim")), (.51, add("l3", "arrow", **{"from": [430, 710], "to": [740, 610]}, color="dim")), (.54, add("l4", "arrow", **{"from": [1370, 675], "to": [1060, 610]}, color="dim")),
       (.7, pulse("l1")), (.75, pulse("l2")), (.8, pulse("l3")), (.85, pulse("l4")), gap=.9)
V.line("Kevin Ashton coined the name in nineteen ninety-nine. Computers were brains without senses, he said. They only knew what people typed.",
       r"*Kevin Ashton, 1999*: computers were \"brains without senses\".".replace('\\"', '"'),
       (0, clear()), (.05, add("ka", "text", text="Kevin Ashton, *1999*", x=960, y=330, size=80, align="center")), (.45, ic("br", "brain", 1240, 580, 280, color=1)), (.75, ic("kb", "keyboard", 560, 580, 220, color="dim", label="typed by people", ls=44)), (.8, add("k1", "arrow", **{"from": [720, 580], "to": [1060, 580]}, color="dim")))
V.line("With sensors, they can find things out by themselves.",
       r"With *sensors*, they find things out themselves.",
       (.05, rm("kb", "k1")), (.12, ic("e1", "eye", 420, 480, 130, color="cyan")), (.2, ic("e2", "thermometer", 620, 580, 130, color="cyan")), (.28, ic("e3", "mic", 420, 690, 130, color="cyan")), (.4, add("k2", "arrow", **{"from": [730, 580], "to": [1060, 580]}, color="cyan")), (.55, pulse("k2")), (.7, hl("br", dur=1.2)), gap=.9)

# ---- the four verbs
V.line("What do these things do? Four verbs. One, collect: our bin measures ninety percent full.",
       r"*Collect*: the bin measures 90 % full.",
       (0, clear()), *bin_("b", 260, 490, 260, 280, .9, .03), (.5, add("v1", "text", text="1 *collect*", x=260, y=310, size=60, align="center")), (.65, add("pk", "box", x=175, y=350, w=170, h=84, value="90%", size=50, color="yellow", over=True)),
       head=("The definition", "Four verbs, one bin"))
V.line("Two, exchange: it sends that number over the Internet to the cloud, and so do all the others.",
       r"*Exchange*: it sends the number over the Internet.",
       (.03, ic("cl", "cloud", 980, 570, 340, color="cyan", width=1.2)), (.1, add("v2", "text", text="2 *exchange*", x=620, y=310, size=60, align="center")), (.2, add("a1", "arrow", **{"from": [430, 575], "to": [790, 575]}, color="dim")), (.3, move("pk", x=895, y=550)), (.35, pulse("a1")))
V.line("Three, analyse: a program compares all the bins and picks the full ones.",
       r"*Analyse*: which bins are full?",
       (.08, add("v3", "text", text="3 *analyse*", x=980, y=310, size=60, align="center")), (.2, rm("pk")), (.22, add("ti", "tiles", cells=["10", "90", "20"], x=857, y=548, cell=78, gap=6, over=True)), (.7, set_("ti", mark={1: 3})))
V.line("Four, respond: the truck gets a new route, straight to the full bin.",
       r"*Respond*: the truck drives only to the *full* bins.",
       (.08, add("v4", "text", text="4 *respond*", x=1500, y=310, size=60, align="center")), (.15, ic("tr", "truck", 1500, 575, 220, color=0)), (.25, add("a2", "arrow", **{"from": [1170, 575], "to": [1370, 575]}, color="dim")), (.35, pulse("a2")),
       (.5, move("tr", x=1300, y=800, s=.7)), (.68, move("tr", x=540, y=800, s=.7)), (.88, hl("bl", dur=1.5)), (.85, pip("nod")), gap=1)

# ---- comparisons
V.line("The exam likes to compare IoT with M two M, machine to machine. Like a cash machine that talks to its bank over a private line.",
       r"*M2M*: machine to machine, like a cash machine and its bank.",
       (0, clear()), (.5, ic("at", "banknote", 480, 500, 230, color=3, label="cash machine", ls=46)), (.65, ic("bk", "landmark", 1340, 500, 230, color=1, label="bank", ls=46)), (.8, add("pl", "arrow", **{"from": [640, 500], "to": [1180, 500]}, color="yellow", label="private line")), (.9, pulse("pl")),
       head=("Compare", "IoT or M2M?"))
T = [["", "M2M", "IoT"], ["connection", "point to point", "IP network"], ["protocol", "often its own", "IP-based"], ["Internet", "not needed", "required"], ["data", "only the two", "other apps too"], ["growing", "limited", "easy, in the cloud"]]
V.line("M two M is one direct connection, often with its own protocol. It needs no Internet. IoT does, and speaks the Internet's language, IP.",
       r"M2M: *point to point*, no Internet needed. IoT: *Internet and IP*.",
       (0, clear()), (.02, add("t", "table", rows=T, x=250, y=250, size=50, rowh=88, colw=[330, 480, 540], n=1)), (.12, set_("t", n=2)), (.33, set_("t", n=3)), (.5, set_("t", n=4)), (.75, hl("t", col=2, dur=1.6)))
V.line("M two M data stays between the two. IoT data can be shared with other apps, and the cloud makes it easy to add devices.",
       r"IoT *shares data* with other apps and *grows easily*.",
       (.08, set_("t", n=5)), (.4, hl("t", row=4, col=2, dur=1.6)), (.65, set_("t", n=6)), (.85, pip("nod")), gap=.9)
V.line("And a wireless sensor network? Only sensors that report to a central node. Add Internet, apps, cloud and data analysis, and you get IoT.",
       r"*IoT* = sensor network + Internet + apps + cloud + analytics",
       (0, clear()), (.03, add("wn", "text", text="wireless sensor network", x=560, y=790, size=54, align="center", color="dim")), (.05, ic("n0", "router", 560, 480, 160, color=2, label="central node", ls=42)), *[(.08 + .04 * i, ic(f"n{i+1}", "thermometer", x, y, 90, color="cyan")) for i, (x, y) in enumerate([(230, 340), (230, 640), (890, 340), (890, 640)])],
       *[(.3 + .03 * i, add(f"m{i}", "arrow", **{"from": a, "to": b}, color="dim")) for i, (a, b) in enumerate([([290, 370], [450, 440]), ([290, 610], [450, 530]), ([830, 370], [670, 440]), ([830, 610], [670, 530])])],
       *[(f, add(f"g{i}", "text", text="+ " + w, x=1130, y=370 + 95 * i, size=66, color=c)) for i, (f, w, c) in enumerate([(.55, "Internet", "cyan"), (.62, "apps", 0), (.7, "cloud", 1), (.76, "data analysis", 3)])], (.9, add("eq", "text", text="= *IoT*", x=1130, y=770, size=84)))

# ---- good and hard
V.line("The good side: automation, lower costs, and problems found early. The hard side: millions of devices, small batteries, privacy, security, and no common standard.",
       r"*Benefits* and *challenges*: name a few of each.",
       (0, clear()), (.02, ic("g", "thumbs-up", 430, 340, 130, color=3)), *[(f, add(f"b{i}", "text", text=w, x=430, y=510 + 100 * i, size=60, align="center")) for i, (f, w) in enumerate([(.1, "automation"), (.18, "lower costs"), (.26, "faults found early")])],
       (.4, ic("h", "triangle-alert", 1190, 340, 130, color=2)), *[(f, add(f"d{i}", "text", text=w, x=1190, y=480 + 80 * i, size=56, align="center")) for i, (f, w) in enumerate([(.48, "millions of devices"), (.57, "small batteries"), (.67, "privacy"), (.74, "security"), (.84, "no common standard")])],
       head=("Both sides", "What we win, what is hard"))

# ---- trap + takeaway
V.line("Don't write: IoT is devices on wifi. Wifi is only one way to connect. The point is that objects sense and respond.",
       r"Not \"devices on Wi-Fi\": the objects must *sense and respond*.".replace('\\"', '"'),
       (0, clear()), (.08, ic("w", "wifi", 560, 470, 180, color="dim")), (.1, add("wt", "text", text="devices on Wi-Fi", x=740, y=495, size=88)), (.3, cross("wt")), (.35, pip("worried")), (.7, add("ok", "text", text="objects that *sense* and *respond*", x=960, y=720, size=80, align="center")),
       head=("Watch out", "Too short an answer", 4), gap=.9)
V.line("A full answer names the things: physical objects with sensors, computing, memory, power and a network.",
       r"*What*: physical objects with sensors, computing, memory, power, network",
       (0, clear()), (.12, ic("x0", "trash-2", 260, 370, 170, color=2)), *[(f, ic(f"x{i+1}", n, 560 + 250 * i, 370, 120, color=c, label=l, ls=40)) for i, (f, n, c, l) in enumerate([(.4, "radar", "cyan", "sensors"), (.52, "cpu", 0, "computing"), (.62, "memory-stick", 1, "memory"), (.72, "battery-full", 3, "power"), (.84, "wifi", 2, "network")])],
       head=("Remember", "The full-mark definition", 3))
V.line("And it says what they do: collect data, exchange it, analyse it, and respond.",
       r"*What they do*: collect, exchange, analyse, respond",
       *[(f, add(f"y{i}", "box", x=130 + 380 * i, y=610, w=350, h=120, value=w, size=54, color="cyan")) for i, (f, w) in enumerate([(.35, "collect"), (.52, "exchange"), (.68, "analyse"), (.85, "respond")])], (.88, pip("cheer")))

V.notes(understand="IoT means ordinary physical objects get senses, a small computer and a network link. So they can report what happens, and something useful is done with that information.",
        remember=["Definition: a network of smart physical objects with sensors/actuators, a computation unit, memory, a power source and network connectivity, which **collect and exchange data, analyse it and respond**.",
                  "Kevin Ashton, **1999**. IoT = WSN + Internet + apps + cloud + data analytics.",
                  "IoT: IP-based, Internet required, open API, scales in the cloud. M2M: point-to-point, often proprietary, no Internet needed, limited scale."],
        trap="Defining IoT as \"devices on Wi-Fi\". Name the parts (sensor, computer, memory, power, network) and the four verbs (collect, exchange, analyse, respond).",
        check=("A lift sends its fault codes over its own cable to a control panel in the same building. A fitness watch sends your pulse to the cloud, and your doctor's app can read it. Which one is IoT, which one is M2M? Give two reasons each.",
               "The lift is **M2M**: a direct point-to-point link between two parties, and no Internet is needed. The watch is **IoT**: it uses the Internet and the cloud, and its data is shared with another app."))
V.save()
