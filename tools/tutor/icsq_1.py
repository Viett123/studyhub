from h import mq
Q = {}
M = {"ics": Q}

Q["i0"] = mq(["Two of the options deal with organisations; which one puts the technology first?", "The name ending in \"Technology\" is the clue."],
 [("Spot the focus", "The question says technology aspects **more than** information aspects."), ("Match", "That is **Information Technology**: making the technology work for businesses, schools and hospitals.")],
 ["IS is the reverse: information and business first.", "CS is about algorithms and software in general.", "SE is about building large software systems."])
Q["i1"] = mq(["Which field is about business processes rather than machines?", "Its name ends in \"Systems\"."],
 [("Spot the focus", "Combining IT with business processes to reach business goals."), ("Match", "**Information Systems**.")],
 ["IT focuses on the technology itself.", "CE designs hardware and embedded systems.", "EE is circuits and signals."])
Q["i2"] = mq(["Hardware plus software in one device: which engineering field?", "It sits between electrical engineering and computer science."],
 [("Key words", "Embedded systems, digital hardware design."), ("Match", "**Computer Engineering**: designing and building computers and computer-based systems, hardware plus software.")],
 ["IS is about business processes.", "SE builds large software, not hardware.", "IT supports organisations' technology needs."])
Q["i3"] = mq(["Large + safety-critical + must meet every requirement.", "Which field has \"engineering\" applied to software?"],
 [("Key words", "Large, reliable, affordable, meets every requirement."), ("Match", "**Software Engineering**.")],
 ["CS is broader: theory and programming in general.", "IT supports organisations' technology.", "CE is hardware plus software devices."])
Q["i4"] = mq(["The lecture argued against three myths. Which option is the lecture's positive claim?", "Two options are myths, one is wrong about hardware."],
 [("The lecture's view", "CS is **foundational**: logic, problem solving and creativity."), ("Eliminate", "Vocational and \"small part of STEM\" are the myths it rejects.")],
 ["That is the \"vocational\" myth.", "The opposite: most of the STEM jobs problem is in CS.", "Hardware is CE and EE, not the core of CS."])
Q["i5"] = mq(["She wrote programs for Babbage's machine, long before electronic computers.", "Think 19th century."],
 [("Who", "Ada Lovelace, writing for Babbage's Analytical Engine."), ("When", "**1843**, about a century before the first electronic computers.")],
 ["1943 is the electronic era (Colossus).", "1946 is ENIAC.", "1801 is Jacquard's loom."])
Q["i6"] = mq(["Generations follow the switching device: tube, then…?", "The device that replaced the vacuum tube."],
 [("Order", "1st tubes → 2nd transistors → 3rd ICs → 4th VLSI."), ("Answer", "**Transistors**.")],
 ["First generation.", "Third generation.", "Fourth generation."])
Q["i7"] = mq(["Count: tubes, transistors, then…?", "Many transistors on one chip."],
 [("Order", "3rd generation = **integrated circuits**."), ("Why", "They replaced circuit boards: smaller, cheaper, faster, more reliable.")],
 ["Second generation.", "First generation.", "Magnetic drums were a memory technology, not a generation."])
Q["i8"] = mq(["He designed it in the 1830s; Ada Lovelace programmed it.", "The same person designed the Difference Engine."],
 [("Answer", "**Charles Babbage**."), ("Link", "Lovelace wrote programs for it.")],
 ["Pascal built a mechanical adding machine (1642).", "Jacquard built the punched-card loom.", "Turing worked a century later."])
Q["i9"] = mq(["The loom wove patterns automatically. What told it the pattern?", "Cards with holes."],
 [("Invention", "**Punched cards** controlled the pattern."), ("Legacy", "Later carried data and programs (Hollerith, IBM).")],
 ["Transistors came in 1947.", "Stored programs came with von Neumann.", "Binary arithmetic was not the loom's idea."])
Q["i10"] = mq(["First generation = machine and assembly code. What came next?", "Fortran appeared in the late 1950s."],
 [("Generations", "1st: machine/assembly. 2nd: high-level languages."), ("Answer", "**Second (1959–1965)**.")],
 ["First was machine and assembly language.", "Third introduced the OS and systems software.", "Fourth was structured programming, spreadsheets, DBMS."])
Q["i11"] = mq(["Which generation came after high-level languages?", "Same years as integrated circuits."],
 [("Answer", "**Third** (1965–1971)."), ("What arrived", "Operating system, utilities, language translators.")],
 ["First was machine code.", "Second was high-level languages.", "Fifth was OO, Windows and the Web."])
Q["i12"] = mq(["The Web and Java are 1990s.", "Which generation starts in 1990?"],
 [("Answer", "**Fifth (1990–)**."), ("Contrast", "Fourth = structured programming, spreadsheets, DBMS.")],
 ["Fourth was structured programming, spreadsheets, DBMS.", "Third was OS and systems software.", "Second was high-level languages."])
Q["i13"] = mq(["Moore's law is about transistors on a chip.", "The course's doubling period is 18 months."],
 [("Statement", "Transistors per chip double about every **18 months**."), ("Don't mix", "Fab cost doubling every 4 years is Rock's law.")],
 ["That is Rock's law.", "Not the course's statement.", "Not Moore's law."])
Q["i14"] = mq(["Rock's law is about money, not transistors.", "What gets more expensive every 4 years?"],
 [("Statement", "The cost of a chip fabrication plant doubles about every **4 years**."), ("Role", "The economic brake on Moore's law.")],
 ["That is Moore's law.", "Not a law from the course.", "Not a law from the course."])
Q["i15"] = mq(["How many 18-month periods are in 6 years?", "Multiply by 2 once per period."],
 [("Periods", "72 months / 18 = **4**."), ("Doublings", "2⁴ = 16."), ("Result", "3 × 16 = **48 billion**.")],
 ["Only 2 doublings.", "Only 3 doublings.", "5 doublings."], check="3 → 6 → 12 → 24 → 48.")
Q["i16"] = mq(["Mauchly and Eckert, 1946, Pennsylvania.", "Its name has five letters and \"Electronic\" in it."],
 [("Answer", "**ENIAC** (1946)."), ("Contrast", "UNIVAC I came later; the IBM 650 was the first mass-produced computer.")],
 ["Later, by the same team (1951).", "The first mass-produced computer.", "Electromechanical, not electronic."])
Q["i17"] = mq(["VLSI = very large scale integration.", "The slides give a threshold in components per chip."],
 [("What VLSI means", "Very large scale integration: the 4th-generation chips, each holding a whole processor."), ("Threshold", "The slides define it as more than **10 000** components per chip.")],
 ["Far too few (that is small-scale integration).", "Medium scale.", "Not the slides' threshold."])
Q["i18"] = mq(["Recall the three conditions.", "Can an algorithm be written in pseudocode?"],
 [("The three", "Well-ordered and unambiguous; effectively computable; terminates."), ("Odd one out", "\"Written in a programming language\" is **not** required: a program is just one representation of an algorithm.")],
 ["This is condition 1.", "This is condition 2.", "This is condition 3."])
Q["i19"] = mq(["Read the last word: repeat. Until when?", "Which condition needs an end?"],
 [("Problem", "\"Repeat\" has no stopping condition."), ("So", "It **does not terminate**.")],
 ["The steps are in a clear order.", "Rinsing is a doable step.", "An algorithm need not have input."])
Q["i20"] = mq(["Algorithm = the steps. Program = ?", "Programming is the process; hardware is equipment."],
 [("The four words", "Algorithm = the steps; program = a representation of the steps; programming = developing a program; hardware = equipment."), ("Match", "A program is **a representation of an algorithm**.")],
 ["That defines an algorithm.", "That is programming.", "That is hardware."])
Q["i21"] = mq(["Look for the word \"if\".", "Does the action always happen?"],
 [("Three kinds", "Basic (one action), conditional (if …), repeat (loop)."), ("Match", "\"If the batter is too dry…\" decides whether to act: **conditional**.")],
 ["Basic operations always run.", "Repeat operations loop.", "It does not read input."])
Q["i22"] = mq(["What does a real language make you worry about?", "Pseudocode has no strict grammar."],
 [("Weakness of a real language", "It forces you to think about syntax and grammar."), ("Strength of pseudocode", "You think about the problem **without syntax details**, using clear programming-like steps.")],
 ["Pseudocode is not run at all.", "Compilers don't read pseudocode.", "The opposite: it has no strict rules."])
Q["i23"] = mq(["Think of a labelled box.", "Can its content change?"],
 [("Picture it", "A labelled box in memory: the label is the name, the content is the value."), ("Answer", "A **named memory location that stores a value**, which can change.")],
 ["That is a constant.", "Loops are control structures.", "Not hardware."])
Q["i24"] = mq(["Input/output has a slanted shape.", "Rectangle = process, diamond = decision."],
 [("The four symbols", "Rounded rectangle = start/end; parallelogram = input/output; rectangle = process; diamond = decision."), ("Match", "Input or output → **parallelogram**.")],
 ["Rectangle is a process step.", "Diamond is a decision.", "Rounded rectangle is START/END."])
Q["i25"] = mq(["Where the flowchart begins and ends.", "A rectangle with round ends."],
 [("The four symbols", "Rounded rectangle = start/end; parallelogram = input/output; rectangle = process; diamond = decision."), ("Match", "START and END → **rounded rectangle** (terminal).")],
 ["Diamond is a decision.", "Parallelogram is input/output.", "Circles are connectors in some styles, not START/END here."])
Q["i26"] = mq(["Which symbol has two exits?", "Yes or no."],
 [("The four symbols", "Rounded rectangle = start/end; parallelogram = input/output; rectangle = process; diamond = decision."), ("Match", "Diamond → **a yes/no decision** (also used for loop tests).")],
 ["Calculations are rectangles.", "Input is a parallelogram.", "END is a rounded rectangle."])
Q["i27"] = mq(["Where is the test in a post-test loop?", "If the test is after the body, can the body be skipped?"],
 [("Where the test sits", "Post-test: body first, then the condition."), ("Consequence", "The body runs **at least once**, even if the condition is false from the start.")],
 ["That describes a pre-test loop.", "It may run many times.", "It runs once even when the condition is false."])
Q["i28"] = mq(["Pre-test: the condition is checked first.", "Is 9 < 4 true?"],
 [("Check", "9 < 4 is false before the first run."), ("Answer", "**0**.")],
 ["A post-test loop would display once.", "Not with this condition.", "The condition is false at once."])
Q["i29"] = mq(["Decision chooses between two. What chooses among many?", "Like a menu."],
 [("Choosing structures", "Decision chooses between two paths; case chooses among several values."), ("Match", "Depending on the value of years_employed → **case**.")],
 ["Decision chooses between two.", "Sequence makes no choice.", "Repetition loops."])
Q["i30"] = mq(["Is 4 one of the listed cases?", "Anything not listed falls into…"],
 [("Check", "Listed: 1, 2, 3. 4 is not."), ("Answer", "\"Other\" → **800**.")],
 ["That is for 3 years.", "That is for 1 year.", "That is for 2 years."])
Q["i31"] = mq(["The condition never becomes false.", "So the loop never…"],
 [("What happens", "The condition is never false, so the loop never ends."), ("Name", "**An infinite loop**. Fix: change something inside the body that eventually ends it.")],
 ["Post-test describes where the test is.", "Case is a selection structure.", "Sequence has no loop."])
Q["i32"] = mq(["Replace (a, b) by (b, a mod b) until b = 0.", "The answer is the last a."],
 [("Trace", "(56, 21) → (21, 14) → (14, 7) → (7, 0)."), ("Answer", "**7**.")],
 ["14 divides 56 but not 21.", "3 divides 21 but not 56.", "21 does not divide 56."], check="56 = 7 × 8, 21 = 7 × 3.")
Q["i33"] = mq(["Gross = Hours × PayRate.", "35 × 12."],
 [("Formula", "Gross = Hours × PayRate."), ("Compute", "35 × 12 = **420**.")],
 ["That is Hours + PayRate.", "That is just Hours.", "That is just PayRate."])
Q["i34"] = mq(["Architecture = what the programmer sees.", "Organisation = how the hardware does it."],
 [("Two views", "Organisation = how the hardware works (control signals, memory technology). Architecture = what the programmer sees."), ("Match", "Architecture → **the logical aspects seen by the programmer**, such as the instruction set.")],
 ["That is organisation.", "Not part of either definition.", "Not part of either definition."])
Q["i35"] = mq(["Can anything done in software be done in hardware?", "The principle is about equivalence, not speed or cost."],
 [("The principle", "Anything done in software can be done in hardware, and vice versa."), ("How to choose", "Speed, cost and flexibility decide which one to use.")],
 ["A trade-off, not the principle.", "Not always true, and not the principle.", "Not part of the principle."])
Q["i36"] = mq(["T = 1 / f.", "133 MHz = 133 × 10⁶ Hz."],
 [("Compute", "1 / (133 × 10⁶) ≈ 7.52 × 10⁻⁹ s."), ("Answer", "**About 7.52 ns**.")],
 ["Off by a factor of about 17.", "Off by 10.", "Off by 10."])
Q["i37"] = mq(["T = 1 / f.", "2.5 GHz = 2.5 × 10⁹ Hz."],
 [("Compute", "1 / (2.5 × 10⁹) = 0.4 × 10⁻⁹ s."), ("Answer", "**0.4 ns**.")],
 ["That is the frequency's number, not the period.", "Off by 10.", "That is for 4 GHz."])
Q["i38"] = mq(["f = 1 / T.", "0.25 ns = 0.25 × 10⁻⁹ s."],
 [("Compute", "1 / (0.25 × 10⁻⁹) = 4 × 10⁹ Hz."), ("Answer", "**4 GHz**.")],
 ["Off by 16.", "That is for 0.4 ns.", "Off by 10."])
Q["i39"] = mq(["Memory sizes use powers of 2.", "1 K = 2¹⁰, 1 M = ?"],
 [("Two systems", "Memory uses powers of 2; speeds and disk makers use powers of 10."), ("Answer", "1 MB of memory = **2²⁰ bytes** = 1 048 576.")],
 ["Powers of 10 are used for speeds and by disk makers.", "That is 1 KB.", "That is a decimal gigabyte."])
Q["i40"] = mq(["1 KB = 2¹⁰ = 1024 bytes.", "Multiply by 16."],
 [("1 KB", "2¹⁰ = 1024 bytes."), ("Multiply", "16 × 1024 = **16 384**.")],
 ["Uses 1000 instead of 1024.", "Far too small.", "Off by 10."])
Q["i41"] = mq(["milli 10⁻³, micro 10⁻⁶, then…?", "Each prefix is 1000 times smaller."],
 [("The ladder", "milli 10⁻³ → micro 10⁻⁶ → nano 10⁻⁹ → pico 10⁻¹²: each step is 1000 times smaller."), ("Match", "10⁻⁹ → **nano**.")],
 ["10⁻⁶.", "10⁻¹².", "10⁻³."])
Q["i42"] = mq(["Dot pitch is a monitor specification.", "Distance between…?"],
 [("Where it appears", "In the monitor part of a computer ad."), ("Meaning", "**The distance between pixels**; smaller means a sharper picture.")],
 ["CPU size is not given in mm.", "Not a disk spec.", "Not a keyboard spec."])
Q["i43"] = mq(["isos = equal.", "Three letters, starts with I."],
 [("Greek", "isos = equal."), ("Match", "**ISO**, the International Organization for Standardization (IEEE publishes IEEE 754).")],
 ["IEEE publishes IEEE 754.", "ANSI is the American national body.", "ITU is telecommunications."])
Q["i44"] = mq(["The disk maker counts 500 × 10⁹ bytes.", "Divide by 2³⁰ ≈ 1.074 × 10⁹."],
 [("Compute", "500 × 10⁹ / 2³⁰ ≈ **465.7 GB**."), ("Why smaller", "A binary GB is bigger than a decimal one.")],
 ["That ignores the unit difference.", "Multiplied instead of divided.", "Used 2³⁰ / 10⁹ wrongly."])
Q["i45"] = mq(["ISA = the machine's own instructions.", "Which level number is \"Machine\"?"],
 [("The levels", "6 user, 5 high-level language, 4 assembly, 3 system software, 2 machine, 1 control, 0 digital logic."), ("Match", "The ISA is the machine's own instructions → **Level 2: Machine**.")],
 ["Level 1 is control.", "Level 3 is the OS.", "Level 4 is assembly language."])
Q["i46"] = mq(["The OS is system software.", "Between assembly (4) and machine (2)."],
 [("The levels", "6 user, 5 high-level language, 4 assembly, 3 system software, 2 machine, 1 control, 0 digital logic."), ("Match", "The OS is system software → **Level 3**.")],
 ["Level 2 is the ISA.", "Level 5 is high-level languages.", "Level 0 is gates."])
Q["i47"] = mq(["The lowest level.", "Physical circuits."],
 [("The levels", "6 user, 5 high-level language, 4 assembly, 3 system software, 2 machine, 1 control, 0 digital logic."), ("Match", "Gates and wires → **Level 0: Digital logic**.")],
 ["Level 1 is control.", "Level 2 is the ISA.", "Level 6 is the user."])
Q["i48"] = mq(["Microprogrammed = a stored program interprets each instruction.", "Stored programs are easy to change but add a step."],
 [("How each works", "Microprogrammed: a stored microprogram interprets each instruction. Hardwired: circuits execute it directly."), ("Trade-off", "Microprogrammed is **more flexible but slower**.")],
 ["That describes hardwired control.", "They differ in speed.", "Not limited to mainframes."])
Q["i49"] = mq(["Machine language is already the CPU's own instructions.", "Does anything need to translate it?"],
 [("What machine language is", "The CPU's own binary instructions."), ("So", "It needs **no compiler, interpreter or assembler**: there is nothing left to translate.")],
 ["Compilers translate high-level languages.", "Assemblers translate assembly.", "Interpreters run high-level code."])
Q["i50"] = mq(["Von Neumann has how many paths between CPU and memory?", "Look for the option that contradicts the bottleneck."],
 [("Von Neumann features", "Program and data in one memory; sequential processing; CPU, memory, I/O; a single CPU–memory path."), ("Odd one out", "**Separate data paths** for instructions and data contradicts the single path (that is the Harvard design).")],
 ["This is a von Neumann feature.", "This is a von Neumann feature.", "This is a von Neumann feature."])
Q["i51"] = mq(["Bottleneck = a narrow neck everything must pass through.", "Between which two parts?"],
 [("Picture it", "A fast CPU connected to memory by one shared road."), ("Answer", "**The single data path between CPU and main memory**: the CPU waits for it.")],
 ["The ALU is fast.", "Not the definition.", "Not the definition."])
Q["i52"] = mq(["Which register holds the address of the next instruction?", "Its name has \"counter\" in it."],
 [("What fetch needs", "The address of the next instruction."), ("Which register", "**The program counter** holds that address.")],
 ["The accumulator holds data.", "The ALU computes.", "The stack holds return addresses and locals."])
Q["i53"] = mq(["ENIAC came before stored programs.", "Physically changing connections."],
 [("Before stored programs", "Programs were not kept in memory."), ("How ENIAC worked", "**By moving plugs and wires**; every new problem needed days of rewiring.")],
 ["No disk-loaded programs yet.", "No assembler yet.", "Programs were not loaded into memory."])
Q["i54"] = mq(["Multicore = hardware.", "Several of what on one chip?"],
 [("Hardware vs software", "Multicore is hardware; multithreading is software."), ("Answer", "Multicore = **several CPUs on a single chip**.")],
 ["That is time sharing.", "Cache size is not cores.", "Disks are not cores."])
Q["i55"] = mq(["The cycle: fetch, decode, …, execute.", "After knowing what the instruction is, get what it needs."],
 [("The cycle", "Fetch the instruction → decode → fetch operands → execute and store."), ("Match", "After decoding: **fetch the operands into registers**.")],
 ["That starts the next cycle.", "Not a step of the cycle.", "Not a step of the cycle."])
