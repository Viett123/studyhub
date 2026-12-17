from h import w, code, table
C = {}
W = {"ca": C}

# ---------------- D1
C[("D1", 0)] = w(
 ["CISC: few instructions that each do a lot. RISC: many simple, fixed-size instructions.",
  "Multiplying two polynomials in one instruction: simple or complex?",
  "Fixed 4-byte instructions where only load and store touch memory: which style?"],
 [("(a)", "One instruction does a lot of work → **CISC** (the VAX had such an instruction)."),
  ("(b)", "Fixed length, load–store → **RISC** (MIPS).")],
 check="MIPS is the course's RISC example; x86 and VAX are CISC.",
 trap="Calling (b) CISC because it mentions memory.")

C[("D1", 1)] = w(
 ["Stack: push both operands, the operation pops them and pushes the result.",
  "Order matters for subtraction: which one is on top when Sub runs?",
  "Accumulator: load one operand, subtract the other from memory, store."],
 [("Stack", "Push A, Push B, Sub (pops B then A, pushes A − B), Pop D."),
  ("Accumulator", "Load A, Sub B, Store D.")],
 check="Both compute A − B, not B − A.",
 trap="Pushing B first, which gives B − A.")

C[("D1", 2)] = w(
 ["Which kind of operation is slow and unpredictable: register or memory access?",
  "If only two instruction types touch memory, what do all the others look like?",
  "Regular instructions are easier to decode and pipeline."],
 [("Memory is limited", "Only load and store touch memory."),
  ("Uniform arithmetic", "Every ALU instruction is register-to-register, with the same shape and timing."),
  ("Payoff", "Fixed-length encoding, simple decoding and easy pipelining.")],
 check="This is the MIPS design: lw/sw only for memory.",
 trap="Saying load–store programs are shorter (they are usually longer).")

# ---------------- D2
C[("D2", 0)] = w(
 ["n address bits name 2ⁿ locations.",
  "Byte-addressable: each location is 1 byte.",
  "2²⁰ = 1 Mi."],
 [("Locations", "2²⁴ = **16 777 216**."),
  ("In MiB", "2²⁴ / 2²⁰ = 16 MiB.")],
 check="2²⁴ = 2⁴ × 2²⁰ = 16 × 1 048 576.",
 trap="Answering 24 or 24 MB.")

C[("D2", 1)] = w(
 ["Bytes of 0x12345678: 12, 34, 56, 78 (most to least significant).",
  "Little-endian: least significant byte at the lowest address.",
  "Count up from address 100."],
 [("Layout", "100: 78, 101: 56, 102: 34, 103: 12."),
  ("Answer", "Address 102 holds **0x34**.")],
 check="On a big-endian machine address 102 would hold 0x56.",
 trap="Reversing digits instead of bytes.")

C[("D2", 2)] = w(
 ["For each operand ask: is it a register, a constant in the instruction, or a memory address built from a register + constant?",
  "lw has two operands; addi has three (one is a constant).",
  "Name each mode."],
 [("lw: $t0", "**register**."),
  ("lw: 12($sp)", "address = 12 + $sp → **displacement**."),
  ("addi: $t1", "**register**."),
  ("addi: 4", "constant in the instruction → **immediate**.")],
 check="Only the displacement operand touches memory.",
 trap="Calling 12($sp) immediate.")

# ---------------- D3
C[("D3", 0)] = w(
 ["Type-A: 16 bits − 2 operands × 5 bits = opcode bits.",
  "How many opcode values are left unused after 60?",
  "Each unused value can be extended with the 5 bits of the operand type-B doesn't need."],
 [("Type-A opcode", "16 − 10 = 6 bits → 64 values."),
  ("Free", "64 − 60 = **4**."),
  ("Type-B", "4 × 2⁵ = **128**.")],
 check="Type-B uses 6 + 5 opcode bits + 5 operand bits = 16.",
 trap="Answering 4 (forgetting the extension).")

C[("D3", 1)] = w(
 ["Fixed length: where does the next instruction start? Where are the fields?",
  "What does that make easier in the hardware?",
  "Variable length: what does it save?"],
 [("Fixed 1", "Fetch and decode are easy: next instruction at PC + 4, fields at fixed positions."),
  ("Fixed 2", "Pipelining and parallel decoding are simpler."),
  ("Variable", "More compact code: short instructions for simple operations.")],
 check="MIPS (fixed) vs x86 (1–17 bytes).",
 trap="Listing \"faster\" for variable-length.")

# ---------------- D4
C[("D4", 0)] = w(
 ["Follow sw through the five stages: fetch, decode/read, ALU, memory, write-back.",
  "What does the ALU compute for a store?",
  "Does a store write a register?"],
 [("Fetch", "Used."),
  ("Decode", "Reads $s0 and $t0."),
  ("ALU", "Computes the address $s0 + 4."),
  ("Memory", "Writes $t0 to that address."),
  ("Write-back", "**Idle**: a store writes no register.")],
 check="Compare lw, which uses all five stages.",
 trap="Saying the ALU is idle for sw.")

C[("D4", 1)] = w(
 ["Target = (PC + 4) + imm × 4.",
  "PC is 2000.",
  "imm counts instructions."],
 [("PC + 4", "2004."),
  ("Bytes", "3 × 4 = 12."),
  ("Target", "**2016**.")],
 check="Three instructions after the next one: 2004, 2008, 2012 → 2016.",
 trap="2000 + 3 = 2003.")

C[("D4", 2)] = w(
 ["How many registers does any MIPS instruction read? Write?",
  "rs and rt are read; rd or rt is written.",
  "Ports cost size and speed."],
 [("Reads", "At most two (rs, rt)."),
  ("Writes", "At most one (rd or rt)."),
  ("So", "2 read ports + 1 write port, and no more, keeps the register file small and fast.")],
 check="add $t0, $t1, $t2: two reads, one write.",
 trap="Thinking lw needs two writes.")

# ---------------- D5
C[("D5", 0)] = w(
 ["slt is R-type: think of add's signals.",
  "R-type writes rd, uses two registers, writes the ALU result, no memory, no branch.",
  "slt's ALU control code is 0111."],
 [("RegDst", "1 (write rd)."),
  ("ALUSrc", "0 (second input from a register)."),
  ("MemToReg / RegWrite", "0 / 1."),
  ("Memory", "MemRead 0, MemWrite 0."),
  ("ALU and PC", "ALU op slt (0111); PCSrc 0.")],
 check="Same as add except the ALU operation.",
 trap="ALUSrc 1.")

C[("D5", 1)] = w(
 ["MemToReg chooses which value is written back: the ALU result or the memory data.",
  "What did the ALU compute for lw?",
  "With MemToReg = 0, the ALU result is written."],
 [("ALU result for lw", "The address $rs + offset."),
  ("Written", "**The address**, not the loaded data.")],
 check="lw $t0, 4($s0) with $s0 = 100 would put 104 in $t0.",
 trap="Saying nothing is written (RegWrite is still 1).")

C[("D5", 2)] = w(
 ["RegDst chooses the write-register number. When does that number matter?",
  "Does beq write a register? Does addi?",
  "addi writes rt = Inst[20:16]; RegDst = 1 would pick Inst[15:11]."],
 [("beq", "RegWrite 0 → the number is ignored → RegDst X."),
  ("addi", "Writes rt → RegDst must be **0**."),
  ("Why not 1", "Inst[15:11] is part of addi's immediate, not a register number.")],
 check="Don't-care only where the controlled unit has no effect.",
 trap="Calling RegDst X for addi.")

# ---------------- X1 sheet 1
C[("X1", 0)] = w(
 ["List the multiples of 3 between 0 and 15 and mark those rows.",
  "Put them on a 4-variable K-map and check every pair for adjacency (one bit different).",
  "If nothing groups, the minimal SOP is the minterms themselves. Say why."],
 [("Rows", "0, 3, 6, 9, 12, 15 → F = Σm(0, 3, 6, 9, 12, 15)."),
  ("Map", {"kmap": {"vars": ["A", "B", "C", "D"], "ones": [0, 3, 6, 9, 12, 15]}}),
  ("Adjacency", "Every pair differs in at least two bits: no group."),
  ("SOP", "A'B'C'D' + A'B'CD + A'BCD' + AB'C'D + ABC'D' + ABCD."),
  ("Circuit", "4 NOTs, six 4-input ANDs, one 6-input OR.")],
 check="Marks: truth table, minterms, K-map showing no grouping, circuit, and the reason.",
 trap="Forgetting that 0 counts as divisible by 3.")

C[("X1", 1)] = w(
 ["At least two of three inputs are 1.",
  "Each pair of inputs gives one product.",
  "Count gates for three pairs and one OR."],
 [("F", "**AB + AC + BC**."),
  ("Gates", "Three 2-input ANDs, one 3-input OR.")],
 check="A = B = 1, C = 0 → AB = 1 → F = 1.",
 trap="A 3-input AND (that is \"all three\").")

C[("X1", 2)] = w(
 ["Write F as an SOP, then turn both levels into NAND.",
  "NAND–NAND = AND–OR; a single literal C in the OR becomes C' going into the final NAND.",
  "Complements come from NANDs with tied inputs."],
 [("A'", "NAND(A, A)."),
  ("First level", "NAND(A', B) = (A'B)'."),
  ("C'", "NAND(C, C)."),
  ("Output", "NAND((A'B)', C') = A'B + C."),
  ("Count", "**4 NAND gates**.")],
 check="A = 0, B = 1, C = 0 → (A'B)' = 0 → output 1 = F. ✓",
 trap="Feeding C (not C') into the final NAND.")

# ---------------- X2 sheet 2
C[("X2", 0)] = w(
 ["Start with DeMorgan on the bracket: (XY)' = X' + Y'.",
  "Then DeMorgan on each sum: (A + B)' = A'B'.",
  "Look for absorption, then get F' from the remaining rows."],
 [("DeMorgan 1", "((A + B)(B' + C))' = (A + B)' + (B' + C)'."),
  ("DeMorgan 2", "= A'B' + BC'."),
  ("Absorb", "ABC' is covered by BC' → **F = A'B' + BC'** = Σm(0, 1, 2, 6)."),
  ("F' rows", "3, 4, 5, 7."),
  ("Group", "AB' (4, 5) and BC (3, 7) → **F' = AB' + BC**.")],
 check="F and F' cover all 8 rows once each.",
 trap="Writing (B' + C)' = B'C'.")

C[("X2", 1)] = w(
 ["Boolean difference: ∂F/∂X = F(X = 0) ⊕ F(X = 1).",
  "Substitute 0 and 1 for the variable, simplify both, then XOR.",
  "The result is 1 exactly where changing X changes F."],
 [("∂F/∂A", "F(A=0) = C + BD; F(A=1) = B + BD = B. XOR → **B'C + BC'D'**."),
  ("∂F/∂B", "F(B=0) = A'C; F(B=1) = A + A'C + D = A + C + D. XOR → **A + C'D**."),
  ("∂F/∂C", "F(C=0) = AB + BD; F(C=1) = AB + A' + BD = A' + B. XOR → **A'B' + A'D'**."),
  ("∂F/∂D", "F(D=0) = AB + A'C; F(D=1) = AB + A'C + B. XOR → **A'BC'**."),
  ("Read the last one", "D only matters when A = 0, B = 1, C = 0.")],
 terms=[("Boolean difference", "∂F/∂X = F(X=0) ⊕ F(X=1); 1 where X affects F")],
 check="A = 0, B = 1, C = 0: F = D, so D matters there. ✓",
 trap="Forgetting to simplify F(X = 1) before XOR-ing.")

C[("X2", 2)] = w(
 ["Each operation can be written as \"A + something + carry-in\".",
  "So one 4-bit adder is enough, with multiplexers choosing the second operand and the carry-in from OP.",
  "A + B can reach 18: keep the carry out as a fifth bit."],
 [("Encoder", "10-to-4: bit 3 = D₈ + D₉, bit 2 = D₄ + D₅ + D₆ + D₇, bit 1 = D₂ + D₃ + D₆ + D₇, bit 0 = D₁ + D₃ + D₅ + D₇ + D₉."),
  ("Second operand and carry-in", table(["OP", "Operation", "Operand", "Carry-in"], [["00", "A + B", "B", "0"], ["01", "A − B", "B'", "1"], ["10", "A + 1", "0001", "0"], ["11", "A − 1", "1111", "0"]])),
  ("Multiplexers", "A 4:1 MUX per operand bit (OP on the selects) and a 4:1 MUX for the carry-in."),
  ("Output", "The adder output, with the carry as bit 5, is R.")],
 check="A − 1 = A + 1111 (−1 in two's complement), with carry-in 0. ✓",
 trap="Using four separate adders: correct but much more hardware.")

# ---------------- X3 board question
C[("X3", 0)] = w(
 ["Go through the array one element at a time and decide which case applies.",
  "The three cases: negative; non-negative and divisible by 4; other.",
  "$v0 counts only the negative case."],
 [("−3", "Negative: 2(−3) + 0 = **−6**; count 1."),
  ("8", "Divisible by 4: 8/4 − 1 = **1**."),
  ("5", "Other: 5 − 4 = **1**."),
  ("0", "Divisible by 4: 0 − 3 = **−3**."),
  ("−7", "Negative: −14 + 4 = **−10**; count 2."),
  ("12", "Divisible by 4: 3 − 5 = **−2**."),
  ("Result", "**[−6, 1, 1, −3, −10, −2]**, **$v0 = 2**.")],
 check="Two negatives in the input → $v0 = 2.",
 trap="Using the wrong index in the formulas (each case uses i).")

C[("X3", 1)] = w(
 ["imm = (target − (PC + 4)) / 4.",
  "PC = 0x0040003C, so PC + 4 = 0x00400040.",
  "bne is op 5; $t2 = 10."],
 [("Offset", "(0x4C − 0x40) / 4 = 12 / 4 = **3**."),
  ("Fields", "000101 01010 00000 0000000000000011."),
  ("Hex", "**0x15400003**.")],
 check="0x40 + 3 × 4 = 0x4C. ✓",
 trap="Using 0x3C as PC + 4.")

C[("X3", 2)] = w(
 ["The j field stores target ÷ 4 in 26 bits.",
  "Shift 0x00400014 right by 2.",
  "Put op 2 (000010) in front."],
 [("Field", "0x00400014 >> 2 = **0x100005**."),
  ("Hex", "000010 + 26-bit 0x100005 → **0x08100005**.")],
 check="0x100005 × 4 = 0x400014. ✓",
 trap="Forgetting the shift and using 0x400014 directly.")

C[("X3", 3)] = w(
 ["What does srl put into the empty bits on the left? What does sra put there?",
  "Write −8 in hex and shift it right by 2 both ways.",
  "When does the procedure actually shift?"],
 [("−8", "0xFFFFFFF8."),
  ("srl by 2", "Fills with 0s → 0x3FFFFFFE, a huge positive number."),
  ("sra by 2", "Copies the sign bit → 0xFFFFFFFE = **−2**."),
  ("Here", "The shift only runs when x ≥ 0, so srl is fine.")],
 check="For non-negative x, srl and sra give the same result.",
 trap="Saying srl is always wrong for division.")

C[("X3", 4)] = w(
 ["Moving one instruction shifts every line between its old and new place by 4 bytes.",
  "Which branches jump across the part that moved?",
  "Recompute (target − (PC + 4)) / 4 for those; jumps only change if their target moved."],
 [("Edit", "Delete `addi $v0, $v0, 1` in the negative branch; insert it after `srl`."),
  ("beq to nonneg", "nonneg is now 0x00400034 → offset **3** → **0x11400003**."),
  ("bne to other", "bne now at 0x00400038, other at 0x0040004C → offset **4** → **0x15400004**."),
  ("Jumps", "Targets unchanged → encodings unchanged.")],
 check="The total number of lines is the same, so later addresses don't move.",
 trap="Leaving the old offsets.")

C[("X3", 5)] = w(
 ["Which registers must a procedure leave unchanged for its caller?",
  "$s registers are callee-saved; $t registers are not.",
  "What does saving cost, and how can you avoid it?"],
 [("Rule", "$s0 is callee-saved: a correct procedure restores it."),
  ("Cost", "4 instructions: addi/sw at the start, lw/addi before jr."),
  ("Alternative", "Use a $t register for x and no saving is needed.")],
 check="If you skip saving $s0, a caller that relied on it gets a wrong value.",
 trap="Saving $t registers instead.")
