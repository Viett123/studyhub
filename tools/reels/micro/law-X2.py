from dsl import *
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=64, c="ink", al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, color=c, align=al, **k)
bx = lambda id, v, x, y, w, h=110, c=0, s=54, **k: add(id, "box", x=x, y=y, w=w, h=h, value=v, color=c, size=s, **k)
yes = lambda id, x, y, s=90: add(id, "mark", kind="yes", x=x, y=y, size=s)
no = lambda id, x, y, s=90: add(id, "mark", kind="no", x=x, y=y, size=s)
ar = lambda id, a, b, c="dim", **k: add(id, "arrow", **{"from": a, "to": b}, color=c, width=8, **k)
V = Video("law-X2", topic="X2", title="Beating the multiple choice", next="Next: practise with the class quiz", poster=8)
OP = ["A   Yes, because users accepted the privacy policy.", "B   No, because messages are not personal data.", "C   No, because in principle they are no longer needed.", "D   Yes, because a firm may always improve its service."]
Y = [280, 415, 550, 685]
cards = lambda t, dt, blank=False: [(t + dt*i, bx(f"o{i}", OP[i][0] + "   ?" if blank else OP[i], 130, Y[i], 1440, 118, "dim" if blank else 0, 50)) for i in range(4)]

V.line("A dating app keeps the private messages of people who deleted their account. The reason it gives: to improve the service. Is that lawful?",
       r"Messages kept *after the account is deleted*",
       (0, ic("a", "heart", 380, 440, 230, 4, "dating app")), (.02, pip("wave")), (.2, ic("m", "messages-square", 960, 440, 230, 0, "private messages")), (.4, ic("u", "user-x", 1500, 440, 230, "dim", "account deleted")), (.65, tx("r", "“to improve the service”", 800, 780, 72, "yellow")), (.92, pip("think")),
       head=("The question", "Four options, all sound right"))
V.line("Here are the four options. Two say yes, two say no. And every one sounds like law. No wonder: the wrong ones are made to sound right.",
       r"Wrong options are *made to sound right*",
       (0, clear()), *cards(.05, .12), (.5, set_("o0", color=3)), (.52, set_("o3", color=3)), (.56, set_("o1", color=4)), (.58, set_("o2", color=4)), (.8, pip("worried")), gap=.8)

V.line("So cover them. If you read the options first, they think for you. Decide the rule yourself, and only then look.",
       r"First decide *the rule*, then read the options",
       (0, clear()), *cards(.05, .04, True), (.55, ic("e", "eye-off", 1700, 420, 170, "yellow")), (.6, pip("nod")),
       head=("The idea", "Cover the options first"))

V.line("The routine has four steps. Read the last line. Mark the clue words. Answer in your head. Then cross out the traps.",
       r"Last line, clue words, *your answer*, then the traps",
       (0, clear()), (.2, tx("a", "1.  read the last line", 330, 360, 78, "ink", "left")), (.38, tx("b", "2.  mark the clue words", 330, 490, 78, "ink", "left")), (.56, tx("c", "3.  answer in your head", 330, 620, 78, "yellow", "left")), (.78, tx("d", "4.  cross out the traps", 330, 750, 78, "ink", "left")), (.4, pip("write")),
       head=("The method", "Four steps, every time"), gap=.9)

V.line("Our question. The last line: is it lawful, yes or no? The clue words: deleted account, keeps the messages. So this is about time.",
       r"Clue words: *deleted account*, *keeps*",
       (0, clear()), (.15, bx("l", "lawful? yes or no", 530, 270, 760, 120, "yellow", 62)), (.42, bx("k1", "deleted account", 250, 470, 620, 120, 0, 62)), (.56, bx("k2", "keeps the messages", 930, 470, 700, 120, 0, 62)), (.82, ic("cl", "clock", 900, 730, 180, 4)), (.85, pip("nod")),
       head=("The example", "Now do it for real"))
V.line("Your own answer: not longer than necessary. That's storage limitation, Article five, one, e. So: no. Now open the options.",
       r"In your head: *no*, storage limitation, Art. 5(1)(e)",
       (.1, rm("cl")), (.12, tx("s", "no: storage limitation, Art. 5(1)(e)", 930, 760, 76, "yellow")), (.4, hl("s", dur=1.8)), (.5, pip("write")))
V.line("Option A. Yes, because users accepted the privacy policy. That's an excuse. A privacy policy isn't a legal basis. Out.",
       r"A: an *excuse*, a policy is no legal basis",
       (0, clear()), *cards(.0, .01), (.08, hl("o0", dur=2.4)), (.85, cross("o0")), (.88, set_("o0", fade=.35)), (.6, pip("point")))
V.line("Option D. Yes, because a firm may always improve its service. Hear that word? Always. Law has conditions and exceptions, so sweeping words are nearly always wrong. Out.",
       r"D: *“always”*, an absolute word",
       (.05, hl("o3", dur=2.6)), (.4, ic("sp", "megaphone", 1700, 695, 120, 4)), (.65, hl("o3", dur=1.4)), (.87, rm("sp")), (.88, cross("o3")), (.92, set_("o3", fade=.35)), (.45, pip("wow")), gap=.8)
V.line("Two options say no. Your answer is no as well. So take the first one and move on? Stop. Compare the reasons.",
       r"Two times “No”: *compare the reasons*",
       (.05, hl("o1", dur=2)), (.08, hl("o2", dur=2)), (.6, set_("o1", color="yellow")), (.65, set_("o2", color="yellow")), (.7, pip("think")),
       head=("Watch out", "Right answer, wrong reason", 4))
V.line("Option B: messages aren't personal data. That's false. A message leads to the person who wrote it. The no is right, but the reason is wrong. Out.",
       r"B: right “No”, *false reason*",
       (.05, hl("o1", dur=2.4)), (.8, cross("o1")), (.84, set_("o1", fade=.35)), (.5, pip("worried")))
V.line("Option C stays. Right answer, right reason. Look at the wording: in principle. Careful words usually win against sweeping ones.",
       r"C: right answer, *right reason*, careful words",
       (.05, set_("o2", color=3)), (.08, hl("o2", dur=2.4)), (.3, yes("ok", 1690, 609, 130)), (.5, pip("cheer")), gap=1)
V.line("One more thing. Read the question line twice. A small word like not, least or except turns everything around.",
       r"*not, least, except*: read the line twice",
       (0, clear()), *[(.5 + .1*i, bx(f"w{i}", w, 210 + 510*i, 460, 460, 160, 4, 84)) for i, w in enumerate(["not", "least", "except"])], (.25, ic("e", "glasses", 960, 330, 150, "yellow")), (.75, ic("r", "refresh-cw", 960, 750, 130, "dim")), (.6, pip("point")))

V.line("So: cover the options, name the rule, cross out the traps, and between two equal answers choose the true reason.",
       r"Cover, *name the rule*, cross out, compare the reasons",
       (0, clear()), (.03, ic("e", "eye-off", 350, 500, 270, "yellow")), (.08, tx("a", "cover the options", 700, 370, 80, "ink", "left")), (.28, tx("b", "name the rule", 700, 500, 80, "ink", "left")), (.45, tx("c", "cross out the traps", 700, 630, 80, "ink", "left")), (.7, tx("d", "compare the reasons", 700, 760, 80, 3, "left")), (.85, pip("cheer")),
       head=("Remember", "The rule comes first", 3))
V.notes(understand="Three of the four options are built to tempt you. Someone who already knows the rule only has to find it. Someone who doesn't gets chosen by the options.",
        remember=["Routine: last line, clue words, own answer with the article, cross out traps.", "Trap words: always, never, only, all. Trap reasons: “accepted the policy”, “already online”, “not personal data”.", "Two options with the same yes or no: only one gives a true reason."],
        trap="Taking the first option with the right yes or no, without checking its reason.",
        check=("A library puts its members' reading lists online. Is this lawful? (a) No, because reading lists are not personal data. (b) Yes, because the members use the library voluntarily. (c) No, because publishing them is not necessary to lend books. (d) Yes, because public libraries may always inform the public. Name each trap.", "**(c)** is right: not necessary for the purpose, Art. 5(1)(c). (a) right “no”, but a false fact. (b) is an excuse, using a library is no permission to publish. (d) has the absolute word “always”."))
V.save()
