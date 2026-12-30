from math import sqrt
from dsl import *
V = Video("calc-A1", topic="A1", title="Related rates", next="Next: the Mean Value Theorem", poster=1)
assert [round(sqrt(100 - x*x), 2) for x in (6, 7, 8, 9)] == [8, 7.14, 6, 4.36] and -(2*6*1)/(2*8) == -.75
X0, Y0, U = 330, 850, 58
T = lambda x: [X0, round(Y0 - U*sqrt(100 - x*x)), X0 + round(U*x), Y0]
def scene(x, t=0): a = T(x); return [(t, add("wall", "line", pts=[[X0, 250], [X0, Y0]], color="dim", width=8)), (t, add("fl", "line", pts=[[X0, Y0], [1010, Y0]], color="dim", width=8)), (t + .03, add("lad", "poly", pts=[[X0, Y0], a[:2], a[2:]], color=2, over=True))]
to = lambda x, dur=1.2: set_("lad", flat=[X0, Y0] + T(x), dur=dur)

V.line("A ladder, ten metres long, leans on a wall. Its foot slides away at one metre per second. How fast does the top come down?",
       r"Foot: 1 m/s. *How fast does the top fall?*", *scene(4), (.12, add("ten", "text", text="10 m", x=560, y=520, size=60, color=2)), (.45, rm("ten")), (.46, to(6, 2)), (.6, add("fo", "text", text="1 m/s", x=X0 + 6*U + 40, y=820, size=56, color="cyan")), (.8, add("tq", "text", text="?", x=230, y=430, size=110, color=4)), (.1, pip("wave")), (.85, pip("think")),
       head=("The question", "How fast does the top fall?"))
V.line("Also one metre per second? Let's watch. Every second the foot moves by one. But the top drops by zero point eight six, then one point one four, then one point six four.",
       r"The top gets *faster and faster*",
       (.02, rm("tq", "fo")), (.2, add("t", "table", rows=[["foot", "top"], ["6", "8"], ["7", "7.14"], ["8", "6"], ["9", "4.36"]], x=1080, y=270, size=56, rowh=94, colw=[230, 260], n=2)), (.5, to(7, .7)), (.52, set_("t", n=3)), (.66, to(8, .7)), (.68, set_("t", n=4)), (.84, to(9, .7)), (.86, set_("t", n=5)), (.92, pip("wow")), gap=.9)

V.line("So the two speeds are different. But they belong together, because the ladder keeps its ten metres. The lengths are linked. So the speeds are linked too.",
       r"Linked *lengths* give linked *speeds*",
       (0, clear()), *scene(6, .02), (.05, add("x", "tex", tex="x", x=X0 + 3*U, y=Y0 - 22, size=76, color="cyan", align="center")), (.05, add("y", "tex", tex="y", x=X0 - 55, y=Y0 - 4*U, size=76, color=4, align="center")), (.38, add("ten", "text", text="10", x=560, y=560, size=66, color=2)), (.42, hl("lad", dur=1.4)), (.62, add("a", "text", text="lengths linked", x=1090, y=430, size=62)), (.82, add("b", "text", text="speeds linked", x=1090, y=590, size=62, color="cyan")), (.7, pip("point")),
       head=("The idea", "The ladder ties them together"))
V.line("The link is a right triangle, so Pythagoras. x squared plus y squared is ten squared, one hundred. That's true at every moment.",
       r"True *at every moment*: $x^2+y^2=100$", (.05, rm("a", "b")), (.35, add("eq", "tex", tex=r"x^2+y^2=100", x=1050, y=500, size=96)), (.75, hl("eq", dur=1.8)), (.8, pip("nod")), gap=.8)

V.line("Now differentiate both sides by time. x itself changes with time. So x squared gives two x, times the speed of x. That's the chain rule.",
       r"By *time*: $x^2$ gives $2x\cdot x'$",
       (0, clear()), (.02, add("s", "steps", lines=[[r"x^2+y^2&=100", ""], [r"2x\,x'+2y\,y'&=0", ""], [r"2\cdot6\cdot1+2\cdot8\cdot y'&=0", ""], [r"y'&=-\frac{12}{16}=-0.75", ""]], x=230, y=380, size=88, lh=.55)), (.3, card(r"$x'$: speed of the foot", r"$y'$: speed of the top", y=270, size=48, span=1)), (.6, set_("s", n=2)), (.65, pip("write")),
       head=("The example", "Link, differentiate, then numbers"))
V.line("The same for y. And one hundred never changes, so its derivative is zero.",
       r"$2x\,x'+2y\,y'=0$", (.2, hl("s", line=1, dur=2)))
V.line("Only now the numbers. The foot is six metres from the wall. Then the top is at eight, because thirty-six plus sixty-four is one hundred.",
       r"$x=6$, so $y=8$. And $x'=1$.", (.25, card(r"$x=6,\;\; x'=1$", r"$y=\sqrt{100-36}=8$", y=270, size=54, color="cyan")), (.8, set_("s", n=3)), (.7, pip("point")))
V.line("Twelve plus sixteen y prime is zero. So y prime is minus zero point seven five. The minus says: the top goes down.",
       r"$y'=-0.75$: the top *falls* at 0.75 m/s", (.35, set_("s", n=4)), (.5, hl("s", line=3, dur=2)), (.85, pip("cheer")), gap=1)

V.line("The usual mistake: putting six and eight in too early. Then you have thirty-six plus sixty-four is one hundred. Differentiate that, and you get zero equals zero.",
       r"Numbers too early: $0=0$",
       (0, clear()), (.18, add("b", "steps", lines=[[r"6^2+8^2&=100", ""], [r"0&=0", ""]], x=330, y=480, size=110, lh=.7)), (.8, set_("b", n=2, )), (.85, pip("worried")), head=("Watch out", "Numbers too early", 4))
V.line("That's like a photo of the ladder. On a photo nothing moves, so there's no speed. Only things that never change, like the ten metres, may go in early.",
       r"A number is a *photo*: nothing moves", (.02, cross("b")), (.1, add("cam", "icon", name="camera", x=1330, y=480, size=230, color="cyan")), (.75, add("ok", "text", text="10 m never changes: fine", x=1330, y=700, size=52, align="center", color=3)), gap=.9)
V.line("So: draw it and name what changes. Link it. Differentiate by time. And the numbers come last.",
       r"Draw, link, differentiate, *numbers last*",
       (0, clear()), (.05, add("a", "text", text="1.  draw it, name what changes", x=330, y=360, size=74)), (.38, add("b", "text", text="2.  write the link", x=330, y=490, size=74)), (.55, add("c", "text", text="3.  differentiate by time", x=330, y=620, size=74)), (.78, add("d", "text", text="4.  numbers last", x=330, y=750, size=74, color=3)), (.85, pip("cheer")), head=("Remember", "Numbers come last", 3))
V.notes(understand="Two things change together because an equation links them. Differentiate that equation by time and you get a link between their speeds.",
        remember=["Link first, differentiate second, numbers last.", "Every changing letter brings its own speed: (x²)′ = 2x·x′.", "Cone: use r and h to get one letter before you differentiate."],
        trap="Putting numbers in for things that change before you differentiate. Then every speed becomes 0.",
        check=("A circle grows so that its radius increases by 0.5 m/s. How fast does the area grow when r = 4 m?", "A = πr², so A′ = 2πr·r′ = 2π·4·0.5 = **4π ≈ 12.6 m²/s**."))
V.save()
