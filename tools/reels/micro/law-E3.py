from dsl import *
V = Video("law-E3", topic="E3", title="Fines: which limit counts?", next="Next: think before you start", poster=1)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

from math import isclose
assert .04*100 == 4 and .04*1000 == 40 and .02*5e6 == 1e5 and isclose(.04*400, 16)
bar = lambda id, x, h, c, w=240, base=770: add(id, "shape", kind="rect", x=x, y=base - h/2, w=w, h=h, fill=.35, color=c)
V.line("A shop chain takes in one hundred million euros a year. It ignores its customers' rights. The law says: the fine can go up to twenty million, or four percent. Which one counts?",
       r"€20 million *or* 4%. Which one counts?",
       (0, ic("s", "store", 420, 440, 240, 2, "shop chain")), (.14, tx("t", "€100 million a year", 420, 730, 60)), (.62, bx("a", "€20 million", 1200, 370, 560, 150, 76, 0)), (.76, bx("b", "4%", 1200, 600, 560, 150, 76, 1)), (.02, pip("wave")), (.9, pip("think")),
       head=("The question", "What is more here?"))
V.line("Work it out. Four percent of a hundred million is four million. Twenty is more, so the limit is twenty million.",
       r"4% of €100 million = €4 million. The limit is *€20 million*",
       (0, clear()), (.02, add("ax", "line", pts=[[300, 770], [1450, 770]], color="dim", width=8)), (.3, bar("b1", 600, 90, 1)), (.36, tx("l1", "4% = €4 million", 600, 640, 60, 1)), (.58, bar("b2", 1150, 400, 0)), (.64, tx("l2", "€20 million", 1150, 340, 60, 0)), (.85, add("ok", "mark", kind="yes", x=1430, y=420, size=120)), (.86, pip("nod")), gap=.9)
V.line("That's the whole idea: you always take the higher one. For small firms it's the fixed number. For giants it's the percentage, so even they feel it.",
       r"Always the *higher* one",
       (0, clear()), (.02, ic("sc", "scale", 860, 400, 270, "yellow")), (.3, tx("h", "the higher one counts", 860, 640, 80, "yellow")), (.5, tx("a", "small: fixed number", 480, 790, 60, 0)), (.74, tx("b", "giant: percentage", 1240, 790, 60, 1)), (.88, pip("point")),
       head=("The idea", "The heavier side wins"))

V.line("There are two tiers. The lower one is for duties in the office: security, reporting a breach, impact assessment, records. Ten million or two percent.",
       r"Lower tier, Art. 83(4): *€10 million or 2%*",
       (0, clear()), (.04, bx("t1", "lower tier, 83(4)", 500, 320, 700, 110, 58, 0)), (.3, tx("a", "security, breach notice", 500, 460, 54)), (.52, tx("b", "impact assessment, records", 500, 545, 54)), (.78, tx("m", "€10 million or 2%", 500, 700, 70, "yellow")), (.4, pip("write")),
       head=("The rule", "Two tiers"))
V.line("The higher one is for the heart of the GDPR: the principles, the lawful basis, sensitive data, people's rights, and transfers abroad. Twenty million or four percent.",
       r"Higher tier, Art. 83(5): *€20 million or 4%*",
       (.04, bx("t2", "higher tier, 83(5)", 1290, 320, 700, 110, 58, 4)), (.3, tx("c", "principles, basis, Art. 9", 1290, 460, 54)), (.6, tx("d", "rights, transfers", 1290, 545, 54)), (.82, tx("n", "€20 million or 4%", 1290, 700, 70, "yellow")), (.88, pip("nod")), gap=1)

V.line("An exam question. A company with one billion euros turnover uses health data without any exception. What's the maximum fine?",
       r"€1 billion turnover, health data, *no exception*",
       (0, clear()), (.08, tx("q", "turnover €1 billion", 300, 330, 66, "cyan", "left")), (.5, ic("h", "heart-pulse", 1430, 380, 190, 4, "health data")), (.9, pip("think")),
       head=("The example", "Three steps to the maximum"))
V.line("Step one: the tier. Health data, Article nine, so it's the higher one.",
       r"Step 1: Art. 9 $\to$ *higher tier*",
       (.1, tx("s1", "1.  tier:  Art. 9, higher", 300, 480, 66, None, "left")), (.35, hl("h", dur=1.5)), (.8, pip("nod")))
V.line("Step two: four percent of one billion. That's forty million. Step three: compare. Forty is more than twenty. So the maximum is forty million.",
       r"4% of €1 billion = €40 million $>$ €20 million",
       (.12, tx("s2", "2.  4% of €1 billion = €40 million", 300, 610, 66, None, "left")), (.52, tx("s3", "3.  40 or 20?", 300, 740, 66, None, "left")), (.85, bx("r", "max. €40 million", 1180, 730, 620, 130, 68, 3)), (.86, pip("write")), gap=1)
V.line("The company tries a trick. Only our small subsidiary did it, and its turnover is ten million. So take four percent of that!",
       r"“Only our *small subsidiary* did it.”",
       (0, clear()), (.1, ic("g", "building-2", 420, 430, 260, 0, "group, €1 billion")), (.42, ic("d", "building", 1250, 490, 150, 2, "subsidiary, €10 million")), (.3, add("l", "arrow", **{"from": [600, 470], "to": [1120, 490]}, color="dim", width=8)), (.75, tx("w", "4% of €10 million?", 860, 770, 72)), (.8, pip("think")),
       head=("Watch out", "The whole group counts", 4))
V.line("No. The Court of Justice counts the whole economic unit, so usually the group. With its turnover worldwide, in the year before.",
       r"*Group*, worldwide, preceding year: ILVA, C-383/23",
       (.03, cross("w")), (.05, pip("worried")), (.35, add("gr", "shape", kind="rect", x=840, y=460, w=1220, h=440, dash=True, color="yellow", over=True)), (.55, hl("g", dur=1.8)), (.75, pip("nod")), gap=1)

V.line("Forty million is only the limit. The real fine depends on the facts. On purpose, sensitive data, hidden for a year: higher. Reported at once, customers warned: lower.",
       r"Art. 83(2): the facts move the fine *up or down*",
       (0, clear()), (.06, ic("dial", "gauge", 860, 390, 230, "yellow")), (.38, ic("up", "arrow-big-up", 420, 400, 170, 4)), (.42, tx("u1", "on purpose", 420, 600, 56, 4)), (.5, tx("u2", "sensitive data", 420, 685, 56, 4)), (.6, tx("u3", "hidden", 420, 770, 56, 4)), (.72, ic("dn", "arrow-big-down", 1300, 400, 170, 3)), (.76, tx("d1", "reported at once", 1300, 600, 56, 3)), (.86, tx("d2", "customers warned", 1300, 685, 56, 3)), (.4, pip("point")),
       head=("The method", "From the limit to the real fine"))
V.line("And a fine isn't the only weapon. The authority can warn, give orders, or stop the processing. In Italy, ChatGPT had to pause in twenty twenty-three.",
       r"Art. 58(2): *warn, order, stop*",
       (0, clear()), (.24, ic("w", "megaphone", 400, 460, 220, "yellow", "warning")), (.36, ic("o", "clipboard-check", 860, 460, 220, 0, "order")), (.46, ic("s", "octagon-pause", 1320, 460, 220, 4, "stop")), (.65, tx("it", "Italy, March 2023: a pause for ChatGPT", 860, 770, 58)), (.7, pip("wow")), gap=.9)
V.line("So three steps. Which tier? Which percentage of the whole group? And then: take the higher one.",
       r"Tier, percentage of the *group*, take the *higher*",
       (0, clear()), (.02, ic("sc", "scale", 420, 500, 330, "yellow")), (.2, tx("a", "1.  the tier: 2% or 4%", 780, 400, 72, None, "left")), (.42, tx("b", "2.  of the whole group", 780, 550, 72, None, "left")), (.75, tx("c", "3.  take the higher one", 780, 700, 72, 3, "left")), (.85, pip("cheer")),
       head=("Remember", "Take the higher one", 3))
V.notes(understand="The law sets a limit for fines in two forms, a fixed sum and a percentage. The higher of the two is the limit, and the facts decide how much of it is used.",
        remember=["Lower tier, Art. 83(4): €10 million or 2% (duties such as security, breach notification, DPIA, records).", "Higher tier, Art. 83(5): €20 million or 4% (principles, basis, consent, Art. 9, rights, transfers).", "Worldwide turnover of the whole group in the preceding year (ILVA, C-383/23), whichever is higher. Fine only for intent or negligence (C-807/21)."],
        trap="Taking 4% automatically, or taking only the turnover of the subsidiary. Compare with the fixed sum, and count the group.",
        check=("A group with €900 million worldwide turnover reports a data breach far too late. What is the maximum fine?", "Breach notification (Art. 33) is a duty in the **lower tier**, Art. 83(4). 2% of €900 million = **€18 million**, more than €10 million. Maximum: **€18 million**."))
V.save()
