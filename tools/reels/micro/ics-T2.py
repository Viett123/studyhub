from dsl import *
V = Video("ics-T2", topic="T2", title="Sensors, actuators, smart objects", next="Next: IoT architectures", poster=8)

def ic(id, name, x, y, size=130, **k): return add(id, "icon", name=name, x=x, y=y, size=size, **k)
def ar(id, a, b, **k): return add(id, "arrow", **{"from": a, "to": b}, **{"color": "dim", **k})
PX = 270                                   # the pot stays here for the first half
def pot(f=0): return [(f, add("pot", "poly", pts=[[PX - 140, 590], [PX + 140, 590], [PX + 105, 830], [PX - 105, 830]], color=2)), (f, add("rim", "line", pts=[[PX - 165, 584], [PX + 165, 584]], color=2, width=16)), (f + .02, ic("pl", "sprout", PX, 470, 210, color=3))]
L = dict(ls=42)

# ---- hook
V.line("You go away for two weeks. Who waters your plant? Let's build a pot that can do it alone.",
       r"Who waters your plant while you're away? *The pot itself.*",
       *pot(), (.12, ic("lg", "luggage", 820, 580, 230, color=0)), (.2, add("tw", "text", text="2 weeks", x=1010, y=610, size=96)), (.35, set_("pl", color="yellow")), (.4, pip("think")), (.75, hl("pot", dur=1.5)), (.05, pip("wave")), head=("The question", "Can a pot water itself?"))

# ---- sensor, actuator
V.line("First, the pot must notice that the soil is dry. That's the job of a sensor. It measures something, and turns it into a signal.",
       r"A *sensor* measures something and turns it into a *signal*.",
       (0, rm("lg", "tw")), (.3, ic("se", "gauge", 700, 390, 140, color="cyan", label="sensor", **L)), (.35, ar("a1", [430, 640], [615, 450], color="cyan")), (.5, pulse("a1")), (.75, add("rd", "box", x=850, y=345, w=190, h=90, value="20%", size=58, color="yellow")), (.85, pip("nod")),
       head=("Two kinds of parts", "One feels, one acts"))
V.line("Then something must move the water. That's an actuator. It gets a signal, and turns it into action: a small pump starts.",
       r"An *actuator* gets a signal and turns it into *action*.",
       (.2, ic("pu", "fan", 700, 700, 140, color=2, label="actuator: pump", **L)), (.45, add("on", "box", x=880, y=655, w=190, h=90, value="ON", size=58, color="yellow")), (.52, ar("a0", [870, 700], [785, 700], color="yellow")), (.75, ar("a2", [615, 700], [430, 700], color=0)), (.8, pulse("a2")),
       (.84, ic("dr", "droplets", 520, 620, 90, color=0, over=True)), (.92, move("dr", x=385, y=530)), (.97, set_("pl", color=3)), gap=.8)
V.line("Look at the direction. Sensor: from the world to a signal. Actuator: from a signal back to the world.",
       r"Sensor: *world → signal*. Actuator: *signal → world*.".replace("→", r"$\to$"),
       (.05, rm("rd", "on", "a0", "dr")), (.25, add("d1", "text", text="world", x=990, y=410, size=76, align="center", color=3)), (.33, ar("d2", [1120, 385], [1290, 385], color="cyan", width=8)), (.4, add("d3", "text", text="signal", x=1420, y=410, size=76, align="center", color="yellow")),
       (.62, add("e1", "text", text="signal", x=990, y=720, size=76, align="center", color="yellow")), (.7, ar("e2", [1120, 695], [1290, 695], color=2, width=8)), (.8, add("e3", "text", text="world", x=1420, y=720, size=76, align="center", color=3)), gap=1)

# ---- the smart object
V.line("But who decides that twenty percent is too dry? That needs a small processor: the processing unit.",
       r"Who decides? The *processing unit*.",
       (0, rm("d1", "d2", "d3", "e1", "e2", "e3")), (.1, set_("pl", color="yellow")), (.15, pip("think")), (.6, ic("cp", "cpu", 1050, 545, 150, color=0, label="processor", **L)), (.7, ar("b1", [785, 420], [960, 510])), (.78, ar("b2", [960, 600], [785, 680])),
       head=("The smart object", "Five parts, each for a reason"))
V.line("It must remember its program, and the limit: water below thirty percent. So it needs memory.",
       r"It must remember the limit, *30%*. So it needs *memory*.",
       (.45, add("lim", "text", text="limit 30%", x=1150, y=330, size=56, color="yellow")), (.75, ic("me", "memory-stick", 1050, 315, 120, color=1, label="memory", **L)), (.9, hl("me", dur=1.2)))
V.line("You'd like a message on your phone. So it needs a communication unit. And nothing runs without a power source.",
       r"Plus a *communication unit* and a *power source*.",
       (.1, ic("ph", "smartphone", 1700, 480, 140, color="dim", label="you", **L)), (.45, ic("wi", "wifi", 1390, 545, 130, color=4, label="communication", **L)), (.5, ar("b3", [1140, 545], [1300, 545])), (.55, ar("b4", [1480, 520], [1620, 490])), (.85, ic("ba", "battery-full", 1050, 765, 110, color=3, label="power", **L)))
V.line("Count them. Sensor or actuator, processor, memory, communication, power. These five parts make a smart object.",
       r"*Smart object* = sensor/actuator + processor + memory + communication + power",
       (.12, hl("se", dur=1)), (.2, hl("pu", dur=1)), (.32, hl("cp", dur=1)), (.42, hl("me", dur=1)), (.52, hl("wi", dur=1)), (.64, hl("ba", dur=1)), (.85, pip("nod")), gap=.9)
V.line("Now watch it work. The soil has twenty percent. That's below thirty. So the pump starts, and your phone gets a message.",
       r"20% is below 30%, so the pump starts and you get a message.",
       (.2, add("rd", "box", x=610, y=215, w=170, h=84, value="20%", size=54, color="yellow", over=True)), (.32, move("rd", x=965, y=503)), (.42, set_("rd", value="< 30")), (.55, rm("rd")), (.56, pulse("b2")), (.62, hl("pu", dur=1.4)), (.65, pulse("a2")), (.68, ic("dr", "droplets", 520, 620, 90, color=0, over=True)), (.74, move("dr", x=385, y=530)), (.8, set_("pl", color=3)), (.8, pulse("b3")), (.88, pulse("b4")), (.95, set_("ph", color="cyan")), gap=1.1)

# ---- which sensor
Q = [["you want to know", "it measures", "sensor"], ["Is the soil dry?", "humidity", "soil moisture"], ["How strong is the wind?", "flow", "anemometer"], ["Alcohol in the breath?", "chemical", "breathalyser"], ["Is the phone turning?", "rotation", "gyroscope"]]
V.line("In the exam you may have to pick a sensor. Ask: what does it have to measure? Dry soil means humidity, so a soil moisture sensor.",
       r"Pick a sensor by asking: *what does it measure?*",
       (0, clear()), (.15, add("t", "table", rows=Q, x=170, y=280, size=52, rowh=96, colw=[620, 380, 440], n=1)), (.3, hl("t", col=1, dur=2)), (.6, set_("t", n=2)),
       head=("Exam question", "Which sensor fits?"))
V.line("Wind is a flow: an anemometer. Alcohol in the breath is chemical: a breathalyser. A turning phone: a gyroscope.",
       r"Wind: *anemometer*. Breath: *breathalyser*. Rotation: *gyroscope*.",
       (.02, set_("t", n=3)), (.35, set_("t", n=4)), (.72, set_("t", n=5)), gap=.9)
V.line("Now the trap. Someone sits still in a room. A motion sensor sees only movement, so it says: nobody here. You need radar. It detects presence.",
       r"Sitting still: a *motion* sensor misses you, *radar* detects presence.",
       (0, clear()), (.12, ic("man", "armchair", 960, 420, 240, color="dim")), (.14, ic("man2", "user-round", 960, 400, 110, color=2, over=True)), (.28, ic("m1", "activity", 420, 420, 170, color=4, label="motion sensor", ls=46)), (.5, add("n1", "mark", kind="no", x=420, y=660, size=100)), (.55, pip("worried")), (.72, ic("m2", "radar", 1500, 420, 170, color=3, label="radar", ls=46)), (.8, ar("wv", [1390, 420], [1120, 420], color=3)), (.85, pulse("wv")), (.92, add("n2", "mark", kind="yes", x=1500, y=640, size=100)),
       head=("Watch out", "Motion is not presence", 4), gap=.9)

# ---- the core
V.line("Many smart objects together need more. The IoT core has four parts: sensors and actuators, microcontrollers, the Internet connection, and a service platform that manages it all.",
       r"*IoT core*: four parts",
       (0, clear()), *[(f, ic(f"k{i}", n, 330 + 400 * i, 460, 190, color=c)) for i, (f, n, c) in enumerate([(.32, "gauge", "cyan"), (.48, "cpu", 0), (.6, "globe", 2), (.76, "server-cog", 1)])],
       *[(f + .02, add(f"kt{i}", "text", text=w, x=330 + 400 * i, y=650, size=50, align="center", w=380)) for i, (f, w) in enumerate([(.32, "sensors and actuators"), (.48, "micro- controllers"), (.6, "Internet connection"), (.76, "service platform")])], (.92, hl("k3", dur=1.2)),
       head=("The bigger picture", "The IoT core"))

# ---- takeaway
V.line("For full marks, write: a sensor measures and gives a signal. An actuator gets a signal and acts. Add one example each.",
       r"*Sensor*: measures, gives a signal. *Actuator*: gets a signal, acts.",
       (0, clear()), (.2, ic("s", "gauge", 260, 400, 150, color="cyan")), (.25, add("st", "text", text="sensor: world $\\to$ signal", x=400, y=425, size=72)), (.45, ic("a", "fan", 260, 640, 150, color=2)), (.5, add("at", "text", text="actuator: signal $\\to$ world", x=400, y=665, size=72)), (.85, add("sx", "text", text="soil moisture", x=1300, y=425, size=56, color="cyan")), (.9, add("ax", "text", text="pump", x=1300, y=665, size=56, color=2)),
       head=("Remember", "Write the direction and an example", 3))
V.line("And a smart object can sense or act, think, remember, talk, and has its own power.",
       r"*Smart object*: sense or act, think, remember, talk, power",
       (0, rm("s", "st", "a", "at", "sx", "ax")), *[(f, ic(f"z{i}", n, 280 + 340 * i, 440, 170, color=c, label=w, ls=50)) for i, (f, n, c, w) in enumerate([(.25, "gauge", "cyan", "sense or act"), (.45, "cpu", 0, "think"), (.55, "memory-stick", 1, "remember"), (.68, "wifi", 4, "talk"), (.88, "battery-full", 3, "power")])], (.9, pip("cheer")))

V.notes(understand="A sensor turns something in the world into a signal, an actuator turns a signal into something in the world. A smart object joins them with a small computer that decides, remembers and communicates.",
        remember=["Five parts of a smart object: **sensor(s) and/or actuator(s), processing unit, memory, communication unit, power source**.",
                  "IoT core: sensors and actuators, microcontrollers, Internet connectivity, service platform.",
                  "Choose a sensor by what it measures: humidity, flow, chemical, occupancy, motion, rotation, light, temperature ..."],
        trap="Using a motion sensor (PIR) for a person who sits still. Presence is **occupancy**: radar. Also: a relay or a valve is an actuator, not a sensor.",
        check=("An automatic door opens when somebody walks up to it. Name one sensor and one actuator in it, and say for each what goes in and what comes out. Which other four parts does a smart object need?",
               "Sensor: a **motion sensor** (movement in, signal out). Actuator: a **motor** (signal in, movement of the door out). It also needs a **processing unit, memory, a communication unit and a power source**."))
V.save()
