/* Computer Architecture: foundations and number systems (Lec 1, 2, 8) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"I1", part:"Foundations", title:"What a computer is, and the layers of abstraction",
  nutshell:"A computer is a **processor** (datapath + control), **memory** and **input/output devices**. We study it through **layers of abstraction**: each layer hides the details of the one below.",
  explain:[
    "The five classic components: **datapath** (does the arithmetic), **control** (tells the datapath, memory and I/O what to do), **memory** (holds program and data), **input** and **output**.",
    "**Abstraction** means looking at a system only at the level you need. From top to bottom: application software, high-level language, assembly and machine language, the instruction set architecture (ISA), processor and memory organisation, combinational and sequential logic, Boolean logic, transistors, silicon.",
    {h:"The life of a program"},
    {ol:["Write the program in a high-level language (C, C++).","The **compiler** turns it into assembly language.","The **assembler** turns assembly into machine language (object file).","The **linker** joins several object files into one executable.","The **loader** puts the program into memory, and the processor executes it."]},
    {table:{head:["gcc command","Produces"],rows:[["gcc -E hello.c -o hello.i","preprocessed source (.i)"],["gcc -S -o hello.s hello.c","assembly code (.s), by the compiler"],["gcc -c -o hello.o hello.c","object file (.o), by the assembler"],["gcc -o hello hello.c","executable, by the linker"]]}},
    "Why it matters for software: the algorithm decides how many statements run, the language, compiler and architecture decide how many machine instructions, and the processor and memory decide how fast those instructions execute."
  ],
  example:[
    "C code a = b + c; becomes the assembly line add $s0, $s1, $s2, which the assembler turns into a 32-bit machine word such as 0x02328020. Each step is one level lower in the abstraction stack."
  ],
  exercises:[
    {q:"Name the five components of a computer and say what each does.",a:["Datapath: performs operations on data. Control: sends signals that decide what the datapath, memory and I/O do. Memory: stores program and data. Input: feeds data in (keyboard, mouse). Output: shows results (display)."]},
    {q:"Which program turns assembly language into machine code, and which one joins several object files into one program?",a:["The **assembler** turns assembly into machine code. The **linker** joins object files into one executable."]},
    {q:"Put these in order from highest to lowest abstraction level: transistors, ISA, assembly language, Boolean logic, application.",a:["Application → assembly language → ISA → Boolean logic → transistors."]}
  ],
  real:"When you press Run in an IDE, it calls the compiler, assembler and linker for you, then the OS loader starts your program. Every app on your phone went through the same pipeline.",
  visual:[{blocks:{w:320,h:210,nodes:[{id:"c",label:"C program\n(.c)",x:10,y:10,w:90,h:44},{id:"s",label:"assembly\n(.s)",x:115,y:10,w:90,h:44},{id:"o",label:"object\n(.o)",x:220,y:10,w:90,h:44},{id:"e",label:"executable",x:220,y:84,w:90,h:40},{id:"m",label:"memory",x:115,y:84,w:90,h:40},{id:"p",label:"processor\nexecutes",x:10,y:84,w:90,h:44,hi:1},{id:"lib",label:"other .o files",x:220,y:158,w:90,h:40}],
    wires:[["c","s","compile"],["s","o","assemble"],["o","e","link"],["lib","e"],["e","m","load"],["m","p"]],cap:"The life of a program: compile, assemble, link, load, execute."}}]
},

{ id:"I2", part:"Foundations", title:"Von Neumann architecture and the instruction cycle",
  nutshell:"In the **von Neumann** (stored-program) design, **program and data both live in memory**. The processor repeats one cycle forever: **fetch** an instruction, **decode** it, **get operands**, **execute**, **store the result**.",
  explain:[
    "Proposed by John von Neumann and others in 1945. Components: processor (control, datapath, registers, cache), memory, and devices, connected by **buses**.",
    "**Computer organization** is the electronic engineer's view (how the hardware is built). **Computer architecture** is the assembly programmer's view: what the machine can do, seen from above.",
    "The **instruction set architecture (ISA)** is the interface between hardware and software: the set of instructions a programmer or compiler can use. One ISA can have many hardware implementations (x86: from the 80486 to Core i9 and AMD chips; MIPS: R2000 to R10000; ARM: v1 to Cortex).",
    {table:{head:["ISA","Where it is used"],rows:[["x86-32 (IA-32)","dominates PCs"],["MIPS","the classic RISC example in architecture courses"],["ARM","the most popular embedded and phone chip"]]}}
  ],
  example:[
    "The lecture's walkthrough of res = res + i in a loop: load i and res from memory into registers r0, r1 (memory is slow, registers are fast), add r1 ← r1 + r0, add r0 ← r0 + 1, branch back if r0 < 10, and finally store the registers back to memory. That shows all three instruction types: **memory**, **calculation** and **control flow**."
  ],
  exercises:[
    {q:"What does \"stored-program concept\" mean?",a:["Instructions and data are both stored in the same memory, so a program can be loaded and changed like data."]},
    {q:"List the steps of the instruction execution cycle.",a:["Fetch the next instruction from memory, decode it, fetch the operands, execute it, store the result. Then repeat with the next instruction."]},
    {q:"Why does the processor copy values into registers instead of working directly on memory?",a:["Memory access is slow. Registers are tiny but very fast storage inside the processor, so arithmetic works on registers and only load/store instructions touch memory (the load-store model)."]}
  ],
  real:"Your laptop's CPU runs this fetch–decode–execute loop billions of times per second. A 3 GHz processor gets about 3 billion clock ticks each second to do it.",
  visual:[{blocks:{w:320,h:170,nodes:[{id:"f",label:"Fetch",x:10,y:20,w:84,h:40},{id:"d",label:"Decode",x:118,y:20,w:84,h:40},{id:"o",label:"Get operands",x:226,y:20,w:88,h:40},{id:"x",label:"Execute",x:226,y:110,w:88,h:40,hi:1},{id:"s",label:"Store result",x:118,y:110,w:84,h:40},{id:"n",label:"next PC",x:10,y:110,w:84,h:40}],
    wires:[["f","d"],["d","o"],["o","x"],["x","s"],["s","n"],["n","f"]],cap:"The instruction cycle repeats for every instruction."}}]
},

{ id:"N1", part:"Number systems", title:"Bits, bytes and positional number systems",
  nutshell:"A number system with **base (radix) R** uses digits 0 … R−1, and each position is worth a **power of R**. With **N bits** you can represent **2ᴺ** values; to represent M values you need **⌈log₂ M⌉** bits.",
  explain:[
    "**Bit** = binary digit (0/1). **Nibble** = 4 bits. **Byte** = 8 bits. **Word** = a multiple of bytes (2, 4 or 8 bytes) that depends on the machine.",
    "**Weighted-positional:** (aₙ … a₀ . f₁ … fₘ)_R = aₙ·Rⁿ + … + a₀·R⁰ + f₁·R⁻¹ + … + fₘ·R⁻ᵐ.",
    {table:{head:["System","Base","Digits","C prefix"],rows:[["Binary","2","0, 1","0b (some compilers)"],["Octal","8","0–7","leading 0"],["Decimal","10","0–9","none"],["Hexadecimal","16","0–9, A–F","0x"]]}},
    {table:{head:["Bits","Values"],rows:[["2","4 (00, 01, 10, 11)"],["3","8"],["4","16"],["5","32"],["10","1024"]]}}
  ],
  example:[
    "(593.68)₁₀ = 5·10² + 9·10¹ + 3·10⁰ + 6·10⁻¹ + 8·10⁻².",
    "Memory addressing (lecture): 2¹⁰ bytes of memory with 4 bytes per word gives 2¹⁰ / 4 = **256 words**, and addresses need 10 bits."
  ],
  exercises:[
    {q:"How many bits do you need to give every student in a class of 50 a different code?",a:["2⁵ = 32 < 50 ≤ 64 = 2⁶, so **6 bits**."]},
    {q:"How many different values can 12 bits represent?",a:["2¹² = **4096**."]},
    {q:"A memory has 2¹⁶ bytes and each word is 4 bytes. How many words are there?",a:["2¹⁶ / 2² = 2¹⁴ = **16 384 words**."]}
  ],
  real:"A colour on a screen is often 24 bits (8 for red, 8 green, 8 blue), giving 2²⁴ ≈ 16.7 million colours.",
  visual:[{bits:{U:["2⁷","2⁶","2⁵","2⁴","2³","2²","2¹","2⁰"],rows:[["58 =",["2⁵","2⁴","2³","2¹"]],["18 =",["2⁴","2¹"]],["9 =",["2³","2⁰"]]],cap:"Each column is a power of 2. A filled cell is a 1 bit: 58 = 32 + 16 + 8 + 2 = 00111010."}}]
},

{ id:"N2", part:"Number systems", title:"Converting between decimal and base R",
  nutshell:"**Base R → decimal:** multiply each digit by its weight and add. **Decimal → base R:** divide the whole part by R repeatedly (remainders, read bottom-up) and multiply the fraction by R repeatedly (carries, read top-down).",
  explain:[
    {h:"Decimal to binary"},
    {ul:["**Sum-of-weights:** find powers of 2 that add up to the number. 9 = 8 + 1 = 1001₂.","**Repeated division by 2** (whole part): the first remainder is the **LSB**, the last is the **MSB**.","**Repeated multiplication by 2** (fraction): the first carry is the **MSB** of the fraction, the last is the LSB. Stop when the fraction is 0 or you have enough digits."]},
    "For another base R, divide or multiply by R instead of 2. Between two non-decimal bases you can always go through decimal."
  ],
  example:[
    "**43 → binary:** 43/2 = 21 r **1** (LSB), 21/2 = 10 r 1, 10/2 = 5 r 0, 5/2 = 2 r 1, 2/2 = 1 r 0, 1/2 = 0 r **1** (MSB). Reading upward: **101011₂**.",
    "**0.3125 → binary:** 0.3125×2 = 0.625 → 0, 0.625×2 = 1.25 → 1, 0.25×2 = 0.5 → 0, 0.5×2 = 1.0 → 1. Reading down: **0.0101₂**.",
    "**Base R to decimal (lecture):** 1101.101₂ = 8 + 4 + 1 + 0.5 + 0.125 = **13.625**."
  ],
  exercises:[
    {q:"Convert 572.6₈, 2A.8₁₆ and 341.24₅ to decimal.",a:["572.6₈ = 5·64 + 7·8 + 2 + 6/8 = **378.75**.","2A.8₁₆ = 2·16 + 10 + 8/16 = **42.5**.","341.24₅ = 3·25 + 4·5 + 1 + 2/5 + 4/25 = **96.56**."]},
    {q:"Convert 58 and 0.625 to binary.",a:["58 = 32 + 16 + 8 + 2 = **111010₂**.","0.625 = 0.5 + 0.125 = **0.101₂**."]},
    {q:"Convert 100 to base 5.",a:["100/5 = 20 r 0, 20/5 = 4 r 0, 4/5 = 0 r 4. Reading upward: **400₅** (check: 4·25 = 100)."]},
    {q:"Convert 0.1 to binary with 6 fractional bits. Why does it never end?",a:["0.2→0, 0.4→0, 0.8→0, 1.6→1 (keep 0.6), 1.2→1 (keep 0.2), 0.4→0: **0.000110₂** and the pattern 0011 repeats forever.","0.1 = 1/10 and 10 has the factor 5, which is not a power of 2, so the binary expansion cannot terminate."]}
  ],
  tools:["base"],
  real:"This is why 0.1 + 0.2 in most programming languages prints 0.30000000000000004: 0.1 has no exact binary form.",
  visual:[{table:{cls:"mat",head:["43 ÷ 2","quotient","remainder"],rows:[["43","21","1  ← LSB"],["21","10","1"],["10","5","0"],["5","2","1"],["2","1","0"],["1","0","1  ← MSB"]]}},{code:{text:"read the remainders bottom-up:\n43 = 101011 (base 2)",cap:"Repeated division by 2."}}]
},

{ id:"N3", part:"Number systems", title:"Binary ↔ octal and hexadecimal shortcuts",
  nutshell:"Since 8 = 2³ and 16 = 2⁴, group binary digits in **3s for octal** and **4s for hex**, starting **from the binary point** outward. Going back, replace each digit by its 3 or 4 bits.",
  explain:[
    "Pad with zeros on the left of the whole part and on the right of the fraction to complete the groups.",
    {table:{head:["Hex","Binary","Hex","Binary"],rows:[["0","0000","8","1000"],["1","0001","9","1001"],["2","0010","A","1010"],["3","0011","B","1011"],["4","0100","C","1100"],["5","0101","D","1101"],["6","0110","E","1110"],["7","0111","F","1111"]]}}
  ],
  example:[
    "**Binary → octal (lecture):** 10 111 011 001 . 101 110₂ = **2731.56₈**.",
    "**Binary → hex:** 101 1101 1001 . 1011 1₂ = 0101 1101 1001 . 1011 1000 = **5D9.B8₁₆**.",
    "So 2731.56₈ and 5D9.B8₁₆ are the same number (1497.71875)."
  ],
  exercises:[
    {q:"Convert 2731.56₈ to binary.",a:["2 → 010, 7 → 111, 3 → 011, 1 → 001, 5 → 101, 6 → 110: **10111011001.10111₂**."]},
    {q:"Convert 5D9.B8₁₆ to binary.",a:["5 → 0101, D → 1101, 9 → 1001, B → 1011, 8 → 1000: **10111011001.10111₂** (same number as above)."]},
    {q:"Convert 0x3F7 to octal without going through decimal.",a:["0x3F7 = 0011 1111 0111₂ = 001 111 110 111 = **1767₈**."]}
  ],
  tools:["base"],
  real:"Hex is how programmers read raw memory and colours: #FF8800 in CSS is 1111 1111 · 1000 1000 · 0000 0000 for red, green, blue.",
  visual:[{bitfield:{fields:[{name:"5",w:4,val:"0101"},{name:"D",w:4,val:"1101"},{name:"9",w:4,val:"1001"},{name:".",w:1,val:"."},{name:"B",w:4,val:"1011"},{name:"8",w:4,val:"1000"}],cap:"Each hex digit is exactly one group of 4 bits, counted from the binary point."}}]
},

{ id:"N4", part:"Number systems", title:"Signed numbers: sign-and-magnitude and 1s complement",
  nutshell:"**Sign-and-magnitude:** the first bit is the sign (0 = +, 1 = −), the rest is the size. **1s complement:** to negate, **invert every bit** (−x = 2ⁿ − x − 1). Both have **two zeros** and range −(2ⁿ⁻¹ − 1) … 2ⁿ⁻¹ − 1.",
  explain:[
    "**Unsigned** numbers are only ≥ 0. **Signed** numbers need a representation for negatives: sign-and-magnitude, 1s complement or 2s complement (next topic).",
    {table:{head:["8-bit","Sign-and-magnitude","1s complement"],rows:[["Largest","01111111 = +127","01111111 = +127"],["Smallest","11111111 = −127","10000000 = −127"],["Zeros","00000000 and 10000000","00000000 and 11111111"],["Negate","flip the sign bit","flip all bits"]]}},
    {h:"1s complement addition A + B"},
    {ol:["Add the two numbers in binary.","If there is a carry out of the MSB, **add 1 to the result** (end-around carry).","Overflow if the result has the opposite sign to A and B (when A and B have the same sign)."]},
    "Subtraction: A − B = A + (−B), so take the 1s complement of B and add."
  ],
  example:[
    "−12 in 8-bit 1s complement: 2⁸ − 12 − 1 = 243 = **11110011** (= 00001100 with every bit flipped).",
    "4-bit: −2 + −5 = 1101 + 1010 = 1 0111. The carry out is added back: 0111 + 1 = **1000** = −7 ✓."
  ],
  exercises:[
    {q:"Decode the 8-bit sign-and-magnitude numbers 00110100 and 10010011.",a:["00110100 = +110100₂ = **+52**.","10010011 = −0010011₂ = **−19**."]},
    {q:"Write −80 in 8-bit 1s complement.",a:["80 = 01010000. Flip every bit: **10101111**."]},
    {q:"What range can an n-bit sign-and-magnitude number represent?",a:["−(2ⁿ⁻¹ − 1) to +(2ⁿ⁻¹ − 1). For 8 bits: −127 … +127."]},
    {q:"Compute −3 + −7 in 4-bit 1s complement and decide whether it overflows.",a:["1100 + 1000 = 1 0100, add the end-around carry: 0101 = +5.","Both inputs are negative but the result is positive, so it **overflows** (−10 is outside −7 … 7)."]}
  ],
  tools:["signed"],
  real:"Sign-and-magnitude survives in floating-point numbers: the sign bit of a float works exactly like this, which is why +0.0 and −0.0 both exist in IEEE 754.",
  visual:[{table:{head:["Value","Sign-mag","1s","2s"],rows:[["+7","0111","0111","0111"],["+1","0001","0001","0001"],["+0","0000","0000","0000"],["−0","1000","1111","—"],["−1","1001","1110","1111"],["−7","1111","1000","1001"],["−8","—","—","1000"]]}}]
},

{ id:"N5", part:"Number systems", title:"2s complement",
  nutshell:"To negate in **2s complement**, **invert all bits and add 1** (−x = 2ⁿ − x). There is only **one zero**, and n bits cover **−2ⁿ⁻¹ … 2ⁿ⁻¹ − 1**. This is what real computers use for integers.",
  explain:[
    "The MSB is still the sign bit: 0 for positive, 1 for negative. In 8 bits: largest 01111111 = +127, smallest **10000000 = −128**, zero 00000000.",
    "Why it wins: one zero, and plain binary addition works for both signs, so the same adder circuit handles signed and unsigned numbers.",
    "A quick way to read a negative 2s-complement number: the MSB is worth **−2ⁿ⁻¹**. For 4 bits, 1011 = −8 + 2 + 1 = −5.",
    "**Fractions:** complement every bit; for 2s complement add 1 in the **last** position. Negating 0101.01 gives 1010.10 in 1s complement and **1010.11** in 2s complement."
  ],
  example:[
    "−12 in 8 bits: 2⁸ − 12 = 244 = **11110100**. Same result by rule: 00001100 → invert 11110011 → add 1 → 11110100.",
    "−14: 00001110 → 11110001 (1s) → **11110010** (2s)."
  ],
  exercises:[
    {q:"Write −80 in 8-bit 2s complement.",a:["80 = 01010000 → invert 10101111 → add 1: **10110000**."]},
    {q:"What decimal value is the 8-bit 2s-complement number 11101100?",a:["MSB weight −128: −128 + 64 + 32 + 8 + 4 = **−20**.","Or negate it: 00010011 + 1 = 00010100 = 20, so the value is −20."]},
    {q:"What is the range of a 16-bit 2s-complement number?",a:["−2¹⁵ … 2¹⁵ − 1 = **−32 768 … 32 767**."]},
    {q:"Negate 0101.01 in 2s complement.",a:["Invert: 1010.10, then add 1 in the last place (2⁻²): **1010.11**."]}
  ],
  tools:["signed"],
  real:"An int in C or Java is 32-bit 2s complement. Adding 1 to 2 147 483 647 gives −2 147 483 648, the overflow you may have met in programming contests.",
  visual:[{dots:{from:-8,to:7,yes:[],no:[],cap:"4-bit 2s complement covers −8 … 7: 16 values, with one more negative than positive."}},{bitfield:{fields:[{name:"−8",w:1,val:"1"},{name:"4",w:1,val:"0"},{name:"2",w:1,val:"1"},{name:"1",w:1,val:"1"}],cap:"1011 = −8 + 2 + 1 = −5. The MSB has negative weight."}}]
},

{ id:"N6", part:"Number systems", title:"2s complement addition, subtraction and overflow",
  nutshell:"Add normally and **ignore the carry out of the MSB**. **Overflow** happens when the true result does not fit: **positive + positive gives negative**, or **negative + negative gives positive** (equivalently, carry into the MSB ≠ carry out of it).",
  explain:[
    {ol:["Add the two numbers in binary.","Discard any carry out of the MSB.","Check for overflow: only possible when both operands have the same sign."]},
    "Subtraction: A − B = A + (2s complement of B).",
    {note:"A carry out of the MSB is **not** overflow by itself. 6 + (−3) = 0110 + 1101 = 1 0011: the carry is discarded and 0011 = 3 is correct."}
  ],
  example:[
    {table:{head:["4-bit sum","Binary","Result","Overflow?"],rows:[["3 + 4","0011 + 0100","0111 = 7","no"],["−2 + −6","1110 + 1010","1 1000 → 1000 = −8","no"],["6 + −3","0110 + 1101","1 0011 → 0011 = 3","no"],["4 + −7","0100 + 1001","1101 = −3","no"],["−3 + −6","1101 + 1010","1 0111 → 0111 = +7","**yes** (−9 too small)"],["5 + 6","0101 + 0110","1011 = −5","**yes** (11 too big)"]]}}
  ],
  exercises:[
    {q:"In 4-bit 2s complement, compute 5 + 6 and −7 + −3. Which overflow?",a:["0101 + 0110 = 1011 = −5: two positives gave a negative, **overflow**.","1001 + 1101 = 1 0110 → 0110 = +6: two negatives gave a positive, **overflow**."]},
    {q:"Compute 4 − 7 in 4-bit 2s complement.",a:["−7 = 1001. 0100 + 1001 = 1101 = **−3**, no overflow."]},
    {q:"Can adding a positive and a negative number ever overflow? Why?",a:["No. The result lies between the two operands, so it is always in range."]}
  ],
  tools:["signed"],
  real:"The famous 1996 Ariane 5 rocket failure came from converting a 64-bit float into a 16-bit signed integer that overflowed.",
  visual:[{code:{text:"  carry  0110\n    -3   1101\n  +  -6   1010\n  ---------\n       1 0111   discard carry → 0111 = +7 ✗\ncarry into MSB = 0, carry out = 1 → OVERFLOW",cap:"Overflow shows up as different carries into and out of the MSB."}}]
},

{ id:"N7", part:"Number systems", title:"Fixed-point and floating-point numbers",
  nutshell:"**Fixed point:** the binary point is at an agreed position. **Floating point:** store **sign, mantissa and exponent**, value = ± mantissa × 2^exponent, with the mantissa **normalised** (0.1xxxx, the first fraction bit is 1).",
  explain:[
    "Fixed point with 2 fraction bits in 2s complement: 011010.11 = **26.75** and 111110.11 = −000001.01 = **−1.25**.",
    "Floating point gives a huge range: 0.23 × 10²³ or 0.5 × 10⁻³⁷ in the same format.",
    "**Normalised mantissa:** integer part 0, first fraction bit 1. Example: 0.01101 × 2⁴ → **0.1101 × 2³**.",
    "**Trade-off:** more mantissa bits give better precision; more exponent bits give a larger range.",
    "The exponent is stored in 1s complement, 2s complement or excess (biased) format."
  ],
  example:[
    "**−6.5** with a 1-bit sign, 5-bit mantissa and 4-bit exponent: −6.5 = −110.1₂ = −0.11010 × 2³. Sign 1, mantissa 11010, exponent 3 = 0011 → **1 11010 0011**.",
    "**0.1875** = 0.0011₂ = 0.11 × 2⁻². Sign 0, mantissa 11000; exponent −2 is 1101 in 1s complement and 1110 in 2s complement → **0 11000 1101** or **0 11000 1110**."
  ],
  exercises:[
    {q:"Normalise 101011.0110 × 2⁻⁴.",a:["Move the point 6 places left: 0.1010110110 × 2⁶ × 2⁻⁴ = **0.1010110110 × 2²**."]},
    {q:"Store +5.75 with a 1-bit sign, 5-bit normalised mantissa and 4-bit 2s-complement exponent.",a:["5.75 = 101.11₂ = 0.10111 × 2³. Sign 0, mantissa 10111, exponent 0011: **0 10111 0011**."]},
    {q:"What decimal value does the fixed-point 2s-complement number 111110.11 represent (2 fraction bits)?",a:["Negate: 000001.01 = 1.25, so the value is **−1.25**."]}
  ],
  tools:["base"],
  real:"Games and 3D graphics use 32-bit floats; banking software avoids them and uses fixed-point or decimal types, because money must not pick up rounding errors.",
  visual:[{bitfield:{fields:[{name:"sign",w:1,val:"1"},{name:"mantissa (normalised)",w:5,val:"11010"},{name:"exponent",w:4,val:"0011"}],cap:"−6.5 = −0.11010 × 2³ in the lecture's 1 + 5 + 4 bit format."}}]
},

{ id:"N8", part:"Number systems", title:"Codes: BCD, ASCII and parity",
  nutshell:"**BCD** stores each decimal digit as its own 4 bits. **ASCII** codes characters in 7 bits. A **parity bit** makes the number of 1s even (even parity) or odd (odd parity), which detects any **odd** number of bit errors.",
  explain:[
    "**BCD:** 0 = 0000 … 9 = 1001. Codes 1010–1111 are unused and count as errors. Easy to convert, harder to do arithmetic with. Good for keypads and displays. BCD is **not** the same as binary: 234 = 0010 0011 0100 in BCD but 11101010 in binary.",
    "**ASCII:** 7 bits plus an optional parity bit. '0' = 0110000, 'A' = 1000001, 'a' = 1100001. Digits '0'–'9' are 0x30–0x39, so the digit value is the code minus 0x30. Unicode extends this to every script, including Vietnamese.",
    "**Parity** detects odd numbers of errors only. With odd parity, 10011 → 10001 (one flip) is detected, but 10011 → 10101 (two flips) is not.",
    "Parity on a block: add a parity bit to every row **and** every column. A single error then shows up in one row and one column, which pinpoints it."
  ],
  example:[
    "(7093)₁₀ = **0111 0000 1001 0011** BCD. (1001 0100 0111 0010)BCD = **9472**.",
    "Odd parity for 'A' = 1000001 (two 1s): the parity bit is **1**, making three 1s."
  ],
  exercises:[
    {q:"Write 86 and 409 in BCD.",a:["86 = **1000 0110**. 409 = **0100 0000 1001**."]},
    {q:"Which decimal number is 0010 0101 0111 in BCD, and is 1100 0011 a valid BCD number?",a:["0010 0101 0111 = **257**.","1100 is not a decimal digit (it would be 12), so 1100 0011 is **not valid** BCD."]},
    {q:"Give the even-parity bit for the 7-bit ASCII codes of 'B' (1000010) and 'C' (1000011).",a:["'B' has two 1s, already even: parity bit **0**.","'C' has three 1s: parity bit **1**."]},
    {q:"With odd parity, can the received word 1011 0 be correct?",a:["It has three 1s (odd), so it passes the check. But a two-bit error would also pass, so parity cannot prove the word is correct."]}
  ],
  real:"Digital clocks and calculators drive their 7-segment displays from BCD, and ASCII codes are still the first 128 characters of the UTF-8 text in every web page.",
  visual:[{bitfield:{fields:[{name:"7",w:4,val:"0111"},{name:"0",w:4,val:"0000"},{name:"9",w:4,val:"1001"},{name:"3",w:4,val:"0011"}],cap:"BCD: one 4-bit group per decimal digit of 7093."}}]
}

);
