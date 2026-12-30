import sympy as sp
from dsl import *
V = Video("calc-X1", topic="X1", title="Which technique?", next="Next: the past exam", poster=6)
x, y = sp.symbols("x y")
assert sp.simplify(sp.diff(sp.sin(x**2)/2, x)-x*sp.cos(x**2)) == 0 and sp.simplify(sp.diff(x*sp.sin(x)+sp.cos(x), x)-x*sp.cos(x)) == 0
assert sp.solve(3*x**2-3, x) == [-1, 1] and [(k**3-3*k) for k in (0, 1, 3)] == [0, -2, 18]
assert sp.simplify(sp.idiff(x**2+x*y-7, y, x)+(2*x+y)/x) == 0
assert sp.simplify(sp.diff(sp.log(x**2+1)/2, x)-x/(x**2+1)) == 0 and sp.simplify(sp.diff(x*sp.exp(2*x)/2-sp.exp(2*x)/4, x)-x*sp.exp(2*x)) == 0
T1, T2 = r"x^2+x\,\cssId{k}{y}=7,\quad \cssId{m}{y'}=\,?", r"\text{largest }\,x^3-3x\ \text{ on }\cssId{k}{[0,3]}"
T3, T4 = r"\int \cssId{m}{x}\,\cos(\cssId{k}{x^2})\,dx", r"\int \cssId{m}{x}\,\cssId{k}{\cos x}\,dx"
ROW = [335, 480, 640, 800]
box = lambda i, s, c: add(f"m{i}", "box", x=1000, y=ROW[i]-78, w=600, h=106, value=s, size=54, color=c)
arr = lambda i, c: add(f"a{i}", "arrow", **{"from": [850, ROW[i]-25], "to": [985, ROW[i]-25]}, color=c)

V.line("Four short exam tasks. Which method does each one need? Don't calculate. Just place your bets.",
       r"Four tasks: *which method* for each?",
       *[e for i, (T, cx, cy) in enumerate(((T1, 480, 390), (T2, 1270, 390), (T3, 480, 650), (T4, 1270, 650))) for e in ((.1*i, add(f"c{i}", "shape", kind="rect", x=cx, y=cy, w=740, h=220, fill=.12, color=i if i < 3 else "cyan")), (.1*i+.02, add(f"t{i}", "tex", tex=T, x=cx, y=cy+22, size=66 if i < 2 else 80, align="center", over=True)))], (.06, pip("wave")), (.6, pip("think")), gap=1,
       head=("The question", "Which method for which task?"))
V.line("Pip starts at once. The third one is a product, so he takes by parts. Now he needs the integral of cosine of x squared.",
       r"Pip starts at once: *by parts*",
       (0, clear()), (.03, add("t2", "tex", tex=T3, x=170, y=400, size=92)), (.4, add("p1", "tex", tex=r"u=x,\quad dv=\cos(x^2)\,dx", x=170, y=600, size=80)), (.68, add("p2", "tex", tex=r"v=\int\cos(x^2)\,dx=\,?", x=170, y=780, size=88, color=4)), (.9, pip("worried")))
V.line("No formula you know gives that. He's stuck, and five minutes are gone. His algebra was fine. He just started before he looked.",
       r"Stuck. He *started before he looked*",
       (.2, cross("p2")), (.4, add("cl", "icon", name="clock", x=1380, y=500, size=200, color=4, label="5 minutes")), (.85, hl("t2", dur=2)), gap=.8)

V.line("So first name the type. The method follows from it. Give every task ten seconds: what gives it away?",
       r"First the *type*, then the *method*",
       (0, clear()), (.02, add("t0", "tex", tex=T1, x=130, y=ROW[0], size=66)), (.1, add("t1", "tex", tex=T2, x=130, y=ROW[1], size=66)), (.18, add("t2", "tex", tex=T3, x=130, y=ROW[2], size=66)), (.26, add("t3", "tex", tex=T4, x=130, y=ROW[3], size=66)), (.6, pip("point")),
       head=("The idea", "First the type, then the method"))
V.line("Task one wants y prime. But y stands in the middle, not alone on one side. That gives it away: differentiate implicitly. Every y brings a y prime.",
       r"$y$ is not alone: *implicit*",
       (.12, hl("t0", part="m", dur=1.6)), (.3, hl("t0", part="k", dur=2)), (.62, arr(0, 0)), (.68, box(0, r"implicit: $y$ brings $y'$", 0)), (.8, pip("nod")),
       head=("The method", "What gives it away?"))
V.line("Task two: the largest value, and an interval with two ends. So set the derivative to zero, then compare with both ends.",
       r"Largest value on $[a,b]$: *slope 0 and both ends*",
       (.12, hl("t1", dur=1.6)), (.3, hl("t1", part="k", dur=2)), (.55, arr(1, 3)), (.6, box(1, r"$f'=0$, then the ends", 3)), (.8, pip("nod")))
V.line("Task three: look inside the cosine. There's x squared, and its derivative two x is almost there. Only a number is missing. Substitution.",
       r"Inside $x^2$, and *$x$* next to it: *substitution*",
       (.3, hl("t2", part="k", dur=2)), (.5, hl("t2", part="m", dur=2)), (.85, arr(2, 1)), (.88, box(2, r"substitution $u=x^2$", 1)))
V.line("Task four looks almost the same. But inside the cosine is only x. It's a power of x times cosine: by parts, with u equals x.",
       r"$x$ times $\cos x$, nothing inside: *by parts*",
       (.32, hl("t3", part="k", dur=2)), (.55, hl("t3", part="m", dur=2)), (.75, arr(3, 2)), (.78, box(3, r"by parts, $u=x$", 2)), (.88, pip("cheer")), gap=1)

V.line("Now they're short. Task three: u is x squared, so x d x is one half d u. That gives one half sine of x squared, plus C.",
       r"$\int x\cos(x^2)\,dx=$ *$\frac12\sin(x^2)+C$*",
       (0, clear()), (.03, add("s", "steps", lines=[r"\int x\cos(x^2)\,dx&=\tfrac12\int\cos u\,du", r"&=\tfrac12\sin(x^2)+C"], x=150, y=350, size=78, lh=.4)), (.65, set_("s", n=2)), (.25, add("u", "tex", tex=r"u=x^2", x=1380, y=350, size=72, color=1)), (.5, pip("write")), (.8, hl("s", line=1, dur=1.6)),
       head=("The example", "The twins"))
V.line("Task four: x times sine x, minus the integral of sine x. The integral of sine is minus cosine. So it becomes plus cosine x, plus C.",
       r"$\int x\cos x\,dx=$ *$x\sin x+\cos x+C$*",
       (.05, add("r", "steps", lines=[r"\int x\cos x\,dx&=x\sin x-\int\sin x\,dx", r"&=x\sin x+\cos x+C"], x=150, y=690, size=78, lh=.4)), (.7, set_("r", n=2)), (.82, hl("r", line=1, dur=1.6)), (.88, pip("cheer")), gap=.9)

V.line("In the exam you have ninety minutes. Don't start with task one and fight. Read everything first, about three minutes, and write the type next to each task.",
       r"Read everything first: *3 minutes*",
       (0, clear()), (.05, add("bar", "poly", pts=[[180, 420], [1560, 420], [1560, 540], [180, 540]], color="dim", fill=.15)), (.1, add("m", "text", text="90 minutes", x=870, y=370, size=64, align="center")), (.5, add("b1", "poly", pts=[[180, 420], [226, 420], [226, 540], [180, 540]], color="cyan", fill=.8)), (.55, add("l1", "text", text="read, name the type", x=180, y=630, size=54, color="cyan")), (.8, pip("write")),
       head=("Watch out", "Don't just start", 4))
V.line("First do the types you know at once. Long proofs come last. And keep ten minutes to check signs, limits and plus C.",
       r"Easy types first, *10 minutes* to check",
       (.05, add("b2", "poly", pts=[[226, 420], [1407, 420], [1407, 540], [226, 540]], color=3, fill=.35, label="easy types first, long proofs last", size=54)), (.6, add("b3", "poly", pts=[[1407, 420], [1560, 420], [1560, 540], [1407, 540]], color=2, fill=.6)), (.65, add("l3", "text", text="check", x=1484, y=630, size=54, align="center", color=2)), (.85, pip("nod")), gap=.8)
V.line("So: y not alone means implicit. An interval means: check the ends. An inside with its derivative: substitution. A power of x times e, sine or cosine: by parts.",
       r"Name the *type* before you calculate",
       (0, clear()), (.03, add("t", "table", rows=[["you see", "you do"], ["$y$ is not alone", "implicit"], ["largest value on $[a,b]$", "$f'=0$, then the ends"], ["inside with its derivative", "substitution"], [r"$x^n$ times $e^x$, $\sin x$, $\cos x$", "by parts"]], x=200, y=255, size=54, rowh=112, colw=[760, 620], n=1)), (.08, set_("t", n=2)), (.28, set_("t", n=3)), (.5, set_("t", n=4)), (.75, set_("t", n=5)), (.92, pip("cheer")),
       head=("Remember", "First the type, then the method", 3))
V.notes(understand="Most exam tasks are quick once you know their type. So look for the one thing that gives the type away, and only then calculate.",
        remember=["An inside with its derivative next to it: substitution. xⁿ times eˣ, sin x or cos x: by parts.", "ln x or arctan x alone: by parts with dv = dx. A bottom that you can factor: partial fractions.", "A limit: put the number in first. 0/0 or ∞/∞: L'Hôpital. 1^∞: take ln."],
        trap="Starting to calculate before you know the type. Two integrals can look the same and need different methods.",
        check=("Name the method, then solve: a) ∫ x/(x² + 1) dx.  b) ∫ x e²ˣ dx.", "a) Inside x² + 1 with x next to it, so substitution: **½ ln(x² + 1) + C**.  b) x times an e-function, so by parts with u = x: **½x e²ˣ − ¼e²ˣ + C**."))
assert 46/1380*90 == 3 and 153/1380*90 < 10.01
V.save()
