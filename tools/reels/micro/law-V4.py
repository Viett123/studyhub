from dsl import *
V = Video("law-V4", topic="V4", title="Two gates and a fine", next="Next: how to answer a case", poster=1)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

assert .05*40 == 2 and .05*200 == 10 and .05*20 == 1
V.line("Two shops put their customer data into the same cloud in Singapore. One is in Berlin, the other in Hanoi. Same cloud, same kind of data. Do both have to do the same?",
       r"Same cloud. *Same duty* in Berlin and in Hanoi?",
       (0, ic("e", "store", 350, 440, 220, 0, "Berlin")), (.03, ic("v", "store", 1430, 440, 220, 2, "Hanoi")), (.15, ic("c", "cloud", 890, 400, 280, "cyan", "Singapore")), (.24, ic("d1", "file-text", 540, 700, 120, 0)), (.24, ic("d2", "file-text", 1240, 700, 120, 2)), (.4, move("d1", x=800, y=700)), (.48, move("d2", x=980, y=700)), (.02, pip("wave")), (.9, pip("think")),
       head=("The question", "One cloud, two laws"))
V.line("Think of two gates. The European gate is closed. It opens only with a tool: adequacy, a safeguard, or an exception.",
       r"*EU*: closed, unless a tool opens it",
       (0, clear()), (.12, bx("e", "EU", 470, 300, 640, 100, 60, 0)), (.3, ic("g", "door-closed-locked", 470, 510, 250, 0)), (.62, tx("e1", "adequacy, safeguard,", 470, 740, 54, 0)), (.85, tx("e2", "derogation", 470, 815, 54, 0)), (.4, pip("point")),
       head=("The idea", "Closed gate, open gate"))
V.line("The Vietnamese gate is open. You may send the data. But you must file a transfer dossier, within sixty days after the first transfer.",
       r"*Vietnam*: open, but *file a dossier* in 60 days",
       (.04, bx("v", "Vietnam", 1270, 300, 640, 100, 60, 2)), (.15, ic("h", "door-open", 1270, 510, 250, 2)), (.55, tx("v1", "dossier: 60 days", 1270, 740, 60, 2)), (.85, pip("nod")), gap=1)

V.line("When is it a transfer in Vietnam? You store data abroad. You send them abroad. Or you use a platform abroad for data collected in Vietnam.",
       r"Art. 20(1): *store*, *send*, or *use a platform* abroad",
       (0, clear()), (.28, ic("a", "hard-drive", 400, 480, 230, 2, "store abroad")), (.48, ic("b", "send", 880, 480, 230, 2, "send abroad")), (.72, ic("c", "app-window", 1360, 480, 230, 2, "use a platform abroad")), (.8, pip("write")),
       head=("The rule", "What Vietnam wants"))
V.line("The Hanoi shop says: we signed the European standard clauses. Surely that's enough? No. Clauses open the European gate. The Vietnamese authority still waits for its dossier.",
       r"SCCs *don't replace* the Vietnamese dossier",
       (0, clear()), (.02, bx("e", "EU", 470, 300, 640, 100, 60, 0)), (.05, bx("v", "Vietnam", 1270, 300, 640, 100, 60, 2)), (.2, ic("s", "file-signature", 470, 520, 210, 0, "standard clauses")), (.3, ic("s2", "file-signature", 1270, 520, 210, 0)), (.42, cross("s2")), (.44, pip("worried")), (.82, ic("f", "folder-clock", 1270, 760, 140, 2)), (.62, hl("e", dur=1.5)), (.86, hl("v", dur=1.5)),
       head=("Watch out", "One paper for each gate", 4))
V.line("And the other way round: a Vietnamese dossier never opens the European gate. Berlin still needs its tool.",
       r"And a dossier *never opens* the EU gate",
       (.3, ic("f2", "folder", 470, 760, 130, 2)), (.5, cross("f2")), (.75, hl("s", dur=1.5)), (.8, pip("nod")), gap=1)

rows = [["Violation", "Ceiling in Vietnam"], ["selling data", "10 × the money from it"], ["transfer rules", "5% of last year's revenue"], ["everything else", "3 billion VND"]]
V.line("What does a mistake cost in Vietnam? For selling data, ten times the money earned with it. For transfers, five percent of last year's revenue.",
       r"Selling: *10 ×*. Transfers: *5%* (PDPL Art. 8)",
       (0, clear()), (.02, add("t", "table", rows=rows, x=230, y=270, size=58, rowh=120, colw=[500, 820], n=1)), (.3, set_("t", n=2)), (.66, set_("t", n=3)), (.85, pip("write")),
       head=("The method", "The ceiling of a fine"))
V.line("For everything else, up to three billion dong. All these are ceilings, not the real fine.",
       r"Everything else: *3 billion VND*",
       (.08, set_("t", n=4)), (.5, set_("t", cell=[0, 1], val="Highest possible fine")), (.7, pip("nod")))
V.line("And there's a floor. If the calculation gives less than three billion, the ceiling is still three billion.",
       r"Less than 3 billion? Then *3 billion* is the ceiling",
       (.15, tx("fl", "never below 3 billion VND", 890, 835, 72, "yellow")), (.7, hl("t", row=3, dur=1.6)), (.75, pip("point")), gap=.9)

base = 760
V.line("Work it out. The Hanoi shop never filed its dossier. Last year it had a revenue of forty billion dong. Five percent of that is two billion.",
       r"5% of 40 billion = *2 billion VND*",
       (0, clear()), (.02, ic("s", "store", 300, 400, 180, 2, "Hanoi shop")), (.45, tx("r", "40 billion", 300, 660, 66, 2)), (.02, add("ax", "line", pts=[[620, base], [1560, base]], color="dim", width=8)), (.68, add("b1", "shape", kind="rect", x=820, y=base - 100, w=240, h=200, fill=.35, color=2)), (.75, tx("l1", "5% = 2 bn", 820, 520, 60, 2)), (.8, pip("write")),
       head=("The example", "The missing dossier"))
V.line("Two billion? No, that's below the floor. So the ceiling is three billion dong.",
       r"2 billion $<$ 3 billion: ceiling *3 billion VND*",
       (.12, cross("l1")), (.14, pip("worried")), (.45, add("b2", "shape", kind="rect", x=1260, y=base - 150, w=240, h=300, fill=.35, color="yellow")), (.7, tx("l2", "floor: 3 bn", 1260, 420, 60, "yellow")), (.85, add("ok", "mark", kind="yes", x=1500, y=400, size=110)), gap=1)
V.line("For a shop with two hundred billion, five percent is ten billion. That's above the floor, so ten counts. And for a private person, everything is cut in half.",
       r"200 billion: 5% = *10 billion*. Individuals: *half*",
       (0, clear()), (.1, ic("s", "building-2", 380, 420, 220, 2, "200 billion")), (.36, tx("c", "5% = 10 bn", 960, 390, 80, 2)), (.55, tx("d", "10 bn > 3 bn", 960, 510, 80, "yellow")), (.72, ic("p", "user", 380, 740, 140, "cyan")), (.88, tx("h", "a person: half", 960, 760, 70, "cyan")), (.9, pip("nod")), gap=.9)

V.line("So ask first: which gate? The European one needs a tool. The Vietnamese one needs a dossier in sixty days. And for the fine: calculate, then look at the floor.",
       r"*EU: a tool. Vietnam: a dossier.* Then check the floor",
       (0, clear()), (.12, bx("e", "EU", 470, 300, 640, 100, 60, 0)), (.14, bx("v", "Vietnam", 1270, 300, 640, 100, 60, 2)), (.28, tx("e1", "a tool", 470, 440, 84, 0)), (.5, tx("v1", "a dossier: 60 days", 1270, 440, 68, 2)), (.76, tx("f", "fine: 5%, but look at the floor", 870, 650, 72, "yellow")), (.9, pip("cheer")),
       head=("Remember", "Which gate is it?", 3))
V.notes(understand="The EU forbids transfers until a tool protects the data. Vietnam allows them, but wants to see a dossier. Whoever falls under both laws needs both.",
        remember=["Vietnam, Art. 20 PDPL: storing abroad, sending abroad or using a platform abroad. Dossier within 60 days of the first transfer.", "EU: adequacy, safeguard or derogation. A Vietnamese dossier never replaces it, and SCCs never replace the dossier.", "Ceilings, Art. 8 PDPL: 10 × revenue from selling data, 5% of last year's revenue for transfers, otherwise 3 billion VND. Never below 3 billion. Individuals: half."],
        trap="Forgetting the floor, or taking 5% of the money from the violation. It's 5% of last year's total revenue.",
        check=("A company in Da Nang sold customer lists and earned 150 million VND with them. What is the highest possible fine? And what if one private person had done it?", "Selling data: 10 × 150 million = **1.5 billion VND**. That is below the floor, so the ceiling is **3 billion VND**. For an individual: half, so **1.5 billion VND**."))
V.save()
