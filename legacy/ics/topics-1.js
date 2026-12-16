/* Introduction to Computer Science: foundations, algorithms, computer systems (Weeks 1-4, part 1) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"F1", part:"Foundations", title:"The computing disciplines",
  nutshell:"Computing splits into six related fields: **EE** (electrical engineering), **CE** (computer engineering), **CS** (computer science), **SE** (software engineering), **IT** (information technology) and **IS** (information systems). They differ in how close they sit to **hardware** and how close to **organisations and business**.",
  explain:[
    "Think of a line from electrons to companies. EE works with circuits and signals. CE builds computers and digital devices from that hardware. CS studies the algorithms and software that run on them. SE builds large software systems reliably. IT keeps technology running for an organisation. IS uses information to reach business goals.",
    {table:{head:["Field","Focus in the lecture's words","Typical work"],rows:[
      ["**CE** Computer Engineering","design and construction of computers and computer-based systems: hardware, software, communications and how they interact","digital hardware, embedded systems, interfaces to other systems"],
      ["**CS** Computer Science","from theory to programming: design and implement software, devise new ways to use computers, find effective ways to solve computing problems","robotics, AI, computer vision, bioinformatics; better ways to store, process, send and display data"],
      ["**SE** Software Engineering","develop and maintain software that behaves reliably and efficiently, is affordable, and satisfies all customer requirements","large, expensive, complex, safety-critical and mission-critical systems"],
      ["**IT** Information Technology","technology aspects more than information aspects","meet the technology needs of businesses, government, healthcare, schools"],
      ["**IS** Information Systems","information aspects more than technology; integrate IT solutions and business processes","business and enterprise applications that reach business goals"]]}},
    {note:"IT and IS are the pair the exam can swap. **IT = technology first** (keep the systems running). **IS = information and business first** (use the systems to reach business goals)."},
    "The lecture also argues that computer science is **foundational, not vocational**: it is about logic, problem solving and creativity, not about learning one tool. Ada Lovelace wrote the first computer program in **1843**, a century before the first electronic computers (1943)."
  ],
  example:[
    "Who designs the chip inside a smart watch? **CE**. Who invents a faster algorithm to recognise faces in its photos? **CS**. Who runs a team that builds the hospital's patient-record system so it never fails? **SE**. Who installs and maintains the hospital's network and computers? **IT**. Who decides how the hospital uses its data to cut waiting times? **IS**."
  ],
  exercises:[
    {q:"Name the six computing disciplines from the lecture and give one sentence on each.",a:["EE: circuits and signals. CE: designs and builds computers and digital devices, hardware plus software, embedded systems. CS: algorithms and software, from theory to programming. SE: builds large software systems that are reliable, efficient, affordable and meet requirements. IT: meets organisations' technology needs. IS: integrates information technology with business processes to reach business goals."]},
    {q:"Explain the difference between Information Technology and Information Systems.",a:["IT focuses on the **technology** more than the information: making the computers, networks and software work for an organisation. IS focuses on the **information and business** side more than the technology: using IT solutions inside business processes to reach business goals."]},
    {q:"A company builds flight-control software for aircraft. Which discipline is most central, and why?",a:["**Software engineering**: the system is large, safety-critical and mission-critical, so the focus is on reliability, meeting every requirement and maintaining it affordably."]},
    {q:"Give the lecture's three arguments against common myths about computer science.",a:["It is not only a STEM side-topic: the STEM jobs problem is mostly in computer science. It is not vocational but **foundational**. It is not just about learning technology but about **logic, problem solving and creativity**."]}
  ],
  real:"VGU's own programme is called Computer Science and Engineering because it covers both CS (software, algorithms) and CE (hardware, embedded systems) — the two columns in the middle of the table.",
  visual:[{blocks:{w:330,h:120,nodes:[{id:"ee",label:"EE",x:4,y:10,w:46,h:36},{id:"ce",label:"CE",x:58,y:10,w:46,h:36},{id:"cs",label:"CS",x:112,y:10,w:46,h:36,hi:1},{id:"se",label:"SE",x:166,y:10,w:46,h:36},{id:"it",label:"IT",x:220,y:10,w:46,h:36},{id:"is",label:"IS",x:274,y:10,w:50,h:36},{id:"hw",label:"hardware",x:4,y:74,w:100,h:34},{id:"org",label:"organisations",x:214,y:74,w:110,h:34}],wires:[["hw","org","from electrons to business"]],cap:"The six disciplines on one line, from hardware (left) to organisations (right)."}}]
},

{ id:"F2", part:"Foundations", title:"History: from the abacus to the PC, and the generations",
  nutshell:"Computing history runs from **mechanical calculators** (abacus, Pascal, Babbage) through **four hardware generations**: vacuum tubes, transistors, integrated circuits, and VLSI/microprocessors. Software grew in parallel: machine code, assembly, high-level languages, operating systems, then structured and object-oriented programming.",
  explain:[
    {h:"People and machines before electronics"},
    {table:{head:["Who / what","Contribution"],rows:[
      ["Abacus","early device to record numeric values"],
      ["Wilhelm Schickard (1623)","calculating clock, one of the first mechanical calculators"],
      ["Blaise Pascal","mechanical calculator (Pascaline) that could add and subtract (the Week 1 slide says all four operations)"],
      ["Joseph Jacquard","loom controlled by **punched cards**"],
      ["Charles Babbage","Difference Engine and the **Analytical Engine**, a general-purpose design (\"father of computing\")"],
      ["Ada Lovelace","**first programmer** (1843), described the loop"],
      ["Herman Hollerith","punched-card tabulating machine for the 1890 US census; his company became IBM"],
      ["Alan Turing","the **Turing machine** and the Turing test for artificial intelligence"]]}},
    {h:"Hardware generations"},
    {table:{head:["Generation","Years (Week 1 slides)","Technology","Examples"],rows:[
      ["Zeroth","1642–1945","mechanical calculating machines","Pascal, Babbage, Hollerith"],
      ["First","1951–1959","**vacuum tubes**, magnetic drum memory, card readers → magnetic tape","ABC (Atanasoff–Berry, 1937–38), ENIAC (1946, Mauchly and Eckert, the first general-purpose computer), UNIVAC I, IBM 650 (first mass-produced)"],
      ["Second","1959–1965","**transistors**, magnetic core memory, magnetic disks","IBM 7094, IBM 1401, DEC PDP-1"],
      ["Third","1965–1971","**integrated circuits**, terminals (keyboard + screen)","IBM System/360, DEC PDP-8 and PDP-11, Cray-1"],
      ["Fourth","1971–","**large-scale (VLSI) integration**: more than 10 000 components per chip; microprocessors, PCs and workstations","Intel 4004 (1971), Apple, Sun, Dell, laptops"]]}},
    {note:"Weeks 3–4 use slightly different dates (first generation 1945–1953, second 1954–1965, third 1965–1980, fourth 1980–). If an exam asks for dates, the safest answer gives the **technology** of each generation first; that is what never changes."},
    {h:"Software generations"},
    {table:{head:["Generation","Years","What appeared"],rows:[
      ["First","1951–1959","**machine language** (binary), then **assembly language** and assemblers; programmers split into application and systems programmers"],
      ["Second","1959–1965","**high-level languages**: Fortran, COBOL, Lisp; systems programmers write their translators"],
      ["Third","1965–1971","**systems software**: utilities, translators, the **operating system**; programs written for non-programmers"],
      ["Fourth","1971–1989","**structured programming** (Pascal, C, C++), spreadsheets, word processors, database management systems"],
      ["Fifth","1990–","Microsoft Windows dominates, **object-oriented design** (Java), the **World Wide Web**; users need no computer knowledge"]]}},
    {h:"Two laws"},
    {ul:["**Moore's law**: the number of transistors on a chip doubles about every **18 months** (Moore's original 1965 claim was every year; later quoted as about two years).","**Rock's law**: the cost of a chip **fabrication plant doubles every 4 years**. It is the economic brake on Moore's law."]},
    "Weeks 3–4 add: the third generation produced the idea of a computer **family** (IBM System/360: many models running the same software), and the supercomputer Cray-1. The market in that era was \"IBM and the BUNCH\" (Burroughs, Univac, NCR, Control Data, Honeywell)."
  ],
  example:[
    "Moore's law as a calculation: a chip has 2 billion transistors today. After 6 years (= 4 periods of 18 months) Moore predicts 2 × 2⁴ = **32 billion**. Rock's law over the same 6 years: the fab cost grows by 2^{6/4} ≈ **2.83 times**."
  ],
  exercises:[
    {q:"Match each technology to its hardware generation: integrated circuit, vacuum tube, VLSI microprocessor, transistor.",a:["Vacuum tube: **first**. Transistor: **second**. Integrated circuit: **third**. VLSI microprocessor: **fourth**."]},
    {q:"Why was the transistor such an improvement over the vacuum tube?",a:["It was **smaller, faster, more durable and cheaper**, and it produced far less heat. Vacuum-tube machines were large, unreliable and hot."]},
    {q:"Which software generation introduced the operating system, and what does an OS decide?",a:["The **third** (1965–1971). The OS decides **which programs run and when**, and separates users from the hardware."]},
    {q:"A chip has 50 million transistors. Using Moore's law with an 18-month doubling period, how many would you expect after 9 years?",a:["9 years = 6 periods of 18 months. 50 million × 2⁶ = **3.2 billion**."]},
    {q:"State Rock's law. If a fab costs 10 billion dollars today, what does it cost in 12 years?",a:["The cost of a fabrication plant doubles every 4 years. 12 years = 3 doublings: 10 × 2³ = **80 billion dollars**."]},
    {q:"Who is called the first programmer, and why?",a:["**Ada Lovelace**, in 1843: she wrote programs (including the idea of a loop) for Babbage's Analytical Engine, a machine that was never fully built."]}
  ],
  real:"Your phone's chip holds over 15 billion transistors on a few square centimetres. ENIAC used about 17,000 vacuum tubes, weighed around 27 tonnes and filled a room.",
  visual:[{blocks:{w:330,h:150,nodes:[{id:"g1",label:"1st\nvacuum tube",x:4,y:10,w:74,h:50},{id:"g2",label:"2nd\ntransistor",x:86,y:10,w:74,h:50},{id:"g3",label:"3rd\nIC",x:168,y:10,w:74,h:50},{id:"g4",label:"4th\nVLSI / CPU",x:250,y:10,w:76,h:50,hi:1},{id:"s1",label:"machine\n+ assembly",x:4,y:90,w:74,h:50},{id:"s2",label:"high-level\nlanguages",x:86,y:90,w:74,h:50},{id:"s3",label:"operating\nsystems",x:168,y:90,w:74,h:50},{id:"s4",label:"structured,\nOOP, WWW",x:250,y:90,w:76,h:50}],wires:[["g1","g2"],["g2","g3"],["g3","g4"],["s1","s2"],["s2","s3"],["s3","s4"]],cap:"Hardware generations (top) and the software that grew with them (bottom)."}}]
},

{ id:"A1", part:"Algorithms", title:"Algorithms, programs and the central questions of CS",
  nutshell:"An **algorithm** is a set of steps that defines how a task is performed. It must be **well-ordered and unambiguous**, every step must be **effectively computable**, and it must **terminate**. A **program** is a representation of an algorithm; **programming** is developing one; **software** is programs and algorithms; **hardware** is the equipment.",
  explain:[
    "Computer science is **the study of algorithms**: their formal properties (correctness, limits, efficiency), their hardware realisations (computer design), their linguistic realisations (programming languages) and their applications.",
    {h:"The three conditions"},
    {ol:["**Well-ordered and unambiguous**: you always know which step comes next, and each step means one thing.","**Effectively computable**: each operation can actually be carried out (\"find the largest prime\" cannot).","**Terminates**: it stops after a finite number of steps and produces a result."]},
    {h:"Three types of operation"},
    {table:{head:["Type","Example from the slides"],rows:[["**Basic** (primitive): input, output, arithmetic","Wet hair; Rinse; Set the value of x to 3"],["**Conditional**","If the batter is too dry, add water"],["**Repeat / loop**","Repeat steps 2 to 10 until the batter becomes soft"]]}},
    {h:"How to write an algorithm down"},
    "Natural language is too rich, ambiguous and context-dependent. A programming language forces you to think about syntax instead of the problem. **Pseudocode** is the compromise: English that looks like programming, with only well-defined instructions (get input, set a variable, print, if, while).",
    "A **variable** is a named memory location that stores a value: think of a labelled box. Set the value of i to 3; set M to i·3 + 12; set i to i + 10.",
    {h:"The central questions of computer science"},
    {ul:["Which problems can be solved by algorithmic processes?","How can algorithm discovery be made easier?","How can techniques of representing and communicating algorithms be improved?","How can different algorithms be analysed and compared?","How can algorithms manipulate information, produce intelligent behaviour, and how do they affect society?"]}
  ],
  example:[
    "\"Wet hair, lather, rinse, **repeat**\" is the slide's trick question. It is **not** an algorithm: \"repeat\" has no stopping condition, so it never **terminates**. A person stops by common sense; a robot would wash forever. Fix: \"Repeat steps 1–3 two times\" or \"…until the hair is clean\"."
  ],
  exercises:[
    {q:"Define algorithm, program, programming, software and hardware as in the lecture.",a:["Algorithm: a set of steps that defines how a task is performed. Program: a representation of an algorithm. Programming: the process of developing a program. Software: programs and algorithms. Hardware: equipment."]},
    {q:"Is this an algorithm? \"Step 1: pick a number. Step 2: if it is good, stop; otherwise go to step 1.\" Explain using the three conditions.",a:["No. \"Good\" is **ambiguous** (not well-defined), so the step is not effectively computable as written, and nothing guarantees the loop **terminates**."]},
    {q:"Classify each operation as basic, conditional or repeat: (a) print the total; (b) while n > 0, subtract 1 from n; (c) if x < 0, set x to −x; (d) set avg to sum / 3.",a:["(a) basic (output). (b) repeat. (c) conditional. (d) basic (arithmetic and assignment)."]},
    {q:"Write pseudocode that reads three numbers and prints their sum and average.",a:[{code:{text:"Get values of a, b, c from the user\nSet sum to a + b + c\nSet avg to sum / 3\nPrint sum and avg"}}]},
    {q:"Why is pseudocode preferred to natural language and to a real programming language when designing an algorithm?",a:["Natural language is ambiguous and lacks structure. A programming language forces attention onto syntax and grammar instead of the problem. Pseudocode is readable, has no strict rules, and still contains only well-defined, programming-like instructions."]}
  ],
  real:"A recipe is an algorithm for a person; a navigation app's route finder is an algorithm for a computer. Both must be unambiguous, doable and finish.",
  visual:[{blocks:{w:320,h:110,nodes:[{id:"a",label:"algorithm\n(idea)",x:6,y:30,w:86,h:50,hi:1},{id:"p",label:"program\n(representation)",x:116,y:30,w:96,h:50},{id:"h",label:"hardware\n(runs it)",x:234,y:30,w:80,h:50}],wires:[["a","p","programming"],["p","h"]],cap:"The algorithm is the idea, the program writes it down, the hardware carries it out."}}]
},

{ id:"A2", part:"Algorithms", title:"Pseudocode and flowcharts: the four structures",
  nutshell:"A **flowchart** draws the flow of an algorithm with standard symbols: **rounded rectangle** = start/end (terminal), **parallelogram** = input/output, **rectangle** = process, **diamond** = decision. Every algorithm is built from four structures: **sequence, decision, repetition, case**.",
  explain:[
    {table:{head:["Symbol","Meaning","Pseudocode equivalent"],rows:[["Rounded rectangle (terminal)","START or END","Begin / End"],["Parallelogram","input or output","Read x, y / Print sum"],["Rectangle","process: computation or assignment","Set x to y + 6"],["Diamond","yes/no decision","If / if-else / While"],["Rectangle with double sides","predefined process (a function)","average(x, y)"],["Arrow (flow line), connector","order of steps","not needed"]]}},
    {h:"The four structures"},
    {ul:["**Sequence**: actions one after another (the gross-pay example).","**Decision**: one of two actions depending on a condition (if / if-else).","**Repetition** (loop): repeat while a condition holds. The action must eventually make the condition false, or you get an **infinite loop**.","**Case**: one of several actions depending on a variable's value (switch)."]},
    {h:"Pre-test vs post-test loops"},
    {table:{head:["","Pre-test (while)","Post-test (do-while)"],rows:[["Condition checked","**before** the body","**after** the body"],["Minimum number of runs","**0** (if the condition is false at the start)","**1** (always runs at least once)"],["C/C++","while (x < y) x++;","do { x++; } while (x < y);"]]}},
    {note:"The classic trap: x = 5, y = 3. A pre-test loop \"while x < y: display x\" displays **nothing**. The post-test version displays **5** once, then stops."},
    {h:"Case structure from the slides"},
    "CASE years_employed: 1 → bonus 100, 2 → bonus 200, 3 → bonus 400, any other value → bonus 800."
  ],
  example:[
    "Gross pay (a pure sequence): Display \"How many hours did you work?\" → Read Hours (40) → Display \"How much do you get paid per hour?\" → Read PayRate (20) → Gross = Hours × PayRate = **800** → Display Gross.",
    "GCD homework, in pseudocode (Euclid's algorithm, a repetition structure):",
    {code:{text:"Read a, b            (two positive integers)\nWhile b ≠ 0\n    Set r to a mod b\n    Set a to b\n    Set b to r\nPrint a              (this is the GCD)",cap:"Trace for a = 48, b = 18: (48,18) → (18,12) → (12,6) → (6,0). GCD = 6."}}
  ],
  exercises:[
    {q:"Which flowchart symbol is used for: (a) Read Hours; (b) Gross = Hours × Rate; (c) Is x < y?; (d) END?",a:["(a) parallelogram (input). (b) rectangle (process). (c) diamond (decision). (d) rounded rectangle (terminal)."]},
    {q:"x = 7, y = 4. How many times does \"display x, add 1 to x\" run in (a) a pre-test loop with condition x < y; (b) a post-test loop with the same condition?",a:["(a) **0** times: 7 < 4 is false before the first run. (b) **1** time: it displays 7, sets x = 8, then tests 8 < 4, false, stop."]},
    {q:"x = 2, y = 5. A pre-test loop \"while x < y: display x\" has no other step. What goes wrong and how do you fix it?",a:["x never changes, so 2 < 5 stays true: an **infinite loop**. Add \"add 1 to x\" inside the loop; it then displays 2, 3, 4 and stops."]},
    {q:"Write pseudocode and describe the flowchart for: read a number; print \"even\" if it is even, otherwise \"odd\".",a:[{code:{text:"Read n\nIf n mod 2 = 0\n    Print \"even\"\nElse\n    Print \"odd\""}},"Flowchart: START (rounded) → Read n (parallelogram) → diamond \"n mod 2 = 0?\" → YES: Print \"even\", NO: Print \"odd\" (parallelograms) → both join → END."]},
    {q:"Trace Euclid's GCD algorithm for a = 84, b = 36. Show each (a, b) pair.",a:["(84, 36) → 84 mod 36 = 12 → (36, 12) → 36 mod 12 = 0 → (12, 0). **GCD = 12**."]},
    {q:"Using the case structure from the slides, what bonus does an employee with 5 years get? With 2 years?",a:["5 years falls under \"other\": **800**. 2 years: **200**."]},
    {q:"Name the four flowchart structures and give a real example of each.",a:["Sequence: read two numbers, add, print. Decision: if temperature > 30 turn on the fan. Repetition: while the password is wrong, ask again. Case: menu choice 1 = new game, 2 = load, 3 = quit."]}
  ],
  real:"The \"keep asking until the password is right\" screen is a post-test loop: it must ask at least once before it can check anything.",
  visual:[{blocks:{w:330,h:280,nodes:[{id:"s",label:"START",x:110,y:4,w:100,h:30,shape:"term"},{id:"r",label:"Read a, b",x:100,y:50,w:120,h:34,shape:"para"},{id:"d",label:"b ≠ 0 ?",x:100,y:102,w:120,h:56,shape:"diamond",hi:1},{id:"p",label:"r = a mod b\na = b, b = r",x:244,y:104,w:84,h:52},{id:"o",label:"Print a",x:100,y:182,w:120,h:34,shape:"para"},{id:"e",label:"END",x:110,y:240,w:100,h:30,shape:"term"}],wires:[["s","r"],["r","d"],["d","p","yes"],["p","d"],["d","o","no"],["o","e"]],cap:"Euclid's GCD as a flowchart: a pre-test loop around the decision diamond."}}],
  tools:[]
},

{ id:"S1", part:"Computer systems", title:"Organisation vs architecture, units and reading a computer ad",
  nutshell:"**Computer organisation** is how the hardware works (control signals, signalling, memory types). **Computer architecture** is what the programmer sees (instruction set, word size, data types, addressing). By the **principle of equivalence of hardware and software**, anything done in software can be done in hardware and vice versa.",
  explain:[
    {h:"Prefixes: decimal or binary?"},
    {table:{head:["Prefix","Decimal (speeds, disk makers)","Binary (memory)"],rows:[["Kilo K","10³","2^{10} = 1 024"],["Mega M","10⁶","2^{20} = 1 048 576"],["Giga G","10⁹","2^{30}"],["Tera T","10^{12}","2^{40}"],["Peta P","10^{15}","2^{50}"]]}},
    "Rule of thumb from the lecture: **powers of 10 for speeds and disk capacity, powers of 2 for memory**. Small units: milli 10⁻³, micro 10⁻⁶, nano 10⁻⁹, pico 10^{-12}, femto 10^{-15}, atto 10^{-18}, zepto 10^{-21}, yocto 10^{-24}.",
    {h:"Clock speed and cycle time"},
    "**Cycle time = 1 / frequency.** A 133 MHz bus has a cycle of 1 / (133 × 10⁶) ≈ **7.52 ns**. A 3.06 GHz processor: 1 / (3.06 × 10⁹) ≈ **0.327 ns**.",
    {h:"Reading the lecture's computer ad"},
    {table:{head:["Ad line","What it means"],rows:[
      ["3.06 GHz Pentium processor","3.06 billion clock cycles per second"],
      ["4 GB SDRAM","main memory (RAM); SDRAM = synchronous dynamic RAM; GB here is binary, 4 × 2^{30} bytes"],
      ["32 KB L1 cache, 2 MB L2 cache","small, very fast memory close to the CPU; L1 is closest and fastest"],
      ["500 GB hard drive, 7200 RPM","storage, GB in decimal; RPM = rotation speed (affects access time)"],
      ["ATA / EIDE interface","how the disk connects to the motherboard"],
      ["DVD ±RW, 4.7 GB","optical drive and disc capacity"],
      ["serial, parallel, USB ports","I/O ports: serial sends 1 bit at a time, parallel several bits at once"],
      ["PCI slots","expansion bus for adding cards"],
      ["19\" monitor, 0.24 mm dot pitch, 75 Hz refresh","dot pitch = distance between pixels (smaller is sharper); refresh rate = redraws per second"]]}},
    {h:"Standards bodies"},
    "**IEEE** (Institute of Electrical and Electronic Engineers: e.g. floating point IEEE 754, Wi-Fi 802.11), **ITU** (International Telecommunications Union, Geneva), **ANSI** (American National Standards Institute), **BSI** (British Standards Institution), **ISO** (International Organization for Standardization; the name comes from Greek isos, \"equal\").",
    {note:"Trap: a \"500 GB\" disk uses decimal GB, so it shows as about 465 GB in an operating system that counts in 2^{30}. 500 × 10⁹ / 2^{30} ≈ 465.7."}
  ],
  example:[
    "How many bytes are in 4 GB of memory? Memory uses binary prefixes: 4 × 2^{30} = **4 294 967 296 bytes**. How long is one cycle of a 2.5 GHz CPU? 1 / (2.5 × 10⁹) = 0.4 × 10⁻⁹ s = **0.4 ns**."
  ],
  exercises:[
    {q:"Explain the difference between computer organisation and computer architecture, with one example of each.",a:["Organisation: how the hardware implements things, invisible to the programmer (control signals, memory technology). Architecture: the logical aspects the programmer sees (instruction set, number of bits for data, addressing techniques)."]},
    {q:"State the principle of equivalence of hardware and software.",a:["Anything that can be done with software can also be done with hardware, and anything done with hardware can be done with software. The choice depends on speed, cost and flexibility."]},
    {q:"What is the cycle time of an 800 MHz bus? Of a 4 GHz processor?",a:["1 / (800 × 10⁶) = **1.25 ns**. 1 / (4 × 10⁹) = **0.25 ns** = 250 ps."]},
    {q:"A clock cycle lasts 0.5 ns. What is the frequency?",a:["f = 1 / T = 1 / (0.5 × 10⁻⁹) = **2 GHz**."]},
    {q:"How many bytes are in 256 MB of RAM? Give the power of 2.",a:["256 × 2^{20} = 2⁸ × 2^{20} = **2^{28} = 268 435 456 bytes**."]},
    {q:"In the computer ad, what do L1 cache, 7200 RPM and 0.24 mm dot pitch mean?",a:["L1 cache: small, very fast memory on or next to the processor, the first place it looks for data. 7200 RPM: the disk spins 7200 times a minute (faster means shorter waiting). Dot pitch: distance between pixels on the screen; smaller means a sharper picture."]},
    {q:"Which organisation's name comes from the Greek word for \"equal\", and which one publishes the floating-point standard?",a:["**ISO** (isos = equal). **IEEE** publishes IEEE 754 floating point."]}
  ],
  real:"When a phone advertises \"128 GB\" but shows about 119 GB, part of the gap is this same decimal-vs-binary difference (128 × 10⁹ / 2^{30} ≈ 119.2), the rest is the operating system.",
  visual:[{bitfield:{fields:[{name:"K",w:10,val:"2^10"},{name:"M",w:10,val:"2^20"},{name:"G",w:10,val:"2^30"}],cap:"Each binary prefix is 10 more doublings: 1 KB = 2^10 bytes, 1 MB = 2^20, 1 GB = 2^30."}}],
  tools:["base"]
},

{ id:"S2", part:"Computer systems", title:"The computer level hierarchy",
  nutshell:"A computer is a stack of **virtual machines**, from Level 6 (the user) down to Level 0 (digital logic). Each level is an **abstraction** of the one below: it runs its own instructions and calls on the lower levels to do the work. In the end, the circuits do everything.",
  explain:[
    {table:{head:["Level","Name","What happens there"],rows:[
      ["6","**User**","running programs, the user interface; the level we know best"],
      ["5","**High-level language**","we write programs in C, Pascal, Lisp, Java"],
      ["4","**Assembly language**","acts on assembly produced from Level 5, or written directly"],
      ["3","**System software**","the operating system: controls executing processes, protects system resources; assembly often passes through unchanged"],
      ["2","**Machine** (ISA level)","instructions particular to this machine's architecture; machine-language programs need no compiler, interpreter or assembler"],
      ["1","**Control**","the control unit decodes and executes instructions and moves data; **microprogrammed** or **hardwired**"],
      ["0","**Digital logic**","circuits (chips) made of gates and wires; they implement the logic of every level above"]]}},
    {h:"Microprogrammed vs hardwired control"},
    {ul:["**Microprogrammed**: a small program (microprogram) in a low-level language, stored in the control unit, interprets each machine instruction. Flexible, easier to change, slower.","**Hardwired**: hardware circuits execute the machine instructions directly. Fast, but hard to change."]},
    "Memory hook, top to bottom: **U**sers **H**ate **A**ll **S**low **M**achines, **C**omplain **D**aily (User, High-level, Assembly, System software, Machine, Control, Digital logic)."
  ],
  example:[
    "You click Save in a word processor (Level 6). The program was written in C++ (Level 5), compiled to assembly (Level 4), which the OS (Level 3) runs and lets write to disk. The CPU executes the machine instructions (Level 2) as the control unit (Level 1) sends signals through gates (Level 0)."
  ],
  exercises:[
    {q:"List the seven levels of the computer level hierarchy from Level 6 down to Level 0.",a:["6 User, 5 High-level language, 4 Assembly language, 3 System software, 2 Machine (ISA), 1 Control, 0 Digital logic."]},
    {q:"At which level do these live? (a) the operating system; (b) gates and wires; (c) Java; (d) the instruction set architecture.",a:["(a) Level 3 System software. (b) Level 0 Digital logic. (c) Level 5 High-level language. (d) Level 2 Machine."]},
    {q:"Compare microprogrammed and hardwired control units.",a:["Microprogrammed: a stored microprogram interprets each instruction; flexible and easy to change, but slower. Hardwired: circuits execute the instructions directly; faster, but changing it means redesigning hardware."]},
    {q:"What does it mean that each level is a \"virtual machine\"?",a:["Each level behaves like a machine with its own instructions. It hides the details of the levels below and calls on them to carry out its work. Only Level 0 is real hardware doing the work."]}
  ],
  real:"Java's \"write once, run anywhere\" adds an extra virtual machine (the JVM) between Level 5 and the operating system, which is why the same .class file runs on Windows and macOS.",
  visual:[{blocks:{w:300,h:300,nodes:[{id:"l6",label:"6  User",x:40,y:4,w:220,h:34},{id:"l5",label:"5  High-level language",x:40,y:46,w:220,h:34},{id:"l4",label:"4  Assembly language",x:40,y:88,w:220,h:34},{id:"l3",label:"3  System software (OS)",x:40,y:130,w:220,h:34},{id:"l2",label:"2  Machine (ISA)",x:40,y:172,w:220,h:34,hi:1},{id:"l1",label:"1  Control",x:40,y:214,w:220,h:34},{id:"l0",label:"0  Digital logic",x:40,y:256,w:220,h:34}],wires:[],cap:"The level hierarchy. Each level calls on the ones below it."}}]
},

{ id:"S3", part:"Computer systems", title:"The von Neumann model and beyond",
  nutshell:"A **von Neumann** (stored-program) computer keeps **program and data in the same memory**. It has three hardware systems — **CPU, main memory, I/O** — processes instructions **sequentially**, and has **one data path** between CPU and memory: the **von Neumann bottleneck**. It runs the **fetch–decode–execute** cycle.",
  explain:[
    "Before: on ENIAC, programming meant moving **plugs and wires** at the digital-logic level; each new problem took skilled technicians days. Mauchly and Eckert conceived of storing instructions in memory; the idea was credited to **John von Neumann**, so stored-program machines are called von Neumann architecture systems.",
    {h:"The fetch–decode–execute cycle"},
    {ol:["The control unit **fetches** the next instruction from memory, using the **program counter (PC)** to find where it is.","The instruction is **decoded** into a language the ALU understands.","Any **operands** it needs are fetched from memory into registers in the CPU.","The **ALU executes** the instruction and places the result in registers or memory."]},
    {h:"The CPU's parts"},
    {ul:["**ALU** (arithmetic logic unit): does arithmetic and logic.","**Control unit**: fetches, decodes, sends control signals.","**Registers**: tiny, fastest storage inside the CPU (e.g. PC, accumulator)."]},
    {h:"Non-von Neumann models"},
    "Improvements (special buses, floating-point units, caches) are incremental. Big jumps need to leave the classic model, usually by **adding processors**: dual processors (late 1960s), 32-processor supercomputers (1970s), 1 000 processors (1980s), IBM Blue Gene with over 1 million processors (announced 1999).",
    "**Multicore**: several CPUs (cores) on one chip, letting a computer **multitask** (browse the web while burning a CD). **Multithreaded** programs spread mini-processes (**threads**) across cores to raise throughput."
  ],
  example:[
    "Why the bottleneck matters: the CPU can add in under a nanosecond, but every instruction and every operand has to cross the same single path from memory. While data travels, the fast CPU waits. Caches (small fast memories next to the CPU) are the standard fix."
  ],
  exercises:[
    {q:"List the characteristics of a von Neumann computer.",a:["Three hardware systems: a **CPU**, a **main memory** system and an **I/O** system. Program and data stored in memory (stored program). **Sequential** instruction processing. A **single data path** between CPU and main memory, the von Neumann bottleneck."]},
    {q:"Describe the four steps of the fetch–decode–execute cycle and name the register used in the first.",a:["1) Fetch the next instruction from memory using the **program counter**. 2) Decode it. 3) Fetch operands from memory into CPU registers. 4) The ALU executes and stores the result in registers or memory."]},
    {q:"What is the von Neumann bottleneck, and name one way computers reduce its effect.",a:["The single path between CPU and memory limits how fast instructions and data reach the CPU, so the CPU waits. **Cache memory** (or wider buses, multiple paths, separate instruction/data memories) reduces it."]},
    {q:"How was ENIAC programmed, and what problem did the stored-program idea solve?",a:["By moving plugs and wires at the digital-logic level; every new problem needed rewiring that took days. Storing the program in memory means changing a program is just loading new instructions."]},
    {q:"What is the difference between a multicore processor and a multithreaded application?",a:["Multicore is **hardware**: several CPUs on one chip. Multithreading is **software**: a program split into threads that can run on several cores at once."]}
  ],
  real:"Your laptop is still a von Neumann machine at heart, with 8 or more cores and several levels of cache added to fight the bottleneck.",
  visual:[{blocks:{w:330,h:200,nodes:[{id:"cu",label:"control unit",x:10,y:20,w:110,h:40},{id:"alu",label:"ALU",x:10,y:70,w:110,h:40},{id:"reg",label:"registers (PC…)",x:10,y:120,w:110,h:40},{id:"mem",label:"main memory\nprogram + data",x:200,y:30,w:120,h:56,hi:1},{id:"io",label:"I/O system",x:200,y:120,w:120,h:40}],wires:[["cu","mem","one path"],["mem","cu"],["reg","io"]],cap:"Von Neumann model: CPU (left), one memory for program and data, I/O. The single CPU–memory path is the bottleneck."}}]
}
);
