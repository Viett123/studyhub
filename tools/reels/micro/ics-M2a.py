from dsl import *
V = Video("ics-M2a", topic="M2", title="Three ways a machine learns", part="Part 1 of 2", next="Next: the seven steps", poster=6)

def ic(id, name, x, y, size=170, **k): return add(id, "icon", name=name, x=x, y=y, size=size, **k)
def bx(id, v, cx, y, w=240, h=90, size=50, **k): return add(id, "box", x=cx - w / 2, y=y, w=w, h=h, value=v, size=size, **k)
def ar(id, a, b, **k): return add(id, "arrow", **{"from": a, "to": b}, **{"color": "dim", "width": 7, **k})
def tx(id, s, x, y, size=60, **k): return add(id, "text", text=s, x=x, y=y, size=size, **{"align": "center", **k})
X = [330, 750, 1170, 1590]; F = ["apple", "banana", "banana", "apple"]; FC = {"apple": 4, "banana": "yellow"}

# ---- hook
V.line("Write a rule for a computer: what is an apple? Something red and round?",
       r"A rule for a computer: *what is an apple?*",
       (0, ic("a1", "apple", 560, 390, 250, color=4)), (.1, pip("wave")), (.55, add("r", "code", lines=["IF red AND round THEN apple"], x=420, y=760, size=64)), (.9, add("m1", "mark", kind="yes", x=560, y=600, size=84)),
       head=("The question", "How do you describe an apple?"))
V.line("Then a green apple comes along, and your rule says no. You could go on adding rules forever.",
       r"A *green* apple breaks the rule. You'd add rules forever.",
       (.1, ic("a2", "apple", 1240, 390, 250, color=3)), (.45, add("m2", "mark", kind="no", x=1240, y=600, size=78)), (.5, pip("worried")), (.7, hl("r", dur=1.8)), gap=.8)

# ---- the idea
V.line("So turn it around. Give the computer many examples, and let it build the rule itself. That built rule is called a model.",
       r"Give *examples* instead. The computer builds the rule itself: a *model*.",
       (0, clear()), *[(.15 + .05 * i, ic(f"f{i}", F[i], 230 + 210 * (i % 2), 420 + 230 * (i // 2), 150, color=FC[F[i]])) for i in range(4)],
       (.45, ar("g1", [580, 535], [760, 535], color="cyan")), (.5, bx("tr", "training", 960, 460, 360, 150, 60)), (.75, ar("g2", [1160, 535], [1320, 535], color="cyan")), (.85, bx("mo", "model", 1500, 460, 320, 150, 64, color=1)),
       head=("The idea", "Learn from examples"))
V.line("That's machine learning: algorithms that improve automatically through experience, without being explicitly programmed.",
       r"*Machine learning*: algorithms that improve automatically through experience, without being explicitly programmed.",
       (.1, pulse("g1")), (.3, hl("tr", dur=1.8)), (.5, pulse("g2")), (.65, hl("mo", dur=1.8)), (.9, pip("nod")), gap=.8)
V.line("There are three types. To tell them apart, ask one question: what does the machine get to learn from?",
       r"Three types. Ask: *what does the machine get to learn from?*",
       (0, clear()), (.1, bx("t1", "supervised", 380, 480, 460, 150, 58, color=0)), (.17, bx("t2", "unsupervised", 960, 480, 460, 150, 58, color=1)), (.24, bx("t3", "reinforcement", 1540, 480, 460, 150, 58, color=2)), (.5, pip("think")),
       (.7, hl("t1", dur=.8)), (.8, hl("t2", dur=.8)), (.9, hl("t3", dur=.8)),
       head=("Three types", "What do you give the machine?"))

# ---- supervised
V.line("Type one: fruit with labels. Every picture comes with the right answer.",
       r"Every example has a *label*: the right answer.",
       (0, clear()), *[(.12 + .05 * i, ic(f"f{i}", F[i], X[i], 350, color=FC[F[i]], over=True)) for i in range(4)], *[(.45 + .1 * i, bx(f"l{i}", F[i], X[i], 465, color=0)) for i in range(4)],
       head=("Type 1: supervised", "Examples with answers", 0))
V.line("The machine guesses, compares with the label, and corrects itself. Like practising with an answer key. That's supervised learning.",
       r"Guess, compare with the label, correct: *supervised learning*.",
       (.02, ar("g", [330, 562], [330, 665])), (.04, bx("mo", "model", 330, 680, 300, 120, 56, color=1)), (.1, ar("h", [495, 740], [640, 740])), (.12, bx("gu", "banana?", 800, 690, 290, 100, 52)), (.27, hl("l0", dur=1.2)), (.32, add("no", "mark", kind="no", x=1040, y=740, size=66)),
       (.42, rm("no")), (.46, set_("gu", value="apple")), (.52, add("ok", "mark", kind="yes", x=1040, y=740, size=72)), (.85, pip("nod")), gap=.8)
V.line("If the answer is a category, like apple or banana, it's called classification.",
       r"Answer is a *category*: *classification*",
       (0, rm("g", "mo", "h", "gu", "ok")), *[(.3 + .08 * i, hl(f"l{i}", dur=1)) for i in range(4)], (.75, tx("c", "category = *classification*", 960, 755, 72)))
V.line("If the answer is a number, like the weight in grams, it's called regression.",
       r"Answer is a *number*: *regression*",
       *[(.3 + .08 * i, set_(f"l{i}", value=v)) for i, v in enumerate(["150 g", "120 g", "110 g", "180 g"])], (.78, set_("c", text="number = *regression*")), gap=.9)

# ---- unsupervised
V.line("Type two: take all the labels away. Now nobody tells the machine what is right.",
       r"Now *no labels*. Nobody says what is right.",
       (0, rm("c")), *[(.2 + .07 * i, rm(f"l{i}")) for i in range(4)], (.6, pip("think")),
       head=("Type 2: unsupervised", "Examples without answers", 1))
V.line("But it can still see that some things look alike, and put them in groups. That's clustering.",
       r"Group what looks alike: *clustering*",
       (.05, add("o1", "shape", rx=350, ry=200, x=560, y=500, color=1)), (.05, add("o2", "shape", rx=350, ry=200, x=1330, y=500, color=1)),
       (.3, move("f0", x=440, y=500)), (.38, move("f3", x=680, y=500)), (.46, move("f1", x=1210, y=500)), (.54, move("f2", x=1450, y=500)), (.8, tx("c1", "group 1", 560, 775, 60, color=1)), (.86, tx("c2", "group 2", 1330, 775, 60, color=1)))
V.line("Or it finds things that go together. People who buy bread also buy butter. That's association.",
       r"Find what goes together: *association*",
       (0, clear()), (.1, ic("ca", "shopping-cart", 300, 520, 230, color=1)), (.4, bx("br", "bread", 780, 450, 340, 140, 64)), (.55, add("ln", "line", pts=[[965, 520], [1195, 520]], color="cyan", width=9)), (.6, bx("bu", "butter", 1380, 450, 340, 140, 64)), (.8, hl("br", dur=1.4)), (.8, hl("bu", dur=1.4)), gap=.9)

# ---- reinforcement
V.line("Type three: no examples at all. Your cat tries something. After that comes a treat, or no treat.",
       r"No examples. It *tries*, then gets a *treat* or nothing.",
       (0, clear()), (.1, ic("cat", "cat", 420, 520, 240, color=2)), (.3, ic("ho", "house", 1360, 520, 240, color=0)), (.4, ar("ac", [560, 440], [1220, 440], color="cyan")), (.65, ic("tr", "fish", 1175, 620, 90, color=3)), (.75, move("tr", x=590, y=620)), (.95, hl("cat", dur=1)),
       head=("Type 3: reinforcement", "Learning from rewards", 2))
V.line("The cat is the agent, your house is the environment. Sitting is its state. Walking is an action. The treat is the reward.",
       r"*Agent*, *environment*, *state*, *action*, *reward*",
       (.05, tx("n1", "agent", 420, 740, 60, color=2)), (.28, tx("n2", "environment", 1360, 740, 60, color=0)), (.45, tx("n3", "state: sitting", 420, 350, 52)), (.65, tx("n4", "action: walk", 890, 405, 56, color="cyan")), (.66, pulse("ac")),
       (.86, tx("n5", "reward", 890, 725, 56, color=3)), (.86, hl("tr", dur=1.4)))
V.line("After many tries, it knows what to do in each state to get more treats. That know-how is its policy.",
       r"*Policy*: how the agent chooses an action in each state.",
       (.05, pulse("ac")), (.15, move("tr", x=1175)), (.3, move("tr", x=590)), (.45, pulse("ac")), (.8, hl("cat", dur=1.8)), (.9, pip("nod")), gap=.9)

# ---- example
V.line("Now classify some tasks. Tomorrow's temperature, learned from past days: answers are given, and it's a number. Supervised, regression.",
       r"Temperature: answers given, a number. *Supervised, regression*.",
       (0, clear()), (.05, add("t", "table", rows=[["task", "answers given?", "type"], ["tomorrow's temperature", "", ""], ["group shoppers", "", ""], ["robot scores for walking", "", ""]], x=130, y=290, size=50, rowh=115, colw=[640, 420, 600], n=1)),
       (.2, set_("t", n=2)), (.5, set_("t", cell=[1, 1], val="yes, a number")), (.85, set_("t", cell=[1, 2], val="*supervised, regression*")),
       head=("Exam question", "Which type is it?"))
V.line("Shoppers in groups, with no labels: unsupervised, clustering. A robot that scores points for walking: reinforcement.",
       r"No labels: *unsupervised*. Points for acting: *reinforcement*.",
       (.05, set_("t", n=3)), (.2, set_("t", cell=[2, 1], val="no")), (.35, set_("t", cell=[2, 2], val="*unsupervised, clustering*")), (.6, set_("t", n=4)), (.75, set_("t", cell=[3, 1], val="only rewards")), (.9, set_("t", cell=[3, 2], val="*reinforcement*")), gap=.9)

# ---- trap
V.line("Careful: clustering makes groups too, but it isn't classification. Classification learns names that you gave it. Clustering has no names.",
       r"*Classification* learns your labels. *Clustering* has none.",
       (0, clear()), (.02, pip("worried")), (.1, tx("h2", "clustering", 1240, 320, 68, color=1)), (.13, ic("p3", "apple", 1130, 470, 170, color=4)), (.16, ic("p4", "apple", 1350, 470, 170, color=3)), (.38, tx("h1", "classification", 520, 320, 68, color=0)), (.42, ic("p1", "apple", 410, 470, 170, color=4)), (.45, ic("p2", "apple", 630, 470, 170, color=3)),
       (.6, bx("q1", "apple", 410, 600, 200, color=0)), (.64, bx("q2", "apple", 630, 600, 200, color=0)), (.88, bx("q3", "group 1", 1240, 600, 420, color=1)),
       head=("Watch out", "Grouping is not classifying", 4), gap=.9)

# ---- takeaway
V.line("So ask what it learns from. Right answers: supervised. No answers: unsupervised. Rewards after acting: reinforcement.",
       r"Right answers, no answers, or rewards: *that decides the type*.",
       (0, clear()), *[e for i, (f, a, b, c) in enumerate([(.25, "right answers", "supervised", 0), (.48, "no answers", "unsupervised", 1), (.72, "rewards after acting", "reinforcement", 2)]) for e in
                       [(f, tx(f"a{i}", a, 200, 390 + 160 * i, 68, align="left")), (f + .08, ar(f"b{i}", [900, 367 + 160 * i], [1030, 367 + 160 * i])), (f + .1, tx(f"c{i}", b, 1080, 390 + 160 * i, 72, align="left", color=c))]], (.95, pip("cheer")),
       head=("Remember", "What does it learn from?", 3))

V.notes(understand="Machine learning means the computer builds a model from training data instead of following rules you wrote. The three types differ in what the machine gets: examples with right answers, examples without answers, or rewards after it acts.",
        remember=["**Supervised**: labelled data. Category = **classification**, number = **regression**.",
                  "**Unsupervised**: unlabelled data. **Clustering** groups similar items, **association** finds what goes together.",
                  "**Reinforcement**: an **agent** in an **environment** has a **state**, takes an **action**, gets a **reward** or penalty, and improves its **policy**."],
        trap="Calling clustering a kind of classification. Classification needs labels in the training data; clustering finds groups by itself and cannot name them. Also: logistic regression predicts a probability and is used for classification, despite its name.",
        check=("Name the type and the task: (a) predict a house price from 1,000 past sales, (b) decide if a photo shows a ripe or a raw tomato, using labelled photos, (c) find groups of similar songs without labels, (d) a program learns a game by winning or losing points.",
               "(a) **Supervised, regression**: known answers, a number. (b) **Supervised, classification**: known answers, a category. (c) **Unsupervised, clustering**: no labels, groups. (d) **Reinforcement**: it learns from rewards and penalties."))
V.save()
