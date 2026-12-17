from h import w, code, table
C = {}
W = {"ca": C}

# ---------------- V1 ISA design
C[("V1", 0)] = w(
 ["Do the same calculation three times, once per machine style.",
  "Stack: push operands, operations pop two and push one. Accumulator: one hidden register combined with one memory operand per instruction.",
  "Load–store: only Load and Store touch memory; everything else uses registers."],
 [("Stack", "Push A, Push B, Add (A + B on top), Push D, Mul, Pop C."),
  ("Accumulator", "Load A (acc = A), Add B, Mul D, Store C."),
  ("Load–store", "Load R1, A · Load R2, B · Add R3, R1, R2 · Load R4, D · Mul R5, R3, R4 · Store R5, C.")],
 terms=[("accumulator", "a single built-in register that every arithmetic instruction uses")],
 check="Each version computes (A + B) first, then multiplies by D.",
 trap="Using a register operand in the stack version.")

C[("V1", 1)] = w(
 ["Split 0x12345678 into bytes: 12, 34, 56, 78. 0x12 is the most significant.",
  "Big-endian puts the most significant byte at the lowest address; little-endian puts the least significant there.",
  "Address 101 is the second byte in each layout."],
 [("Bytes", "12 34 56 78 (most → least significant)."),
  ("Big-endian", "100: 12, 101: **34**, 102: 56, 103: 78."),
  ("Little-endian", "100: 78, 101: **56**, 102: 34, 103: 12.")],
 terms=[("endianness", "the order in which a word's bytes are stored in memory")],
 check="Big-endian reads left to right as written; little-endian is reversed.",
 trap="Reversing the hex digits (87 65 43 21) instead of the bytes.")

C[("V1", 2)] = w(
 ["Ask where the operand actually comes from: a register, the instruction itself, or memory.",
  "For memory, how is the address formed?",
  "@ means \"the memory word holds an address\"; (R2)+ means \"use R2, then advance it\"."],
 [("(a) lw $t0, 12($s2)", "Address = 12 + $s2 → **displacement**."),
  ("(b) addi … 4", "The constant is in the instruction → **immediate**."),
  ("(c) add $t0, $t1, $t2", "All operands in registers → **register**."),
  ("(d) Add R1, @(R3)", "Mem[R3] holds the address: R1 ← R1 + Mem[Mem[R3]] → **memory indirect**."),
  ("(e) Add R1, (R2)+", "Use Mem[R2], then R2 ← R2 + d → **auto-increment**.")],
 check="Only (a), (d) and (e) touch memory.",
 trap="Calling (d) register indirect: it goes through memory twice.")

C[("V1", 3)] = w(
 ["Fixed opcode: count the codes a 6-bit opcode gives.",
  "Expanding opcode: Type-A uses 6-bit codes; each unused 6-bit code can be extended by the 5 bits Type-B doesn't use.",
  "For the maximum, use as few Type-A codes as allowed (at least 1)."],
 [("(a) Fixed", "2⁶ = **64** instructions in total (Type-B wastes 5 bits)."),
  ("(b) Unused prefixes", "64 − 60 = 4."),
  ("Type-B count", "Each prefix + 5 extra bits = 32 codes → 4 × 32 = **128**."),
  ("(c) General total", "k Type-A + (64 − k) × 32 Type-B; it grows as k shrinks."),
  ("Maximum", "k = 1: 1 + 63 × 32 = **2017**.")],
 terms=[("expanding opcode", "unused opcode values are extended with spare bits to make more opcodes for shorter instructions")],
 check="16 = 6 + 5 + 5 bits for Type-A; Type-B has 6 + 5 used, 5 spare.",
 trap="Adding 64 + 128 instead of counting what fits.")

C[("V1", 4)] = w(
 ["12 bits = 4-bit opcode + two 4-bit register fields for Type-A.",
  "Each level keeps one unused prefix and extends it with the next free 4-bit field.",
  "Count how many prefixes remain after Type-A, then after Type-B."],
 [("Type-A", "4-bit opcode → 16 codes; 15 used → 1 left."),
  ("Type-B", "That prefix + 4 bits → 16 codes; 15 used → 1 left."),
  ("Type-C", "That prefix + 4 more bits → **16** instructions.")],
 check="12 bits for Type-C: 4 + 4 + 4, all opcode.",
 trap="Answering 15 by forgetting the last prefix can use all 16 extensions.")

C[("V1", 5)] = w(
 ["Compare on four points: instruction complexity, length, program size, hardware.",
  "CISC example: x86. RISC example: MIPS, ARM.",
  "Two points each is enough."],
 [("CISC", "Complex instructions (memory operands, string operations); variable length (1–17 bytes on x86); fewer instructions per program; complex decoding hardware."),
  ("RISC", "Few simple instructions; fixed 4-byte length; load–store; easy to pipeline; more instructions per program but each is fast.")],
 check="MIPS is RISC: fixed 32-bit instructions, only lw/sw touch memory.",
 trap="Saying RISC programs are always shorter.")

# ---------------- V2 datapath
C[("V2", 0)] = w(
 ["Every instruction is fetched, and every one reads registers and uses the ALU.",
  "Only loads and stores use data memory.",
  "Only instructions that produce a register result write the register file."],
 [("All", "IM, register read and ALU are used by add, lw, sw and beq."),
  ("Data memory", "lw reads; sw writes; add and beq don't use it."),
  ("Register write", "add and lw write; sw and beq don't."),
  ("Table", table(["", "IM", "Reg read", "ALU", "Data mem", "Reg write"], [["add", "✓", "✓", "✓", "", "✓"], ["lw", "✓", "✓", "✓", "read", "✓"], ["sw", "✓", "✓", "✓", "write", ""], ["beq", "✓", "✓", "compare", "", ""]])),
  ("Consequence", "lw uses all five units, so it sets the single-cycle clock.")],
 check="beq uses the ALU to subtract and test for zero.",
 trap="Marking a register write for sw.")

C[("V2", 1)] = w(
 ["During fetch, an adder already computes PC + 4. Why not reuse it?",
  "The offset counts instructions. How many bytes apart are instructions?",
  "Storing ×4-ready values would waste two bits that are always 00."],
 [("PC + 4", "It is already computed in fetch, so the target is relative to the next instruction."),
  ("× 4", "imm counts instructions (words); words are 4 bytes apart, so shift left by 2 to get bytes."),
  ("Bonus", "Not storing the two 00 bits lets 16 bits reach 4 × as far.")],
 check="beq at 1000 with imm 3 → 1004 + 12 = 1016.",
 trap="Computing PC + imm in bytes.")

C[("V2", 2)] = w(
 ["For j: where does the target address come from, and which mux picks the next PC?",
  "j's target = top 4 bits of PC + 4, then Inst[25:0] shifted left by 2.",
  "For sll: the amount sits in the shamt field, Inst[10:6], and the ALU must be able to shift."],
 [("j: build the address", "Shift Inst[25:0] left by 2 (28 bits), join with PC+4[31:28]."),
  ("j: choose it", "Add a mux after the PCSrc mux, controlled by a new signal **Jump**."),
  ("sll: amount", "Send shamt (Inst[10:6]) to the ALU."),
  ("sll: operation", "Let the ALU shift rt's value, and add a shift code to ALU control.")],
 check="j needs no register or ALU; sll needs no memory.",
 trap="Routing j's target through the branch adder.")

C[("V2", 3)] = w(
 ["lw is I-format: rs is the base, rt the destination.",
  "RegDst = 0 chooses rt as the write register.",
  "The ALU's second input is the sign-extended immediate (ALUSrc = 1)."],
 [("Read register 1", "rs = **22**."),
  ("Write register", "rt = **21** (RegDst = 0)."),
  ("Immediate", "−50 → 16 bits 0xFFCE."),
  ("Sign-extend", "0xFFFFFFCE, chosen by ALUSrc = 1.")],
 check="0xFFCE: 0x0032 = 50, invert 0xFFCD, + 1 = 0xFFCE. ✓",
 trap="Using rd (Inst[15:11]) as the write register.")

C[("V2", 4)] = w(
 ["How many source registers does any instruction need? How many destinations?",
  "Every extra port costs wires and multiplexers.",
  "Design for the need."],
 [("Need", "At most two sources (rs, rt) and one destination."),
  ("Cost", "Extra ports make the register file bigger and slower."),
  ("Answer", "2 reads + 1 write is exactly enough.")],
 check="R-format add reads rs and rt and writes rd: 2 + 1.",
 trap="Saying a second write port is impossible to build.")

# ---------------- V3 datapath table
C[("V3", 0)] = w(
 ["Encode bne $9, $0, End first and find the immediate (distance to End in instructions).",
  "A = Inst[15:0], C = sign-extended A, D = C × 4, E = (PC + 4) + D.",
  "Is the branch taken? bne branches when the two values differ."],
 [("Immediate", "End is 3 instructions after PC + 4 → A = 0x0003, C = 3."),
  ("Target", "D = 12; E = 1004 + 12 = **1016**."),
  ("Registers", "F = 9, G = $9 = 0; second read is $0, so H = 0 (ALUSrc = 0)."),
  ("ALU", "I = 0 − 0 = 0 → Zero = 1."),
  ("Next PC", "Equal → bne not taken → K = **1004**; B and J are X (nothing written).")],
 check="bne with equal values behaves like a normal instruction: PC + 4.",
 trap="Taking the branch because Zero = 1 (that is beq's rule).")

C[("V3", 1)] = w(
 ["Encode add $8, $8, $10: rs = 8, rt = 10, rd = 8, funct 32.",
  "A is the low 16 bits of the instruction, even though add has no immediate.",
  "The branch adder computes something for every instruction; only its use is controlled."],
 [("Encoding", "000000 01000 01010 01000 00000 100000."),
  ("A", "Low 16 bits 0100 0000 0010 0000 = **0x4020 = 16416**."),
  ("C, D, E", "C = 16416, D = 65664, E = 1008 + 65664 = 66672 (computed but unused)."),
  ("Registers", "B = 8 (rd), F = 8, G = $8 = 0, H = $10 = 0."),
  ("Result", "I = J = 0; K = **1008**.")],
 check="The low 16 bits are rd | shamt | funct = 01000 00000 100000.",
 trap="Writing X for A because add has no immediate.")

C[("V3", 2)] = w(
 ["−1 as a 16-bit immediate is 0xFFFF.",
  "addi writes rt (RegDst = 0) and uses the immediate (ALUSrc = 1).",
  "What is $9 before this line?"],
 [("A, C", "A = 0xFFFF; C = sign-extended = −1 (0xFFFFFFFF)."),
  ("D, E", "D = −4; E = 1012 − 4 = 1008 (unused)."),
  ("Registers", "B = 9 (rt), F = 9, G = $9 = 0."),
  ("ALU", "H = −1 (immediate), I = 0 + (−1) = −1."),
  ("Write", "J = −1 into $9; K = **1012**.")],
 check="$9 goes from 0 to −1.",
 trap="Zero-extending −1 to 0x0000FFFF.")

C[("V3", 3)] = w(
 ["Find the immediate: Loop is at 1000, PC + 4 is 1016.",
  "imm = (target − (PC + 4)) / 4.",
  "$0 − $0 = 0, so Zero = 1: is beq taken?"],
 [("Immediate", "(1000 − 1016) / 4 = −4 → A = 0xFFFC, C = −4."),
  ("Target", "D = −16; E = 1016 − 16 = **1000**."),
  ("ALU", "F = G = 0, H = 0, I = 0 → Zero = 1."),
  ("Next PC", "Branch = 1 and Zero = 1 → taken → K = **1000**; B, J = X.")],
 check="E and K agree because the branch is taken.",
 trap="K = 1016 (not taken).")

C[("V3", 4)] = w(
 ["Do one line at a time and update registers and memory after each line.",
  "Line 1 loads Mem[100 + 4] into $8. Line 2 doubles it into $10.",
  "For each line: encode it, then A = low 16 bits, C = sign-extended, D = 4C, E = PC + 4 + D, F/G = rs and its value, H = second ALU input, I = ALU result, J = written value, K = next PC."],
 [("L1 lw $8, 4($9)", "A = 4, C = 4, D = 16, E = 2020; F = 9, G = 100, H = 4, I = 104, J = Mem[104] = 7 → $8 = 7; K = 2004."),
  ("L2 add $10, $8, $8", "A = 0x5020; F = 8, G = 7, H = 7, I = 14, J = 14 → $10 = 14; K = 2008."),
  ("L3 sw $10, 8($9)", "A = 8; G = 100, H = 8, I = 108 (address); stores 14; J = X; K = 2012."),
  ("L4 beq $10, $8, End", "A = 1, E = 2020; G = 14, H = 7, I = 7 ≠ 0 → not taken; K = 2016."),
  ("L5 slt $11, $8, $10", "A = 0x582A; G = 7, H = 14, I = 1 (7 < 14) → $11 = 1; K = 2020."),
  ("Full table", table(["", "L1", "L2", "L3", "L4", "L5"], [["A", "0x0004", "0x5020", "0x0008", "0x0001", "0x582A"], ["B", "8", "10", "X", "X", "11"], ["C", "4", "20512", "8", "1", "22570"], ["D", "16", "82048", "32", "4", "90280"], ["E", "2020", "84056", "2044", "2020", "92300"], ["F", "9", "8", "9", "10", "8"], ["G", "100", "7", "100", "14", "7"], ["H", "4", "7", "8", "7", "14"], ["I", "104", "14", "108", "7", "1"], ["J", "7", "14", "X", "X", "1"], ["K", "2004", "2008", "2012", "2016", "2020"]]))],
 check="Check live with the datapath tool in Quiz mode.",
 trap="Using the starting value 0 for $8 in line 2.")

C[("V3", 5)] = w(
 ["Go signal by signal: when does each one matter?",
  "RegDst = 1 only for R-type (writes rd). ALUSrc = 1 when the ALU uses the immediate. MemToReg = 1 only for lw.",
  "If an instruction writes no register, RegDst and MemToReg are X."],
 [("bne", "No register write → RegDst X, MemToReg X; ALUSrc 0; RegWrite 0; Branch 1 (on not-zero); ALUop 01."),
  ("add", "RegDst 1, ALUSrc 0, MemToReg 0, RegWrite 1, Branch 0, ALUop 10."),
  ("addi", "RegDst 0, ALUSrc 1, MemToReg 0, RegWrite 1, ALUop 00."),
  ("beq", "As bne, with Branch 1 on zero; ALUop 01."),
  ("Memory signals", "MemRead = MemWrite = 0 for all four.")],
 check="Only addi uses ALUSrc = 1 here; only add uses RegDst = 1.",
 trap="Writing 0 instead of X for RegDst on branches (0 is allowed, but X shows you understand).")

# ---------------- V4 control
C[("V4", 0)] = w(
 ["Ask the questions in order: which register is written, what is the second ALU input, where does the written value come from?",
  "Does addi touch memory? Is it a branch?",
  "Which ALUop means plain addition?"],
 [("Destination", "addi writes rt → RegDst = 0, RegWrite = 1."),
  ("ALU input", "The immediate → ALUSrc = 1."),
  ("Write value", "The ALU result → MemToReg = 0."),
  ("Memory / branch", "MemRead = MemWrite = Branch = 0."),
  ("ALUop", "**00** (add), the same as lw/sw.")],
 check="addi looks like lw without the memory read.",
 trap="ALUop 10, which would make the ALU decode a funct field addi doesn't have.")

C[("V4", 1)] = w(
 ["What do RegDst and MemToReg control?",
  "Do sw and beq write a register?",
  "If nothing is written, does the choice matter?"],
 [("RegDst", "Picks the write-register number."),
  ("MemToReg", "Picks the value to write."),
  ("sw and beq", "RegWrite = 0, so nothing is written."),
  ("So", "Either value is harmless: **X** (don't care).")],
 check="RegWrite must still be 0: that one is not X.",
 trap="Marking RegWrite as X too.")

C[("V4", 2)] = w(
 ["MemToReg = 1 sends the data-memory output to the register write port.",
  "Which instructions want that value?",
  "Which instructions don't write a register at all?"],
 [("Effect", "Every register write gets the memory output instead of the ALU result."),
  ("Still works", "**lw** (wants memory data); **sw, beq** (write no register)."),
  ("Breaks", "**R-type and addi**: they write memory garbage instead of the ALU result.")],
 check="Ask for each instruction: does it write a register, and with what?",
 trap="Saying sw breaks.")

C[("V4", 3)] = w(
 ["ALUop 00 means add, 01 subtract (for beq), 10 means: look at funct.",
  "For or and sub, use the funct bits in the ALU-control equations.",
  "The 4-bit codes: AND 0000, OR 0001, add 0010, sub 0110, slt 0111."],
 [("(a) sw", "ALUop 00 → add → **0010**."),
  ("(b) or", "ALUop 10, funct 100101 → **0001** (OR)."),
  ("(c) sub", "ALUop 10, funct 100010 → **0110** (subtract: bit 2 = invert B and add 1).")],
 check="sub and beq both give 0110.",
 trap="Using 0010 for sub.")

C[("V4", 4)] = w(
 ["bne branches when the ALU result is **not** zero.",
  "The current rule is PCSrc = Branch AND Zero.",
  "Add a new signal for bne and an extra term to PCSrc."],
 [("New signal", "**BranchNE** = 1 only for opcode 0x05."),
  ("New PCSrc", "(Branch AND Zero) OR (BranchNE AND NOT Zero)."),
  ("Other signals", "As beq: ALUop 01 (subtract), RegWrite 0, MemWrite 0.")],
 check="bne with different values: Zero = 0 → BranchNE AND NOT Zero = 1 → branch.",
 trap="Reusing Branch for bne, which would branch on equal values.")

C[("V4", 5)] = w(
 ["Single-cycle: every instruction takes the slowest instruction's time.",
  "Ideal: each class uses its own time; weight by the mix.",
  "Times from the slides: lw 8, sw 7, R-type 6, beq 5 ns."],
 [("Single cycle", "100 × 8 ns = **800 ns**."),
  ("Ideal", "25 × 8 + 10 × 7 + 45 × 6 + 20 × 5 = 200 + 70 + 270 + 100 = **640 ns**."),
  ("Waste", "(800 − 640) / 800 = 20%.")],
 check="Average ideal time 6.4 ns < 8 ns.",
 trap="Using the plain average of the four times.")

# ---------------- V5 performance
C[("V5", 0)] = w(
 ["CPU time = cycles ÷ clock rate, so cycles = time × rate.",
  "Find A's cycles; B needs 1.2 times as many.",
  "B's rate = B's cycles ÷ target time."],
 [("A's cycles", "10 s × 400 × 10⁶ = 4 × 10⁹."),
  ("B's cycles", "1.2 × 4 × 10⁹ = 4.8 × 10⁹."),
  ("B's clock", "4.8 × 10⁹ / 6 s = **800 MHz**.")],
 check="4.8 × 10⁹ cycles at 800 MHz = 6 s. ✓",
 trap="Scaling the frequency by 10/6 only and forgetting the 1.2.")

C[("V5", 1)] = w(
 ["Cycles = Σ (number of instructions of a class × its CPI).",
  "The faster binary has fewer cycles, not fewer instructions.",
  "CPI = cycles ÷ instruction count."],
 [("Binary 1", "2·1 + 1·2 + 2·3 = **10** cycles, 5 instructions."),
  ("Binary 2", "4·1 + 1·2 + 1·3 = **9** cycles, 6 instructions."),
  ("(1)", "Binary 2 is faster by 10/9 ≈ **1.11**."),
  ("(2)", "CPI₁ = 10/5 = **2.0**; CPI₂ = 9/6 = **1.5**.")],
 check="More instructions can still mean fewer cycles if they are cheaper.",
 trap="Choosing binary 1 because it has fewer instructions.")

C[("V5", 2)] = w(
 ["Time = instructions × CPI × cycle time; the instruction count is the same.",
  "Compute time per instruction on each machine.",
  "Speedup = slower time ÷ faster time."],
 [("A", "2.0 × 10 ns = 20 ns per instruction."),
  ("B", "1.2 × 20 ns = 24 ns per instruction."),
  ("Answer", "**A is faster by 24/20 = 1.2**.")],
 check="Lower CPI alone does not win: B's cycle is twice as long.",
 trap="Picking B because its CPI is lower.")

C[("V5", 3)] = w(
 ["Amdahl: new time = affected part ÷ speedup + unaffected part.",
  "4× faster means 25 s. What is the unaffected part?",
  "For 5×, compare the target with the unaffected part alone."],
 [("Unaffected", "100 − 80 = 20 s."),
  ("4×", "25 = 80/s + 20 → 80/s = 5 → **s = 16**."),
  ("5×", "20 = 80/s + 20 → 80/s = 0: **impossible**.")],
 terms=[("Amdahl's law", "the overall speedup is limited by the part you did not speed up")],
 check="80/16 + 20 = 25 s = 100/4. ✓",
 trap="Answering s = 5 for 5×.")

C[("V5", 4)] = w(
 ["Half of 12 s is floating point.",
  "Only that half becomes 5 × faster.",
  "Speedup = old time ÷ new time."],
 [("FP part", "6 s → 6/5 = 1.2 s."),
  ("Other part", "6 s, unchanged."),
  ("New time", "7.2 s."),
  ("Speedup", "12 / 7.2 = **1.67**.")],
 check="Far below 5 because only half the time improved.",
 trap="Answering 5 or 2.5.")

C[("V5", 5)] = w(
 ["CPI = weighted average of the class CPIs.",
  "Time = instructions × CPI ÷ clock rate.",
  "Same count and clock, so speedup = old CPI ÷ new CPI."],
 [("(a) CPI", "0.5·1 + 0.3·3 + 0.2·2 = **1.8**."),
  ("(b) Time", "10⁹ × 1.8 / (2 × 10⁹) = **0.9 s**."),
  ("(c) New CPI", "0.5·1 + 0.3·2 + 0.2·2 = 1.5."),
  ("Speedup", "1.8 / 1.5 = **1.2**.")],
 check="New time 0.75 s; 0.9 / 0.75 = 1.2. ✓",
 trap="Using the unweighted average of 1, 3 and 2.")

C[("V5", 6)] = w(
 ["Use the iron law: time = instruction count × CPI × cycle time.",
  "For each factor, ask who decides it.",
  "The compiler chooses which instructions; the hardware design decides how many cycles each takes and how long a cycle is."],
 [("Compiler", "Instruction count (and the mix, so CPI)."),
  ("ISA", "Instruction count and CPI."),
  ("Organisation", "CPI and cycle time."),
  ("Clock technology", "Cycle time.")],
 check="Only technology changes nothing but the cycle time.",
 trap="Saying the compiler changes the cycle time.")

# ---------------- V6 pipelining
C[("V6", 0)] = w(
 ["Without pipelining, an instruction runs all three steps before the next one starts.",
  "Time per instruction = 3 × 1 ns.",
  "Bandwidth = instructions ÷ total time."],
 [("Per instruction", "3 ns."),
  ("Total", "6 × 3 = **18 ns**."),
  ("Bandwidth", "6 / 18 ns = **3.33 × 10⁸ instructions/s**.")],
 check="One instruction every 3 ns = 1/3 × 10⁹ per second.",
 trap="Using 6 × 1 ns.")

C[("V6", 1)] = w(
 ["Ideal: one instruction finishing every 1 ns step.",
  "Without pipelining, one finishes every 3 ns.",
  "Does N change the rate?"],
 [("Ideal", "10⁹ /s."),
  ("Actual", "3.33 × 10⁸ /s → **33%**."),
  ("N instructions", "3N ns → still 3.33 × 10⁸ /s, 33% for every N.")],
 check="Without overlap, the rate never improves with more instructions.",
 trap="Thinking more instructions raise the throughput.")

C[("V6", 2)] = w(
 ["Pipelined time = (stages + N − 1) × stage time.",
  "The first instruction takes all 3 stages; each later one finishes 1 ns after the previous.",
  "For large N, N/(N + 2) tends to 1."],
 [("6 instructions", "(3 + 6 − 1) × 1 ns = **8 ns**."),
  ("Bandwidth", "6 / 8 ns = **7.5 × 10⁸ /s** → **75%**."),
  ("N instructions", "**(N + 2) ns** → N/(N + 2) × 10⁹ /s."),
  ("Large N", "Approaches **10⁹ (100%)**; speedup approaches 3, the number of stages.")],
 check="N = 1000: 1000/1002 ≈ 99.8%.",
 trap="Using N × 1 ns and forgetting the fill time.")

C[("V6", 3)] = w(
 ["Single cycle: one cycle per instruction. 100 MHz → 10 ns per cycle.",
  "Pipeline: stages + N − 1 cycles. 400 MHz → 2.5 ns per cycle.",
  "Check whether any instruction uses a result of an earlier one."],
 [("(a)", "4 instructions → **4 cycles**."),
  ("(b)", "4 × 10 ns = **40 ns**."),
  ("(c)", "5 + 4 − 1 = **8 cycles**."),
  ("(d)", "8 × 2.5 ns = **20 ns**."),
  ("Hazards", "$t0–$t3 are never read later, so there are none.")],
 check="1/400 MHz = 2.5 ns. ✓",
 trap="Counting 4 × 5 = 20 cycles for the pipeline.")

C[("V6", 4)] = w(
 ["Pipeline cycles = stages + N − 1.",
  "Multiply each machine's cycles by its cycle time.",
  "Why is the speedup less than 5?"],
 [("Pipeline", "(5 + 999) × 2.5 ns = **2510 ns**."),
  ("Single cycle", "1000 × 8 ns = **8000 ns**."),
  ("Speedup", "8000 / 2510 = **3.19**."),
  ("Why not 5", "5 × 2.5 ns = 12.5 ns > 8 ns: the stages are unequal and registers add overhead.")],
 check="Speedup = 5 only if stage time = 8/5 = 1.6 ns.",
 trap="Assuming the speedup always equals the number of stages.")

C[("V6", 5)] = w(
 ["Every stage runs on the same clock.",
  "Which stage takes the longest?",
  "The cycle must fit that stage."],
 [("Stage times", "2, 1, 2, 2, 1 ns."),
  ("Slowest", "2 ns."),
  ("So", "The cycle must be ≥ 2 ns (≤ 500 MHz); 1.6 ns is too short. The sheet's 400 MHz (2.5 ns) adds margin for the pipeline registers.")],
 check="Fast stages simply wait for the clock.",
 trap="Dividing the total time evenly.")

C[("V6", 6)] = w(
 ["Which register does sub read, and which instruction writes it?",
  "In which stage does add write its result, and in which does sub read it?",
  "Fix: take the result before it is written back."],
 [("Dependence", "sub reads $t0, which add writes."),
  ("Timing", "sub reads in ID (cycle 3); add writes in WB (cycle 5): too late."),
  ("Forwarding", "Feed add's ALU result from the EX/MEM register straight into sub's ALU input: no stall."),
  ("Without forwarding", "Stall sub 2 cycles.")],
 terms=[("data hazard", "an instruction needs a value that an earlier instruction has not written yet"), ("forwarding", "a bypass path that passes a result to a later instruction before write-back")],
 check="add's result exists at the end of its EX stage, exactly when sub's EX needs it.",
 trap="Saying the result is simply wrong: the hardware detects it and forwards or stalls.")
