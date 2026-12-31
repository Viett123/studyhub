from dsl import *
V = Video("law-K1", topic="K1", title="The locked cabinet: special data", next="Next: what data reveal", poster=2)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

V.line("Two company canteens count their halal meals. One writes: forty-two today. The other writes every order next to the worker's name. One of them breaks the law. Which one?",
       r"Two canteens count halal meals. *Which one breaks the law?*",
       (0, ic("a", "utensils", 480, 340, 170, 0, "canteen A")), (.03, ic("b", "utensils", 1290, 340, 170, 2, "canteen B")), (.24, bx("a1", "halal: 42", 480, 610, 460, 120, 64, 0)), (.44, add("b1", "table", rows=[["name", "meal"], ["worker 1", "halal"], ["worker 2", "halal"]], x=1010, y=530, size=48, rowh=78, colw=[300, 260], n=1)), (.52, set_("b1", n=2)), (.6, set_("b1", n=3)), (.02, pip("wave")), (.9, pip("think")),
       head=("The question", "What does a meal tell?"))
V.line("The second one. A name next to a halal meal says something about a person's religion. And that can be used against people.",
       r"Name + halal meal = *religion*",
       (.05, hl("b1", row=1, dur=1.4)), (.45, tx("r", "religion", 900, 830, 80, 4)), (.55, set_("a", fade=.3)), (.55, set_("a1", fade=.3)), (.8, pip("worried")), gap=.8)

D = [("origin", "globe", 0), ("politics", "vote", 1), ("belief", "church", 2), ("trade union", "handshake", 3), ("genes", "dna", 4), ("body scan", "fingerprint", "yellow"), ("health", "heart-pulse", "cyan"), ("sex life", "venus-and-mars", 1)]
dr = lambda i: ic(f"d{i}", D[i][1], 330 + 380*(i % 4), 370 + 300*(i//4), 170, D[i][2], D[i][0])
V.line("So the law keeps such data in a locked cabinet with eight drawers. Origin. Political opinions. Religion and beliefs. And trade union membership.",
       r"Eight *special categories*, Art. 9(1)",
       (0, clear()), (.12, ic("cab", "lock", 855, 520, 300, "yellow")), (.36, rm("cab")), (.42, dr(0)), (.54, dr(1)), (.68, dr(2)), (.85, dr(3)), (.4, pip("point")),
       head=("The idea", "A cabinet with eight drawers"))
V.line("Genetic data. Biometric data that identify you, like an iris scan. Health. And sex life or sexual orientation. That's all eight.",
       r"Genes, *biometrics*, health, sex life or orientation",
       (.03, dr(4)), (.18, dr(5)), (.52, dr(6)), (.64, dr(7)), (.9, pip("nod")), gap=.9)

V.line("The cabinet has two locks. Lock one: a basis from Article six, as always. Lock two: an exception from Article nine, two. Without both, using these data is forbidden.",
       r"*Art. 6* and *Art. 9(2)*: you need both",
       (0, clear()), (.1, ic("c", "archive", 400, 500, 320, "cyan")), (.22, ic("l1", "lock", 830, 370, 150, 0)), (.26, tx("t1", "Art. 6: a basis", 950, 395, 68, 0, "left")), (.5, ic("l2", "lock", 830, 640, 150, 2)), (.54, tx("t2", "Art. 9(2): an exception", 950, 665, 68, 2, "left")), (.85, hl("c", dur=1.5)), (.86, pip("nod")),
       head=("The rule", "Two locks, not one"))
E10 = ["explicit consent", "work and social law", "life in danger, can't answer", "made public by the person", "health care", "a law, public interest"]
ex = lambda i: add(f"e{i}", "box", x=130 + 780*(i % 2), y=260 + 190*(i//2), w=740, h=150, value=E10[i], size=54, color=[0, 1, 4, 2, 3, "yellow"][i])
V.line("There are ten exceptions. These help most often. Explicit consent. A law about work and social security. A life in danger, and the person can't answer.",
       r"Ten *exceptions* in Art. 9(2)",
       (0, clear()), (.02, tx("ten", "10 exceptions, Art. 9(2)", 910, 860, 54, "dim")), (.4, ex(0)), (.52, ex(1)), (.74, ex(2)), (.1, pip("write")))
V.line("Data the person made public. Health care. Or a law, for an important public interest.",
       r"Made public, health care, *a law*",
       (.04, ex(3)), (.4, ex(4)), (.58, ex(5)), (.8, pip("nod")), gap=1)

V.line("An exam case. A manager notes: this worker joined the strike on the twelfth of March. Later he uses that note to decide about promotions.",
       r"“Joined strike on 12 March”, used for *promotions*",
       (0, clear()), (.1, ic("m", "user-round-pen", 380, 420, 210, "cyan", "manager")), (.24, bx("n", "strike, 12 March", 830, 420, 480, 130, 58, "yellow")), (.62, move("n", x=800)), (.8, ic("p", "trending-up", 1430, 420, 200, 3, "promotion")), (.88, pip("think")),
       head=("The example", "The strike note"))
V.line("Pip says: a company needs to know its people. That's a legitimate interest, Article six. Finished! Not so fast. That opens only lock one.",
       r"Art. 6 alone opens only *lock one*",
       (.12, ic("l1", "lock-open", 480, 700, 150, 0)), (.3, tx("t1", "Art. 6?", 600, 725, 68, 0, "left")), (.62, ic("l2", "lock", 1080, 700, 150, 4)), (.66, tx("t2", "Art. 9(2)?", 1200, 725, 68, 4, "left")), (.1, pip("point")), (.64, pip("worried")))
V.line("A strike shows trade union activity. That's drawer four. Is there an exception? The worker never agreed, no law asks for this note, and nobody made it public. So it's forbidden.",
       r"Trade union, no exception: *forbidden*, Art. 9(1)",
       (0, clear("n")), (.02, ic("d3", "handshake", 400, 420, 210, 3, "trade union")), (.36, tx("a", "explicit consent?", 330, 690, 60, None, "left")), (.44, cross("a")), (.52, tx("b", "a law?", 910, 690, 60, None, "left")), (.6, cross("b")), (.7, tx("c", "made public?", 1190, 690, 60, None, "left")), (.78, cross("c")), (.88, tx("f", "forbidden, Art. 9(1)", 900, 830, 72, 4)), (.9, pip("nod")), gap=1)

V.line("Two traps. A normal staff photo isn't in the cabinet. Only face recognition makes it biometric.",
       r"A photo becomes biometric only with *face recognition*",
       (0, clear()), (.15, ic("p", "image", 330, 390, 190, "cyan", "photo")), (.6, ic("s", "scan-face", 760, 390, 190, 4, "face recognition")), (.68, add("ar", "arrow", **{"from": [470, 390], "to": [620, 390]}, color="dim", width=8)), (.82, tx("s2", "biometric, Art. 9", 1230, 410, 62, 4)), (.4, pip("point")),
       head=("Watch out", "Not everything is a drawer", 4))
V.line("And criminal records have their own rule, Article ten: only under official authority, or when a law allows it.",
       r"Criminal data: *Art. 10*",
       (.05, ic("c", "gavel", 330, 700, 170, 1, "crime")), (.42, tx("c2", "Art. 10", 640, 720, 72, "yellow")), (.62, tx("c3", "authority or a law", 1150, 720, 62)), (.7, pip("nod")))
V.line("And the canteens? The first one has only a number, no person. That's fine. For every case ask three things: which drawer, which basis, which exception?",
       r"*Drawer, basis, exception*",
       (0, clear()), (.05, bx("a", "halal: 42", 420, 420, 420, 130, 68, 0)), (.3, add("ok", "mark", kind="yes", x=420, y=620, size=120)), (.68, tx("q1", "1.  which drawer? Art. 9(1)", 760, 400, 66, None, "left")), (.78, tx("q2", "2.  which basis? Art. 6", 760, 550, 66, 0, "left")), (.88, tx("q3", "3.  which exception? Art. 9(2)", 760, 700, 66, 2, "left")), (.92, pip("cheer")),
       head=("Remember", "Three questions", 3))
V.notes(understand="Some data can easily be used against people, so their use is forbidden from the start. It becomes possible only when a listed exception fits, and a normal basis is needed as well.",
        remember=["Art. 9(1), eight categories: origin, political opinions, religious or philosophical beliefs, trade union membership, genetic data, biometric data for identification, health, sex life or orientation.", "You need both: a basis (Art. 6) and one of the ten exceptions (Art. 9(2)).", "Criminal convictions and offences: Art. 10, only under official authority or a law with safeguards."],
        trap="Stopping after Art. 6. “We have a legitimate interest” never opens special categories: it isn't one of the exceptions in Art. 9(2).",
        check=("An office opens its doors only with fingerprints. Employees sign a consent form, and there's no other way in. Allowed under Art. 9?", "**No.** Fingerprints used to identify people are **biometric data**. The exception would be explicit consent, **Art. 9(2)(a)**, but without an alternative, and with the employer's power, it isn't freely given. Offering a card as well would help."))
V.save()
