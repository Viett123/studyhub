/* Computer Architecture: Lec 11 (Instruction Set Architecture) and Lec 12 (The Processor: Datapath) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"D1", part:"Processor: ISA and datapath", title:"ISA design: RISC vs CISC and storage architectures",
  nutshell:"An **instruction set architecture (ISA)** is decided by 5 concepts: data storage, addressing modes, operations, instruction formats, encoding. **CISC** (x86): complex instructions, smaller programs, complex hardware. **RISC** (MIPS, ARM): small simple instruction set, easy to build and optimise, more work for software. Operands live in a **stack**, an **accumulator**, **general-purpose registers** (register-memory or **load-store**), or **memory-memory**.",
  explain:[
    "Storage architecture answers: where are the operands, where does the result go, and how are operands named (implicitly or explicitly)?",
    {table:{head:["Architecture","Operands","Example machines"],rows:[["Stack","implicitly on top of the stack","(classic stack machines)"],["Accumulator","one operand implicitly in the accumulator register","IBM 701, DEC PDP-8"],["Register-memory (GPR)","explicit; one may be in memory","Motorola 68000, Intel 80386"],["Register-register = load-store (GPR)","explicit; only load and store touch memory","MIPS, DEC Alpha"],["Memory-memory","all operands in memory","DEC VAX"]]}},
    "Modern processors use **general-purpose registers**. RISC machines use load-store; CISC machines like IA32 mix register-register and register-memory.",
    {note:"Exam favourite: write C = A + B for each architecture. The number of instructions differs, but each version does the same work."}
  ],
  example:[
    "**C = A + B** on each architecture (Lec 11, slide 9):",
    {table:{head:["Stack","Accumulator","Load-store","Memory-memory"],rows:[["Push A","Load A","Load R1, A","Add C, A, B"],["Push B","Add B","Load R2, B",""],["Add","Store C","Add R3, R1, R2",""],["Pop C","","Store R3, C",""]]}}
  ],
  exercises:[
    {q:"Name the ISA philosophy: (a) one instruction multiplies two polynomials; (b) every instruction is 4 bytes and only load/store access memory.",a:["(a) **CISC** (the VAX had such an instruction). (b) **RISC** with a load-store architecture (MIPS)."]},
    {q:"Write D = A − B for a stack machine and for an accumulator machine.",a:["Stack: **Push A, Push B, Sub, Pop D** (Sub takes the top two values: A − B).","Accumulator: **Load A, Sub B, Store D**."]},
    {q:"Why does a load-store architecture make hardware easier to optimise?",a:["Arithmetic only uses registers, so every ALU instruction has the same simple form and timing; memory is touched by just two instruction types (load, store). This regularity makes fixed-length encoding and pipelining easier."]}
  ],
  real:"Your laptop's x86 chip is CISC on the outside but internally breaks instructions into RISC-like micro-operations; your phone's ARM chip is RISC.",
  visual:[{blocks:{w:340,h:150,nodes:[{id:"m",label:"Memory\nA, B, C",x:6,y:50,w:90,h:50},{id:"r",label:"Registers\nR1, R2, R3",x:130,y:50,w:90,h:50,hi:1},{id:"a",label:"ALU\nadd",x:250,y:50,w:84,h:50}],wires:[["m","r","Load"],["r","a"],["a","r"]],cap:"Load-store: values travel memory → registers → ALU → registers, and only Load/Store touch memory."}}]
},

{ id:"D2", part:"Processor: ISA and datapath", title:"Memory, endianness and addressing modes",
  nutshell:"A **k-bit address** reaches **2ᵏ locations**. **Big-endian** stores the **most significant byte at the lowest address** (MIPS, IBM 360, SPARC); **little-endian** stores the **least significant byte first** (Intel x86, DEC Alpha). MIPS has only **3 addressing modes**: **register**, **immediate**, **displacement** (base + offset).",
  explain:[
    "Each memory transfer moves one word of n bits over the data bus; the address goes over a k-bit address bus.",
    {table:{head:["Mode","Example","Meaning"],rows:[["Register","Add R4, R3","R4 ← R4 + R3"],["Immediate","Add R4, #3","R4 ← R4 + 3"],["Displacement","Add R4, 100(R1)","R4 ← R4 + Mem[100 + R1]"],["Register indirect","Add R4, (R1)","R4 ← R4 + Mem[R1]"],["Indexed / base","Add R3, (R1+R2)","R3 ← R3 + Mem[R1 + R2]"],["Direct / absolute","Add R1, (1001)","R1 ← R1 + Mem[1001]"],["Memory indirect","Add R1, @(R3)","R1 ← R1 + Mem[Mem[R3]]"],["Auto-increment","Add R1, (R2)+","R1 ← R1 + Mem[R2]; R2 ← R2 + d"],["Auto-decrement","Add R1, −(R2)","R2 ← R2 − d; R1 ← R1 + Mem[R2]"],["Scaled","Add R1, 100(R2)[R3]","R1 ← R1 + Mem[100 + R2 + R3·d]"]]}},
    {note:"MIPS lw $t0, 8($s1) is the displacement mode: address = $s1 + 8."}
  ],
  example:[
    "**0xDEADBEEF** stored at address 0:",
    {table:{head:["Address","Big-endian","Little-endian"],rows:[["0","DE","EF"],["1","AD","BE"],["2","BE","AD"],["3","EF","DE"]]}}
  ],
  exercises:[
    {q:"A processor has a 24-bit address bus and byte-addressable memory. How many locations can it address?",a:["2²⁴ = **16 777 216** locations (16 MiB)."]},
    {q:"The word 0x12345678 is stored at address 100 on a little-endian machine. Which byte is at address 102?",a:["Little-endian puts 78 at 100, 56 at 101, **34 at 102**, 12 at 103."]},
    {q:"Name the addressing mode of each operand in lw $t0, 12($sp) and addi $t1, $t1, 4.",a:["lw: $t0 is **register**, 12($sp) is **displacement**.","addi: $t1 is **register**, 4 is **immediate**."]}
  ],
  real:"Network protocols send numbers big-endian (\"network byte order\"), so an Intel PC must swap bytes before sending; that is what htonl() does in C.",
  visual:[{bitfield:{fields:[{name:"addr 0",w:8,val:"DE"},{name:"addr 1",w:8,val:"AD"},{name:"addr 2",w:8,val:"BE"},{name:"addr 3",w:8,val:"EF"}],cap:"Big-endian: the most significant byte DE sits at the lowest address."}}]
},

{ id:"D3", part:"Processor: ISA and datapath", title:"Operations, instruction formats and expanding opcodes",
  nutshell:"Instructions are **variable-length** (x86: 1–17 bytes, VAX: 1–54; compact but hard to decode), **fixed-length** (MIPS: 4 bytes; easy fetch, decode and pipelining), or **hybrid**. An instruction is an **opcode** plus operands. With fixed length, an **expanding opcode** gives instructions with fewer operands a longer opcode, so no bits are wasted.",
  explain:[
    "Standard operation groups: data movement, arithmetic, shift, logical, control flow, subroutine linkage, interrupt, synchronisation, string, graphics.",
    "The 10 most frequent integer instructions are load (22%), conditional branch (20%), compare (16%), store (12%), add (8%) … together 96%. **Amdahl's law: make the common case fast.**",
    {h:"Expanding opcode, step by step"},
    {ol:["Start with the type that has the **most operands**: its opcode gets the bits left over.","Not every opcode value is used by that type. Each unused value becomes a **prefix** for the next type.","The next type has fewer operand bits, so its opcode is prefix + the freed bits."]},
    {note:"Count: if type A uses a of the 2ⁿ opcode values, type B can have (2ⁿ − a) · 2ᶠ instructions, where f is the number of bits freed by dropping one operand."}
  ],
  example:[
    "**Lec 11:** 16-bit instructions, type A has 2 operands of 5 bits, type B has 1 operand of 5 bits.",
    "First attempt: a 6-bit opcode for both wastes 5 bits in type B and allows only 2⁶ = 64 instructions.",
    "Expanding opcode: type A keeps a 6-bit opcode; type B uses an **11-bit opcode** (6 + 5) and one 5-bit operand. No bits wasted, more instructions.",
    {bitfield:{fields:[{name:"opcode",w:6,val:"6 bits"},{name:"operand",w:5,val:"5"},{name:"operand",w:5,val:"5"}],cap:"Type A"}},
    {bitfield:{fields:[{name:"opcode (expanded)",w:11,val:"11 bits"},{name:"operand",w:5,val:"5"}],cap:"Type B"}}
  ],
  exercises:[
    {q:"16-bit instructions, operands are 5 bits. There are 60 type-A instructions (2 operands). What is the largest number of type-B instructions (1 operand)?",a:["Type A opcode: 16 − 10 = 6 bits → 64 values, 60 used, **4 free**.","Each free value extends by the 5 bits of the dropped operand: 4 · 2⁵ = **128 type-B instructions**."]},
    {q:"Give two advantages of fixed-length instructions and one of variable-length.",a:["Fixed: easy fetch and decode; simpler pipelining and parallelism.","Variable: more compact code (smaller programs)."]}
  ],
  real:"ARM phones use a second, 16-bit instruction set (Thumb) next to the 32-bit one: shorter instructions mean smaller code where memory is tight.",
  visual:[{code:{text:"type A: [ opcode 6 ][ op 5 ][ op 5 ]   uses a of 64 opcodes\ntype B: [ unused prefix 6 | 5 more ][ op 5 ]\n        (64 − a) prefixes × 32 = type-B count",cap:"Unused opcodes of type A become prefixes for type B."}}]
},

{ id:"D4", part:"Processor: ISA and datapath", title:"The datapath: five stages and their elements",
  nutshell:"The processor = **datapath** (does the work) + **control** (tells it what to do). A MIPS instruction goes through **Fetch** (read instruction at PC, PC ← PC + 4), **Decode** (read registers, sign-extend the immediate), **ALU** (compute, compare, address), **Memory** (only lw/sw), **Result write** (write a register). Branch target = **PC + 4 + imm × 4**.",
  explain:[
    {table:{head:["Element","What it does"],rows:[["PC","register holding the instruction address; updated at the next rising clock edge"],["Instruction memory","outputs the instruction at the given address"],["Adder","PC + 4, and PC + 4 + offset for branches"],["Register file","32 registers × 32 bits; read 2, write 1 per instruction (RegWrite)"],["Sign extend","16-bit immediate → 32 bits, copying the sign bit"],["Shift left 2","branch offset counts words, so × 4"],["ALU","4-bit ALUcontrol: 0000 AND, 0001 OR, 0010 add, 0110 subtract, 0111 slt, 1100 NOR; isZero output"],["Data memory","read (MemRead) or write (MemWrite), never both"],["Multiplexers","choose between two sources: RegDst, ALUSrc, MemToReg, PCSrc"]]}},
    "**Why the multiplexers?** I-type writes rt (Inst[20:16]) but R-type writes rd (Inst[15:11]) → RegDst. ALU input 2 is a register or the sign-extended immediate → ALUSrc. The written value comes from the ALU or from memory → MemToReg. The next PC is PC + 4 or the branch target → PCSrc.",
    {note:"beq uses the ALU to subtract: isZero = 1 means the registers are equal. A separate adder computes the target at the same time."}
  ],
  example:[
    "**lw $3, 20($1)** through the stages (Lec 12, slide 7): Fetch reads the instruction at PC. Decode reads $1 and takes 20 as operand 2. ALU computes MemAddr = $1 + 20. Memory reads Mem[MemAddr]. Result write stores it in $3."
  ],
  exercises:[
    {q:"Which stages does sw $t0, 4($s0) actually use, and which is idle?",a:["Fetch, Decode, ALU (address $s0 + 4), Memory (write $t0). **Result write is idle**: a store writes no register."]},
    {q:"beq $9, $0, 3 is at address 2000. Where does it go if taken?",a:["Target = PC + 4 + 3 × 4 = 2004 + 12 = **2016**."]},
    {q:"Why does the register file need only two read ports and one write port?",a:["No MIPS instruction reads more than two registers (rs, rt) or writes more than one (rd or rt)."]}
  ],
  real:"Every phone and laptop processor still follows this fetch–decode–execute–memory–write pattern; modern chips just overlap many instructions at once (pipelining, the next lecture topic).",
  visual:[{blocks:{w:340,h:110,nodes:[{id:"f",label:"Fetch\nPC → inst",x:4,y:30,w:60,h:50},{id:"d",label:"Decode\nregs, imm",x:72,y:30,w:60,h:50},{id:"a",label:"ALU\ncompute",x:140,y:30,w:60,h:50,hi:1},{id:"m",label:"Memory\nlw / sw",x:208,y:30,w:60,h:50},{id:"w",label:"Write\nregister",x:276,y:30,w:60,h:50}],wires:[["f","d"],["d","a"],["a","m"],["m","w"]],cap:"Five stages; stores and branches skip the write stage, non-memory instructions pass through the memory stage."}}]
},

{ id:"D5", part:"Processor: ISA and datapath", title:"Control signals for each instruction",
  nutshell:"Playing the controller means setting **RegDst, ALUSrc, MemToReg, RegWrite, MemRead, MemWrite, PCSrc** and the **ALU operation** for each instruction. **R-type**: RegDst 1, ALUSrc 0, MemToReg 0, RegWrite 1. **lw**: RegDst 0, ALUSrc 1, MemToReg 1, RegWrite 1, MemRead 1. **sw**: ALUSrc 1, MemWrite 1, RegWrite 0. **beq**: ALUSrc 0, ALU subtract, PCSrc = isZero.",
  explain:[
    "Mux conventions used here (the usual textbook ones): **RegDst** 1 = rd (Inst[15:11]), 0 = rt (Inst[20:16]); **ALUSrc** 1 = sign-extended immediate, 0 = register; **MemToReg** 1 = from memory, 0 = from ALU; **PCSrc** 1 = branch target, 0 = PC + 4.",
    {table:{head:["Instruction","RegDst","ALUSrc","MemToReg","RegWrite","MemRead","MemWrite","ALU op","PCSrc"],rows:[["R-type (add, sub, and, or, slt)","1","0","0","1","0","0","from funct","0"],["addi","0","1","0","1","0","0","add","0"],["andi / ori","0","1","0","1","0","0","and / or","0"],["lw","0","1","1","1","1","0","add","0"],["sw","X","1","X","0","0","1","add","0"],["beq","X","0","X","0","0","0","subtract","isZero"],["bne","X","0","X","0","0","0","subtract","NOT isZero"]]}},
    "**X = don't care**: when RegWrite = 0 nothing is written, so it doesn't matter which register number or value the muxes pass on.",
    {note:"Lecture 13 (Control) is not in your materials yet. If your lecturer uses different 0/1 meanings for a mux, keep the logic and swap the bit."}
  ],
  example:[
    "**sw $21, −50($22)**: ALU computes $22 + (−50) → ALUSrc = 1, ALU op add. Read data 2 ($21) goes to the data memory's Write Data → MemWrite = 1. Nothing is written to a register → RegWrite = 0, so RegDst and MemToReg are X."
  ],
  exercises:[
    {q:"Give all control signals for slt $t0, $s1, $s2.",a:["R-type: **RegDst 1, ALUSrc 0, MemToReg 0, RegWrite 1, MemRead 0, MemWrite 0, ALU op slt (0111), PCSrc 0**."]},
    {q:"Someone sets MemToReg = 0 for lw by mistake. What gets written into the destination register?",a:["The **ALU result**, i.e. the memory address ($rs + offset), instead of the data read from memory."]},
    {q:"Why can RegDst be X for beq but not for addi?",a:["beq writes no register (RegWrite = 0), so the write-register number is ignored. addi writes rt, so RegDst must select Inst[20:16]: **0**."]}
  ],
  real:"In a real chip these signals come from a small decoder circuit driven by the opcode, exactly the kind of combinational circuit you designed in the first half of the course.",
  visual:[{blocks:{w:340,h:160,nodes:[{id:"op",label:"opcode\nInst[31:26]",x:6,y:56,w:82,h:48},{id:"c",label:"Control\nunit",x:110,y:56,w:80,h:48,hi:1},{id:"s",label:"RegDst, ALUSrc\nMemToReg\nRegWrite\nMemRead\nMemWrite, ALUOp",x:210,y:20,w:126,h:120}],wires:[["op","c"],["c","s"]],cap:"The control unit turns the opcode (and funct, for the ALU) into the datapath's control signals."}}]
}

);
