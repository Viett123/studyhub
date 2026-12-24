from dsl import *
V = Video("algebra-R16b", topic="R16", title="Hasse diagrams", part="Part 2 of 2", next="Next: division and mod", poster=6)

# ---- hook
V.line("Here is divides on three, four, six and twelve. Eight arrows for only four numbers.",
       r"$a\mid b$ on $\{3,4,6,12\}$: *8 arrows* for 4 numbers.",
       (0, add("d", "graph", nodes={"3": [640, 760], "6": [640, 550], "4": [1130, 550], "12": [885, 370]}, r=54, size=56)),
       (.12, set_("d", addEdge="3>6")), (.2, set_("d", addEdge="3>12")), (.28, set_("d", addEdge="6>12")), (.36, set_("d", addEdge="4>12")), *[(.5 + .08 * i, set_("d", addEdge=f"{n}>{n}")) for i, n in enumerate(["3", "4", "6", "12"])],
       (.1, pip("wave")), head=("The question", "Do we need all these arrows?"))
V.line("Many of these arrows you could guess. A Hasse diagram draws only the ones you can't guess.",
       r"*Hasse diagram*: draw only the arrows you *can't guess*.",
       (.15, hl("d", edge="3>3")), (.25, hl("d", edge="12>12")), (.7, hl("d", edge="3>6")), (.8, hl("d", edge="6>12")), (.35, pip("think")), gap=.8)

# ---- the three clean-ups
V.line("Step one. A partial order is reflexive: everyone always has a loop. So we don't draw the loops.",
       r"Reflexive: every loop is there anyway. *Drop the loops*.",
       (.2, set_("d", edgeColor=["3>3", "4>4", "6>6", "12>12"], color=4)), (.75, set_("d", rmEdge=["3>3", "4>4", "6>6", "12>12"])), (.9, pip("nod")),
       head=("Step 1", "Drop the loops"))
V.line("Step two. Three goes to six, and six goes to twelve. It's transitive, so three to twelve is clear.",
       r"$3\to 6\to 12$, so $3\to 12$ is clear.",
       (.12, hl("d", edge="3>6")), (.35, hl("d", edge="6>12")), (.75, set_("d", edgeColor="3>12", color=4)),
       head=("Step 2", "Drop the shortcuts"))
V.line("So we erase that shortcut too.",
       r"Transitive: *drop the shortcuts*.",
       (.4, set_("d", rmEdge="3>12")), (.7, pip("nod")))
V.line("Step three. Always put the smaller element lower. Then every arrow points up, and a plain line is enough.",
       r"Smaller elements lower: every arrow points *up*, so a plain line will do.",
       (.2, hl("d", node="3")), (.32, add("up", "arrow", **{"from": [380, 790], "to": [380, 340]}, color="cyan", width=8)), (.5, pulse("up")),
       (.8, set_("d", rmEdge=["3>6", "6>12", "4>12"])), (.8, set_("d", addEdge=["3-6", "6-12", "4-12"], color="cyan")),
       head=("Step 3", "Everything points up"))
V.line("Three lines instead of eight arrows, and nothing is lost. That's the Hasse diagram.",
       r"*3 lines* instead of 8 arrows, and nothing is lost.",
       (.05, hl("d", edge="3-6")), (.13, hl("d", edge="6-12")), (.21, hl("d", edge="4-12")), (.75, pip("cheer")), gap=.9)
V.line("Read it by walking up. From three you can climb to twelve. So three divides twelve.",
       r"*Walk up*: $3\to 6\to 12$, so $3\mid 12$.",
       (0, rm("up")), (.35, hl("d", edge="3-6", dur=2.5)), (.55, hl("d", edge="6-12", dur=2.5)),
       head=("Read it", "Walk upwards"))
V.line("From four you can't climb to six. So they are incomparable. A line means: directly above, with nothing in between. We say twelve covers six.",
       r"A line: *directly above*, nothing in between. $12$ *covers* $6$.",
       (.02, hl("d", node="4")), (.12, hl("d", node="6")), (.6, hl("d", edge="6-12", dur=3)), (.85, hl("d", node="12")), gap=.9)

# ---- exam example (one small graph per number, so that they can appear one by one)
P = {"3": [500, 790], "5": [980, 790], "9": [500, 570], "24": [200, 570], "15": [860, 570], "45": [680, 345]}
node = lambda n: add("n" + n, "graph", nodes={n: P[n]}, r=56, size=56)
def ln(a, b):
    (x, y), (u, v) = P[a], P[b]; d = ((u - x) ** 2 + (v - y) ** 2) ** .5; k = 58 / d
    return add(f"l{a}_{b}", "line", pts=[[x + (u - x) * k, y + (v - y) * k], [u - (u - x) * k, v - (v - y) * k]], color="cyan", width=6)
V.line("Now a real exam question: divides on three, five, nine, fifteen, twenty-four and forty-five.",
       r"Exam: draw the Hasse diagram of $a\mid b$ on $\{3,5,9,15,24,45\}$.",
       (0, clear()), (.05, add("s", "tex", tex=r"\{3,\ 5,\ 9,\ 15,\ 24,\ 45\}", x=960, y=560, size=120, align="center")), (.2, pip("write")),
       head=("Exam task", "Draw the Hasse diagram"))
V.line("Nothing smaller divides three or five. So they go at the bottom.",
       r"Nothing below $3$ and $5$: they go to the *bottom*.",
       (0, move("s", x=1370, y=300, s=.45)), (.3, node("3")), (.4, node("5")))
V.line("Nine: only three divides it. Twenty-four: from our list, only three. Fifteen: three and five.",
       r"$9$: only 3. $24$: only 3. $15$: *3 and 5*.",
       (.02, node("9")), (.15, ln("3", "9")), (.35, node("24")), (.55, ln("3", "24")), (.7, node("15")), (.8, ln("3", "15")), (.92, ln("5", "15")))
V.line("Forty-five: three, five, nine and fifteen all divide it. But three goes through nine, and five goes through fifteen.",
       r"$45$: divided by $3,5,9,15$. But $3$ goes through $9$, $5$ through $15$.",
       (.02, node("45")), (.13, hl("n3", node="3")), (.2, hl("n5", node="5")), (.28, hl("n9", node="9")), (.36, hl("n15", node="15")), (.6, pulse("l3_9")), (.65, hl("n9", node="9")), (.85, pulse("l5_15")), (.9, hl("n15", node="15")), (.45, pip("think")))
V.line("So only nine and fifteen get a line to forty-five. Six lines, done.",
       r"Only *9 and 15* get a line to $45$. Six lines.",
       (.15, ln("9", "45")), (.3, ln("15", "45")), (.8, pip("cheer")), gap=.95)

# ---- minimal, maximal, greatest, least
V.line("Now read it. Minimal means nothing is below it: three and five.",
       r"*Minimal*: nothing below. $3$ and $5$.",
       (.55, set_("n3", node="3", color=3)), (.6, set_("n5", node="5", color=3)), (.6, add("m1", "text", text="minimal:  3, 5", x=1130, y=430, size=64, color=3)),
       head=("Read it", "Top and bottom"))
V.line("Maximal means nothing is above it: forty-five. And twenty-four too, because no line goes up from there.",
       r"*Maximal*: nothing above. $45$ and $24$.",
       (.35, set_("n45", node="45", color=2)), (.6, set_("n24", node="24", color=2)), (.62, add("m2", "text", text="maximal:  24, 45", x=1130, y=540, size=64, color=2)), (.85, pip("nod")), gap=.8)
V.line("The trap: calling forty-five the greatest. Greatest means above everyone. But twenty-four doesn't divide forty-five.",
       r"*Greatest* = above *everyone*. But $24\nmid 45$.",
       (.1, add("m3", "text", text="greatest:  45", x=1130, y=650, size=64)), (.4, cross("m3")), (.4, pip("worried")), (.65, hl("n24", node="24", dur=3)), (.8, hl("n45", node="45", dur=2)),
       head=("Watch out", "Maximal is not greatest", 4))
V.line("So there is no greatest element here. And no least one either: three doesn't divide five.",
       r"No greatest. No *least* (below everyone) either: $3\nmid 5$.",
       (.05, rm("m3")), (.1, add("m4", "text", text="greatest:  none", x=1130, y=650, size=64)), (.5, add("m5", "text", text="least:  none", x=1130, y=760, size=64)), (.75, hl("n3", node="3")), (.85, hl("n5", node="5")), gap=.9)

# ---- takeaway
V.line("So remember: no loops, no shortcuts, small at the bottom.",
       r"*No loops, no shortcuts, small at the bottom.*",
       (0, clear()), (.25, add("r1", "text", text="1.  no loops", x=200, y=390, size=68)), (.45, add("r2", "text", text="2.  no shortcuts", x=200, y=520, size=68)), (.65, add("r3", "text", text="3.  small at the bottom", x=200, y=650, size=68)),
       head=("Remember", "Only what you can't guess", 3))
V.line("And before you draw a line, ask: is there something in between?",
       r"Before each line ask: is something *in between*?",
       (.3, add("r4", "text", text="4.  each line: nothing *in between*?", x=200, y=780, size=68)), (.75, pip("cheer")))

V.notes(understand="A Hasse diagram is the arrow diagram of a partial order with everything guessable removed: no loops, no shortcuts, no arrowheads. Walking up along lines means \"comes before\".",
        remember=["Draw a line from a up to b only if b covers a: a ≠ b, a comes before b, and nothing lies in between.",
                  "Minimal: nothing below it. Maximal: nothing above it. There can be several of each.",
                  "Least: below everyone. Greatest: above everyone. There is at most one, and sometimes none."],
        trap="Drawing a shortcut such as 3–45 when 3–9–45 is already there, or calling the top element greatest without checking that every element is below it.",
        check=("Draw the Hasse diagram of divisibility on {1, 2, 3, 4, 6, 12}. List the lines and name the least and greatest element.",
               "Lines: 1–2, 1–3, 2–4, 2–6, 3–6, 4–12, 6–12. No 1–4, 1–6, 1–12, 2–12 or 3–12, because something lies in between. Least: **1**. Greatest: **12**."))
V.save()
