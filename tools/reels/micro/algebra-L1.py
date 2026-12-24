from dsl import *
V = Video("algebra-L1", topic="L1", title="Statements and logic", next="Next: not, and, or", poster=9)
def cell(r, c, v): return set_("t", cell=[r, c], val=v)

# ---- hook
V.line("In code you write: if the wifi is on, load the page. The computer needs one thing from that sentence. Is it true, or false?",
       r"The computer needs one thing from the sentence: *true* or *false*?",
       (.08, add("s", "box", x=170, y=430, w=720, h=190, value="The wifi is on", size=68, color="cyan")), (.05, pip("wave")),
       (.78, add("aT", "arrow", **{"from": [910, 490], "to": [1170, 390]}, color=3, width=8)), (.8, add("T", "box", x=1190, y=300, w=300, h=150, value="true", size=68, color=3)),
       (.92, add("aF", "arrow", **{"from": [910, 560], "to": [1170, 660]}, color=4, width=8)), (.94, add("F", "box", x=1190, y=590, w=300, h=150, value="false", size=68, color=4)),
       head=("The question", "What can a computer check?"))
V.line("Now try: what time is it? That isn't true. It isn't false either. The computer is stuck.",
       r"Not true, not false: the computer is *stuck*.",
       (.12, set_("s", value="What time is it?")), (.55, rm("aT")), (.55, set_("T", fade=.2)), (.72, rm("aF")), (.72, set_("F", fade=.2)), (.85, pip("worried", say="?")), gap=.8)
V.line("So logic only uses sentences that are true or false, never both. We call them statements, or propositions.",
       r"*Statement* (proposition): true or false, *never both*.",
       (.2, set_("s", value="The wifi is on")), (.35, set_("T", fade=1)), (.42, set_("F", fade=1)),
       (.35, add("aT", "arrow", **{"from": [910, 490], "to": [1170, 390]}, color=3, width=8)), (.42, add("aF", "arrow", **{"from": [910, 560], "to": [1170, 660]}, color=4, width=8)),
       (.75, hl("s", dur=2.5)), gap=.9)

# ---- the test
V.line("Here's a test. Read the sentence, then ask: is that true? You need a clear yes or no.",
       r"The test: ask *“is that true?”*",
       (0, clear()), (.3, add("t", "table", rows=[["sentence", "is that true?", "statement?"], ["$1+1=5$", "", ""], ["Close the door!", "", ""], ["Nam can pass Algebra", "", ""], ["$x+1=5$", "", ""]],
                         n=1, x=190, y=260, colw=[640, 460, 360], rowh=112, size=52, vline=[1, 2])), (.6, hl("t", col=1, dur=2.5)), (.4, pip("point", look=[900, 320])),
       head=("The idea", "Ask: is that true?"))
V.line("One plus one equals five. Is that true? No, it's false. But false is a clear answer. So this is a statement.",
       r"*False* is a clear answer too, so it *is* a statement.",
       (.02, set_("t", n=2)), (.45, cell(1, 1, "no, false")), (.92, cell(1, 2, "yes")), (.94, set_("t", mark=[[1, 2]], color=3)), (.95, pip("nod")))
V.line("Close the door! You can obey that, but an order can't be true. Not a statement.",
       r"Orders and questions: *no* true or false.",
       (.02, set_("t", n=3)), (.6, cell(2, 1, "an order")), (.85, cell(2, 2, "no")), (.87, set_("t", mark=[[2, 2]], color=4)))
V.line("Nam can pass Algebra. Maybe we don't know yet. But it is either true or false, so it counts.",
       r"We may not *know* the value. It still *has* one.",
       (.02, set_("t", n=4)), (.4, cell(3, 1, "true or false")), (.88, cell(3, 2, "yes")), (.9, set_("t", mark=[[3, 2]], color=3)))
V.line("Now the sneaky one. X plus one equals five. For x equals four it's true. For x equals seven it's false.",
       r"$x=4$: true. $x=7$: false.",
       (.12, set_("t", n=5)), (.15, pip("think")), (.5, cell(4, 1, "$x=4$: true")), (.85, cell(4, 1, "$x=7$: false")))
V.line("It depends on x. So it's not a statement, until somebody tells us x.",
       r"It *depends on* $x$: not a statement yet.",
       (.1, cell(4, 1, "it depends")), (.5, cell(4, 2, "no")), (.52, set_("t", mark=[[4, 2]], color=4)), (.8, pip("nod")), gap=1)

# ---- names
V.line("Whole sentences are slow to write. So every statement gets a letter. p means: it is raining. q means: the match is cancelled.",
       r"Give each statement a *letter*: $p$, $q$.",
       (0, clear()), (.02, add("ip", "icon", name="cloud-rain", x=360, y=400, size=190, color=0)), (.02, add("iq", "icon", name="trophy", x=360, y=660, size=170, color=2)),
       (.55, add("p", "text", text="$p$ = it is raining", x=560, y=420, size=72)), (.8, add("q", "text", text="$q$ = the match is cancelled", x=560, y=680, size=72)),
       head=("The names", "One letter per statement"))
V.line("Then, if it is raining, the match is cancelled, shrinks to this. p, arrow, q. The arrow says: if, then.",
       r"“If $p$, then $q$” is written *$p\to q$*.",
       (.05, clear()), (.08, add("w", "text", text="If it is raining, then the match is cancelled.", x=960, y=430, size=68, align="center")),
       (.55, add("f", "tex", tex=r"p\;\to\;q", x=960, y=660, size=150, align="center")), (.85, hl("f")), (.9, pip("nod")), gap=.9)

# ---- exam example
V.line("Now a real exam sentence. To get good grades, it is sufficient to study. First, name the pieces: s for study, g for good grades.",
       r"Step 1: *name the pieces*.",
       (0, clear()), (.12, add("a1", "text", text="To get good grades it is *sufficient* to study.", x=150, y=330, size=64)),
       (.6, add("n1", "text", text="$s$ = you study", x=150, y=480, size=64, color="yellow")), (.82, add("n2", "text", text="$g$ = good grades", x=660, y=480, size=64, color="yellow")), (.3, pip("write")),
       head=("Exam question", "From words to symbols"))
V.line("Sufficient means: enough. Studying is enough. So, if you study, then you get good grades.",
       r"*Sufficient* = enough: *$s\to g$*",
       (.05, hl("a1", dur=2)), (.6, add("f1", "tex", tex=r"s\to g", x=960, y=700, size=150, align="center", color=3)), (.65, hl("n1")), (.8, hl("n2")), (.9, pip("nod")), gap=.9)
V.line("Next sentence. To get a good job, call it j, it is necessary to get good grades. Necessary means: without grades, no job.",
       r"*Necessary*: without good grades, no good job.",
       (0, rm("a1", "f1")), (.05, add("a2", "text", text="To get a good job it is *necessary* to get good grades.", x=150, y=330, size=60)), (.3, add("n3", "text", text="$j$ = good job", x=1250, y=480, size=64, color="yellow")), (.7, hl("a2", dur=2.5)))
V.line("So which way does the arrow go? Picture somebody who has the good job. Then they must have the grades. If j, then g.",
       r"Has the job? Then they must have the grades: *$j\to g$*",
       (.05, pip("think")), (.3, add("man", "icon", name="briefcase", x=250, y=700, size=190, color=2)), (.6, add("ar", "arrow", **{"from": [385, 700], "to": [610, 700]}, color="cyan", width=8)), (.65, add("cap", "icon", name="graduation-cap", x=750, y=700, size=210, color=3)),
       (.88, add("f2", "tex", tex=r"j\to g", x=1080, y=745, size=150, color=3)), (.95, pip("nod")), gap=1)

# ---- trap + takeaway
V.line("The trap is to flip that arrow. If g, then j says: grades alone are enough for the job. Nobody promised that.",
       r"The trap: $g\to j$ says grades are *enough*. Nobody promised that.",
       (0, clear()), (.05, add("nec", "text", text="$g$ is *necessary* for $j$", x=960, y=340, size=68, align="center")), (.2, add("bad", "tex", tex=r"g\to j", x=580, y=580, size=140, align="center")), (.4, pip("worried")), (.75, cross("bad")),
       (.88, add("good", "tex", tex=r"j\to g", x=1340, y=580, size=140, align="center", color=3)),
       head=("Watch out", "The arrow has a direction", 4), gap=.9)
V.line("So remember. A statement is true or false, never both. A question, an order, or an open x is not.",
       r"*Statement*: true or false, never both.",
       (0, clear()), (.12, add("r1", "text", text="1.  statement = true or false, never both", x=180, y=370, size=64)), (.55, add("r2", "text", text="2.  not: questions, orders, an open $x$", x=180, y=510, size=64)), head=("Remember", "Test it, name it, translate it", 3))
V.line("To translate, first write down what each letter means. Then do one sentence at a time.",
       r"First write *what each letter means*. Then translate.",
       (.25, add("r3", "text", text="3.  write “$p$ = ...” first, then the symbols", x=180, y=650, size=64)), (.8, pip("cheer")))

V.notes(understand="Logic works only with statements: sentences that are definitely true or definitely false. Once every statement has a letter, a long argument becomes a short line of symbols you can check.",
        remember=["Test: ask “is that true?”. A clear yes or no (even if we don't know which) means it is a statement. Questions, commands and formulas with an open x are not.",
                  "“If p, then q” is p → q. “p is sufficient for q” is p → q.",
                  "“g is necessary for j” is j → g: whoever has j must have g."],
        trap="Turning “necessary” around. “Good grades are necessary for a good job” is j → g, **not** g → j.",
        check=("Which are statements: (a) 2⁵ = 32, (b) 2x = 10, (c) Is it raining? Then write in symbols: “A ticket is necessary to enter.”",
               "(a) is a statement (true). (b) is not, it depends on x. (c) is not, it is a question. With e = “you enter” and t = “you have a ticket”: **e → t**."))
V.save()
