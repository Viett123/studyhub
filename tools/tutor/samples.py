# Tutor-style hints and walkthroughs. W[course][(topic, exercise index)] = {"hint": [3 graded hints], "walk": {...}}
# Hints remind the rule without doing the learner's numbers for them. Walkthroughs: words first, one operation per step,
# each step says what to do and why, then a way to check the answer and the usual trap.
W = {"ca": {}, "prog": {}, "ics": {}}

# ---------------------------------------------------------------- Comp. Arch. Z5: lw, sw and arrays
W["ca"][("Z5", 0)] = {
 "hint": ["An `int` takes one word, which is 4 bytes, so each element of A starts 4 bytes after the one before it.",
          "In `lw register, offset(base)` the offset says how many **bytes** past the start of the array the element begins. Count bytes, not elements.",
          "Offset = index × 4. Work it out for the index in the question, then put `$s0` inside the brackets."],
 "walk": {
  "terms": [["base address", "the address of A[0], the first element; here it is in $s0"],
            ["offset", "the number of bytes to add to the base to reach the element you want"],
            ["lw (load word)", "copy 4 bytes from memory into a register"]],
  "steps": [
   {"t": "Picture the array in memory", "b": ["Each element is 4 bytes, so the elements sit 4 bytes apart:",
     {"table": {"head": ["Element", "Starts at"], "rows": [["A[0]", "base + 0"], ["A[1]", "base + 4"], ["A[2]", "base + 8"], ["A[3]", "base + 12"], ["…", "…"]]}}]},
   {"t": "Turn the index into bytes", "b": "offset = index × 4 = 7 × 4 = **28**. The 4 is the size of one int in bytes."},
   {"t": "Write the load", "b": ["The address is written as offset(base), so A[7] is `28($s0)`:", {"code": {"text": "lw $t0, 28($s0)"}}, "Read it as: copy the word at address $s0 + 28 into $t0."]}],
  "check": "If $s0 = 1000, the load reads address 1028. 1028 − 1000 = 28 = 7 × 4, and 28 is a multiple of 4, so the address is aligned.",
  "trap": "Writing `lw $t0, 7($s0)`. MIPS offsets count bytes, so 7 would land in the middle of A[1]."}}

W["ca"][("Z5", 1)] = {
 "hint": ["MIPS can only do arithmetic on registers, never directly on memory, so the value of A[1] has to come into a register first.",
          "The job has three moves: bring a value in, change it, send it back. Which instruction brings a word in, and which sends one out?",
          "Work out the byte offsets of A[1] and A[3] (index × 4) before you write any instruction."],
 "walk": {
  "terms": [["sw (store word)", "copy a register's 4 bytes into memory, the opposite direction of lw"],
            ["addi", "add a constant that is written inside the instruction (the i stands for immediate)"]],
  "steps": [
   {"t": "Read the C line from right to left", "b": "The right side, A[1] + 5, is computed first, and the result is put into A[3]. So the plan is: get A[1], add 5, put the result in A[3]."},
   {"t": "Load A[1]", "b": ["Its offset is 1 × 4 = 4:", {"code": {"text": "lw   $t0, 4($s0)"}}, "Now $t0 holds the value of A[1]."]},
   {"t": "Add 5", "b": [{"code": {"text": "addi $t0, $t0, 5"}}, "$t0 now holds A[1] + 5. Memory has not changed yet."]},
   {"t": "Store into A[3]", "b": ["Its offset is 3 × 4 = 12:", {"code": {"text": "sw   $t0, 12($s0)"}}, "sw copies the register into memory, so A[3] gets the new value."]}],
  "check": "Try it in the runner with A[1] = 10: afterwards the word at base + 12 must be 15, and A[1] must still be 10.",
  "trap": "Writing `sw $t0, 3($s0)`: the offset is in bytes, so A[3] is at 12, not 3."}}

W["ca"][("Z5", 2)] = {
 "hint": ["`lw` reads the word at address = (value in the base register) + offset.",
          "You know the base value and the address you want to reach. Which of the three numbers is missing?",
          "Subtract the base from the target address to get the offset."],
 "walk": {
  "steps": [
   {"t": "Write the address rule", "b": "address = value in the base register + offset."},
   {"t": "Fill in what you know", "b": "2008 = 2000 + offset."},
   {"t": "Solve for the offset", "b": "offset = 2008 − 2000 = **8**."},
   {"t": "Write the line", "b": [{"code": {"text": "lw $t3, 8($s0)"}}, "8 bytes is 2 words, so this is element 2 of an array that starts at 2000."]}],
  "check": "2000 + 8 = 2008, and 8 is a multiple of 4, so the load is aligned.",
  "trap": "Writing the full address as the offset (`lw $t3, 2008($s0)`), which would read 2000 + 2008 = 4008."}}

W["ca"][("Z5", 3)] = {
 "hint": ["The offset in `lw register, offset(base)` must be a fixed number written in the instruction. i is in a register and changes while the program runs, so it cannot go there.",
          "Instead, build the full address of A[i] in a register yourself, then load from it with offset 0.",
          "Full address = base + i × 4. Multiplying by 4 is the same as shifting left by 2 bits."],
 "walk": {
  "terms": [["sll (shift left logical)", "move every bit to the left; shifting by 2 places multiplies by 4"],
            ["0($t1)", "\"the address that is in $t1\": lw can take its address from any register"]],
  "steps": [
   {"t": "See why the short way fails", "b": "`lw $t0, i($s3)` is not valid MIPS: the offset must be a constant, and i is a variable."},
   {"t": "Turn i into bytes", "b": [{"code": {"text": "sll $t1, $s4, 2"}}, "$t1 = i × 4. Example: i = 3 is 0011; shifted left by 2 it is 1100 = 12 = 3 × 4."]},
   {"t": "Add the base", "b": [{"code": {"text": "add $t1, $t1, $s3"}}, "$t1 = base + i × 4, which is exactly the address of A[i]."]},
   {"t": "Load from that address", "b": [{"code": {"text": "lw  $t0, 0($t1)"}}, "The offset is 0 because $t1 already holds the full address."]}],
  "check": "With base 0x10010000 and i = 3, $t1 must become 0x1001000C (base + 12). Run it and check that $t0 equals A[3].",
  "trap": "Adding i to the base without the × 4: for i = 1 the address would be base + 1, which is misaligned."}}

W["ca"][("Z5", 4)] = {
 "hint": ["First work out which address the instruction actually reads.",
          "A word is 4 bytes, and words only start at addresses 0, 4, 8, 12, …",
          "Is the address you found divisible by 4?"],
 "walk": {
  "terms": [["aligned", "a word address that is a multiple of 4"]],
  "steps": [
   {"t": "Compute the address", "b": "1000 + 6 = 1006."},
   {"t": "Recall the alignment rule", "b": "Words begin at 0, 4, 8, …, so every word address must be a multiple of 4."},
   {"t": "Test 1006", "b": "1006 ÷ 4 = 251.5, not a whole number. 1006 is in the middle of the word that starts at 1004."},
   {"t": "Conclude", "b": "The load is **misaligned**: MIPS stops the program with an address error."}],
  "check": "Quick test in binary: a multiple of 4 ends in 00. 1006 ends in …10, so it is not one.",
  "trap": "Thinking any small offset is fine. The offset must keep the address a multiple of 4."}}

# ---------------------------------------------------------------- Programming C11: pointers
W["prog"][("C11", 0)] = {
 "hint": ["On paper, keep two things up to date after every line: where p points, and what is in the array.",
          "`*p++` is read as `*(p++)`: the ++ moves the pointer, not the value, and because it is post-increment the old p is used first.",
          "`(*p)++` changes the value that p points at and gives back the value from before the change."],
 "walk": {
  "terms": [["*p", "the value stored at the address in p (dereferencing)"],
            ["x++ (post-increment)", "use the current value in the expression, then add 1"],
            ["p + 1 for a pointer", "the next element, not the next byte"]],
  "steps": [
   {"t": "Start state", "b": "a = {5, 10, 15, 20}, and p points at a[0]."},
   {"t": "`int x = *p++;`", "b": "++ binds tighter than *, so this is `*(p++)`. p++ hands over the old p (pointing at a[0]) and then moves p to a[1]. Dereferencing the old p gives 5. Now **x = 5** and p points at a[1]."},
   {"t": "`int y = (*p)++;`", "b": "The brackets make ++ act on the value *p, which is a[1] = 10. Post-increment: y gets the old value, so **y = 10**, then a[1] becomes 11. p does not move."},
   {"t": "Work out each printf argument", "b": "x = 5, y = 10, a[1] = 11, *p = a[1] = 11."},
   {"t": "Write the output", "b": {"code": {"text": "5 10 11 11", "cap": "Output"}}}],
  "check": "Run it in the C runner on your laptop hub and compare. A quick sanity check: only a[1] changed; a[0] is still 5.",
  "trap": "Reading `*p++` as `(*p)++`. That would change a[0] to 6 and leave p at a[0]."}}

W["prog"][("C11", 1)] = {
 "hint": ["Draw three boxes, x, p and q, with an arrow for every \"points to\".",
          "`*q` follows one arrow (it is p). `**q` follows two arrows (it is x).",
          "Apply the two assignments in order to the box each one really changes."],
 "walk": {
  "terms": [["&x", "the address of x"], ["**q", "follow q to p, then follow p to x"]],
  "steps": [
   {"t": "Draw the chain", "b": "q → p → x, and x = 7."},
   {"t": "`*p = 8;`", "b": "*p is x, so x = 8."},
   {"t": "`**q += 1;`", "b": "*q is p, so **q is *p, which is x. x = 8 + 1 = 9."},
   {"t": "Write the output", "b": {"code": {"text": "9", "cap": "Output"}}}],
  "check": "Both statements wrote into the same box, x. p and q themselves never changed.",
  "trap": "Thinking `**q += 1` changes q or p. Both stars are followed first, so only x changes."}}

W["prog"][("C11", 2)] = {
 "hint": ["Subtracting two pointers into the same array gives the number of **elements** between them, not bytes.",
          "Find the index each pointer points at.",
          "`q - 2` moves q back by two elements; then * reads the value there."],
 "walk": {
  "steps": [
   {"t": "Locate the pointers", "b": "p points at a[1] (value 2); q points at a[4] (value 5)."},
   {"t": "Work out q − p", "b": "4 − 1 = **3** elements. It is not 12, because pointer arithmetic counts elements, not bytes."},
   {"t": "Work out *(q − 2)", "b": "a[4] moved back by 2 is a[2], whose value is **3**."},
   {"t": "Write the output", "b": {"code": {"text": "3 3", "cap": "Output"}}}],
  "check": "The `(long)` cast and `%ld` are there because a pointer difference has its own integer type (ptrdiff_t); printing it as long is safe.",
  "trap": "Answering 12 for q − p by counting bytes (3 × 4)."}}

# ---------------------------------------------------------------- Intro CS D2: signed integers
W["ics"][("D2", 0)] = {
 "hint": ["All three formats start from +37 in binary; they differ only in how they show the minus sign.",
          "Write 37 as a sum of powers of two (128, 64, 32, 16, 8, 4, 2, 1) to get its 8-bit pattern.",
          "Signed magnitude: set the leftmost bit. One's complement: flip every bit. Two's complement: flip every bit, then add 1."],
 "walk": {
  "terms": [["sign bit", "the leftmost bit: 0 means positive, 1 means negative"],
            ["flip (invert)", "turn every 0 into 1 and every 1 into 0"]],
  "steps": [
   {"t": "Convert +37", "b": "37 = 32 + 4 + 1, so **0010 0101**."},
   {"t": "Signed magnitude", "b": "Keep the magnitude and set the sign bit to 1: **1010 0101**."},
   {"t": "One's complement", "b": "Flip every bit of 0010 0101: **1101 1010**."},
   {"t": "Two's complement", "b": "Add 1 to the one's complement: 1101 1010 + 1 = **1101 1011**."}],
  "check": "In two's complement the leftmost bit is worth −128: −128 + 64 + 16 + 8 + 2 + 1 = −37.",
  "trap": "Adding 1 for one's complement as well, or forgetting the +1 for two's complement."}}

W["ics"][("D2", 1)] = {
 "hint": ["Compare the three formats on two points: how many ways each can write zero, and how hard addition is.",
          "Write zero in 8-bit signed magnitude and in one's complement. How many different patterns do you get?",
          "What extra step does one's-complement addition need that two's complement does not?"],
 "walk": {
  "steps": [
   {"t": "Count the zeros", "b": "Signed magnitude: 0000 0000 and 1000 0000 (+0 and −0). One's complement: 0000 0000 and 1111 1111. Two's complement: only 0000 0000."},
   {"t": "Compare addition", "b": "Signed magnitude has to compare signs and subtract magnitudes, which needs extra hardware. One's complement adds normally but needs the end-around carry. Two's complement is plain binary addition with the carry out dropped."},
   {"t": "Conclude", "b": "One zero and the simplest adder: that is why computers use **two's complement**."}],
  "check": "Try 5 + (−5) in two's complement: 0000 0101 + 1111 1011 = 1 0000 0000; drop the carry and you get 0, with no extra step.",
  "trap": "Giving only one reason. Exam answers expect both: a single zero and simpler arithmetic."}}

W["ics"][("D2", 2)] = {
 "hint": ["Write both numbers in 8-bit one's complement first: a negative number is the positive one with every bit flipped.",
          "Add as ordinary binary, column by column from the right, carrying 1 when a column adds to 2 or 3.",
          "If a carry falls off the left end, add it back on at the right."],
 "walk": {
  "terms": [["end-around carry", "in one's complement, a carry out of the leftmost bit is added back to the rightmost bit"]],
  "steps": [
   {"t": "Write +25", "b": "25 = 16 + 8 + 1, so **0001 1001**."},
   {"t": "Write −12", "b": "+12 = 0000 1100; flip every bit: **1111 0011**."},
   {"t": "Add", "b": "0001 1001 + 1111 0011 = **1 0000 1100**. That is 9 bits: a carry fell off the left."},
   {"t": "Add the carry back", "b": "Drop the 9th bit and add 1 at the right: 0000 1100 + 1 = **0000 1101**."},
   {"t": "Read the result", "b": "0000 1101 = 8 + 4 + 1 = **13**."}],
  "check": "25 − 12 = 13, which matches.",
  "trap": "Simply dropping the carry, as in two's complement. In one's complement that gives 12, one too small."}}

W["ics"][("D2", 3)] = {
 "hint": ["Both numbers are positive, so their 8-bit patterns are plain binary.",
          "After adding, look at two carries: the one going **into** the leftmost column and the one coming **out** of it.",
          "Overflow happens exactly when those two carries are different."],
 "walk": {
  "terms": [["overflow", "the true result does not fit in the available bits"],
            ["8-bit two's-complement range", "−128 to +127"]],
  "steps": [
   {"t": "Convert both numbers", "b": "90 = 64 + 16 + 8 + 2 → **0101 1010**. 60 = 32 + 16 + 8 + 4 → **0011 1100**."},
   {"t": "Add", "b": "0101 1010 + 0011 1100 = **1001 0110**."},
   {"t": "Check the carries at the sign bit", "b": "Into the leftmost column comes a carry of 1 (from the 64s column: 1 + 0 + 1). In the leftmost column 0 + 0 + 1 = 1, so nothing comes out: carry out = 0. In ≠ out, so there is **overflow**."},
   {"t": "See the damage", "b": "1001 0110 read as two's complement is −128 + 16 + 4 + 2 = −106: two positives gave a negative."}],
  "check": "90 + 60 = 150, which is more than 127, the largest 8-bit value, so overflow is right.",
  "trap": "Calling a carry out of the leftmost bit \"overflow\". In two's complement only a mismatch between carry in and carry out counts."}}

W["ics"][("D2", 4)] = {
 "hint": ["Get each negative number in two's complement: flip the positive number's bits, then add 1.",
          "Add all 8 bits. A 9th bit may appear; in two's complement you simply drop it.",
          "Then compare the carry into and the carry out of the sign bit."],
 "walk": {
  "steps": [
   {"t": "Write −50", "b": "50 = 0011 0010 → flip: 1100 1101 → add 1: **1100 1110**."},
   {"t": "Write −70", "b": "70 = 0100 0110 → flip: 1011 1001 → add 1: **1011 1010**."},
   {"t": "Add", "b": "1100 1110 + 1011 1010 = **1 1000 1000**. Drop the 9th bit: **1000 1000**."},
   {"t": "Check the carries", "b": "A carry of 1 goes into the leftmost column, and 1 + 1 + 1 sends a carry of 1 out. In = out, so **no overflow**."},
   {"t": "Read the result", "b": "1000 1000 = −128 + 8 = **−120**."}],
  "check": "−50 + (−70) = −120, which is inside −128 … 127. Two negatives gave a negative, as they should.",
  "trap": "Treating the dropped 9th bit as overflow."}}

W["ics"][("D2", 5)] = {
 "hint": ["Try a tiny case first: with 3 bits, which pattern is the smallest number and which is the largest?",
          "In two's complement the leftmost bit is worth −2^(n−1); every other bit is worth its usual positive value.",
          "Smallest: only the sign bit is 1. Largest: every bit except the sign bit is 1."],
 "walk": {
  "steps": [
   {"t": "Small example: 3 bits", "b": "100 = −4 is the smallest; 011 = 2 + 1 = 3 is the largest. So the range is −4 to 3."},
   {"t": "Make the rule", "b": "Smallest: the sign bit alone, −2^(n−1). Largest: all other bits, 2^(n−1) − 1. Range: **−2^(n−1) to 2^(n−1) − 1**."},
   {"t": "Put in n = 16", "b": "2^15 = 32 768, so **−32 768 to 32 767**."}],
  "check": "Count the values: 2^16 = 65 536 = 32 768 negatives + zero + 32 767 positives.",
  "trap": "Making the range symmetric (−32 767 to 32 767). There is one more negative number because zero takes a positive pattern."}}
