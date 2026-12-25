from dsl import *
V = Video("ics-M2b", topic="M2", title="The seven steps of ML", part="Part 2 of 2", next="Next: the perceptron", poster=6)

def ic(id, name, x, y, size=170, **k): return add(id, "icon", name=name, x=x, y=y, size=size, **k)
def bx(id, v, cx, y, w=240, h=90, size=50, **k): return add(id, "box", x=cx - w / 2, y=y, w=w, h=h, value=v, size=size, **k)
def ar(id, a, b, **k): return add(id, "arrow", **{"from": a, "to": b}, **{"color": "dim", "width": 7, **k})
def tx(id, s, x, y, size=60, **k): return add(id, "text", text=s, x=x, y=y, size=size, **{"align": "center", **k})
def step(n): return (.02, set_("s", mark={n - 1: "cyan"}))
def fruit(i): return ("apple", 4) if i % 2 == 0 else ("banana", "yellow")

# ---- hook
V.line("You want an app. Point your phone at a fruit, and it says apple or banana. Where do you start?",
       r"An app that says *apple* or *banana*. Where do you start?",
       (0, ic("ph", "smartphone", 960, 480, 380, color="cyan")), (.1, pip("wave")), (.3, ic("ba", "banana", 380, 480, 220, color="yellow")), (.4, ar("a", [540, 480], [790, 480])), (.55, ar("b", [1130, 480], [1290, 480])), (.6, bx("an", "banana?", 1470, 415, 320, 130, 64)), (.85, pip("think")),
       head=("The question", "An app that knows fruit"))

# ---- 1, 2
G = [[330 + 252 * (i % 6), 370 + 210 * (i // 6)] for i in range(12)]
V.line("The app learns from examples. So first you need photos, lots of them. Step one: gathering data.",
       r"It learns from examples, so *gather data*: many photos.",
       (0, clear()), (.02, add("s", "tiles", cells=list("1234567"), x=570, y=775, cell=84, gap=28, mark={0: "cyan"})), *[(.25 + .03 * i, ic(f"f{i}", fruit(i)[0], *G[i], 140, color=fruit(i)[1], over=True)) for i in range(12)],
       head=("Step 1", "Gathering data"))
V.line("But some photos are blurry, and some have the wrong label. Bad examples teach bad lessons. So step two: preparing the data.",
       r"Bad examples teach bad lessons, so *prepare the data*.",
       step(2), (.12, set_("f3", fade=.25)), (.35, cross("f8")), (.3, pip("worried")), (.75, rm("f3", "f8")),
       head=("Step 2", "Preparing the data"))
keep = [i for i in range(12) if i not in (3, 8)]; tr, te = keep[:8], keep[8:]
V.line("Clean it up, then split it. Most photos are for training. A few go into a locked box, for a test later.",
       r"Then split: most for *training*, a few locked away for a *test*.",
       (.15, add("T", "shape", kind="rect", w=560, h=250, x=400, y=390, color=0)), *[(.2 + .02 * j, move(f"f{i}", x=220 + 120 * (j % 4), y=330 + 118 * (j // 4), s=.72)) for j, i in enumerate(tr)], (.4, tx("Tt", "training", 825, 408, 54, color=0)),
       (.55, add("E", "shape", kind="rect", w=560, h=150, x=400, y=640, color=2)), *[(.6 + .03 * j, move(f"f{i}", x=220 + 120 * j, y=640, s=.72)) for j, i in enumerate(te)], (.72, ic("lk", "lock", 570, 640, 90, color=2)), (.85, tx("Et", "test", 765, 658, 54, color=2)), gap=.8)

# ---- 3, 4
V.line("Now something has to learn from these photos. That something is the model. Step three: choosing a model. For pictures, a neural network fits well.",
       r"Something must learn from them, so *choose a model*.",
       step(3), (.05, hl("T", dur=1.5)), (.35, rm("Tt", "Et")), (.4, add("M", "shape", kind="rect", w=300, h=220, x=1040, y=390, color=1)), (.45, ic("Mi", "brain-circuit", 1040, 365, 130, color=1)), (.5, tx("Mt", "model", 1040, 480, 50)),
       head=("Step 3", "Choosing a model"))
V.line("The fresh model knows nothing yet. Step four: training. It looks at a photo, guesses, gets corrected, and does that many times.",
       r"It knows nothing yet, so *train* it: guess, correct, repeat.",
       step(4), (.05, hl("M", dur=1.5)), (.3, ar("t1", [695, 390], [878, 390], color=0)), (.42, pulse("t1")), (.6, tx("rd", "round 1", 1370, 408, 54)), (.65, pulse("t1")), (.78, set_("rd", text="round 2")), (.82, pulse("t1")), (.95, set_("rd", text="round 50")),
       head=("Step 4", "Training"), gap=.8)

# ---- 5
V.line("Is it any good now? Step five: evaluation. Open the locked box, and test it with photos it has never seen.",
       r"Does it work? *Evaluate* it on photos it has *never seen*.",
       step(5), (.05, rm("rd")), (.45, set_("lk", name="lock-open")), (.45, hl("E", dur=2)), (.55, add("t2", "arrow", **{"from": [695, 640], "to": [1040, 512]}, via=[[1040, 640]], color=2, width=7)), (.65, pulse("t2")), (.8, ar("t3", [1200, 390], [1320, 390], color=3)), (.85, bx("sc", "80 %", 1450, 320, 230, 140, 76, color=3)), (.95, tx("sct", "right", 1450, 525, 50, color=3)),
       head=("Step 5", "Evaluation"))
V.line("Why not test on the training photos? It may know them by heart. Like an exam where you saw the questions before. New photos show how it does in real life.",
       r"On *training photos*, a good score proves nothing: learned by heart.",
       (.02, pip("think")), (.2, hl("T", dur=1.8)), (.5, hl("M", dur=1.5)), (.6, pulse("t1", color="red")), (.85, hl("E", dur=1.6)), gap=.9)

# ---- 6
V.line("Eighty percent right is not enough for you. Step six: hyperparameter tuning.",
       r"Not good enough? *Hyperparameter tuning*",
       step(6), (.05, hl("sc", dur=1.5)), (.6, ic("sl", "sliders-horizontal", 1300, 640, 130, color="yellow")), (.75, ar("t4", [1235, 580], [1150, 512], color="yellow")),
       head=("Step 6", "Hyperparameter tuning"))
V.line("Hyperparameters are the settings that you choose, not the model. For example, how many rounds it trains. Change one, train again, compare.",
       r"*Hyperparameters*: settings *you* choose, like the number of rounds.",
       (.1, hl("sl", dur=1.8)), (.5, tx("rd", "50 rounds", 1520, 658, 52, color="yellow")), (.7, set_("rd", text="80 rounds")), (.72, pulse("t4")), (.8, pulse("t1")), (.88, pulse("t2")), (.95, set_("sc", value="95 %")), (.96, pip("nod")), gap=.9)

# ---- 7
V.line("Happy with the score? Step seven: prediction. A new fruit, no label, and your app answers: banana.",
       r"Now use it: *prediction* on a new fruit.",
       (0, clear("s")), step(7), (.05, ic("ph", "smartphone", 960, 480, 360, color="cyan")), (.12, ic("Mi", "brain-circuit", 960, 465, 110, color=1, over=True)), (.45, ic("ba", "banana", 380, 480, 220, color="yellow")), (.6, ar("a", [540, 480], [800, 480])), (.65, pulse("a")), (.75, ar("b", [1120, 480], [1290, 480])), (.88, bx("an", "banana", 1470, 415, 320, 130, 64, color=3)), (.95, pip("wow")),
       head=("Step 7", "Prediction"), gap=.9)

# ---- the story
R = [["", "step", "why now?"], ["1", "gathering data", "nothing to learn without examples"], ["2", "preparing the data", "bad examples teach bad lessons"], ["3", "choosing a model", "something has to learn"], ["4", "training", "a fresh model knows nothing"],
     ["5", "evaluation", "does it work on unseen data?"], ["6", "hyperparameter tuning", "improve the score"], ["7", "prediction", "use it on new data"]]
V.line("In the exam, tell it as a story. Gather the data, prepare it, choose a model, train it.",
       r"1 gather, 2 prepare, 3 choose, 4 train ...",
       (0, clear()), (.05, add("t", "table", rows=R, x=110, y=245, size=44, rowh=76, colw=[90, 560, 850], n=1)), (.42, set_("t", n=2)), (.6, set_("t", n=3)), (.72, set_("t", n=4)), (.9, set_("t", n=5)),
       head=("Exam answer", "Tell it as a story"))
V.line("Then evaluate it, tune it, and use it for prediction.",
       r"... 5 evaluate, 6 tune, 7 predict.",
       (.15, set_("t", n=6)), (.45, set_("t", n=7)), (.8, set_("t", n=8)), gap=.9)
V.line("The usual mistake is to tune before you evaluate. But without a score, you can't tell if a change helped.",
       r"*Evaluation before tuning*: first a score, then improve it.",
       (.02, pip("worried")), (.2, hl("t", row=6, dur=1.6, color="red")), (.45, hl("t", row=5, dur=3)), (.75, hl("t", row=6, dur=1.8)),
       head=("Watch out", "Score first, then tune", 4), gap=.9)
V.line("So if you forget a step, ask what the model needs next. And always test on data it has never seen.",
       r"Ask *what the model needs next*. Test on *unseen* data.",
       *[(.1 + .06 * i, hl("t", row=i + 1, dur=.7)) for i in range(7)], (.75, hl("t", row=5, dur=2)), (.8, pip("cheer")),
       head=("Remember", "Each step prepares the next", 3))

V.notes(understand="The seven steps are one story: you can't train without clean examples and a model, you can't improve without a score, and you only use the model when the score is good.",
        remember=["Order: **gathering data, preparing the data, choosing a model, training, evaluation, hyperparameter tuning, prediction**.",
                  "**Training data** is what the model learns from. **Test data** is kept aside and only used to check it.",
                  "**Hyperparameters** are settings you choose (number of rounds, learning rate). The weights are learned by the model."],
        trap="Evaluating on the training data. A high score there can just mean the model learned the examples by heart. Also: evaluation comes before tuning, and choosing a model comes before training.",
        check=("You build a spam filter. Which of the seven steps is each? (a) You delete e-mails that are saved twice. (b) You count how many unseen e-mails it sorts correctly. (c) You double the number of training rounds and train again. (d) It sorts an e-mail that arrived today.",
               "(a) **Preparing the data** (step 2). (b) **Evaluation** (step 5). (c) **Hyperparameter tuning** (step 6). (d) **Prediction** (step 7)."))
V.save()
