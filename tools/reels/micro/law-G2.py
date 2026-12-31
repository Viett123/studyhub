from dsl import *
V = Video("law-G2", topic="G2", title="Codes, keys and anonymous data", next="Next: the seven principles", poster=3)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=64, c="ink", al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, color=c, align=al, **k)
bx = lambda id, v, x, y, w, h=110, c=0, s=54, **k: add(id, "box", x=x, y=y, w=w, h=h, value=v, color=c, size=s, **k)

V.line("Place your bet. Three hospitals hide the names of their patients. One uses codes and keeps the list. One encrypts everything. One publishes only totals. Which one leaves the GDPR?",
       r"Codes, encryption, or totals: which one *leaves the GDPR*?",
       (0, pip("wave")), (.02, ic("a", "hash", 380, 440, 230, 0, "codes, list kept")), (.4, ic("b", "file-lock", 960, 440, 230, 1, "encrypted")), (.6, ic("c", "chart-column", 1540, 440, 230, 3, "only totals")), (.78, tx("q", "GDPR or not?", 960, 780, 84, "yellow")), (.85, pip("think")),
       head=("The question", "Three ways to hide a name"))

V.line("Start with a real name. John becomes q zero f d. That looks anonymous, doesn't it? Nobody can read John in there.",
       r"John $\rightarrow$ q0fdGL: looks *anonymous*",
       (0, clear()), (.12, bx("n", "John", 300, 440, 420, 170, 0, 90)), (.24, add("ar", "arrow", **{"from": [750, 525], "to": [1090, 525]}, color="dim", width=8)), (.3, bx("k", "q0fdGL", 1120, 440, 480, 170, 1, 90)), (.55, pip("think")),
       head=("The idea", "Is there a way back?"))
V.line("But in a drawer there's a key: the list that says who q zero f d is. With that key we go straight back, and John is there again.",
       r"With the *key* we get John back",
       (.1, ic("key", "key-round", 1360, 730, 170, "yellow")), (.3, hl("key", dur=1.5)), (.5, move("key", x=920, y=750)), (.58, add("ab", "arrow", **{"from": [1360, 645], "to": [510, 645]}, color="yellow", width=8, over=True)), (.72, move("key", x=510, y=750)), (.8, hl("n", dur=1.8)), (.84, pip("wow")), gap=.8)
V.line("So the test is simple. Not: are the names gone? But: is there a way back to the person, by any reasonable means?",
       r"Not “are the names gone?” but “*is there a way back?*”",
       (0, clear()), (.02, ic("key", "key-round", 340, 520, 300, "yellow")), (.25, tx("a", "Are the names gone?", 660, 440, 80, "dim", "left")), (.42, cross("a")), (.55, tx("b", "Is there a way back?", 660, 640, 92, "ink", "left")), (.8, hl("b", dur=1.6)), (.82, pip("nod")), gap=.9)

V.line("The law has two words for this. Pseudonymised means: a code, and somebody keeps the key. It's still personal data, and the GDPR applies fully.",
       r"*Pseudonymised*, Art. 4(5): the key exists, the GDPR applies",
       (0, clear()), (.08, add("t", "table", rows=[["", "pseudonymised", "anonymised"], ["example", "John → q0fdGL", "John → xxxxx"], ["way back?", "yes, with the key", "no, never"], ["personal data?", "yes", "no"], ["GDPR?", "applies fully", "does not apply"]], x=160, y=290, size=52, rowh=108, colw=[440, 520, 480], vline=1, n=1)), (.2, set_("t", n=2)), (.5, set_("t", n=3)), (.65, set_("t", n=4)), (.82, set_("t", n=5)), (.3, pip("point")), (.9, hl("t", col=1, dur=1.4)),
       head=("The rule", "Two words, two results"))
V.line("Anonymised means: there's no way back, for anyone, ever. That isn't personal data any more, so the GDPR doesn't apply.",
       r"*Anonymised*: no way back, outside the GDPR",
       (.1, hl("t", col=2, dur=2)), (.5, hl("t", cell=[2, 2], dur=1.5)), (.8, hl("t", cell=[4, 2], dur=1.5)), (.85, pip("nod")), gap=.9)

V.line("Now an exam question. A start-up says: we encrypted our customer data, so the GDPR doesn't apply to us. Are they right?",
       r"“Our data are encrypted, so *no GDPR*”",
       (0, clear()), (.15, ic("ro", "rocket", 380, 470, 240, 2, "start-up")), (.3, ic("fi", "file-lock", 860, 470, 220, 1, "customer data")), (.55, tx("s", "“no GDPR”", 1400, 490, 90)), (.9, pip("think")),
       head=("The example", "Who holds the key?"))
V.line("Ask your question: is there a way back? Of course. The start-up must read its own data, so it holds the key. One turn, and all the customers are back.",
       r"The start-up *holds the key*",
       (.25, ic("key", "key-round", 560, 760, 150, "yellow")), (.55, move("key", x=860, y=760)), (.72, rm("fi")), (.74, ic("fo", "file-user", 860, 470, 220, 4, "customers again")), (.8, cross("s")), (.82, pip("worried")))
V.line("So write: encrypted data stay personal data while the controller, or somebody else, holds the key.",
       r"Key exists: *still personal data*",
       (0, clear()), (.2, bx("a", "key exists", 250, 330, 480, 130, "yellow", 60)), (.45, add("ar", "arrow", **{"from": [750, 395], "to": [930, 395]}, color="dim", width=8)), (.5, bx("b", "still personal data", 960, 330, 660, 130, 4, 60)), (.7, pip("write")))
V.line("Encryption is a security measure, Article thirty-two. It lowers the risk. But it's no exit from the GDPR.",
       r"Encryption = *security*, Art. 32, and no exit from the GDPR",
       (.15, ic("sh", "shield-check", 490, 650, 200, 0, "security, Art. 32")), (.72, ic("ex", "door-closed", 1290, 650, 200, 4, "no exit")), (.75, pip("nod")), gap=1)

V.line("And the hospitals from the bet? Codes: the list exists. Encryption: the key exists. Only the totals are out, if the raw answers are really deleted.",
       r"Only *totals*, raw answers deleted: outside the GDPR",
       (0, clear()), (.02, ic("a", "hash", 380, 440, 230, 0, "codes, list kept")), (.04, ic("b", "file-lock", 960, 440, 230, 1, "encrypted")), (.06, ic("c", "chart-column", 1540, 440, 230, 3, "only totals")), (.35, ic("k1", "key-round", 380, 740, 130, "yellow")), (.52, ic("k2", "key-round", 960, 740, 130, "yellow")), (.75, tx("o", "outside", 1500, 740, 76, 3)), (.8, pip("cheer")), gap=.9)

V.line("One warning. Removing the names isn't enough. In two thousand six, Netflix published viewing data without names. Researchers compared them with public film reviews, and found people again.",
       r"Names removed, but people were *found again*",
       (0, clear()), (.15, ic("tv", "tv", 380, 470, 230, "dim", "viewing data, no names")), (.62, ic("re", "star", 1500, 470, 220, 2, "public film reviews")), (.7, add("l1", "line", pts=[[530, 470], [800, 470]], color="yellow", width=8)), (.72, add("l2", "line", pts=[[1350, 470], [1090, 470]], color="yellow", width=8)), (.86, ic("u", "user-search", 945, 470, 240, 4, "found")), (.88, pip("worried")),
       head=("Watch out", "No names isn't anonymous", 4))
V.line("So look for the key. If there's a way back, it's personal data and the GDPR applies. Only when nobody can go back, it doesn't.",
       r"*Key exists?* Then the GDPR applies",
       (0, clear()), (.05, ic("key", "key-round", 330, 440, 250, "yellow")), (.22, tx("a", "way back", 560, 410, 84, "ink", "left")), (.35, tx("a2", "personal data, GDPR applies", 560, 510, 68, 4, "left")), (.62, ic("no", "eraser", 330, 720, 200, "dim")), (.65, tx("b", "no way back", 560, 700, 84, "ink", "left")), (.8, tx("b2", "anonymous, outside", 560, 800, 68, 3, "left")), (.85, pip("cheer")),
       head=("Remember", "Look for the key", 3))
V.notes(understand="What counts isn't whether you can see a name, but whether anyone can get back to the person. As long as a list or a key exists, the data stay personal data.",
        remember=["Pseudonymised (Art. 4(5)): reversible with a key, still personal data, the GDPR applies fully.", "Anonymised: irreversible by any reasonable means, not personal data, the GDPR doesn't apply.", "Encryption is a security measure (Art. 32), not an exit from the GDPR."],
        trap="“We encrypted it” or “we removed the names, so it's anonymous.” Look for the key, the list, or other data that bring the person back.",
        check=("A university replaces student names with numbers before a study. The exam office keeps the list of numbers. After the study the list and all single answers are destroyed, and only averages remain. What applies when?", "While the list exists: **pseudonymised**, still personal data, the GDPR applies. After everything is destroyed and only averages are left: **anonymised**, outside the GDPR, because nobody can find a single student by reasonable means."))
V.save()
