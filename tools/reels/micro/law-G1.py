from dsl import *
V = Video("law-G1", topic="G1", title="What is personal data?", next="Next: codes, keys and anonymous data", poster=1)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=64, c="ink", al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, color=c, align=al, **k)
bx = lambda id, v, x, y, w, h=110, c=0, s=54, **k: add(id, "box", x=x, y=y, w=w, h=h, value=v, color=c, size=s, **k)

V.line("This list comes from a doctor in a small village. Age, gender, postcode, illness. No names anywhere. Is it still personal data?",
       r"No names in the list. Still *personal data*?",
       (0, add("t", "table", rows=[["age", "gender", "postcode", "illness"], ["34", "man", "2207", "flu"], ["71", "woman", "2207", "rare disease"], ["52", "man", "2207", "flu"]], x=260, y=300, size=56, rowh=110, colw=[230, 280, 330, 460], n=1)), (.02, pip("wave")), (.3, set_("t", n=2)), (.42, set_("t", n=3)), (.52, set_("t", n=4)), (.88, pip("think")),
       head=("The question", "A list without names"))
X = [260 + 210*i for i in range(6)]
V.line("No name, so no problem? Let's try. We look for a woman, seventy-one, with this rare disease. In this village there's only one. Now everybody knows who's ill.",
       r"Only one person fits. We *found her*",
       (0, clear()), *[(.02 + .012*i, ic(f"u{i}", "user", X[i % 6], 400 + 240*(i // 6), 150, "dim")) for i in range(12)], (.03, add("no", "text", text="“No name, no problem”", x=790, y=840, size=60, align="center")),
       (.2, ic("lens", "search", 330, 420, 250, "yellow", over=True)), (.32, move("lens", x=970, y=430)), (.46, move("lens", x=560, y=670)), (.6, move("lens", x=1110, y=652)), (.7, set_("u10", color=4)), (.8, cross("no")), (.84, pip("worried")), gap=.9)

V.line("So don't ask: is there a name? Ask: can this lead to one living person? That's your magnifying glass.",
       r"Does it lead to *one living person*?",
       (0, clear()), (.02, ic("lens", "search", 400, 520, 330, "yellow")), (.12, tx("q1", "Is there a name?", 760, 450, 76, "dim", "left")), (.24, cross("q1")), (.34, tx("q2", "Does it lead to one living person?", 640, 620, 70, "ink", "left")), (.55, hl("q2", dur=1.8)), (.8, pip("nod")),
       head=("The idea", "Not a name, but a way to find you"))

V.line("The law says it in Article four, one. Personal data is any information, relating to, an identified or identifiable natural person. You need all three.",
       r"Art. 4(1): *any information* + *relating to* + *identifiable person*",
       (0, clear()), (.12, tx("art", "Art. 4(1)", 960, 330, 84, "yellow")), (.34, bx("a", "any information", 150, 430, 500, 140, 0)), (.45, bx("b", "relating to", 710, 430, 420, 140, 1)), (.57, bx("c", "identifiable person", 1190, 430, 560, 140, 3)), (.4, pip("write")), (.85, hl("a")), (.88, hl("b")), (.91, hl("c")),
       head=("The rule", "Three parts, all needed"))
V.line("Any information really means any. Text, a photo, a voice message, even a paper file. The format doesn't matter.",
       r"Text, photo, voice, paper file: *any format*",
       (.22, ic("i1", "file-text", 300, 700, 130, 0)), (.32, ic("i2", "camera", 620, 700, 130, 0)), (.42, ic("i3", "mic", 940, 700, 130, 0)), (.58, ic("i4", "folder", 1260, 700, 130, 0)), (.6, pip("point")))
V.line("Now relating to. A machine log is about a machine. But when the boss uses it to rate the worker, it relates to the worker too.",
       r"Used to rate a worker: it *relates to* the worker",
       (0, clear()), (.12, ic("m", "cog", 360, 480, 230, "dim", "machine")), (.2, bx("log", "machine log", 520, 720, 340, 100, "yellow", 48)), (.44, ic("bo", "clipboard-check", 960, 480, 200, 2, "rating")), (.48, move("log", x=790, y=720)), (.68, ic("w", "hard-hat", 1500, 480, 220, 4, "worker")), (.76, move("log", x=1270, y=670)), (.86, pip("nod")))
V.line("A natural person is a living human. A company isn't one. Someone who has died isn't one either.",
       r"A *living* human: no company, nobody deceased",
       (0, clear()), (.12, ic("p", "user", 420, 490, 230, 3, "living person")), (.3, add("y", "mark", kind="yes", x=420, y=760, size=100)), (.48, ic("co", "building-2", 960, 490, 230, "dim", "company")), (.54, add("n1", "mark", kind="no", x=960, y=760, size=100)), (.72, ic("de", "flower", 1480, 490, 230, "dim", "deceased person")), (.78, add("n2", "mark", kind="no", x=1480, y=760, size=100)), gap=.9)

V.line("In a case, sort it into one of three groups. Identified: you see at once who it is. Identifiable: you need one more piece. Not identifiable: nobody can find out, by any reasonable means.",
       r"Identified, *identifiable*, or not identifiable",
       (0, clear()), (.05, add("t", "table", rows=[["Group", "Who is it?", "GDPR?"], ["identified", "you see it at once", "yes"], ["identifiable", "with one more piece", "yes"], ["not identifiable", "nobody can find out", "no"]], x=200, y=310, size=56, rowh=120, colw=[470, 600, 280], n=1)), (.28, set_("t", n=2)), (.48, set_("t", n=3)), (.68, set_("t", n=4)), (.9, hl("t", row=2, dur=1.8)), (.3, pip("write")),
       head=("The method", "Sort it into three groups"))

V.line("Now a typical exam case. The marketing team has a table with customer numbers and orders. The names are on a list in the sales team. Is that personal data?",
       r"Marketing has *numbers*. Sales has the *names*",
       (0, clear()), (.12, add("ta", "table", rows=[["number", "order"], ["4711", "tent"], ["4712", "boots"]], x=180, y=390, size=54, rowh=100, colw=[270, 270])), (.14, tx("ma", "marketing", 450, 350, 52, 0)), (.55, add("na", "table", rows=[["number", "name"], ["4711", "Mai"], ["4712", "Jonas"]], x=1160, y=390, size=54, rowh=100, colw=[270, 270])), (.57, tx("sa", "sales", 1430, 350, 52, 2)), (.9, pip("think")),
       head=("The example", "Numbers, but whose?"))
V.line("It's only numbers, you might say. But the company has both lists. Put them side by side, and four seven one one is Mai, who bought a tent.",
       r"Both lists together: 4711 is *Mai*",
       (.3, move("na", x=740, y=390)), (.3, move("sa", x=1010, y=350)), (.62, hl("ta", row=1, dur=2.4)), (.66, hl("na", row=1, dur=2.4)), (.8, pip("wow")))
V.line("One more piece, and we have the person. So: identifiable, Article four, one, and the GDPR applies.",
       r"*Identifiable*, Art. 4(1): the GDPR applies",
       (.4, tx("v", "identifiable, Art. 4(1)", 800, 810, 84, "yellow")), (.75, pip("nod")), gap=1)
V.line("Second case. Sixty-two percent of five thousand customers were satisfied. The raw answers are destroyed. Now there's nobody to find. So it's not identifiable, and the GDPR doesn't apply.",
       r"Only a total, raw answers destroyed: *not identifiable*",
       (0, clear()), (.08, tx("p", "62%", 620, 540, 230, 3)), (.18, tx("p2", "of 5,000 were satisfied", 620, 650, 60)), (.3, ic("tr", "file-x", 1400, 380, 170, "dim", "raw answers")), (.46, ic("lens", "search", 1400, 690, 200, "yellow")), (.52, move("lens", x=1100, y=690)), (.62, move("lens", x=1250, y=690)), (.72, tx("v", "not identifiable", 620, 800, 76, "yellow")), (.8, pip("nod")), gap=1)

V.line("Watch out for things that only look anonymous. An IP address, a GPS position, the ID of your phone. No name anywhere, but each one can lead to you.",
       r"IP address, GPS, device ID: *personal data*",
       (0, clear()), (.26, ic("a", "wifi", 420, 420, 200, 0, "IP address")), (.4, ic("b", "map-pin", 960, 420, 200, 2, "GPS position")), (.52, ic("c", "smartphone", 1500, 420, 200, 1, "device ID")), (.7, tx("w", "no name = anonymous", 860, 760, 76)), (.86, cross("w")), (.72, pip("worried")),
       head=("Watch out", "It only looks anonymous", 4))
V.line("So in the exam, forget the name. Ask if someone, by reasonable means, can find one living person. If yes, it's personal data.",
       r"Can anyone find *one living person*? Then it's personal data",
       (0, clear()), *[(.02, ic(f"u{i}", "user", 380 + 290*i, 430, 190, "dim")) for i in range(5)], (.15, ic("lens", "search", 430, 460, 310, "yellow", over=True)), (.35, move("lens", x=1264, y=445)), (.55, set_("u3", color=3)), (.75, tx("r", "Art. 4(1): personal data", 960, 780, 88, "yellow")), (.85, pip("cheer")),
       head=("Remember", "Look for the person", 3))
V.notes(understand="Information is personal data as soon as it can lead to one living person, directly or with one more piece of information. A name isn't needed.",
        remember=["Art. 4(1): any information + relating to + an identified or identifiable natural person.", "“Relating to” works through content, purpose or result.", "Outside: companies, deceased persons, and totals from which nobody can be found again."],
        trap="“There is no name, so it isn't personal data.” A customer number, an IP address or a rare combination can also lead to one person.",
        check=("A taxi company reads the speed logs of its cars every week and decides which drivers get a bonus. Is a log personal data?", "**Yes.** The log is about a car, but it is used to evaluate the driver and it affects the driver's pay. So it relates to the driver by **purpose and result**, and the company knows who drove the car: Art. 4(1)."))
V.save()
