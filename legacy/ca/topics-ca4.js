/* Computer Architecture: MIPS assembly and encoding (Lec 10 parts 1-3) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"P1", part:"MIPS assembly", title:"ISA, assembly and machine code",
  nutshell:"The **ISA** is everything a programmer needs to know to make machine code work: the instructions, registers, memory model and formats. **Assembly** is the human-readable form of **machine code**; the assembler translates one into the other. MIPS is a **load-store** RISC ISA with fixed 32-bit instructions.",
  explain:[
    "Machine code is binary (for example 1000110010100000) and tedious for people. Assembly writes the same instruction as add A, B. When counting performance, only real instructions count, not pseudo-instructions.",
    "The ISA lets designers talk about what the machine does independently of how the hardware does it: the x86 ISA ran on everything from the 80386 (1985) to the Pentium 4 (2005) and later.",
    "Three kinds of instructions, from the lecture's loop walkthrough: **memory** (move values between memory and registers), **calculation** (arithmetic and logic on registers), **control flow** (change the next instruction: branches and jumps).",
    "MIPS line format: at most one instruction per line, comments after #. add $t0, $s1, $s2 # $t0 ← $s1 + $s2."
  ],
  example:[
    "C code: for (i = 1; i < 10; i++) res = res + i;",
    {code:{text:"r0 ← load i          # memory\nr1 ← load res        # memory\nloop: r1 ← r1 + r0   # calculation\n      r0 ← r0 + 1    # calculation\n      if r0 < 10 goto loop   # control flow\ni ← store r0         # memory\nres ← store r1       # memory",cap:"The lecture's assembly-like walkthrough. After the loop r0 = 10 and r1 = 45."}}
  ],
  exercises:[
    {q:"Classify each as memory, calculation or control flow: lw, add, beq, sll, sw, j.",a:["Memory: lw, sw. Calculation: add, sll. Control flow: beq, j."]},
    {q:"What is the final value of res in the walkthrough, starting from res = 0?",a:["1 + 2 + … + 9 = **45**."]},
    {q:"Why does MIPS use fixed-length 32-bit instructions?",a:["Regular formats keep the processor simple: every instruction is fetched the same way and the fields sit in the same places, which makes decoding fast."]}
  ],
  real:"MIPS lives on in routers, game consoles (PlayStation 1 and 2) and teaching. Its design ideas led to RISC-V and influenced ARM, which runs most phones.",
  visual:[{blocks:{w:320,h:150,nodes:[{id:"c",label:"C: a = b + c",x:8,y:10,w:130,h:36},{id:"asm",label:"add $s0,$s1,$s2",x:176,y:10,w:136,h:36},{id:"mc",label:"0x02328020",x:176,y:96,w:136,h:36,hi:1},{id:"cpu",label:"processor",x:8,y:96,w:130,h:36}],wires:[["c","asm","compiler"],["asm","mc","assembler"],["mc","cpu","execute"]],cap:"One statement on its way down the abstraction levels."}}]
},

{ id:"P2", part:"MIPS assembly", title:"Registers, memory and word alignment",
  nutshell:"MIPS has **32 registers of 32 bits** ($0–$31, with names like $s0, $t0). Memory is a big **byte-addressed** array; a **word is 4 bytes**, and a word access must be **aligned**: its address must be a **multiple of 4**.",
  explain:[
    {table:{head:["Name","Number","Use"],rows:[["$zero","0","always 0"],["$v0–$v1","2–3","function results"],["$a0–$a3","4–7","arguments"],["$t0–$t7","8–15","temporaries"],["$s0–$s7","16–23","saved values (program variables)"],["$t8–$t9","24–25","more temporaries"],["$gp, $sp, $fp, $ra","28, 29, 30, 31","global, stack, frame pointers, return address"]]}},
    "With a k-bit address the address space has 2ᵏ locations. MIPS addresses are 32 bits.",
    "**Registers have no type.** A register just holds 32 bits; the instruction decides whether they are a number or an address: in add $t2, $t1, $t0 they are data, in lw $t2, 0($t0) $t0 is an address.",
    "**Alignment check:** an address is a multiple of 4 exactly when its **last two bits are 00**."
  ],
  example:[
    "Words start at byte addresses 0, 4, 8, 12, … A word at address 8000 occupies bytes 8000–8003, and the next word is at **8004**, not 8001."
  ],
  exercises:[
    {q:"Which of these addresses can hold an aligned word: 4000, 4002, 0x100C, 0x1006?",a:["4000 = 4·1000 ✓. 4002 ✗. 0x100C ends in binary 1100 ✓. 0x1006 ends in 0110 ✗."]},
    {q:"The base address of int array A is in $s3. At what offset is A[10]?",a:["Each element is 4 bytes: 10 × 4 = **40**, so A[10] is at 40($s3)."]},
    {q:"Why does MIPS have a register that always holds 0?",a:["Zero is used constantly (clearing, copying, comparing), and $zero gives it for free: move $s0, $s1 is really add $s0, $s1, $zero."]}
  ],
  real:"The same alignment rule exists on modern CPUs: misaligned accesses are slower or cause a crash, which is why C compilers pad structs.",
  visual:[{table:{cls:"mat",head:["address","byte","word"],rows:[["8000","byte 0","word at 8000"],["8001","byte 1","│"],["8002","byte 2","│"],["8003","byte 3","┘"],["8004","byte 0","word at 8004"],["8005","byte 1","│"]]}},{code:{text:"aligned?  address mod 4 == 0\n          ⇔ last two bits are 00",cap:"Word alignment in one line."}}]
},

{ id:"P3", part:"MIPS assembly", title:"Arithmetic and logical instructions",
  nutshell:"MIPS arithmetic is **register to register** with **3 operands**: add/sub rd, rs, rt means rd ← rs ± rt. **addi** adds a 16-bit signed constant. Logical instructions work on the **raw bits**: sll, srl, and, or, nor, xor and their immediate forms.",
  explain:[
    "One instruction takes at most two sources, so complex expressions are split using temporaries $t0–$t9.",
    "addi's constant is 16-bit 2s complement: **−2¹⁵ … 2¹⁵ − 1**. There is no subi; use addi with a negative constant.",
    "**Shifts:** sll $t2, $s0, 4 moves every bit 4 places left and fills with 0s. Shifting left by k multiplies by 2ᵏ, shifting right (srl, unsigned) divides by 2ᵏ, and both are faster than multiply/divide. The shift amount is 5 bits (0–31).",
    "**Masking:** and with a mask keeps the bits where the mask is 1 and clears the rest. or with a mask forces bits to 1. andi/ori zero-extend their 16-bit constant.",
    "**NOT:** MIPS has none. Use nor $t0, $t1, $zero, since (x + 0)' = x'. XOR with all 1s also works, but needs a register holding −1, because xori's constant is only 16 bits."
  ],
  example:[
    "f = (g + h) − (i + j), with f, g, h, i, j in $s0–$s4:",
    {code:{text:"add $t0, $s1, $s2    # t0 = g + h\nadd $t1, $s3, $s4    # t1 = i + j\nsub $s0, $t0, $t1    # f = t0 - t1"}},
    "a = a * 8 → **sll $s0, $s0, 3**."
  ],
  exercises:[
    {q:"Translate z = a + b + c + d with a, b, c, d in $s0–$s3 and z in $s4.",a:[{code:{text:"add $t0, $s0, $s1   # a + b\nadd $t0, $t0, $s2   # + c\nadd $s4, $t0, $s3   # z = ... + d"}}]},
    {q:"Translate z = (a − b) + c with a, b, c in $s0–$s2 and z in $s3.",a:[{code:{text:"sub $t0, $s0, $s1\nadd $s3, $t0, $s2"}}]},
    {q:"Lecture exercise: you want only the last 12 bits of $t1 = 0000 1001 1100 0011 0101 1101 1001 1100. Which mask, and what is the result?",a:["Mask **0x00000FFF** (twelve 1s): andi $t0, $t1, 0xFFF.","Result: 0000 0000 0000 0000 0000 **1101 1001 1100** = 0x00000D9C."]},
    {q:"How do you compute NOT $t1 into $t0?",a:["**nor $t0, $t1, $zero**."]}
  ],
  tools:["mips"],
  real:"Bit masks are everywhere in systems code: Unix file permissions (chmod 755), network subnet masks (255.255.255.0) and graphics colour channels all use and/or masks.",
  visual:[{bitfield:{fields:[{name:"bits 31–12: cleared by mask 0s",w:20,val:"0000 0000 0000 0000 0000"},{name:"bits 11–0: kept by mask 1s",w:12,val:"1101 1001 1100"}],hex:"0x00000D9C",cap:"andi $t0, $t1, 0xFFF keeps only the last 12 bits."}},{bitfield:{fields:[{name:"before",w:8,val:"0000 1001"},{name:"after sll 4",w:8,val:"1001 0000"}],cap:"sll by 4 shifts left and fills with zeros: ×16."}}]
},

{ id:"P4", part:"MIPS assembly", title:"Memory instructions and arrays",
  nutshell:"Only **load and store** touch memory. **lw $t0, k($s)** loads the word at address $s + k; **sw $t0, k($s)** stores $t0 there. For an int array, element **A[i] is at base + 4·i**.",
  explain:[
    "lb/sb move one byte instead of a word. Others exist (lh, sh, unaligned ulw/usw pseudo-instructions), but the course focuses on lw/sw.",
    "Offset + base must be a multiple of 4 for lw/sw.",
    {note:"Common error: thinking the next word is at address + 1. With byte addressing, consecutive words differ by **4**."},
    "Index in a register: compute the address first: sll $t1, $s4, 2 (i × 4), add $t1, $s3, $t1, then lw $t0, 0($t1)."
  ],
  example:[
    "A[7] = h + A[10], with h in $s2 and the base of A in $s3:",
    {code:{text:"lw  $t0, 40($s3)     # t0 = A[10]\nadd $t0, $s2, $t0    # t0 = h + A[10]\nsw  $t0, 28($s3)     # A[7] = t0"}},
    "lw $t0, 4($s0) with $s0 = 8000 reads the word at **8004**."
  ],
  exercises:[
    {q:"Translate A[3] = h + A[1] (h in $s2, base of A in $s3).",a:[{code:{text:"lw  $t0, 4($s3)\nadd $t0, $s2, $t0\nsw  $t0, 12($s3)"}}]},
    {q:"Explain each line of the lecture's swap(v, k): sll $2,$5,2 / add $2,$4,$2 / lw $15,0($2) / lw $16,4($2) / sw $16,0($2) / sw $15,4($2).",a:["$2 = k·4, then $2 = address of v[k]. Load v[k] into $15 and v[k+1] into $16. Store them back the other way round: v[k] = old v[k+1], v[k+1] = old v[k]."]},
    {q:"Translate g = A[i] with g in $s1, i in $s4 and the base of A in $s3.",a:[{code:{text:"sll $t1, $s4, 2      # i * 4\nadd $t1, $s3, $t1    # &A[i]\nlw  $s1, 0($t1)      # g = A[i]"}}]}
  ],
  tools:["mips"],
  real:"Every array access in your C or Java code compiles to this base + index × size pattern; it is why array indexing is so fast.",
  visual:[{table:{cls:"mat",head:["address","contents"],rows:[["$s3 + 0","A[0]"],["$s3 + 4","A[1]"],["$s3 + 8","A[2]"],["$s3 + 12","A[3]"],["…","…"],["$s3 + 40","A[10]"]]}}]
},

{ id:"P5", part:"MIPS assembly", title:"Branches, jumps, if-else and loops",
  nutshell:"**beq rs, rt, L** jumps to label L if rs = rt; **bne** if rs ≠ rt; **j L** always jumps. **slt rd, rs, rt** sets rd = 1 if rs < rt. Every if-else and loop is built from these; a common trick is to **invert the condition** to skip code.",
  explain:[
    "beq/bne are **conditional branches**; j is an **unconditional jump** (like goto).",
    "There is no real blt (branch if less than). blt $s1, $s2, L is a **pseudo-instruction** the assembler turns into slt $t0, $s1, $s2 followed by bne $t0, $zero, L. Likewise bge, ble, bgt.",
    "**Loop pattern:** initialise the counter and pointers; label; compute the address, load, do the work; update the counter or pointer; compare and branch.",
    "**Average CPI** (cycles per instruction) = total clock cycles / number of instructions executed."
  ],
  example:[
    "if (i == j) f = g + h; else f = g − h; (f, g, h, i, j in $s0–$s4):",
    {code:{text:"      bne $s3, $s4, Else   # i != j → else part\n      add $s0, $s1, $s2    # f = g + h\n      j   Exit\nElse: sub $s0, $s1, $s2    # f = g - h\nExit:"}},
    "**Count zeros in A[40] (lecture, version 2)** walks a pointer instead of an index, which saves the sll and add on every iteration."
  ],
  exercises:[
    {q:"Lecture exercise: what C statement is beq $s1, $s2, Exit / add $s0, $zero, $zero / Exit: (f in $s0, i in $s1, j in $s2)?",a:["**if (i != j) f = 0;**"]},
    {q:"Translate while (j == k) i = i + 1; with i, j, k in $s3, $s4, $s5.",a:[{code:{text:"Loop: bne  $s4, $s5, Exit\n      addi $s3, $s3, 1\n      j    Loop\nExit:"}}]},
    {q:"Exercise 2: translate for (i = 0; i < 10; i++) a = a + 5; with i in $s0 and a in $s2.",a:[{code:{text:"      addi $s0, $zero, 0     # i = 0\n      addi $t0, $zero, 10    # limit\nLoop: beq  $s0, $t0, Exit    # stop when i == 10\n      addi $s2, $s2, 5       # a = a + 5\n      addi $s0, $s0, 1       # i++\n      j    Loop\nExit:"}}]},
    {q:"Exercise 3: addi $t1,$zero,10 / add $t1,$t1,$t1 / addi $t2,$zero,10 / Loop1: addi $t2,$t2,10 / addi $t1,$t1,−1 / beq $t1,$zero,Loop1. How many instructions run, and what is $t2 at the end?",a:["$t1 = 20 before the loop. After one pass $t1 = 19 ≠ 0, so beq does **not** branch and the code ends.","3 + 3 = **6 instructions** (answer a), and **$t2 = 20** (answer b). The trap: beq loops only while $t1 == 0."]},
    {q:"Exercise 4: add $t0,$zero,$zero / add $t1,$t0,$t0 / addi $t2,$t1,4 / Loop1: add $t1,$t1,$t0 / addi $t0,$t0,1 / bne $t2,$t0,Loop1. Find the instruction count, the final $t1 and the average CPI if add and addi take 1 cycle and bne takes 4.",a:["$t2 = 4 and the loop runs for $t0 = 0, 1, 2, 3: 3 + 4·3 = **15 instructions** (c).","$t1 = 0 + 1 + 2 + 3 = **6** (c).","Cycles = 3·1 + 4·(1 + 1 + 4) = 27, so CPI = 27/15 = **1.8** (b)."]}
  ],
  tools:["mips"],
  real:"Branch prediction, a big part of modern CPU design, exists because these beq/bne decisions happen every few instructions and the processor must guess them ahead of time.",
  visual:[{blocks:{w:320,h:200,nodes:[{id:"t",label:"i == j ?",x:110,y:8,w:100,h:36,hi:1},{id:"a",label:"f = g + h",x:14,y:84,w:110,h:36},{id:"b",label:"Else:\nf = g − h",x:196,y:80,w:110,h:44},{id:"e",label:"Exit:",x:110,y:156,w:100,h:34}],wires:[["t","a","true"],["t","b","bne (false)"],["a","e","j Exit"],["b","e"]],cap:"if-else: bne jumps to Else when the condition is false; j skips the else part."}}]
},

{ id:"P6", part:"MIPS assembly", title:"Instruction encoding: R-format and I-format",
  nutshell:"**R-format** (3 registers): **opcode 6 | rs 5 | rt 5 | rd 5 | shamt 5 | funct 6**, with opcode 0 and the operation in funct. **I-format** (immediate): **opcode 6 | rs 5 | rt 5 | immediate 16**. Assembly order **add rd, rs, rt** differs from the field order **rs, rt, rd**.",
  explain:[
    "Each register field is 5 bits because there are 32 = 2⁵ registers. shamt is 5 bits because a shift of 0–31 is enough for 32-bit words. The immediate is 16 bits because the other fields use 16 of the 32 bits.",
    "**R-format:** rs = first source, rt = second source, rd = destination, shamt = shift amount (0 if not a shift), funct picks the operation (add = 32, sub = 34, and = 36, or = 37, slt = 42, sll = 0, srl = 2).",
    "For **sll/srl**, rs is 0, the source goes in **rt** and the shift amount in shamt.",
    "**I-format:** rt is the **destination** for addi and lw (and the value to store for sw). The immediate is 16-bit 2s complement. Opcodes: addi = 8, lw = 35, sw = 43, beq = 4, bne = 5, andi = 12, ori = 13, lui = 15.",
    "To get the hex form: write each field in binary, join them into 32 bits, and split into groups of 4."
  ],
  example:[
    "**add $8, $9, $10** → opcode 0, rs 9, rt 10, rd 8, shamt 0, funct 32.",
    {bitfield:{fields:[{name:"opcode",w:6,val:"000000"},{name:"rs = 9",w:5,val:"01001"},{name:"rt = 10",w:5,val:"01010"},{name:"rd = 8",w:5,val:"01000"},{name:"shamt",w:5,val:"00000"},{name:"funct = 32",w:6,val:"100000"}],hex:"0x012A4020"}},
    "**addi $21, $22, −50** → opcode 8, rs 22, rt 21, imm −50 = 1111111111001110.",
    {bitfield:{fields:[{name:"opcode = 8",w:6,val:"001000"},{name:"rs = 22",w:5,val:"10110"},{name:"rt = 21",w:5,val:"10101"},{name:"immediate = −50",w:16,val:"1111111111001110"}],hex:"0x22D5FFCE"}}
  ],
  exercises:[
    {q:"Try it yourself #1: encode add $10, $7, $5 in decimal fields, binary and hex.",a:["Fields: opcode 0, rs 7, rt 5, rd 10, shamt 0, funct 32.","Binary: 000000 00111 00101 01010 00000 100000.","Hex: **0x00E55020**."]},
    {q:"Try it yourself #2: encode lw $9, 12($8).",a:["I-format: opcode 35, rs 8 (base), rt 9 (destination), immediate 12.","Binary: 100011 01000 01001 0000000000001100.","Hex: **0x8D09000C**."]},
    {q:"Encode sll $8, $9, 4.",a:["opcode 0, rs 0, rt 9, rd 8, shamt 4, funct 0.","000000 00000 01001 01000 00100 000000 = **0x00094100**."]},
    {q:"What is the largest and smallest constant addi can use?",a:["16-bit 2s complement: **−32 768 … 32 767**."]}
  ],
  tools:["mips"],
  real:"Disassemblers and debuggers (like objdump or gdb) do this decoding in reverse when they show you the instructions inside a compiled program.",
  visual:[{bitfield:{fields:[{name:"opcode",w:6},{name:"rs",w:5},{name:"rt",w:5},{name:"rd",w:5},{name:"shamt",w:5},{name:"funct",w:6}],cap:"R-format: 6 + 5 + 5 + 5 + 5 + 6 = 32 bits."}},{bitfield:{fields:[{name:"opcode",w:6},{name:"rs",w:5},{name:"rt",w:5},{name:"immediate",w:16}],cap:"I-format: the first three fields sit in the same place as in R-format."}}]
},

{ id:"P7", part:"MIPS assembly", title:"Branch addressing, J-format and large constants",
  nutshell:"Branches use **PC-relative** addressing: if taken, **PC = (PC + 4) + immediate × 4**, where the immediate counts **instructions** from the one after the branch. Jumps use the **J-format** (opcode 6 | target 26): **new PC = PC[31..28] ‖ target ‖ 00**. A 32-bit constant needs **lui** then **ori**.",
  explain:[
    "Loops are short, so a branch only moves the PC a little. Instructions are word-aligned, so the immediate is counted in words: a beq can reach about **±2¹⁵ instructions (±2¹⁷ bytes)**.",
    "Not taken: PC = PC + 4. Taken: PC = (PC + 4) + (immediate × 4). The immediate can be negative (branch backwards).",
    "**J-format:** 26 bits of target. The last 2 bits are always 00 (word-aligned) so they are not stored, giving 28 bits. The top 4 bits come from the current PC, so j cannot cross a 256 MB boundary; use jr (jump register) for that.",
    "Summary: branches and lw/sw are both I-format, but **branches use PC-relative addressing** while **lw/sw use base addressing**, and **jumps use pseudo-direct addressing**.",
    "**Large constants:** lui $t0, 0xAAAA sets the upper 16 bits (lower 16 become 0); then ori $t0, $t0, 0xF0F0 fills in the lower 16 bits."
  ],
  example:[
    {code:{text:"Loop: beq  $9, $0, End    # addr 0\n      add  $8, $8, $10    # addr 4\n      addi $9, $9, -1     # addr 8\n      j    Loop           # addr 12\nEnd:                      # addr 16",cap:"beq at 0: PC + 4 = 4, End = 16, so immediate = (16 − 4)/4 = 3."}},
    {bitfield:{fields:[{name:"opcode = 4",w:6,val:"000100"},{name:"rs = 9",w:5,val:"01001"},{name:"rt = 0",w:5,val:"00000"},{name:"immediate = 3",w:16,val:"0000000000000011"}],hex:"0x11200003"}}
  ],
  exercises:[
    {q:"Try it yourself #3: replace j Loop at address 12 with beq $0, $0, Loop. What is its immediate?",a:["PC + 4 = 16, target Loop = 0: (0 − 16)/4 = **−4** (binary 1111111111111100)."]},
    {q:"Lecture example: Loop is at address 8 and j Loop is at address 20. What goes in the 26-bit target field?",a:["Target address 8 = …0000 1000. Drop the last two bits: 8 / 4 = **2**, so the field is 00000000000000000000000010.","New PC = {PC[31..28] = 0000, 2, 00} = 8 ✓."]},
    {q:"Load the constant 0x1234ABCD into $t0.",a:[{code:{text:"lui $t0, 0x1234         # $t0 = 0x12340000\nori $t0, $t0, 0xABCD    # $t0 = 0x1234ABCD"}},"ori (not addi) is used because its 16-bit constant is zero-extended, so 0xABCD's top bit does not sign-extend into the upper half."]},
    {q:"Challenge: beq $s0, $s1, L1 where L1 is too far away for a branch. Rewrite it.",a:[{code:{text:"      bne $s0, $s1, Next   # inverted condition, short hop\n      j   L1               # jump reaches far\nNext:"}}]}
  ],
  tools:["mips"],
  real:"PC-relative code can be loaded anywhere in memory and still work, which is how shared libraries and position-independent executables on Linux and Android work.",
  visual:[{bitfield:{fields:[{name:"PC[31..28]",w:4,val:"0000"},{name:"26-bit target from the instruction",w:26,val:"00…0010"},{name:"00",w:2,val:"00"}],cap:"How j builds the new 32-bit PC: 4 + 26 + 2 bits."}}]
}

);
