from h import w, code, table
C = {}
W = {"ca": C}

# ---------------- U1
C[("U1", 0)] = w(
 ["A word is 4 bytes, so a word-aligned address is a multiple of 4.",
  "In hex, a multiple of 4 ends in 0, 4, 8 or C. Why? Its last two bits must be 00.",
  "Look only at the last hex digit of each address."],
 [("Rule", "Word-aligned = multiple of 4 = last two bits 00 = last hex digit 0, 4, 8 or C."),
  ("0x1000", "Ends in 0 → aligned."),
  ("0x1006", "Ends in 6 (binary 0110, last two bits 10) → not aligned."),
  ("0x100C", "Ends in C (1100) → aligned."),
  ("0x1013", "Ends in 3 (0011) → not aligned."),
  ("Answer", "**0x1000 and 0x100C**.")],
 check="0x100C = 4108 = 4 × 1027. ✓",
 trap="Thinking 0x100C is not aligned because C is a letter.")

C[("U1", 1)] = w(
 ["The 7th word has index 6 (counting starts at 0).",
  "Each word is 4 bytes, so element k starts 4k bytes after the base.",
  "Convert the byte offset to hex before adding."],
 [("Index", "7th word → index 6."),
  ("Byte offset", "6 × 4 = 24."),
  ("To hex", "24 = 16 + 8 = 0x18."),
  ("Add", "0x10010000 + 0x18 = **0x10010018**.")],
 check="0x18 is a multiple of 4 (ends in 8), so the result is aligned.",
 trap="Adding 6, 7 or 28 instead of 24.")

C[("U1", 2)] = w(
 ["Every MIPS instruction is 4 bytes long.",
  "After an instruction that is not a branch or jump, the PC moves to the next instruction.",
  "Add 4 in hex."],
 [("Rule", "Not a branch or jump → PC = PC + 4."),
  ("Add in hex", "0x…08 + 4 = 0x…0C (8 + 4 = 12 = C)."),
  ("Answer", "**0x0040000C**.")],
 terms=[("PC (program counter)", "the register holding the address of the next instruction to fetch")],
 check="0x00400008 = …8, then …C, then …10: steps of 4.",
 trap="Writing 0x00400012 (adding 4 as if 08 were decimal and writing 12).")

# ---------------- U2
C[("U2", 0)] = w(
 ["One MIPS instruction does one operation: destination first, then the two sources.",
  "When a C line has two operations, keep the half-result in a $t register.",
  "A constant uses addi; copying a register is adding $zero."],
 [("a = b + c", code("add  $s0, $s1, $s2")),
  ("a = b − c", code("sub  $s0, $s1, $s2")),
  ("a = b + c − d", ["Two operations, so two lines; $t0 holds b + c:", code("add  $t0, $s1, $s2\nsub  $s0, $t0, $s3")]),
  ("f = (g + h) − (i + j)", ["Two half-results, then one subtraction:", code("add  $t0, $s1, $s2\nadd  $t1, $s3, $s4\nsub  $s0, $t0, $t1")]),
  ("a = a + 4", code("addi $s0, $s0, 4")),
  ("f = g", ["Copy by adding zero:", code("add  $s0, $s1, $zero")])],
 terms=[("addi", "add a constant written inside the instruction"), ("$zero", "register 0, which always reads 0")],
 check="In the runner with b = 5, c = 3, d = 1: a = b + c − d gives 7.",
 trap="Writing `sub $s0, $s3, $t0` for b + c − d: the source order is first − second.")

C[("U2", 1)] = w(
 ["Three additions need three add instructions.",
  "Keep a running total in one register.",
  "z is overwritten anyway, so $s4 can be the running total."],
 [("First pair", code("add $s4, $s0, $s1   # z = a + b")),
  ("Add c", code("add $s4, $s4, $s2   # z = z + c")),
  ("Add d", code("add $s4, $s4, $s3   # z = z + d"))],
 check="a = 1, b = 2, c = 3, d = 4: $s4 becomes 3, 6, 10.",
 trap="Trying to add four registers in one instruction: add takes exactly two sources.")

C[("U2", 2)] = w(
 ["Do the bracket first: a − b.",
  "In `sub rd, rs, rt` the result is rs − rt. Which register is subtracted?",
  "Then add c to the result."],
 [("a − b", code("sub $s3, $s0, $s1   # z = a - b")),
  ("+ c", code("add $s3, $s3, $s2   # z = z + c"))],
 check="a = 10, b = 3, c = 2: z = 7, then 9.",
 trap="`sub $s3, $s1, $s0` computes b − a.")

C[("U2", 3)] = w(
 ["Two operations: a subtraction of two registers and an addition of a constant.",
  "Which instruction adds a constant?",
  "Do b − c first, then add 10."],
 [("b − c", code("sub  $s0, $s1, $s2")),
  ("+ 10", code("addi $s0, $s0, 10"))],
 check="b = 20, c = 5: 15, then 25.",
 trap="`add $s0, $s0, 10`: add needs a register, not a number.")

C[("U2", 4)] = w(
 ["addi holds a 16-bit signed constant. What range is that?",
  "Subtracting 1000 is adding −1000.",
  "Compare 70000 with the largest 16-bit signed number."],
 [("Range", "16-bit signed: −32 768 … 32 767."),
  ("x − 1000", ["−1000 fits:", code("addi $t5, $t5, -1000")]),
  ("x + 70000", "70000 > 32 767, so it does not fit in one addi."),
  ("Way out", "Build 70000 in a register with lui (upper half) and ori (lower half), then use add.")],
 check="There is no `subi` in MIPS: subtracting a constant is addi with a negative number.",
 trap="Writing `subi $t5, $t5, 1000`.")

C[("U2", 5)] = w(
 ["In `sub rd, rs, rt`, rd = rs − rt. Read the registers in that order.",
  "Write down $t0 after the first line.",
  "The second line adds $t0 to itself."],
 [("Line 1", "`sub $t0, $s2, $s1` → $t0 = $s2 − $s1 = 3 − 7 = −4."),
  ("Line 2", "`add $s0, $t0, $t0` → −4 + −4 = **−8**.")],
 check="Paste the two lines in the runner with $s1 = 7, $s2 = 3.",
 trap="Computing $s1 − $s2 = 4 and getting 8.")

# ---------------- U3
C[("U3", 0)] = w(
 ["Multiplying by 2ᵏ is a left shift by k; dividing by 2ᵏ is a right shift by k.",
  "Write 16 and 32 as powers of 2.",
  "For the division, think about negative numbers: which right shift keeps the sign?"],
 [("a = a × 16", ["16 = 2⁴:", code("sll $s0, $s0, 4")]),
  ("a = b × 32 − c", ["32 = 2⁵, then subtract c:", code("sll $t0, $s1, 5\nsub $s0, $t0, $s2")]),
  ("a = (b + c) / 16", ["Add, then shift right by 4:", code("add $t0, $s1, $s2\nsra $s0, $t0, 4")]),
  ("srl or sra?", "srl fills with 0s: right only when b + c ≥ 0. sra copies the sign bit, so negatives stay negative. On the exam, state the assumption if you use srl.")],
 terms=[("sll / srl", "shift left / right logical, filling with 0s"), ("sra", "shift right arithmetic, filling with copies of the sign bit")],
 check="b + c = 48: 48 / 16 = 3, and 48 >> 4 = 3. ✓",
 trap="Using srl on a negative value: −30 would become a huge positive number.")

C[("U3", 1)] = w(
 ["AND keeps a bit where the mask has 1 and clears it where the mask has 0.",
  "To keep the last 12 bits, the mask is twelve 1s at the right: each four 1s is one F.",
  "The mask fits in 16 bits, so one andi is enough."],
 [("Mask", "Twelve 1s = FFF → **0x00000FFF**."),
  ("Instruction", code("andi $t0, $t1, 0xFFF")),
  ("$t1 in hex", "0000 1001 1100 0011 0101 1101 1001 1100 = 0x09C35D9C."),
  ("Result", "Keep the last 3 hex digits, clear the rest: **0x00000D9C**.")],
 check="D9C = 1101 1001 1100, the last 12 bits of $t1. ✓",
 trap="Using `addi` instead of `andi`, or 0xFFFF (16 bits).")

C[("U3", 2)] = w(
 ["NOR = NOT(OR). What happens if one input of the OR is 0?",
  "XOR with 1 flips a bit; XOR with 0 leaves it.",
  "xori can only supply 16 bits, so build a 32-bit all-ones mask first."],
 [("NOT from NOR", "x NOR 0 = NOT(x OR 0) = NOT x:"), ("Code", code("nor $t0, $t1, $zero")),
  ("XOR too", "x XOR (all ones) flips every bit = NOT x."),
  ("Build all ones", code("nor $t2, $zero, $zero   # 0xFFFFFFFF\nxor $t0, $t1, $t2"))],
 check="Bit by bit: 1 XOR 1 = 0 and 0 XOR 1 = 1, so every bit flips.",
 trap="`xori $t0, $t1, 0xFFFF`: it only flips the lower 16 bits.")

C[("U3", 3)] = w(
 ["8 is a power of 2: which shift?",
  "10 is not a power of 2, but 10 = 8 + 2.",
  "Make 8a and 2a with two shifts, then add."],
 [("× 8", code("sll $s0, $s0, 3")),
  ("× 10: split", "10a = 8a + 2a."),
  ("Shifts", code("sll $t0, $s0, 3     # 8a\nsll $t1, $s0, 1     # 2a")),
  ("Add", code("add $s0, $t0, $t1"))],
 check="a = 7: 56 + 14 = 70. ✓",
 trap="Shifting $s0 in place for 8a and then using the changed $s0 for 2a.")

C[("U3", 4)] = w(
 ["An instruction only has room for a 16-bit constant, so a 32-bit constant takes two steps.",
  "One instruction loads the upper 16 bits and zeroes the lower ones.",
  "Another fills in the lower 16 bits without disturbing the upper ones."],
 [("Upper half", code("lui $t0, 0x1234      # $t0 = 0x12340000")),
  ("Lower half", code("ori $t0, $t0, 0x5678 # $t0 = 0x12345678"))],
 terms=[("lui", "load upper immediate: put a 16-bit constant in the top half, zeros below"), ("ori", "OR with a 16-bit constant (zero-extended)")],
 check="0x12340000 OR 0x00005678 = 0x12345678. ✓",
 trap="Using addi for the low half when it is 0x8000 or more: sign extension corrupts the upper half.")

C[("U3", 5)] = w(
 ["Setting a bit: OR with a mask that has a 1 at that position.",
  "Clearing a bit: AND with a mask that is 1 everywhere except that position.",
  "andi zero-extends its constant. What would 0xFFFE do to the upper 16 bits?"],
 [("Set bit 0", code("ori $t1, $t1, 1")),
  ("The andi trap", "`andi $t1, $t1, 0xFFFE` uses 0x0000FFFE, which also clears the upper 16 bits."),
  ("Build the right mask", "0xFFFFFFFE is −2 in two's complement:"),
  ("Clear bit 0", code("addi $t2, $zero, -2\nand  $t1, $t1, $t2"))],
 check="$t1 = 0xABCD0001 → after clearing: 0xABCD0000 (upper half kept).",
 trap="Trusting andi with 0xFFFE.")

C[("U3", 6)] = w(
 ["Look at a few multiples of 4 in binary. What do their last two bits have in common?",
  "Keep only the last two bits with a mask.",
  "The mask for two bits is binary 11 = 3."],
 [("Pattern", "Multiples of 4 end in binary 00 (4 = 100, 8 = 1000, 12 = 1100)."),
  ("Keep the last two bits", code("andi $t0, $s0, 3")),
  ("Read the result", "$t0 = 0 exactly when x is divisible by 4.")],
 check="x = 13 (1101): 1101 AND 0011 = 01 → not divisible. x = 12: 00 → divisible.",
 trap="Using `andi $t0, $s0, 4` (that tests bit 2 only).")

# ---------------- U4
C[("U4", 0)] = w(
 ["The index i − j is a variable, so build the address yourself: base + 4·(i − j).",
  "Order: subtract, multiply by 4 with a shift, add the base, load.",
  "B[8] has a constant index, so its offset can go straight into sw."],
 [("i − j", code("sub $t0, $s3, $s4")),
  ("× 4", code("sll $t0, $t0, 2")),
  ("+ base of A", code("add $t0, $s6, $t0      # &A[i-j]")),
  ("Load", code("lw  $t1, 0($t0)")),
  ("Store to B[8]", ["8 × 4 = 32:", code("sw  $t1, 32($s7)")])],
 check="i = 5, j = 2: address = base of A + 12 = A[3]. Store goes to base of B + 32 = B[8]. ✓",
 trap="`lw $t1, $t0($s6)`: a register cannot be the offset.")

C[("U4", 1)] = w(
 ["Two variable indices: build two addresses, load two values.",
  "For each index: shift left by 2, add the base, load with offset 0.",
  "Then add the two values and store to B[8] at offset 32."],
 [("Address of A[i]", code("sll $t0, $s3, 2\nadd $t0, $s6, $t0")),
  ("Load A[i]", code("lw  $t0, 0($t0)")),
  ("Address and load A[j]", code("sll $t1, $s4, 2\nadd $t1, $s6, $t1\nlw  $t1, 0($t1)")),
  ("Add and store", code("add $t2, $t0, $t1\nsw  $t2, 32($s7)"))],
 check="8 instructions. Reusing $t0 for the loaded value is safe because its address is no longer needed.",
 trap="Forgetting the sll, which reads a misaligned address.")

C[("U4", 2)] = w(
 ["Translate each line into a short comment, like \"$t0 = address of A[f]\".",
  "sll by 2 + add a base = the address of an element. addi 4 to an address = the next element.",
  "Watch line 5: it overwrites $s0, which held f."],
 [("Lines 1–2", "$t0 = &A[f]."),
  ("Lines 3–4", "$t1 = &B[g]."),
  ("Line 5", "$s0 = A[f]. Note that f is overwritten."),
  ("Lines 6–7", "$t2 = $t0 + 4 = &A[f + 1]; $t0 = A[f + 1]."),
  ("Lines 8–9", "$t0 = A[f + 1] + A[f]; stored at &B[g]."),
  ("C", "**B[g] = A[f] + A[f + 1];** (and f now holds the old A[f]).")],
 check="f = 2, g = 3, A = [10, 11, 12, 13, …]: B[3] = 12 + 13 = 25.",
 trap="Thinking line 7 uses the new $s0: the address comes from $t0, so it still uses the old f.")

C[("U4", 3)] = w(
 ["Both indices are constants, so both offsets can be written into the instructions.",
  "Offset = index × 4.",
  "Load, compute on registers, store."],
 [("Offsets", "A[10] → 40; A[7] → 28."),
  ("Load", code("lw  $t0, 40($s3)")),
  ("Add h", code("add $t0, $s2, $t0")),
  ("Store", code("sw  $t0, 28($s3)"))],
 check="Runner with A[10] = 5, h = 2: the word at base + 28 becomes 7.",
 trap="Using lw for A[7]: the destination is written with sw.")

C[("U4", 4)] = w(
 ["Constant indices again: offset = index × 4.",
  "Work out the offsets of A[8] and A[12].",
  "Load, add, store."],
 [("Offsets", "A[8] → 32; A[12] → 48."),
  ("Code", code("lw  $t0, 32($s3)\nadd $t0, $s2, $t0\nsw  $t0, 48($s3)"))],
 check="48 − 32 = 16 bytes = 4 words apart: A[12] is 4 elements after A[8]. ✓",
 trap="Offsets 8 and 12.")

C[("U4", 5)] = w(
 ["i is a variable, so build the address of A[i] in a register.",
  "Address = base + i × 4; × 4 is a left shift by 2.",
  "After loading A[i], one add finishes the line."],
 [("4i", code("sll $t1, $s4, 2")),
  ("Address", code("add $t1, $t1, $s3      # &A[i]")),
  ("Load", code("lw  $t0, 0($t1)")),
  ("g = h + A[i]", code("add $s1, $s2, $t0"))],
 check="$s3 = 0x10010000, i = 2 → address 0x10010008 = A[2]. ✓",
 trap="Loading with `lw $t0, $s4($s3)`.")

C[("U4", 6)] = w(
 ["Compute the address of A[i] once.",
  "A[i + 1] is the next word: 4 bytes further, so offset 4 from the same address.",
  "Load both, add, store back to A[i]."],
 [("Address of A[i]", code("sll $t1, $s4, 2\nadd $t1, $t1, $s3")),
  ("Load both", code("lw  $t2, 0($t1)\nlw  $t3, 4($t1)")),
  ("Add and store", code("add $t2, $t2, $t3\nsw  $t2, 0($t1)"))],
 check="A = [1, 2, 3], i = 1: A[1] becomes 2 + 3 = 5.",
 trap="Computing a second address with i + 1 (works, but costs two extra instructions).")

C[("U4", 7)] = w(
 ["Offsets in lw are in bytes, not elements.",
  "What byte offset does A[3] start at?",
  "Is $s3 + 3 a multiple of 4?"],
 [("Correct offset", "3 × 4 = 12."),
  ("What the bug does", "$s3 + 3 is not a multiple of 4."),
  ("Effect", "The lw is misaligned and raises an address error."),
  ("Fix", code("lw $t0, 12($s3)"))],
 check="12 is a multiple of 4, so the fixed load is aligned.",
 trap="Thinking the offset counts elements.")
