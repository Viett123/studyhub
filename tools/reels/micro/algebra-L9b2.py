from dsl import *
V = Video("algebra-L9b2", topic="L9b", title="Proof by contradiction", part="Part 2 of 2", next="Next: for all, there exists", poster=13)
X = 150

# ---- hook
V.line("A detective says: suppose the butler did it. Then the butler was in the house at nine.",
       r"*Suppose* the butler did it. Then: in the house at nine.",
       (0, add("i1", "icon", name="user", x=420, y=480, size=230, color="cyan", label="suspect")), (.1, pip("wave")), (.55, add("a1", "arrow", **{"from": [580, 480], "to": [800, 480]}, color="cyan", width=8)), (.65, add("i2", "icon", name="house", x=960, y=480, size=230, color=2, label="house, 9:00")),
       head=("The question", "How does a detective prove it?"))
V.line("But a camera shows the butler at the station at nine. Both can't be true. So the butler didn't do it.",
       r"But a camera says: at the station. *Impossible*, so *not the butler*.",
       (.1, add("i3", "icon", name="camera", x=1500, y=480, size=230, color=1, label="station, 9:00")), (.5, add("z", "mark", kind="no", x=1230, y=480, size=120)), (.5, pip("worried")), (.8, cross("i1")), gap=.9)

# ---- skeleton
V.line("That is proof by contradiction. Its skeleton has three steps. One: assume the opposite of your goal.",
       r"*Proof by contradiction*. Step 1: assume the *opposite* of the goal.",
       (0, clear()), (.6, add("s1", "text", text=r"1.  Assume $\neg$ goal.", x=300, y=380, size=76)), (.7, pip("point", look=[600, 400])),
       head=("The skeleton", "Three steps, always the same"))
V.line("Two: follow the rules, one small step at a time, until you get x and not x.",
       r"Step 2: small steps until you get *$x$ and $\neg x$*.",
       (.05, add("s2", "text", text=r"2.  Small steps, until  $x\land\neg x=\F$.", x=300, y=530, size=76)), (.75, hl("s2", color=4, dur=2.5)))
V.line("Three: so the assumption was false, and the goal is true.",
       r"Step 3: the assumption was false, so the *goal is true*.",
       (.05, add("s3", "text", text="3.  So the goal is true.", x=300, y=680, size=76, color=3)), (.7, pip("nod")))
V.line("Why does that work? Correct steps from true things never give nonsense. The only thing we made up was the assumption. So that's the wrong part.",
       r"Correct steps can't create nonsense, so *the assumption* is wrong.",
       (.1, pip("think")), (.3, hl("s2", dur=2)), (.6, hl("s1", color=4, dur=5)), (.88, pip("nod")), gap=.9)

# ---- cases
V.line("We need one more tool: proof with cases. Your key is in the bag or in the car. It's not in the bag. So it's in the car.",
       r"*Proof with cases*: bag or car. Not the bag, so the *car*.",
       (0, clear()), (.3, add("b", "icon", name="backpack", x=620, y=430, size=200, color="cyan", label="bag")), (.45, add("c", "icon", name="car", x=1300, y=430, size=200, color="cyan", label="car")), (.7, cross("b")), (.9, hl("c", color=3, dur=2)), (.9, pip("nod")),
       head=("One more tool", "Rule out one case"))
V.line("In the lecture's format: premises above the line, conclusion below. p or q, and not p, give q.",
       r"Lecture format: *premises* above the line, *conclusion* below.",
       (.35, add("cs", "tex", tex=r"\dfrac{\;p\lor q\;;\quad\neg p\;}{q}", x=960, y=770, size=84, align="center")), gap=.9)

# ---- worked example F20 Q7(d)
V.line("Now a real exam question. Jasmine is skiing, or it is not snowing. It is snowing, or Bart plays hockey.",
       r"Exam: two premises with *or*.",
       (0, clear()), (.25, add("q1", "text", text="Jasmine is skiing or it is not snowing.", x=X, y=330, size=56)), (.5, add("q1t", "tex", tex=r"j\lor\neg s", x=1420, y=332, size=80, color="cyan")), (.62, add("q2", "text", text="It is snowing or Bart plays hockey.", x=X, y=450, size=56)), (.95, add("q2t", "tex", tex=r"s\lor h", x=1420, y=452, size=80, color="cyan")),
       head=("Exam question", "Translate first"))
V.line("Show: Jasmine is skiing, or Bart plays hockey. So the goal is j or h.",
       r"The *goal*: $j\lor h$.",
       (0, add("ln", "line", pts=[[X, 505], [1690, 505]], color="dim", width=5)), (.05, add("q3", "text", text="So Jasmine is skiing or Bart plays hockey.", x=X, y=600, size=56)), (.75, add("q3t", "tex", tex=r"j\lor h", x=1420, y=602, size=80, color=2)), (.8, pip("nod")), gap=.8)
V.line("Step one: assume the opposite of the goal. Not, j or h.",
       r"Step 1: assume *$\neg(j\lor h)$*.",
       (0, clear()), (0, add("pr", "tex", tex=r"\cssId{a}{j\lor\neg s}\;;\quad \cssId{b}{s\lor h}", x=1300, y=165, size=66, color="cyan", over=True)),
       (.3, add("w1", "text", text=r"Assume $\neg(j\lor h)$.", x=X, y=330, size=64)), (.35, pip("write")),
       head=("Contradiction", "Write it like this"))
V.line("By De Morgan, neither of them holds. So not j, and not h.",
       r"De Morgan: *$\neg j$ and $\neg h$*.",
       (.45, add("w2", "text", text=r"Then $\neg j$ and $\neg h$.   (De Morgan)", x=790, y=330, size=64)), (.6, hl("w2", dur=2)))
V.line("Now the first premise: j or not s. j is ruled out. So not s: it is not snowing.",
       r"$j$ is ruled out, so *$\neg s$*.",
       (.1, hl("pr", part="a", dur=2)), (.3, add("w3", "tex", tex=r"\dfrac{j\lor\neg s\;;\quad\neg j}{\cssId{k}{\neg s}}", x=X, y=500, size=76, hide=["k"])), (.65, set_("w3", show="k")), (.8, add("w3t", "text", text="Proof with cases", x=790, y=500, size=56, color="dim")), (.85, pip("nod")))
V.line("Second premise: s or h. We just got not s. So h must hold.",
       r"$s$ is ruled out, so *$h$*.",
       (.05, hl("pr", part="b", dur=2)), (.25, add("w4", "tex", tex=r"\dfrac{s\lor h\;;\quad\neg s}{\cssId{k}{h}}", x=X, y=690, size=76, hide=["k"])), (.75, set_("w4", show="k")), (.8, add("w4t", "text", text="Proof with cases", x=790, y=690, size=56, color="dim")))
V.line("But we already had not h. h and not h is always false. There's the contradiction.",
       r"*$h\land\neg h=\F$*: contradiction.",
       (.05, hl("w2", color=4, dur=3)), (.35, add("w5", "text", text=r"$h\land\neg h=\F$, a contradiction.", x=X, y=850, size=64, color=4)), (.6, pip("wow")))
V.line("So the assumption was false, and j or h is true. Don't forget to write that last sentence.",
       r"So *$j\lor h$ is true*. Always write this last sentence.",
       (.1, hl("w1", color=4, dur=2.5)), (.35, add("w6", "text", text=r"So $j\lor h$. $\blacksquare$", x=1190, y=850, size=64, color=3)), (.6, pip("cheer")), gap=1.0)

# ---- trap, takeaway
V.line("The trap: assuming the goal itself. Then you use what you want to prove, and that proves nothing.",
       r"The trap: assuming *the goal itself*.",
       (0, clear()), (.12, add("t1", "text", text=r"Assume $j\lor h$.", x=960, y=430, size=86, align="center", color=4)), (.4, cross("t1")), (.4, pip("worried")), (.75, add("t2", "text", text=r"Assume $\neg(j\lor h)$.", x=960, y=630, size=86, align="center", color=3)),
       head=("Watch out", "Assume the opposite", 4), gap=.9)
V.line("Assume the opposite, take small steps, hit x and not x. Then the goal is proved.",
       r"*Assume the opposite*, reach *$x\land\neg x$*, goal proved.",
       (0, clear()), (.03, add("r1", "text", text=r"1.  assume $\neg$ goal", x=300, y=400, size=72)), (.3, add("r2", "text", text=r"2.  small steps, until $x\land\neg x$", x=300, y=540, size=72)), (.7, add("r3", "text", text="3.  so the goal holds", x=300, y=680, size=72, color=3)), (.8, pip("cheer")),
       head=("Remember", "The whole recipe", 3))

V.notes(understand="Assume that the goal is false and follow the rules. If you reach something impossible (x and ¬x), the assumption was the mistake, so the goal is true.",
        remember=["Skeleton: assume ¬goal, small steps with premises above the line and the conclusion below, reach x ∧ ¬x = F, so the goal holds.",
                  "Steps you may use: direct proof (p; p → q gives q), successive implications, contrapositive (p → q; ¬q gives ¬p), cases (p ∨ q; ¬p gives q).",
                  "Name the rule next to each step, and use only premises or lines you already have."],
        trap="Assuming the goal instead of its negation, or stopping at the contradiction without writing “so the goal holds”.",
        check=("Premises: p → q;  ¬r → p;  ¬q. Prove r by contradiction.", "Assume ¬r. With ¬r → p we get p (direct proof). With p → q we get q (direct proof). But ¬q is a premise: q ∧ ¬q = F. So ¬r is false and r holds."))
V.save()
