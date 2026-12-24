from dsl import *
V = Video("algebra-S1", topic="S1", title="How many solutions?", next="Next: Gaussian elimination", poster=6)

def plane(f): return (f, add("p", "plane", x=170, y=790, unit=102, xr=[0, 5], yr=[0, 4]))
def L(f, id, a, b, c): return (f, add(id, "vec", on="p", **{"from": a}, to=b, color=c, head=False, width=9))

# ---- hook
V.line("Here are two equations with two unknowns. How many answers do they have?",
       r"Two equations, two unknowns. *How many answers?*",
       (.05, add("s", "steps", lines=[r"x+\phantom{2}\,y&=3", r"x+\cssId{k}{2}\,y&=4"], n=2, x=620, y=490, size=130, lh=.5)), (.05, pip("wave")), (.7, pip("think")),
       head=("The question", "How many solutions?"))
V.line("Change just one number, and the answer changes completely. One solution, none at all, or infinitely many.",
       r"Change one number: *one*, *none* or *infinitely many*.",
       (.1, hl("s", line=1, dur=2)), (.5, move("s", x=200, y=400, s=.8)),
       (.56, add("o1", "text", text="one", x=1150, y=400, size=80, color=3)), (.7, add("o2", "text", text="none", x=1150, y=540, size=80, color=4)), (.85, add("o3", "text", text="infinitely many", x=1150, y=680, size=80, color=2)), gap=.9)

# ---- picture: three cases
V.line("Let's draw it. Each equation is a line: all the points that make it true.",
       r"Each equation is a *line*: all points that make it true.",
       (0, clear()), plane(.05), L(.35, "l1", [0, 3], [3, 0], 0), L(.55, "l2", [0, 2], [4, 0], 2),
       (.3, add("e1", "tex", tex=r"x+y=3", x=1080, y=400, size=88, color=0)), (.5, add("e2", "tex", tex=r"x+2y=4", x=1080, y=530, size=88, color=2)),
       head=("Case 1", "The lines cross"))
V.line("A solution must lie on both lines. They cross once, at two, one. So there's exactly one solution.",
       r"On *both* lines: only $(2,1)$. *Exactly one* solution.",
       (.35, add("x", "pt", on="p", at=[2, 1], label="$(2,1)$", r=17, size=52, lx=24, ly=-20)), (.6, pip("nod")), (.75, add("r", "text", text="one solution", x=1080, y=700, size=76, color=3)), gap=.9)
V.line("Now change the two into a one. The second line turns, and the two are parallel. They never meet. No solution.",
       r"Change $2y$ to $y$: *parallel* lines never meet. *No solution*.",
       (0, rm("x", "r")), (.12, set_("e2", tex=r"x+y=4")), (.25, set_("l2", **{"from": [0, 4]}, to=[4, 0], dur=1.2)), (.8, add("r", "text", text="no solution", x=1080, y=700, size=76, color=4)), (.65, pip("worried")),
       head=("Case 2", "The lines are parallel"), gap=.9)
V.line("The equations say it too. The same sum can't be three and also four.",
       r"$x+y$ can't be *3 and 4* at once.", (.3, hl("e1", dur=2.5)), (.6, hl("e2", dur=2.5)), (.1, pip("point", look=[1200, 450])))
V.line("Last change: the four becomes a three. Now it's the same line twice. Every point on it works. Infinitely many.",
       r"Change 4 to 3: the *same line* twice. *Infinitely many*.",
       (0, rm("r")), (.12, set_("e2", tex=r"x+y=3")), (.22, set_("l2", **{"from": [0, 3]}, to=[3, 0], dur=1.2)),
       (.55, add("q1", "pt", on="p", at=[.5, 2.5], r=14)), (.6, add("q2", "pt", on="p", at=[1.25, 1.75], r=14)), (.65, add("q3", "pt", on="p", at=[2, 1], r=14)), (.7, add("q4", "pt", on="p", at=[2.75, .25], r=14)),
       (.8, add("r", "text", text="infinitely many", x=1080, y=700, size=76, color=2)), (.8, pip("wow")),
       head=("Case 3", "The same line twice"), gap=.9)
V.line("With more unknowns you can't draw it. But it stays one, none, or infinitely many. Never exactly two: if two points work, the whole line through them works.",
       r"Always *one, none or infinitely many*. Two solutions give a whole line of them.",
       (0, clear()), (.05, add("o1", "text", text="one", x=960, y=390, size=90, color=3, align="center")), (.12, add("o2", "text", text="none", x=960, y=530, size=90, color=4, align="center")), (.2, add("o3", "text", text="infinitely many", x=960, y=670, size=90, color=2, align="center")),
       (.25, hl("o1")), (.3, hl("o2")), (.38, hl("o3")), (.8, hl("o3")), (.85, pip("nod")), head=("In the exam", "Read it from the matrix"), gap=.8)

# ---- last row
V.line("And without a picture? Write only the numbers. Subtract row one from row two, and read the last row.",
       r"Numbers only: the bar is the equals sign. Do $R_2-R_1$ and read the *last row*.",
       (0, clear()), (.1, add("a", "matrix", rows=[[1, 1, 3], [1, 2, 4]], aug=2, x=120, y=400, size=76)), (.17, add("b", "matrix", rows=[[1, 1, 3], [1, 1, 4]], aug=2, x=690, y=400, size=76)), (.24, add("c", "matrix", rows=[[1, 1, 3], [1, 1, 3]], aug=2, x=1260, y=400, size=76)),
       (.55, set_("a", row=1, vals=[0, 1, 1])), (.65, set_("b", row=1, vals=[0, 0, 1])), (.75, set_("c", row=1, vals=[0, 0, 0])), (.4, pip("write")))
V.line("Crossing lines: y equals one. The first non-zero number in a row is called a pivot. Here x has one, and y has one. One solution.",
       r"$y=1$: every unknown has a *pivot*. *One solution.*",
       (.08, hl("a", row=1, dur=2.5)), (.4, set_("a", mark=[[0, 0], [1, 1]], color=3)), (.85, add("ta", "text", text="one", x=290, y=790, size=68, color=3, align="center")))
V.line("Parallel lines: the last row says zero equals one. That's impossible. So whatever else you see, no solution.",
       r"$0=1$ is *impossible*: *no solution*.",
       (.08, hl("b", row=1, color=4, dur=3)), (.4, pip("worried")), (.4, set_("b", mark=[[1, 2]], color=4)), (.85, add("tb", "text", text="none", x=860, y=790, size=68, color=4, align="center")))
V.line("Same line: zero equals zero. True, but it tells you nothing. Y never got a pivot, so you may choose y freely. Infinitely many.",
       r"$0=0$ tells you nothing. $y$ has *no pivot*: choose it *freely*.",
       (.08, hl("c", row=1, dur=2.5)), (.45, set_("c", mark=[[0, 0]], color=2)), (.6, hl("c", col=1, color=2, dur=2.5)), (.85, add("tc", "text", text="infinitely many", x=1400, y=790, size=60, color=2, align="center")), (.8, pip("nod")), gap=1)

# ---- rank
V.line("The rank is the number of pivots, once the numbers form a staircase.",
       r"*Rank* = the number of pivots in the staircase (*echelon form*).",
       (0, clear()), (.1, add("t", "table", rows=[["$(A\\,|\\,b)$ in echelon form", "solutions"], ["impossible row $0=c$, $c\\neq 0$", "none"], ["rank = number of unknowns", "exactly one"], ["rank < number of unknowns", "infinitely many"]], n=1, x=260, y=315, size=54, rowh=112, colw=[880, 520])),
       (.3, pip("point", look=[900, 400])), head=("The method", "Two questions, in this order"))
V.line("First question: is there an impossible row? Zero equals something that isn't zero. Then stop. No solution.",
       r"1. An *impossible row*? Then no solution.",
       (.25, set_("t", n=2)), (.6, hl("t", row=1, color=4, dur=3)))
V.line("If not, count pivots. A pivot for every unknown: exactly one. Fewer pivots than unknowns: infinitely many.",
       r"2. *Count pivots* and compare with the unknowns.",
       (.3, set_("t", n=3)), (.7, set_("t", n=4)), (.4, hl("t", row=2, color=3, dur=2)), (.8, hl("t", row=3, color=2, dur=2)), (.9, pip("nod")), gap=.9)

# ---- exam true/false, trap
V.line("Now a real exam question, true or false: this system has no solution. The exam says inconsistent.",
       r"Exam, true or false: this system is *inconsistent* (no solution).",
       (0, clear()), (.1, add("q", "steps", lines=[r"2x-y&=0", r"10x-5y&=0"], n=2, x=180, y=470, size=100, lh=.5)), (.7, pip("think")), head=("Exam 2022", "True or false?"))
V.line("Both right sides are zero. So x equals zero, y equals zero always works. The statement is false.",
       r"$x=y=0$ always works, so it's *false*.",
       (.05, hl("q", line=0, dur=2)), (.05, hl("q", line=1, dur=2)), (.35, add("z", "tex", tex=r"x=0,\;y=0\;\text{works}", x=960, y=470, size=78, color=3)), (.85, add("no", "text", text="*false*", x=960, y=640, size=90)), (.9, pip("cheer")), gap=1)
V.line("In fact, row two is five times row one. It's the same line twice, so infinitely many.",
       r"Row 2 is $5\cdot$ row 1: the same line, *infinitely many*.",
       (.1, hl("q", line=1, dur=2.5)), (.6, rm("z", "no")), (.65, add("m", "matrix", rows=[[2, -1, 0], [0, 0, 0]], aug=2, x=980, y=390, size=88)), (.85, hl("m", row=1, dur=2)), gap=.9)
V.line("The trap: a row of zeros does not mean no solution. Only zero equals a non-zero number does.",
       r"Trap: a *zero row* is not a contradiction.",
       (0, clear()), (.1, add("bad", "tex", tex=r"(0\;\;0\;|\;0)\;\Rightarrow\;\text{no solution}", x=960, y=450, size=92, align="center")), (.15, pip("worried")), (.42, cross("bad")), (.65, add("ok", "tex", tex=r"(0\;\;0\;|\;1)\;\Rightarrow\;\text{no solution}", x=960, y=680, size=92, align="center", color=3)),
       head=("Watch out", "Zero equals zero is fine", 4), gap=.9)
V.line("So first look for an impossible row. Then count the pivots. That answers every how many question.",
       r"*Impossible row?* If not, *count pivots*.",
       (0, clear()), (.1, add("f1", "text", text="1.  impossible row?  no solution", x=200, y=450, size=76)), (.5, add("f2", "text", text="2.  otherwise count the pivots", x=200, y=620, size=76)), (.85, pip("cheer")), head=("Remember", "Two questions", 3))

V.notes(understand="Every equation is a condition, and a solution must satisfy all of them at once. Conditions can pin down one point, contradict each other, or repeat each other. That is why there are only three cases: one, none, infinitely many.",
        remember=["A row (0 … 0 | c) with c ≠ 0 means no solution: rank(A) < rank(A | b).",
                  "No such row: rank = number of unknowns gives exactly one solution; rank smaller gives infinitely many.",
                  "Homogeneous systems (all right sides 0) always have at least the solution 0."],
        trap="Reading a zero row (0 … 0 | 0) as \"no solution\". It only says 0 = 0. And it means infinitely many only if some unknown has no pivot.",
        check=("For which h does the system x + hy = 3, 2x + 8y = 5 have a solution, and how many?",
               "R₂ − 2R₁ gives (0, 8 − 2h | −1). If h = 4 the row says 0 = −1: no solution. If **h ≠ 4** both unknowns have a pivot: **exactly one** solution."))
V.save()
