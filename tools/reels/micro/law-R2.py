from dsl import *
V = Video("law-R2", topic="R2", title="Purpose limitation", next="Next: only the data you need", poster=5)
ic = lambda id, n, x, y, s=170, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)

V.line("You order a pizza and give your phone number, so the driver can find you. Next week a gym texts you an offer. You never gave that gym your number. Is this allowed?",
       r"Your number was *for the pizza*. Now a gym texts you",
       (0, ic("you", "user", 330, 470, 180, "cyan", "you")), (.06, ic("piz", "pizza", 960, 470, 190, 2, "pizza shop")), (.18, add("num", "box", x=400, y=640, w=250, h=90, value="phone number", size=36, color="yellow")), (.24, move("num", x=835, y=640)), (.45, ic("gym", "dumbbell", 1580, 470, 180, 4, "gym")), (.58, move("num", x=1455, y=640)), (.02, pip("wave")), (.88, pip("think")),
       head=("The question", "Who may use your number?"))
V.line("The shop says: we collected the number legally, so now it's ours. That sounds logical. But it's wrong.",
       r"“Collected legally, so it's ours.” *Wrong*",
       (0, clear()), (.02, ic("piz", "pizza", 420, 500, 190, 2, "pizza shop")), (.1, add("say", "text", text="“We collected it legally.", x=700, y=450, size=68)), (.32, add("say2", "text", text="Now it's ours.”", x=700, y=550, size=68)), (.8, cross("say2")), (.82, pip("worried")), gap=.8)

V.line("Think of data as a parcel with a label. The label says what the data are for. That's the purpose. Here it says: delivery.",
       r"Data carry a label: the *purpose*",
       (0, clear()), (.08, ic("par", "package", 620, 540, 330, "cyan")), (.25, add("lab", "box", x=880, y=480, w=460, h=120, value="for: delivery", size=60, color="yellow")), (.3, pip("point", look=[1100, 540])), (.85, hl("lab", dur=1.6)),
       head=("The idea", "Every parcel has a label"))
V.line("Whoever holds the parcel is bound by its label. You can't open it later and use it for something else, just because it's in your house.",
       r"The label *stays on*, whoever holds the data",
       (.1, move("par", x=520, y=540)), (.55, add("ads", "box", x=880, y=650, w=460, h=120, value="for: gym ads", size=60, color=4)), (.8, cross("ads")), (.85, pip("nod")))

V.line("The law calls this purpose limitation. Article five, one, b. The purpose must be specified, explicit and legitimate. So: clear, said openly, and lawful. And it's fixed before you collect.",
       r"*Purpose limitation*, Art. 5(1)(b): fixed *before* collection",
       (0, clear()), (.02, add("art", "text", text="Art. 5(1)(b)", x=960, y=330, size=84, align="center", color="yellow")), (.36, add("a", "box", x=180, y=430, w=480, h=130, value="specified", size=62, color=0)), (.42, add("b", "box", x=720, y=430, w=480, h=130, value="explicit", size=62, color=1)), (.48, add("c", "box", x=1260, y=430, w=480, h=130, value="legitimate", size=62, color=3)),
       (.6, add("a2", "text", text="clear", x=420, y=640, size=56, align="center")), (.67, add("b2", "text", text="said openly", x=960, y=640, size=56, align="center")), (.75, add("c2", "text", text="lawful", x=1500, y=640, size=56, align="center")), (.5, pip("write")),
       head=("The rule", "Specified, explicit, legitimate"))
V.line("To improve our services? That's too vague. Nobody can tell what will happen with the data.",
       r"“To improve our services” is *too vague*", (.05, add("v", "text", text="“to improve our services”", x=860, y=800, size=66, align="center")), (.5, cross("v")), (.55, pip("worried")), gap=.8)
V.line("Can the purpose ever change? Yes, through one of three doors. The person agrees to the new purpose. A law allows it. Or the new purpose is compatible with the old one.",
       r"New purpose: *consent*, a *law*, or *compatible*",
       (0, clear()), (.1, ic("d0", "door-open", 960, 330, 130, "yellow", "new purpose")), (.36, ic("d1", "pen-line", 400, 620, 150, 0, "new consent")), (.56, ic("d2", "scale", 960, 620, 150, 1, "a law")), (.76, ic("d3", "link", 1520, 620, 150, 3, "compatible")), (.38, pip("point")), (.95, pip("nod")),
       head=("The method", "Three doors to a new purpose"), gap=.9)
V.line("What does compatible mean? Article six, four gives you five questions. How close is the link? What do people expect? How sensitive are the data? What could happen to them? And are there safeguards?",
       r"Art. 6(4): link, expectations, data, consequences, safeguards",
       (0, clear()), (.1, add("t", "table", rows=[["Art. 6(4)", "Ask"], ["link", "How close are old and new purpose?"], ["context", "What do people expect?"], ["data", "How sensitive are they?"], ["consequences", "What could happen to people?"], ["safeguards", "Codes, encryption?"]], x=250, y=270, size=48, rowh=96, colw=[400, 940], n=1)),
       (.28, set_("t", n=2)), (.42, set_("t", n=3)), (.55, set_("t", n=4)), (.7, set_("t", n=5)), (.85, set_("t", n=6)), (.3, pip("write")), gap=1)

V.line("Now an exam question. A running app records your route and your heart rate, to show you your own statistics. Later it shares them with advertisers. Users aren't told.",
       r"Purpose: *your statistics*. New use: *advertisers*",
       (0, clear()), (.08, ic("run", "smartphone", 380, 480, 200, "cyan", "running app")), (.2, ic("m", "map-pin", 760, 390, 110, 0, "route")), (.28, ic("h", "heart-pulse", 760, 610, 110, 4, "heart rate")), (.4, ic("st", "chart-column", 1130, 480, 170, 3, "your statistics")), (.64, ic("ad", "megaphone", 1560, 480, 170, 4, "advertisers")), (.66, move("m", x=1390, y=330)), (.7, move("h", x=1390, y=690)), (.9, pip("think")),
       head=("The example", "The running app"))
V.line("Try the doors. Did users consent to this? No, they weren't even told. Is there a law that allows it? No.",
       r"Consent? *No.* A law? *No.*",
       (0, clear()), (.02, add("q1", "text", text="new consent?", x=420, y=370, size=76)), (.32, add("x1", "mark", kind="no", x=1180, y=345, size=90)), (.62, add("q2", "text", text="a law?", x=420, y=500, size=76)), (.88, add("x2", "mark", kind="no", x=1180, y=475, size=90)))
V.line("So, compatible? There's no real link to somebody's adverts. Nobody expects it. Heart rate is health data. It could harm people. And there are no safeguards.",
       r"No link, not expected, *health data*, no safeguards",
       (.02, add("q3", "text", text="compatible?", x=420, y=630, size=76)), (.12, add("r1", "text", text="no link", x=560, y=740, size=50, color="dim")), (.35, add("r2", "text", text="not expected", x=860, y=740, size=50, color="dim")), (.46, add("r3", "text", text="health data", x=1270, y=740, size=50, color=4)), (.68, add("r4", "text", text="can harm", x=560, y=830, size=50, color="dim")), (.85, add("r5", "text", text="no safeguards", x=860, y=830, size=50, color="dim")), (.93, add("x3", "mark", kind="no", x=1180, y=605, size=90)), (.95, pip("worried")))
V.line("All three doors stay closed. The app breaks purpose limitation, Article five, one, b. In the exam, name the article and the facts behind it.",
       r"Three doors closed: *violates Art. 5(1)(b)*",
       (0, clear()), (.02, ic("k0", "door-closed", 560, 420, 170, 4, "consent")), (.06, ic("k1", "door-closed", 960, 420, 170, 4, "law")), (.1, ic("k2", "door-closed", 1360, 420, 170, 4, "compatible")), (.38, add("vio", "text", text="violates Art. 5(1)(b)", x=960, y=720, size=92, align="center", color="yellow")), (.8, pip("write")), gap=1)

V.line("Don't fall into the opposite trap. A new purpose isn't always forbidden. Research and statistics count as compatible, but only with safeguards, such as codes instead of names.",
       r"Research and statistics are *compatible*, with safeguards",
       (0, clear()), (.05, add("w", "text", text="“new purpose = always forbidden”", x=900, y=370, size=68, align="center")), (.36, cross("w")), (.45, ic("mi", "microscope", 480, 610, 170, 3, "research")), (.55, ic("ch", "chart-pie", 900, 610, 170, 3, "statistics")), (.72, ic("sh", "shield-check", 1320, 610, 170, 0, "safeguards")), (.4, pip("point")),
       head=("Watch out", "New isn't always forbidden", 4))
V.line("So read the label on the data. New purpose? Look for consent, a law, or a compatible purpose. The pizza shop had none of them, so it can't pass on your number.",
       r"New purpose? *Consent, law, or compatible*",
       (0, clear()), (.02, add("l", "box", x=300, y=290, w=560, h=120, value="for: delivery", size=60, color="yellow")), (.28, add("a", "text", text="1.  new consent", x=330, y=530, size=72)), (.36, add("b", "text", text="2.  a law", x=330, y=650, size=72)), (.42, add("c", "text", text="3.  compatible, Art. 6(4)", x=330, y=770, size=72)), (.62, ic("g", "dumbbell", 1430, 420, 190, 4, "gym")), (.72, add("gx", "mark", kind="no", x=1430, y=690, size=120)), (.9, pip("cheer")),
       head=("Remember", "Read the label first", 3))
V.notes(understand="Data are collected for one named purpose, and that purpose stays attached to them. Using them for something else needs a reason of its own.",
        remember=["Art. 5(1)(b): purposes must be specified, explicit and legitimate, and fixed before collection.", "A new purpose needs new consent, a law, or compatibility under Art. 6(4): link, context, nature of the data, consequences, safeguards.", "Archiving in the public interest, research and statistics count as compatible, with the safeguards of Art. 89(1)."],
        trap="“We collected the data lawfully, so we may use them for anything.” Lawful collection covers only the purpose you named.",
        check=("A hotel took e-mail addresses for bookings. Now it wants to send a newsletter. When is that compliant, and when not?", "A separate, unticked box with a clear explanation and an easy way to unsubscribe: **compliant**, new consent. Simply sending it to every guest: **not compliant**, a new purpose that nobody was asked about."))
V.save()
