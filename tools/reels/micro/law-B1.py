from dsl import *
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=64, c="ink", al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, color=c, align=al, **k)
bx = lambda id, v, x, y, w, h=110, c=0, s=54, **k: add(id, "box", x=x, y=y, w=w, h=h, value=v, color=c, size=s, **k)
yes = lambda id, x, y, s=90: add(id, "mark", kind="yes", x=x, y=y, size=s)
no = lambda id, x, y, s=90: add(id, "mark", kind="no", x=x, y=y, size=s)
ar = lambda id, a, b, c="dim", **k: add(id, "arrow", **{"from": a, "to": b}, color=c, width=8, **k)
V = Video("law-B1", topic="B1", title="Five levels of legal risk", next="Next: the seven areas of law", poster=9)
SX = [100 + 305*i for i in range(5)]; SY = [770 - 100*i for i in range(5)]; SN = ["compliance", "contract", "IP", "reputation", "strategy"]; SC = [0, 1, 2, 4, "yellow"]
def step(i, t): return (t, bx(f"s{i}", SN[i], SX[i], SY[i], 300, 100, SC[i], 48))
def app(i, t, first=False): return (t, ic("app", "smartphone", SX[i] + 150, SY[i] - 62, 100, "cyan", over=True) if first else move("app", x=SX[i] + 150, y=SY[i] - 62))
note = lambda t, a, b, i: [(t, tx(f"n{i}", a, 500, 330, 64)), (t + .1, tx(f"k{i}", b, 500, 430, 56, "yellow"))]
wipe = lambda i: (0, rm(f"n{i}", f"k{i}"))

V.line("Three friends launch an app. Users love it. None of the three has read a single law. We'll do that later, they say. Law only costs money.",
       r"“Law? Later. It *only costs money*”",
       (0, ic("u", "users", 420, 470, 250, 3, "three friends")), (.02, pip("wave")), (.1, ic("p", "smartphone", 960, 470, 270, "cyan", "their app")), (.22, ic("h", "heart", 1230, 340, 120, 4)), (.45, ic("b", "book-x", 1540, 470, 220, "dim", "no law read")), (.75, tx("q", "“Law only costs money.”", 860, 800, 76)), (.88, pip("think")),
       head=("The question", "What can go wrong?"))
V.line("Then a staircase begins. Every step is a legal risk. And usually, the higher the app climbs, the more is at stake: first a fine, at the top the whole business.",
       r"From a fine up to *the whole business*",
       (0, clear()), *[step(i, .12 + .08*i) for i in range(5)], app(0, .2, True), (.6, hl("s0", dur=1.4)), (.85, hl("s4", dur=1.6)), (.7, pip("worried")),
       head=("The idea", "A staircase of risks"))

V.line("Step one, compliance risk. You break a rule, and you pay. Under Vietnam's Personal Data Protection Law, sending data abroad wrongly can cost up to five percent of last year's revenue.",
       r"*Compliance*: PDPL 2025, up to 5% of revenue",
       (.05, hl("s0", dur=1.8)), *note(.25, "a rule is broken", "up to 5% of revenue", 0), (.5, pip("point")),
       head=("The rule", "Five steps, five examples"))
V.line("Step two, contractual risk. Who owns the customer data, you or your cloud partner? If the contract doesn't say it, you fight about it.",
       r"*Contractual*: who owns the customer data?",
       wipe(0), app(1, .03), (.1, hl("s1", dur=1.8)), *note(.25, "who owns the data?", "the contract must say it", 1), (.8, pip("nod")))
V.line("Step three, intellectual property. You use what others created. The example: the New York Times against OpenAI, about articles used as training data.",
       r"*Intellectual property*: NYT v. OpenAI (2023)",
       wipe(1), app(2, .03), (.1, hl("s2", dur=1.8)), *note(.3, "using others' works", "NYT v. OpenAI, 2023", 2), (.6, pip("point")))
V.line("Step four, reputation. A scandal, and trust is gone. After Cambridge Analytica, Facebook lost over one hundred billion dollars in market value.",
       r"*Reputation*: Cambridge Analytica (2018)",
       wipe(2), app(3, .03), (.1, hl("s3", dur=1.8)), *note(.25, "trust is gone", "over USD 100 billion lost", 3), (.75, pip("wow")))
V.line("Step five, strategic risk. A new law changes how a whole business earns its money. The examples are the GDPR and the Digital Markets Act.",
       r"*Strategic*: GDPR (2018), DMA (2022)",
       wipe(3), app(4, .03), (.1, hl("s4", dur=1.8)), *note(.3, "the whole model changes", "GDPR 2018, DMA 2022", 4), (.8, pip("write")), gap=1)

V.line("Now you. Case one: the app and its supplier argue about who may use the customer data. A fight about an agreement. So: contract.",
       r"Who may use the data? *Contractual risk*",
       (0, clear(*[f"s{i}" for i in range(5)])), (.12, tx("c1", "app and supplier argue", 480, 330, 62)), (.2, tx("c1b", "about the customer data", 480, 420, 62)), (.7, ic("app", "smartphone", SX[1] + 150, SY[1] - 62, 100, "cyan", over=True)), (.72, hl("s1", dur=2)), (.8, pip("nod")),
       head=("The example", "Put the cases on the stairs"))
V.line("Case two: the news report a data scandal, and thousands of users delete the app. Nobody has paid a fine yet. Trust is gone: reputation.",
       r"Users leave after a scandal: *reputation risk*",
       (0, rm("c1", "c1b")), (.08, tx("c2", "scandal in the news,", 480, 330, 62)), (.25, tx("c2b", "users delete the app", 480, 420, 62)), (.8, move("app", x=SX[3] + 150, y=SY[3] - 62)), (.86, hl("s3", dur=2)), (.5, pip("worried")))
V.line("Case three: a new EU law forbids exactly the way the app earns its money. That's not only a fine. The whole model must change: strategic risk.",
       r"The way of earning money is forbidden: *strategic risk*",
       (0, rm("c2", "c2b")), (.08, tx("c3", "a new law forbids", 480, 330, 62)), (.25, tx("c3b", "how the app earns money", 480, 420, 62)), (.75, move("app", x=SX[4] + 150, y=SY[4] - 62)), (.82, hl("s4", dur=2)), (.85, pip("nod")), gap=1)

V.line("And does law only cost money? No. It's also the floor you build on. It says what you own, it makes contracts work, it gives you courts, and it keeps markets open.",
       r"Law is *infrastructure*: property, contracts, courts, markets",
       (0, clear()), (.05, tx("w", "“Law only costs money.”", 860, 330, 80)), (.2, cross("w")), (.5, ic("a", "key-round", 330, 590, 190, 0, "property")), (.62, ic("b", "handshake", 750, 590, 190, 1, "contracts")), (.76, ic("c", "gavel", 1170, 590, 190, 2, "courts")), (.88, ic("d", "store", 1590, 570, 190, 3, "open markets")), (.4, pip("point")),
       head=("Watch out", "Law isn't only a cost", 4))
V.line("Big customers check how you handle data before they sign. If your answers are good, you win the deal. So compliance can be an advantage.",
       r"Good compliance *wins customers*",
       (0, clear()), (.05, ic("k", "building-2", 420, 470, 230, 0, "big customer")), (.2, ic("q", "clipboard-list", 960, 470, 220, "yellow", "questions")), (.5, yes("y", 960, 770, 120)), (.68, ic("h", "handshake", 1500, 470, 230, 3, "deal")), (.8, pip("cheer")), gap=.9)
V.line("So for every case ask: what's lost here? Money for a broken rule, a contract, an idea, a good name, or the whole business? That's your step.",
       r"*What is lost here?* That's your step",
       (0, clear()), *[step(i, .02 + .02*i) for i in range(5)], (.25, hl("s0", dur=1)), (.42, hl("s1", dur=1)), (.5, hl("s2", dur=1)), (.6, hl("s3", dur=1)), (.7, hl("s4", dur=1.4)), (.1, tx("q", "What is lost?", 480, 370, 90, "yellow")), (.88, pip("cheer")),
       head=("Remember", "Ask what is lost", 3))
V.notes(understand="Legal risk is more than a fine. It goes from a broken rule up to a law that changes your whole business.",
        remember=["Five levels: compliance, contractual, intellectual property, reputation, strategic.", "Examples from the slides: PDPL up to 5% of revenue; ownership of customer data; NYT v. OpenAI; Cambridge Analytica; GDPR and DMA.", "Law is infrastructure for innovation: property, contracts, dispute resolution, open markets."],
        trap="Calling every problem compliance risk because a law is somewhere in it. Ask what the company loses.",
        check=("A music app uses songs without asking the artists. At the same time, its contract with a radio station doesn't say who may keep the listeners' data. Which two risks?", "Songs without permission: **intellectual property risk**. Nothing in the contract about the data: **contractual risk**."))
V.save()
