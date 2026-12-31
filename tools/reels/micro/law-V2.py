from dsl import *
V = Video("law-V2", topic="V2", title="Consent and three clocks", next="Next: dossiers and small firms", poster=8)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

from datetime import date, timedelta as td
D = date(2026, 10, 5); assert D.weekday() == 0 and D + td(2) == date(2026, 10, 7) and D + td(20) == date(2026, 10, 25) and D + td(30) == date(2026, 11, 4)
V.line("A shop from Berlin opens in Hanoi. At home it checks every order for fraud without asking anyone. The basis is legitimate interests. It does the same in Hanoi. And that breaks the law.",
       r"Fraud checks without asking: Berlin yes, *Hanoi no*",
       (0, ic("b", "store", 430, 400, 220, 0, "Berlin")), (.08, ic("h", "store", 1310, 400, 220, 2, "Hanoi")), (.2, ic("c", "search-check", 700, 400, 130, "yellow")), (.45, tx("l", "legitimate interests", 430, 690, 60, 0)), (.6, move("c", x=1050)), (.66, tx("l2", "legitimate interests?", 1310, 690, 60, 2)), (.9, cross("l2")), (.02, pip("wave")), (.92, pip("worried")),
       head=("The question", "What went wrong in Hanoi?"))
V.line("Why? Because this key isn't on Vietnam's ring. The EU has six bases. Vietnam starts with consent, and only a short list of exceptions can replace it.",
       r"Vietnam: *consent first*, no legitimate interests",
       (0, clear()), (.02, bx("e", "EU", 430, 300, 560, 100, 60, 0)), (.05, bx("v", "Vietnam", 1310, 300, 560, 100, 60, 2)), *[(.34 + .02*i, ic(f"k{i}", "key-round", 270 + 160*(i % 3), 470 + 170*(i//3), 120, 0)) for i in range(6)], (.6, ic("c", "key-round", 1310, 480, 190, 2, "consent")), (.85, tx("x", "+ listed exceptions", 1310, 740, 60, "dim")), (.5, pip("point")),
       head=("The idea", "A key that is missing"), gap=.9)

V.line("The exceptions are in Article nineteen. Somebody must be protected urgently. An emergency or national security. The work of the state. An agreement with the person. Or another law.",
       r"*Art. 19 PDPL*: five exceptions",
       (0, clear()), *[(f, add(f"x{i}", "box", x=250, y=240 + 122*i, w=1200, h=102, value=t, size=54, color=2)) for i, (f, t) in enumerate([(.2, "urgent protection of life, health, rights"), (.38, "emergencies, national security, crime"), (.55, "work of state agencies"), (.7, "an agreement with the person"), (.88, "another law")])], (.4, pip("write")),
       head=("The rule", "Consent, or the list of Art. 19"))
V.line("And the consent must be good. Voluntary, informed, one yes for each purpose, and you can prove it. Silence doesn't count, just like in the EU.",
       r"Voluntary, informed, specific, *verifiable*",
       (0, clear()), (.02, ic("m", "message-square-check", 420, 480, 270, 2, "for example an SMS code")), *[(f, tx(f"c{i}", t, 860, 370 + 115*i, 72, None, "left")) for i, (f, t) in enumerate([(.24, "voluntary"), (.32, "informed"), (.42, "one yes per purpose"), (.62, "provable")])], (.75, tx("s", "silence", 1420, 370, 66, 4)), (.82, cross("s")), (.85, pip("nod")))

V.line("Now the clocks. The EU has one clock for all rights: one month. Vietnam first wants a reply within two working days. Then three clocks run.",
       r"EU: *one month*. Vietnam: *2 working days*, then three clocks",
       (0, clear()), (.02, bx("e", "EU", 400, 300, 480, 100, 60, 0)), (.12, ic("ce", "clock", 400, 510, 230, 0)), (.3, tx("te", "one month", 400, 740, 72, 0)), (.42, bx("v", "Vietnam", 1240, 300, 760, 100, 60, 2)), (.6, tx("r", "reply: 2 working days", 1240, 460, 66, 2)), *[(.86 + .03*i, ic(f"c{i}", "clock", 980 + 260*i, 610, 150, 2)) for i in range(3)], (.65, pip("point")),
       head=("The method", "Three clocks"))
V.line("Ten days to show or correct your data. Fifteen days to stop, when you take back your consent. Twenty days to delete.",
       r"Show or correct *10*, stop *15*, delete *20* days",
       *[(f, tx(f"n{i}", t, 980 + 260*i, 750, 72, "yellow")) for i, (f, t) in enumerate([(.08, "10"), (.4, "15"), (.82, "20")])], *[(f, tx(f"w{i}", t, 980 + 260*i, 825, 52)) for i, (f, t) in enumerate([(.18, "show, fix"), (.48, "stop"), (.9, "delete")])], (.9, pip("write")), gap=1)

tl = lambda: [(.02, add("ln", "line", pts=[[180, 560], [1600, 560]], color="dim", width=9))]
dx = lambda n: round(240 + n*40)
V.line("Count one. On Monday, the fifth of October twenty twenty-six, a customer in Hanoi writes: please delete my data. When must the shop answer?",
       r"Monday, *5 October 2026*: “Please delete my data.”",
       (0, clear()), *tl(), (.1, add("d0", "shape", x=dx(0), y=560, r=20, fill=1, color=2, over=True)), (.15, tx("l0", "Mon 5 Oct", dx(0) + 20, 640, 56, 2)), (.55, ic("m", "mail", dx(0) + 10, 440, 140, "yellow")), (.7, ic("t", "trash-2", 1500, 370, 170, "dim")), (.88, pip("think")),
       head=("The example", "Delete, counted day by day"))
V.line("First clock: two working days. So by Wednesday, the seventh.",
       r"2 working days: reply by *7 October*",
       (.3, add("d1", "shape", x=dx(5), y=560, r=20, fill=1, color=2, over=True)), (.65, tx("l1", "reply: Wed 7 Oct", dx(5) + 90, 740, 56, 2)), (.8, pip("nod")))
V.line("Then deletion: twenty days, and now every day counts, also Sundays. So by the twenty-fifth of October.",
       r"20 calendar days: delete by *25 October*",
       (.7, add("d2", "shape", x=dx(20), y=560, r=20, fill=1, color=3, over=True)), (.74, tx("l2", "delete: 25 Oct", dx(20), 640, 56, 3)), (.4, pip("write")), (.82, set_("t", color=3)))
V.line("The shop from Berlin says: we have a month, so the fifth of November is fine. No! That's the European clock. In Hanoi, it's eleven days too late.",
       r"“One month” is the *EU* clock: too late",
       (.2, add("d3", "shape", x=1480, y=560, r=20, fill=1, color=0, over=True)), (.25, tx("l3", "5 Nov", 1480, 640, 56, 0)), (.45, cross("l3")), (.47, pip("worried")), (.8, tx("k", "11 days too late", 1290, 740, 60, 4)), gap=1)
V.line("Is there more time? Yes, thirty days, if a processor has copies. And one extension of up to twenty days, with reasons.",
       r"Processor: *30 days*. One extension: up to 20 more",
       (0, clear()), (.1, ic("p", "server-cog", 480, 460, 230, 2, "a processor has copies")), (.32, tx("p1", "30 days", 480, 740, 84, "yellow")), (.6, ic("x", "calendar-plus", 1240, 460, 230, 2, "one extension, with reasons")), (.8, tx("x1", "+ up to 20", 1240, 740, 84, "yellow")), (.85, pip("nod")))

V.line("And if a tax law says: keep the invoice? Then the shop may say no. But it must tell the customer the reason. Silence is the mistake.",
       r"Another law says keep: decline, but *give the reason*",
       (0, clear()), (.08, ic("i", "receipt", 460, 460, 240, "yellow", "invoice")), (.3, bx("n", "decline", 1180, 380, 560, 130, 68, 2)), (.52, bx("r", "+ the reason", 1180, 560, 560, 130, 68, 3)), (.82, tx("s", "silence", 1180, 760, 72, 4)), (.88, cross("s")), (.85, pip("worried")),
       head=("Watch out", "No is allowed, silence isn't", 4))
V.line("So in Vietnam, forget legitimate interests and forget the month. Look for consent or the list. Then answer in two days, and count ten, fifteen or twenty.",
       r"Consent or Art. 19. Then *2*, and *10, 15, 20*",
       (0, clear()), (.12, tx("a", "legitimate interests", 430, 340, 56, 0)), (.18, cross("a")), (.24, tx("b", "one month", 430, 450, 56, 0)), (.3, cross("b")), (.42, bx("c", "consent or Art. 19", 1180, 350, 760, 130, 66, 2)), (.62, bx("d", "reply: 2 working days", 1180, 530, 760, 130, 62, 2)), (.8, tx("e", "10 · 15 · 20", 1180, 750, 120, "yellow")), (.88, pip("cheer")),
       head=("Remember", "Two, ten, fifteen, twenty", 3))
V.notes(understand="In Vietnam a company normally asks first. Without consent, only the exceptions on the list help. And when people use their rights, the answer has to come much faster than in the EU.",
        remember=["No legitimate interests. Consent, or an exception of Art. 19 PDPL: urgent protection, emergencies and security, state agencies, an agreement, another law.", "Consent: voluntary, informed, specific, verifiable. For sensitive data the person must be told that they are sensitive.", "Decree 356, Art. 5: reply in 2 working days. View or correct 10 days, withdraw 15, delete 20. With a processor 15, 20, 30."],
        trap="Using the EU's one month in Vietnam, or counting the two working days as calendar days.",
        check=("On Thursday, 5 November 2026, a customer in Da Nang withdraws her consent to marketing. No processor is involved. When must the company reply, and when must it stop?", "Reply: **2 working days**, so by **Monday, 9 November**, because the weekend doesn't count. Stop: **15 days**, so by **20 November**."))
V.save()
