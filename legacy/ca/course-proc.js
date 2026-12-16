/* Processor course: Lec11 ISA, Lec12 Datapath, Lec13 Control, Topic 9 Performance and the lecturer's sheets
   Exercise_DataPath_1 and Exercise_performance1. Pipelining is only in the sheet + Lec13 summary; theory from
   Patterson & Hennessy 5th ed. §4.5. Datapath values come from dpath.js; every number below was recomputed. */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push.apply(window.TOPICS, [

{ id:"V1", part:"Processor course", title:"Lesson 10: ISA design (Lec11): storage, addressing, formats, expanding opcode",
  nutshell:"Lec11 asks 5 questions about any instruction set: **(1) where operands live** (stack, accumulator, register–memory, load–store, memory–memory), **(2) addressing modes** (MIPS has only register, immediate, displacement), **(3) which operations**, **(4) fixed or variable length**, **(5) how to encode** (an **expanding opcode** gives short opcodes to instructions with many operands and long opcodes to the rest). RISC (MIPS, ARM) = few simple fixed-length instructions; CISC (x86) = many complex variable-length ones.",
  explain:[
    {h:"1. Storage architecture: C = A + B four ways (slide)"},
    {table:{head:["Stack","Accumulator","Load–store (MIPS)","Memory–memory"],rows:[["Push A","Load A","Load R1, A","Add C, A, B"],["Push B","Add B","Load R2, B",""],["Add","Store C","Add R3, R1, R2",""],["Pop C","","Store R3, C",""]]}},
    "How to write any expression: **stack** = postfix order (operands pushed, operator pops two and pushes the result); **accumulator** = one running value (Load, then Add/Sub/Mul the next operand, Store at the end); **load–store** = load everything into registers, compute register-to-register, store the result; **memory–memory** = operate directly on memory names.",
    {h:"2. Endianness (slide: 0xDEADBEEF)"},
    {table:{head:["Address","Big-endian (MIPS)","Little-endian (x86)"],rows:[["0","DE","EF"],["1","AD","BE"],["2","BE","AD"],["3","EF","DE"]]}},
    "Big-endian: the **big end (most significant byte)** at the lowest address.",
    {h:"3. Addressing modes"},
    "MIPS has only 3: **register** (add $t0,$t1,$t2), **immediate** (addi … , 5), **displacement** (lw $t0, 8($s1) = Mem[8 + $s1]). The slide table lists others: register indirect, indexed, direct, memory indirect Mem[Mem[R3]], auto-increment/decrement, scaled.",
    {h:"4–5. Fixed length and the expanding opcode (slide example)"},
    "16-bit instructions. Type-A has two 5-bit operands → 6 bits left for the opcode. Type-B has one 5-bit operand → 11 bits for the opcode. Trick: reserve some of the 64 Type-A opcodes as **prefixes**; each prefix plus the 5 bits that Type-A would use for its 2nd operand gives 2⁵ = 32 Type-B opcodes.",
    {note:"Counting rule: if Type-A uses k of the 2⁶ = 64 opcodes, Type-B can have **(64 − k) × 2⁵** opcodes. Always start from the most constrained type (most operand bits)."}
  ],
  example:["**Worked: D = A + B − C** in each architecture.",
    {table:{head:["Stack","Accumulator","Load–store","Memory–memory"],rows:[["Push A","Load A","Load R1, A","Add D, A, B"],["Push B","Add B","Load R2, B","Sub D, D, C"],["Add","Sub C","Add R3, R1, R2",""],["Push C","Store D","Load R4, C",""],["Sub","","Sub R5, R3, R4",""],["Pop D","","Store R5, D",""]]}},
    "Stack order matters: Sub pops C then (A+B), and computes (A+B) − C."],
  exercises:[
    {q:"Write C = (A + B) × D in stack, accumulator and load–store code.",hint:"Stack = postfix: A B + D ×.",a:["Stack: Push A, Push B, Add, Push D, Mul, Pop C.","Accumulator: Load A, Add B, Mul D, Store C.","Load–store: Load R1,A · Load R2,B · Add R3,R1,R2 · Load R4,D · Mul R5,R3,R4 · Store R5,C."]},
    {q:"Store 0x12345678 at address 100 in big-endian and in little-endian. What byte is at address 101 in each?",a:["Big: 100:12, 101:34, 102:56, 103:78 → **0x34**.","Little: 100:78, 101:56, 102:34, 103:12 → **0x56**."]},
    {q:"Name the addressing mode: (a) lw $t0, 12($s2) (b) addi $t0, $t0, 4 (c) add $t0, $t1, $t2 (d) Add R1, @(R3) (e) Add R1, (R2)+",a:["(a) displacement (b) immediate (c) register (d) memory indirect: R1 ← R1 + Mem[Mem[R3]] (e) auto-increment: R1 ← R1 + Mem[R2], then R2 ← R2 + d."]},
    {q:"Slide example: 16-bit instructions, Type-A has 2 operands of 5 bits, Type-B 1 operand of 5 bits. (a) With a fixed 6-bit opcode, how many instructions in total? (b) With an expanding opcode and 60 Type-A instructions, how many Type-B instructions are possible? (c) What is the maximum total number of instructions?",hint:["(a) 6 bits → 2⁶.","(b) 64 − 60 = 4 prefixes left, each extended by 5 bits."],a:["(a) 2⁶ = **64** (and Type-B wastes 5 bits).","(b) (64 − 60) × 2⁵ = 4 × 32 = **128** Type-B.","(c) Total = k + (64 − k)·32, largest when k is smallest. With at least 1 Type-A: 1 + 63 × 32 = **2017**."]},
    {q:"Variant: 12-bit instructions with 4-bit register fields. Type-A: 2 registers, Type-B: 1 register, Type-C: no register. There are 15 Type-A and 15 Type-B instructions. How many Type-C are possible?",hint:"Type-A opcode 4 bits (16 values); 1 left as prefix → 16 Type-B codes; 1 left → 16 Type-C.",a:["Type-A: 4-bit opcode, use 15 of 16 → 1 prefix left.","Type-B: that prefix + 4 bits = 16 codes, use 15 → 1 prefix left.","Type-C: that prefix + 4 more bits = **16** instructions."]},
    {q:"RISC vs CISC: give two properties of each from the slides.",a:["CISC (x86): one instruction does complex work; smaller programs; variable length (1–17 bytes); complex hardware.","RISC (MIPS, ARM): small simple instruction set; fixed 4-byte length, easy fetch/decode and pipelining; software combines simple instructions."]}
  ],
  real:"Your phone runs ARM (RISC, load–store); most laptops run x86 (CISC, register–memory), which internally breaks its complex instructions into RISC-like micro-operations.",
  visual:[{table:{head:["Rank","Instruction","%"],rows:[["1","Load","22"],["2","Conditional branch","20"],["3","Compare","16"],["4","Store","12"],["5","Add","8"]]}},"Slide: the 5 most common instructions are 78% of all executed: make the common case fast (Amdahl)."]
},

{ id:"V2", part:"Processor course", title:"Lesson 11: building the datapath stage by stage (Lec12)",
  nutshell:"Every instruction goes through **Fetch → Decode/operand fetch → ALU → Memory → Result write**. The datapath is built from: **PC, instruction memory, adder (+4), register file (2 reads, 1 write), sign-extend, ALU (with isZero), data memory, shift-left-2 + branch adder**. Different instruction formats share it through **4 multiplexers**: **RegDst** (write reg = rt or rd), **ALUSrc** (2nd operand = register or immediate), **MemToReg** (write data = ALU or memory), **PCSrc** (next PC = PC+4 or branch target).",
  explain:[
    {h:"What each instruction does in each stage (slide)"},
    {table:{head:["Stage","add $3,$1,$2","lw $3, 20($1)","beq $1,$2,label"],rows:[["Fetch","read inst at PC","read inst at PC","read inst at PC"],["Decode","read $1, $2","read $1; use 20","read $1, $2"],["ALU","$1 + $2","address = $1 + 20","$1 − $2 → isZero; target = PC+4 + imm×4"],["Memory","—","read Mem[address]","—"],["Result write","$3 ← result","$3 ← memory data","if taken: PC ← target"]]}},
    {h:"Why each multiplexer exists"},
    {ul:["**RegDst**: R-format writes **rd** (Inst[15:11]); addi/lw write **rt** (Inst[20:16]): the slide's \"destination in the wrong position\" problem.","**ALUSrc**: R-format/beq use **Read data 2**; addi/lw/sw use the **sign-extended Inst[15:0]**.","**MemToReg**: lw writes **memory data**; R-format/addi write the **ALU result**. (Slide warning: this mux has its inputs **swapped**: 1 = memory on top.)","**PCSrc**: **PC + 4** normally, the **branch target** when the branch is taken."]},
    {note:"Clocking: the PC is read during the cycle and updated at the next rising edge, so reading and writing it \"at the same time\" works. Registers are written at the end of the cycle too."},
    {h:"Two details examiners like"},
    {ul:["**sw** needs Read data 2 as the memory's **Write data** (the value to store), while the ALU uses the immediate for the address.","**beq** needs two calculations at once: the ALU compares (subtract → isZero), and a **separate adder** computes the target (PC+4) + (SignExt(imm) << 2)."]}
  ],
  example:["Step the three slide instructions through the datapath. Watch which wires light up: for add the data-memory path stays grey; for lw everything is used; for beq nothing is written.",
    {dpath:{title:"add, lw and beq on the single-cycle datapath",code:"add $3, $1, $2\nlw  $4, 20($1)\nbeq $1, $2, Skip\nSkip: sub $5, $3, $4",regs:{"$1":100,"$2":100},mem:{base:120,words:[42]},pc:1000,cap:"$1 = $2 = 100, Mem[120] = 42. Step 3: beq is taken (100 − 100 = 0) and K = E."}}],
  exercises:[
    {q:"For each of add, lw, sw, beq: which of instruction memory, register file read, ALU, data memory, register write does it use?",a:[{table:{head:["","IM","Reg read","ALU","Data mem","Reg write"],rows:[["add","✓","✓","✓","","✓"],["lw","✓","✓","✓","✓ read","✓"],["sw","✓","✓","✓","✓ write",""],["beq","✓","✓","✓ (compare)","",""]]}},"This is why lw is the slowest instruction: it uses every stage."]},
    {q:"Why is the branch target (PC + 4) + (imm × 4) and not PC + imm?",a:["By the time the branch executes, the adder has already produced **PC + 4** in the fetch stage, so the target is computed from that. ×4 because the offset counts **instructions** (words), and words are 4 bytes apart, so the two low bits are always 00 and need not be stored."]},
    {q:"Lec12 says sll and j are \"left as exercises\". What must be added to support (a) j, (b) sll?",hint:["j target = {PC+4[31:28], Inst[25:0], 00}.","sll's shift amount is in Inst[10:6], and its source is rt, not rs."],a:["(a) **j**: shift Inst[25:0] left by 2 (28 bits), join with the top 4 bits of PC+4, and add one more **mux** after the PCSrc mux (control signal Jump) to pick this address.","(b) **sll**: send **shamt** (Inst[10:6]) to the ALU as the shift amount, let the ALU shift Read data 2 (rt), and add a shift operation to ALUcontrol."]},
    {q:"In \"lw $21, -50($22)\" which register number goes to Read register 1, which to Write register, and which value reaches the ALU's 2nd input?",a:["Read register 1 = **22** (rs). Write register = **21** (rt, RegDst = 0). ALU 2nd input = SignExt(−50) = **0xFFFFFFCE**, chosen by ALUSrc = 1."]},
    {q:"Why can the register file read two registers but write only one per instruction?",a:["No instruction in the subset needs more: R-format reads rs and rt and writes one result. A 2-read/1-write register file is smaller and faster."]}
  ],
  real:"This exact five-part datapath (fetch, decode, ALU, memory, write-back) is the skeleton of every RISC core, from MIPS to the ARM chip in your phone; real cores add pipelining (Lesson 15).",
  visual:[{table:{head:["Mux","0 selects","1 selects"],rows:[["RegDst","Inst[20:16] (rt)","Inst[15:11] (rd)"],["ALUSrc","Read data 2","SignExt(Inst[15:0])"],["MemToReg","ALU result","Memory read data"],["PCSrc","PC + 4","branch target"]]}}]
},

{ id:"V3", part:"Processor course", title:"Lesson 12: the datapath table A–K (Exercise DataPath_1)",
  nutshell:"The lecturer's datapath question: run a small program on the single-cycle datapath and **fill the value at every probe point A–K for each line**. Recipe per line: **encode the instruction first** (you need Inst[15:0] and the register numbers), then go left to right: **A → C → D → E** (immediate path), **F → G** (register read), **B** (RegDst), **H** (ALUSrc), **I** (ALU), **J** (MemToReg), **K** (PCSrc). Values that the hardware computes but no one uses are still values: write them.",
  explain:[
    {table:{head:["Probe","What it is","How to get it"],rows:[["A","Inst[15:0]","immediate field; for R-format = rd·shamt·funct bits"],["B","write register number","RegDst=1 → rd; RegDst=0 → rt; X for sw/beq"],["C","SignExt(A)","copy bit 15 into the upper 16 bits"],["D","C << 2","C × 4"],["E","branch target","(PC + 4) + D"],["F","Inst[25:21]","rs number"],["G","Read data 1","value in register rs"],["H","ALU input 2","ALUSrc=0 → value of rt; ALUSrc=1 → C"],["I","ALU result","G op H (beq/bne: G − H)"],["J","write data","MemToReg=0 → I; 1 → memory data; X if RegWrite=0"],["K","next PC","PCSrc=1 → E; else PC + 4"]]}},
    {note:"The traps: (1) **A for an R-format** is not 0: it is the last 16 bits of the instruction (rd, shamt, funct). For add $8,$8,$10 that is 01000 00000 100000 = 0x4020 = 16416. (2) **E is computed for every instruction**, even add. (3) Registers change only **after** the line, so line 3 reads the values left by line 2."},
    "Below is the lecturer's exact sheet. Turn on **Quiz mode**, fill your paper table, then click cells to check."
  ],
  example:[{dpath:{title:"Exercise DataPath_1 (all registers 0 at the start, PC = 1000)",code:"Loop: bne  $9, $0, End    # Line 1, PC=1000\n      add  $8, $8, $10   # Line 2\n      addi $9, $9, -1    # Line 3\n      beq  $0, $0, Loop  # Line 4\nEnd:                     # Line 5",pc:1000,cap:"Press Execute four times for the sheet's four columns. A 5th press shows the second pass of line 1: now $9 = −1, so bne is taken (K = 1016)."}},
    "**Exam variant** with lw and sw (Exercise 5 below): $9 = 100, Mem[104] = 7, PC = 2000.",
    {dpath:{title:"Exam variant: lw, add, sw, beq, slt",code:"lw  $8, 4($9)\nadd $10, $8, $8\nsw  $10, 8($9)\nbeq $10, $8, End\nslt $11, $8, $10\nEnd:",regs:{"$9":100},mem:{base:104,words:[7]},pc:2000}}],
  exercises:[
    {q:"Exercise DataPath_1, column 1 (Line 1: bne $9, $0, End at PC = 1000).",hint:["End is at 1016. Offset = (1016 − 1004)/4.","$9 = 0, so the ALU computes 0 − 0."],a:["A = 0x0003 (3), B = X (both rt and Inst[15:11] are 0), C = 3, D = 12, E = 1004 + 12 = **1016**, F = 9, G = 0, H = 0 (ALUSrc = 0, $0), I = 0, J = X, K = **1004** (0 = 0, so bne is not taken)."]},
    {q:"Column 2 (Line 2: add $8, $8, $10 at PC = 1004).",hint:"A is the low 16 bits of the R-format word: rd(5) shamt(5) funct(6).",a:["Encoding: 000000 01000 01010 01000 00000 100000 → A = 0100 0000 0010 0000 = **0x4020 (16416)**.","B = 8 (rd), C = 16416, D = 65664, E = 1008 + 65664 = 66672, F = 8, G = 0, H = 0 ($10), I = 0, J = 0, K = 1008."]},
    {q:"Column 3 (Line 3: addi $9, $9, −1 at PC = 1008).",a:["A = 0xFFFF, B = 9 (rt, RegDst = 0), C = −1 (0xFFFFFFFF), D = −4, E = 1012 − 4 = **1008**, F = 9, G = 0, H = −1 (ALUSrc = 1), I = −1, J = −1 (written to $9), K = 1012."]},
    {q:"Column 4 (Line 4: beq $0, $0, Loop at PC = 1012).",hint:"Loop = 1000. Offset = (1000 − 1016)/4.",a:["A = 0xFFFC (−4), B = X, C = −4, D = −16, E = 1016 − 16 = **1000**, F = 0, G = 0, H = 0, I = 0 (isZero = 1), J = X, K = **1000** (taken)."]},
    {q:"Exam variant (same probes). Initially $9 = 100, Mem[104] = 7, all other registers 0, PC = 2000. Fill A–K for: Line 1 lw $8, 4($9) · Line 2 add $10, $8, $8 · Line 3 sw $10, 8($9) · Line 4 beq $10, $8, End · Line 5 slt $11, $8, $10 · End:",hint:["Line 1: I = 100 + 4 = 104, J = Mem[104].","Line 4: compares 14 with 7, not taken."],a:[{table:{head:["","L1 lw","L2 add","L3 sw","L4 beq","L5 slt"],rows:[["A","0x0004","0x5020","0x0008","0x0001","0x582A"],["B","8","10","X","X","11"],["C","4","20512","8","1","22570"],["D","16","82048","32","4","90280"],["E","2020","84056","2044","2020","92300"],["F","9","8","9","10","8"],["G","100","7","100","14","7"],["H","4","7","8","7","14"],["I","104","14","108","7","1"],["J","7","14","X","X","1"],["K","2004","2008","2012","2016","2020"]]}},"Check it live with the datapath below (Quiz mode hides the values)."]},
    {q:"Which control signals does each line of the sheet use (RegDst, ALUSrc, MemToReg, RegWrite, MemRead, MemWrite, Branch, ALUop)?",a:[{table:{head:["Line","RegDst","ALUSrc","MemToReg","RegWrite","MemRead","MemWrite","Branch","ALUop"],rows:[["bne","X","0","X","0","0","0","1 (on not-zero)","01"],["add","1","0","0","1","0","0","0","10"],["addi","0","1","0","1","0","0","0","00"],["beq","X","0","X","0","0","0","1","01"]]}}]}
  ],
  tools:["dpath"],
  real:"Probing internal signals like this is exactly what hardware engineers do in a simulator (waveform viewer) when they debug a CPU design.",
  visual:[{table:{head:["Instruction","B","H","J","K"],rows:[["R-type","rd","rt value","ALU","PC+4"],["addi","rt","C","ALU","PC+4"],["lw","rt","C","memory","PC+4"],["sw","X","C","X","PC+4"],["beq/bne","X","rt value","X","E or PC+4"]]}},"The four mux outputs per instruction type: learn this table and half the sheet fills itself."]
},

{ id:"V4", part:"Processor course", title:"Lesson 13: the control unit and ALU control (Lec13)",
  nutshell:"Control signals come from the **opcode** (Inst[31:26]). The main control outputs RegDst, ALUSrc, MemToReg, RegWrite, MemRead, MemWrite, Branch and a 2-bit **ALUop** (00 lw/sw → add, 01 beq → subtract, 10 R-type → look at funct). A small **ALU control** turns ALUop + funct into the 4-bit **ALUcontrol** (0000 AND, 0001 OR, 0010 add, 0110 sub, 0111 slt, 1100 NOR). **PCSrc = Branch AND isZero**.",
  explain:[
    {h:"Main control table (slide)"},
    {table:{head:["","RegDst","ALUSrc","MemToReg","RegWrite","MemRead","MemWrite","Branch","ALUop1","ALUop0"],rows:[["R-type (0x00)","1","0","0","1","0","0","0","1","0"],["lw (0x23)","0","1","1","1","1","0","0","0","0"],["sw (0x2B)","X","1","X","0","0","1","0","0","0"],["beq (0x04)","X","0","X","0","0","0","1","0","1"]]}},
    "How to rebuild it without memorising: ask the 4 mux questions of Lesson 11 for each instruction, then: RegWrite = \"does it write a register?\", MemRead/MemWrite = \"does it read/write data memory?\". **X** (don't care) whenever RegWrite = 0 makes the choice irrelevant.",
    {h:"ALU control (slide, with the slide's typo fixed)"},
    {table:{head:["Instruction","ALUop","funct","ALU action","ALUcontrol"],rows:[["lw / sw","00","XXXXXX","add","0010"],["beq","01","XXXXXX","subtract","0110"],["add","10","100000","add","0010"],["sub","10","100010","subtract","0110"],["and","10","100100","AND","0000"],["or","10","100101","OR","0001"],["slt","10","101010","slt","0111"]]}},
    {note:"The slide's ALU-control table prints sub's funct as 10 0101. That is a typo: sub = 0x22 = **10 0010** (10 0101 is or)."},
    {h:"Inside the 4-bit ALUcontrol (slide: one bit at a time)"},
    {table:{head:["Ainvert","Binvert","Operation","Function"],rows:[["0","0","00","AND"],["0","0","01","OR"],["0","0","10","add"],["0","1","10","subtract (A + B′ + 1)"],["0","1","11","slt"],["1","1","00","NOR (A′ AND B′)"]]}},
    {h:"Gate-level expressions (Lec13 slide 33, textbook Fig. 4.13)"},
    {ul:["R = Op5′Op4′Op3′Op2′Op1′Op0′, lw = Op5 Op4′Op3′Op2′Op1 Op0, sw = Op5 Op4′Op3 Op2′Op1 Op0, beq = Op5′Op4′Op3′Op2 Op1′Op0′","RegDst = R, ALUSrc = lw + sw, MemToReg = lw, RegWrite = R + lw, MemRead = lw, MemWrite = sw, Branch = beq, ALUop1 = R, ALUop0 = beq","ALUcontrol3 = 0, ALUcontrol2 = ALUop0 + ALUop1·F1, ALUcontrol1 = ALUop1′ + F2′, ALUcontrol0 = ALUop1·(F3 + F0)"]},
    {h:"Why single-cycle is slow (slide)"},
    "Delays: memory 2 ns, ALU/adders 2 ns, register file 1 ns. R-type 6 ns, **lw 8 ns**, sw 7 ns, beq 5 ns. One cycle must fit the slowest (lw), so **every** instruction takes 8 ns. Fixes: multicycle (not covered) and **pipelining** (Lesson 15)."
  ],
  example:["**Check the ALUcontrol expressions on slt** (ALUop = 10, funct = 101010 → F3 = 1, F2 = 0, F1 = 1, F0 = 0): bit2 = 0 + 1·1 = 1; bit1 = ALUop1′ + F2′ = 0 + 1 = 1; bit0 = 1·(1 + 0) = 1 → **0111** ✓ (slt).",
    {dpath:{title:"Watch the control signals change per instruction",code:"lw  $8, 0($9)\nadd $10, $8, $8\nsw  $10, 4($9)\nbeq $10, $10, Done\nor  $11, $8, $10\nDone:",regs:{"$9":200},mem:{base:200,words:[5]},pc:0}}],
  exercises:[
    {q:"Fill the control signals for **addi** (not in the slide table). What ALUop would you use?",hint:"Ask the mux questions: write rt or rd? 2nd operand register or immediate? Write data from ALU or memory?",a:["RegDst = 0 (writes rt), ALUSrc = 1, MemToReg = 0, RegWrite = 1, MemRead = 0, MemWrite = 0, Branch = 0, **ALUop = 00** (add, same as lw/sw)."]},
    {q:"Why are RegDst and MemToReg X for sw and beq?",a:["They choose the register number and the data to write, but RegWrite = 0, so nothing is written: either choice is harmless."]},
    {q:"What goes wrong if MemToReg is stuck at 1? Which instructions still work?",a:["Every register write takes the memory output instead of the ALU result. **lw** still works; **sw** and **beq** don't write registers, so they still work; **R-type and addi break** (they write garbage from memory)."]},
    {q:"Compute ALUcontrol from the expressions for: (a) sw (b) or (c) sub.",a:["(a) ALUop 00: bit2 = 0, bit1 = 1, bit0 = 0 → 0010 (add).","(b) ALUop 10, funct 100101 (F2 = 1, F0 = 1): bit2 = 0, bit1 = 0 + 0 = 0, bit0 = 1·(0 + 1) = 1 → **0001** (OR).","(c) funct 100010 (F1 = 1): bit2 = 1, bit1 = 1, bit0 = 0 → **0110** (sub)."]},
    {q:"Add **bne** to the control. What new signal and what change to PCSrc?",a:["New signal **BranchNE** (1 only for opcode 0x05). **PCSrc = (Branch AND isZero) OR (BranchNE AND NOT isZero)**. Other signals as beq (ALUop 01, RegWrite 0, MemWrite 0)."]},
    {q:"Single-cycle timing (slide numbers): with the cycle set by lw, how long do 100 instructions take, and how long would they take if each instruction could use only its own time, for a mix of 25% lw, 10% sw, 45% R-type, 20% beq?",a:["Single cycle: 100 × 8 ns = **800 ns**.","Ideal variable time: 25·8 + 10·7 + 45·6 + 20·5 = 200 + 70 + 270 + 100 = **640 ns** → single-cycle wastes 20%."]}
  ],
  tools:["dpath"],
  real:"Real control units are exactly this: a decoder from opcode bits to control lines, generated from a truth table by synthesis tools.",
  visual:[{table:{head:["ALUop","Meaning","Used by"],rows:[["00","add","lw, sw (addi)"],["01","subtract","beq (bne)"],["10","look at funct","R-type"]]}},{table:{head:["Inst","Reg","ALU","Mem","Reg W","Total"],rows:[["R","2+1","2","","1","6 ns"],["lw","2+1","2","2","1","8 ns"],["sw","2+1","2","2","","7 ns"],["beq","2+1","2","","","5 ns"]]}}]
},

{ id:"V5", part:"Processor course", title:"Lesson 14: performance, CPI and Amdahl's law (Topic 9)",
  nutshell:"**CPU time = Instructions × CPI × cycle time = Instructions × CPI / clock rate.** Performance = 1 / time; **speedup = time_old / time_new**. CPI is an average: CPI = total cycles / instruction count. **Amdahl:** time_new = unaffected time + affected time / speedup of the part; the unaffected part limits the total.",
  explain:[
    {h:"The 4 formulas you need"},
    {ol:["Clock: cycle time = 1 / frequency (400 MHz → 2.5 ns).","CPU time = cycles × cycle time = cycles / frequency.","cycles = Σ (count of class i × CPI of class i); CPI = cycles / instructions.","Amdahl: T_new = T_unaffected + T_affected / s; overall speedup = T_old / T_new."]},
    {note:"\"X is n times faster than Y\" means time_Y / time_X = n. Always compute **times** first, then divide, larger time on top."},
    "Write units every line (s, ns, cycles, MHz = 10⁶ /s, GHz = 10⁹ /s). Most lost marks are unit slips."
  ],
  example:["**Sheet/lecture Exercise 1.** A: 10 s at 400 MHz → cycles C = 10 × 400×10⁶ = 4×10⁹. B needs 1.2C = 4.8×10⁹ cycles in 6 s → f_B = 4.8×10⁹ / 6 = **800 MHz**.",
    "**Amdahl (slide):** 100 s, multiply = 80 s. Target 4× faster → 25 s = 80/s + 20 → 80/s = 5 → **s = 16**. Target 5× faster → 20 s = 80/s + 20 → 80/s = 0: **impossible** (the 20 s of other work already takes 20 s)."],
  exercises:[
    {q:"Sheet Q1 (Clock cycle & frequency): program P runs 10 s on A (400 MHz). B must run it in 6 s but needs 1.2× the cycles. Target clock for B?",hint:"Find the number of cycles on A first.",a:["C_A = 10 s × 400×10⁶ /s = 4×10⁹ cycles. C_B = 1.2 × 4×10⁹ = 4.8×10⁹.","f_B = 4.8×10⁹ / 6 s = **800 MHz**."]},
    {q:"Sheet Q2 (Impact of compiler): classes A, B, C take 1, 2, 3 cycles. Binary 1: 2 A, 1 B, 2 C. Binary 2: 4 A, 1 B, 1 C. (1) Which is faster, by how much? (2) CPI of each?",a:["Cycles 1 = 2·1 + 1·2 + 2·3 = **10**; cycles 2 = 4·1 + 1·2 + 1·3 = **9**.","(1) Binary 2 is faster: 10/9 ≈ **1.11 times** (more instructions, but cheaper ones).","(2) CPI₁ = 10/5 = **2.0**, CPI₂ = 9/6 = **1.5**."]},
    {q:"Sheet Q3 (Impact of machine): A: cycle 10 ns, CPI 2.0. B: cycle 20 ns, CPI 1.2. Same program. Which is faster, by how much?",a:["Time_A = N × 2.0 × 10 ns = 20N ns; Time_B = N × 1.2 × 20 ns = 24N ns.","**A is faster by 24/20 = 1.2 times.**"]},
    {q:"Sheet Q4 (Amdahl): 100 s total, multiply 80 s. How much faster must multiply get for the program to run 4× faster? And 5×?",a:["4×: 25 = 80/s + 20 ⇒ **s = 16**.","5×: 20 = 80/s + 20 ⇒ 80/s = 0: **impossible**, no speedup of multiply alone can do it."]},
    {q:"Sheet Q5 (Amdahl): benchmark 12 s, half of it floating point. FP made 5× faster. Overall speedup?",a:["T_new = 6 + 6/5 = 7.2 s. Speedup = 12 / 7.2 = **1.67**."]},
    {q:"Lecturer-style variant: a 2 GHz machine runs 10⁹ instructions: 50% ALU (CPI 1), 30% load/store (CPI 3), 20% branch (CPI 2). (a) CPI? (b) CPU time? (c) Loads/stores made CPI 2: speedup?",hint:"CPI = Σ fraction × CPI.",a:["(a) 0.5·1 + 0.3·3 + 0.2·2 = **1.8**.","(b) 10⁹ × 1.8 / (2×10⁹) = **0.9 s**.","(c) new CPI = 0.5 + 0.6 + 0.4 = 1.5 → speedup = 1.8/1.5 = **1.2**."]},
    {q:"Which factors does each of these change: compiler, ISA, clock, organisation (instruction count, CPI, cycle time)?",a:["Compiler: instruction count (and CPI). ISA: instruction count, CPI. Organisation (hardware design): CPI and cycle time. Clock technology: cycle time."]}
  ],
  real:"This is why a 3 GHz chip can beat a 4 GHz one: lower CPI (better organisation) or fewer instructions (better compiler) matter as much as the clock.",
  visual:[{table:{head:["Symbol","Meaning","Unit"],rows:[["IC","instruction count","instructions"],["CPI","cycles per instruction","cycles"],["T","cycle time = 1/f","s"],["CPU time","IC × CPI × T","s"],["Speedup","T_old / T_new","—"]]}}]
},

{ id:"V6", part:"Processor course", title:"Lesson 15: pipelining (sheet questions + textbook §4.5)",
  nutshell:"Pipelining overlaps instructions like a laundry line: while one instruction is in Decode, the next is in Fetch. With **k stages** of time t, **N instructions** take **(k + N − 1) × t** pipelined, versus **N × k × t** without. Each instruction still takes k·t (latency), but one finishes **every cycle** (throughput), so for large N the speedup approaches **k**. MIPS uses 5 stages: **IF, ID, EX, MEM, WB**, and the clock is set by the **slowest stage**.",
  explain:[
    {note:"Pipelining has no lecture slides in your folder: it appears in Lec13's summary picture and in 2 sheet questions. The theory here follows the textbook (Patterson & Hennessy, §4.5). The two sheet questions are the exam format to expect."},
    {h:"Time and bandwidth formulas"},
    {table:{head:["","Not pipelined","Pipelined (k stages)"],rows:[["Time for N instructions","N·k·t","(k + N − 1)·t"],["Bandwidth (instructions/s)","1/(k·t)","N / ((k + N − 1)·t) → 1/t"],["Speedup","1","N·k / (k + N − 1) → k"]]}},
    {h:"Picture: 3-stage pipeline, 6 instructions"},
    {table:{head:["Cycle","1","2","3","4","5","6","7","8"],rows:[["load b","F","D","E","","","","",""],["load c","","F","D","E","","","",""],["add","","","F","D","E","","",""],["load e","","","","F","D","E","",""],["load f","","","","","F","D","E",""],["add","","","","","","F","D","E"]]}},
    {h:"Hazards (textbook, for completeness)"},
    {ul:["**Structural**: two instructions need the same hardware in the same cycle (fixed by separate instruction and data memories).","**Data**: an instruction needs a result not yet written (add $t0… then sub …, $t0): fixed by **forwarding** or **stalls**.","**Control**: after a branch we don't know which instruction to fetch: stall or predict."]},
    "The sheet questions assume **independent instructions** (no hazards), so use the plain formulas."
  ],
  example:["**Sheet Q7.** add, sub, sll, srl (4 R-type, stage times 2-1-2-(0)-1 ns from the table). (a) Single-cycle: 1 cycle each → **4 cycles**. (b) 100 MHz → 10 ns per cycle → **40 ns**. (c) 5-stage pipeline: 5 + 4 − 1 = **8 cycles**. (d) 400 MHz → 2.5 ns → 8 × 2.5 = **20 ns**."],
  exercises:[
    {q:"Sheet Q6: a = b + c; d = e + f; each line = load, load, add (so 6 instructions). Each instruction needs Fetch, Decode, Execute of 1 ns each. Without pipelining: total time? bandwidth (instructions/s)?",hint:"6 instructions × 3 ns.",a:["Time = 6 × 3 ns = **18 ns**. Bandwidth = 6 / 18 ns = **3.33×10⁸ instructions/s**."]},
    {q:"Sheet Q6 (cont.): the ideal maximum bandwidth is 10⁹ instructions/s. Throughput (fraction of the ideal) without pipelining? With N instructions?",a:["3.33×10⁸ / 10⁹ = **33%**.","N instructions: time 3N ns, bandwidth N / 3N ns = 3.33×10⁸ /s for every N (still 33%)."]},
    {q:"Sheet Q6 (cont.): the same questions with pipelining.",hint:"(k + N − 1)·t with k = 3, t = 1 ns.",a:["6 instructions: (3 + 6 − 1) × 1 ns = **8 ns**; bandwidth = 6/8 ns = **7.5×10⁸ /s** → throughput **75%**.","N instructions: **(N + 2) ns**; bandwidth = N/(N + 2) × 10⁹ /s → approaches **10⁹ (100%)** as N grows. Speedup → 3 = number of stages."]},
    {q:"Sheet Q7 (a)–(d): add $t0,$s0,$s1 · sub $t1,$s0,$s1 · sll $t2,$s0,2 · srl $t3,$s1,2. Single-cycle cycles and time at 100 MHz; 5-stage pipeline cycles and time at 400 MHz.",a:["(a) 4 cycles. (b) 4 × 10 ns = **40 ns**. (c) 5 + (4 − 1) = **8 cycles**. (d) 8 × 2.5 ns = **20 ns**.","Note the instructions are independent ($t0…$t3 are never read), so there are no data hazards."]},
    {q:"Variant: 1000 instructions on a 5-stage pipeline with a 2.5 ns clock vs a single-cycle 8 ns machine. Times and speedup?",a:["Pipeline: (5 + 999) × 2.5 ns = **2510 ns**. Single-cycle: 1000 × 8 ns = **8000 ns**. Speedup = **3.19** (not 5, because the stages are unequal: 2.5 × 5 = 12.5 ns > 8 ns per instruction)."]},
    {q:"Why can't the pipeline clock simply be 8 ns / 5 = 1.6 ns for the Lec13 stage times (2, 1, 2, 2, 1 ns)?",a:["Every stage gets the same cycle, so the cycle must fit the **slowest stage: 2 ns** (max 500 MHz). Unequal stages waste time; the sheet's 400 MHz (2.5 ns) adds margin for the pipeline registers."]},
    {q:"Spot the data hazard: add $t0, $s0, $s1 then sub $t1, $t0, $s2. What happens and how is it fixed?",a:["sub reads $t0 in ID (cycle 3) but add writes it in WB (cycle 5). Fix: **forward** the ALU result from EX/MEM to sub's ALU input (no stall), or stall 2 cycles without forwarding."]}
  ],
  real:"Every modern CPU is pipelined (often 10–20 stages); smartphones and laptops also run several pipelines side by side (superscalar).",
  visual:[{table:{head:["Instr","IF","ID","EX","MEM","WB"],rows:[["add","1","2","3","4","5"],["sub","2","3","4","5","6"],["sll","3","4","5","6","7"],["srl","4","5","6","7","8"]]}},"Sheet Q7 on a 5-stage pipeline: the last instruction finishes in cycle 8."]
}

]);
