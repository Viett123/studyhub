from h import w, code, table
C = {}
W = {"ca": C}

# ---------------- V7 pipelining 1
C[("V7", 0)] = w(
 ["Single-cycle: one instruction per cycle. Cycle time = 1 / frequency.",
  "Pipeline cycles for N instructions and k stages = k + N − 1.",
  "Convert each clock frequency to a cycle time first."],
 [("(a)", "4 instructions → **4 cycles**."),
  ("(b)", "1 / 100 MHz = 10 ns → 4 × 10 = **40 ns**."),
  ("(c)", "5 + 4 − 1 = **8 cycles**."),
  ("(d)", "1 / 400 MHz = 2.5 ns → 8 × 2.5 = **20 ns**.")],
 check="Speedup only 2× here because filling the pipe costs 4 cycles for just 4 instructions.",
 trap="Multiplying 4 × 5 = 20 cycles for the pipeline.")

C[("V7", 1)] = w(
 ["Single-cycle: the cycle must fit lw, which uses every unit. Add the five stage times.",
  "Pipeline: cycle = slowest stage + register overhead.",
  "Pipeline cycles = N + k − 1."],
 [("Single-cycle time", "2 + 1 + 2 + 2 + 1 = 8 ns → 1000 × 8 = **8000 ns**."),
  ("Pipeline cycle", "2 + 0.2 = 2.2 ns."),
  ("Pipeline cycles", "1000 + 4 = 1004."),
  ("Pipeline time", "1004 × 2.2 = **2208.8 ns**."),
  ("Speedup", "8000 / 2208.8 ≈ **3.62**.")],
 check="Below 5 because stages are unequal and registers add 0.2 ns.",
 trap="Using 8/5 = 1.6 ns as the pipeline cycle.")

C[("V7", 2)] = w(
 ["Each item is stored in the pipeline register right after the stage that produces it.",
  "IF produces PC + 4. ID produces register values and the sign-extended immediate. EX produces the ALU result and branch target. MEM produces memory data.",
  "Read data 2 is read in ID but needed in MEM: where is it at the end of EX?"],
 [("(1) Read data 2 for sw", "Carried through ID/EX into **EX/MEM**, ready for MEM."),
  ("(2) Memory data", "Produced in MEM → **MEM/WB**."),
  ("(3) PC + 4", "Produced in IF → **IF/ID** (then passed into ID/EX)."),
  ("(4) Sign-extended immediate", "Produced in ID → **ID/EX**."),
  ("(5) Branch target", "Computed in EX → **EX/MEM**.")],
 terms=[("pipeline register", "a register between two stages that holds one instruction's values for the next stage")],
 check="Name the producing stage; the answer is the register right after it.",
 trap="Putting Read data 2 in ID/EX for the question \"at the end of its cycle in EX\".")

C[("V7", 3)] = w(
 ["When an instruction reaches WB, how many newer instructions are behind it?",
  "Which instruction's register number is in IF/ID at that moment?",
  "Information an instruction needs later must travel with it."],
 [("The bug", "The Write register comes from IF/ID, which by WB time holds an instruction fetched 3 cycles later."),
  ("Effect", "The result is written into the wrong register."),
  ("Fix", "Carry the write-register number (after the RegDst mux) through ID/EX → EX/MEM → MEM/WB, so it reaches WB with its own instruction.")],
 check="Same rule for control signals: they travel along too.",
 trap="Fixing it by stalling the pipeline.")

C[("V7", 4)] = w(
 ["Ask which stage uses each signal.",
  "EX chooses the ALU inputs and operation; MEM reads or writes memory and decides branches; WB chooses and writes the result.",
  "Signals are dropped after their stage."],
 [("EX", "RegDst, ALUSrc, ALUOp."),
  ("MEM", "MemRead, MemWrite, Branch."),
  ("WB", "MemtoReg, RegWrite."),
  ("In EX/MEM", "**M and WB** signals (EX ones are used up).")],
 check="ID/EX holds EX + M + WB; EX/MEM holds M + WB; MEM/WB holds WB.",
 trap="Putting RegDst in WB because it concerns the write register.")

C[("V7", 5)] = w(
 ["In a pipeline, a new load can only move on when the slowest stage is free.",
  "Which stage is the slowest?",
  "Once the line is full, one load finishes per slowest-stage time."],
 [("Slowest stage", "Dryer, 60 min."),
  ("Rate", "One finished load per hour once full."),
  ("Total for 4 loads", "**5.5 h** (from the slides).")],
 check="Making the washer faster would not help; only the dryer limits the rate.",
 trap="Assuming each stage takes 30 min.")

C[("V7", 6)] = w(
 ["Follow one instruction: how many stages does it still go through?",
  "How long is each stage now?",
  "What changes when many instructions overlap?"],
 [("Latency", "One instruction still visits all 5 stages, each a full (longest) cycle + overhead: same or slightly worse."),
  ("Throughput", "Several instructions overlap; after the pipe fills, one finishes every cycle."),
  ("So", "Pipelining improves throughput, not single-instruction time.")],
 terms=[("latency", "time for one instruction from start to finish"), ("throughput", "instructions finished per unit of time")],
 check="Laundry: one load still takes wash + dry + fold + stash.",
 trap="Saying each instruction runs 5 times faster.")

# ---------------- U4b registers and calls
C[("U4b", 0)] = w(
 ["How many bits name a register in the R-type format?",
  "n bits give 2ⁿ names.",
  "What happens to the 32-bit instruction if each of the three register fields grows by one bit?"],
 [("Field size", "rs, rt, rd are 5 bits each → 2⁵ = **32** registers."),
  ("64 registers", "Would need 6 bits per field: +3 bits in total."),
  ("Count", "6 (op) + 3 × 6 + 5 (shamt) + 6 (funct) = 35 > 32 bits."),
  ("Also", "A bigger register file is slower.")],
 check="6 + 5 + 5 + 5 + 5 + 6 = 32 exactly with 5-bit fields.",
 trap="Saying \"because 32-bit\" without the field argument.")

C[("U4b", 1)] = w(
 ["$a for arguments in, $v for results out.",
  "Values that must survive a jal go in $s; quick scratch values in $t.",
  "Arguments are numbered from 0."],
 [("(a) 3rd argument", "**$a2**."),
  ("(b) Result", "**$v0**."),
  ("(c) Counter surviving jal", "**$s0–$s7** (callee-saved)."),
  ("(d) Used by the next line only", "**$t0–$t9**."),
  ("(e) Return address", "**$ra**.")],
 check="$a0 = 1st, $a1 = 2nd, $a2 = 3rd.",
 trap="$a3 for the 3rd argument.")

C[("U4b", 2)] = w(
 ["Who is allowed to overwrite $t registers?",
  "foo may use $t0 for its own work.",
  "Either protect the value yourself, or put it in a register foo must protect."],
 [("Rule", "$t registers are caller-saved: foo may overwrite $t0."),
  ("So", "**Not safe**."),
  ("Fix 1", "Save $t0 on the stack before jal and reload it after."),
  ("Fix 2", "Keep the 5 in $s0; foo must preserve $s0.")],
 check="If foo happens not to touch $t0 it works by luck, not by contract.",
 trap="Thinking jal itself saves registers.")

C[("U4b", 3)] = w(
 ["Which registers will the procedure change that the caller might need?",
  "The inner jal overwrites $ra. Every $s used must be restored.",
  "Each register is one 4-byte word."],
 [("Save list", "$ra, $s0, $s1."),
  ("Size", "3 × 4 = **12 bytes**."),
  ("Prologue", code("addi $sp, $sp, -12\nsw   $ra, 8($sp)\nsw   $s0, 4($sp)\nsw   $s1, 0($sp)")),
  ("Epilogue", code("lw   $s1, 0($sp)\nlw   $s0, 4($sp)\nlw   $ra, 8($sp)\naddi $sp, $sp, 12\njr   $ra"))],
 check="The stack grows down: subtract first, add back at the end.",
 trap="Forgetting $ra.")

C[("U4b", 4)] = w(
 ["Address = base + offset (bytes).",
  "For an int array, offset = index × 4.",
  "A word address must be a multiple of 4."],
 [("(a)", "2008 − 2000 = 8 → `lw $t3, 8($s0)`."),
  ("(b)", "3 × 4 = 12 → `lw $t0, 12($s0)`."),
  ("(c)", "2000 + 6 = 2006, not a multiple of 4 → **address error**.")],
 check="2006 / 4 = 501.5.",
 trap="Using offset 3 for A[3].")

C[("U4b", 5)] = w(
 ["3x = 2x + x, and 2x is a left shift by 1.",
  "Argument in $a0, result in $v0, return with jr $ra.",
  "Does this function call anyone or use $s registers?"],
 [("2x", code("triple: sll $t0, $a0, 1")),
  ("+ x", code("        add $v0, $t0, $a0")),
  ("Return", code("        jr  $ra")),
  ("Stack?", "None needed: it calls nobody and uses only $a0, $t0, $v0.")],
 check="x = 7 → $v0 = 21.",
 trap="Writing the result into $a0.")

# ---------------- Z1
C[("Z1", 0)] = w(
 ["The cook does the work. Where does the cook work, and where do ingredients come from?",
  "The recipe lists the steps; the finger shows which step is next.",
  "Match: CPU, memory, registers, program, PC."],
 [("Cook", "**CPU**: does the work."),
  ("Fridge", "**Memory**: big storage, a walk away."),
  ("Counter", "**Registers**: small, right where the work happens."),
  ("Recipe", "**Program**, stored in memory."),
  ("Finger", "**PC**: points at the next instruction.")],
 check="The cook only works on the counter, just as the CPU only computes on registers.",
 trap="Matching the fridge with registers.")

C[("Z1", 1)] = w(
 ["How many bytes is one instruction?",
  "A normal (non-jump) instruction moves the PC to the next instruction.",
  "Add that size to the PC."],
 [("Size", "4 bytes per instruction."),
  ("Rule", "PC = PC + 4."),
  ("Answer", "4 + 4 = **8**.")],
 check="Instructions sit at 0, 4, 8, 12: after 4 comes 8.",
 trap="Answering 5.")

C[("Z1", 2)] = w(
 ["Compare memory and registers on size and speed.",
  "Where can the CPU actually do arithmetic?",
  "What does that mean for data that lives in memory?"],
 [("Memory", "Big but slow to reach."),
  ("Registers", "Only 32, but instant: inside the CPU."),
  ("Rule", "MIPS calculates only on registers."),
  ("So", "Load from memory into registers, compute, store back if it must be kept.")],
 check="That is why lw and sw exist.",
 trap="Saying registers store more.")

C[("Z1", 3)] = w(
 ["Trace the three lines one at a time.",
  "Lines 1 and 2 put numbers into boxes.",
  "Line 3 combines them."],
 [("Line 1", "$t0 = 5."),
  ("Line 2", "$t1 = 7."),
  ("Line 3", "`add $t2, $t0, $t1` → **$t2 = 12**.")],
 check="5 + 7 = 12, stored in the first register named: $t2.",
 trap="Saying $t0 holds 12.")

# ---------------- Z2
C[("Z2", 0)] = w(
 ["Each bit doubles the number of patterns.",
  "n bits give 2ⁿ patterns.",
  "Work out 2⁸ and 2⁵."],
 [("8 bits", "2⁸ = **256** (0 to 255)."),
  ("5 bits", "2⁵ = **32**."),
  ("Link", "A register is named with 5 bits, so MIPS has 32 registers.")],
 check="2⁵ = 2 × 2 × 2 × 2 × 2 = 32.",
 trap="Answering 255 (the largest value, not the count).")

C[("Z2", 1)] = w(
 ["Binary place values from the right: 1, 2, 4, 8.",
  "Hex: first digit × 16 + second digit.",
  "A = 10 in hex."],
 [("1101", "8 + 4 + 0 + 1 = **13**."),
  ("0x2A", "2 × 16 + 10 = **42**.")],
 check="13 = 8 + 4 + 1; 42 = 32 + 10.",
 trap="Reading A as 1 or 11.")

C[("Z2", 2)] = w(
 ["A word is 4 bytes.",
  "Each next word starts 4 bytes later.",
  "Add 4, then 4 again."],
 [("Next", "1000 + 4 = **1004**."),
  ("After that", "1004 + 4 = **1008**.")],
 check="Both are multiples of 4.",
 trap="1001 and 1002.")

C[("Z2", 3)] = w(
 ["Where may a word start?",
  "Words start at multiples of 4.",
  "Divide 2006 by 4."],
 [("Rule", "Word addresses are multiples of 4."),
  ("Test", "2006 / 4 = 501.5."),
  ("Answer", "**No**: misaligned, a load there gives an address error.")],
 check="The nearest word starts are 2004 and 2008.",
 trap="\"Yes, any even address\".")

C[("Z2", 4)] = w(
 ["How many bits in one word?",
  "Multiply by 3.",
  "For bytes, divide the bits by 8."],
 [("One word", "32 bits."),
  ("Three words", "3 × 32 = **96 bits**."),
  ("In bytes", "96 / 8 = 12 bytes.")],
 check="1 word = 4 bytes; 3 words = 12 bytes = 96 bits.",
 trap="Answering 12 bits.")

# ---------------- Z3
C[("Z3", 0)] = w(
 ["$s registers are for values you keep; $t for quick scratch work.",
  "One register always holds 0.",
  "Match each use."],
 [("(a) total", "A kept variable → **$s0**."),
  ("(b) half-finished result", "Used once → **$t0**."),
  ("(c) constant 0", "**$zero**.")],
 check="Variables in $s survive function calls; temporaries in $t may not.",
 trap="Using $t for a long-lived variable.")

C[("Z3", 1)] = w(
 ["$t0–$t7 are registers 8–15.",
  "$s0–$s7 are registers 16–23.",
  "The digit after the letter is not the register number."],
 [("$t0", "Register **8**."),
  ("$16", "First of the $s group → **$s0**.")],
 check="$t7 = 15, $s0 = 16: the groups are next to each other.",
 trap="Saying $t0 is register 0.")

C[("Z3", 2)] = w(
 ["How many bits name a register inside an instruction?",
  "n bits name 2ⁿ registers.",
  "What would 64 registers cost in instruction bits?"],
 [("Field", "5 bits → 2⁵ = **32**."),
  ("64 registers", "6 bits per field × 3 fields: does not fit well in 32 bits."),
  ("Speed", "A bigger register file is also slower.")],
 check="Same reasoning as lesson U4b.",
 trap="\"Because the computer is 32-bit\" with no field argument.")

C[("Z3", 3)] = w(
 ["$zero is wired to the value 0.",
  "What happens to a write into it?",
  "Read it back."],
 [("Rule", "Writes to $zero are ignored."),
  ("Answer", "$zero still holds **0**.")],
 check="That is why $zero can always be used as the number 0.",
 trap="Answering 5.")

C[("Z3", 4)] = w(
 ["Names and numbers are two ways of writing the same register.",
  "$t0 is register 8.",
  "So what number is $t1?"],
 [("$t0 vs $8", "**Same box**."),
  ("$t1", "Register **9**, not 1."),
  ("Why", "The digit after the letter is only an index inside its group.")],
 check="Register 1 is $at, reserved for the assembler.",
 trap="Thinking $t1 = $1.")

# ---------------- Z4
C[("Z4", 0)] = w(
 ["One MIPS instruction does one operation.",
  "g + h first, into a temporary register.",
  "Then subtract i, putting the result in f."],
 [("g + h", code("add $t0, $s1, $s2")),
  ("− i", code("sub $s0, $t0, $s3"))],
 check="g = 5, h = 3, i = 2 → 8 → 6.",
 trap="Trying one instruction with three sources.")

C[("Z4", 1)] = w(
 ["Adding a constant uses a different instruction from adding two registers.",
  "The i in addi means the number is inside the instruction.",
  "Destination first."],
 [("Pick the instruction", "A constant is added with addi; the 100 is written inside the instruction."),
  ("Code", code("addi $s0, $s1, 100"))],
 check="g = 5 → f = 105.",
 trap="`add $s0, $s1, 100`.")

C[("Z4", 2)] = w(
 ["Is there a subi instruction?",
  "Subtracting 8 is adding −8.",
  "Use addi with a negative constant."],
 [("No subi", "MIPS has no subtract-immediate, so add the negative number instead: g − 8 = g + (−8)."),
  ("Code", code("addi $s0, $s1, -8"))],
 check="g = 20 → f = 12.",
 trap="`subi $s0, $s1, 8`.")

C[("Z4", 3)] = w(
 ["Two brackets: two half-results.",
  "Put g + h in $t0 and i − j in $t1.",
  "One more add combines them into f."],
 [("g + h", code("add $t0, $s1, $s2")),
  ("i − j", code("sub $t1, $s3, $s4")),
  ("f", code("add $s0, $t0, $t1"))],
 check="g = 1, h = 2, i = 7, j = 3 → 3 + 4 = 7.",
 trap="sub $t1, $s4, $s3 (j − i).")

C[("Z4", 4)] = w(
 ["Which register does an instruction write?",
  "The first register named is the destination.",
  "Sources are only read."],
 [("Destination", "$s0 changes."),
  ("Sources", "$s1 and $s2: **nothing happens** to them.")],
 check="Run it in the runner: $s1 and $s2 keep their values.",
 trap="Thinking the sources are \"used up\".")

C[("Z4", 5)] = w(
 ["Which register does a MIPS line write: the first or the last?",
  "Read the buggy line in that order.",
  "Write f first, then g, then h."],
 [("Read the bug", "`sub $s1, $s2, $s0` computes $s1 = $s2 − $s0: it overwrites g."),
  ("Fix", code("sub $s0, $s1, $s2"))],
 check="g = 9, h = 4 → f = 5 and g is unchanged.",
 trap="Swapping only the last two registers.")

# ---------------- Z6
C[("Z6", 0)] = w(
 ["Branch around the body on the **opposite** condition.",
  "The opposite of != is ==.",
  "Which instruction branches when two registers are equal?"],
 [("Opposite", "Skip the body when a == b."),
  ("Code", code("      beq  $s0, $s1, skip\n      add  $s2, $zero, $zero  # c = 0\nskip: nop"))],
 check="a = b → c unchanged; a ≠ b → c = 0.",
 trap="Using bne.")

C[("Z6", 1)] = w(
 ["Jump to the else-part when the condition is false: a ≠ b.",
  "After the then-part, jump over the else-part.",
  "Use addi with $zero to put a constant in c."],
 [("Test", code("      bne  $s0, $s1, else_part")),
  ("Then", code("      addi $s2, $zero, 1\n      j    end")),
  ("Else", code("else_part: addi $s2, $zero, 2\nend:  nop"))],
 check="a = b → c = 1; a ≠ b → c = 2.",
 trap="Forgetting `j end`, which makes c always 2.")

C[("Z6", 2)] = w(
 ["MIPS has no \"branch if less\": first make a 0/1 flag with slt.",
  "slt $t0, a, b gives 1 when a < b.",
  "Skip the body when the flag is 0."],
 [("Flag", code("      slt  $t0, $s0, $s1")),
  ("Skip if false", code("      beq  $t0, $zero, skip")),
  ("Body", code("      addi $s2, $zero, 7\nskip: nop"))],
 check="a = 1, b = 2 → $t0 = 1 → c = 7.",
 trap="`blt` without saying it is a pseudo-instruction.")

C[("Z6", 3)] = w(
 ["Follow i from its start value until the exit test is true.",
  "Count how many values of i enter the body.",
  "Add those values for $t1."],
 [("Values in the body", "i = 1, 2, 3, 4, 5."),
  ("Count", "**5 times**."),
  ("Sum", "1 + 2 + 3 + 4 + 5 = **15**.")],
 check="At i = 6 the beq leaves before the add.",
 trap="Counting 6 iterations.")

C[("Z6", 4)] = w(
 ["Without a jump, the PC simply goes to the next line.",
  "What is the next line after the then-part?",
  "What does it do to c?"],
 [("Fall-through", "After the then-part, the PC continues into the else-part."),
  ("Effect", "c is set to 2 even when a == b.")],
 check="Try it in the runner with a = b: c ends as 2.",
 trap="Thinking labels stop execution.")

# ---------------- Z7
C[("Z7", 0)] = w(
 ["Arguments: $a0, $a1, … (counting from 0).",
  "Result: $v0. Way back: $ra.",
  "Surviving a call: the callee-saved group."],
 [("(a) 2nd argument", "**$a1**."),
  ("(b) Result", "**$v0**."),
  ("(c) Way back", "**$ra**."),
  ("(d) Survives a call", "An **$s** register.")],
 check="$a0 is the 1st argument, so $a1 is the 2nd.",
 trap="$a2 for the 2nd argument.")

C[("Z7", 1)] = w(
 ["Who may overwrite $t registers?",
  "foo is allowed to use $t0.",
  "How can the caller keep the 5 safe?"],
 [("Rule", "$t registers are caller-saved: foo may overwrite $t0."),
  ("Answer", "**Not safe**."),
  ("Fix", "Save $t0 on the stack around the call, or keep 5 in an $s register.")],
 check="An $s register must come back unchanged from foo.",
 trap="Thinking jal protects registers.")

C[("Z7", 2)] = w(
 ["2x is a left shift by 1.",
  "Put the result straight into $v0.",
  "Return with jr $ra."],
 [("Body", code("double: sll $v0, $a0, 1")),
  ("Return", code("        jr  $ra")),
  ("Stack?", "None: it calls nobody and uses no $s registers.")],
 check="x = 21 → $v0 = 42.",
 trap="Forgetting jr $ra.")

C[("Z7", 3)] = w(
 ["What will the inner jal overwrite?",
  "Which registers must look unchanged to the caller?",
  "Count the words and multiply by 4."],
 [("Save list", "$ra, $s0, $s1."),
  ("Size", "3 × 4 = **12 bytes**."),
  ("Order", "addi $sp, $sp, −12 and three sw at the start; three lw and addi $sp, $sp, 12 before jr $ra.")],
 check="The stack pointer is back where it started at the end.",
 trap="Saving only $s0 and $s1.")

C[("Z7", 4)] = w(
 ["What does jal write into $ra?",
  "A function that calls another runs jal itself.",
  "What happens to its own return address?"],
 [("jal", "Always writes its return address into $ra."),
  ("Inner call", "Replaces the function's own return address."),
  ("So", "Without saving $ra on the stack first, the function cannot get back to its caller.")],
 check="A leaf function (calls nobody) does not need to save $ra.",
 trap="Thinking jr $ra still finds the original caller.")
