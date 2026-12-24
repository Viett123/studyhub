from dsl import *
V = Video("algebra-F1c", topic="F1", title="Prove that a map is linear", part="Part 3 of 3", next="Next: rotations and reflections", poster=8)
RULE = r"T(x,y,z)=(2x+y,\ 2y-z)"

# ---- hook
V.line("Prove that this map is linear. That was a whole question on the practice test. The proof is always the same few lines.",
       r"Practice test, Q4: *prove that $T$ is linear*.",
       (0, add("T", "tex", tex=RULE, x=930, y=460, size=100, align="center")), (.1, pip("wave")), (.35, add("q", "text", text="linear?", x=930, y=640, size=72, align="center", color="cyan")), (.75, pip("nod")),
       head=("The question", "How do you prove \"linear\"?"))
V.line("Linear means two things. Adding first and then mapping gives the same as mapping first and then adding.",
       r"1. $T(u+v)=T(u)+T(v)$",
       (0, rm("q")), (.05, set_("T", fade=.35)), (.35, add("c1", "tex", tex=r"T(u+v)=T(u)+T(v)", x=930, y=620, size=92, align="center")), (.75, hl("c1", dur=2)), (.3, pip("point", look=[930, 600])),
       head=("What it means", "Two conditions"))
V.line("And stretching first, by a number c, gives the same as stretching afterwards.",
       r"2. $T(c\,u)=c\,T(u)$",
       (.2, add("c2", "tex", tex=r"T(c\,u)=c\,T(u)", x=930, y=760, size=92, align="center")), (.6, hl("c2", dur=2)), gap=.9)
V.line("Testing it with numbers is only an example. A proof must work for all vectors. So we use letters.",
       r"Numbers are only an example. For *all* vectors, use *letters*.",
       (0, clear("T")), (0, set_("T", fade=1)), (0, move("T", x=930, y=330, s=.72)), (.1, add("n", "tex", tex=r"u=(1,2,3)", x=560, y=560, size=88, align="center")), (.4, cross("n")), (.8, add("l", "tex", tex=r"u=(x,y,z)", x=1250, y=560, size=88, align="center", color=3)), (.85, pip("nod")),
       head=("Condition 1", "Use letters, not numbers"))

# ---- condition 1
V.line("Let u be x, y, z. And let v be x prime, y prime, z prime. Now add them, place by place.",
       r"$u+v$: add *place by place*.",
       (0, rm("n", "l")), (.05, add("uv", "tex", tex=r"u=(x,y,z)\qquad v=(x',y',z')", x=930, y=450, size=68, align="center", color="cyan")),
       (.75, add("s", "steps", lines=[r"T(u+v)&=T(x+x',\ y+y',\ z+z')", r"&=\big(2(x+x')+(y+y'),\ \ 2(y+y')-(z+z')\big)", r"&=\big((2x+y)+(2x'+y'),\ \ (2y-z)+(2y'-z')\big)", r"&=(2x+y,\ 2y-z)+(2x'+y',\ 2y'-z')", r"&=T(u)+T(v)"], n=1, x=150, y=548, size=58, lh=.38)), (.3, pip("write")))
V.line("Put that into the rule. Wherever the rule says x, write x plus x prime. The same for y and z.",
       r"Into the rule: $x$ becomes *$x+x'$*, and so on.",
       (.1, hl("T", dur=2)), (.35, set_("s", n=2)), (.6, hl("s", line=1, dur=2)))
V.line("Now sort. Everything without a prime together, and everything with a prime together.",
       r"Sort: *without* prime, and *with* prime.",
       (.15, set_("s", n=3)), (.5, hl("s", line=2, dur=2.2)))
V.line("Split it into two vectors. The left one is the rule for u. The right one is the rule for v.",
       r"Split: the rule for *$u$* plus the rule for *$v$*.",
       (.1, set_("s", n=4)), (.45, hl("s", line=3, dur=2.4)))
V.line("So it's T of u, plus T of v. The first condition is done.",
       r"$T(u+v)=T(u)+T(v)$. *Done.*",
       (.15, set_("s", n=5)), (.5, hl("s", line=4, dur=2)), (.8, pip("nod", say="OK")), gap=.9)

# ---- condition 2
V.line("The second condition is shorter. c times u is c x, c y, c z. Put it into the rule.",
       r"$c\,u=(cx,cy,cz)$, into the rule.",
       (0, rm("s", "uv")), (.4, add("k", "steps", lines=[r"T(c\,u)&=(2cx+cy,\ 2cy-cz)", r"&=c\,(2x+y,\ 2y-z)", r"&=c\,T(u)"], n=1, x=420, y=500, size=78)), (.5, pip("write")),
       head=("Condition 2", "Pull out the c"))
V.line("Every term has a c, so pull it out. What's left is the rule for u.",
       r"Pull out *$c$*: what's left is $T(u)$.",
       (.2, set_("k", n=2)), (.65, set_("k", n=3)), (.8, hl("k", line=2, dur=2)))
V.line("Then write the last sentence: both hold for all u, v and c, so T is linear. That sentence earns a mark too.",
       r"Last line: *for all $u,v,c$, so $T$ is linear.*",
       (.15, add("end", "text", text="Both hold for all $u,v$ and $c$. So $T$ is *linear*.", x=930, y=835, size=54, align="center")), (.75, pip("cheer")), gap=.9)

# ---- not linear
V.line("And if a map is not linear? Then one counterexample is enough. Take S, which multiplies x and y.",
       r"*Not* linear: one *counterexample* is enough.",
       (0, clear()), (.6, add("S", "tex", tex=r"S(x,y)=x\cdot y", x=930, y=370, size=96, align="center")), (.75, pip("think")),
       head=("Not linear", "One counterexample is enough"))
V.line("One, one gives one. Double the input, two, two, and you get four. It should be two. Not linear.",
       r"$S(2,2)=4$, but $2\cdot S(1,1)=2$. *Not linear.*",
       (.05, add("a1", "steps", lines=[r"2\cdot S(1,1)&=2\cdot 1=2", r"S(2,2)&=2\cdot 2=4"], n=1, x=590, y=540, size=84)), (.4, set_("a1", n=2)), (.7, add("m", "mark", kind="no", x=1530, y=580, size=120)))
V.line("The trap: checking only that zero goes to zero. S does that too, and it still isn't linear.",
       r"Trap: $S(0,0)=0$ alone proves *nothing*.",
       (0, clear()), (.15, add("z", "tex", tex=r"T(0)=0\ \Rightarrow\ T\text{ linear}", x=930, y=460, size=92, align="center")), (.45, cross("z")), (.6, add("z2", "tex", tex=r"T(0)\neq 0\ \Rightarrow\ T\text{ not linear}", x=930, y=650, size=92, align="center", color=3)), (.1, pip("worried")),
       head=("Watch out", "Zero to zero is not a proof", 4))
V.line("So: two letter vectors, put in, sort, split. Then pull out the c, and write the last sentence.",
       r"*Put in, sort, split.* Then pull out $c$.",
       (0, clear()), (.1, add("r1", "text", text="1. $T(u+v)$: put in, sort, split", x=300, y=430, size=64)), (.5, add("r2", "text", text="2. $T(c\\,u)$: pull out $c$", x=300, y=555, size=64)), (.75, add("r3", "text", text="3. \"for all $u,v,c$, so $T$ is *linear*\"", x=300, y=680, size=64)), (.85, pip("cheer")),
       head=("Remember", "The same lines every time", 3))
V.notes(understand="Linear means the map respects adding and stretching. A proof shows both with letters, so it holds for every vector.",
        remember=["T(u + v): put u + v into the rule, sort, split into T(u) + T(v).", "T(cu): put cu into the rule and pull out c.", "To show **not** linear, one counterexample is enough, or T(0) ≠ 0."],
        trap="T(0) = 0 alone does not prove linearity: S(x, y) = xy sends 0 to 0 and is not linear.",
        check=("Is T(x, y) = (x − 3y, 2x) linear? Prove it or give a counterexample.", "Yes. T(u + v) = ((x + x′) − 3(y + y′), 2(x + x′)) = (x − 3y, 2x) + (x′ − 3y′, 2x′) = T(u) + T(v). T(cu) = (cx − 3cy, 2cx) = c·(x − 3y, 2x) = c·T(u). Both hold for all u, v, c, so T is **linear**."))
V.save()
