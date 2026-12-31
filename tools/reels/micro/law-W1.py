from dsl import *
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=64, c="ink", al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, color=c, align=al, **k)
bx = lambda id, v, x, y, w, h=110, c=0, s=54, **k: add(id, "box", x=x, y=y, w=w, h=h, value=v, color=c, size=s, **k)
yes = lambda id, x, y, s=90: add(id, "mark", kind="yes", x=x, y=y, size=s)
no = lambda id, x, y, s=90: add(id, "mark", kind="no", x=x, y=y, size=s)
ar = lambda id, a, b, c="dim", **k: add(id, "arrow", **{"from": a, "to": b}, color=c, width=8, **k)
V = Video("law-W1", topic="W1", title="What makes a rule a law?", next="Next: what law is like, and what it does", poster=7)
SY = [250, 378, 506, 634]; SN = ["1.  made by the state", "2.  in a legal document", "3.  enforced by the state", "4.  brings order to society"]
def rows(t): return [(t + .01*i, bx(f"s{i}", SN[i], 720, SY[i], 760, 115, "dim", 52)) for i in range(4)]
def stamp(i, t, ok=True): return [(t, move("st", x=1590, y=SY[i] + 57)), (t + .12, set_(f"s{i}", color=3 if ok else 4)), (t + .12, move("st", x=1740, y=SY[0] + 57)), (t + .14, (yes if ok else no)(f"m{i}", 1570, SY[i] + 57, 90))]

V.line("Three rules. Stand up when the teacher comes in. No phones at dinner. Wear a helmet on your motorbike. All three make sense. But only one of them is law. Which one?",
       r"Three good rules. *Only one is law*",
       (0, pip("wave")), (.02, ic("a", "school", 380, 440, 230, 0, "stand up for the teacher")), (.3, ic("b", "utensils", 960, 440, 230, 1, "no phones at dinner")), (.45, ic("c", "hard-hat", 1540, 440, 230, 2, "wear a helmet")), (.8, tx("q", "Which one is law?", 860, 780, 84, "yellow")), (.9, pip("think")),
       head=("The question", "Which rule is law?"))
V.line("Maybe the one that everybody follows? Try it. In class, everybody stands up. But if you stay on your chair, no police officer comes. You only get an angry look.",
       r"“Everybody follows it, *so it's law*”",
       (0, clear("a")), (.0, tx("w", "“Everybody follows it”", 1080, 440, 84)), (.5, ic("p", "siren", 860, 680, 170, "dim")), (.62, cross("p")), (.8, ic("l", "angry", 1280, 680, 170, 4)), (.85, cross("w")), (.88, pip("worried")), gap=.8)

V.line("So it doesn't matter how good a rule is, or how many people follow it. A rule becomes law with four stamps.",
       r"A rule needs *four stamps* to be law",
       (0, clear()), (.1, ic("c", "file-text", 400, 500, 320, "cyan", "the rule")), (.6, ic("st", "stamp", 1740, 307, 150, "yellow", over=True)), *rows(.68), (.8, pip("nod")),
       head=("The idea", "Four stamps on the card"))
V.line("Stamp one: the state made the rule, or recognised it. Stamp two: it's written down in a legal document.",
       r"*Issuing entity*: the state. *Form*: a legal document",
       *stamp(0, .1), *stamp(1, .6), (.3, pip("point")),
       head=("The rule", "The four elements of law"))
V.line("Stamp three, the guarantee: the state educates, persuades, and in the end it uses force.",
       r"*Guarantee*: education, persuasion, in the end force",
       *stamp(2, .3), (.7, pip("write")))
V.line("Stamp four, the purpose: it regulates how people live together.",
       r"*Purpose*: social order",
       *stamp(3, .35), (.7, pip("nod")), gap=.9)
V.line("Now the definition for the exam. Law is a system of general rules, issued or recognised by the state, enforced by the state, to regulate social relations.",
       r"*Law*: general rules, by the state, enforced by the state, for social order",
       (.3, hl("s0", dur=1.4)), (.34, hl("s1", dur=1.4)), (.62, hl("s2", dur=1.4)), (.8, hl("s3", dur=1.6)), (.5, pip("write")), gap=1)
V.line("The other rules are morality and custom. They come from society and conscience, they're mostly unwritten, and conscience and social pressure keep them alive.",
       r"*Morality and custom*: society, unwritten, social pressure",
       (0, clear()), (.02, add("t", "table", rows=[["", "Law", "Morality, custom"], ["from", "the state", "society, conscience"], ["form", "legal documents", "mostly unwritten"], ["behind it", "state force", "social pressure"]], x=230, y=310, size=56, rowh=125, colw=[300, 480, 600], vline=1, n=1)), (.25, set_("t", n=2)), (.5, set_("t", n=3)), (.68, set_("t", n=4)), (.3, hl("t", col=2, dur=2)), (.7, pip("point")),
       head=("The method", "Law or morality?"))

V.line("Exam question. An online community bans members who post spam. It's written in the community rules, and it works. Is this ban law?",
       r"The community bans spammers. *Is that law?*",
       (0, clear()), (.1, ic("c", "message-circle-x", 400, 480, 290, 2, "spam ban")), (.4, ic("st", "stamp", 1740, 307, 150, "yellow", over=True)), *rows(.42), (.9, pip("think")),
       head=("The example", "Is the spam ban law?"))
V.line("Go through the stamps. Made by the state? No, by a private community. In a legal document? No, only in house rules. Enforced by the state? No, the moderators do it.",
       r"No state, no legal document, *no state force*",
       *stamp(0, .15, False), *stamp(1, .42, False), *stamp(2, .7, False), (.85, pip("worried")))
V.line("It does bring order, but one stamp isn't enough. So: not law. It's a private rule, like the terms of a contract.",
       r"Order alone isn't enough: *a private rule, not law*",
       *stamp(3, .05), (.6, tx("v", "not law", 400, 800, 92, "yellow")), (.75, pip("write")), gap=1)

V.line("One surprise: a rule can change sides. Being fair with artificial intelligence was only ethics for a long time. Then the state picked it up: the EU AI Act of twenty twenty-four.",
       r"Ethics became law: the *EU AI Act 2024*",
       (0, clear()), (.1, ic("h", "heart-handshake", 420, 460, 230, 1, "AI ethics")), (.6, ar("a", [600, 460], [780, 460], "yellow")), (.62, ic("st", "stamp", 940, 460, 210, "yellow", "the state")), (.8, ar("b", [1090, 460], [1270, 460], "yellow")), (.82, ic("l", "scale", 1460, 460, 230, 3, "EU AI Act 2024")), (.85, pip("wow")),
       head=("Watch out", "A rule can change sides", 4))
V.line("So don't ask if a rule is good. Ask who made it, where it's written, and who enforces it. The helmet has all four stamps. The teacher and the dinner don't.",
       r"Who *made* it, where is it *written*, who *enforces* it?",
       (0, clear()), (.02, ic("a", "school", 380, 400, 200, "dim", "teacher")), (.03, ic("b", "utensils", 960, 400, 200, "dim", "dinner")), (.04, ic("c", "hard-hat", 1540, 400, 200, 3, "helmet")), (.22, tx("q", "who made it?   written?   enforced?", 860, 790, 72, "yellow")), (.62, yes("y", 1540, 630, 110)), (.8, no("n1", 380, 630, 100)), (.84, no("n2", 960, 630, 100)), (.88, pip("cheer")),
       head=("Remember", "Ask for the stamps", 3))
V.notes(understand="What makes a rule law is not that it is good or popular. The state must stand behind it: it issues or recognises the rule and enforces it.",
        remember=["Four elements: issuing entity (state), form (legal documents), guarantee (education, persuasion, coercion), purpose (regulating social relations).", "Morality and custom: from society and conscience, largely unwritten, social pressure.", "Theories of origin: divine will (theocracy), social contract (Rousseau, Locke), natural law (Aquinas, Grotius), private property and classes (the slides)."],
        trap="“Everybody follows it, so it is law.” Look for the state instead.",
        check=("A sports club fines members who come late to training. The amount is printed in the club rules, and everybody pays. Is this law?", "**No.** The rule is written and people follow it, but it was made by a **private club**, not by the state, and the **state doesn't enforce it** as law. It is a private rule."))
V.save()
