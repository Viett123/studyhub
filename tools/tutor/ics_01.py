from h import w, code, table
C = {}
W = {"ics": C}

# ---------------- F1 disciplines
C[("F1", 0)] = w(
 ["Line the six fields up on a scale from \"closest to the hardware\" to \"closest to the organisation and its business\".",
  "Two of them are mostly hardware, one sits in between, two are about software, two about organisations' needs. Their initials are EE, CE, CS, SE, IT, IS.",
  "For each one, finish the sentence \"It mainly deals with…\"."],
 [("Hardware end", "**EE** (electrical engineering): circuits and signals. **CE** (computer engineering): designs and builds computers and digital devices, hardware plus software, e.g. embedded systems."),
  ("Software in general", "**CS** (computer science): algorithms and software, from theory to programming."),
  ("Large software", "**SE** (software engineering): builds large software systems that are reliable, efficient, affordable and meet their requirements."),
  ("Organisation end", "**IT**: meets an organisation's technology needs. **IS** (information systems): combines IT with business processes to reach business goals.")],
 check="Six fields, and the scale runs EE → CE → CS → SE → IT → IS.",
 trap="Mixing up IT and IS (see the next exercise).")

C[("F1", 1)] = w(
 ["Both use computers in organisations. Ask what each one cares about most: the machines, or what the business does with the information?",
  "One name ends in Technology, the other in Systems: a hint at their focus.",
  "IT keeps things running; IS uses them to reach business goals."],
 [("IT", "Focus on the **technology**: making computers, networks and software work for the organisation."),
  ("IS", "Focus on the **information and the business**: putting IT solutions into business processes to reach business goals."),
  ("One-line difference", "IT = the tools working; IS = the tools serving the business.")],
 check="Example: setting up the company network is IT; designing how orders flow through the system is IS.",
 trap="Saying they are the same field.")

C[("F1", 2)] = w(
 ["What is special about flight-control software: size, risk, or both?",
  "Which discipline is about building large systems that must be reliable and meet every requirement?",
  "Give the reason, not just the name."],
 [("Features", "The system is large, safety-critical and mission-critical."),
  ("Discipline", "**Software engineering**."),
  ("Why", "SE focuses on reliability, meeting every requirement and maintaining the system affordably.")],
 check="A bug here can cost lives, which is exactly SE's concern.",
 trap="Answering computer engineering because aircraft contain hardware.")

C[("F1", 3)] = w(
 ["Each myth makes CS look smaller than it is. Find three.",
  "Myth 1 is about jobs, myth 2 about whether it is just job training, myth 3 about what you actually learn.",
  "Answer each myth with the lecture's counter-argument."],
 [("Not a side topic", "It is not a small part of STEM: most of the STEM jobs problem is in computer science."),
  ("Not vocational", "It is **foundational**, not just training for a job."),
  ("Not just technology", "It is about **logic, problem solving and creativity**.")],
 check="Three myths, three counter-arguments.",
 trap="Listing advantages of CS instead of replies to myths.")

# ---------------- F2 history
C[("F2", 0)] = w(
 ["The four generations are named after the switching device they used.",
  "Order the devices from biggest and oldest to smallest and newest.",
  "Tube → single transistor → many transistors on a chip → a whole processor on a chip."],
 [("First", "**Vacuum tube**."),
  ("Second", "**Transistor**."),
  ("Third", "**Integrated circuit** (many transistors on one chip)."),
  ("Fourth", "**VLSI microprocessor** (a whole CPU on one chip).")],
 terms=[("VLSI", "very large scale integration: millions or billions of transistors on one chip")],
 check="Each generation packs more switches into less space.",
 trap="Putting the integrated circuit before the transistor.")

C[("F2", 1)] = w(
 ["Compare the two devices on size, speed, reliability, cost and heat.",
  "What were vacuum-tube machines known for?",
  "The transistor wins on every point."],
 [("Vacuum tubes", "Large, hot, unreliable (they burned out)."),
  ("Transistors", "**Smaller, faster, more durable, cheaper**, and much less heat.")],
 check="Name at least three of the advantages.",
 trap="Only saying \"faster\".")

C[("F2", 2)] = w(
 ["Software generations: machine code, assembly, high-level languages, then…?",
  "The operating system appeared in the third generation. Which years?",
  "What does an OS decide about programs, and what does it hide?"],
 [("Generation", "The **third** (1965–1971)."),
  ("What the OS decides", "**Which programs run and when**."),
  ("And", "It separates users from the hardware.")],
 check="It fits the hardware timeline: OSs came with integrated circuits.",
 trap="Saying the first generation.")

C[("F2", 3)] = w(
 ["Moore's law: the transistor count doubles every period (here 18 months).",
  "How many 18-month periods fit in 9 years?",
  "Multiply the start value by 2 once per period."],
 [("Periods", "9 years = 108 months; 108 / 18 = **6** periods."),
  ("Doublings", "2⁶ = 64."),
  ("Result", "50 million × 64 = **3.2 billion**.")],
 check="50 → 100 → 200 → 400 → 800 → 1600 → 3200 million.",
 trap="Multiplying by 6 instead of 2⁶.")

C[("F2", 4)] = w(
 ["Rock's law is about the cost of building a chip factory (a fab).",
  "It doubles every 4 years. How many doublings in 12 years?",
  "Multiply by 2 once per doubling."],
 [("Law", "The cost of a fabrication plant **doubles every 4 years**."),
  ("Doublings", "12 / 4 = 3."),
  ("Cost", "10 × 2³ = **80 billion dollars**.")],
 check="10 → 20 → 40 → 80.",
 trap="Mixing it up with Moore's law (18 months).")

C[("F2", 5)] = w(
 ["She worked with Charles Babbage in the 1840s.",
  "Babbage's Analytical Engine was never fully built, but someone wrote programs for it.",
  "Name her, give the year, and say what she wrote."],
 [("Who", "**Ada Lovelace**, 1843."),
  ("Why", "She wrote programs for Babbage's Analytical Engine, including the idea of a loop, even though the machine was never fully built.")],
 check="The programming language Ada is named after her.",
 trap="Naming Babbage (he designed the machine).")

# ---------------- A1 algorithms
C[("A1", 0)] = w(
 ["Start with the most abstract word (algorithm) and build each next one from it.",
  "A program represents an algorithm. Programming is the process of making one.",
  "Software = programs and algorithms; hardware = the physical equipment."],
 [("Algorithm", "A set of steps that defines how a task is performed."),
  ("Program", "A representation of an algorithm."),
  ("Programming", "The process of developing a program."),
  ("Software", "Programs and algorithms."),
  ("Hardware", "Equipment.")],
 check="Each definition uses the one before it.",
 trap="Defining an algorithm as \"a program\".")

C[("A1", 1)] = w(
 ["Recall the three conditions: well-ordered and unambiguous, effectively computable, terminates.",
  "Is \"good\" a clear, checkable condition?",
  "Is there any guarantee the loop ever stops?"],
 [("Unambiguous?", "No: \"good\" is not defined."),
  ("Effectively computable?", "No: a computer cannot carry out \"check if it is good\" as written."),
  ("Terminates?", "Not guaranteed: it may pick numbers forever."),
  ("Answer", "**Not an algorithm**.")],
 terms=[("effectively computable", "every step can actually be carried out")],
 check="Fixing it would need a precise test, e.g. \"if the number is even\".",
 trap="Saying yes because it has numbered steps.")

C[("A1", 2)] = w(
 ["Three kinds of operation: basic (one action), conditional (if), repeat (loop).",
  "Look for the words if and while.",
  "Printing and assigning are single actions."],
 [("(a) print the total", "**basic** (output)."),
  ("(b) while n > 0 …", "**repeat**."),
  ("(c) if x < 0 …", "**conditional**."),
  ("(d) set avg to sum / 3", "**basic** (arithmetic and assignment).")],
 check="Only (b) runs more than once; only (c) may not run at all.",
 trap="Calling (d) conditional because of the division.")

C[("A1", 3)] = w(
 ["Three stages: get the input, compute, print.",
  "Compute the sum first, then use it for the average.",
  "Use the lecture's style: Get…, Set… to…, Print…."],
 [("Input", "Get values of a, b, c from the user."),
  ("Sum", "Set sum to a + b + c."),
  ("Average", "Set avg to sum / 3."),
  ("Output", "Print sum and avg."),
  ("All together", code("Get values of a, b, c from the user\nSet sum to a + b + c\nSet avg to sum / 3\nPrint sum and avg"))],
 check="a, b, c = 3, 6, 9 → sum 18, avg 6.",
 trap="Computing avg before sum.")

C[("A1", 4)] = w(
 ["Compare three ways of writing an algorithm: ordinary language, a programming language, pseudocode.",
  "What is the weakness of each of the first two?",
  "Pseudocode sits between them."],
 [("Natural language", "Ambiguous, no structure."),
  ("Programming language", "Forces attention onto syntax and grammar instead of the problem."),
  ("Pseudocode", "Readable, no strict rules, yet only well-defined, programming-like instructions.")],
 check="Pseudocode keeps the clarity of code without its syntax rules.",
 trap="Saying pseudocode can be run by a computer.")

# ---------------- A2 flowcharts
C[("A2", 0)] = w(
 ["Four shapes: rounded rectangle, parallelogram, rectangle, diamond.",
  "Input/output, calculation, question, start/end: match each shape to one of these.",
  "Read Hours is input; Gross = … is a calculation."],
 [("(a) Read Hours", "Input → **parallelogram**."),
  ("(b) Gross = Hours × Rate", "Process → **rectangle**."),
  ("(c) Is x < y?", "Decision → **diamond**."),
  ("(d) END", "Terminal → **rounded rectangle**.")],
 check="Only the diamond has two exits (yes/no).",
 trap="Using a rectangle for input.")

C[("A2", 1)] = w(
 ["Pre-test: check the condition before the body. Post-test: run the body first, then check.",
  "Is 7 < 4 true?",
  "A post-test loop always runs at least once."],
 [("Condition", "7 < 4 is false."),
  ("(a) Pre-test", "Checked first → false → body runs **0** times."),
  ("(b) Post-test", "Body runs: displays 7, x = 8. Then 8 < 4 → false → stop: **1** time.")],
 check="The only difference is where the test sits.",
 trap="Answering 0 for both.")

C[("A2", 2)] = w(
 ["Does anything inside the loop change x or y?",
  "If the condition never changes, what happens?",
  "Add the missing update inside the loop."],
 [("Problem", "x never changes, so 2 < 5 stays true: an **infinite loop**."),
  ("Fix", "Add \"add 1 to x\" inside the loop."),
  ("Result", "Displays 2, 3, 4, then 5 < 5 is false → stop.")],
 check="Every loop needs a step that moves it toward its exit condition.",
 trap="Changing the condition instead of adding the update.")

C[("A2", 3)] = w(
 ["How do you test \"even\"? Think of the remainder after dividing by 2.",
  "This is a decision structure: one diamond, two branches.",
  "Use parallelograms for reading and printing."],
 [("Test", "n is even when n mod 2 = 0."),
  ("Pseudocode", code("Read n\nIf n mod 2 = 0\n    Print \"even\"\nElse\n    Print \"odd\"")),
  ("Flowchart", "START (rounded) → Read n (parallelogram) → diamond \"n mod 2 = 0?\" → YES: Print \"even\" / NO: Print \"odd\" (parallelograms) → join → END.")],
 check="n = 7: 7 mod 2 = 1 → \"odd\".",
 trap="Testing n / 2 = 0.")

C[("A2", 4)] = w(
 ["Euclid: replace (a, b) by (b, a mod b) until b becomes 0.",
  "a mod b is the remainder of a ÷ b.",
  "When b = 0, the GCD is a."],
 [("Start", "(84, 36)."),
  ("Step 1", "84 mod 36 = 12 → (36, 12)."),
  ("Step 2", "36 mod 12 = 0 → (12, 0)."),
  ("Stop", "b = 0, so **GCD = 12**.")],
 check="84 = 12 × 7 and 36 = 12 × 3, with 7 and 3 sharing no factor.",
 trap="Stopping at (36, 12) and answering 36.")

C[("A2", 5)] = w(
 ["A case structure checks the value against each listed case; anything not listed goes to \"other\".",
  "Is 5 years one of the listed cases?",
  "Look up 2 years directly."],
 [("5 years", "Not listed → **other** → **800**."),
  ("2 years", "Listed → **200**.")],
 check="Every value ends up in exactly one case.",
 trap="Treating 5 as the case for the highest listed value.")

C[("A2", 6)] = w(
 ["Four structures: one goes straight through, one chooses between two paths, one repeats, one chooses among many.",
  "Name them: sequence, decision, repetition, case.",
  "Pick an everyday example for each."],
 [("Sequence", "Read two numbers, add them, print."),
  ("Decision", "If temperature > 30, turn on the fan."),
  ("Repetition", "While the password is wrong, ask again."),
  ("Case", "Menu: 1 = new game, 2 = load, 3 = quit.")],
 check="Case is a decision with more than two outcomes.",
 trap="Giving two examples of decision and none of case.")

# ---------------- S1 organisation vs architecture, units
C[("S1", 0)] = w(
 ["One of them is what the programmer sees; the other is how the hardware does it.",
  "Architecture = the visible interface (instructions, word size). Organisation = the hidden implementation.",
  "Give one example for each."],
 [("Architecture", "What the programmer sees: instruction set, number of bits for data, addressing techniques."),
  ("Organisation", "How the hardware implements it, invisible to the programmer: control signals, memory technology."),
  ("Example pair", "\"Has a multiply instruction\" is architecture; \"multiplies with a special circuit\" is organisation.")],
 check="Two computers can share an architecture but differ in organisation.",
 trap="Swapping the two.")

C[("S1", 1)] = w(
 ["It is about whether a task is done by circuits or by programs.",
  "Can software do anything hardware can, and the other way round?",
  "What decides which one you choose?"],
 [("Principle", "Anything done in software can be done in hardware, and vice versa."),
  ("Choice", "Depends on speed, cost and flexibility.")],
 check="Example: a multiplication can be a circuit (fast) or a loop of additions (cheap, flexible).",
 trap="Saying hardware can do more than software.")

C[("S1", 2)] = w(
 ["Cycle time is the inverse of frequency: T = 1 / f.",
  "Write the frequencies in Hz: 800 MHz = 800 × 10⁶, 4 GHz = 4 × 10⁹.",
  "1 ns = 10⁻⁹ s."],
 [("800 MHz", "1 / (800 × 10⁶) = 1.25 × 10⁻⁹ s = **1.25 ns**."),
  ("4 GHz", "1 / (4 × 10⁹) = 0.25 × 10⁻⁹ s = **0.25 ns** = 250 ps.")],
 check="Faster clock → shorter cycle.",
 trap="Writing 800 ns.")

C[("S1", 3)] = w(
 ["Frequency = 1 / cycle time.",
  "Write 0.5 ns as seconds.",
  "10⁹ Hz = 1 GHz."],
 [("Seconds", "0.5 ns = 0.5 × 10⁻⁹ s."),
  ("Invert", "1 / (0.5 × 10⁻⁹) = 2 × 10⁹ Hz."),
  ("Answer", "**2 GHz**.")],
 check="2 GHz → 1/2 ns = 0.5 ns. ✓",
 trap="Answering 0.5 GHz.")

C[("S1", 4)] = w(
 ["In memory sizes, 1 MB = 2²⁰ bytes.",
  "Write 256 as a power of 2.",
  "Multiplying powers of 2 means adding the exponents."],
 [("256", "2⁸."),
  ("1 MB", "2²⁰ bytes."),
  ("Multiply", "2⁸ × 2²⁰ = **2²⁸ = 268 435 456 bytes**.")],
 check="2²⁸ = 256 × 1 048 576.",
 trap="Using 10⁶ for a megabyte in memory sizes.")

C[("S1", 5)] = w(
 ["L1: the processor's first, smallest, fastest memory. RPM: revolutions per minute.",
  "For the disk, what does spinning faster save?",
  "Dot pitch: distance between screen dots."],
 [("L1 cache", "Small, very fast memory on or next to the processor; the first place it looks for data."),
  ("7200 RPM", "The disk spins 7200 times a minute; faster means less waiting for data."),
  ("0.24 mm dot pitch", "Distance between pixels; smaller means a sharper picture.")],
 check="Smaller dot pitch is better; higher RPM is better.",
 trap="Thinking a bigger dot pitch is sharper.")

C[("S1", 6)] = w(
 ["One organisation's name comes from Greek isos = equal.",
  "The other is the engineers' association whose standard number is 754.",
  "Three letters and four letters."],
 [("Equal", "**ISO** (isos = equal)."),
  ("Floating point", "**IEEE** publishes IEEE 754.")],
 check="IEEE 754 appears again in lesson D3.",
 trap="Swapping them.")

# ---------------- S2 level hierarchy
C[("S2", 0)] = w(
 ["Seven levels, from the person at the top down to the circuits at the bottom.",
  "Top: user. Then programs in languages (high-level, then assembly). Then the operating system. Then the machine's instructions. Then control. Then logic.",
  "Number them 6 down to 0."],
 [("6", "User."),
  ("5", "High-level language."),
  ("4", "Assembly language."),
  ("3", "System software."),
  ("2", "Machine (ISA)."),
  ("1", "Control."),
  ("0", "Digital logic.")],
 check="Level 0 is the only real hardware.",
 trap="Putting system software above assembly.")

C[("S2", 1)] = w(
 ["Use the seven-level list from the previous exercise.",
  "The OS is system software; Java is a high-level language.",
  "Gates are the lowest level; the ISA is the machine level."],
 [("(a) OS", "Level 3, system software."),
  ("(b) Gates and wires", "Level 0, digital logic."),
  ("(c) Java", "Level 5, high-level language."),
  ("(d) ISA", "Level 2, machine.")],
 check="Higher level number = further from the hardware.",
 trap="Putting the OS at level 1.")

C[("S2", 2)] = w(
 ["Both are ways to build the control unit (level 1).",
  "One runs a small stored program for each instruction; the other is built from fixed circuits.",
  "Compare them on speed and on how easy they are to change."],
 [("Microprogrammed", "A stored microprogram interprets each instruction: flexible and easy to change, but slower."),
  ("Hardwired", "Circuits execute instructions directly: faster, but a change means redesigning the hardware.")],
 check="Flexibility vs speed: the classic trade-off.",
 trap="Saying hardwired is easier to change.")

C[("S2", 3)] = w(
 ["\"Virtual\" means it acts like a machine without being the actual hardware.",
  "What does each level have of its own, and what does it hide?",
  "Who does the real work in the end?"],
 [("Own instructions", "Each level behaves like a machine with its own instructions."),
  ("Hides", "It hides the details of the levels below."),
  ("Delegates", "It calls on the lower levels to do its work; only Level 0 is real hardware.")],
 check="A Java program runs, but in the end gates do the work.",
 trap="Saying each level is separate hardware.")

# ---------------- S3 von Neumann
C[("S3", 0)] = w(
 ["Count the hardware systems first (there are three).",
  "Where are program and data kept?",
  "How are instructions processed, and how many paths connect CPU and memory?"],
 [("Three systems", "**CPU**, **main memory**, **I/O**."),
  ("Stored program", "Program and data in the same memory."),
  ("Sequential", "Instructions are processed one after another."),
  ("One path", "A single data path between CPU and memory: the von Neumann bottleneck.")],
 check="Four characteristics, matching the nutshell.",
 trap="Leaving out the bottleneck.")

C[("S3", 1)] = w(
 ["First get the instruction, then understand it.",
  "Then get what it needs, then do it.",
  "Which register says where the next instruction is?"],
 [("1 Fetch", "Get the next instruction from memory using the **program counter**."),
  ("2 Decode", "Work out what it means."),
  ("3 Fetch operands", "Bring operands from memory into CPU registers."),
  ("4 Execute", "The ALU executes and stores the result in a register or memory.")],
 check="Then the cycle repeats with the next instruction.",
 trap="Naming the instruction register for step 1 (it holds the instruction; the PC holds its address).")

C[("S3", 2)] = w(
 ["How many paths connect the CPU and memory in a von Neumann machine?",
  "What happens when the CPU is faster than that path?",
  "Name a small, fast memory close to the CPU."],
 [("Bottleneck", "The single CPU–memory path limits how fast instructions and data arrive; the CPU waits."),
  ("Remedy", "**Cache memory** (also wider buses, several paths, or separate instruction and data memories).")],
 check="Cache keeps recently used data close, so fewer trips over the slow path.",
 trap="Saying a faster CPU fixes it.")

C[("S3", 3)] = w(
 ["ENIAC came before stored programs. How did you tell it what to do?",
  "How long did a new problem take to set up?",
  "With the stored-program idea, what does changing a program mean?"],
 [("ENIAC", "Programmed by moving plugs and wires at the digital-logic level."),
  ("Problem", "Every new problem needed rewiring that took days."),
  ("Stored program", "Changing a program is just loading new instructions into memory.")],
 check="This is the idea that made general-purpose computers practical.",
 trap="Saying ENIAC used punched cards for programs.")

C[("S3", 4)] = w(
 ["One is hardware, the other is software.",
  "Multicore: how many CPUs on one chip?",
  "Multithreading: how is the program split?"],
 [("Multicore", "**Hardware**: several CPUs (cores) on one chip."),
  ("Multithreaded application", "**Software**: a program split into threads that can run on several cores at once.")],
 check="A single-threaded program uses only one core of a multicore chip.",
 trap="Treating them as the same thing.")
