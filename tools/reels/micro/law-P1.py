from dsl import *
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=64, c="ink", al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, color=c, align=al, **k)
bx = lambda id, v, x, y, w, h=110, c=0, s=54, **k: add(id, "box", x=x, y=y, w=w, h=h, value=v, color=c, size=s, **k)
yes = lambda id, x, y, s=90: add(id, "mark", kind="yes", x=x, y=y, size=s)
no = lambda id, x, y, s=90: add(id, "mark", kind="no", x=x, y=y, size=s)
ar = lambda id, a, b, c="dim", **k: add(id, "arrow", **{"from": a, "to": b}, color=c, width=8, **k)
V = Video("law-P1", topic="P1", title="Privacy, data protection, data security", next="Next: who must follow the GDPR?", poster=2)
V.line("SafeBox rents out storage rooms. Its customer database is a fortress. Encryption, firewalls, and somebody watching day and night. No hacker gets in. Perfect, isn't it?",
       r"SafeBox: *perfect locks*",
       (0, ic("v", "vault", 960, 480, 340, "cyan", "SafeBox database")), (.02, pip("wave")), (.36, ic("a", "file-lock", 420, 370, 170, 0, "encryption")), (.45, ic("b", "brick-wall-shield", 420, 670, 170, 2, "firewall")), (.55, ic("c", "eye", 1500, 370, 170, 1, "watched 24/7")), (.75, yes("ok", 1500, 660, 150)), (.85, pip("nod")),
       head=("The question", "Safe, but is it allowed?"))
V.line("Now open the safe. There's a copy of your ID card. And there's the phone number of your mother. Your mother? You only wanted a room for your old bike.",
       r"Why do they have *your mother's number*?",
       (0, rm("a", "b", "c", "ok")), (.05, move("v", x=400, y=520)), (.22, bx("i", "copy of your ID card", 760, 330, 760, 130, 0, 62)), (.42, bx("m", "your mother's number", 760, 510, 760, 130, 4, 62)), (.6, hl("m", dur=2)), (.62, pip("wow")), (.85, ic("bi", "bike", 1140, 760, 170, "dim")), gap=.8)
V.line("The lock is fine. The problem is what's behind the lock. That's why the law has two different questions, and students mix them up.",
       r"The lock is fine. *What's inside* is the problem",
       (.02, yes("y", 400, 825, 90)), (.3, no("n1", 1600, 395, 100)), (.36, no("n2", 1600, 575, 100)), (.75, pip("think")), gap=.8)

V.line("Three words. Privacy is the value: what you want to keep for yourself. An illness in the family, for example, or being left alone.",
       r"*Privacy*: the value",
       (0, clear()), (.08, add("t", "table", rows=[["Word", "What it is", "Example"], ["privacy", "the value", "an illness in your family"], ["data protection", "the rules", "a law, a right to a copy"], ["data security", "the tools", "encryption, backups, login"]], x=130, y=310, size=52, rowh=125, colw=[450, 320, 740], n=1)), (.2, set_("t", n=2)), (.55, hl("t", row=1, dur=2)), (.4, pip("point")),
       head=("The idea", "Value, rules, tools"))
V.line("Data protection is the rules: who may use your data, and what for. For example, a law gives you the right to a copy.",
       r"*Data protection*: the rules",
       (.05, set_("t", n=3)), (.4, hl("t", row=2, dur=2)))
V.line("Data security is the tools. Everything you can buy or install: encryption, backups, a login.",
       r"*Data security*: the tools",
       (.05, set_("t", n=4)), (.45, hl("t", row=3, dur=2)), (.7, pip("nod")), gap=.9)

V.line("In the GDPR, these rules have two sides. The people get rights. The organisations that use their data get responsibilities.",
       r"People get *rights*, organisations get *responsibilities*",
       (0, clear()), (.05, ic("p", "users", 480, 420, 230, "cyan", "data subjects")), (.4, tx("r", "rights", 480, 720, 96, 3)), (.5, ic("o", "building-2", 1330, 420, 230, 2, "controllers, processors")), (.8, tx("s", "responsibilities", 1330, 720, 96, 4)), (.85, pip("nod")),
       head=("The rule", "Rights and responsibilities"))
V.line("So ask in this order. First: may they have these data at all? Only then: how do they keep them safe? The first question is data protection. The second is security.",
       r"First *whether*, then *how*",
       (0, clear()), (.12, bx("a", "1.  Whether?", 240, 310, 560, 150, "yellow", 72)), (.24, tx("a1", "may they have the data?", 860, 405, 68, "ink", "left")), (.42, bx("b", "2.  How?", 240, 560, 560, 150, 0, 72)), (.5, tx("b1", "how are they kept safe?", 860, 655, 68, "ink", "left")), (.7, hl("a", dur=1.6)), (.88, hl("b", dur=1.6)), (.6, pip("write")),
       head=("The method", "First whether, then how"), gap=1)

V.line("Solve SafeBox like in the exam. Is its data security good? Yes. The facts: encryption, firewalls, watched around the clock.",
       r"(a) Security: *yes*, strong protection",
       (0, clear()), (.12, ic("v", "vault", 330, 450, 230, "cyan", "SafeBox")), (.3, tx("a", "security", 640, 360, 80, "ink", "left")), (.45, yes("ay", 1130, 335, 110)), (.6, tx("a1", "encryption, firewall, watched", 640, 460, 56, "dim", "left")), (.7, pip("nod")),
       head=("The example", "Solve SafeBox"))
V.line("Does it respect data protection? ID copies and your mother's number aren't needed to rent a room. That's too much: data minimisation.",
       r"(b) Too many data: *data minimisation*",
       (.1, tx("b", "data protection", 640, 620, 80, "ink", "left")), (.72, tx("b1", "too much", 640, 720, 60, 4, "left")), (.85, pip("worried")))
V.line("It keeps everything for ever: storage limitation. And it tells nobody why: transparency. So the second answer is no.",
       r"Kept for ever, nobody told: *(b) no*",
       (.12, tx("b2", "for ever", 960, 720, 60, 4, "left")), (.55, tx("b3", "nobody told", 1250, 720, 60, 4, "left")), (.85, no("bn", 1400, 595, 110)), (.9, pip("write")), gap=1)

V.line("So this sentence is wrong: it's encrypted, so it's legal. Encryption hides your mother's number from hackers. But SafeBox still has it, without a good reason.",
       r"“It's encrypted, so it's legal.” *Wrong*",
       (0, clear()), (.18, tx("w", "“It's encrypted, so it's legal.”", 900, 370, 84)), (.32, cross("w")), (.42, bx("m", "your mother's number", 180, 560, 760, 130, 4, 58)), (.48, ic("l", "lock", 1130, 620, 170, "cyan")), (.75, ic("s", "vault", 1440, 620, 190, "dim", "still there")), (.4, pip("worried")),
       head=("Watch out", "Encrypted isn't legal", 4))
V.line("In the exam, first ask whether they may have the data. Then ask how they protect them. A perfect lock doesn't answer the first question.",
       r"*Whether* before *how*",
       (0, clear()), (.02, ic("v", "vault", 420, 500, 320, "cyan")), (.18, tx("a", "1.  Whether?", 760, 400, 100, "yellow", "left")), (.3, tx("a1", "data protection", 830, 490, 60, "dim", "left")), (.48, tx("b", "2.  How?", 760, 640, 100, 0, "left")), (.55, tx("b1", "data security", 830, 730, 60, "dim", "left")), (.85, pip("cheer")),
       head=("Remember", "Whether, then how", 3))
V.notes(understand="Security keeps strangers out. Data protection first asks whether the organisation itself may have and use the data. Good security can't repair a collection that was never allowed.",
        remember=["Privacy = the value, data protection = the rules, data security = the tools.", "Data protection under the GDPR: rights for data subjects, responsibilities for controllers and processors.", "Security is only one of the principles of data protection."],
        trap="“The data are encrypted, so everything is legal.” First ask if the data may be collected and kept at all.",
        check=("A language app stores its data on well-protected servers. It also reads the contacts in your phone and keeps them for ever. Is its security good? Does it respect data protection?", "**Security: yes**, the servers are well protected. **Data protection: no.** The contacts aren't needed to learn a language (data minimisation), and nothing should be kept for ever (storage limitation)."))
V.save()
