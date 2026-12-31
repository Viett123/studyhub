from dsl import *
V = Video("law-T1", topic="T1", title="A look is enough: transfers", next="Next: contracts and secret services", poster=1)
ic = lambda id, n, x, y, s=200, c="cyan", l=None, **k: add(id, "icon", name=n, x=x, y=y, size=s, color=c, **({"label": l} if l else {}), **k)
tx = lambda id, t, x, y, s=60, c=None, al="center", **k: add(id, "text", text=t, x=x, y=y, size=s, align=al, **({"color": c} if c is not None else {}), **k)
bx = lambda id, v, x, y, w, h=110, s=52, c="cyan", **k: add(id, "box", x=x-w/2, y=y-h/2, w=w, h=h, value=v, size=s, color=c, **k)

V.line("A shop in Amsterdam keeps its customer data on a server in Amsterdam. At night, a support team in India logs in and reads them.",
       r"Data in Amsterdam, *read in India*",
       (0, ic("s", "store", 340, 420, 210, 0, "shop, Amsterdam")), (.2, ic("d", "server", 780, 420, 200, "cyan", "server")), (.55, ic("i", "headset", 1440, 420, 210, 2, "support, India")), (.75, add("l", "line", pts=[[1300, 420], [920, 420]], color="yellow", width=8)), (.02, pip("wave")),
       head=("The question", "Does anything leave?"), gap=.4)
V.line("No file ever leaves the server. Is that a transfer?",
       r"No file moves. *Is it a transfer?*",
       (.1, tx("n", "0 files moved", 780, 730, 72, "yellow")), (.7, pip("think")))
V.line("Pip bets: no, the server doesn't move. But think of a window. You don't carry anything out of a house, if you let somebody look in. They still know everything.",
       r"A *window* is enough: they see it all",
       (0, clear()), (.02, tx("p", "“nothing moves”", 860, 320, 76)), (.22, cross("p")), (.25, pip("worried")), (.36, ic("h", "house", 480, 580, 260, "cyan", "the data")), (.62, ic("e", "eye", 1240, 580, 220, 2, "looks in")), (.66, add("l", "arrow", **{"from": [1090, 580], "to": [660, 580]}, color="yellow", width=10)), (.88, pip("wow")),
       head=("The idea", "The open window"), gap=.8)
V.line("So a look from abroad is a transfer. The rule has three parts. Somebody bound by the GDPR sends data, or makes them available, to a recipient outside the EEA.",
       r"Sends *or makes available*, outside the *EEA* (Art. 44)",
       (0, clear()), (.4, bx("a", "exporter: bound by GDPR", 860, 330, 1100, 130, 64, 0)), (.62, bx("b", "sends or makes available", 860, 520, 1100, 130, 64, "yellow")), (.86, bx("c", "importer: outside the EEA", 860, 710, 1100, 130, 64, 2)), (.9, pip("nod")),
       head=("The rule", "Three parts of a transfer"))
V.line("The EEA is the EU plus Iceland, Liechtenstein and Norway. Inside it, data move freely.",
       r"EEA = EU + *Iceland, Liechtenstein, Norway*",
       (0, clear()), (.1, add("z", "shape", kind="rect", x=860, y=540, w=1300, h=500, fill=.08, dash=True, color=0, over=True)), (.12, tx("e", "EEA", 860, 380, 90, 0, over=True)), (.25, bx("u", "EU", 420, 560, 320, 150, 76, 0, over=True)), (.4, tx("i", "Iceland", 1050, 520, 64, over=True)), (.52, tx("l", "Liechtenstein", 1050, 610, 64, over=True)), (.65, tx("n", "Norway", 1050, 700, 64, over=True)), (.9, pip("point")), gap=.9)

V.line("A transfer must pass a border with two barriers. Barrier one: the normal rules. You need a lawful basis, and you inform people. Barrier two: a transfer tool from chapter five.",
       r"1. normal GDPR rules, 2. a *transfer tool* (Chapter V)",
       (0, clear()), (.02, ic("f", "file-text", 260, 450, 160, "yellow")), (.28, ic("g1", "construction", 640, 450, 230, 0)), (.36, tx("t1", "1.  normal rules", 640, 690, 64, 0)), (.5, tx("t1b", "basis, information", 640, 780, 52)), (.72, ic("g2", "construction", 1240, 450, 230, 2)), (.78, tx("t2", "2.  a tool", 1240, 690, 64, 2)), (.88, tx("t2b", "Arts. 45 to 49", 1240, 780, 52)), (.4, pip("point")),
       head=("The method", "Two barriers"))
V.line("Which tool? Always in this order. First adequacy: the Commission says the country protects data as well as the EU. If not, a safeguard, like a contract. And only at the end an exception.",
       r"*Adequacy* $\to$ *safeguard* $\to$ *derogation*",
       (0, clear()), (.24, bx("a", "1  adequacy, Art. 45", 640, 340, 860, 120, 62, 3)), (.36, tx("a1", "country is safe enough", 1370, 360, 50, "dim")), (.6, bx("b", "2  safeguard, Art. 46", 640, 520, 860, 120, 62, 0)), (.68, tx("b1", "a contract", 1370, 540, 50, "dim")), (.88, bx("c", "3  derogation, Art. 49", 640, 700, 860, 120, 62, 2)), (.92, tx("c1", "exceptions", 1370, 720, 50, "dim")), (.5, pip("write")), gap=.9)

V.line("Now solve the shop's case. The team in India can read the data, so it's a transfer. Barrier one: the shop needs a basis, and it tells its customers. Let's say both are fine.",
       r"India: *a transfer*. Barrier 1: basis and information",
       (0, clear()), (.02, ic("f", "file-text", 260, 420, 160, "yellow")), (.05, ic("g1", "construction", 640, 420, 220, 0)), (.05, ic("g2", "construction", 1100, 420, 220, 2)), (.1, ic("i", "headset", 1520, 420, 180, 2, "India")), (.42, tx("t1", "basis, information", 640, 640, 58, 0)), (.7, add("ok", "mark", kind="yes", x=640, y=740, size=110)), (.76, rm("f")), (.8, ic("f2", "file-text", 870, 420, 160, "yellow")), (.92, pip("nod")),
       head=("The example", "The night team"))
V.line("Barrier two. Adequacy? India has no such decision. So the shop needs a safeguard, for example standard contractual clauses. Without one, the team may not look.",
       r"India: no adequacy, so a *safeguard* (Art. 46)",
       (.14, tx("t2", "adequacy?", 1130, 640, 58, None)), (.34, cross("t2")), (.6, tx("t3", "safeguard: clauses", 1200, 740, 58, 3)), (.85, pip("point")), gap=1)
V.line("Another shop has perfect clauses, but no lawful basis for its data. Is that enough?",
       r"Perfect clauses, but *no lawful basis*",
       (0, clear()), (.02, ic("f", "file-text", 260, 450, 160, "yellow")), (.05, ic("g1", "construction", 700, 450, 230, 4)), (.05, ic("g2", "construction", 1240, 450, 230, 3)), (.3, tx("t2", "perfect clauses", 1240, 690, 62, 3)), (.6, tx("t1", "no lawful basis", 700, 690, 62, 4)), (.85, move("f", x=490)), (.9, pip("think")),
       head=("Watch out", "Not every yes is a yes", 4))
V.line("No. The second barrier never repairs a mistake at the first one.",
       r"Step 2 *never repairs* step 1",
       (.05, add("x", "mark", kind="no", x=700, y=790, size=110)), (.08, pip("worried")), (.5, set_("g2", fade=.3)), (.5, set_("t2", fade=.3)), gap=.9)
V.line("And adequacy can cover only a part. In Canada, only commercial organisations. In Japan, only the private sector. In the USA, only companies on the list of the Data Privacy Framework.",
       r"Check the *scope*: Canada, Japan, USA",
       (0, clear()), (.02, add("t", "table", rows=[["Country", "Adequacy covers only"], ["Canada", "commercial organisations"], ["Japan", "the private sector"], ["USA", "companies on the DPF list"]], x=250, y=300, size=56, rowh=115, colw=[380, 860], n=1)), (.18, set_("t", n=2)), (.42, set_("t", n=3)), (.62, set_("t", n=4)), (.7, pip("write")), gap=.9)
V.line("So a look is enough. Outside the EEA, stop at two barriers: first the normal rules, then a tool. And never start with the exception.",
       r"A look is enough. *First the rules, then the tool*",
       (0, clear()), (.02, ic("e", "eye", 420, 480, 300, 2)), (.08, tx("e1", "a look = transfer", 420, 740, 62, "yellow")), (.42, tx("a", "1.  normal rules", 820, 420, 76, 0, "left")), (.58, tx("b", "2.  a tool, in order:", 820, 560, 76, 2, "left")), (.72, tx("c", "45, then 46, then 49", 900, 680, 68, None, "left")), (.9, pip("cheer")),
       head=("Remember", "Two barriers", 3))
V.notes(understand="Data leave the EEA as soon as somebody outside can see them. Then the normal rules must be right, and in addition there must be a tool that keeps the data protected abroad.",
        remember=["Transfer: exporter under the GDPR + sending or making available + importer outside the EEA (EU, Iceland, Liechtenstein, Norway).", "Two steps: normal GDPR rules first, then Chapter V. The tool never repairs a missing basis.", "Order of tools: adequacy (Art. 45), safeguards (Arts. 46-47), derogations (Art. 49). Check the scope: Canada, Japan, USA."],
        trap="“The files stay on our server, so there is no transfer.” Remote access from outside the EEA is a transfer.",
        check=("A Greek school lets a firm in Oslo host its pupils' data. A Greek hotel lets a firm in Singapore read its guest list. Which one needs a transfer tool?", "Only the **hotel**. Oslo is in **Norway**, so inside the **EEA**: no tool, but the normal rules apply. **Singapore** is a third country without an adequacy decision, and reading is making available: a **safeguard, Art. 46**, is needed."))
V.save()
