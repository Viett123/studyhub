from dsl import *
V = Video("algebra-W1", topic="W1", title="What is a subspace?", next="Next: span", poster=6)
F = lambda a: {"from": a}
PL = dict(x=500, y=560, unit=88, xr=[-4, 4], yr=[-3, 3.35])

# ---- hook
V.line("Here's a line through zero. Its rule is: two x plus y equals zero.",
       r"A line through zero. Its rule: $2x+y=0$.",
       (0, add("p", "plane", **PL)), (.2, add("L", "vec", on="p", **F([-1.5, 3]), to=[1.5, -3], head=False, color=0, width=9)),
       (.5, add("rule", "tex", tex=r"2x+y=0", x=1370, y=400, size=100, align="center")), (.3, pip("wave")),
       head=("The question", "Can you leave this line?"))
V.line("Walk along u. Then walk along v. You're still on the line.",
       r"Walk $u$, then $v$: *still on the line*.",
       (.1, add("u", "vec", on="p", to=[1, -2], color=2, label="$u$", lpos=.5, ld=44, width=10)),
       (.45, add("v", "vec", on="p", **F([1, -2]), to=[1.5, -3], color=3, label="$v$", lpos=.5, ld=44, width=10)),
       (.5, add("t1", "text", text="add: still inside", x=1370, y=560, size=64, align="center")), (.85, pip("think")))
V.line("Now stretch u, or flip it around. Still on the line. You can't get out.",
       r"Stretch $u$, flip $u$: *still on the line*.",
       (0, rm("v")), (.12, set_("u", to=[1.45, -2.9])), (.4, set_("u", to=[-1.3, 2.6])),
       (.55, add("t2", "text", text="scale: still inside", x=1370, y=690, size=64, align="center")), (.9, pip("nod")), gap=.9)

# ---- idea
V.line("That's all a subspace is. A set you can't leave by adding, or by scaling.",
       r"*Subspace*: a set you can't leave by *adding* or *scaling*.",
       (.3, hl("t1", dur=3)), (.35, hl("t2", dur=3)), (.4, hl("L", dur=2.5)),
       head=("The idea", "A set you can't escape"))
V.line("Scaling includes times zero. That brings any arrow back to the origin. So zero must always be inside.",
       r"$0\cdot u=0$, so a subspace *always contains 0*.",
       (.05, rm("t1", "t2")), (.2, set_("u", to=[.01, -.02], label="")), (.35, add("o", "pt", on="p", at=[0, 0], r=16)),
       (.3, add("z", "tex", tex=r"0\cdot u=0", x=1370, y=600, size=100, align="center")), (.8, hl("o", dur=2)), gap=.8)
V.line("Now shift the line, so the rule says equals one.",
       r"Shift the line: now $2x+y=1$.",
       (0, rm("u", "z")), (.3, set_("L", to=[2, -3], **F([-1, 3]))), (.6, set_("rule", tex=r"2x+y={\color{orange}1}")),
       head=("The idea", "Shift it, and it breaks"))
V.line("Zero one is on it. So is one, minus one. Add them, and you land at one, zero. That's off the line!",
       r"$(0,1)+(1,-1)=(1,0)$: *off the line*.",
       (.03, add("a", "vec", on="p", to=[0, 1], color=2, width=9)), (.27, add("b", "vec", on="p", to=[1, -1], color=3, width=9)),
       (.5, add("b2", "vec", on="p", **F([0, 1]), to=[1, 0], color=3, dash=True, width=7)),
       (.65, add("s", "pt", on="p", at=[1, 0], color=4, r=16, label="$(1,0)$", lx=24, ly=-22, size=48)),
       (.5, add("t", "tex", tex=r"(0,1)+(1,-1)=(1,0)", x=1370, y=580, size=72, align="center")), (.85, pip("wow")))
V.line("And look, it misses zero. So this set is not a subspace.",
       r"It misses 0 too: *not a subspace*.",
       (.15, hl("o", dur=2.5)), (.6, add("n", "mark", kind="no", x=1370, y=720, size=90)), gap=.9)
V.line("In space it's the same. A plane through zero is a subspace. Lift it off zero, and it isn't.",
       r"In space: planes *through 0* are subspaces. Lifted off 0: no.",
       (0, clear()), (.02, add("q", "plane", three=True, x=900, y=610, unit=95, xr=[0, 4], yr=[0, 5], zr=[0, 3])),
       (.25, add("P", "poly", on="q", pts=[[2, -3, -.9], [2, 3, .9], [-2, 3, .9], [-2, -3, -.9]], color=3)),
       (.3, add("o3", "pt", on="q", at=[0, 0, 0], r=16)), (.45, add("y3", "mark", kind="yes", x=1500, y=420, size=110)),
       (.62, set_("P", flat=[2, -3, .7, 2, 3, 2.5, -2, 3, 2.5, -2, -3, .7])), (.62, rm("y3")), (.78, hl("o3", dur=2)), (.88, add("n3", "mark", kind="no", x=1500, y=420, size=100)), gap=.9)

# ---- exam method
V.line("In the exam you prove it with three checks. Let's do our first line. Call it H.",
       r"Exam proof: *three checks* for $H=\{(x,y):2x+y=0\}$.",
       (0, clear()), (.25, add("H", "tex", tex=r"H=\{(x,y):\;2x+y=0\}", x=150, y=330, size=80)), (.2, pip("write")),
       head=("In the exam", "Three checks"))
V.line("Check one. Is zero inside? Two times zero plus zero is zero. Yes.",
       r"1. Zero: $2\cdot 0+0=0$, so $0\in H$.",
       (.02, add("c1", "text", text=r"1.  *zero*", x=150, y=470, size=62)), (.4, add("e1", "tex", tex=r"2\cdot 0+0=0", x=520, y=470, size=70)),
       (.9, add("k1", "mark", kind="yes", x=1680, y=448, size=54)))
V.line("Check two, adding. Take any u and v in H. Put their sum into the rule. Is it still zero?",
       r"2. Add: take *any* $u,v\in H$ and put $u+v$ into the rule.",
       (.02, add("c2", "text", text=r"2.  *add*", x=150, y=600, size=62)),
       (.45, add("e2", "tex", tex=r"2({\color{orange}u_1}+{\color{green}v_1})+({\color{orange}u_2}+{\color{green}v_2})", x=520, y=600, size=70)))
V.line("Regroup it. The u part is zero, because u is on the line. The v part is zero too. So yes.",
       r"Regroup: the $u$ part is $0$ and the $v$ part is $0$.",
       (.05, set_("e2", tex=r"(2{\color{orange}u_1}+{\color{orange}u_2})+(2{\color{green}v_1}+{\color{green}v_2})")),
       (.68, set_("e2", tex=r"(2{\color{orange}u_1}+{\color{orange}u_2})+(2{\color{green}v_1}+{\color{green}v_2})=0+0")),
       (.9, add("k2", "mark", kind="yes", x=1680, y=578, size=54)), (.95, pip("nod")))
V.line("Check three, scaling. Multiply u by any number c. Pull the c out, and you get c times zero. That's zero.",
       r"3. Scale: pull out $c$, and $c\cdot 0=0$.",
       (.02, add("c3", "text", text=r"3.  *scale*", x=150, y=730, size=62)), (.25, add("e3", "tex", tex=r"2(c\,u_1)+c\,u_2", x=520, y=730, size=70)),
       (.5, set_("e3", tex=r"2(c\,u_1)+c\,u_2=c\,(2u_1+u_2)")), (.75, set_("e3", tex=r"2(c\,u_1)+c\,u_2=c\,(2u_1+u_2)=c\cdot 0")),
       (.92, add("k3", "mark", kind="yes", x=1680, y=708, size=54)))
V.line("Three yeses, so H is a subspace. Write that sentence down.",
       r"So *$H$ is a subspace*. Write the conclusion!", (.1, add("con", "tex", tex=r"\Rightarrow\; H\text{ is a subspace}", x=520, y=850, size=74, color="cyan")), (.4, pip("cheer")), gap=1)

# ---- fast no
V.line("To say no, one counterexample is enough. Look at all points with x at least zero.",
       r"A *no* needs one counterexample. Try $x\geq 0$.",
       (0, clear()), (.1, add("p1", "plane", x=480, y=542, unit=82, xr=[-3, 3], yr=[-3, 3.35])),
       (.6, add("h", "poly", on="p1", pts=[[0, -3], [3, -3], [3, 3], [0, 3]], color=0)),
       (.65, add("n1", "tex", tex=r"x\geq 0", x=480, y=868, size=64, align="center")),
       head=("Watch out", "Fast ways to say no", 4))
V.line("Zero is inside, and adding is fine. But multiply this arrow by minus one, and you're out.",
       r"$-1\cdot(2,0)=(-2,0)$: *out*.",
       (.4, add("a1", "vec", on="p1", to=[2, 0], color=2, width=11)), (.65, set_("a1", to=[-2, 0])), (.75, set_("a1", color=4)), (.8, pip("worried")))
V.line("Or x times y equals zero. That's the two axes. Add one from each, and you fall off.",
       r"$xy=0$: $(1,0)+(0,1)=(1,1)$, *out*.",
       (0, add("p2", "plane", x=1220, y=542, unit=82, xr=[-3, 3], yr=[-3, 3.35])),
       (.05, add("n2", "tex", tex=r"xy=0", x=1220, y=868, size=64, align="center")),
       (.3, add("ax", "vec", on="p2", **F([-3, 0]), to=[3, 0], head=False, color=0, width=9)), (.35, add("ay", "vec", on="p2", **F([0, -3]), to=[0, 3], head=False, color=0, width=9)),
       (.55, add("i", "vec", on="p2", to=[1, 0], color=2, width=11)), (.62, add("j", "vec", on="p2", **F([1, 0]), to=[1, 1], color=3, width=11)),
       (.85, add("ij", "pt", on="p2", at=[1, 1], color=4, r=16, label="$(1,1)$", size=48)), gap=.9)
V.line("So test zero first. If zero is missing, stop: the answer is no.",
       r"Test *zero first*. Missing? Stop: *no*.",
       (0, clear()), (.1, add("r1", "text", text=r"1.  $0$ missing: *not* a subspace", x=230, y=430, size=72)),
       head=("Remember", "Zero, add, scale", 3))
V.line("If it's there, check adding and scaling, with letters. Testing a few numbers proves nothing.",
       r"Then check *add* and *scale*, with letters.",
       (.15, add("r2", "text", text=r"2.  $u+v$ still inside?", x=230, y=570, size=72)), (.35, add("r3", "text", text=r"3.  $c\,u$ still inside?", x=230, y=710, size=72)), (.7, pip("cheer")))

V.notes(understand="A subspace is a set you cannot leave by adding its vectors or multiplying them by numbers. In R² and R³ that means {0}, a line through 0, a plane through 0, or the whole space.",
        remember=["Three checks: 0 ∈ H; u, v ∈ H gives u + v ∈ H; u ∈ H gives cu ∈ H for every number c.",
                  "A yes is proved with letters (any u, v, c). A no needs only one counterexample.",
                  "The solutions of a homogeneous system Ax = 0 always form a subspace."],
        trap="Seeing 0 in the set and stopping. x ≥ 0 contains 0 and still fails: times −1 takes you out.",
        check=("Is H = {(x, y, z) : x − 2y + z = 0} a subspace of R³? And K = {(x, y, z) : x − 2y + z = 4}?",
               "H: yes. 0 − 2·0 + 0 = 0; for u, v ∈ H the sum gives (u₁ − 2u₂ + u₃) + (v₁ − 2v₂ + v₃) = 0 + 0 = 0; and cu gives c·0 = 0. K: no, because (0, 0, 0) gives 0 ≠ 4."))
V.save()
