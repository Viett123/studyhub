from dsl import *
V = Video("law-E2", topic="E2", title="Compensation: three links", next="Next: fines", poster=1)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

V.line("Hackers put a tax agency's files on the internet. Yours is one of them. So far nobody has stolen a cent. Can you still get money for this? Pip bets: never.",
       r"No money lost. *Still compensation?*",
       (0, ic("a", "landmark", 380, 420, 230, 1, "tax agency")), (.04, ic("h", "hat-glasses", 1430, 420, 200, 4, "hackers")), (.1, ic("f", "file-user", 620, 420, 140, "yellow")), (.18, move("f", x=1200)), (.42, tx("z", "lost: €0", 640, 760, 84, 3)), (.68, tx("q", "money for you?", 1170, 760, 76, "yellow")), (.02, pip("wave")), (.85, pip("nod")),
       head=("The question", "No loss, no money?"))

def chain(f, t=("breach", "damage", "cause")):
    return [(f[i], add(f"c{i}", "shape", kind="ellipse", x=430 + 430*i, y=430, rx=250, ry=130, fill=.1, color=[4, 2, 0][i], over=True)) for i in range(3)] + [(f[i] + .02, tx(f"n{i}", t[i], 430 + 430*i, 450, 62, [4, 2, 0][i], over=True)) for i in range(3)]
V.line("Compensation hangs on a chain with three links. There was a breach of the GDPR. You suffered damage. And the breach caused that damage. If one link is missing, you get nothing.",
       r"*Breach + damage + cause*, Art. 82",
       (0, clear()), *chain([.25, .45, .62]), (.8, tx("m", "one missing = €0", 860, 740, 76, 4)), (.82, pip("worried")), (.3, pip("point")),
       head=("The idea", "A chain with three links"), gap=.9)
V.line("That's Article eighty-two and the case Austrian Post. Damage can be two things. Material damage is money: a lost job, a stolen payment.",
       r"*Material* damage: money",
       (0, clear()), (.1, tx("t", "Art. 82(1), C-300/21", 900, 290, 64, "yellow")), (.55, ic("m", "wallet", 480, 490, 230, 3, "material")), (.72, tx("m1", "lost job, stolen payment", 480, 780, 54)), (.4, pip("write")),
       head=("The rule", "Two kinds of damage"))
V.line("Non-material damage is what you feel: distress, embarrassment, lost control over your data. How big must it be? There's no minimum. But it must be real, and you must prove it.",
       r"*Non-material*: no minimum, but *real and proven*",
       (.02, ic("n", "heart-crack", 1300, 490, 230, 2, "non-material")), (.22, tx("n1", "distress, lost control", 1300, 780, 54)), (.66, tx("k", "no minimum, but proven", 900, 875, 60, "yellow")), (.7, pip("nod")), gap=1)

V.line("Back to your tax file. Link one: a breach. After a hack the agency must prove that its security was good enough. Let's say it can't.",
       r"Link 1: the agency must *prove* its security was appropriate",
       (0, clear()), *chain([.02, .03, .04]), (.05, ic("a", "landmark", 300, 720, 170, 1)), (.45, ic("s", "shield-off", 560, 720, 150, 4)), (.85, set_("c0", color=3)), (.86, set_("n0", text="breach", color=3)), (.88, pip("nod")),
       head=("The example", "The hacked tax agency"))
V.line("Link two: damage. You lost no money, but you're afraid that somebody uses your identity. Can fear be damage?",
       r"No money lost, but *fear*",
       (.2, ic("w", "wallet", 900, 720, 120, "dim")), (.6, ic("fe", "ghost", 1140, 720, 150, 2)), (.85, pip("think")))
V.line("Yes, if it's well-founded. Your data are in the hands of criminals. That's more than a bad feeling.",
       r"*Well-founded fear* can be damage, C-340/21",
       (.1, set_("c1", color=3)), (.12, set_("n1", text="damage", color=3)), (.25, tx("wf", "well-founded", 1420, 740, 58, 3)), (.5, hl("fe", dur=1.6)), (.6, pip("nod")), gap=.8)
V.line("Link three: the cause. You're afraid because of this leak, and not because of something else. So compensation is possible. Pip loses his bet.",
       r"All three links: *compensation is possible*",
       (.4, set_("c2", color=3)), (.42, set_("n2", text="cause", color=3)), (.62, tx("ok", "compensation possible", 860, 875, 66, 3)), (.8, pip("wow")), gap=1)

V.line("Now a firm that kept a customer's data much too long. He noticed nothing and suffered nothing. The middle link is missing. No damage, no compensation. The authority can still fine the firm.",
       r"*No damage, no compensation*. A fine is still possible",
       (0, clear()), *chain([.02, .03, .04]), (.1, ic("cl", "calendar-clock", 430, 700, 160, 4)), (.44, set_("c1", color="dim")), (.45, cross("n1")), (.65, tx("z", "€0", 860, 730, 100, 4)), (.86, tx("fi", "fine: possible", 1290, 730, 62, "yellow")), (.5, pip("worried")),
       head=("Watch out", "Not every breach pays", 4), gap=.8)
V.line("But they did it on purpose! So the court doubles the sum? No. Compensation repairs your damage. It doesn't punish. Punishing is the job of the fine.",
       r"It *repairs*, it doesn't punish: C-741/21",
       (0, clear()), (.05, tx("p", "“on purpose, so double!”", 900, 330, 76, 4)), (.38, cross("p")), (.4, pip("worried")), (.5, ic("r", "bandage", 520, 570, 230, 3, "compensation repairs")), (.8, ic("g", "gavel", 1260, 570, 230, 2, "a fine punishes")), gap=.9)
V.line("Who pays? The controller. A processor pays only if it broke its own duties or ignored its instructions.",
       r"*Controller* pays, the processor only for *its own* breach",
       (0, clear()), (.12, ic("c", "building-2", 400, 430, 220, 0, "controller")), (.32, ic("pr", "server-cog", 900, 430, 200, 1, "processor")), (.6, tx("p1", "own duty broken?", 900, 700, 56, 1)), (.82, tx("p2", "instructions ignored?", 900, 780, 56, 1)), (.5, pip("point")),
       head=("The method", "Who has to pay?"))
V.line("If several are responsible, you can ask one of them for everything. They share it later.",
       r"Several: each owes the *whole* sum, Art. 82(4)",
       (.05, ic("y", "user", 1430, 430, 200, "cyan", "you")), (.45, bx("e", "100%", 640, 430, 190, 100, 56, 3)), (.55, move("e", x=1100)), (.85, pip("nod")))
V.line("In the exam, test the three links one by one. Breach, damage, cause. The damage may be small, but it must be real. And never write that the money punishes.",
       r"*Breach, damage, cause*. Small is enough, real is a must",
       (0, clear()), *chain([.3, .38, .46]), (.62, tx("a", "small: okay", 560, 720, 72, 3)), (.72, tx("b", "not real: €0", 1160, 720, 72, 4)), (.02, ic("k", "link", 860, 720, 110, "dim")), (.88, pip("cheer")),
       head=("Remember", "Test every link", 3))
V.notes(understand="Compensation repairs what a breach did to a person. So there must be a breach, a damage that really happened, and a connection between the two.",
        remember=["Art. 82(1), C-300/21: infringement + damage (material or non-material) + causal link. No minimum, but the damage must be proven.", "C-340/21: a well-founded fear of misuse can be damage. The controller must prove that its security was appropriate.", "C-741/21: compensation repairs, it doesn't punish. Art. 82(4): each responsible party owes the whole sum."],
        trap="“They broke the GDPR, so I get money.” A breach alone is not enough: no damage, no compensation.",
        check=("A mailing firm sends newsletters exactly as a shop told it. The shop had no consent. A customer can prove damage. Who must pay?", "The **shop**, as controller: the missing basis is its responsibility, **Art. 82(2)**. The mailing firm followed its instructions and its own duties, so it isn't liable."))
V.save()
