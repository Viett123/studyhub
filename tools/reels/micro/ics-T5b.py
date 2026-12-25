from dsl import *
V = Video("ics-T5b", topic="T5", title="I2C: many devices, two wires", part="Part 2 of 2", next="Next: the practice exam", poster=8)

def ic(id, name, x, y, size=130, **k): return add(id, "icon", name=name, x=x, y=y, size=size, **k)
def ln(id, *pts, **k): return add(id, "line", pts=[list(p) for p in pts], **{"color": "dim", **k})
SX = [760, 1130, 1500]; TH = ["sun", "thermometer", "droplet"]; AD = ["8", "9", "10"]
def bus(f=0):                              # small bus on top, for the message part
    e = [(f, ic("m", "microchip", 230, 300, 130, color=2, label="master", ls=40)), (f, ln("sda", (330, 265), (1640, 265), color="cyan", width=8)), (f, ln("scl", (330, 335), (1640, 335), color=1, width=8))]
    for i, x in enumerate(SX):
        x -= 50
        e += [(f, ln(f"da{i}", (x - 25, 265), (x - 25, 400), color="cyan", width=5)), (f, ln(f"dc{i}", (x + 25, 335), (x + 25, 400), color=1, width=5)), (f, ic(f"s{i}", TH[i], x, 460, 110, color="ink")), (f, add(f"n{i}", "text", text=AD[i], x=x + 80, y=480, size=64, color="yellow"))]
    return e
A9, D22 = format(9, "07b"), format(22, "08b"); A12 = format(12, "07b")
assert (A9, A12, D22) == ("0001001", "0001100", "00010110")
SCL = "1111" + "0110" * 4; SDA = "1100" + "".join(b * 4 for b in A9[:4])
TX, TY, PI = 400, 620, 122                 # the byte on the wire

# ---- hook
V.line("Three sensors want to talk to one board. With UART, each of them needs its own pair of wires.",
       r"With UART, *every* sensor needs its own two wires.",
       (0, ic("m", "microchip", 330, 540, 240, color=2, label="board", ls=46)), *[(.1 + .06 * i, ic(f"s{i}", TH[i], 1420, 320 + 210 * i, 130)) for i in range(3)],
       *[(.55 + .12 * i, ln(f"u{i}{k}", (480, 480 + 60 * i + d), (1320, 310 + 210 * i + d), color=c, width=6)) for i in range(3) for k, d, c in [(0, 0, 0), (1, 22, 2)]],
       (.05, pip("wave")), head=("The question", "Do we need all these wires?"))
V.line("I two C uses two wires for all of them together. So how does the board know who is talking?",
       r"*I²C*: two wires for *everyone*. But who is talking?".replace("I²C", r"I$^2$C"),
       (0, clear()), (.02, ic("m", "microchip", 240, 420, 200, color=2, label="board", ls=46)), (.12, ln("sda", (380, 370), (1660, 370), color="cyan", width=9)), (.18, ln("scl", (380, 460), (1660, 460), color=1, width=9)),
       *[(.3 + .05 * i, ln(f"da{i}", (x - 28, 370), (x - 28, 570), color="cyan", width=6)) for i, x in enumerate(SX)], *[(.3 + .05 * i, ln(f"dc{i}", (x + 28, 460), (x + 28, 570), color=1, width=6)) for i, x in enumerate(SX)], *[(.3 + .05 * i, ic(f"s{i}", TH[i], x, 650, 130)) for i, x in enumerate(SX)],
       (.75, pip("think")), gap=.8)

# ---- idea
V.line("One wire carries the data: SDA. The other carries a clock: SCL. Both sides share it, so I two C is synchronous.",
       r"*SDA* = data, *SCL* = clock. A shared clock: *synchronous*.",
       (.12, add("t1", "text", text="SDA data", x=400, y=345, size=52, color="cyan")), (.12, hl("sda", dur=1.2)), (.4, add("t2", "text", text="SCL clock", x=400, y=525, size=52, color=1)), (.42, hl("scl", dur=1.2)), (.9, pip("nod")),
       head=("The idea", "Shared wires, and names"))
V.line("The board is the master. It makes the clock and starts every talk. The sensors are slaves. They answer only when they are called.",
       r"The *master* starts every talk. *Slaves* answer when called.",
       (.1, hl("m", dur=1.5)), (.15, add("mt", "text", text="*master*", x=240, y=640, size=56, align="center")), (.6, add("st", "text", text="*slaves*", x=1130, y=800, size=56, align="center")), *[(.62 + .06 * i, hl(f"s{i}", dur=1.2)) for i in range(3)])
V.line("Everyone hears everything, like in a classroom. So the teacher calls a name. Here the names are numbers: addresses.",
       r"Everyone hears everything, so each slave has an *address*.",
       (.1, pip("point", look=[1130, 650])), (.35, rm("st")), *[(.62 + .1 * i, add(f"n{i}", "text", text=AD[i], x=x, y=815, size=84, align="center", color="yellow")) for i, x in enumerate(SX)], gap=.9)

# ---- one message
V.line("Let's read sensor nine. First the master calls: attention! That's the start condition. The data line falls while the clock is high.",
       r"*START*: SDA falls while SCL is high.",
       (0, clear()), *bus(.01), (.1, hl("n1", dur=1.5)), (.35, add("wd", "wave", bits=SDA, n=4, x=420, y=580, cellw=60, h=90, label="SDA", grid=False, color="cyan")), (.35, add("wc", "wave", bits=SCL, n=4, x=420, y=740, cellw=60, h=90, label="SCL", grid=False, color=1)),
       (.72, hl("wd", cells=[1, 2], dur=2.2)), (.85, hl("wc", cells=[1, 2], dur=1.8)), head=("One message", "The master reads sensor 9"))
V.line("Why does that stand out? Because normal bits change only while the clock is low. So nobody can mix it up with data.",
       r"Normal bits change only while SCL is *low*. So START stands out.",
       (.15, set_("wd", n=20)), (.15, set_("wc", n=20)), (.5, hl("wd", cells=[15, 16], dur=1.8)), (.5, hl("wc", cells=[15, 16], dur=1.8)), (.85, pip("nod")), gap=.8)
V.line("Next, the address: nine, in seven bits. And one more bit for the direction. One means read, zero means write.",
       r"*7 address bits* + 1 bit: read (1) or write (0)",
       (0, rm("wd", "wc")), (.1, add("by", "tiles", cells=list(A9) + ["", ""], x=TX, y=TY, cell=110, gap=12)), (.12, set_("by", mark={i: "yellow" for i in range(7)})), (.2, add("l1", "text", text="address 9", x=TX + 3.5 * PI - 6, y=TY + 172, size=44, align="center", color="yellow")),
       (.55, set_("by", i=7, val="1")), (.58, set_("by", mark={7: 0})), (.62, add("l2", "text", text="read", x=TX + 7 * PI + 55, y=TY + 172, size=44, align="center", color=0)))
V.line("Then, in the ninth clock period, sensor nine pulls the data line low. That's an ack, an acknowledge: I'm here!",
       r"Bit 9: *ACK*. Sensor 9 answers: \"I'm here!\"".replace('\\"', '"'),
       (.15, hl("by", cells=[8], dur=1)), (.3, set_("s1", color=3)), (.32, hl("da1", dur=1.5)), (.42, set_("by", i=8, val="0")), (.45, set_("by", mark={8: 3})), (.55, add("l3", "text", text="ACK", x=TX + 8 * PI + 55, y=TY + 172, size=44, align="center", color=3)), (.8, pip("nod")), gap=.9)
V.line("What if the master calls number twelve? Nobody pulls, so the line stays high: a nack. The master ends with a stop.",
       r"Nobody has address 12: *NACK*. The master sends STOP.",
       (.05, rm("l1", "l3")), (.05, set_("s1", color="ink")), (.1, set_("by", cells=list(A12) + ["1", ""])), (.12, set_("by", mark={8: None})), (.15, add("l1b", "text", text="address 12", x=TX + 3.5 * PI - 6, y=TY + 172, size=44, align="center", color="yellow")),
       (.5, set_("by", i=8, val="1")), (.53, set_("by", mark={8: 4})), (.65, add("l3b", "text", text="NACK", x=TX + 8 * PI + 62, y=TY + 172, size=44, align="center", color=4)), (.6, pip("worried")), gap=.9)
V.line("Back to nine. It's there, so it sends its data, one byte. Now who answers? Always the one who receives. Here, that's the master.",
       r"After every byte the *receiver* answers. Here: the *master*.",
       (0, rm("by", "l1b", "l2", "l3b")), (.05, set_("s1", color=3)), (.2, add("dt", "tiles", cells=list(D22) + [""], x=TX, y=TY, cell=110, gap=12)), (.23, set_("dt", mark={i: 3 for i in range(8)})), (.3, add("k1", "text", text="data from sensor 9:  22 °C", x=TX + 4 * PI - 6, y=TY + 172, size=44, align="center", color=3)),
       (.55, pip("think")), (.7, hl("dt", cells=[8], dur=1.5)), (.88, hl("m", dur=1.8)), (.9, set_("dt", mark={8: 2})), (.92, add("k2", "text", text="master", x=TX + 8 * PI + 70, y=TY + 172, size=44, align="center", color=2)), gap=.9)
V.line("At the end comes the stop condition: the data line rises while the clock is high. Now the wires are free again.",
       r"*STOP*: SDA rises while SCL is high. The bus is free.",
       (0, rm("dt", "k1", "k2")), (.05, set_("s1", color="ink")), (.12, add("wd", "wave", bits="1111001111", x=500, y=580, cellw=100, h=90, label="SDA", grid=False, color="cyan")), (.12, add("wc", "wave", bits="0110011111", x=500, y=740, cellw=100, h=90, label="SCL", grid=False, color=1)), (.45, hl("wd", cells=[5, 6], dur=2.2)), (.62, hl("wc", cells=[5, 6], dur=2)), gap=.9)

# ---- compare
T = [["", "UART", "I$^2$C", "SPI"], ["clock wire", "no", "yes", "yes"], ["type", "asynchronous", "synchronous", "synchronous"], ["devices", "2", "many", "many"], ["chosen by", "-", "address", "own select wire"]]
V.line("Compare. UART has no clock, and it joins only two devices. I two C has a clock, and reaches many devices by address.",
       r"UART: no clock, two devices. I$^2$C: clock, many devices.",
       (0, clear()), (.03, add("t", "table", rows=T, x=170, y=280, size=50, rowh=92, colw=[320, 380, 370, 430], n=1)), (.12, set_("t", n=2)), (.25, set_("t", n=3)), (.4, set_("t", n=4)), (.6, hl("t", col=2, dur=2)), (.85, set_("t", n=5)),
       head=("Compare", "UART, I2C, SPI"))
V.line("SPI also has a clock, but no addresses. Every slave gets its own select wire, so it needs more wires.",
       r"*SPI*: a clock, but one *select wire* per slave.",
       (.05, hl("t", col=3, dur=2)), (.55, hl("t", row=4, col=3, dur=2)), gap=.9)

# ---- trap
V.line("Don't swap start and stop. The clock is high both times. Start falls, like pressing a button down. Stop rises, like letting go.",
       r"*START falls* (press), *STOP rises* (let go).",
       (0, clear()), (.05, add("a1", "wave", bits="10", x=330, y=440, cellw=200, h=130, label="SDA", grid=False, color="cyan")), (.05, add("a2", "wave", bits="11", x=330, y=660, cellw=200, h=130, label="SCL", grid=False, color=1)), (.05, add("b1", "wave", bits="01", x=1130, y=440, cellw=200, h=130, label="SDA", grid=False, color="cyan")), (.05, add("b2", "wave", bits="11", x=1130, y=660, cellw=200, h=130, label="SCL", grid=False, color=1)),
       (.08, add("h1", "text", text="START", x=530, y=370, size=76, align="center", color=3)), (.12, add("h2", "text", text="STOP", x=1330, y=370, size=76, align="center", color=4)), (.25, hl("a2", dur=1)), (.25, hl("b2", dur=1)), (.45, ic("d", "arrow-down", 820, 505, 120, color=3)), (.75, ic("u", "arrow-up", 1600, 505, 120, color=4)), (.1, pip("worried")),
       head=("Watch out", "Down starts, up stops", 4), gap=.9)

# ---- takeaway
V.line("For full marks: SDA carries data, SCL the clock. The master calls an address, and after each byte the receiver sends ack or nack.",
       r"SDA data, SCL clock. *Address*, then *ACK or NACK* from the receiver.",
       (0, clear()), (.02, add("c0", "flow", kind="start", text="START", x=250, y=430, w=240, h=120, size=46, color=3)), (.4, add("c1", "flow", kind="step", text="address + R/W", x=610, y=430, w=360, h=120, size=42, color="yellow")), (.6, add("c2", "flow", kind="step", text="ACK", x=930, y=430, w=160, h=120, size=46)), (.68, add("c3", "flow", kind="step", text="data", x=1150, y=430, w=160, h=120, size=46, color=0)), (.75, add("c4", "flow", kind="step", text="ACK / NACK", x=1410, y=430, w=240, h=120, size=40)), (.82, add("c5", "flow", kind="start", text="STOP", x=1680, y=430, w=200, h=120, size=46, color=4)),
       head=("Remember", "One message, START to STOP", 3))
V.line("And a nack right after the address means: nobody lives here.",
       r"*NACK after the address* = no slave has this address.",
       (.05, hl("c2", dur=2.5)), (.3, add("z", "text", text="address 12 ?   NACK", x=900, y=680, size=88, align="center", color=4)), (.8, pip("cheer")))

V.notes(understand="I²C lets one master talk to many devices over the same two wires. The clock keeps everybody in step, and the address says who is meant.",
        remember=["**SDA** = data, **SCL** = clock, synchronous. START: SDA falls while SCL is high. STOP: SDA rises while SCL is high.",
                  "7-bit address + read/write bit, then ACK/NACK in the **9th clock period**. The **receiver** of each byte answers.",
                  "NACK after the address: no slave has it, the master sends STOP. Standard mode is 100 kbps."],
        trap="Saying the slave always sends the ACK. When the master reads data, the slave sends and the **master** answers.",
        check=("A master wants to **write** one byte to the slave with address 10. Which 8 bits does it send first? Who sends the ACK after these 8 bits, and who after the data byte?",
               "10 in seven bits is 0001010, plus 0 for write: **0001010 0**. Both times the **slave** sends the ACK, because it receives both bytes."))
V.save()
