from dsl import *
V = Video("algebra-V1a", topic="V1", title="Dot product, length and angle", part="Part 1 of 2", next="Next: areas with vectors", poster=9)

# the triangle A B C sits on a unit cube: A is one corner, the three sides are diagonals of faces
S, OX, OY = 340, 720, 780
def P(x, y, z): return [round(OX + S * (-y - .45 * x)), round(OY - S * (z + .35 * x))]
A, B, C = P(0, 0, 0), P(1, 1, 0), P(1, 0, 1)
def cube(id, f):
    front = [P(0, 0, 0), P(0, 1, 0), P(0, 1, 1), P(0, 0, 1), P(0, 0, 0)]
    top = [P(0, 1, 1), P(1, 1, 1), P(1, 0, 1), P(0, 0, 1)]
    side = [P(1, 1, 1), P(1, 1, 0), P(0, 1, 0)]
    hid = [P(0, 0, 0), P(1, 0, 0), P(1, 1, 0)]
    return [(f, add(id + "f", "line", pts=front, color="#5b6b85", width=4)), (f, add(id + "t", "line", pts=top, color="#5b6b85", width=4)),
            (f, add(id + "s", "line", pts=side, color="#5b6b85", width=4)), (f, add(id + "h", "line", pts=hid, color="#5b6b85", width=3, dash=True)),
            (f, add(id + "k", "line", pts=[P(1, 0, 0), P(1, 0, 1)], color="#5b6b85", width=3, dash=True))]
def points(fa, fb, fc):
    return [(fa, add("A", "pt", at=A, label="$A(1,1,1)$", lx=-90, ly=68, size=46, color="yellow")),
            (fb, add("B", "pt", at=B, label="$B(2,2,1)$", lx=-42, ly=84, size=46, color="yellow", align="center")),
            (fc, add("C", "pt", at=C, label="$C(2,1,2)$", lx=0, ly=-28, size=46, color="yellow", align="center"))]

# ---- hook
V.line("Here are three points in space. How big is the angle at B?",
       r"Three points in space. How big is the *angle at $B$*?",
       *cube("q", 0), *points(.1, .2, .3),
       (.55, add("ba", "vec", **{"from": B}, to=A, color=0, width=8)), (.62, add("bc", "vec", **{"from": B}, to=C, color=2, width=8)),
       (.85, add("an", "angle", at=B, **{"from": A}, to=C, r=100, label="?", size=60)), (.1, pip("wave")),
       head=("The question", "What is this angle?"))
V.line("You can't hold a protractor in space. But the coordinates are enough. We need two tools: length, and the dot product.",
       r"No protractor needed. Two tools: *length* and the *dot product*.",
       (.05, pip("think")), (.62, add("t1", "text", text="1.  length", x=1130, y=470, size=68)), (.82, add("t2", "text", text="2.  dot product", x=1130, y=600, size=68)), gap=.9)

# ---- tool 1: length
V.line("First, length. This arrow goes three to the right and four up.",
       r"The arrow $(3,4)$: *3 right, 4 up*.",
       (0, clear()), (.05, add("p", "plane", x=260, y=800, unit=112, xr=[0, 4], yr=[0, 4], ticks=False)),
       (.2, add("w", "vec", on="p", to=[3, 4], width=9)),
       (.5, add("leg1", "vec", on="p", to=[3, 0], color=2, head=False, label="3", lpos=.5, ld=-32, size=52)),
       (.8, add("leg2", "vec", on="p", **{"from": [3, 0]}, to=[3, 4], color=2, head=False, label="4", lpos=.5, ld=-34, size=52)),
       head=("Tool 1", "Length is Pythagoras"))
V.line("That's a right triangle. So square both sides, add, and take the root. The length is five.",
       r"Right triangle: square, add, take the root. *Length 5*.",
       (.05, add("ra", "angle", on="p", at=[3, 0], **{"from": [0, 0]}, to=[3, 4], r=60, right=True)),
       (.3, add("l1", "steps", lines=[r"|u|&=\sqrt{3^2+4^2}", r"&=\sqrt{25}=5"], n=1, x=960, y=450, size=84)), (.8, set_("l1", n=2)), (.95, pip("nod")))
V.line("In space there's a third square under the root. That's all that changes.",
       r"In space: just *one more square* under the root.",
       (.2, add("l2", "tex", tex=r"|u|=\sqrt{u_1^2+u_2^2+\color{orange}{u_3^2}}", x=960, y=745, size=68)), gap=.8)
V.line("And if you divide an arrow by its own length, you get length one. That's called a unit vector.",
       r"Divide by its own length: a *unit vector* (length 1).",
       (0, rm("l1", "l2")), (.12, add("uv", "steps", lines=[r"\frac{u}{|u|}&=\frac{1}{5}\,(3,4)", r"&=\left(\tfrac35,\,\tfrac45\right)"], n=1, x=960, y=460, size=84)), (.45, set_("uv", n=2)),
       (.5, add("un", "vec", on="p", to=[.6, .8], color="yellow", width=13)), (.75, hl("un", dur=2)), gap=.8)

# ---- tool 2: dot product
V.line("Now the dot product. Multiply matching coordinates, then add. You get one single number.",
       r"*Dot product*: multiply matching coordinates, then *add*.",
       (0, clear()), (.02, add("g", "plane", x=530, y=700, unit=122, xr=[-3, 3], yr=[0, 3], ticks=False)),
       (.08, add("u", "vec", on="g", to=[3, 1], color=0, width=9, label="$u$", size=54)), (.14, add("v", "vec", on="g", to=[1, 3], color=2, width=9, label="$v$", size=54, ld=46)),
       (.2, add("d0", "tex", tex=r"u=(3,\,1)", x=1130, y=370, size=72, color=0)), (.25, add("d1", "tex", tex=r"v=(1,\,3)", x=1130, y=475, size=72, color=2)),
       (.42, add("d2", "steps", lines=[r"u\cdot v&=3\cdot 1+1\cdot 3", r"&=6"], n=1, x=1080, y=620, size=72)), (.85, set_("d2", n=2)),
       head=("Tool 2", "Do two arrows agree?"))
V.line("What does that number mean? It says how much the two arrows agree. Same general direction: positive.",
       r"It measures how much they *agree*. Same general direction: *positive*.",
       (.05, pip("think")), (.4, hl("u")), (.45, hl("v")), (.85, hl("d2", line=1, dur=2)))
V.line("Now turn the orange arrow until there's a right angle. Look: minus three plus three. That's zero.",
       r"Turn $v$ to a *right angle*: $-3+3=0$.",
       (.12, set_("v", to=[-1, 3], dur=1.2)), (.3, set_("d1", tex=r"v=(-1,\,3)")), (.4, add("r", "angle", on="g", at=[0, 0], **{"from": [3, 1]}, to=[-1, 3], r=80, right=True)),
       (.05, rm("d2")), (.55, add("d3", "steps", lines=[r"u\cdot v&=3\cdot(-1)+1\cdot 3", r"&=0"], n=1, x=1010, y=620, size=72)), (.92, set_("d3", n=2)), (.95, pip("wow")), gap=.9)
V.line("Why does it cancel? A quarter turn swaps the two coordinates and flips one sign. So the two products are always opposite.",
       r"Why: a quarter turn *swaps* the coordinates and *flips one sign*.",
       (.25, hl("d0", dur=2.4)), (.45, hl("d1", dur=2.4)), (.8, hl("d3", line=0, dur=2)), gap=.8)
V.line("Turn further, and the arrows pull against each other. Now the number is negative.",
       r"Turn further: they pull *against* each other. *Negative*.",
       (0, rm("r", "d3")), (.08, set_("v", to=[-3, 1], dur=1)), (.2, set_("d1", tex=r"v=(-3,\,1)")),
       (.45, add("d4", "steps", lines=[r"u\cdot v&=3\cdot(-3)+1\cdot 1", r"&=-8"], n=1, x=1010, y=620, size=72)), (.85, set_("d4", n=2)))
V.line("So keep this. The dot product is zero exactly when the arrows make a right angle. The exam word is orthogonal.",
       r"*$u\cdot v=0$* exactly at a right angle. The word: *orthogonal*.",
       (0, clear()), (.12, add("k", "tex", tex=r"u\cdot v=0\iff u\perp v", x=960, y=510, size=120, align="center")),
       (.75, add("kw", "text", text="*orthogonal*", x=960, y=680, size=76, align="center")), (.4, hl("k", dur=2)), (.9, pip("nod")),
       head=("Tool 2", "Zero means right angle"), gap=.9)
V.line("For any other angle, there's a catch. Longer arrows give a bigger number, even at the same angle.",
       r"But *longer arrows* give a bigger number at the *same angle*.",
       (0, clear()), (.05, add("g", "plane", x=170, y=790, unit=84, xr=[0, 6], yr=[0, 5], ticks=False)),
       (.15, add("u", "vec", on="g", to=[3, 1], color=0, width=9)), (.2, add("v", "vec", on="g", to=[1, 3], color=2, width=9)), (.22, add("th", "angle", on="g", at=[0, 0], **{"from": [3, 1]}, to=[1, 3], r=90, label=r"$\theta$", size=50)),
       (.3, add("c1", "tex", tex=r"u\cdot v=6", x=1020, y=560, size=96)), (.5, set_("u", to=[6, 2], dur=1)), (.75, set_("c1", tex=r"(2u)\cdot v=12")), (.8, pip("worried", dur=2)),
       head=("Both tools", "From dot product to angle"))
V.line("So divide by both lengths. What's left depends only on the angle. It's called the cosine.",
       r"Divide by *both lengths*: what's left is the *cosine* of the angle.",
       (.1, rm("c1")), (.12, add("cf", "tex", tex=r"\cos\theta=\frac{u\cdot v}{|u|\,|v|}", x=960, y=560, size=104)), (.7, hl("th", dur=2)), gap=1)

# ---- example
V.line("Back to our triangle. The angle sits at B, so both arrows must start at B.",
       r"The angle is at $B$, so *both arrows start at $B$*.",
       (0, clear()), *cube("q", 0), *points(.05, .05, .05), (.3, hl("B", dur=2)),
       (.6, add("ba", "vec", **{"from": B}, to=A, color=0, width=8)), (.75, add("bc", "vec", **{"from": B}, to=C, color=2, width=8)), (.85, add("an", "angle", at=B, **{"from": A}, to=C, r=100, label="?", size=60)),
       (.5, pip("point", look=B)), head=("Exam example", "The angle at B"))
V.line("From B to A is A minus B. That's minus one, minus one, zero.",
       r"$\overrightarrow{BA}=A-B$: *end minus start*.",
       (.05, hl("ba", dur=2)), (.25, add("e", "steps", lines=[r"\overrightarrow{BA}&=A-B=(-1,-1,\,0)", r"\overrightarrow{BC}&=C-B=(0,-1,\,1)", r"\overrightarrow{BA}\cdot\overrightarrow{BC}&=0+1+0=1", r"|\overrightarrow{BA}|&=\sqrt2,\;\;|\overrightarrow{BC}|=\sqrt2", r"\cos\theta&=\frac{1}{\sqrt2\cdot\sqrt2}=\frac12"], n=1, x=848, y=320, size=56, lh=.34)))
V.line("From B to C is C minus B. Zero, minus one, one.",
       r"$\overrightarrow{BC}=C-B$", (.05, hl("bc", dur=2)), (.35, set_("e", n=2)))
V.line("Now the dot product. Zero, plus one, plus zero. That's one.",
       r"Multiply matching parts, then add: *1*.", (.2, set_("e", n=3)), (.1, pip("write")))
V.line("Each arrow has two ones to square. So both lengths are the square root of two.",
       r"Both lengths: $\sqrt{1+1+0}=\sqrt2$.", (.5, set_("e", n=4)))
V.line("Root two times root two is two. So the cosine is one half, and the angle is sixty degrees.",
       r"$\cos\theta=\frac12$, so *$\theta=60^\circ$*.",
       (.15, set_("e", n=5)), (.6, hl("e", line=4, dur=3)), (.75, rm("an")), (.78, add("an2", "angle", at=B, **{"from": A}, to=C, r=100, label=r"$60^\circ$", ld=62, size=54)), (.85, pip("cheer")), gap=1.1)

# ---- trap + takeaway
V.line("The usual mistake: taking the arrow from A to B. It points into the corner, and you'd get a hundred and twenty degrees.",
       r"Trap: $\overrightarrow{AB}$ points *into* the corner. You'd get $120^\circ$.",
       (0, clear()), (.1, add("bad", "tex", tex=r"\overrightarrow{AB}\cdot\overrightarrow{BC}=-1\;\Rightarrow\;120^\circ", x=960, y=470, size=88, align="center")), (.2, pip("worried")), (.75, cross("bad")),
       (.88, add("ok", "tex", tex=r"\overrightarrow{BA}\cdot\overrightarrow{BC}=1\;\Rightarrow\;60^\circ", x=960, y=690, size=88, align="center", color=3)),
       head=("Watch out", "Both arrows leave the corner", 4), gap=.9)
V.line("So, when the exam says orthogonal: check that the dot product is zero.",
       r"*Orthogonal?* Check $u\cdot v=0$.",
       (0, clear()), (.2, add("f1", "text", text=r"*orthogonal?*", x=200, y=430, size=76)), (.65, add("f2", "tex", tex=r"u\cdot v=0", x=860, y=430, size=88)),
       head=("Remember", "Two questions, one tool", 3))
V.line("When it says angle: dot product, divided by both lengths.",
       r"*Angle?* Dot product over both lengths.",
       (.15, add("f3", "text", text=r"*angle?*", x=200, y=670, size=76)), (.45, add("f4", "tex", tex=r"\cos\theta=\frac{u\cdot v}{|u|\,|v|}", x=860, y=670, size=88)), (.85, pip("cheer")))

V.notes(understand="The dot product turns two arrows into one number that says how much they agree: positive for the same general direction, 0 at a right angle, negative when they pull against each other. Dividing by both lengths leaves only the angle.",
        remember=["Length: |u| = √(u₁² + u₂² + u₃²). Unit vector (length 1, same direction): u / |u|.",
                  "u ⊥ v (orthogonal) exactly when u·v = 0.",
                  "cos θ = u·v / (|u| |v|). Know by heart: cos 60° = 1/2, cos 45° = √2/2, cos 30° = √3/2, cos 90° = 0."],
        trap="For the angle at B use BA = A − B and BC = C − B. With AB instead, you get 180° minus the right answer.",
        check=("a = (1, 2, 2) and b = (2, k, −1). For which k are they orthogonal? Then find a unit vector in the direction of a.",
               "a·b = 2 + 2k − 2 = 2k, which is 0 only for **k = 0**. |a| = √(1 + 4 + 4) = 3, so the unit vector is **(1/3, 2/3, 2/3)**."))
V.save()
