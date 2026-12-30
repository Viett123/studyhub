from dsl import *
V = Video("calc-L1", topic="L1", title="The limit of a function", next="Next: computing limits", poster=1)
left = lambda x: x + 1; right = lambda x: (x - 2)**2 + 3
assert left(2) == 3 == right(2) and [round(left(t), 4) for t in (1.9, 1.99)] == [2.9, 2.99] and [round(right(t), 4) for t in (2.1, 2.01)] == [3.01, 3.0001]
assert -1/abs(-1) == -1 and 1/abs(1) == 1
OX, OY, U, Q = 420, 800, 300, 96               # axes at true scale: 300 px per x, 96 px per y
P = lambda x, y=0: [round(OX + U*x), round(OY - Q*y)]
def dot(id, x, y, c, full=True, r=16): return add(id, "shape", x=P(x, y)[0], y=P(x, y)[1], r=r, fill=1 if full else 0, color=c, over=True)
def road(): return [(.02, add("ax", "line", pts=[P(-.2), P(3.75)], color="dim", width=4)), (.02, add("ay", "line", pts=[P(0, -.3), P(0, 5.7)], color="dim", width=4)),
    (.05, add("c1", "line", pts=curve(left, -.2, 1.945, OX, OY, U, Q), color=0, width=10)), (.05, add("c2", "line", pts=curve(right, 2.055, 3.6, OX, OY, U, Q), color=0, width=10)), (.1, dot("h", 2, 3, "yellow", False))]
car = lambda x, f: dict(x=P(x, f(x))[0], y=P(x, f(x))[1] - 52)

V.line("Here's a road, and there's a hole in it. One small piece is missing. Can you still say how high the road should be there?",
       r"One point is missing. *How high should it be?*",
       *road(), (.4, hl("h", dur=2)), (.03, pip("wave")), (.75, pip("think")), head=("The question", "Where does the road lead?"))
V.line("Send two cars. One comes from the left, one from the right. They get closer and closer to the hole. And both arrive at height three.",
       r"From the left and from the right: *height 3*",
       (.05, add("k1", "icon", name="car", size=90, color=2, over=True, **car(.35, left))), (.07, add("k2", "icon", name="car", size=90, color=3, over=True, **car(3.35, right))), (.3, move("k1", dur=1.6, **car(1.1, left))), (.3, move("k2", **car(2.8, right))), (.52, move("k1", **car(1.8, left))), (.52, move("k2", **car(2.24, right))),
       (.8, add("l3", "line", pts=[P(0, 3), P(1.95, 3)], color="yellow", width=4, dash=True, over=True)), (.82, add("t3", "text", text="3", x=P(0)[0] - 26, y=P(0, 3)[1] + 20, size=60, align="right", color="yellow")), (.85, pip("wow")), head=("The idea", "Two cars, one height"))
V.line("That height is called the limit. x is the position, so we say: the limit is three, as x goes to two.",
       r"*Limit*: the height you are heading for", (.15, hl("t3", dur=1.8)), (.4, add("l2", "line", pts=[P(2, 2.8), P(2)], color="yellow", width=4, dash=True, over=True)), (.42, add("t2", "text", text="2", x=P(2)[0], y=875, size=60, align="center", color="yellow")), (.75, pip("nod")), gap=.8)
V.line("Now somebody puts a stone at height zero. The value at two is zero. Does the road change? No. Both cars still head for three.",
       r"Value $g(2)=0$, but the limit stays *3*",
       (.1, dot("s", 2, 0, 4, True, 20)), (.35, add("sl", "text", text="$g(2)=0$", x=P(2)[0] + 40, y=P(2, .3)[1], size=58, color=4)), (.55, pip("think")), (.75, hl("h", dur=2)), (.85, hl("t3", dur=1.6)), gap=.9)

V.line("This is how we write it. x gets as close to two as you like, but it never is two. So the value at two doesn't matter.",
       r"$x\to2$ means: close to 2, *never equal to 2*",
       (0, clear()), (.03, add("r", "tex", tex=r"\lim_{\cssId{k}{x\to 2}} g(x)=3", x=960, y=430, size=140, align="center")), (.3, hl("r", part="k", dur=2.2)), (.6, pip("nod")), head=("The rule", "Left and right must agree"))
V.line("The small minus means: from the left. The small plus means: from the right. A limit exists only if both sides give the same number.",
       r"Limit exists: *left $=$ right*",
       (.02, add("r1", "tex", tex=r"\lim_{x\to 2^-} g(x)", x=480, y=700, size=96, align="center", color=2)), (.3, add("r2", "tex", tex=r"\lim_{x\to 2^+} g(x)", x=1280, y=700, size=96, align="center", color=3)), (.8, add("eq", "tex", tex=r"=", x=880, y=700, size=110, align="center", color="yellow")), (.88, hl("eq", dur=1.6)), gap=.9)

V.line("The example. In the exam, the same road comes as a formula. It has two pieces, and one extra value at two.",
       r"Find $\lim_{x\to2}g(x)$",
       (0, clear()), (.05, add("g", "tex", tex=r"g(x)=\begin{cases}\cssId{a}{x+1}&x<2\\ \cssId{c}{0}&x=2\\ \cssId{b}{(x-2)^2+3}&x>2\end{cases}", x=150, y=400, size=76)), (.55, hl("g", part="a", color=2, dur=1.2)), (.66, hl("g", part="b", color=3, dur=1.2)), (.85, hl("g", part="c", color=4, dur=1.4)), head=("The example", "One side at a time"))
V.line("From the left, x is smaller than two, so take the first piece. At one point nine it's two point nine. Closer and closer: two plus one, three.",
       r"Left: $x+1\to2+1=$ *3*",
       (.22, hl("g", part="a", color=2, dur=2)), (.42, add("t", "table", rows=[["$x$", "1.9", "1.99", r"$\to 2$"], ["$x+1$", "2.9", "2.99", r"$\to 3$"]], x=150, y=610, size=48, rowh=80, colw=[190, 150, 150, 150], n=2)), (.85, set_("t", mark=[[1, 3]], color=2)), (.88, pip("point")))
V.line("From the right, take the last piece. At two point one, it's three point zero one. Zero squared plus three: also three.",
       r"Right: $(x-2)^2+3\to0^2+3=$ *3*",
       (.1, hl("g", part="b", color=3, dur=2)), (.35, add("t2", "table", rows=[["$x$", "2.1", "2.01", r"$\to 2$"], [r"$(x-2)^2+3$", "3.01", "3.0001", r"$\to 3$"]], x=850, y=610, size=48, rowh=80, colw=[310, 150, 180, 140], n=2)), (.8, set_("t2", mark=[[1, 3]], color=3)))
V.line("Left and right agree. So the limit is three, even though g of two is zero.",
       r"$\lim_{x\to2}g(x)=$ *3*, even though $g(2)=0$", (.3, add("A", "tex", tex=r"\lim_{x\to 2}g(x)=3", x=1190, y=420, size=100, color="yellow")), (.45, hl("A", dur=2)), (.8, pip("cheer")), gap=1)

V.line("Here's how you lose the points. You see x equals two, you put two in, and you write zero. That's the stone, not the road.",
       r"The value at the point is *not* the limit",
       (0, clear()), (.4, add("w", "tex", tex=r"\lim_{x\to 2}g(x)=g(2)=0", x=960, y=400, size=110, align="center")), (.7, cross("w")), (.72, pip("worried")), head=("Watch out", "The stone and the jump", 4))
J = lambda a, b: [960 + 200*a, 690 - 95*b]
V.line("And sometimes the road jumps. Left minus one, right plus one. The cars never meet, so there's no limit at all.",
       r"Left $\neq$ right: the limit *does not exist*",
       (0, clear()), (.05, add("jx", "line", pts=[[360, 690], [1560, 690]], color="dim", width=4)), (.05, add("jy", "line", pts=[[960, 480], [960, 860]], color="dim", width=4)), (.1, add("jf", "tex", tex=r"\frac{x}{|x|}", x=960, y=350, size=96, align="center")), (.3, add("j1", "line", pts=[J(-2.8, -1), [944, 785]], color=2, width=10, over=True)), (.32, add("o1", "shape", x=960, y=785, r=15, fill=0, color=2, over=True)), (.34, add("n1", "text", text="$-1$", x=1000, y=805, size=58, color=2)), (.45, add("j2", "line", pts=[[976, 595], J(2.8, 1)], color=3, width=10, over=True)), (.47, add("o2", "shape", x=960, y=595, r=15, fill=0, color=3, over=True)), (.49, add("n2", "text", text="$1$", x=920, y=615, size=58, align="right", color=3)), (.8, pip("worried")), gap=.9)
V.line("So: go to the point from the left. Go there from the right. Same height? That's the limit. And don't look at the point itself.",
       r"Left, right, same height: *that's the limit*",
       (0, clear()), (.05, add("a1", "text", text="1.  from the left: which height?", x=330, y=390, size=74)), (.25, add("a2", "text", text="2.  from the right: which height?", x=330, y=530, size=74)), (.45, add("a3", "text", text="3.  the same? That's the limit.", x=330, y=670, size=74, color=3)), (.9, pip("cheer")), head=("Remember", "Where is it heading?", 3))
V.notes(understand="The limit is the height the curve is heading for when x comes close to a point. What happens exactly at the point doesn't matter. (In exact words: you can make f(x) as close to L as you like by staying close enough to the point.)",
        remember=["x → a means: x comes close to a, but x ≠ a.", "The limit exists only if left limit = right limit.", "At a break point, use the left piece for the left side and the right piece for the right side."],
        trap="Taking the value g(a) as the limit. The value can be different, or it can be missing.",
        check=("h(x) = 5 − x for x < 1, h(1) = 7, h(x) = 2x + 1 for x > 1. Does the limit at 1 exist?", "Left: 5 − 1 = 4. Right: 2·1 + 1 = 3. They are different, so the limit **does not exist**. The value 7 plays no role."))
assert 5 - 1 == 4 and 2*1 + 1 == 3
V.save()
