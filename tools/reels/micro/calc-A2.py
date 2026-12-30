from dsl import *
V = Video("calc-A2", topic="A2", title="Maxima and minima on an interval", next="Next: related rates", poster=0)
h = lambda x: x**3 + x*x - 8*x + 5; assert (h(-1), h(2), round(h(4/3), 2)) == (13, 1, -1.52) and abs(3*(4/3)**2 + 2*4/3 - 8) < 1e-9
f = lambda x: 2*x**3 - 3*x*x - 12*x + 1; assert [f(x) for x in (-2, -1, 2, 3)] == [-3, 8, -19, -8] and 6*1 + 6 - 12 == 0 and 6*4 - 12 - 12 == 0
O = (640, 750, 300, 30); C = lambda x: [round(O[0] + O[2]*x), round(O[1] - O[3]*h(x))]
def road(t0=0):
    return [(t0, add("ax", "line", pts=[[300, 750], [1310, 750]], color="dim", width=5)), (t0 + .02, add("w1", "line", pts=[[340, 800], [340, 300]], color=1, width=9, over=True)), (t0 + .02, add("w2", "line", pts=[[1240, 800], [1240, 300]], color=1, width=9, over=True)),
            (t0 + .06, add("c", "line", pts=curve(h, -1, 2, *O), color=0, width=9, over=True))]

V.line("A road between two fences. Where is its highest point? Most people say: where the slope is zero. Is that right?",
       r"Is the highest point where the *slope is 0*?", *road(.02), (.3, pip("wave")), (.62, add("q", "tex", tex=r"f'(x)=0\;?", x=1530, y=430, size=84, align="center", color="cyan")), (.85, pip("think")),
       head=("The question", "Where is the highest point?"))
V.line("The slope is zero down here. That's the lowest point. The highest one is at the left fence, and there the road is steep.",
       r"The top is at the *fence*, and the slope there is not 0",
       (.05, add("lo", "shape", x=C(4/3)[0], y=C(4/3)[1], r=15, fill=1, color=3, over=True)), (.12, add("fl", "line", pts=[[C(4/3)[0] - 130, C(4/3)[1]], [C(4/3)[0] + 130, C(4/3)[1]]], color=3, width=5, over=True)), (.5, add("hi", "shape", x=C(-1)[0], y=C(-1)[1], r=17, fill=1, color="yellow", over=True)), (.6, cross("q")), (.65, pip("wow", look=C(-1))), gap=.9)

V.line("So where can a highest or lowest point be? There are only three kinds of places. One: the slope is zero, like on top of a hill.",
       r"1. The slope is 0: $f'(x)=0$",
       (0, clear()), (.45, add("a", "line", pts=curve(lambda x: 1 - x*x, -1.25, 1.25, 400, 600, 170, 170), color=0, width=9)), (.6, add("al", "line", pts=[[290, 430], [510, 430]], color=3, width=6, over=True)), (.7, add("at", "text", text="slope 0", x=400, y=790, size=56, align="center", color=3)), head=("The idea", "Only three kinds of places"))
V.line("Two: there's a sharp corner, so there's no slope at all. One and two together are called critical numbers. And three: at an end, a fence.",
       r"$f'=0$ or no slope: *critical numbers*. And the *ends*.",
       (.02, add("b", "line", pts=[[750, 700], [930, 430], [1110, 700]], color=0, width=9)), (.12, add("bt", "text", text="no slope", x=930, y=790, size=56, align="center", color=3)), (.4, add("br", "shape", kind="rect", x=665, y=610, w=1010, h=520, fill=.05, dash=True, color="cyan", over=True)), (.45, add("bl", "text", text="critical numbers", x=665, y=320, size=54, align="center", color="cyan")),
       (.75, add("e", "line", pts=curve(lambda x: x*x, 0, 1.3, 1220, 700, 154, 160), color=0, width=9)), (.76, add("ew", "line", pts=[[1420, 740], [1420, 360]], color=1, width=9, over=True)), (.82, add("et", "text", text="an end", x=1370, y=790, size=56, align="center", color=1)), (.85, pip("point")), gap=.9)

V.line("That gives you a simple method. Differentiate. Collect the critical numbers inside the interval. Add both ends. Put all of them into f, and compare.",
       r"Critical numbers inside $+$ both ends, into $f$, *compare*",
       (0, clear()), (.17, add("a", "text", text=r"1.  $f'(x)=0$: critical numbers inside", x=300, y=400, size=74)), (.5, add("b", "text", text=r"2.  add both ends", x=300, y=550, size=74)), (.68, add("c", "text", text=r"3.  put them into $f$ and compare", x=300, y=700, size=74)), (.9, pip("nod")), head=("The method", "Collect and compare"))

V.line("An exam example. Find the largest and the smallest value of this function between minus two and three.",
       r"Largest and smallest value on $[-2,3]$",
       (0, clear()), (.1, add("s", "steps", lines=[[r"f(x)&=2x^3-3x^2-12x+1", ""], [r"f'(x)&=6x^2-6x-12", ""], [r"&=6(x-2)(x+1)", ""], [r"x&=2\quad\text{or}\quad x=-1", ""]], x=230, y=360, size=76, lh=.5)), (.2, pip("write")), head=("The example", "Four values to compare"))
V.line("Differentiate: six x squared, minus six x, minus twelve. Take six out and factor. It's zero at two and at minus one. Both are inside.",
       r"$f'(x)=0$ at $x=2$ and $x=-1$, *both inside*", (.05, set_("s", n=2)), (.4, set_("s", n=3)), (.62, set_("s", n=4)), (.8, hl("s", line=3, dur=1.6)), (.85, pip("nod")))
V.line("Now a table: both ends and both critical numbers. Put them into f, not into f prime. You get minus three, eight, minus nineteen and minus eight.",
       r"Into $f$, *not* into $f'$",
       (0, clear()), (.03, add("t", "table", rows=[["$x$", "$-2$", "$-1$", "$2$", "$3$"], ["", "end", "critical", "critical", "end"], ["$f(x)$", "", "", "", ""]], x=230, y=340, size=64, rowh=130, colw=[260, 270, 270, 270, 270], n=2, vline=1)), (.3, set_("t", n=3)),
       (.6, set_("t", cell=[2, 1], val="$-3$")), (.68, set_("t", cell=[2, 2], val="$8$")), (.77, set_("t", cell=[2, 3], val="$-19$")), (.88, set_("t", cell=[2, 4], val="$-8$")))
V.line("Eight is the largest, minus nineteen is the smallest. The maximum is eight at minus one, the minimum is minus nineteen at two.",
       r"Maximum *8* at $x=-1$, minimum *−19* at $x=2$", (.05, set_("t", mark=[[2, 2]], color=3)), (.2, set_("t", mark=[[2, 3]], color=2)), (.6, pip("cheer")), gap=1)

V.line("Back to our road. If you forget the ends, you only have one number, and you miss the top completely. It was thirteen, at the fence.",
       r"Without the ends you miss the *13*",
       (0, clear()), *road(.02), (.35, add("lo", "shape", x=C(4/3)[0], y=C(4/3)[1], r=15, fill=1, color=3, over=True)), (.4, add("ll", "text", text="$-1.52$", x=C(4/3)[0], y=C(4/3)[1] + 78, size=56, align="center", color=3)), (.72, add("hi", "shape", x=C(-1)[0], y=C(-1)[1], r=17, fill=1, color="yellow", over=True)), (.78, add("hl", "text", text="13", x=C(-1)[0] + 40, y=C(-1)[1] + 6, size=64, color="yellow")), (.5, pip("worried")),
       head=("Watch out", "Don't forget the ends", 4))
V.line("And a critical number outside the interval doesn't count. So write this on your paper: critical numbers inside, both ends, compare.",
       r"*Critical numbers inside, both ends, compare*",
       (0, clear()), (.05, add("o", "text", text="outside the interval: leave it out", x=960, y=400, size=70, align="center", color=4)), (.5, add("a", "text", text="critical numbers inside", x=960, y=560, size=80, align="center")), (.65, add("b", "text", text="+  both ends", x=960, y=690, size=80, align="center", color=1)), (.88, pip("cheer")), head=("Remember", "Both fences count", 3))
V.notes(understand="On a closed interval, the highest and the lowest point can only be where the slope is 0, where there is no slope, or at an end. So you collect those few x values and compare them.",
        remember=["Critical numbers: f′(x) = 0 or f′(x) doesn't exist.", "Put the critical numbers inside the interval and both ends into f, then compare.", "Word problem: first write what should be largest or smallest as a formula with one letter."],
        trap="Forgetting the ends of the interval, or putting the numbers into f′ instead of f.",
        check=("Find the largest and smallest value of f(x) = x³ − 6x² + 5 on [−3, 5].", "f′(x) = 3x² − 12x = 3x(x − 4), so x = 0 and x = 4. f(−3) = −76, f(0) = 5, f(4) = −27, f(5) = −20. Largest **5**, smallest **−76**."))
assert [x**3 - 6*x*x + 5 for x in (-3, 0, 4, 5)] == [-76, 5, -27, -20]
V.save()
