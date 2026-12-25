from dsl import *
V = Video("ics-T5a", topic="T5", title="UART: talking without a clock", part="Part 1 of 2", next="Next: I2C, many devices on two wires", poster=12)

O = "01001111"                             # 'O' = 79; on the wire lowest bit first: 11110010
FR = "10" + O[::-1]                        # idle, start, data
WX, WY, CW, WH = 180, 545, 120, 150        # the frame wave
cx = lambda i: WX + CW * i + CW // 2       # centre of cell i
def bar(id, a, b, col): return add(id, "line", pts=[[WX + CW * a + 8, WY - 88], [WX + CW * b - 8, WY - 88]], color=col, width=10)
def ends(y=430): return [(0, add("bd", "icon", name="microchip", x=250, y=y, size=230, label="sensor board", ls=42, color=2)), (.02, add("lp", "icon", name="laptop", x=1670, y=y, size=230, label="laptop", ls=42, color=0))]

DATA = ["", "", "", "data", "bits", "", "", ""]

# ---- hook
V.line("A sensor board sends your laptop one letter over one wire. High means one, low means zero.",
       r"One wire: *high* means 1, *low* means 0.",
       *ends(), (.3, add("w", "arrow", **{"from": [420, 430], "to": [1500, 430]}, color="dim", width=8)), (.45, pulse("w")),
       (.6, rm("w")), (.62, add("w0", "wave", bits="10", x=460, y=355, cellw=500, h=150, grid=False, over=["1", ""], under=["", "0"], size=64)),
       (.1, pip("wave")), head=("The question", "Where does the letter begin?"))
V.line("Now it stays high for a while. Is that a single one? Four ones? Or is nobody talking?",
       r"The wire stays high. One 1? Four 1s? *Or silence?*",
       (0, rm("w0")), (.03, add("w1", "wave", bits="11", x=460, y=355, cellw=500, h=150, grid=False)),
       (.38, add("a1", "text", text="1 ?", x=560, y=740, size=84, align="center")), (.6, add("a2", "text", text="1 1 1 1 ?", x=960, y=740, size=84, align="center")), (.82, add("a3", "text", text="silence ?", x=1400, y=740, size=84, align="center", color="dim")),
       (.85, pip("think")), gap=.8)

# ---- idea
V.line("You can't tell, because you don't know how long one bit lasts. One fix is a clock on a second wire: one tick, one bit.",
       r"One fix: a second wire with a *clock*. One tick, one bit.",
       (0, rm("a1", "a2", "a3")), (.45, add("ck", "wave", bits="01010101", x=460, y=640, cellw=125, h=120, color=2, grid=False, label="clock")), (.44, rm("w1")), (.46, add("w2", "wave", bits="1111", x=460, y=355, cellw=250, h=150, over=["1", "1", "1", "1"], size=60, dur=2.2)),
       (.78, hl("w2", cells=[0], dur=.5)), (.84, hl("w2", cells=[1], dur=.5)), (.9, hl("w2", cells=[2], dur=.5)), (.96, hl("w2", cells=[3], dur=.6)),
       head=("The idea", "How do both sides keep in step?"))
V.line("That's synchronous: both share one clock. UART saves that second wire. No shared clock means asynchronous.",
       r"Shared clock: *synchronous*. No clock wire: *asynchronous*, like UART.",
       (.1, hl("ck", dur=1.5)), (.55, cross("ck")), (.9, rm("ck")), (.92, add("nm", "text", text="*U*niversal *A*synchronous *R*eceiver *T*ransmitter", x=960, y=740, size=58, align="center")), gap=1.1)
V.line("So each side uses its own watch, and they agree on one speed before they start: the baud rate.",
       r"Each side has its *own watch*, set to the same speed: the *baud rate*.",
       (0, rm("nm", "w2")), (.12, add("t1", "icon", name="timer", x=250, y=675, size=120, color="yellow")), (.2, add("t2", "icon", name="timer", x=1670, y=675, size=120, color="yellow")),
       (.5, add("sp", "text", text="*9600* baud", x=960, y=440, size=110, align="center")), (.55, add("s1", "arrow", **{"from": [640, 480], "to": [345, 640]}, color="yellow")), (.55, add("s2", "arrow", **{"from": [1280, 480], "to": [1575, 640]}, color="yellow")), (.8, pip("point", look=[960, 440])))
V.line("Here that means nine thousand six hundred bits each second. So one bit lasts about a hundred and four microseconds.",
       r"One bit lasts $\frac{1}{9600}$ s $\approx$ *104 $\mu$s*.",
       (.5, add("bt", "tex", tex=r"\tfrac{1}{9600}\,\text{s}\approx 104\,\mu\text{s}", x=960, y=715, size=88, align="center")), gap=.9)

# ---- the frame
V.line("The laptop must also know when to start counting. So while nobody talks, the wire rests high.",
       r"Nobody talks: the wire rests *high* (idle).",
       (0, clear()), (0, add("bd", "icon", name="microchip", x=250, y=310, size=130, color=2)), (0, add("lp", "icon", name="laptop", x=1670, y=310, size=130, color=0)), (.05, add("w", "arrow", **{"from": [360, 310], "to": [1560, 310]}, color="dim", width=6)), (.3, add("fr", "wave", bits=FR + "11", n=1, x=WX, y=WY, cellw=CW, h=WH, over=["idle", "start"] + DATA + ["stop", "idle"], under=[""] + list("0" + O[::-1] + "1") + [""], size=44, dur=1)),
       head=("The frame", "Wrap the letter so it can be found"))
V.line("Then the board pulls it low for one bit: the start bit. That drop says: start your watch now.",
       r"*Start bit*: the wire drops to 0. Start your watch!",
       (.12, set_("fr", n=2)), (.14, pulse("w")), (.45, bar("b1", 1, 2, 2)), (.75, add("tm", "icon", name="timer", x=cx(1), y=820, size=96, color="yellow")), (.8, pip("nod")))
V.line("Now the letter, a capital O. Its code is seventy-nine. Here it is in eight bits.",
       r"The letter O is 79, in bits: *0100 1111*.",
       (0, rm("bd", "lp", "w")), (.1, add("ch", "text", text="*O* = 79 =", x=750, y=350, size=80, align="right")), (.5, add("by", "tiles", cells=list(O), x=790, y=275, cell=96, bits=True)))
V.line("UART sends the lowest bit first, the one on the right. So read the byte from right to left.",
       r"*Lowest bit first*: read the byte from *right to left*.",
       (.2, hl("by", cells=[7], dur=1.6)), (.55, add("ar", "arrow", **{"from": [1630, 415], "to": [790, 415]}, color="yellow", width=8)), (.75, pulse("ar")))
V.line("One, one, one, one. Then zero, zero, one, zero.",
       r"On the wire: *1 1 1 1 0 0 1 0*",
       (0, set_("fr", n=6)), (0, hl("by", cells=[4, 5, 6, 7], dur=1.2)), (.5, set_("fr", n=10)), (.5, hl("by", cells=[0, 1, 2, 3], dur=1.4)), (.9, bar("b2", 2, 10, 0)), gap=.9)
V.line("Look at the four ones: a flat line again. But now the watch ticks four times, so the laptop knows: four ones.",
       r"A flat line again, but *four ticks* of the watch: four 1s.",
       (.1, hl("fr", cells=[2, 3, 4, 5], dur=1.2)), (.45, move("tm", x=cx(2))), (.52, move("tm", x=cx(3))), (.59, move("tm", x=cx(4))), (.66, move("tm", x=cx(5))),
       (.47, hl("fr", cells=[2], dur=.5)), (.54, hl("fr", cells=[3], dur=.5)), (.61, hl("fr", cells=[4], dur=.5)), (.68, hl("fr", cells=[5], dur=.8)), (.85, pip("nod")), gap=.9)
V.line("Last, the stop bit: high for one bit. So the next start bit is a clear drop again.",
       r"*Stop bit*: back to 1, so the next start is a *clear drop* again.",
       (.05, move("tm", x=cx(10))), (.1, set_("fr", n=12)), (.45, bar("b3", 10, 11, 3)), (.65, hl("fr", cells=[10], dur=1.5)))
V.line("This format is eight N one: eight data bits, no parity, one stop bit.",
       r"*8N1*: 8 data bits, *N*o parity, 1 stop bit.",
       (0, rm("ar", "tm")), (.2, rm("ch", "by")), (.24, add("f8", "text", text="8 N 1", x=960, y=370, size=130, align="center")), (.45, hl("b2", dur=1.2)), (.82, hl("b3", dur=1.2)), gap=.9)

# ---- parity
OV = ["idle", "start"] + DATA + ["parity", "stop", "idle"]
BAD = FR[:6] + "1" + FR[7:] + "111"        # the first 0 of the data flips to 1
assert (FR[2:] + "1").count("1") == 6 and BAD[2:11].count("1") == 7
V.line("You can add a parity bit. Even parity makes the number of ones even. O has five, so the parity bit is one.",
       r"*Even parity* (8E1): O has five 1s, so the parity bit is *1*.",
       (.1, rm("fr", "b3")), (.12, add("fp", "wave", bits=FR + "111", x=WX, y=WY, cellw=CW, h=WH, over=["idle", "start"] + DATA + ["parity", "stop", "idle"], under=[""] + list("0" + O[::-1] + "11") + [""], size=40, dur=.4)), (.14, bar("b4", 10, 11, 1)), (.14, bar("b3", 11, 12, 3)),
       (.3, set_("f8", text="8 *E* 1")), (.62, hl("fp", cells=[2, 3, 4, 5, 8], dur=1.6)), (.88, hl("fp", cells=[10], dur=1.4)),
       head=("One extra bit", "Parity catches a flipped bit"))
V.line("If one bit flips on the way, the count turns odd, and the laptop sees the error.",
       r"One bit flips: the count turns *odd*, so the laptop sees an error.",
       (.12, rm("fp")), (.13, add("fq", "wave", bits=BAD, x=WX, y=WY, cellw=CW, h=WH, over=OV, under=[""] + list(BAD[1:12]) + [""], size=40, dur=.1)), (.16, add("fl", "shape", kind="rect", w=CW, h=WH + 90, x=cx(6), y=WY + 98, color=4, over=True)), (.05, add("nn", "text", text="6 ones", x=480, y=830, size=68, align="center", color=3)), (.4, add("na", "arrow", **{"from": [650, 808], "to": [830, 808]}, color="dim")), (.5, add("n2", "text", text="7 ones", x=1000, y=830, size=68, align="center", color=4)), (.75, add("nx", "mark", kind="no", x=1200, y=808, size=64)), gap=.9)

# ---- exam example
V.line("The exam asks: nine thousand six hundred baud, eight N one. How many bytes per second?",
       r"*9600 baud, 8N1*: how many bytes per second?",
       (0, clear()), (.15, add("q", "text", text="9600 baud, 8N1", x=960, y=330, size=92, align="center")), (.65, add("q2", "text", text="? bytes per second", x=960, y=560, size=92, align="center", color="dim")), (.8, pip("think")),
       head=("Exam question", "How fast is it really?"))
V.line("Count the whole frame: one start bit, eight data bits, one stop bit. Ten bits for one byte.",
       r"One byte travels as $1+8+1=$ *10 bits*.",
       (0, rm("q2")), (.05, add("s", "tiles", cells=list("0" + O[::-1] + "1"), x=455, y=410, cell=92, gap=10)), (.25, set_("s", mark={0: 2})), (.45, set_("s", mark={i: 0 for i in range(1, 9)})), (.65, set_("s", mark={9: 3})),
       (.82, add("c1", "tex", tex=r"1+8+1=10\ \text{bits}", x=960, y=615, size=88, align="center")))
V.line("So divide by ten: nine hundred sixty bytes per second.",
       r"$9600 / 10 =$ *960 bytes per second*",
       (.3, add("c2", "tex", tex=r"\frac{9600}{10}=960\ \text{bytes/s}", x=960, y=790, size=88, align="center")), (.9, pip("nod")), gap=1.1)
V.line("Don't divide by eight. The start and stop bits take time too. With parity, divide by eleven.",
       r"Not 8! Start and stop take time too. With parity: *11 bits*.",
       (0, rm("q", "s", "c1", "c2")), (.05, add("t", "tex", tex=r"\frac{9600}{8}=1200", x=960, y=400, size=100, align="center")), (.22, cross("t")), (.35, pip("worried")),
       (.45, add("r1", "tex", tex=r"\text{8N1:}\quad 9600/10", x=960, y=610, size=88, align="center", color=3)), (.75, add("r2", "tex", tex=r"\text{8E1:}\quad 9600/11", x=960, y=760, size=88, align="center", color=3)),
       head=("Watch out", "Ten bits, not eight", 4), gap=.9)

# ---- takeaway
V.line("So draw it like this: start low, data from the lowest bit, parity if there is one, stop high.",
       r"Start *low*, data *lowest bit first*, parity if used, stop *high*.",
       (0, clear()), (.05, add("fz", "wave", bits=FR + "111", n=1, x=WX, y=420, cellw=CW, h=WH, over=["idle", "start"] + DATA + ["parity", "stop", "idle"], under=[""] + list("0" + O[::-1] + "11") + [""], size=40, dur=.3)),
       (.2, set_("fz", n=2)), (.35, set_("fz", n=10)), (.7, set_("fz", n=11)), (.85, set_("fz", n=13)),
       head=("Remember", "How to draw the frame", 3))
V.line("No shared clock. Just an agreed speed, and one drop that says: start counting.",
       r"No shared clock: *an agreed speed* and *one drop* to start.",
       (.35, add("e1", "text", text="agreed speed", x=560, y=780, size=76, align="center", color="yellow")), (.6, add("e2", "text", text="+  one drop", x=1180, y=780, size=76, align="center", color=2)), (.62, hl("fz", cells=[1], dur=2.5)), (.8, pip("cheer")))

V.notes(understand="UART sends bits one after another without a clock wire. Both sides use the same speed (baud rate), and the drop of the start bit tells the receiver when to begin counting bit times. It uses two wires, one per direction: TX sends, RX receives.",
        remember=["Frame: idle high → **start bit 0** → data bits, **lowest bit first** → parity (optional) → **stop bit 1**.",
                  "**Asynchronous** = no shared clock (UART, RS-232, USB). **Synchronous** = shared clock line (I²C, SPI).",
                  "8N1 = 10 bits per byte, 8E1 = 11 bits per byte. Time = bytes × bits per frame / baud rate."],
        trap="Dividing the baud rate by 8. 9600 / 8 = 1200 is wrong; with 8N1 every byte needs 10 bits, so 9600 / 10 = 960 bytes per second.",
        check=("The letter T has code 84 = 01010100. Write its 8E1 frame bit by bit. How long do 480 such letters take at 19200 baud?",
               "Start **0**, data lowest bit first **00101010**, parity **1** (three 1s, so one more makes four), stop **1**. That is 11 bits per letter: 480 × 11 = 5280 bits, and 5280 / 19200 = **0.275 s**."))
V.save()
