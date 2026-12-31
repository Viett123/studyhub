from dsl import *
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=64, c="ink", al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, color=c, align=al, **k)
bx = lambda id, v, x, y, w, h=110, c=0, s=54, **k: add(id, "box", x=x, y=y, w=w, h=h, value=v, color=c, size=s, **k)
yes = lambda id, x, y, s=90: add(id, "mark", kind="yes", x=x, y=y, size=s)
no = lambda id, x, y, s=90: add(id, "mark", kind="no", x=x, y=y, size=s)
ar = lambda id, a, b, c="dim", **k: add(id, "arrow", **{"from": a, "to": b}, color=c, width=8, **k)
V = Video("law-B2", topic="B2", title="Seven areas of law in one phone", next="Next: privacy and data protection", poster=4)
N = ["A  ideas, IP", "B  personal data", "C  e-commerce", "D  competition", "E  cybersecurity", "F  consumers", "G  labour and AI"]
P = [(130, 260), (130, 400), (130, 540), (130, 680), (1190, 260), (1190, 400), (1190, 540)]
tag = lambda i, t, c="dim": (t, bx(f"g{i}", N[i], P[i][0], P[i][1], 500, 115, c, 50))
ph = lambda t: (t, ic("ph", "smartphone", 910, 500, 420, "cyan"))
C7 = [0, 1, 2, 3, "cyan", "yellow", 4]

V.line("Take out your phone and order a noodle soup. It takes twenty seconds. How many areas of law did you just touch? One? Two? Let's count.",
       r"One noodle soup. *How many areas of law?*",
       (0, pip("wave")), (.03, ic("ph", "smartphone", 560, 520, 440, "cyan")), (.25, ic("s", "soup", 1250, 440, 260, 2)), (.6, tx("q", "areas of law:  ?", 1250, 750, 84, "yellow")), (.85, pip("think")),
       head=("The question", "How much law is in your phone?"))
V.line("The app has a name, a logo and code. That's intellectual property. It knows your address: personal data. You press order: electronic transactions and e-commerce.",
       r"Logo, address, order button: *A, B, C*",
       (0, clear()), ph(.0), tag(0, .15, 0), tag(1, .5, 1), tag(2, .75, 2), (.3, pip("point")),
       head=("The idea", "Seven tags on one phone"))
V.line("A program sets the delivery price: competition. The servers must be safe: cybersecurity. The soup arrives cold: consumer protection. And the rider? Labour, and AI.",
       r"Price, servers, cold soup, rider: *D, E, F, G*",
       tag(3, .15, 3), tag(4, .4, "cyan"), tag(5, .65, "yellow"), tag(6, .85, 4), (.7, pip("wow")), gap=.9)

V.line("So the first rule: no technology company touches only one area. Walk from A to G and don't leave one out.",
       r"*No* tech company touches only one area",
       *[(.45 + .05*i, hl(f"g{i}", dur=.8)) for i in range(7)], (.4, pip("nod")),
       head=("The rule", "Walk from A to G"))
V.line("The second rule: they're not all equally dangerous. A manager looks for the highest residual risk. Residual means: what's left after you've done something against it.",
       r"Find the *highest residual risk*: what is left",
       (0, clear()), (.12, *[bx("a", "whole risk", 250, 300, 1200, 130, 4, 60)]), (.35, bx("b", "what you already solved", 250, 480, 800, 130, 3, 56)), (.55, bx("c", "what's left", 1070, 480, 380, 130, "yellow", 56)), (.72, tx("r", "residual risk", 1260, 730, 76, "yellow")), (.75, hl("c", dur=1.8)), (.8, pip("write")), gap=.9)

V.line("Now an exam case. A start-up builds an AI that helps people write letters. The founder says: we only sell software, so the only law for us is intellectual property.",
       r"“Only software, *so only IP*”",
       (0, clear()), (.1, ic("ai", "bot", 420, 470, 250, "cyan", "AI writing assistant")), (.35, ic("f", "user", 960, 470, 200, 2, "founder")), (.65, tx("w", "“only IP”", 1450, 490, 92)), (.9, pip("think")),
       head=("The example", "The AI that writes letters"))
V.line("Watch what a user types: dear doctor, my son has been ill since Monday. That goes straight into the AI. Those are personal data, very private ones. So only IP is wrong.",
       r"Users type *private things* into it",
       (.0, rm("f")), (.12, bx("l", "“Dear doctor, my son is ill …”", 720, 680, 760, 120, "yellow", 50)), (.42, move("l", x=170, y=680)), (.55, tx("p", "personal data", 1300, 760, 72, 1)), (.85, cross("w")), (.7, pip("worried")), gap=.8)
V.line("So walk through. Area A: which texts trained the AI, and who owns what it writes? Hardly anybody knows for sure. High.",
       r"*A*: training data, and who owns the output?",
       (0, clear()), (.03, add("t", "table", rows=[["Area", "Question", "Risk left"], ["A  IP", "training texts, who owns the output?", "high"], ["B  data", "private prompts, training data", "high"], ["C, E, F", "online contract, security, consumers", "lower"]], x=130, y=300, size=50, rowh=115, colw=[390, 870, 240], n=1)), (.15, set_("t", n=2)), (.85, hl("t", cell=[1, 2], dur=1.6)), (.4, pip("point")))
V.line("Area B: private things in the prompts and in the training data. A mistake here is expensive. High.",
       r"*B*: personal data in prompts and training",
       (.05, set_("t", n=3)), (.8, hl("t", cell=[2, 2], dur=1.6)), (.7, pip("nod")))
V.line("C, E and F apply too: online contracts, security, consumers. But there the rules are clearer.",
       r"*C, E, F* apply too, with less risk",
       (.05, set_("t", n=4)), (.3, hl("t", row=3, dur=2)), (.7, pip("point")))
V.line("A and B are the most uncertain, and the most costly if they go wrong. That's your answer, with the reason.",
       r"Highest: *A and B*, most uncertain and most costly",
       (.05, hl("t", row=1, dur=2.4)), (.1, hl("t", row=2, dur=2.4)), (.75, pip("write")), gap=1)

V.line("Don't stop at the border. If a Vietnamese app serves users in the EU, the GDPR applies as well. Fines go up to twenty million euros, or four percent of global turnover.",
       r"EU users: *GDPR* too, up to €20 million or 4%",
       (0, clear()), (.12, ic("v", "smartphone", 380, 470, 240, "cyan", "Vietnamese app")), (.3, ar("a", [560, 470], [810, 470], "yellow")), (.32, ic("u", "users", 970, 470, 230, 0, "users in the EU")), (.5, ic("g", "gavel", 1480, 470, 220, 4, "GDPR")), (.72, tx("m", "€20 million or 4%", 900, 780, 92, "yellow")), (.8, pip("worried")),
       head=("Watch out", "Law crosses the border", 4))
V.line("So for any app: go from A to G, say one sentence for each area, and then name the one or two with the highest risk left, and say why.",
       r"A to G, then *the highest risk left*, with a reason",
       (0, clear()), ph(.0), *[tag(i, .12 + .05*i, C7[i]) for i in range(7)], (.65, hl("g0", dur=2)), (.68, hl("g1", dur=2)), (.85, pip("cheer")),
       head=("Remember", "Seven tags, one priority", 3))
V.notes(understand="Every digital product touches many areas of law at once. The skill is to see all of them and then to say which one is the most dangerous now.",
        remember=["A to G: intellectual property, personal data, e-transactions and e-commerce, competition, cybersecurity, consumer protection, labour and AI.", "Residual risk = the risk that is left after your measures.", "Personal Data Protection Law 2025: in force since 1 January 2026. With EU users the GDPR applies too."],
        trap="Naming only the obvious area. A software firm also handles personal data, online contracts and consumers.",
        check=("A ride-hailing app wants to know its legal areas. Name the area for each: the drivers' status, the location of the passengers, prices set by an algorithm.", "Status of the drivers: **G, labour and AI**. Location of passengers: **B, personal data**. Prices by an algorithm: **D, competition**."))
V.save()
