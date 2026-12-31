from dsl import *
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=64, c="ink", al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, color=c, align=al, **k)
bx = lambda id, v, x, y, w, h=110, c=0, s=54, **k: add(id, "box", x=x, y=y, w=w, h=h, value=v, color=c, size=s, **k)
yes = lambda id, x, y, s=90: add(id, "mark", kind="yes", x=x, y=y, size=s)
no = lambda id, x, y, s=90: add(id, "mark", kind="no", x=x, y=y, size=s)
ar = lambda id, a, b, c="dim", **k: add(id, "arrow", **{"from": a, "to": b}, color=c, width=8, **k)
V = Video("law-X1", topic="X1", title="Four sentences that bring the points", next="Next: beating the multiple choice", poster=10)
ROWS = [["Step", "Your sentence"], ["Issue", "Are screenshots every 5 minutes lawful?"], ["Rule", "Art. 5(1)(c), Art. 6(1)(f)"], ["Apply", "private messages, milder way exists"], ["Conclusion", "likely violates minimisation"]]
sheet = lambda n: add("t", "table", rows=ROWS, x=130, y=300, size=54, rowh=112, colw=[380, 1100], n=n)
V.line("One case, two answers. A boss uses software that takes a picture of every employee's screen, every five minutes.",
       r"A picture of your screen, *every 5 minutes*",
       (0, pip("wave")), (.05, ic("m", "monitor", 960, 370, 200, 4, "a picture every 5 min")), (.45, ic("ca", "camera", 1400, 370, 170, "yellow")), (.6, hl("m", dur=1.4)), (.72, hl("ca", dur=1.2)),
       head=("The question", "Which answer wins?"))
V.line("Student one writes: that's illegal, it's spying! Student two writes four sentences. Who gets more points?",
       r"Same case, two answers. *Who gets more points?*",
       (.05, bx("a", "“Illegal! It's spying!”", 180, 640, 680, 170, 2, 58)), (.5, bx("b", "four sentences", 930, 640, 680, 170, 3, 58)), (.8, pip("think")))
V.line("Student one is probably right. But look for the article. There's none. Look for the facts. None. So it's only an opinion. Nobody can see how you got there.",
       r"No *article*, no *facts*",
       (0, clear()), (.02, bx("a", "“Illegal! It's spying!”", 180, 330, 760, 170, 2, 64)), (.28, tx("q1", "article?", 330, 660, 80, "ink", "left")), (.38, no("n1", 760, 635, 100)), (.52, tx("q2", "facts?", 960, 660, 80, "ink", "left")), (.62, no("n2", 1330, 635, 100)), (.7, pip("worried")), gap=.8)

V.line("It's like maths. The result alone isn't enough, you have to show the way. In law, the way has four steps: issue, rule, apply, conclusion.",
       r"*Issue, rule, apply, conclusion*",
       (0, clear()), *[(.5 + .11*i, bx(f"s{i}", n, 150 + 405*i, 460, 350, 150, [0, 1, 2, 3][i], 58)) for i, n in enumerate(["issue", "rule", "apply", "conclusion"])], *[(.6 + .11*i, ar(f"r{i}", [505 + 405*i, 535], [550 + 405*i, 535])) for i in range(3)], (.3, tx("w", "show the way", 960, 360, 84, "yellow")), (.75, pip("point")),
       head=("The idea", "Show the way, not only the result"))
V.line("Issue: which legal question is this? Rule: which article answers it?",
       r"*Issue*: the question. *Rule*: the article",
       (.03, hl("s0", dur=1.6)), (.15, tx("a0", "which question?", 325, 700, 48)), (.55, hl("s1", dur=1.6)), (.65, tx("a1", "which article?", 730, 700, 48)),
       head=("The method", "Four steps, four questions"))
V.line("Apply: what do the facts of the case say about this rule? Conclusion: what's the result, and what should they do now?",
       r"*Apply*: the facts. *Conclusion*: result and advice",
       (.03, hl("s2", dur=1.6)), (.15, tx("a2", "which facts?", 1135, 700, 48)), (.55, hl("s3", dur=1.6)), (.7, tx("a3", "result + advice", 1540, 700, 48)), (.8, pip("nod")), gap=.9)

V.line("Now fill the answer sheet for the screenshots. Issue. Turn the case into one question: may a boss take a picture of the screens every five minutes?",
       r"*Issue*: one clear question",
       (0, clear()), (.08, sheet(1)), (.4, set_("t", n=2)), (.6, hl("t", row=1, dur=2)), (.5, pip("write")),
       head=("The example", "Fill the answer sheet"))
V.line("Rule. Article five, one, c: only data that are necessary. And Article six, one, f: a legitimate interest, weighed against the interests of the employees.",
       r"*Rule*: Art. 5(1)(c) and Art. 6(1)(f)",
       (.03, set_("t", n=3)), (.15, hl("t", row=2, dur=2)), (.6, ic("sc", "scale", 1700, 440, 170, "yellow")), (.7, pip("nod")))
V.line("What about consent? Leave it. Employees can rarely say no to their boss, so it's rarely free.",
       r"Consent? At work it's *rarely free*",
       (.05, tx("c", "consent?", 1728, 680, 46, "dim")), (.3, cross("c")), (.5, pip("point")))
V.line("Apply. Here you use the facts. One picture every five minutes, that's twelve an hour. They catch private messages too. And there's a milder way: a simple list of tasks.",
       r"*Apply*: far more than needed, and a milder way exists",
       (0, rm("c")), (.03, set_("t", n=4)), (.2, hl("t", row=3, dur=2.4)), (.36, tx("tw", "12 / hour", 1728, 680, 46, 4)), (.55, pip("worried")), (.8, pip("nod")))
V.line("Conclusion. The software likely violates data minimisation, and the interests of the employees weigh more. Advice: only targeted checks, and tell people openly.",
       r"*Conclusion*: likely violates Art. 5(1)(c), plus advice",
       (0, rm("tw")), (.03, set_("t", n=5)), (.2, hl("t", row=4, dur=2.4)), (.65, pip("write")), gap=1)

V.line("Two holes lose points. Hole one: the conclusion stands there without an article. Hole two: the article is there, but the facts of the case never appear.",
       r"No article, or no facts: *points are lost*",
       (0, clear()), (.18, bx("x1", "conclusion", 250, 340, 520, 130, 3, 60)), (.32, tx("y1", "without an article", 860, 425, 76, "ink", "left")), (.4, no("n1", 1590, 405, 100)), (.55, bx("x2", "article", 250, 580, 520, 130, 1, 60)), (.75, tx("y2", "without the facts", 860, 665, 76, "ink", "left")), (.85, no("n2", 1590, 645, 100)), (.5, pip("worried")),
       head=("Watch out", "Two holes in the answer", 4))
V.line("So write four short sentences, even when you're tired. What's the question? Which article? Which facts? What's the result?",
       r"Four short sentences: *question, article, facts, result*",
       (0, clear()), (.02, ic("p", "file-pen-line", 380, 520, 330, "cyan")), (.3, tx("a", "1.  Issue: the question", 760, 370, 72, "ink", "left")), (.4, tx("b", "2.  Rule: the article", 760, 490, 72, "yellow", "left")), (.48, tx("c", "3.  Apply: the facts", 760, 610, 72, "yellow", "left")), (.56, tx("d", "4.  Conclusion: the result", 760, 730, 72, "ink", "left")), (.85, pip("cheer")),
       head=("Remember", "Four sentences", 3))
V.notes(understand="A written answer shows the way from the question to the result. The article and the facts in the middle are what makes it an answer in law and not an opinion.",
        remember=["Issue, rule, apply, conclusion.", "Rule = article number. Apply = facts from the case, one by one.", "End with the result and what the organisation should do."],
        trap="Writing only the conclusion, or quoting the article without using the facts.",
        check=("Four steps, one sentence each: a kindergarten puts photos of the children, with full names, on its public website to inform the parents.", "**Issue:** may it publish names and photos of children for everybody? **Rule:** only data that are necessary, Art. 5(1)(c), and a legal basis under Art. 6(1). **Apply:** the parents can be informed without showing children to the whole internet, for example in a protected parents' area. **Conclusion:** it likely violates data minimisation; use the protected area."))
V.save()
