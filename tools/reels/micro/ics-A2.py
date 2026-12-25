from dsl import *
V = Video("ics-A2", topic="A2", title="Pseudocode and flowcharts", next="Next: computer organisation", poster=6)

def bx(id, v, cx, y, w=240, h=110, size=54, **k): return add(id, "box", x=cx - w / 2, y=y, w=w, h=h, value=v, size=size, **k)
def ar(id, a, b, **k): return add(id, "arrow", **{"from": a, "to": b}, **{"color": "dim", "width": 7, **k})
def tx(id, s, x, y, size=60, **k): return add(id, "text", text=s, x=x, y=y, size=size, **{"align": "center", **k})
def tq(id, s, x, y, size=80, **k): return add(id, "tex", tex=s, x=x, y=y, size=size, **{"align": "center", **k})
def fl(id, kind, text, x, y, w=290, h=110, **k): return add(id, "flow", kind=kind, text=text, x=x, y=y, w=w, h=h, size=46, **k)
YY = 420
def loop(first, x, y, f=0, d=.03):
    """The loop as a flowchart. first='if' pre-test, first='act' post-test. Returns events; ids: st q pr ad en, arrows e0..e4."""
    P = dict(q=590, pr=1020, ad=1450) if first == "if" else dict(pr=570, ad=980, q=1430)
    o = ["q", "pr", "ad"] if first == "if" else ["pr", "ad", "q"]; hw = dict(q=165, pr=145, ad=145)
    ev = [fl("st", "start", "Start", 220, YY, 200)] + [dict(q=fl("q", "if", "x < y?", P["q"], YY, 330, 190, color=2), pr=fl("pr", "io", "Print x", P["pr"], YY, color=0), ad=fl("ad", "step", "x = x + 1", P["ad"], YY, color=1))[k] for k in o]
    ev += [ar("e0", [328, YY], [P[o[0]] - hw[o[0]] - 8, YY])] + [ar(f"e{i + 1}", [P[o[i]] + hw[o[i]] + 8, YY], [P[o[i + 1]] - hw[o[i + 1]] - 8, YY]) for i in range(2)]
    top = [YY - 60, YY - 100]; a, b = o[2], o[0]; T = lambda k: YY - (103 if k == "q" else 63)
    ev += [add("e3", "arrow", **{"from": [P[a], T(a)], "to": [P[b], T(b)]}, via=[[P[a], 270], [P[b], 270]], color="dim", width=7), ar("e4", [P["q"], YY + 103], [P["q"], 632]), fl("en", "start", "End", P["q"], 690, 200)]
    ev += [tx("no", "no", P["q"] + 55, 585, 48, color=4), tx("ye", "yes", P["q"] + (215 if first == "if" else 65), YY - 22 if first == "if" else 316, 48, color=3, over=True)]
    s = 1020 if first == "if" else 700
    ev += [tq("x", f"x={x}", s - 205, 700, 84, color="cyan"), tq("y", f"y={y}", s + 85, 700, 84), tx("pt", "printed:", s - 160, 810, 54, color="dim"), add("ou", "tiles", cells=["", "", ""], x=s - 30, y=752, cell=84, gap=12)]
    return [(f + d * i, e) for i, e in enumerate(ev)]

# ---- hook
V.line("Two loops with the same action and the same question: is x less than y? With x seven and y four, one prints nothing. The other prints seven. Why?",
       r"Same action, same question, *different result*. Why?",
       (0, add("c1", "code", lines=["WHILE x < y", "  Print x", "  Add 1 to x"], x=200, y=360, size=56)), (.08, add("c2", "code", lines=["DO", "  Print x", "  Add 1 to x", "WHILE x < y"], x=1040, y=360, size=56)), (.05, pip("wave")), (.42, tq("v", "x=7,\\quad y=4", 830, 850, 76, color="cyan")), (.68, tx("r1", "nothing", 400, 730, 64, color=4)), (.82, tx("r2", "prints 7", 1250, 730, 64, color=3)), (.95, pip("think")),
       head=("The question", "Same loop, two results"))

# ---- symbols
S = [("start", "Start", "start or end", "Begin", 3), ("io", "Print x", "input, output", "Print x", 0), ("step", "x = x + 1", "process", "Add 1 to x", 1), ("if", "x < y?", "decision", "IF x < y", 2)]; SX = [260, 710, 1160, 1610]
V.line("Draw it, and you'll see it. A flowchart is a map of the steps. A rounded box is start or end. A slanted box: something goes in or out.",
       r"A *flowchart* is a map of the steps. Each shape has a meaning.",
       (0, clear()), *[e for i, f in [(0, .42), (1, .68)] for e in [(f, fl(f"s{i}", S[i][0], S[i][1], SX[i], 400, 330, 130, color=S[i][4])), (f + .06, tx(f"n{i}", S[i][2], SX[i], 570, 54, color=S[i][4]))]],
       head=("The symbols", "A map of the steps"))
V.line("A rectangle: the computer works something out. And a diamond asks a question. It's the only shape with two ways out: yes and no.",
       r"Only the *diamond* has two ways out: *yes* and *no*.",
       *[e for i, f in [(2, .02), (3, .38)] for e in [(f, fl(f"s{i}", S[i][0], S[i][1], SX[i], 400, 330, 200 if i == 3 else 130, color=S[i][4])), (f + .08, tx(f"n{i}", S[i][2], SX[i], 570, 54, color=S[i][4]))]], (.75, hl("s3", dur=2)))
V.line("Pseudocode says the same in words, half code and half English. Every shape becomes one line.",
       r"*Pseudocode*: the same steps in words, one line per shape.",
       *[(.25 + .15 * i, bx(f"p{i}", S[i][3], SX[i], 625, 370, 100, 50, color=S[i][4])) for i in range(4)], (.9, pip("nod")), gap=.9)

# ---- structures
def g(id, nodes, edges, c, **k): return add(id, "graph", nodes=nodes, edges=edges, names={n: "" for n in nodes}, color={list(nodes)[0]: c}, r=30, stagger=.06, **k)
V.line("The steps connect in four ways. Sequence: one after another. Decision: yes or no picks the path. Repetition: an arrow goes back. Case: one of several paths.",
       r"*Sequence*, *decision*, *repetition*, *case*",
       (0, clear()), (.17, tx("t0", "sequence", 270, 320, 58, color=0)), (.17, g("g0", {"a": [270, 420], "b": [270, 580], "c": [270, 740]}, ["a>b", "b>c"], 0)),
       (.35, tx("t1", "decision", 700, 320, 58, color=2)), (.35, g("g1", {"a": [700, 420], "b": [590, 580], "c": [810, 580], "d": [700, 740]}, ["a>b", "a>c", "b>d", "c>d"], 2)),
       (.6, tx("t2", "repetition", 1130, 320, 58, color="cyan")), (.6, g("g2", {"a": [1130, 420], "b": [1130, 640], "c": [1290, 580]}, ["a>b", "b>a", "a>c"], "cyan")),
       (.82, tx("t3", "case", 1590, 320, 58, color=3)), (.82, g("g3", {"a": [1590, 420], "b": [1440, 640], "c": [1540, 640], "d": [1640, 640], "e": [1740, 640]}, ["a>b", "a>c", "a>d", "a>e"], 3)),
       head=("Four structures", "How steps connect"), gap=.8)

# ---- pre-test
V.line("Now our first loop. It's called a pre-test loop, because the question comes first.",
       r"*Pre-test* loop: the question comes *first*.",
       (0, clear()), *loop("if", 7, 4, .02, .025), (.75, hl("q", dur=1.8)),
       head=("Pre-test loop", "Ask first, then act"))
V.line("Is seven less than four? No. So take the no arrow, straight to the end. The body never ran: zero times.",
       r"$7<4$? No. The body runs *0 times*.",
       (.02, hl("q", dur=1.6)), (.05, hl("x", dur=1.4)), (.3, set_("e4", color=4)), (.35, pulse("e4")), (.5, hl("en", dur=1.5)), (.65, set_("pr", fade=.3)), (.65, set_("ad", fade=.3)), (.9, pip("nod")), gap=.9)

# ---- post-test
V.line("The second one is a post-test loop. It acts first. It prints seven and adds one, so x is eight.",
       r"*Post-test* loop: act first. Prints 7, then $x=8$.",
       (0, clear()), *loop("act", 7, 4, .02, .02), (.45, pulse("e0")), (.52, hl("pr", dur=1.2)), (.6, set_("ou", i=0, val="7")), (.7, hl("ad", dur=1.2)), (.88, set_("x", tex="x=8")),
       head=("Post-test loop", "Act first, then ask"))
V.line("Only now it asks. Is eight less than four? No. So it stops, after one time.",
       r"$8<4$? No. The body ran *1 time*.",
       (.05, hl("q", dur=2)), (.55, set_("e4", color=4)), (.58, pulse("e4")), (.7, hl("en", dur=1.4)), (.9, hl("ou", dur=1.4)), gap=.8)
V.line("That's the whole difference. Pre-test can run zero times. Post-test runs at least once, like a password screen: it must ask you once before it can check.",
       r"Pre-test: *0 or more*. Post-test: *at least 1*.",
       (0, clear()), (.12, bx("a1", "pre-test", 420, 330, 480, 130, 64, color=2)), (.22, tx("a2", "0, 1, 2, ... times", 1060, 415, 72, color=2)), (.38, bx("b1", "post-test", 420, 560, 480, 130, 64, color=0)), (.45, tx("b2", "1, 2, 3, ... times", 1060, 645, 72, color=0)), (.65, add("lk", "icon", name="lock", x=1530, y=620, size=140, color="yellow")), (.9, hl("b2", dur=1.4)),
       head=("The difference", "Where the question sits"), gap=.9)

# ---- a loop that runs
it = []
for k, v in enumerate([2, 3, 4]):
    b = .3 + .15 * k; it += [(b, hl("q", dur=.5)), (b + .03, pulse("e1")), (b + .05, hl("pr", dur=.5)), (b + .06, set_("ou", i=k, val=str(v))), (b + .1, hl("ad", dur=.5)), (b + .11, set_("x", tex=f"x={v + 1}")), (b + .12, pulse("e3"))]
V.line("Now you trace one: pre-test, x two, y five. It prints two, then three, then four. Then x is five. Five less than five? No, stop.",
       r"$x=2,\ y=5$: prints *2, 3, 4*. Then $5<5$ is false.",
       (0, clear()), *loop("if", 2, 5, 0, .012), *it, (.84, hl("q", dur=1.6)), (.93, set_("e4", color=4)), (.95, pulse("e4")), (.96, hl("en", dur=1.4)),
       head=("Exam example", "Trace it step by step"), gap=.9)

# ---- trap, takeaway
V.line("The trap: leave out the step that adds one. Then x stays two, the answer is always yes, and the loop never ends. An infinite loop.",
       r"If $x$ never changes, the answer stays yes: an *infinite loop*.",
       (.02, pip("worried")), (.03, set_("e4", color="dim")), (.05, set_("x", tex="x=2")), (.06, set_("ou", cells=["", "", ""])), (.2, cross("ad")), (.4, hl("x", dur=1.5)), (.55, pulse("e1")), (.58, set_("ou", i=0, val="2")), (.65, pulse("e3")), (.7, pulse("e1")), (.72, set_("ou", i=1, val="2")), (.78, pulse("e3")), (.83, pulse("e1")), (.85, set_("ou", i=2, val="2")), (.9, pulse("e3")),
       head=("Watch out", "The loop that never ends", 4), gap=.9)
V.line("So follow the arrows with your finger, write down x after every step, and look where the diamond sits.",
       r"Follow the arrows, *write down x*, look *where the diamond sits*.",
       (0, clear()), (.08, tx("r1", "1. follow the arrows", 330, 390, 76, align="left")), (.38, tx("r2", "2. write down x after every step", 330, 550, 76, align="left", color="cyan")), (.72, tx("r3", "3. where is the diamond?", 330, 710, 76, align="left", color=2)), (.93, pip("cheer")),
       head=("Remember", "Trace it by hand", 3))

V.notes(understand="A flowchart draws an algorithm, pseudocode writes it in words. A loop is an arrow that goes back, and the diamond decides when it stops. If the diamond comes first, the body may never run.",
        remember=["Symbols: **rounded** = start or end, **parallelogram** = input or output, **rectangle** = process, **diamond** = decision (two exits).",
                  "Structures: **sequence, decision, repetition, case**.",
                  "**Pre-test** (while): 0 or more runs. **Post-test** (do-while): at least 1 run."],
        trap="Answering 0 runs for both loops when the condition is false at the start. The post-test loop still runs once. Also check that something inside the loop changes the condition, or it never ends.",
        check=("x = 6, y = 6. The body is “print x, add 1 to x”, the condition is x < y. What do the pre-test and the post-test loop print? And which symbol do you use for “print x”?",
               "Pre-test: 6 < 6 is false, so it prints **nothing** (0 runs). Post-test: it prints **6**, then x = 7 and 7 < 6 is false (1 run). “Print x” is output, so a **parallelogram**."))
V.save()
