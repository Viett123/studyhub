from dsl import *
V = Video("ics-D4", topic="D4", title="Character codes and parity", next="Next: Boolean algebra", poster=12)
K = format(ord("K"), "07b"); O = format(ord("O"), "07b")
assert K == "1001011" and O == "1001111" and (K.count("1"), O.count("1")) == (4, 5) and " ".join(format(int(d), "04b") for d in "739") == "0111 0011 1001"
Y = 470
def row(id, b, x, y=Y, **k): return add(id, "tiles", cells=list(b), x=x, y=y, cell=86, gap=8, size=52, bits=True, **k)
def scene(f=0): return [(f, add("pc", "icon", name="laptop", x=230, y=530, size=230, label="you", ls=46)), (f, add("ph", "icon", name="smartphone", x=1690, y=530, size=200, label="friend", ls=46)), (f, add("wire", "line", pts=[[370, 610], [1580, 610]], color="dim", width=8))]
def sent(t, f): return (f, add("in", "text", text=t, x=230, y=370, size=130, align="center", color=0))
def got(t, f, c): return (f, add("out", "text", text=t, x=1690, y=370, size=130, align="center", color=c))

# ---- hook
V.line("You send a friend the letter K. But the wire only carries zeros and ones. How does a K fit through?",
       r"The wire carries only 0 and 1. How does a *K* fit through?",
       *scene(), sent("K", .15), (.02, pip("wave")), (.45, hl("wire", dur=1.6)), (.5, row("q", "???????", 640)), (.85, pip("think")),
       head=("The question", "A letter through a wire"))

# ---- letters are agreed numbers
V.line("Everybody agrees on one list, where each character has a number. Such a list is a character code.",
       r"A *character code*: an agreed list, one number per character",
       (0, clear()), (.1, add("t", "table", rows=[["A", "B", "C", "D", "…", "K"], ["", "", "", "", "", ""]], x=330, y=300, size=76, rowh=130, colw=[210] * 6)),
       *[(f, set_("t", cell=[1, i], val=v)) for f, i, v in ((.4, 0, "65"), (.46, 1, "66"), (.52, 2, "67"), (.58, 3, "68"), (.64, 4, "…"), (.7, 5, "?"))], head=("The idea", "Letters are agreed numbers"))
V.line("In the code called ASCII, capital A is sixty-five. K comes ten letters later, so it's seventy-five.",
       r"*ASCII*: A = 65, so K $=65+10=$ *75*",
       (.3, hl("t", col=0, dur=1.8)), (.6, hl("t", col=5, dur=2)), (.88, set_("t", cell=[1, 5], val="75")), (.9, pip("nod")))
V.line("Now it's just a number, in seven bits: sixty-four, eight, two, one. ASCII always uses seven bits.",
       r"$75=64+8+2+1=$ *100 1011*, 7 bits",
       (.2, row("b", "0000000", 635, 620)), *[(.22, add(f"w{i}", "text", text=str(64 >> i), x=678 + 94 * i, y=755, size=44, align="center", color="dim")) for i in range(7)],
       *[(f, e) for f, i in ((.4, 0), (.5, 3), (.56, 5), (.62, 6)) for e in (set_("b", i=i, val="1"), set_(f"w{i}", text=str(64 >> i), color=2))], gap=.9)

# ---- four codes
T = [["code", "bits", "good for"], ["BCD", "4 per digit", "digits only"], ["EBCDIC", "8", "IBM mainframes"], ["ASCII", "7", "everybody else"], ["Unicode", "16", "every language"]]
V.line("There are four codes to know. The oldest, B C D, stores only decimal digits: four bits for each.",
       r"*BCD*: $739\to$ 0111 0011 1001",
       (0, clear()), (.1, add("t", "table", rows=T, x=260, y=250, size=60, rowh=104, colw=[400, 460, 520], n=1)), (.4, set_("t", n=2)), (.78, hl("t", row=1, col=1, dur=1.6)), head=("Four codes", "From digits to every language"))
V.line("But people write letters too. So I B M made EBCDIC, with eight bits. Most other computers used ASCII, with seven.",
       r"*EBCDIC* (IBM, 1964): 8 bits. *ASCII*: 7 bits",
       (.3, set_("t", n=3)), (.5, hl("t", row=2, col=1, dur=1.5)), (.7, set_("t", n=4)), (.9, hl("t", row=3, col=1, dur=1.5)))
V.line("Seven bits make only one hundred twenty-eight characters. Too few for all languages! So Unicode came: sixteen bits, and it starts with the ASCII list.",
       r"$2^7=128$ is too few. *Unicode*: 16 bits (slides), starts with ASCII",
       (.08, hl("t", row=3, dur=1.8)), (.52, set_("t", n=5)), (.68, hl("t", row=4, col=1, dur=1.5)), (.85, hl("t", row=4, dur=1.5)), gap=.9)

# ---- one flipped bit
V.line("Back to our K. It travels along the wire. Then a bit of noise hits it, and one zero becomes a one.",
       r"Noise flips *one bit* on the way",
       (0, clear()), *scene(.02), sent("K", .05), (.1, row("b", K, 400)), (.3, move("b", x=640)), (.6, add("z", "icon", name="zap", x=1059, y=350, size=150, color="yellow")), (.75, set_("b", i=4, val="1")), (.75, set_("b", mark={4: 4})), (.8, pip("worried")),
       head=("Parity", "One extra bit on guard"))
V.line("Your friend looks it up in the list and reads O. That's a normal letter, so nobody notices the mistake!",
       r"$1001111=79=$ *O*. Nobody notices!",
       (0, rm("z")), (.05, move("b", x=890)), (.45, got("O", .45, 4)[1]), (.8, pip("think")), gap=.8)
V.line("So we send one extra bit along, the parity bit. Even parity means: the total number of ones must be even.",
       r"*Even parity*: data + parity bit have an *even* number of 1s",
       (0, rm("b", "out")), (.05, row("b", K, 400)), (.35, row("p", "?", 1066, mark={0: 3})), (.42, add("pt", "text", text="parity bit", x=1109, y=440, size=48, align="center", color=3)), (.75, hl("b", cells=[0, 3, 5, 6], dur=2)))
V.line("Our K has four ones. Four is already even, so the parity bit is zero.",
       r"Four 1s: already even, parity bit *0*",
       (.08, hl("b", cells=[0, 3, 5, 6], dur=2)), (.3, add("c", "text", text="1s:  4", x=720, y=745, size=84, align="center", color=0)), (.8, set_("p", i=0, val="0")), (.9, pip("nod")))
V.line("Send it again. A bit flips. Now your friend counts five ones. Five is odd, so something must be wrong!",
       r"The friend counts *5* ones: odd, so *error detected*",
       (.05, rm("pt")), (.08, move("b", x=640)), (.08, move("p", x=1306)), (.22, add("z", "icon", name="zap", x=1059, y=350, size=130, color="yellow")), (.3, set_("b", i=4, val="1")), (.3, set_("b", mark={4: 4})), (.4, rm("z")), (.42, move("b", x=800)), (.42, move("p", x=1466)), (.6, hl("b", cells=[0, 3, 4, 5, 6], dur=2)),
       (.68, set_("c", text="1s:  5", color=4)), (.88, add("no", "mark", kind="no", x=1690, y=340, size=90)), gap=.9)
V.line("Odd parity works the same way, only the total must be odd. So for K, the parity bit would be one.",
       r"*Odd parity*: total must be odd. K: 4 + *1* = 5",
       (0, rm("no")), (.02, set_("b", i=4, val="0")), (.02, set_("b", mark={4: None})), (.05, set_("c", text="1s:  4")), (.88, set_("p", i=0, val="1")), (.9, set_("c", text="1s:  4 + 1")))

# ---- limits
V.line("But parity has limits. If two bits flip, the count is even again, and the error slips through.",
       r"*Two* flipped bits: even again, *not detected*",
       (0, clear()), *scene(.02), sent("K", .05), (.08, row("b", K, 600)), (.08, row("p", "0", 1266, mark={0: 3})), (.35, set_("b", i=4, val="1")), (.35, set_("b", mark={4: 4})), (.45, set_("b", i=1, val="1")), (.45, set_("b", mark={1: 4})), (.62, add("c", "text", text="1s:  6", x=920, y=745, size=84, align="center", color=2)), (.75, pip("worried")), (.88, got("o", .88, 4)[1]),
       head=("Watch out", "What parity can't do", 4))
V.line("And it never tells you which bit was wrong. It only says: something is wrong, send it again.",
       r"It says *that* a bit is wrong, never *which one*",
       (0, set_("b", i=1, val="0")), (0, set_("b", mark={1: None})), (0, rm("c")), (.05, set_("out", text="?", color=4)),
       (.1, hl("b", dur=2.5)), (.75, add("back", "arrow", **{"from": [1560, 680], "to": [390, 680]}, color=2, width=8, over=True)))
V.line("To find the parity bit, count the ones, and add a zero or a one to make the total even. It catches one flipped bit, not two.",
       r"*Count the 1s*, make the total even. Catches *one* flip, not two",
       (0, clear()), (.08, row("b", "1101000", 480, 380)), (.2, hl("b", cells=[0, 1, 3], dur=2)), (.25, add("c", "text", text="1s:  3", x=861, y=620, size=100, align="center", color=0)), (.52, row("p", "1", 1156, 380, mark={0: 3})), (.6, set_("c", text="1s:  3 + 1 = 4")), (.95, pip("cheer")),
       head=("Remember", "Count the ones", 3))

assert "1010111".count("1") == 5 and "11000101".count("1") == 4
V.notes(understand="A character code is an agreed list: every character has a number, and the number is sent as bits. A parity bit makes the number of 1s even (or odd), so the receiver can see that one bit was flipped.",
        remember=["In the order of the slides: BCD (4 bits per digit), EBCDIC (8 bits, IBM), ASCII (7 bits), Unicode (16 bits on the slides, every language). Real Unicode is larger today.",
                  "ASCII: A = 65, a = 97, so a small letter is the capital + 32.",
                  "Even parity: the bit makes the total number of 1s even. Odd parity: always the opposite bit."],
        trap="Believing parity finds every error. It detects one flipped bit (any odd number), misses two, and cannot say which bit is wrong. And BCD is not binary: 25 in BCD is 0010 0101.",
        check=("Find the even and the odd parity bit for 1010111. Then: a receiver with even parity gets 11000101 (parity bit included). Is an error detected?",
               "1010111 has five 1s: even parity bit **1**, odd parity bit **0**. 11000101 has four 1s, which is even: **no error detected** (two flipped bits would still be possible)."))
V.save()
