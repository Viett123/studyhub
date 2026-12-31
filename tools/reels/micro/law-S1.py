from dsl import *
V = Video("law-S1", topic="S1", title="The right to be informed", next="Next: see it, correct it, delete it", poster=1)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

V.line("There's a letter in your mailbox. It's from a firm you've never heard of. But it knows your name and your address. Where did it get them?",
       r"A stranger knows your address. *How?*",
       (0, ic("mb", "mailbox", 1250, 500, 330, 0)), (.02, ic("l", "mail", 380, 420, 180, "yellow")), (.12, move("l", x=930, y=420)), (.3, tx("f", "never heard of them", 480, 760, 60, 2)), (.52, bx("n", "your name", 420, 400, 380, 100, 52, "cyan")), (.64, bx("a", "your address", 420, 540, 380, 100, 52, "cyan")), (.02, pip("wave")), (.88, pip("think")),
       head=("The question", "Where did they get your address?"))

R = [("be told", "info", "yellow"), ("see it", "eye", 0), ("correct it", "pencil", 1), ("delete it", "trash-2", 4), ("freeze it", "snowflake", 0), ("move it", "folder-output", 3), ("say stop", "hand", 2), ("ask for a human", "user-round-check", "cyan")]
cell = lambda i: ic(f"r{i}", R[i][1], 330 + 380*(i % 4), 370 + 300*(i//4), 170, R[i][2], R[i][0])
V.line("The GDPR gives you eight rights. You can see your data, correct them, delete them, freeze them, move them, say stop, or ask for a human.",
       r"*Eight rights*, Arts. 12 to 22",
       (0, clear()), *[(f, cell(i)) for i, f in zip(range(1, 8), [.3, .42, .5, .58, .66, .76, .86])], (.4, pip("point")),
       head=("The idea", "First of all: you must know"))
V.line("But none of that works if you don't know that somebody has your data. So the first right is: to be told.",
       r"The first right: to be *informed*",
       (.55, cell(0)), (.75, hl("r0", dur=2)), (.8, pip("nod")), gap=.9)

V.line("When must they tell you? There are two ways. Your data come from you, for example from a form. Then they tell you at once, when they collect them. Article thirteen.",
       r"From *you*: told *at once*, Art. 13",
       (0, clear()), (.18, ic("y", "user", 400, 380, 190, "cyan", "from you")), (.4, ic("fo", "clipboard-list", 780, 380, 170, 0)), (.55, add("a1", "arrow", **{"from": [910, 380], "to": [1080, 380]}, color="dim", width=8)), (.62, tx("t1", "at once", 1330, 385, 84, 3)), (.9, tx("b1", "Art. 13", 1330, 470, 54, "yellow")),
       head=("The rule", "From you, or from elsewhere?"))
V.line("Or the data come from somebody else. Then Article fourteen gives them more time: one month at the latest.",
       r"From *elsewhere*: *one month* at the latest, Art. 14",
       (.05, ic("o", "building-2", 400, 680, 190, 2, "from elsewhere")), (.35, ic("cl", "calendar-days", 780, 680, 170, 2)), (.5, add("a2", "arrow", **{"from": [910, 680], "to": [1080, 680]}, color="dim", width=8)), (.75, tx("t2", "one month", 1330, 685, 84, 2)), (.45, tx("b2", "Art. 14", 1330, 770, 54, "yellow")), (.8, pip("nod")), gap=.9)
V.line("At the latest! It's earlier if they contact you first, or if they pass your data on. The first of these moments counts.",
       r"The month, the *first contact*, or *passing it on*: the first one counts",
       (0, clear()), (.05, bx("m", "one month", 420, 330, 520, 130, 64, 2)), (.3, bx("c", "first contact", 420, 520, 520, 130, 64, 0)), (.52, bx("p", "passed on", 420, 710, 520, 130, 64, 1)), (.75, ic("cl", "timer", 1240, 480, 280, "yellow")), (.8, tx("w", "the first one counts", 1240, 760, 68, "yellow")), (.6, pip("point")))

V.line("Now TalentBridge, a recruitment agency. On the first of March it gets CVs from another agency. On the twentieth it writes to the candidates and explains everything.",
       r"CVs on 1 March, information on *20 March*",
       (0, clear()), (.1, ic("t", "briefcase-business", 330, 330, 150, "cyan", "TalentBridge")), (.02, add("ln", "line", pts=[[260, 640], [1560, 640]], color="dim", width=9)), (.45, ic("cv", "files", 400, 550, 130, "yellow")), (.3, tx("d1", "1 March", 400, 730, 54)), (.76, ic("ma", "mail", 1080, 550, 130, 0)), (.66, tx("d2", "20 March", 1080, 730, 54)), (.3, tx("d3", "1 April", 1500, 730, 54, "dim")), (.9, pip("think")),
       head=("The example", "The month that was too long"))
V.line("Is that fine? Yes. It's their first contact, and it's inside the month.",
       r"First contact and inside the month: *fine*",
       (.2, add("ok", "mark", kind="yes", x=1080, y=390, size=120)), (.35, pip("nod")), (.7, hl("d3", dur=1.5)), gap=.9)
V.line("Then it buys addresses and sells them to a partner on the same day. It informs the people three weeks later. That's less than a month, it says.",
       r"Sold *the same day*, informed three weeks later",
       (0, rm("cv", "ma", "ok", "d1", "d2", "d3")), (.06, ic("ad", "contact", 400, 550, 130, "yellow")), (.08, tx("d1", "day 1", 400, 730, 54)), (.25, ic("pa", "building", 760, 330, 150, 2, "partner")), (.3, move("ad", x=590, y=360)), (.55, ic("ma", "mail", 1150, 550, 130, 0)), (.6, tx("d2", "day 21", 1150, 730, 54)), (.8, pip("think")))
V.line("Wrong! The data were passed on, so the people had to know by then. Three weeks later is three weeks too late. Article fourteen, three, c.",
       r"Too late: *Art. 14(3)(c)*, at the first disclosure",
       (.05, set_("ma", color=4)), (.08, cross("ma")), (.1, pip("worried")), (.35, tx("k", "deadline", 400, 560, 60, "yellow")), (.75, tx("r", "Art. 14(3)(c)", 1240, 380, 80, "yellow")), gap=1)

V.line("What must they say? Who they are, what the data are for, on which basis, who gets them, how long they stay, and your rights. If the data come from elsewhere, also the source.",
       r"Who, why, *which basis*, who gets it, how long, rights, *source*",
       (0, clear()), *[(f, add(f"b{i}", "box", x=170 + 500*(i % 3), y=270 + 170*(i//3), w=460, h=130, value=v, size=54, color=c)) for i, (f, v, c) in enumerate([(.13, "who we are", 0), (.24, "what for", 0), (.36, "which basis", 0), (.46, "who gets it", 1), (.54, "how long", 1), (.66, "your rights", 1)])], (.88, bx("s", "+ the source", 900, 680, 460, 130, 58, "yellow")), (.4, pip("write")),
       head=("The method", "What they say, and how"))
V.line("And how? Short, clear, in plain words. That's Article twelve. A short summary with a link to more is good. Clause twenty-seven in the terms isn't.",
       r"Art. 12: *plain words*, in layers, never hidden",
       (0, clear()), (.4, ic("g", "layers-2", 500, 460, 250, 3)), (.46, tx("g2", "summary + “learn more”", 500, 750, 60)), (.72, ic("b", "scroll-text", 1290, 460, 250, 4)), (.76, tx("b2", "clause 27", 1290, 750, 60)), (.94, cross("b2")), (.05, tx("a", "Art. 12(1)", 900, 300, 72, "yellow")), (.94, pip("worried")), gap=.9)
V.line("So the letter in your mailbox must tell you where your address came from. It's the first contact. From you: at once. From elsewhere: a month at most, or earlier.",
       r"From you: *at once*. From elsewhere: *a month at most*",
       (0, clear()), (.03, ic("mb", "mail-open", 400, 480, 280, "yellow")), (.28, tx("s", "“from: ...”", 400, 750, 66, "yellow")), (.52, tx("a", "from you", 830, 400, 72, "cyan", "left")), (.58, tx("a2", "at once", 1270, 400, 72, 3, "left")), (.7, tx("b", "elsewhere", 830, 540, 72, 2, "left")), (.78, tx("b2", "max. 1 month", 1270, 540, 72, 2, "left")), (.92, tx("c", "or earlier!", 1270, 670, 72, "yellow", "left")), (.93, pip("cheer")),
       head=("Remember", "One month is only the maximum", 3))
V.notes(understand="People can use their rights only if they know who has their data. So they are told: at once when the data come from them, a little later when the data come from somebody else.",
        remember=["Art. 13: data from the person, information at the time of collection.", "Art. 14: data from elsewhere, within one month at the latest, or at the first communication, or at the first disclosure, whichever comes first. Also name the source.", "Art. 12: plain language, free of charge. Requests are answered within one month, plus two more for complex ones, with reasons."],
        trap="“We always have one month.” Not when the data come from the person, and not when you contact the person or pass the data on earlier.",
        check=("A gym buys phone numbers on 2 May. On 6 May it calls the people with an offer. On 28 May it sends them the privacy information. Is that in time?", "**No.** It is within one month, but the first contact was on 6 May. The information was due then at the latest, **Art. 14(3)(b)**."))
V.save()
