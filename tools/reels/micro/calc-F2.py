from fractions import Fraction as Fr
import sympy as sp
from dsl import *
V = Video("calc-F2", topic="F2", title="Composition and inverse", next="Next: limits", poster=4)
x, y = sp.symbols("x y")
assert sp.solve(sp.Eq(y, (2*x + 1)/(x - 3)), x) == [(3*y + 1)/(y - 2)]
f = lambda t: Fr(2*t + 1, t - 3); g = lambda t: Fr(3*t + 1, t - 2)
assert f(4) == 9 and g(9) == 4 and 1/f(9) == Fr(6, 19) and 2*3 + 1 == 7 and Fr(7 - 1, 2) == 3
assert sp.simplify(g(5) - Fr(16, 3)) == 0 and f(Fr(16, 3)) == 5
OX, OY, U = 330, 790, 68; P = lambda a, b: [round(OX + U*a), round(OY - U*b)]
def machine(id, xx, yy, text, col): return add(id, "box", x=xx, y=yy, w=290, h=170, value=text, size=64, color=col)
def arr(id, x1, x2, yy, **k): return add(id, "arrow", **{"from": [x1, yy], "to": [x2, yy]}, color="dim", **k)
num = lambda id, t, xx, yy, col="yellow": add(id, "text", text=t, x=xx, y=yy, size=84, align="center", color=col)

V.line("In the morning: socks first, then shoes. In the evening you go back. What comes off first? The shoes. To undo something, you walk backwards.",
       r"To undo it, go *backwards*",
       (.03, machine("s1", 330, 280, "socks on", 0)), (.05, pip("wave")), (.15, arr("a1", 640, 900, 365)), (.17, machine("s2", 920, 280, "shoes on", 2)), (.55, machine("s3", 920, 580, "shoes off", 2)), (.72, arr("a2", 900, 640, 665)), (.76, machine("s4", 330, 580, "socks off", 0)), (.4, pip("think")), (.85, pip("nod")),
       head=("The question", "How do you undo a function?"))

V.line("Now with numbers. Two machines in a row. The first one doubles, the second one adds one. Three goes in, becomes six, and then seven.",
       r"*Composition*: one machine after the other",
       (0, clear()), (.12, machine("m1", 460, 290, r"$\times\,2$", 0)), (.2, machine("m2", 1050, 290, r"$+\,1$", 2)), (.22, arr("b0", 310, 450, 375)), (.24, arr("b1", 760, 1040, 375)), (.26, arr("b2", 1350, 1500, 375)),
       (.62, num("n3", "3", 250, 405)), (.76, num("n6", "6", 900, 350)), (.9, num("n7", "7", 1560, 405)), head=("The idea", "Two machines, and back"))
V.line("And back. Start with seven. Take away one: six. Halve it: three. We're home. The function that takes you back is called the inverse.",
       r"*Inverse* $f^{-1}$: takes you back from $7$ to $3$",
       (.1, machine("w2", 1050, 590, r"$-\,1$", 2)), (.12, num("k7", "7", 1560, 705, 3)), (.14, arr("c2", 1500, 1350, 675)), (.24, arr("c1", 1040, 760, 675)), (.28, num("k6", "6", 900, 650, 3)), (.36, machine("w1", 460, 590, r"$\div\,2$", 0)), (.42, arr("c0", 450, 310, 675)), (.46, num("k3", "3", 250, 705, 3)), (.55, pip("cheer")), (.75, hl("w1", dur=1.5)), (.8, hl("w2", dur=1.5)), gap=.9)

V.line("As a picture. The function turns three into seven: the point three, seven. The inverse turns seven into three. So x and y have swapped places.",
       r"$(3,7)$ becomes $(7,3)$: *x and y swap*",
       (0, clear()), (.02, add("p", "plane", x=OX, y=OY, unit=U, xr=[-1, 8.3], yr=[-.8, 7.8], grid=False, ticks=False)), (.12, add("cf", "line", pts=[P(-.85, -.7), P(3.35, 7.7)], color=0, width=8, over=True)), (.3, add("q1", "shape", x=P(3, 7)[0], y=P(3, 7)[1], r=14, fill=1, color="yellow", over=True)), (.32, add("t1", "text", text="$(3,7)$", x=P(3, 7)[0] - 30, y=P(3, 7)[1] + 6, size=54, align="right", color=0)),
       (.55, add("cg", "line", pts=[P(-.7, -.85), P(8.2, 3.6)], color=3, width=8, over=True)), (.6, add("q2", "shape", x=P(7, 3)[0], y=P(7, 3)[1], r=14, fill=1, color="yellow", over=True)), (.62, add("t2", "text", text="$(7,3)$", x=P(7, 3)[0] + 10, y=P(7, 3)[1] + 78, size=54, align="center", color=3)), (.8, pip("point")),
       head=("The rule", "Swap x and y"))
V.line("That's a mirror at the diagonal. And it gives us a recipe. Write y equals f of x. Solve for x. Then swap the names.",
       r"The graph of $f^{-1}$ is the *mirror image* at $y=x$",
       (.08, add("d", "line", pts=[P(-.7, -.7), P(7.4, 7.4)], color="yellow", width=5, dash=True, over=True)), (.1, add("dl", "text", text="$y=x$", x=P(7.5, 7.1)[0], y=P(7.5, 7.1)[1], size=54, color="yellow")), (.45, add("r1", "text", text="1.  write $y=f(x)$", x=1090, y=400, size=66)), (.65, add("r2", "text", text="2.  solve for $x$", x=1090, y=520, size=66)), (.82, add("r3", "text", text="3.  swap the names", x=1090, y=640, size=66)), (.9, pip("nod")), gap=.9)

V.line("The example. Here x stands twice, so you can't just walk backwards. Write y in front, and solve.",
       r"$x$ stands *twice*: collect it first",
       (0, clear()), (.05, add("f", "tex", tex=r"f(x)=\frac{2x+1}{x-3}", x=170, y=350, size=84, color=0)), (.7, add("s", "steps", lines=[r"y&=\frac{2x+1}{x-3}", r"y(x-3)&=2x+1", r"yx-3y&=2x+1", r"yx-2x&=3y+1", r"x(y-2)&=3y+1", r"x&=\frac{3y+1}{y-2}"], x=930, y=310, size=58, lh=.42)), (.25, pip("think")), head=("The example", "Get x alone"))
V.line("First get rid of the fraction: multiply by x minus three. Then bring every x to the left, and everything else to the right.",
       r"All $x$ to the left, *the rest to the right*", (.15, set_("s", n=2)), (.3, set_("s", n=3)), (.58, set_("s", n=4)), (.7, hl("s", line=3, dur=1.8)))
V.line("Now take x out as a factor. Then x stands only once, and you can divide by y minus two.",
       r"Factor out $x$, then *divide*", (.1, set_("s", n=5)), (.65, set_("s", n=6)), (.8, hl("s", line=5, dur=1.6)))
V.line("Swap the names, and that's the inverse. Quick test: f of four is nine. And the inverse of nine is twenty eight over seven: four. We're home.",
       r"Test: $f(4)=9$ and $f^{-1}(9)=\dfrac{28}{7}=4$",
       (.08, add("g", "tex", tex=r"f^{-1}(x)=\frac{3x+1}{x-2}", x=170, y=560, size=84, color=3)), (.2, hl("g", dur=1.8)), (.45, add("t", "text", text=r"$4\to9\to4$", x=170, y=780, size=84, color="yellow")), (.9, pip("cheer")), gap=1)

V.line("The usual mistake: reading the small minus one as a power, one over f. With nine, that gives six over nineteen. But we have to land on four.",
       r"$f^{-1}$ is *not* $\dfrac{1}{f}$",
       (0, clear()), (.25, add("b", "tex", tex=r"f^{-1}(9)=\frac{1}{f(9)}=\frac{6}{19}", x=960, y=430, size=100, align="center")), (.72, cross("b")), (.75, pip("worried")), (.88, add("ok", "tex", tex=r"f^{-1}(9)=4", x=960, y=700, size=100, align="center", color=3)), head=("Watch out", "Two traps", 4))
V.line("And some functions have no inverse. Two and minus two both have the square four. So from four, where do you go back? Each output may come from only one input.",
       r"Only *one-to-one* functions have an inverse",
       (0, clear()), (.15, add("m", "map", left=["$2$", "$-2$"], right=["$4$"], labels=["$x$", "$x^2$"], pairs=[[0, 0]], x=600, y=330, w=720, h=440)), (.32, set_("m", addPair=[1, 0])), (.5, hl("m", right=0, dur=1.8)), (.6, pip("think")), gap=.9)
V.line("So: write y, solve for x, swap the names. Then test it with one number. If you come home, it's right.",
       r"$y=f(x)$, solve for $x$, *swap*, test",
       (0, clear()), (.05, add("a1", "text", text="1.  write $y=f(x)$", x=330, y=370, size=74)), (.2, add("a2", "text", text="2.  solve for $x$", x=330, y=500, size=74)), (.35, add("a3", "text", text="3.  swap the names", x=330, y=630, size=74)), (.55, add("a4", "text", text="4.  test: there and back", x=330, y=760, size=74, color=3)), (.9, pip("cheer")),
       head=("Remember", "Swap x and y", 3))
V.notes(understand="The inverse is the machine that takes you back. If f turns 3 into 7, then f⁻¹ turns 7 into 3. On the graph, x and y swap places, so you get the mirror image at y = x.",
        remember=["Write y = f(x), solve for x, swap the names.", "Only a one-to-one function has an inverse: no output comes from two inputs.", "Domain of f⁻¹ = range of f."],
        trap="Reading f⁻¹(x) as 1/f(x). The −1 is not a power, it means \"undo\".",
        check=("Find the inverse of f(x) = (x + 4)/(x − 1) and test it with x = 2.", "y(x − 1) = x + 4, so yx − x = y + 4 and x = (y + 4)/(y − 1). **f⁻¹(x) = (x + 4)/(x − 1)**: this function undoes itself. Test: f(2) = 6 and f⁻¹(6) = 10/5 = 2."))
assert sp.solve(sp.Eq(y, (x + 4)/(x - 1)), x) == [(y + 4)/(y - 1)] and Fr(6, 1) == Fr(2 + 4, 2 - 1) and Fr(6 + 4, 6 - 1) == 2
V.save()
