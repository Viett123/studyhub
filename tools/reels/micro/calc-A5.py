import math
from dsl import *
V = Video("calc-A5", topic="A5", title="L'Hôpital's rule", next="Next: Newton's method", poster=7)
f = lambda x: (math.exp(3*x)-1)/x
assert f"{f(.1):.2f} {f(.01):.2f} {f(.001):.3f}" == "3.50 3.05 3.005"
assert abs((math.exp(1e-3)-1-1e-3)/1e-6-.5) < 1e-3

V.line("What is this at x equals zero? Top: one minus one. Bottom: zero. Zero over zero. Your calculator says error.",
       r"At $x=0$ this is $\dfrac00$: *error*",
       (0, add("q", "tex", tex=r"\frac{e^{3x}-1}{x}", x=560, y=560, size=150, align="center")), (.02, pip("wave")), (.5, add("z", "tex", tex=r"=\;\frac{0}{0}", x=1010, y=560, size=150, align="center", color=4)), (.9, pip("think")),
       head=("The question", "What is zero over zero?"))
V.line("But go close to zero. At zero point one you get three point five. At zero point zero one, three point zero five. Then three point zero zero five.",
       r"Close to 0 it heads for *3*",
       (0, clear()), (.02, add("t", "table", rows=[["x", "value"], ["0.1", "3.50"], ["0.01", "3.05"], ["0.001", "3.005"]], x=510, y=290, size=68, rowh=126, colw=[420, 480], n=1)), (.2, set_("t", n=2)), (.5, set_("t", n=3)), (.8, set_("t", n=4)))
V.line("It clearly heads for three. So where does that three come from?",
       r"Where does the *3* come from?", (.15, hl("t", col=1, dur=2)), (.7, pip("think", say="3?")), gap=.8)

V.line("Look at top and bottom as two separate curves. Both start at zero, so at zero there is nothing to compare.",
       r"Top and bottom both *start at 0*",
       (0, clear()), (.05, add("p", "plane", x=330, y=830, unit=170, xr=[-.4, 3.2], yr=[-.3, 3.2], grid=False, ticks=False)), (.45, add("o", "pt", on="p", at=[0, 0], label="0")),
       (.3, add("top", "vec", on="p", to=[1, 3], color=0, label="top", head=False)), (.36, add("bot", "vec", on="p", to=[3, 1], color=2, label="bottom", head=False)), head=("The idea", "Two curves leave zero"))
V.line("But they leave zero at different speeds. That speed is the slope: the derivative. For the top it's three e to the three x, so three at zero. For the bottom it's one.",
       r"How fast they leave 0 is the *slope*, so the *derivative*", (.1, hl("top", dur=1.5)), (.3, hl("bot", dur=1.5)), (.42, card(r"top: $3e^{3x}$, at 0: $3$", r"bottom: $1$", y=320, size=62)), (.5, pip("point")))
V.line("The top climbs three times as fast. So just after the start it is three times as high. Three over one is three.",
       r"Slope 3 against slope 1: the quotient is $\frac31=$ *3*", (.1, hl("top", dur=1.6)), (.7, add("r", "tex", tex=r"\frac{3}{1}=3", x=1290, y=730, size=120, align="center", color=3)), (.85, pip("nod")), gap=1)

V.line("That is L'Hôpital's rule. If you get zero over zero, or infinity over infinity, differentiate the top and the bottom, each on its own.",
       r"*L'Hôpital*: for $\frac00$ or $\frac{\infty}{\infty}$, differentiate top and bottom *separately*",
       (0, clear()), (.08, add("rule", "tex", tex=r"\lim\frac{f}{g}\;=\;\lim\frac{f'}{g'}", x=960, y=500, size=150, align="center")), (.35, add("c", "text", text=r"only for  $\frac{0}{0}$  or  $\frac{\infty}{\infty}$", x=960, y=730, size=72, align="center", color="cyan")), (.75, hl("rule", dur=2)),
       head=("The rule", "Compare the slopes"))

V.line("An exam-style example. Put in zero: one minus one minus zero, over zero. Zero over zero, so the rule is allowed.",
       r"First *check the form*: $\frac00$",
       (0, clear()), (.02, add("s", "steps", lines=[[r"\lim_{x\to0}\frac{e^x-1-x}{x^2}\;&", r"$\frac00$"], [r"=\lim_{x\to0}\frac{e^x-1}{2x}\;&", r"$\frac00$ again"], [r"=\lim_{x\to0}\frac{e^x}{2}\;&", ""], [r"=\frac12\;&", ""]], x=230, y=350, size=64, lh=.42)), (.8, hl("s", line=0, dur=1.6)),
       head=("The example", "Use it, check, use it again"))
V.line("Differentiate the top: e to the x, minus one. The bottom: two x. Put in zero again: still zero over zero.",
       r"$\dfrac{e^x-1}{2x}$ is *still* $\frac00$", (.05, set_("s", n=2)), (.75, hl("s", line=1, dur=1.8)), (.85, pip("worried")))
V.line("Then you may use the rule again. Top: e to the x. Bottom: two. Now nothing is zero any more: one over two.",
       r"Once more: $\dfrac{e^x}{2}\to$ *½*", (.2, set_("s", n=3)), (.8, set_("s", n=4)), (.88, hl("s", line=3, dur=2)), (.9, pip("cheer")), gap=1)

V.line("The usual mistake: people see a fraction and use the quotient rule. That gives a different, wrong answer.",
       r"*Not* the quotient rule",
       (0, clear()), (.25, add("bad", "tex", tex=r"\frac{f'g-fg'}{g^2}", x=520, y=540, size=130, align="center")), (.65, cross("bad")), (.7, pip("worried")), (.75, add("ok", "tex", tex=r"\frac{f'}{g'}", x=1240, y=540, size=130, align="center", color=3)),
       head=("Watch out", "It isn't the quotient rule", 4))
V.line("So: check the form, differentiate top and bottom on their own, and check the form again. Write zero over zero on your paper each time.",
       r"*Check, differentiate, check again*. Write $\frac00$ every time.",
       (0, clear()), (.05, add("a", "text", text=r"1.  check the form", x=330, y=400, size=78)), (.25, add("b", "text", text=r"2.  top and bottom, each on its own", x=330, y=550, size=78)), (.55, add("d", "text", text=r"3.  check the form again", x=330, y=700, size=78)), (.85, pip("cheer")),
       head=("Remember", "Three small steps", 3))
V.notes(understand="Near the point, top and bottom are both almost 0. What decides the quotient is how fast each one leaves 0, and that speed is the derivative.",
        remember=["Only for 0/0 or ∞/∞. Write the form down before every use.", "Differentiate the top and the bottom separately, then put the number in again.", "0·∞ and ∞ − ∞: make one fraction first. 1^∞, 0⁰, ∞⁰: take ln first, and undo it at the end."],
        trap="Using the quotient rule, or using the rule when the form is not 0/0 or ∞/∞.",
        check=("Find lim (tan 3x)/(sin 2x) as x → 0.", "0/0. Derivatives: 3·sec²(3x) and 2·cos(2x). At 0 they are 3 and 2, so the limit is **3/2**."))
V.save()
