from h import w, code, table
C = {}
W = {"ca": C}

# ---------------- U5
C[("U5", 0)] = w(
 ["Read the first line in words: \"if i equals j, jump to Exit\".",
  "When does the middle line run: when the branch is taken or when it is not?",
  "Write the C condition for \"the branch is not taken\"."],
 [("Line 1", "`beq $s1, $s2, Exit`: if i == j, skip to Exit."),
  ("Line 2", "`add $s0, $zero, $zero`: f = 0. It only runs when the branch was **not** taken, i.e. i != j."),
  ("C", "**if (i != j) f = 0;**")],
 check="Compilers branch around the body on the opposite condition, which is why beq (==) means if (!=).",
 trap="Translating it as if (i == j) f = 0.")

C[("U5", 1)] = w(
 ["Pattern: if (cond) body → branch on the **opposite** of cond to Exit, then the body, then the Exit label.",
  "The condition is i != j. Its opposite is i == j.",
  "Which instruction branches when two registers are equal?"],
 [("Opposite condition", "i != j → skip the body when i == j."),
  ("Branch", code("      beq $s3, $s4, Exit")),
  ("Body", code("      sub $s0, $s1, $s2")),
  ("Label", code("Exit:"))],
 check="i = j: beq jumps, f unchanged. i ≠ j: f = g − h. ✓",
 trap="Using bne, which would run the body only when i == j.")

C[("U5", 2)] = w(
 ["MIPS has no \"branch if less than\": first make a 0/1 flag with slt.",
  "slt $t0, a, b gives 1 when a < b. Branch to Else when the flag is 0.",
  "After the then-part, jump over the else-part."],
 [("Flag", code("      slt  $t0, $s0, $s1      # 1 if a < b")),
  ("Go to Else when false", code("      beq  $t0, $zero, Else")),
  ("Then-part", code("      addi $s2, $zero, 1")),
  ("Skip the else", code("      j    Exit")),
  ("Else and exit", code("Else: addi $s2, $zero, 2\nExit:"))],
 terms=[("slt (set on less than)", "rd = 1 if rs < rt (signed), else 0")],
 check="a = 1, b = 5 → c = 1; a = 5, b = 1 → c = 2.",
 trap="Leaving out `j Exit`: then c always ends up 2.")

C[("U5", 3)] = w(
 ["A branch whose condition is always true acts like an unconditional jump.",
  "When is \"register == register\" always true?",
  "Compare it with itself."],
 [("Idea", "j always jumps; beq jumps when two registers are equal."),
  ("Always equal", "Any register equals itself."),
  ("Answer", "`beq $zero, $zero, L1` (or `beq $s0, $s0, L1`)."),
  ("Difference", "beq stores a 16-bit relative offset; j stores a 26-bit absolute target, so j reaches much further.")],
 check="The condition 0 == 0 is true every time.",
 trap="Answering bne, which would never jump.")

C[("U5", 4)] = w(
 ["blt is a pseudo-instruction: the hardware has no such instruction.",
  "Make a flag with slt, then branch on the flag.",
  "The flag is 1 when the first is smaller; branch when the flag is not 0."],
 [("Flag", code("slt $t0, $s1, $s2     # 1 if $s1 < $s2")),
  ("Branch", code("bne $t0, $zero, L")),
  ("Note", "The assembler uses $at (register 1) instead of $t0, so it never overwrites your registers.")],
 terms=[("pseudo-instruction", "an instruction the assembler accepts and expands into real ones")],
 check="$s1 = 2, $s2 = 5 → flag 1 → jumps. ✓",
 trap="Branching with beq $t0, $zero (that is blt's opposite, bge).")

# ---------------- U6
C[("U6", 0)] = w(
 ["Build it in two layers: the outer i-loop and, inside it, the j-loop. Each loop: init, test (slt + beq), body, increment, jump back.",
  "D[4*j] has index 4j, and each element is 4 bytes. What is the byte offset?",
  "For the count, count per outer iteration and per inner iteration separately, then add the setup and the final exit test."],
 [("Outer loop frame", code("        add  $t0, $zero, $zero      # i = 0\nLoopI:  slt  $t2, $t0, $s0          # i < a ?\n        beq  $t2, $zero, EndI")),
  ("Inner loop frame", code("        add  $t1, $zero, $zero      # j = 0\nLoopJ:  slt  $t3, $t1, $s1          # j < b ?\n        beq  $t3, $zero, EndJ")),
  ("Body", ["Index 4j × 4 bytes = 16j → shift by 4:", code("        add  $t3, $t0, $t1          # i + j\n        sll  $t4, $t1, 4            # 16j\n        add  $t4, $s2, $t4\n        sw   $t3, 0($t4)")]),
  ("Close the loops", code("        addi $t1, $t1, 1\n        j    LoopJ\nEndJ:   addi $t0, $t0, 1\n        j    LoopI\nEndI:")),
  ("Count per inner iteration", "test 2 + body 4 + increment 1 + jump 1 = 8."),
  ("Count per outer iteration", "test 2 + j = 0 1 + inner exit test 2 + increment 1 + jump 1 = 7, plus 8b for the inner loop."),
  ("Total", "1 (i = 0) + a(7 + 8b) + 2 (final outer test) = **3 + a(7 + 8b)**. For a = 10, b = 1: 153.")],
 check="Run it in the simulator with a = 10, b = 1: 153 instructions.",
 trap="`sll $t4, $t1, 2`, which writes D[j] instead of D[4j].")

C[("U6", 1)] = w(
 ["The sheet gives no length: state an assumption, e.g. n in $s1, result in $v0.",
  "Loop over i: load A[i], compare it with the number.",
  "slt already gives 1 or 0, so you can add it to the count without a branch."],
 [("Setup", code("        add  $v0, $zero, $zero      # count = 0\n        add  $t0, $zero, $zero      # i = 0")),
  ("Loop test", code("Loop:   slt  $t1, $t0, $s1\n        beq  $t1, $zero, Done")),
  ("Load A[i]", code("        sll  $t2, $t0, 2\n        add  $t2, $s6, $t2\n        lw   $t3, 0($t2)")),
  ("Count without branching", code("        slt  $t4, $t3, $s0          # 1 if A[i] < number\n        add  $v0, $v0, $t4")),
  ("Next", code("        addi $t0, $t0, 1\n        j    Loop\nDone:"))],
 check="A = [3, 9, −2, 5, 4, 7], number 5 → 3 (3, −2, 4).",
 trap="Not writing down the length assumption, which the sheet leaves open.")

C[("U6", 2)] = w(
 ["A string is bytes ending with a 0 byte. Copy one byte at a time.",
  "A char is 1 byte, so the address of y[i] is y + i (no × 4). Use lbu and sb.",
  "Store the byte first, then test it for 0, so the terminator is copied too. $s0 must be saved and restored."],
 [("Save $s0", code("strcpy: addi $sp, $sp, -4\n        sw   $s0, 0($sp)\n        add  $s0, $zero, $zero  # i = 0")),
  ("Read y[i]", code("L1:     add  $t1, $s0, $a1\n        lbu  $t2, 0($t1)")),
  ("Write x[i]", code("        add  $t3, $s0, $a0\n        sb   $t2, 0($t3)")),
  ("Stop after the 0", code("        beq  $t2, $zero, L2\n        addi $s0, $s0, 1\n        j    L1")),
  ("Restore and return", code("L2:     lw   $s0, 0($sp)\n        addi $sp, $sp, 4\n        jr   $ra"))],
 terms=[("lbu / sb", "load a byte (zero-extended) / store a byte"), ("null terminator", "the 0 byte that marks the end of a C string")],
 check="Copying \"VGU!\" stores V, G, U, !, then 0, and $s0 is restored to its old value.",
 trap="Using lw/sw and i × 4: characters are bytes.")

C[("U6", 3)] = w(
 ["Trace the values: what are $t1 and $t2 after the first three lines?",
  "Run the loop body once and look at the branch condition.",
  "beq jumps back only if $t1 equals zero."],
 [("Setup", "$t1 = 10, then 10 + 10 = 20; $t2 = 10."),
  ("Body once", "$t2 = 20, $t1 = 19."),
  ("Branch", "beq 19 == 0? No → fall through, the program ends."),
  ("(i)", "3 + 3 = **6** instructions."),
  ("(ii)", "$t2 = **20**.")],
 check="Count each executed line: 3 setup lines + 3 loop lines.",
 trap="Reading beq as \"loop until zero\" and running the loop 20 times.")

C[("U6", 4)] = w(
 ["Trace the registers until bne stops looping.",
  "Count executed instructions: setup + iterations × body length.",
  "Average CPI = total cycles ÷ total instructions."],
 [("Iterations", "$t0 goes 0, 1, 2, 3; bne exits when $t0 reaches 4: 4 iterations."),
  ("(i) Count", "3 setup + 4 × 3 = **15**."),
  ("(ii) $t1", "0 + 0 + 1 + 2 + 3 = **6**."),
  ("(iii) Cycles", "11 add/addi × 1 + 4 bne × 4 = 27 cycles."),
  ("CPI", "27 / 15 = **1.8**.")],
 terms=[("CPI", "cycles per instruction: average clock cycles each instruction takes")],
 check="11 + 4 = 15 instructions, matching (i).",
 trap="Using the simple average (1 + 4)/2 = 2.5 instead of weighting by count.")

C[("U6", 5)] = w(
 ["Write the loop: setup, a test at the top, the body, increment, jump back.",
  "Count the instructions inside one iteration.",
  "Don't forget the last test, the one that exits."],
 [("Code", code("      addi $s0, $zero, 0     # i = 0\n      addi $t0, $zero, 10    # limit\nLoop: beq  $s0, $t0, Exit\n      addi $s2, $s2, 5\n      addi $s0, $s0, 1\n      j    Loop\nExit:")),
  ("Setup", "2 instructions."),
  ("Per iteration", "beq, addi, addi, j = 4; 10 iterations = 40."),
  ("Final test", "1 more beq that exits."),
  ("Total", "2 + 40 + 1 = **43**.")],
 check="Run it in the stepper and read the executed count.",
 trap="Forgetting the final beq and answering 42.")

C[("U6", 6)] = w(
 ["The loop continues while j == k. Branch out when they differ.",
  "Body: i = i + 1, then jump back to the test.",
  "If j ≠ k at the start, which instructions run?"],
 [("Code", code("Loop: bne  $s3, $s4, Exit\n      addi $s1, $s1, 1\n      j    Loop\nExit:")),
  ("j ≠ k from the start", "The first bne branches out immediately: **1** instruction.")],
 check="j == k forever would loop forever; that is the C program's behaviour too.",
 trap="Testing with beq and then needing an extra jump.")

C[("U6", 7)] = w(
 ["Use the base register itself as a pointer and add 4 each time.",
  "Compute the end address once: base + 4n.",
  "Loop while the pointer is not at the end."],
 [("sum = 0", code("      add  $v0, $zero, $zero")),
  ("End address", code("      sll  $t1, $a1, 2\n      add  $t1, $t1, $a0       # &A[n]")),
  ("Loop", code("loop: beq  $a0, $t1, done\n      lw   $t0, 0($a0)\n      add  $v0, $v0, $t0\n      addi $a0, $a0, 4\n      j    loop\ndone:"))],
 terms=[("pointer", "a register holding an address, moved along the array")],
 check="$a1 = 3, memory 4, 5, 6 → $v0 = 15.",
 trap="Stopping at &A[n − 1], which skips the last element.")

# ---------------- U7
C[("U7", 0)] = w(
 ["Look up the opcode: 0x23 = 35. Which instruction is that, and which format?",
  "In lw rt, imm(rs), rs is the base and rt is the destination.",
  "Write the fields in binary (6 | 5 | 5 | 16), then regroup into 4-bit hex digits."],
 [("Opcode", "0x23 = 35 = **lw**, I-type."),
  ("Registers", "rs = 1 = $at (base), rt = 2 = $v0 (destination)."),
  ("Assembly", "**lw $v0, 4($at)**."),
  ("Binary", "100011 | 00001 | 00010 | 0000000000000100."),
  ("Hex", "1000 1100 0010 0010 0000 0000 0000 0100 = **0x8C220004**.")],
 check="The top hex digit 8 comes from 1000: the first 4 bits of op 100011.",
 trap="Swapping rs and rt in the assembly.")

C[("U7", 1)] = w(
 ["Read the same 32 bits four ways.",
  "Unsigned: plain value. Two's complement: top bit 1 → subtract 2³². Sign-magnitude: top bit = sign, the rest = size.",
  "As an instruction: split 6 | 5 | 5 | 16 and look up the opcode."],
 [("(b) Unsigned", "0x8FEFC000 = **2 414 854 144**."),
  ("(a) Two's complement", "2 414 854 144 − 4 294 967 296 = **−1 880 113 152**."),
  ("(c) Sign-magnitude", "Sign 1, size 0x0FEFC000 = 267 370 496 → **−267 370 496**."),
  ("(d) Split", "100011 | 11111 | 01111 | 1100000000000000."),
  ("Decode", "op 35 = lw, rs 31 = $ra, rt 15 = $t7, imm 0xC000 = −16 384 (sign-extended) → **lw $t7, −16384($ra)**.")],
 check="2³² = 4 294 967 296, and unsigned − 2³² must be negative. ✓",
 trap="Reading the immediate 0xC000 as +49 152.")

C[("U7", 2)] = w(
 ["R-format fields: op | rs | rt | rd | shamt | funct (6, 5, 5, 5, 5, 6 bits).",
  "In add rd, rs, rt the destination is written first but stored third.",
  "add has op 0 and funct 32."],
 [("Fields", "op 0, rs 7, rt 5, rd 10, shamt 0, funct 32."),
  ("Binary", "000000 00111 00101 01010 00000 100000."),
  ("Regroup by 4", "0000 0000 1110 0101 0101 0000 0010 0000."),
  ("Hex", "**0x00E55020**.")],
 check="The last two hex digits 20 = funct 32. ✓",
 trap="Putting rd (10) in the rs field.")

C[("U7", 3)] = w(
 ["I-format: op | rs | rt | imm (6, 5, 5, 16).",
  "For lw, rs is the base register and rt the destination.",
  "lw has op 35."],
 [("Fields", "op 35, rs 8, rt 9, imm 12."),
  ("Binary", "100011 01000 01001 0000000000001100."),
  ("Hex", "1000 1101 0000 1001 0000 0000 0000 1100 = **0x8D09000C**.")],
 check="The last hex digit C = 12, the offset. ✓",
 trap="Swapping 8 and 9.")

C[("U7", 4)] = w(
 ["Look up the register numbers: $t0 = 8, $s3 = 19, $s0 = 16.",
  "sub: op 0, funct 34. Order rs, rt, rd.",
  "Write 32 bits, regroup into hex."],
 [("Fields", "op 0, rs 8 ($t0), rt 19 ($s3), rd 16 ($s0), shamt 0, funct 34."),
  ("Binary", "000000 01000 10011 10000 00000 100010."),
  ("Hex", "0000 0001 0001 0011 1000 0000 0010 0010 = **0x01138022**.")],
 check="funct 34 = 0x22: the last two hex digits. ✓",
 trap="Using $s0 = 8 (that is $t0).")

C[("U7", 5)] = w(
 ["Shifts are R-format with rs unused.",
  "The source goes in rt, the amount in shamt; srl has funct 2.",
  "$s0 = 16, $t2 = 10."],
 [("Fields", "op 0, rs 0, rt 16 ($s0), rd 10 ($t2), shamt 4, funct 2."),
  ("Binary", "000000 00000 10000 01010 00100 000010."),
  ("Hex", "**0x00105102**.")],
 check="shamt 4 sits in bits 10–6: …01010 00100 000010 → hex …5102. ✓",
 trap="Putting the source in rs.")

C[("U7", 6)] = w(
 ["Both are I-format: op | rs | rt | imm.",
  "sw: op 43, rs = base, rt = the register being stored. andi: op 12, rs = source, rt = destination.",
  "Register numbers: $t0 = 8, $t1 = 9, $s3 = 19."],
 [("sw fields", "43 | 19 | 8 | 28."),
  ("sw hex", "101011 10011 01000 0000000000011100 = **0xAE68001C**."),
  ("andi fields", "12 | 9 | 8 | 0x0FFF."),
  ("andi hex", "001100 01001 01000 0000111111111111 = **0x31280FFF**.")],
 check="The immediates are the last four hex digits: 001C = 28 and 0FFF. ✓",
 trap="Putting the stored register $t0 in rs for sw.")

C[("U7", 7)] = w(
 ["Hex → binary → split 6 | 5 | 5 | 16.",
  "op 35 is lw.",
  "lw rt, imm(rs)."],
 [("Binary", "0x8D2B0000 = 100011 01001 01011 0000000000000000."),
  ("Fields", "op 35 (lw), rs 9 ($t1), rt 11 ($t3), imm 0."),
  ("Assembly", "**lw $t3, 0($t1)**.")],
 check="Re-encode lw $t3, 0($t1): you get 0x8D2B0000 again.",
 trap="Writing lw $t1, 0($t3).")

C[("U7", 8)] = w(
 ["op 0 means R-format: look at funct.",
  "Split 6 | 5 | 5 | 5 | 5 | 6.",
  "funct 42 = 0x2A is slt."],
 [("Binary", "0x0232402A = 000000 10001 10010 01000 00000 101010."),
  ("Fields", "rs 17 ($s1), rt 18 ($s2), rd 8 ($t0), funct 42 = slt."),
  ("Assembly", "**slt $t0, $s1, $s2**.")],
 check="slt rd, rs, rt: destination first in assembly, third in the encoding.",
 trap="Writing slt $s1, $s2, $t0.")

# ---------------- U8
C[("U8", 0)] = w(
 ["Decode each word: hex → binary, look at the op first (9 addiu, 4 beq, 2 j, 0 → funct).",
  "Branch target = (PC + 4) + imm × 4. Jump target = top 4 bits of PC + 4, then the 26-bit field × 4.",
  "Trace the loop a few times by hand before deciding what $v0 is."],
 [("Decode", table(["Address", "Instruction"], [["0x00400000", "addiu $t0, $zero, 5"], ["0x00400004", "addiu $t1, $zero, 0"], ["0x00400008", "beq $t1, $t0, +3 → 0x00400018"], ["0x0040000C", "addu $t1, $t1, $t0"], ["0x00400010", "addiu $t0, $t0, −1"], ["0x00400014", "j 0x00400008"], ["0x00400018", "addu $v0, $t1, $zero"]])),
  ("Branch target", "PC + 4 = 0x0040000C; + 3 × 4 = 0x00400018."),
  ("Jump target", "Field 0x100002 × 4 = 0x400008, with the top bits 0x0 → 0x00400008."),
  ("Pseudocode", "t0 = 5; t1 = 0; while (t1 != t0) { t1 += t0; t0--; } v0 = t1;"),
  ("Trace", "(t1, t0): (0, 5) → (5, 4) → (9, 3) → (12, 2) → (14, 1) → (15, 0) → (15, −1) → … t1 never equals t0."),
  ("What to write", "The loop as given does not end sensibly (about 1.68 billion iterations before wrap-around). The intended version is almost surely beq $t0, $zero, which gives **$v0 = 15** (1 + 2 + 3 + 4 + 5).")],
 check="With beq $t0, $zero: t0 = 5, 4, 3, 2, 1 are added → 15.",
 trap="Assuming the answer is 15 without tracing the program that is actually written.")

C[("U8", 1)] = w(
 ["Branch offset = (target − (PC + 4)) / 4.",
  "PC is the branch's own address.",
  "Encode the negative offset in 16-bit two's complement."],
 [("PC + 4", "Branch at 12 → 16."),
  ("Offset", "(0 − 16) / 4 = **−4**."),
  ("16-bit", "−4 = 0xFFFC."),
  ("Encode", "op 4 (beq), rs 0, rt 0, imm 0xFFFC → **0x1000FFFC**.")],
 check="16 + (−4) × 4 = 0, the label's address. ✓",
 trap="Using the branch's address 12 instead of PC + 4.")

C[("U8", 2)] = w(
 ["Same formula: (target − (PC + 4)) / 4.",
  "Work in hex, then convert the difference to decimal.",
  "beq is op 4; rs = 9, rt = 10."],
 [("PC + 4", "0x0040000C + 4 = 0x00400010."),
  ("Difference", "0x24 − 0x10 = 0x14 = 20 bytes."),
  ("Offset", "20 / 4 = **5**."),
  ("Encode", "4 | 9 | 10 | 5 → 0x112A0005 ✓.")],
 check="0x10 + 5 × 4 = 0x24. ✓",
 trap="Dividing 0x14 by 4 as if it were 14 decimal.")

C[("U8", 3)] = w(
 ["PC + 4 first, then the distance to skip.",
  "bne is op 5; $t3 = 11.",
  "A distance of 4 bytes is one instruction."],
 [("PC + 4", "0x14 + 4 = 0x18."),
  ("Offset", "(0x1C − 0x18) / 4 = **1**."),
  ("Encode", "op 5, rs 11, rt 0, imm 1 → 0001 0101 0110 0000 0000 0000 0000 0001 = **0x15600001**.")],
 check="0x18 + 1 × 4 = 0x1C. ✓",
 trap="Answering 2 by counting from the branch itself.")

C[("U8", 4)] = w(
 ["The j field stores the target address divided by 4.",
  "j is absolute: the jump's own address does not matter.",
  "op 2 = 000010, followed by 26 bits."],
 [("Field", "8 / 4 = **2**."),
  ("Binary", "000010 followed by 26 bits of value 2."),
  ("Hex", "**0x08000002**.")],
 check="2 × 4 = 8, the label's address. ✓",
 trap="Using the distance 20 − 8 (that is how branches work, not jumps).")

C[("U8", 5)] = w(
 ["(target − (PC + 4)) / 4, and expect a negative number because it jumps back.",
  "PC + 4 = 0x104.",
  "Turn the negative offset into 16-bit hex: invert and add 1."],
 [("PC + 4", "0x00400100 + 4 = 0x00400104."),
  ("Difference", "0xE8 − 0x104 = −0x1C = −28 bytes."),
  ("Offset", "−28 / 4 = **−7**."),
  ("16-bit", "7 = 0x0007 → invert 0xFFF8 → +1 → **0xFFF9**.")],
 check="0x104 + (−7 × 4) = 0x104 − 0x1C = 0xE8. ✓",
 trap="Forgetting the sign and writing 7.")

C[("U8", 6)] = w(
 ["A branch reaches only ±32 K instructions; a jump reaches much further.",
  "Flip the condition so the branch hops over a jump.",
  "If they are equal, the jump must run; if not, skip it."],
 [("Flip", "beq becomes bne."),
  ("Code", code("      bne $s0, $s1, Skip\n      j   L1\nSkip:")),
  ("Why it works", "Equal: bne does not branch, so j L1 runs. Different: bne skips the jump.")],
 check="Both paths behave exactly like the original beq.",
 trap="Keeping beq and putting the j after it.")

C[("U8", 7)] = w(
 ["What does a branch store: the target's address, or a distance?",
  "Which lines change that distance?",
  "What does a jump store?"],
 [("Branches are relative", "They store the distance from PC + 4 to the target."),
  ("Line before the loop", "Branch and target both move by 4: the distance is unchanged."),
  ("Line inside the loop", "It sits between branch and target: the distance changes."),
  ("Jumps are absolute", "They store the target address, so any move of the target changes them.")],
 check="Insert a line above the loop: the branch's encoded offset stays the same.",
 trap="Thinking every branch offset must be recomputed after any insertion.")

# ---------------- U9
C[("U9", 0)] = w(
 ["You need two things that change each iteration: i (for the value) and the address (for the element).",
  "Keep i in $t0 and move $a0 itself by 4 each time.",
  "Body: load, add i, store back, then increment both."],
 [("i = 0", code("      add  $t0, $zero, $zero")),
  ("Test", code("loop: slt  $t2, $t0, $a1\n      beq  $t2, $zero, done")),
  ("Body", code("      lw   $s0, 0($a0)\n      add  $t3, $s0, $t0\n      sw   $t3, 0($a0)")),
  ("Advance", code("      addi $t0, $t0, 1\n      addi $a0, $a0, 4\n      j    loop\ndone:"))],
 check="A = [1, 1, 1] → [1, 2, 3].",
 trap="Adding 1 to $a0 instead of 4.")

C[("U9", 1)] = w(
 ["Two separate tests, each skipping to \"next\" when it fails.",
  "Positive: 0 < x, using slt with $zero first. Even: the last bit is 0, using andi with 1.",
  "Halving a positive number is a right shift by 1."],
 [("Positive test", code("slt  $t2, $zero, $s0\nbeq  $t2, $zero, next")),
  ("Even test", code("andi $t2, $s0, 1\nbne  $t2, $zero, next")),
  ("Halve, store, count", code("srl  $t3, $s0, 1\nsw   $t3, 0($a0)\naddi $v0, $v0, 1"))],
 check="x = 6: positive, even → 3, count + 1. x = −4: fails the first test.",
 trap="slt $t2, $s0, $zero (that tests negative).")

C[("U9", 2)] = w(
 ["Follow one element's path through the code and count only the lines on that path.",
  "Every element pays the shared overhead: loop test, load, increment, jump.",
  "Then add the lines of the branch actually taken."],
 [("Negative element", "loop test 2 + lw 1 + slt/beq 2 + addi, sll, add, j 4 + store block 4 = **13**."),
  ("Divisible by 4", "2 + 1 + 2 + andi/bne 2 + srl, sub, j 3 + 4 = **14**."),
  ("Other", "2 + 1 + 2 + 2 + sll, sub 2 + 4 = **13**.")],
 check="Single-step one element of each kind in the stepper and read the count.",
 trap="Counting lines of branches that were not taken.")

C[("U9", 3)] = w(
 ["Give every line an address, starting at 0x00400000 and going up by 4.",
  "Encode each line; for branches use (target − (PC + 4)) / 4.",
  "At the end, recheck every branch offset: that is where most marks are lost."],
 [("Addresses", "Line k is at 0x00400000 + 4k."),
  ("Encode", "R- and I-format fields, then hex."),
  ("Branches", "Offset = (target − (PC + 4)) / 4; jumps store target / 4."),
  ("Compare", "Check line by line against the key in X3.")],
 check="Time yourself: 30 minutes is exam pace.",
 trap="Computing branch offsets from the branch's own address.")

# ---------------- U10
C[("U10", 0)] = w(
 ["Add the low words first. How can you tell afterwards whether a carry came out?",
  "For unsigned numbers, a carry happened exactly when the sum is smaller than one of the inputs.",
  "Use the unsigned instructions (addu, sltu) because the pieces have no sign of their own."],
 [("Low word", code("addu $v1, $a1, $a3")),
  ("Carry", code("sltu $t0, $v1, $a1      # 1 if the low sum wrapped")),
  ("High word", code("addu $v0, $a0, $a2")),
  ("Add the carry", code("addu $v0, $v0, $t0"))],
 terms=[("addu / sltu", "add / compare without treating the numbers as signed")],
 check="Low words 0xFFFFFFFF + 1: sum 0, which is smaller than 0xFFFFFFFF → carry 1. ✓",
 trap="Using add, which traps on signed overflow.")

C[("U10", 1)] = w(
 ["Subtract the low words first.",
  "A borrow from the high word is needed when Xlo < Ylo as unsigned numbers.",
  "Then subtract the high words and the borrow."],
 [("Low word", code("subu $v1, $a1, $a3")),
  ("Borrow", code("sltu $t0, $a1, $a3")),
  ("High word", code("subu $v0, $a0, $a2")),
  ("Subtract the borrow", code("subu $v0, $v0, $t0"))],
 check="X = 1:0, Y = 0:1 (high:low): low 0 − 1 wraps, borrow 1, high 1 − 0 − 1 = 0. Result 0:0xFFFFFFFF. ✓",
 trap="Comparing with slt (signed).")

C[("U10", 2)] = w(
 ["slt compares as signed numbers. What happens to a low word whose top bit is 1?",
  "Pick X_low just below the signed limit and add 1.",
  "Compare what slt and sltu say."],
 [("Pick values", "X_low = 0x7FFFFFFF, Y_low = 1."),
  ("Sum", "0x80000000."),
  ("slt view", "0x80000000 is negative as signed, so slt says sum < X_low → carry 1: wrong."),
  ("Truth", "0x7FFFFFFF + 1 < 2³², so no carry. sltu says 0: correct.")],
 check="A carry out of 32 bits needs the true sum ≥ 2³²; 2³¹ is not.",
 trap="Thinking signed and unsigned comparisons agree for all values.")

C[("U10", 3)] = w(
 ["Three loops: i over the rows of A, j over the columns of B, k inside.",
  "Reset sum for each (i, j), add A[i][k] × B[k][j] in the k loop, store C[i][j] after it.",
  "Row-major: element [r][c] of a 3×3 int matrix is at 4·(3r + c). Without mul, 3r = 2r + r."],
 [("Loop structure", "for i { for j { sum = 0; for k { sum += A[i][k]·B[k][j]; } C[i][j] = sum; } }"),
  ("Offset of A[i][k]", "4·(3i + k): sll $t4, $t0, 1 / add $t4, $t4, $t0 gives 3i; add k; sll by 2."),
  ("Offset of B[k][j]", "4·(3k + j), built the same way."),
  ("Multiply", "mul (or mult + mflo) for A[i][k]·B[k][j]; add to sum."),
  ("Store", "After the k loop, compute 4·(3i + j) and sw sum into C.")],
 check="Test with A = identity: C must equal B.",
 trap="Resetting sum outside the j loop, which adds every row into one total.")

C[("U10", 4)] = w(
 ["How many (i, j) pairs are there?",
  "For each pair, how many times does the k loop run?",
  "Multiply."],
 [("Pairs", "n × n."),
  ("Per pair", "n iterations of k."),
  ("Total", "n³. For 3×3: **27**.")],
 check="Doubling n makes it 8 times slower: that is why matrix multiply is a classic benchmark.",
 trap="Answering n² (9).")
