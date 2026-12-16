/* board capture 4 Dec 2026: exam-style MIPS question. Encodings produced by a script and checked by running the machine code in a simulator on 3000 random arrays */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push.apply(window.TOPICS, [
{
"id": "X3",
"part": "Exercise sheets",
"title": "Board 4 Dec: array procedure with full machine code (exam style)",
"nutshell": "Exam-style question from the board: walk an array, change each element by a **3-way rule**, count the negatives in **$v0**, then give every instruction an **address from 0x00400000** and its **hex machine code**. The plan: **write it in C first → registers table → assembly with labels → addresses → encode each line** (branches and jumps last, because they need the label addresses).",
"explain": [
{
"h": "The question"
},
"Array of signed 32-bit ints, base address in **$a0**, length n ≥ 0 in **$a1**, each element x in **$s0**. Set A[i] = **2x + i** if x < 0; **x/4 − i** if x ≥ 0 and 4 divides x; **x − 2i** otherwise. (a) modify the array in place, (b) return the number of originally negative elements in **$v0**, (c) start at 0x00400000 and encode everything in hex.",
{
"h": "Step 1: C version and register plan"
},
{
"code": {
"text": "int count = 0;\nfor (int i = 0; i < n; i++) {\n    int x = A[i];\n    if (x < 0)          { A[i] = 2*x + i; count++; }\n    else if (x % 4 == 0)  A[i] = x/4 - i;\n    else                  A[i] = x - 2*i;\n}\nreturn count;",
"cap": "Plan in C first: the assembly follows it line by line."
}
},
{
"table": {
"head": [
"Register",
"Holds"
],
"rows": [
[
"$a0, $a1",
"base address, n"
],
[
"$t0",
"i"
],
[
"$t1",
"address of A[i] (moves by 4)"
],
[
"$s0",
"x = A[i] (must be saved and restored: callee-saved)"
],
[
"$t2",
"test results (slt, andi)"
],
[
"$t3",
"new value"
],
[
"$v0",
"count of negatives"
]
]
}
},
{
"h": "Step 2: the tricks that save instructions"
},
{
"ul": [
"**2x** = `sll $t3, $s0, 1` (shift left 1 = ×2). No multiply needed.",
"**Divisible by 4** ⇔ the last two bits are 00 ⇔ `andi $t2, $s0, 3` gives 0.",
"**x/4** = shift right 2. Here x ≥ 0, so `srl` is exact. For negative x you would need `sra` (arithmetic shift keeps the sign).",
"Use **$s0** because the question says so, but save it on the stack first and restore it before `jr $ra`."
]
},
{
"h": "Step 3: encode branches and jumps"
},
{
"ul": [
"**beq/bne** offset = (label address − (branch address + 4)) / 4, in 16-bit 2s complement.",
"**j** target field = label address >> 2, keep the low 26 bits (here 0x00400054 >> 2 = 0x100015).",
"Count lines carefully: one wrong address shifts every offset after it."
]
}
],
"example": [
{
"code": {
"text": "proc:   addi $sp, $sp, -4         # make room on the stack\n        sw $s0, 0($sp)            # save $s0 (callee-saved)\n        add $v0, $zero, $zero     # count = 0\n        add $t0, $zero, $zero     # i = 0\n        add $t1, $a0, $zero       # p = address of A[0]\nloop:   slt $t2, $t0, $a1         # t2 = (i < n)\n        beq $t2, $zero, done      # i ≥ n → finished\n        lw $s0, 0($t1)            # x = A[i]\n        slt $t2, $s0, $zero       # t2 = (x < 0)\n        beq $t2, $zero, nonneg    # x ≥ 0 → other cases\n        addi $v0, $v0, 1          # one more negative element\n        sll $t3, $s0, 1           # 2x\n        add $t3, $t3, $t0         # 2x + i\n        j store                   \nnonneg: andi $t2, $s0, 3          # last two bits = x mod 4\n        bne $t2, $zero, other     # not divisible by 4\n        srl $t3, $s0, 2           # x / 4 (x ≥ 0, so a logical shift is exact)\n        sub $t3, $t3, $t0         # x/4 − i\n        j store                   \nother:  sll $t3, $t0, 1           # 2i\n        sub $t3, $s0, $t3         # x − 2i\nstore:  sw $t3, 0($t1)            # A[i] = result\n        addi $t0, $t0, 1          # i++\n        addi $t1, $t1, 4          # p += 4 (next word)\n        j loop                    \ndone:   lw $s0, 0($sp)            # restore $s0\n        addi $sp, $sp, 4          # free the stack space\n        jr $ra                    # return, count is in $v0",
"cap": "Part (a) + (b): the full procedure. 28 instructions, so the addresses run from 0x00400000 to 0x0040006C."
}
},
{
"table": {
"head": [
"Address",
"Instruction",
"Fields (decimal)",
"Hex"
],
"rows": [
[
"0x00400000",
"proc: addi $sp, $sp, -4",
"I: 8 | 29 | 29 | -4",
"**0x23BDFFFC**"
],
[
"0x00400004",
"sw $s0, 0($sp)",
"I: 43 | 29 | 16 | 0",
"**0xAFB00000**"
],
[
"0x00400008",
"add $v0, $zero, $zero",
"R: 0 | 0 | 0 | 2 | 0 | 32",
"**0x00001020**"
],
[
"0x0040000C",
"add $t0, $zero, $zero",
"R: 0 | 0 | 0 | 8 | 0 | 32",
"**0x00004020**"
],
[
"0x00400010",
"add $t1, $a0, $zero",
"R: 0 | 4 | 0 | 9 | 0 | 32",
"**0x00804820**"
],
[
"0x00400014",
"loop: slt $t2, $t0, $a1",
"R: 0 | 8 | 5 | 10 | 0 | 42",
"**0x0105502A**"
],
[
"0x00400018",
"beq $t2, $zero, done",
"I: 4 | 10 | 0 | 18",
"**0x11400012**"
],
[
"0x0040001C",
"lw $s0, 0($t1)",
"I: 35 | 9 | 16 | 0",
"**0x8D300000**"
],
[
"0x00400020",
"slt $t2, $s0, $zero",
"R: 0 | 16 | 0 | 10 | 0 | 42",
"**0x0200502A**"
],
[
"0x00400024",
"beq $t2, $zero, nonneg",
"I: 4 | 10 | 0 | 4",
"**0x11400004**"
],
[
"0x00400028",
"addi $v0, $v0, 1",
"I: 8 | 2 | 2 | 1",
"**0x20420001**"
],
[
"0x0040002C",
"sll $t3, $s0, 1",
"R: 0 | 0 | 16 | 11 | 1 | 0",
"**0x00105840**"
],
[
"0x00400030",
"add $t3, $t3, $t0",
"R: 0 | 11 | 8 | 11 | 0 | 32",
"**0x01685820**"
],
[
"0x00400034",
"j store",
"J: 2 | 1048597",
"**0x08100015**"
],
[
"0x00400038",
"nonneg: andi $t2, $s0, 3",
"I: 12 | 16 | 10 | 3",
"**0x320A0003**"
],
[
"0x0040003C",
"bne $t2, $zero, other",
"I: 5 | 10 | 0 | 3",
"**0x15400003**"
],
[
"0x00400040",
"srl $t3, $s0, 2",
"R: 0 | 0 | 16 | 11 | 2 | 2",
"**0x00105882**"
],
[
"0x00400044",
"sub $t3, $t3, $t0",
"R: 0 | 11 | 8 | 11 | 0 | 34",
"**0x01685822**"
],
[
"0x00400048",
"j store",
"J: 2 | 1048597",
"**0x08100015**"
],
[
"0x0040004C",
"other: sll $t3, $t0, 1",
"R: 0 | 0 | 8 | 11 | 1 | 0",
"**0x00085840**"
],
[
"0x00400050",
"sub $t3, $s0, $t3",
"R: 0 | 16 | 11 | 11 | 0 | 34",
"**0x020B5822**"
],
[
"0x00400054",
"store: sw $t3, 0($t1)",
"I: 43 | 9 | 11 | 0",
"**0xAD2B0000**"
],
[
"0x00400058",
"addi $t0, $t0, 1",
"I: 8 | 8 | 8 | 1",
"**0x21080001**"
],
[
"0x0040005C",
"addi $t1, $t1, 4",
"I: 8 | 9 | 9 | 4",
"**0x21290004**"
],
[
"0x00400060",
"j loop",
"J: 2 | 1048581",
"**0x08100005**"
],
[
"0x00400064",
"done: lw $s0, 0($sp)",
"I: 35 | 29 | 16 | 0",
"**0x8FB00000**"
],
[
"0x00400068",
"addi $sp, $sp, 4",
"I: 8 | 29 | 29 | 4",
"**0x23BD0004**"
],
[
"0x0040006C",
"jr $ra",
"R: 0 | 31 | 0 | 0 | 0 | 8",
"**0x03E00008**"
]
]
}
},
"**Check of two encodings.** `beq $t2, $zero, done` at 0x00400018: offset = (0x00400064 − 0x0040001C)/4 = 0x48/4 = **18**, so 000100 01010 00000 0000000000010010 = **0x11400012**. `addi $sp, $sp, -4`: 001000 11101 11101 1111111111111100 = **0x23BDFFFC**."
],
"exercises": [
{
"q": "Trace the procedure for A = [−3, 8, 5, 0, −7, 12]. What is the array afterwards and what is in $v0?",
"a": [
"i=0: −3 < 0 → 2(−3)+0 = **−6**. i=1: 8 divisible by 4 → 2 − 1 = **1**. i=2: 5 → 5 − 4 = **1**. i=3: 0 divisible by 4 → 0 − 3 = **−3**. i=4: −7 → −14 + 4 = **−10**. i=5: 12 → 3 − 5 = **−2**.",
"Array: **[−6, 1, 1, −3, −10, −2]**, **$v0 = 2**. (Checked by running the hex machine code in a simulator.)"
]
},
{
"q": "Compute the offset of `bne $t2, $zero, other` at 0x0040003C and give its hex.",
"a": [
"other = 0x0040004C. Offset = (0x0040004C − 0x00400040)/4 = **3**.",
"000101 01010 00000 0000000000000011 = **0x15400003**."
]
},
{
"q": "Encode `j loop` (loop = 0x00400014).",
"a": [
"Target field = 0x00400014 >> 2 = **0x100005**. 000010 + 26-bit 0x100005 → **0x08100005**."
]
},
{
"q": "Why is `srl` correct here but would be wrong for x = −8?",
"a": [
"srl fills with 0s. −8 = 0xFFFFFFF8; srl by 2 gives 0x3FFFFFFE, a huge positive number, not −2. `sra` copies the sign bit and gives **−2**. In this procedure the shift only runs when x ≥ 0, so srl is fine."
]
},
{
"q": "Variant: count the elements that are divisible by 4 (and ≥ 0) instead of the negatives. Which line moves?",
"a": [
"Delete `addi $v0, $v0, 1` from the negative branch and put it right after `srl`. One line out, one line in: the 28 addresses stay, but the lines between the two spots move by 4.",
"Only two encodings change: `beq $t2, $zero, nonneg` (nonneg is now 0x00400034) gets offset **3** → **0x11400003**; `bne $t2, $zero, other` (now at 0x00400038, other still 0x0040004C) gets offset **4** → **0x15400004**. The jumps keep their targets.",
"Lesson: after any edit, recheck **every** branch that jumps over the edited part."
]
},
{
"q": "Variant: the question says nothing about $s0 being saved. Do you lose marks if you skip the stack?",
"a": [
"Possibly: $s0 is **callee-saved** by the MIPS convention, so a correct procedure restores it. It costs 4 instructions (addi/sw at the start, lw/addi before jr). If you are allowed to choose, using a $t register for x avoids the stack entirely."
]
}
],
"tools": [
"mips"
],
"real": "Compilers do exactly these replacements: multiply and divide by powers of two become shifts, and x % 4 becomes x & 3.",
"visual": [
{
"table": {
"head": [
"Label",
"Address"
],
"rows": [
[
"proc",
"0x00400000"
],
[
"loop",
"0x00400014"
],
[
"nonneg",
"0x00400038"
],
[
"other",
"0x0040004C"
],
[
"store",
"0x00400054"
],
[
"done",
"0x00400064"
]
]
}
}
]
}
]);
