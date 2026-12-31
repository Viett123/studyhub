from dsl import *
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=64, c="ink", al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, color=c, align=al, **k)
bx = lambda id, v, x, y, w, h=110, c=0, s=54, **k: add(id, "box", x=x, y=y, w=w, h=h, value=v, color=c, size=s, **k)
yes = lambda id, x, y, s=90: add(id, "mark", kind="yes", x=x, y=y, size=s)
no = lambda id, x, y, s=90: add(id, "mark", kind="no", x=x, y=y, size=s)
ar = lambda id, a, b, c="dim", **k: add(id, "arrow", **{"from": a, "to": b}, color=c, width=8, **k)
V = Video("law-R3", topic="R3", title="Only what you need, correct, not for ever", next="Next: security and proof", poster=1)
V.line("You want a loyalty card at a small shop. Ten stamps, one free coffee. The form asks for your name, your e-mail, and your national ID number. For a coffee?",
       r"A national ID number, *for a free coffee*?",
       (0, ic("cu", "coffee", 420, 500, 300, 2, "loyalty card")), (.02, pip("wave")), (.4, bx("f1", "name", 780, 290, 700, 130, 0, 60)), (.52, bx("f2", "e-mail", 780, 450, 700, 130, 0, 60)), (.66, bx("f3", "national ID number", 780, 610, 700, 130, 4, 60)), (.9, pip("think")),
       head=("The question", "Why do they need this?"))
V.line("Take each field and ask: does the card work without it? Name and e-mail: they need a way to reach you.",
       r"Does the card *work without it*?",
       (.15, hl("f1", dur=1)), (.6, yes("y1", 1590, 355)), (.7, yes("y2", 1590, 515)), (.75, pip("point")))
V.line("The ID number? The card works just as well without it. So this field goes.",
       r"The card works without the ID number: *delete it*",
       (.05, hl("f3", dur=1.4)), (.5, no("n3", 1590, 675)), (.8, set_("f3", fade=.25)), (.85, pip("nod")), gap=.8)

V.line("That's data minimisation, Article five, one, c. Data must be adequate, relevant, and limited to what is necessary.",
       r"*Data minimisation*, Art. 5(1)(c)",
       (0, clear()), (.15, tx("art", "Art. 5(1)(c)", 960, 330, 84, "yellow")), (.5, bx("a", "adequate", 180, 430, 450, 130, 0, 60)), (.62, bx("b", "relevant", 680, 430, 450, 130, 1, 60)), (.75, bx("c", "only necessary", 1180, 430, 520, 130, 3, 60)), (.5, pip("write")),
       head=("The rule", "Only what you need"))
V.line("The shop says: we'll keep the number just in case. Maybe we need it one day. But one day isn't a purpose. In the exam, just in case is a warning light.",
       r"“Just in case” is *not a purpose*",
       (.15, tx("j", "“just in case”", 860, 730, 100)), (.55, cross("j")), (.58, pip("worried")), (.82, ic("w", "siren", 1370, 690, 170, 4)), gap=.9)

V.line("Next story. A bank refuses a loan, because the salary in its file is too low. But the customer corrected that number a year ago. Nobody changed the file.",
       r"The bank decides with an *old, wrong* number",
       (0, clear()), (.06, ic("bk", "landmark", 380, 440, 220, 0, "bank")), (.2, bx("old", "old salary", 720, 390, 420, 130, 4, 58)), (.24, no("lo", 1420, 455, 120)), (.28, tx("lt", "loan", 1420, 590, 56)), (.55, ic("cu", "user", 380, 740, 150, "cyan")), (.62, bx("new", "new salary", 480, 680, 420, 120, 3, 58)), (.72, move("new", x=720, y=680)), (.85, hl("old", dur=1.6)), (.86, pip("worried")),
       head=("The rule", "Keep it correct"))
V.line("The principle is accuracy, Article five, one, d. Data must be correct and, where necessary, up to date. A known mistake must be corrected or erased without delay.",
       r"*Accuracy*, Art. 5(1)(d): correct mistakes *without delay*",
       (.12, tx("a", "Art. 5(1)(d)", 1420, 760, 76, "yellow")), (.7, move("new", x=720, y=390)), (.7, rm("old")), (.82, rm("lo", "lt")), (.84, tx("lk", "new decision", 1420, 480, 72, 3)), (.88, pip("nod")), gap=1)

V.line("Third, time. A company has filled a job. Keep the CVs of the others for years? No. That's storage limitation, Article five, one, e.",
       r"*Storage limitation*, Art. 5(1)(e): no longer than necessary",
       (0, clear()), (.02, ic("cal", "calendar", 430, 480, 320, "cyan")), (.3, *[ic("cv", "file-user", 1000, 450, 220, 2, "CVs, job is filled")]), (.45, tx("yr", "for years?", 1420, 480, 72)), (.66, cross("yr")), (.82, tx("ar", "Art. 5(1)(e)", 960, 780, 84, "yellow")), (.68, pip("nod")),
       head=("The method", "Give data an end date"))
V.line("So make it a routine. Set a period for each purpose. Write it down. Check it regularly. And at the end, erase the data or make them anonymous.",
       r"Set it, write it down, check it, *erase or anonymise*",
       (0, clear("cal")), (.26, tx("s1", "1.  set a period", 760, 370, 72, "ink", "left")), (.44, tx("s2", "2.  write it down", 760, 490, 72, "ink", "left")), (.56, tx("s3", "3.  check it", 760, 610, 72, "ink", "left")), (.72, tx("s4", "4.  erase or anonymise", 760, 730, 72, 3, "left")), (.8, rm("cal")), (.81, ic("cx", "calendar-x", 430, 480, 320, 3)), (.4, pip("write")))
V.line("There's one exception. For archives, research and statistics you may keep data longer, but only with safeguards, Article eighty-nine, one.",
       r"Longer only for *archives, research, statistics*, Art. 89(1)",
       (0, clear()), (.22, ic("a", "archive", 420, 480, 220, 0, "archives")), (.32, ic("b", "microscope", 960, 480, 220, 1, "research")), (.42, ic("c", "chart-pie", 1500, 480, 220, 2, "statistics")), (.72, tx("s", "with safeguards, Art. 89(1)", 860, 790, 76, "yellow")), gap=1)

V.line("Now an exam case. A gym collects the full medical history of every member, so they can use the treadmill. Former members stay in the file. What's wrong?",
       r"Full medical history, *for a treadmill*",
       (0, clear()), (.12, ic("g", "dumbbell", 380, 440, 230, 2, "gym")), (.28, ic("m", "clipboard-list", 960, 440, 230, 4, "full medical history")), (.7, ic("f", "user-x", 1500, 440, 230, "dim", "former members")), (.92, pip("think")),
       head=("The example", "The gym's medical files"))
V.line("Is the full history necessary? No, one short question about health risks is enough. That's minimisation. And how long? Only while the membership lasts. After that, storage limitation is broken.",
       r"Too much: *Art. 5(1)(c)*. Too long: *Art. 5(1)(e)*",
       (.25, tx("a", "too much", 960, 720, 76, 4)), (.45, tx("a2", "Art. 5(1)(c)", 960, 820, 66, "yellow")), (.62, tx("b", "too long", 1430, 720, 76, 4)), (.85, tx("b2", "Art. 5(1)(e)", 1430, 820, 66, "yellow")), (.5, pip("write", look=[1000, 720])))
V.line("And one extra point: health data also need an exception under Article nine.",
       r"Health data also need an *Art. 9* exception",
       (.4, tx("c", "health data", 380, 720, 76, 4)), (.7, tx("c2", "Art. 9", 380, 820, 66, "yellow")), (.8, pip("nod")), gap=1)

V.line("So ask three questions. Do I need it? Is it correct? When does it go? And if the only answer is just in case, take it out.",
       r"*Need it? Correct? When does it go?*",
       (0, clear()), (.12, ic("i1", "scissors", 330, 370, 140, 0)), (.14, tx("q1", "Do I need it?", 480, 395, 78, "ink", "left")), (.22, ic("i2", "pencil", 330, 560, 140, 1)), (.24, tx("q2", "Is it correct?", 480, 585, 78, "ink", "left")), (.32, ic("i3", "calendar-x", 330, 750, 140, 3)), (.34, tx("q3", "When does it go?", 480, 775, 78, "ink", "left")), (.16, tx("p1", "5(1)(c)", 1420, 395, 70, "yellow")), (.26, tx("p2", "5(1)(d)", 1420, 585, 70, "yellow")), (.36, tx("p3", "5(1)(e)", 1420, 760, 70, "yellow")), (.85, pip("cheer")),
       head=("Remember", "Three questions", 3))
V.notes(understand="Every piece of personal data needs a reason to be there, must be right, and must have an end date.",
        remember=["Data minimisation, Art. 5(1)(c): adequate, relevant, limited to what is necessary.", "Accuracy, Art. 5(1)(d): correct and, where necessary, up to date; mistakes are erased or rectified without delay.", "Storage limitation, Art. 5(1)(e): identifiable no longer than necessary; longer only for archiving, research or statistics with safeguards."],
        trap="“We keep it, just in case.” A possible future use is not a purpose.",
        check=("A language school asks new students for their parents' income. Three years after a course it still has the test results of all students, “maybe they come back”. Which principles are infringed?", "Income isn't necessary for a language course: **data minimisation**, Art. 5(1)(c). “Maybe they come back” is no purpose, and no end date was set: **storage limitation**, Art. 5(1)(e)."))
V.save()
