from dsl import *
V = Video("ics-A1", topic="A1", title="What counts as an algorithm", next="Next: pseudocode and flowcharts", poster=8)

def ic(id, name, x, y, size=130, **k): return add(id, "icon", name=name, x=x, y=y, size=size, **k)
def ar(id, a, b, **k): return add(id, "arrow", **{"from": a, "to": b}, **{"color": "dim", **k})
def tx(id, s, x, y, size=60, **k): return add(id, "text", text=s, x=x, y=y, size=size, **{"align": "center", **k})
def bx(id, v, x, y, w=300, h=120, size=52, **k): return add(id, "box", x=x, y=y, w=w, h=h, value=v, size=size, **k)
T = ["1  one meaning", "2  doable", "3  it ends"]
def test(i, f): return (f, bx(f"T{i}", T[i], 150 + 540 * i, 245, 500, 100, 52, color="dim"))
KEEP = ["T0", "T1", "T2"]

# ---- hook
V.line("You give a kitchen robot a recipe. Boil water. Add the pasta. Cook until good. And the robot never finishes. Why?",
       r"The robot gets a recipe, and *never finishes*. Why?",
       (.02, ic("pot", "cooking-pot", 1330, 510, 330, color="cyan")), (.28, tx("s1", "1. boil water", 200, 400, 76, align="left")), (.42, tx("s2", "2. add the pasta", 200, 540, 76, align="left")), (.56, tx("s3", "3. cook until good", 200, 680, 76, align="left")), (.72, hl("pot", dur=1.5)),
       (.05, pip("wave")), (.85, pip("think")), head=("The question", "A recipe for a robot"))
V.line("You know when pasta is good. A machine doesn't. For a machine, good is not a step.",
       r"\"Until good\" means *nothing* to a machine.".replace('\\"', '"'),
       (.1, set_("s3", text="3. cook until *good*")), (.4, add("m", "mark", kind="no", x=950, y=655, size=84)), (.5, pip("worried", say="??")), gap=.8)

# ---- the definition
V.line("An algorithm is a set of steps that defines how a task is performed. But a list of steps only counts if it passes three tests.",
       r"*Algorithm*: a set of steps that defines how a task is performed.",
       (0, clear()), (.08, bx("a1", "step", 330, 560, 240)), (.14, ar("w1", [585, 620], [715, 620])), (.16, bx("a2", "step", 730, 560, 240)), (.22, ar("w2", [985, 620], [1115, 620])), (.24, bx("a3", "step", 1130, 560, 240)), (.4, ar("w3", [1385, 620], [1500, 620])), (.42, ic("ok", "flag", 1570, 610, 110, color=3)),
       test(0, .78), test(1, .85), test(2, .92), head=("The definition", "Three tests for a list of steps"))
V.line("Test one: well-ordered and unambiguous. You always know which step comes next, and every step has only one meaning.",
       r"1. *Well-ordered and unambiguous*",
       (.02, set_("T0", color="yellow")), (.4, pulse("w1")), (.4, hl("a1", dur=.8)), (.5, hl("a2", dur=.8)), (.52, pulse("w2")), (.6, hl("a3", dur=.8)), (.85, pip("nod")))
V.line("Cook until good fails here, because good means something else to everybody. Better: cook for nine minutes.",
       r"\"Until good\" is *ambiguous*. Better: *9 minutes*.".replace('\\"', '"'),
       (0, clear(*KEEP)), (.05, tx("g", "cook until good", 900, 500, 80)), (.35, ic("u1", "user-round", 480, 640, 100, color=0)), (.37, tx("v1", "7 min?", 480, 770, 56)), (.42, ic("u2", "user-round", 900, 640, 100, color=2)), (.44, tx("v2", "10 min?", 900, 770, 56)), (.49, ic("u3", "user-round", 1320, 640, 100, color=1)), (.51, tx("v3", "15 min?", 1320, 770, 56)),
       (.68, rm("u1", "u2", "u3", "v1", "v2", "v3")), (.7, cross("g")), (.8, tx("h", "cook for *9 minutes*", 900, 690, 88)), (.95, add("y", "mark", kind="yes", x=1390, y=660, size=84)), gap=.9)
V.line("Test two: effectively computable. That means every step can really be carried out. Find the largest prime number can't: the primes never end.",
       r"2. *Effectively computable*: every step can really be done.",
       (0, clear(*KEEP)), (.02, set_("T0", color="dim")), (.03, set_("T1", color="yellow")), (.45, tx("g", "find the largest prime", 900, 500, 80)), (.7, add("p", "tiles", cells=["2", "3", "5", "7", "11", "13", "17", "19", "23", "..."], x=330, y=600, cell=106, gap=10)), (.75, ar("e", [1500, 653], [1700, 653], color="yellow", width=8)), (.8, pulse("e")), (.92, cross("g")), (.94, pip("worried", say="...")), gap=.9)
V.line("Test three: it terminates. It stops after a finite number of steps. Now read a shampoo bottle: wet hair, lather, rinse, repeat.",
       r"3. *It terminates*: it stops after finitely many steps.",
       (0, clear(*KEEP)), (.02, set_("T1", color="dim")), (.03, set_("T2", color="yellow")), (.66, bx("b1", "wet hair", 270, 500)), (.75, bx("b2", "lather", 690, 500)), (.75, ar("k1", [580, 560], [680, 560])), (.82, bx("b3", "rinse", 1110, 500)), (.82, ar("k2", [1000, 560], [1100, 560])),
       (.9, add("lo", "arrow", **{"from": [1260, 630], "to": [420, 630]}, via=[[1260, 740], [420, 740]], color="yellow", width=8, label="repeat")))
V.line("Repeat how often? A person stops by common sense. A robot washes forever. Better: repeat two times.",
       r"Repeat *how often*? A robot would never stop.",
       *[(.05 + .09 * i, tx("cn", "round 1", 1580, 580, 64, color=4) if i == 0 else set_("cn", text=f"round {[0, 2, 3, 4, 50, 999][i]}")) for i in range(6)], (.1, pulse("lo")), (.3, pulse("lo")), (.45, pulse("lo")), (.55, pip("worried")), (.75, rm("lo", "cn")), (.77, add("l2", "arrow", **{"from": [1260, 630], "to": [420, 630]}, via=[[1260, 740], [420, 740]], color=3, width=8, label="repeat 2 times")), (.93, add("y", "mark", kind="yes", x=1580, y=560, size=100)), gap=.9)
V.line("Now our recipe passes. Boil water, add the pasta, cook nine minutes, take it out. Clear, doable, and it ends.",
       r"*One meaning, doable, it ends*: now it is an algorithm.",
       (0, clear(*KEEP)), (.01, set_("T2", color="dim")), (.02, ic("pot", "cooking-pot", 1300, 610, 270, color="cyan")), *[(f, tx(f"s{i}", s, 200, 470 + 105 * i, 68, align="left")) for i, (f, s) in enumerate([(.2, "1. boil water"), (.3, "2. add the pasta"), (.42, "3. cook 9 minutes"), (.55, "4. take it out")])],
       (.7, set_("T0", color=3)), (.8, set_("T1", color=3)), (.9, set_("T2", color=3)), (.92, pip("nod")), gap=1)

# ---- five words
V.line("Four more words. The algorithm is the idea. Programming means writing it down for a computer. The result is a program.",
       r"*Algorithm* = idea. *Program* = the idea written down.",
       (0, clear()), (.2, ic("i", "lightbulb", 420, 430, 210, color="yellow")), (.22, tx("it", "algorithm", 420, 620)), (.45, ar("pr", [570, 430], [880, 430], color=0, width=8, label="programming")), (.55, pulse("pr")), (.8, ic("f", "file-code", 1040, 430, 210, color=0)), (.82, tx("ft", "program", 1040, 620)),
       head=("The words around it", "Idea, text, machine"))
V.line("Algorithms and programs together are software. The machine that runs them, the equipment, is hardware.",
       r"*Software* = programs and algorithms. *Hardware* = equipment.",
       (.12, add("sw", "shape", kind="rect", w=960, h=450, x=730, y=470, color="cyan", dash=True, over=True)), (.35, tx("sl", "software", 730, 770, 64, color="cyan")), (.55, ic("hw", "pc-case", 1530, 430, 210, color=2)), (.6, ar("rn", [1220, 430], [1400, 430])), (.65, pulse("rn")), (.85, tx("ht", "hardware", 1530, 620, 60, color=2)), gap=.9)

# ---- exam
V.line("Exam question. Pick a number. If it is good, stop. Otherwise, start again. Is this an algorithm?",
       r"Is this an *algorithm*?",
       (0, clear()), (.14, add("c", "code", lines=["1. pick a number", "2. if it is good: stop", "3. otherwise: go to 1"], x=150, y=370, size=62)), (.85, pip("think")), head=("Exam question", "Run the three tests"))
V.line("Good is ambiguous, so test one fails. Then nobody can really check it, so test two fails. And it may run forever: test three fails.",
       r"Ambiguous, can't be checked, may *run forever*.",
       (.02, hl("c", line=1, dur=1.5)), *[(f, tx(f"r{i}", s, 1090, 370 + 150 * i, 64, align="left")) for i, (f, s) in enumerate([(.1, "one meaning"), (.42, "doable"), (.75, "it ends")])], *[(f, add(f"x{i}", "mark", kind="no", x=1600, y=350 + 150 * i, size=80)) for i, f in enumerate([.22, .6, .93])], (.7, hl("c", line=2, dur=1.8)),
       (.95, tx("no", "Not an algorithm", 560, 760, 80, color=4)), gap=1)

# ---- trap, takeaway
V.line("Don't say yes just because the steps have numbers. One failed test is enough for a no.",
       r"Numbered steps are *not enough*. One failed test means no.",
       (0, clear()), (.1, tx("n1", "1. 2. 3. $\\to$ algorithm", 900, 480, 100)), (.35, cross("n1")), (.4, pip("worried")), (.6, tx("n2", "1 failed test $\\to$ *no*", 900, 700, 88)), head=("Watch out", "Numbers don't make an algorithm", 4))
V.line("For full marks: name the three tests, say which one fails and why. Then repair the step.",
       r"Name the *three tests*, say which *fails and why*, then *repair* it.",
       (0, clear()), *[(f, bx(f"z{i}", s, 210 + 470 * i, 330, 430, 130, 52, color=c)) for i, (f, s, c) in enumerate([(.22, "one meaning", "cyan"), (.28, "doable", "cyan"), (.34, "it ends", "cyan")])], (.55, tx("q1", "good?", 560, 660, 88, color=4)), (.6, cross("q1")), (.8, ar("q2", [720, 630], [920, 630], color=3, width=8)), (.85, tx("q3", "9 minutes", 1160, 660, 88, color=3)), head=("Remember", "Clear, doable, finished", 3))
V.line("An algorithm is clear, it can be done, and it ends.",
       r"An algorithm is *clear*, *doable*, and it *ends*.",
       (.25, hl("z0", dur=1.2)), (.5, hl("z1", dur=1.2)), (.8, hl("z2", dur=1.5)), (.85, pip("cheer")))

V.notes(understand="An algorithm is a list of steps that even a machine without common sense can follow to the end. The three tests check exactly this: one meaning, doable, it stops.",
        remember=["Three conditions: **well-ordered and unambiguous**, **effectively computable**, **terminates**.",
                  "Program = a representation of an algorithm. Programming = developing a program. Software = programs and algorithms. Hardware = equipment.",
                  "Computer science is the study of algorithms."],
        trap="Calling every numbered list an algorithm. \"Wet hair, lather, rinse, repeat\" never terminates, so it is not one.",
        check=("\"1. Set x to 10. 2. Subtract 3 from x. 3. If x is not 0, go to step 2. 4. Print x.\" Is this an algorithm? Check all three conditions.",
               "**No.** The steps are clear and doable, but it does not terminate: x is 7, 4, 1, −2, ... and never exactly 0. Repair: \"if x > 0, go to step 2\". Then it stops at −2."))
V.save()
