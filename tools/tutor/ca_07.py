from h import w, code, table
C = {}
W = {"ca": C}

# ---------------- P1
C[("P1", 0)] = w(
 ["Ask for each instruction: does it touch memory, compute on registers, or change the PC?",
  "Loads and stores move data between memory and registers.",
  "Branches and jumps change which instruction runs next."],
 [("Memory", "lw, sw: move data between memory and registers."),
  ("Calculation", "add, sll: compute on registers (a shift is a calculation)."),
  ("Control flow", "beq, j: change the PC.")],
 check="Six instructions, two in each group.",
 trap="Putting sll under memory.")

C[("P1", 1)] = w(
 ["Trace which values of i are added to res.",
  "The loop stops when i reaches 10, so 10 is not added.",
  "1 + … + n = n(n + 1)/2."],
 [("Values added", "i = 1, 2, …, 9."),
  ("Formula", "9 × 10 / 2."),
  ("Result", "**45**.")],
 check="Pairs: (1 + 9) + (2 + 8) + (3 + 7) + (4 + 6) + 5 = 45.",
 trap="Adding 10 too and getting 55.")

C[("P1", 2)] = w(
 ["Think about what the processor has to do to read and decode each instruction.",
  "If every instruction is the same size and the fields are always in the same place, what gets easier?",
  "There is also a cost: what doesn't fit?"],
 [("Fetch", "Always read exactly 4 bytes: no need to find where an instruction ends."),
  ("Decode", "The opcode and register fields sit in the same bit positions, so decoding is simple and fast."),
  ("Pipelining", "Uniform instructions flow through the stages easily."),
  ("Cost", "Some bits are wasted, and big constants need two instructions (lui + ori).")],
 check="Design principle: simplicity favours regularity.",
 trap="Saying it saves memory (variable-length codes are usually smaller).")

# ---------------- P2
C[("P2", 0)] = w(
 ["Aligned word address = multiple of 4.",
  "For decimal numbers, divide by 4. For hex numbers, look at the last digit.",
  "Hex digits 0, 4, 8 and C are multiples of 4."],
 [("4000", "4000 / 4 = 1000 → aligned."),
  ("4002", "1000.5 → not aligned."),
  ("0x100C", "Last digit C = 12 → aligned."),
  ("0x1006", "Last digit 6 → not aligned.")],
 check="An aligned address ends in binary 00.",
 trap="Treating 0x1006 as decimal 1006.")

C[("P2", 1)] = w(
 ["Offsets are in bytes.",
  "An int is 4 bytes.",
  "Offset = index × 4."],
 [("Size", "One int = 4 bytes."),
  ("Offset", "10 × 4 = **40**."),
  ("Write it", "A[10] is at 40($s3).")],
 check="A[0] at 0, A[1] at 4, … A[10] at 40.",
 trap="Using offset 10.")

C[("P2", 2)] = w(
 ["How often do programs use the number 0?",
  "Think of copying a register, clearing one, or comparing with 0.",
  "Each of these would otherwise need its own instruction."],
 [("Common case", "0 is used constantly."),
  ("Copy", "move $s0, $s1 is really add $s0, $s1, $zero."),
  ("Clear", "add $s0, $zero, $zero."),
  ("Small constant", "addi $s0, $zero, 5."),
  ("Compare with 0", "beq $s0, $zero, L."),
  ("Payoff", "No separate move, clear or load-constant instructions: the instruction set stays small.")],
 check="Design principle: make the common case fast.",
 trap="Saying $zero can be written to (writes are ignored).")

# ---------------- P3
C[("P3", 0)] = w(
 ["add takes two sources, so three additions need three instructions.",
  "Keep a running total in a $t register.",
  "Put the last addition straight into z."],
 [("a + b", code("add $t0, $s0, $s1")),
  ("+ c", code("add $t0, $t0, $s2")),
  ("+ d into z", code("add $s4, $t0, $s3"))],
 check="1, 2, 3, 4 → 3, 6, 10.",
 trap="Trying `add $s4, $s0, $s1, $s2`.")

C[("P3", 1)] = w(
 ["Bracket first: a − b into a temporary.",
  "sub rd, rs, rt computes rs − rt.",
  "Then add c into z."],
 [("a − b", code("sub $t0, $s0, $s1")),
  ("+ c", code("add $s3, $t0, $s2"))],
 check="a = 9, b = 4, c = 1 → 5 → 6.",
 trap="sub $t0, $s1, $s0 (b − a).")

C[("P3", 2)] = w(
 ["AND keeps bits where the mask has 1s.",
  "Twelve 1s at the right: each four 1s is one F.",
  "Write $t1 in hex and keep the last three digits."],
 [("Mask", "**0x00000FFF**."),
  ("Instruction", code("andi $t0, $t1, 0xFFF")),
  ("$t1 in hex", "0x09C35D9C."),
  ("Result", "**0x00000D9C**.")],
 check="D9C = 1101 1001 1100: the last 12 bits of $t1. ✓",
 trap="A mask of 0xFFFF keeps 16 bits.")

C[("P3", 3)] = w(
 ["MIPS has no NOT instruction.",
  "NOR = NOT(OR). What is x OR 0?",
  "Use $zero as the second input."],
 [("Identity", "x OR 0 = x."),
  ("So", "x NOR 0 = NOT x."),
  ("Instruction", code("nor $t0, $t1, $zero"))],
 check="$t1 = 0x0000FFFF → $t0 = 0xFFFF0000.",
 trap="Using xori with 0xFFFF (only flips 16 bits).")

# ---------------- P4
C[("P4", 0)] = w(
 ["Both indices are constants: offset = index × 4.",
  "Load A[1], add h on registers, store to A[3].",
  "Loads read memory; stores write it."],
 [("Offsets", "A[1] → 4; A[3] → 12."),
  ("Code", code("lw  $t0, 4($s3)\nadd $t0, $s2, $t0\nsw  $t0, 12($s3)"))],
 check="A[1] = 10, h = 5 → A[3] = 15.",
 trap="Offsets 1 and 3.")

C[("P4", 1)] = w(
 ["$4 holds v (the base), $5 holds k.",
  "The first two lines build an address. Which one?",
  "The loads read two neighbouring words; the stores put them back crossed over."],
 [("sll $2, $5, 2", "$2 = k × 4, the byte offset."),
  ("add $2, $4, $2", "$2 = v + 4k = address of v[k]."),
  ("lw $15, 0($2)", "$15 = v[k]."),
  ("lw $16, 4($2)", "$16 = v[k + 1]."),
  ("sw $16, 0($2)", "v[k] = old v[k + 1]."),
  ("sw $15, 4($2)", "v[k + 1] = old v[k]: swapped.")],
 check="Both old values are in registers before either store, so nothing is lost.",
 trap="Thinking the first store destroys v[k] before it is saved.")

C[("P4", 2)] = w(
 ["i is a variable: build the address base + 4i in a register.",
  "× 4 is sll by 2.",
  "Load straight into g's register."],
 [("4i", code("sll $t1, $s4, 2")),
  ("Address", code("add $t1, $s3, $t1")),
  ("Load", code("lw  $s1, 0($t1)"))],
 check="i = 2, base 0x10010000 → reads 0x10010008.",
 trap="lw $s1, $s4($s3).")

# ---------------- P5
C[("P5", 0)] = w(
 ["\"If i == j, jump over the next line.\"",
  "When does the add run?",
  "Write that as a C condition."],
 [("Line 1", "beq: if i == j, skip to Exit."),
  ("Line 2", "f = 0 runs only when the branch is not taken: i != j."),
  ("C", "**if (i != j) f = 0;**")],
 check="The branch condition is always the opposite of the C condition.",
 trap="if (i == j) f = 0.")

C[("P5", 1)] = w(
 ["A while loop: test at the top, leave when the condition is false.",
  "The condition is j == k, so leave when j != k.",
  "Body, then jump back to the test."],
 [("Test", code("Loop: bne  $s4, $s5, Exit")),
  ("Body", code("      addi $s3, $s3, 1")),
  ("Back", code("      j    Loop\nExit:"))],
 check="j ≠ k at the start: one bne and you are out.",
 trap="beq $s4, $s5, Exit (leaves when they are equal).")

C[("P5", 2)] = w(
 ["Shape: init; Loop: exit test; body; update; jump back.",
  "i < 10 becomes false when i == 10, so beq to Exit needs 10 in a register.",
  "Use addi with $zero to load the constants."],
 [("Init", code("      addi $s0, $zero, 0     # i = 0\n      addi $t0, $zero, 10    # limit")),
  ("Exit test", code("Loop: beq  $s0, $t0, Exit")),
  ("Body and update", code("      addi $s2, $s2, 5\n      addi $s0, $s0, 1")),
  ("Back", code("      j    Loop\nExit:"))],
 check="a grows by 5 ten times: + 50.",
 trap="beq $s0, 10, Exit (beq needs two registers).")

C[("P5", 3)] = w(
 ["Trace $t1 and $t2 through the setup.",
  "Run the body once and evaluate the beq.",
  "beq jumps back only if $t1 == 0."],
 [("Setup", "$t1 = 10 → 20; $t2 = 10."),
  ("Body", "$t2 = 20, $t1 = 19."),
  ("beq", "19 == 0? No → falls through, ends."),
  ("Answers", "**6** instructions; **$t2 = 20**.")],
 check="3 setup + 3 body = 6.",
 trap="Reading beq as \"loop until $t1 is zero\".")

C[("P5", 4)] = w(
 ["Trace: $t0, $t1, $t2 after the setup.",
  "bne loops back while $t0 ≠ $t2. How many iterations?",
  "Cycles: setup instructions × 1 + per iteration (1 + 1 + 4)."],
 [("Setup", "$t0 = 0, $t1 = 0, $t2 = 4."),
  ("Iterations", "$t0 = 0, 1, 2, 3 → 4 iterations."),
  ("Count", "3 + 4 × 3 = **15**."),
  ("$t1", "0 + 0 + 1 + 2 + 3 = **6**."),
  ("Cycles", "3 + 4 × 6 = 27 → CPI = 27 / 15 = **1.8**.")],
 check="Each iteration: add (1) + addi (1) + bne (4) = 6 cycles.",
 trap="Averaging the CPIs of the instruction types without weighting by count.")

# ---------------- P6
C[("P6", 0)] = w(
 ["R-format: op | rs | rt | rd | shamt | funct.",
  "In add rd, rs, rt the destination comes first in assembly but third in the encoding.",
  "add: op 0, funct 32."],
 [("Fields", "0 | 7 | 5 | 10 | 0 | 32."),
  ("Binary", "000000 00111 00101 01010 00000 100000."),
  ("Hex", "**0x00E55020**.")],
 check="Last two hex digits 20 = funct 32. ✓",
 trap="Putting 10 in the rs field.")

C[("P6", 1)] = w(
 ["I-format: op | rs | rt | imm.",
  "lw: rs is the base, rt the destination; op 35.",
  "Then regroup the bits by 4."],
 [("Fields", "35 | 8 | 9 | 12."),
  ("Binary", "100011 01000 01001 0000000000001100."),
  ("Hex", "**0x8D09000C**.")],
 check="The last hex digit C = 12, the offset. ✓",
 trap="Swapping rs and rt.")

C[("P6", 2)] = w(
 ["Shifts are R-format with rs = 0.",
  "Source in rt, destination in rd, amount in shamt; sll has funct 0.",
  "Write the bits, regroup by 4."],
 [("Fields", "0 | 0 | 9 | 8 | 4 | 0."),
  ("Binary", "000000 00000 01001 01000 00100 000000."),
  ("Hex", "**0x00094100**.")],
 check="shamt 4 appears as …00100 000000 → hex digits …100. ✓",
 trap="Putting the source register in rs.")

C[("P6", 3)] = w(
 ["How many bits does the immediate of addi have?",
  "It is a signed (two's-complement) number.",
  "n-bit two's complement: −2ⁿ⁻¹ … 2ⁿ⁻¹ − 1."],
 [("Size", "16 bits, sign-extended."),
  ("Range", "−2¹⁵ … 2¹⁵ − 1 = **−32 768 … 32 767**."),
  ("Bigger constants", "Build them with lui + ori.")],
 check="0x7FFF = 32 767 and 0x8000 = −32 768.",
 trap="Giving 0 … 65 535 (that is unsigned).")

# ---------------- P7
C[("P7", 0)] = w(
 ["imm = (target − (PC + 4)) / 4.",
  "PC is the address of the branch itself.",
  "Write the answer in 16-bit two's complement."],
 [("PC + 4", "12 + 4 = 16."),
  ("Offset", "(0 − 16) / 4 = **−4**."),
  ("Binary", "1111 1111 1111 1100.")],
 check="16 + (−4) × 4 = 0. ✓",
 trap="Using 12 instead of 16.")

C[("P7", 1)] = w(
 ["Instruction addresses always end in binary 00.",
  "So j stores the address divided by 4 in 26 bits.",
  "The CPU puts back the top 4 bits of PC and the two 0s."],
 [("Divide", "8 / 4 = **2**."),
  ("Field", "00000000000000000000000010 (26 bits)."),
  ("Rebuild", "{PC[31..28] = 0000, 2, 00} = 8. ✓")],
 check="j's own address (20) plays no role: j is absolute.",
 trap="Storing 20 − 8.")

C[("P7", 2)] = w(
 ["32-bit constant → two instructions: one for the upper half, one for the lower half.",
  "lui loads the upper 16 bits and zeroes the lower ones.",
  "For the lower half, the low half 0xABCD has its top bit set. Which instruction does not sign-extend?"],
 [("Upper", code("lui $t0, 0x1234         # 0x12340000")),
  ("Lower", code("ori $t0, $t0, 0xABCD    # 0x1234ABCD")),
  ("Why ori", "ori zero-extends 0xABCD. addi would sign-extend it to 0xFFFFABCD and corrupt the upper half.")],
 check="0x12340000 OR 0x0000ABCD = 0x1234ABCD. ✓",
 trap="Using addi for the low half.")

C[("P7", 3)] = w(
 ["A branch reaches about ±32 K instructions; j reaches much further.",
  "Invert the condition so a short branch hops over a j.",
  "Equal → j runs; different → skip it."],
 [("Invert", "beq → bne."),
  ("Code", code("      bne $s0, $s1, Next\n      j   L1\nNext:")),
  ("Check", "Equal: bne falls through to j L1. Different: bne skips the jump.")],
 check="Same behaviour as the original beq, any distance.",
 trap="beq $s0, $s1, Next / j L1, which jumps when they differ.")
