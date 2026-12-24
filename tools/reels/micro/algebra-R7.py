from dsl import *
V = Video("algebra-R7", topic="R7", title="The power set", next="Next: relations", poster=7)

W, H, PX = 370, 150, 410                   # the subset cards: width, height, pitch
X = [160 + PX * i for i in range(4)]
Y1, Y2 = 300, 500
NAMES = {"e": (r"$\emptyset$", 0, 0), "a": (r"$\{a\}$", 1, 0), "b": (r"$\{b\}$", 2, 0), "ab": (r"$\{a,b\}$", 3, 0),
         "c": (r"$\{c\}$", 0, 1), "ac": (r"$\{a,c\}$", 1, 1), "bc": (r"$\{b,c\}$", 2, 1), "abc": (r"$\{a,b,c\}$", 3, 1)}
def xy(k): return X[NAMES[k][1]], (Y1, Y2)[NAMES[k][2]]
def cardbox(k, src=None, **kw): x, y = xy(src or k); return add("s_" + k, "box", x=x, y=y, w=W, h=H, value=NAMES[k][0], size=76, over=True, **kw)
def copy(f, src, k, col): return [(f, cardbox(k, src, color=col)), (f + .04, move("s_" + k, x=xy(k)[0], y=xy(k)[1]))]
def count(t): return set_("n", tex=t)

# ---- hook
V.line("Pizza time. Three toppings: basil, fish, egg. Take any of them, all of them, or none. How many different pizzas?",
       r"Three toppings, take any, all or none. *How many pizzas?*",
       (0, add("p", "icon", name="pizza", x=420, y=540, size=330, color="yellow")), (.02, pip("wave")), (.32, add("t1", "icon", name="leaf", x=930, y=520, size=180, color=3)), (.4, add("t2", "icon", name="fish", x=1220, y=520, size=180, color=0)), (.46, add("t3", "icon", name="egg-fried", x=1510, y=520, size=180, color=2)), (.88, pip("think")),
       head=("The question", "How many pizzas?"))
V.line("Call the toppings [a], b and c. Each pizza is a choice of toppings, so it's a subset of this set.",
       r"Toppings $X=\{a,b,c\}$. Each pizza is a *subset* of $X$.",
       (.12, add("l1", "text", text="$a$", x=930, y=720, size=84, align="center")), (.2, add("l2", "text", text="$b$", x=1220, y=720, size=84, align="center")), (.28, add("l3", "text", text="$c$", x=1510, y=720, size=84, align="center")), (.5, hl("l1", dur=1.5)), (.6, hl("l3", dur=1.5)), (.85, pip("nod")))

# ---- intuition: build it by doubling
V.line("Let's build all the subsets. Start with nothing allowed. Then there's just one: the empty set.",
       r"Start with nothing: only *$\emptyset$*, the plain pizza.",
       (0, clear()), (.7, cardbox("e")), (.8, add("n", "tex", tex=r"1", x=960, y=640, size=100, align="center", color="cyan")),
       head=("The idea", "Every element doubles the list"))
V.line("Now allow [a]. You can leave the empty set as it is, or put [a] in. Two subsets.",
       r"Allow $a$: leave it *out*, or put it *in*. Two subsets.",
       (.3, hl("s_e", dur=1.3)), *copy(.6, "e", "a", 3), (.85, count(r"1\to 2")))
V.line("Now allow b. Each of these two can stay as it is, or get a b. So the list doubles: four.",
       r"Allow $b$: every subset stays, or gets a $b$. *Doubled*: four.",
       (.25, hl("s_e", dur=1.2)), (.28, hl("s_a", dur=1.2)), *copy(.55, "e", "b", 0), *copy(.62, "a", "ab", 0), (.88, count(r"1\to 2\to 4")), gap=.8)
V.line("And c: all four stay, and all four get a copy with c. Eight pizzas.",
       r"Allow $c$: four stay, four copies get a $c$. *Eight*.",
       (.2, hl("s_e", dur=1)), (.22, hl("s_a", dur=1)), (.24, hl("s_b", dur=1)), (.26, hl("s_ab", dur=1)), *copy(.5, "e", "c", 2), *copy(.55, "a", "ac", 2), *copy(.6, "b", "bc", 2), *copy(.65, "ab", "abc", 2), (.3, move("n", y=820)), (.88, count(r"1\to 2\to 4\to 8")), (.92, pip("wow")), gap=.9)
V.line("The set of all these subsets is the power set of X. Notice who is in it: the empty set, and X itself.",
       r"The *power set* $P(X)$: all subsets, with $\emptyset$ and $X$ itself.",
       (.3, count(r"|P(X)|=8")), (.75, hl("s_e", dur=2)), (.9, hl("s_abc", dur=2)), (.95, pip("nod")), gap=.9)

# ---- why 2^n
V.line("Why does it always double? For every element there is one question: in or out? It's a switch, a one or a zero.",
       r"One question per element: *in or out?*",
       (0, clear()), *[(.35 + .05 * i, add(f"e{i}", "text", text=f"${v}$", x=560 + 400 * i, y=330, size=84, align="center", color="yellow")) for i, v in enumerate("abc")],
       *[(.4 + .05 * i, add(f"q{i}", "box", x=400 + 400 * i, y=370, w=320, h=190, value="in / out", size=72)) for i in range(3)],
       *[(.85 + .04 * i, set_(f"q{i}", value="1 / 0")) for i in range(3)], (.4, pip("think")),
       head=("Why it's a power of two", "In or out, for each element"))
V.line("Two choices, times two, times two. So eight. With n elements you get two to the n subsets.",
       r"$2\cdot 2\cdot 2=2^3=8$. In general: *$|P(X)|=2^{|X|}$*.",
       (.03, set_("q0", value="2")), (.14, set_("q1", value="2")), (.24, set_("q2", value="2")), (.36, add("m", "tex", tex=r"2\cdot 2\cdot 2=2^3=8", x=960, y=710, size=100, align="center")), (.75, set_("m", tex=r"|P(X)|=2^{n}\quad\text{for}\ n\ \text{elements}")), (.9, pip("nod")), gap=.9)

# ---- the exam question (final WS20/21, Q2 c)
V.line("Now a question from a real final. How many subsets of one to n contain both one and n?",
       r"Real final: how many subsets of $\{1,2,\dots,n\}$ contain *both 1 and $n$*?",
       (0, clear()), (.35, add("s", "tex", tex=r"\{\,\cssId{o}{1},2,\dots,\cssId{n}{n}\,\}", x=960, y=370, size=120, align="center")), (.75, hl("s", part="o", dur=2)), (.9, hl("s", part="n", dur=2)), (.95, pip("think")),
       head=("Exam question", "Some switches are locked"))
V.line("Try it with n equal to five. Five elements, five switches.",
       r"Try $n=5$: *five switches*.",
       (.1, set_("s", tex=r"\{1,2,3,4,5\}")), (.55, add("t", "tiles", cells=["?"] * 5, x=960, y=480, cell=150, gap=20, align="center")), *[(.6 + .05 * i, add(f"i{i}", "text", text=str(i + 1), x=620 + 170 * i, y=690, size=56, align="center", color="yellow")) for i in range(5)])
V.line("One must be in, so that switch is locked on. Five must be in, locked too. There's no choice left there.",
       r"1 and 5 *must* be in: those two switches are *locked*.",
       (.15, set_("t", i=0, val="1", mark={0: 4})), (.5, set_("t", i=4, val="1", mark={4: 4})), (.75, hl("t", cells=[0, 4], dur=2)), (.3, pip("point", look=[620, 550])))
V.line("Two, three and four are free. Two choices each: two times two times two is eight.",
       r"2, 3, 4 are free: $2\cdot 2\cdot 2=2^3=8$.",
       (.05, set_("t", mark={1: 3, 2: 3, 3: 3})), (.1, hl("t", cells=[1, 2, 3], dur=2)), (.5, add("r", "tex", tex=r"2\cdot 2\cdot 2=2^{5-2}=8", x=960, y=820, size=92, align="center")), gap=.8)
V.line("In general, two are locked and n minus two are free. So the answer is two to the power n minus two.",
       r"Two locked, $n-2$ free: *$2^{n-2}$* subsets (for $n\geq 2$).",
       (.1, hl("t", cells=[0, 4], dur=1.5)), (.35, hl("t", cells=[1, 2, 3], dur=1.5)), (.03, set_("s", tex=r"\{1,2,\dots,n\}")), (.05, set_("i2", text="...")), (.05, set_("i3", text="$n-1$")), (.05, set_("i4", text="$n$")), (.75, set_("r", tex=r"2^{n-2}\ \text{subsets}")), (.9, pip("cheer")), gap=1)

# ---- trap + takeaway
V.line("The trap: the elements of a power set are sets. So [a] alone is not in it. The set with [a] is.",
       r"The trap: elements of $P(X)$ are *sets*. $a\notin P(X)$.",
       (0, clear()), (.2, add("w", "tex", tex=r"a\in P(X)", x=560, y=520, size=120, align="center")), (.5, pip("worried")), (.58, cross("w")), (.8, add("g", "tex", tex=r"\{a\}\in P(X)", x=1320, y=520, size=120, align="center", color=3)),
       head=("Watch out", "Mind the brackets", 4), gap=.9)
V.line("So when you count subsets, give every element a switch. Count the free switches. The answer is two to that number.",
       r"Count the *free switches* $k$. The answer is *$2^k$*.",
       (0, clear()), (.25, add("f", "tiles", cells=["?", "?", "?"], x=960, y=340, cell=170, gap=24, align="center")), (.52, hl("f", dur=2)), (.78, add("z", "tex", tex=r"2^{\text{free switches}}", x=960, y=740, size=140, align="center", color="cyan")), (.9, pip("cheer")),
       head=("Remember", "Two choices per free element", 3))

V.notes(understand="The power set P(X) is the set of all subsets of X. A subset is made by answering one question for each element, in or out, so every extra element doubles the number of subsets.",
        remember=["|P(X)| = 2ⁿ when X has n elements. ∅ and X always belong to P(X).",
                  "Subsets that must contain (or must avoid) certain elements: only the other elements are free. Containing both 1 and n: 2ⁿ⁻².",
                  "The elements of P(X) are sets: {a} ∈ P({a}), but a ∉ P({a})."],
        trap="Forgetting ∅ or X itself when listing P(X). Check with 2ⁿ: a list for 3 elements needs 8 entries.",
        check=("How many subsets of {1, 2, …, 7} contain 1 and 2 but not 7? List P({x, y}) too.",
               "1 and 2 are locked in, 7 is locked out, so 3, 4, 5, 6 are free: 2⁴ = 16. P({x, y}) = {∅, {x}, {y}, {x, y}}."))
V.save()
