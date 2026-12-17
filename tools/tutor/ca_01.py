from h import w, code, table
C = {}
W = {"ca": C}

# ---------------- I1 foundations
C[("I1", 0)] = w(
 ["Think of the processor as two parts: one that does the work on data, and one that tells it what to do.",
  "Outside the processor, something must keep the program and data, and something must connect the computer to people.",
  "That gives five blocks: two inside the processor, one for storage, and two for talking to the outside world."],
 [("Split the processor", "The **datapath** does the operations on data (add, compare, move). The **control** sends the signals that decide which operation happens each cycle."),
  ("Add storage", "**Memory** holds both the program and its data."),
  ("Add the connections", "**Input** brings data in (keyboard, mouse); **output** shows results (display, printer)."),
  ("List them", "Datapath, control, memory, input, output.")],
 terms=[("datapath", "the part of the processor that operates on data"), ("control", "the part that decides what the datapath, memory and I/O do")],
 check="Count: 2 inside the processor + memory + input + output = 5.",
 trap="Listing \"CPU\" as one block: the CPU is datapath + control together.")

C[("I1", 1)] = w(
 ["Follow a program from the language a person writes to the bits the processor runs.",
  "One tool translates mnemonics like `add` and `lw` into binary; another glues separate compiled files together.",
  "The chain is compiler → assembler → linker → loader. Pick the two the question describes."],
 [("Place assembly in the chain", "C is compiled into assembly; assembly still has to become binary machine code."),
  ("Translate", "The **assembler** turns assembly (`add`, `lw`) into machine code, one source file at a time, leaving references to other files open."),
  ("Join", "The **linker** fills in those references and joins the object files and libraries into one executable program.")],
 terms=[("object file", "machine code for one source file, not yet joined with the others")],
 check="Assembler: one file, text → binary. Linker: many files → one program.",
 trap="Saying the compiler produces machine code: in this course's model it produces assembly.")

C[("I1", 2)] = w(
 ["Each level is built out of the level below it. Start from what the user sees.",
  "The lowest level is physical: the tiny switches on the chip.",
  "Between them: the program's text, the instruction set it runs on, and the logic circuits that implement it."],
 [("Top", "The **application** is what the user sees, written in a high-level language."),
  ("Next", "It is compiled to **assembly language**, a readable form of the machine's instructions."),
  ("Next", "Assembly uses the **ISA**, the set of instructions the hardware promises to execute."),
  ("Next", "The ISA is built from **Boolean logic** circuits (gates)."),
  ("Bottom", "Gates are built from **transistors**.")],
 terms=[("ISA (instruction set architecture)", "the list of instructions a processor can run, and how they are encoded")],
 check="Application → assembly → ISA → Boolean logic → transistors: each one hides the details of the next.",
 trap="Putting the ISA above assembly: assembly is just a readable way of writing ISA instructions.")

# ---------------- I2
C[("I2", 0)] = w(
 ["Ask: where does a program live while the computer runs it?",
  "Compare a program with the numbers it works on. Are they stored differently?",
  "The idea is that instructions are just numbers in the same memory as data."],
 [("State the idea", "Instructions and data are stored **in the same memory**, both as binary numbers."),
  ("See the consequence", "To run a different program you load different bytes into memory: no rewiring."),
  ("Why it matters", "Compilers, loaders and operating systems all treat programs as data they can create and move.")],
 check="If you can copy a program file like any other file, that is the stored-program idea at work.",
 trap="Describing separate memories for instructions and data: that is the Harvard architecture.")

C[("I2", 1)] = w(
 ["The processor repeats one loop forever. What must happen first before it can do anything?",
  "After getting the instruction it must find out what it means and what it needs.",
  "Get it, understand it, get its inputs, do it, save the result, move on."],
 [("Fetch", "Read the instruction at the address in the program counter (PC)."),
  ("Decode", "Work out what the instruction is and which operands it needs."),
  ("Fetch operands", "Read the operand values (in MIPS: from registers)."),
  ("Execute", "Do the operation (add, compare, compute an address)."),
  ("Store the result", "Write the result to a register or memory, update the PC, and repeat.")],
 terms=[("program counter (PC)", "the register holding the address of the next instruction")],
 check="In the MIPS datapath the same steps appear as IF, ID, EX, MEM, WB.",
 trap="Leaving out the PC update: without it the processor would run the same instruction forever.")

C[("I2", 2)] = w(
 ["Compare how long it takes to read a register with how long it takes to read main memory.",
  "Then think about what fits in a 32-bit instruction: register numbers are 5 bits each; memory addresses are 32 bits.",
  "Fast storage + simple instructions = only load and store touch memory."],
 [("Speed", "A register is read in a fraction of a cycle; main memory takes many cycles. Working on registers is much faster."),
  ("Instruction size", "A 32-bit instruction can name three registers (3 × 5 bits) but not three memory addresses."),
  ("Load-store model", "So arithmetic only uses registers, and only `lw`/`sw` move data between memory and registers.")],
 terms=[("register", "a tiny, very fast storage cell inside the processor; MIPS has 32")],
 check="Every MIPS arithmetic instruction (add, sub, and, or…) names only registers or a constant, never a memory address.",
 trap="Thinking registers are a separate memory chip: they are inside the processor.")

# ---------------- N1
C[("N1", 0)] = w(
 ["Each bit can be 0 or 1. How many different patterns do 1 bit, 2 bits, 3 bits give?",
  "n bits give 2ⁿ patterns. You need at least one pattern per student.",
  "Find the smallest power of 2 that is 50 or more."],
 [("Patterns per bit count", "1 bit: 2, 2 bits: 4, 3 bits: 8; each extra bit doubles the count, so n bits give 2ⁿ."),
  ("Try 5 bits", "2⁵ = 32. That is fewer than 50, so 18 students would have no code."),
  ("Try 6 bits", "2⁶ = 64 ≥ 50. Enough (14 codes left over)."),
  ("Answer", "**6 bits**.")],
 check="log₂ 50 ≈ 5.64; rounding up gives 6.",
 trap="Answering 5 bits (only 32 codes) or dividing 50 by 8.")

C[("N1", 1)] = w(
 ["Every extra bit doubles the number of patterns.",
  "So 12 bits give 2 multiplied by itself 12 times.",
  "Use 2¹⁰ = 1024 as a stepping stone."],
 [("Write the rule", "n bits give 2ⁿ patterns, so 12 bits give 2¹²."),
  ("Split the power", "2¹² = 2¹⁰ × 2² = 1024 × 4."),
  ("Multiply", "1024 × 4 = **4096**.")],
 check="As unsigned numbers these are 0 … 4095: the largest is one less than the count.",
 trap="Giving 4095, the largest value, instead of the number of values.")

C[("N1", 2)] = w(
 ["Words = total bytes ÷ bytes per word.",
  "Write 4 as a power of two.",
  "Dividing powers of 2 means subtracting exponents."],
 [("Set up", "Number of words = 2¹⁶ bytes ÷ 4 bytes per word."),
  ("Write 4 as a power of 2", "4 = 2²."),
  ("Divide", "2¹⁶ / 2² = 2¹⁶⁻² = 2¹⁴."),
  ("Evaluate", "2¹⁴ = 16 384 words.")],
 check="16 384 × 4 = 65 536 = 2¹⁶ bytes.",
 trap="Multiplying instead of dividing (2¹⁸).")

# ---------------- N2
C[("N2", 0)] = w(
 ["In any base, each digit is multiplied by the base raised to its position: …, base², base¹, base⁰ . base⁻¹, base⁻²…",
  "Write the place values for each number first (for base 8: 64, 8, 1, 1/8). For hex, A = 10.",
  "Multiply each digit by its place value and add."],
 [("Place values", table(["Base", "Places"], [["8", "64, 8, 1 . 1/8"], ["16", "16, 1 . 1/16"], ["5", "25, 5, 1 . 1/5, 1/25"]])),
  ("572.6₈", "5·64 + 7·8 + 2·1 + 6/8 = 320 + 56 + 2 + 0.75 = **378.75**."),
  ("2A.8₁₆", "2·16 + 10·1 + 8/16 = 32 + 10 + 0.5 = **42.5**."),
  ("341.24₅", "3·25 + 4·5 + 1 + 2/5 + 4/25 = 75 + 20 + 1 + 0.4 + 0.16 = **96.56**.")],
 terms=[("place value", "what one unit of a digit is worth in that position")],
 check="Each digit must be smaller than its base: 572.6 only uses digits up to 7 (fine for base 8); 341.24 only up to 4 (fine for base 5).",
 trap="Using 1/10 for the first fractional place in a base other than 10.")

C[("N2", 1)] = w(
 ["Do the whole part and the fraction part separately.",
  "Whole part: write it as a sum of powers of 2 (64, 32, 16, 8, 4, 2, 1). Fraction: multiply by 2 again and again.",
  "In the fraction method, the whole-number part of each product is the next bit; keep only the fraction for the next round."],
 [("58: largest power", "The largest power of 2 not above 58 is 32. 58 − 32 = 26."),
  ("Keep going", "26 − 16 = 10, 10 − 8 = 2, 2 − 2 = 0. Used: 32, 16, 8, 2."),
  ("Write the bits", "Places 32 16 8 4 2 1 → 1 1 1 0 1 0, so 58 = **111010₂**."),
  ("0.625", "0.625 × 2 = 1.25 → bit 1 (keep 0.25); 0.25 × 2 = 0.5 → bit 0; 0.5 × 2 = 1.0 → bit 1 (nothing left)."),
  ("Read the fraction bits top to bottom", "**0.101₂**.")],
 check="0.101₂ = 1/2 + 1/8 = 0.625, and 32 + 16 + 8 + 2 = 58.",
 trap="Reading the fraction bits bottom to top: for fractions the first bit you get is the first after the point.")

C[("N2", 2)] = w(
 ["Divide by the new base again and again; each remainder is one digit.",
  "Keep dividing the quotient until it reaches 0.",
  "Read the remainders from the last one to the first."],
 [("Divide 100 by 5", "100 = 5 × 20 + **0**."),
  ("Divide 20 by 5", "20 = 5 × 4 + **0**."),
  ("Divide 4 by 5", "4 = 5 × 0 + **4**. The quotient is 0, so stop."),
  ("Read upward", "Remainders from the last: 4, 0, 0 → **400₅**.")],
 check="4·25 + 0·5 + 0 = 100.",
 trap="Reading the remainders top-down (004).")

C[("N2", 3)] = w(
 ["Use the fraction method: multiply by 2; the whole part is the next bit; keep only the fraction.",
  "Write down each fraction you get. Watch for one you have already seen.",
  "A fraction stops in binary only if its denominator is a power of 2. What is 0.1 as a fraction?"],
 [("Round 1–3", "0.1 × 2 = 0.2 → 0; 0.4 → 0; 0.8 → 0."),
  ("Round 4", "0.8 × 2 = 1.6 → bit 1, keep 0.6."),
  ("Round 5", "0.6 × 2 = 1.2 → bit 1, keep 0.2."),
  ("Round 6", "0.2 × 2 = 0.4 → bit 0. Six bits: **0.000110₂**."),
  ("Spot the repeat", "0.2 appeared before (after round 1), so the bits 0011 repeat forever."),
  ("Why", "0.1 = 1/10, and 10 = 2 × 5. The factor 5 is not a power of 2, so the binary expansion never ends.")],
 check="0.000110₂ = 1/16 + 1/32 = 0.09375, close to 0.1 but not equal, as expected for a cut-off.",
 trap="Expecting 0.1 to be stored exactly in a float: it cannot be.")

# ---------------- N3
C[("N3", 0)] = w(
 ["8 = 2³, so one octal digit is exactly 3 bits.",
  "Replace each octal digit by its 3-bit pattern, keeping the point where it is.",
  "Remove zeros only at the far left and far right of the result."],
 [("Translate each digit", table(["Octal", "Bits"], [["2", "010"], ["7", "111"], ["3", "011"], ["1", "001"], [".", "."], ["5", "101"], ["6", "110"]])),
  ("Join", "010 111 011 001 . 101 110"),
  ("Tidy the ends", "Drop the leading 0 and the trailing 0: **10111011001.10111₂**.")],
 check="Group the answer back into threes from the point and you get 2731.56 again.",
 trap="Dropping zeros inside the number (011 written as 11 in the middle).")

C[("N3", 1)] = w(
 ["16 = 2⁴, so one hex digit is exactly 4 bits.",
  "Replace each hex digit by 4 bits (D = 13, B = 11).",
  "Remove zeros only at the far ends."],
 [("Translate", table(["Hex", "Bits"], [["5", "0101"], ["D", "1101"], ["9", "1001"], [".", "."], ["B", "1011"], ["8", "1000"]])),
  ("Join", "0101 1101 1001 . 1011 1000"),
  ("Tidy", "**10111011001.10111₂**.")],
 check="This is the same pattern as the previous exercise, so 2731.56₈ = 5D9.B8₁₆.",
 trap="Writing D as 1011 (that is B). D = 13 = 8 + 4 + 1 = 1101.")

C[("N3", 2)] = w(
 ["Do not go through decimal: go through binary.",
  "Hex → 4-bit groups. Then regroup the same bits into 3-bit groups.",
  "Regroup starting **from the right** (from the binary point)."],
 [("Hex to binary", "3 → 0011, F → 1111, 7 → 0111: 0011 1111 0111."),
  ("Remove leading zeros", "1111110111."),
  ("Group in threes from the right", "1 | 111 | 110 | 111."),
  ("Read octal", "1, 7, 6, 7 → **1767₈**.")],
 check="1767₈ = 512 + 448 + 48 + 7 = 1015, and 0x3F7 = 3·256 + 15·16 + 7 = 1015.",
 trap="Grouping in threes from the left.")

# ---------------- N4
C[("N4", 0)] = w(
 ["In sign-and-magnitude the first bit is only a sign: 0 = +, 1 = −.",
  "The other 7 bits are an ordinary binary number: the size.",
  "Convert the 7 size bits with place values 64, 32, 16, 8, 4, 2, 1."],
 [("Split 00110100", "Sign 0 (+), size 0110100."),
  ("Convert", "0110100 = 32 + 16 + 4 = 52 → **+52**."),
  ("Split 10010011", "Sign 1 (−), size 0010011."),
  ("Convert", "0010011 = 16 + 2 + 1 = 19 → **−19**.")],
 terms=[("sign-and-magnitude", "first bit = sign, the rest = size, like writing + or − in front of a number")],
 check="Flip only the sign bit of 10010011 and you get 00010011 = +19.",
 trap="Giving the sign bit the weight −128: that is two's complement, not sign-and-magnitude.")

C[("N4", 1)] = w(
 ["Start from +80 in 8-bit binary.",
  "In 1s complement, a negative number is the positive number with every bit flipped.",
  "Use places 128, 64, 32, 16, 8, 4, 2, 1 for +80."],
 [("+80", "80 = 64 + 16 → 0101 0000."),
  ("Flip every bit", "0101 0000 → **1010 1111**.")],
 check="Flip back and you get 80 again; the leading 1 shows it is negative.",
 trap="Adding 1 after flipping: that would be two's complement.")

C[("N4", 2)] = w(
 ["One bit is spent on the sign. How many are left for the size?",
  "With k bits, the largest unsigned size is 2ᵏ − 1.",
  "Either sign can go with any size."],
 [("Count size bits", "n − 1 bits are left for the magnitude."),
  ("Largest size", "2ⁿ⁻¹ − 1."),
  ("Range", "−(2ⁿ⁻¹ − 1) to +(2ⁿ⁻¹ − 1). For 8 bits: −127 … +127."),
  ("Note the two zeros", "0000 0000 (+0) and 1000 0000 (−0): that is why the range is symmetric.")],
 check="8 bits give 256 patterns: 127 + 127 + two zeros = 256.",
 trap="Giving −128 as the smallest value: that is two's complement.")

C[("N4", 3)] = w(
 ["Write −3 and −7 in 4-bit 1s complement (flip +3 and +7).",
  "Add normally. If a carry falls off the left, add it back at the right.",
  "Overflow: two negatives that give a positive (or the reverse)."],
 [("−3", "+3 = 0011 → flip → 1100."),
  ("−7", "+7 = 0111 → flip → 1000."),
  ("Add", "1100 + 1000 = 1 0100 (a carry fell off)."),
  ("End-around carry", "0100 + 1 = 0101 = +5."),
  ("Overflow?", "Two negatives gave a positive. The true answer −10 is outside −7 … +7, so it **overflows**.")],
 terms=[("end-around carry", "in 1s complement, a carry out of the top bit is added back to the bottom bit")],
 check="The 4-bit 1s-complement range is −7 … +7; −10 does not fit.",
 trap="Trusting the 4-bit result +5 without checking the signs.")

# ---------------- N5
C[("N5", 0)] = w(
 ["Start from +80 in 8 bits.",
  "Two's complement of a negative number: flip every bit, then add 1.",
  "Check by giving the top bit weight −128."],
 [("+80", "80 = 64 + 16 → 0101 0000."),
  ("Flip", "1010 1111."),
  ("Add 1", "1010 1111 + 1 = **1011 0000**.")],
 check="−128 + 32 + 16 = −80.",
 trap="Stopping after the flip: that is 1s complement.")

C[("N5", 1)] = w(
 ["In two's complement the leftmost bit is worth −128 (for 8 bits); the rest are positive.",
  "Write the place values −128, 64, 32, 16, 8, 4, 2, 1 under the bits.",
  "Add the values where there is a 1."],
 [("Place values", table(["Bit", "1", "1", "1", "0", "1", "1", "0", "0"], [["Value", "−128", "64", "32", "16", "8", "4", "2", "1"]])),
  ("Add the 1s", "−128 + 64 + 32 + 8 + 4 = **−20**."),
  ("Second way", "Negate to find the size: flip 0001 0011, add 1 → 0001 0100 = 20. So the number is −20.")],
 check="Both methods give −20.",
 trap="Reading it as unsigned (236) or as sign-and-magnitude (−108).")

C[("N5", 2)] = w(
 ["Smallest: only the sign bit is 1. Largest: all bits except the sign bit are 1.",
  "The sign bit is worth −2ⁿ⁻¹.",
  "Put n = 16."],
 [("Rule", "n-bit two's complement: −2ⁿ⁻¹ … 2ⁿ⁻¹ − 1."),
  ("n = 16", "2¹⁵ = 32 768, so **−32 768 … 32 767**."),
  ("Why one extra negative", "There is only one zero, and it uses a positive-looking pattern, so the negatives get one more value.")],
 check="2¹⁶ = 65 536 = 32 768 negatives + 0 + 32 767 positives.",
 trap="Writing ±32 767 (that is sign-and-magnitude).")

C[("N5", 3)] = w(
 ["Negating with a binary point works like with whole numbers: flip, then add 1.",
  "\"Add 1\" means 1 in the **last** bit position, which here is 0.01.",
  "Check by converting both numbers to decimal."],
 [("Flip every bit", "0101.01 → 1010.10."),
  ("Add 1 in the last place", "1010.10 + 0.01 = **1010.11**."),
  ("Check", "0101.01 = 4 + 1 + 0.25 = 5.25; 1010.11 = −8 + 2 + 0.5 + 0.25 = −5.25.")],
 check="The two values are opposites: 5.25 and −5.25.",
 trap="Adding 1 to the units place (giving 1011.10).")

# ---------------- N6
C[("N6", 0)] = w(
 ["Write the four numbers in 4-bit two's complement (range −8 … 7).",
  "Add, and drop any carry out of the 4th bit.",
  "Overflow: two inputs of the same sign give a result of the other sign."],
 [("5 + 6", "0101 + 0110 = 1011."),
  ("Read it", "1011 = −8 + 2 + 1 = −5. Two positives gave a negative: **overflow** (11 > 7)."),
  ("−7 and −3", "+7 = 0111 → 1001; +3 = 0011 → 1101."),
  ("Add", "1001 + 1101 = 1 0110 → drop the carry → 0110 = +6."),
  ("Read it", "Two negatives gave a positive: **overflow** (−10 < −8).")],
 check="Both true answers (11 and −10) lie outside −8 … 7, so both overflow.",
 trap="Using the carry out of the top bit as the overflow test.")

C[("N6", 1)] = w(
 ["Subtraction = add the two's complement of the second number.",
  "Make −7 in 4 bits: flip 0111, add 1.",
  "Then add and read the result with the top bit worth −8."],
 [("−7", "0111 → flip 1000 → +1 → 1001."),
  ("Add", "0100 + 1001 = 1101."),
  ("Read", "1101 = −8 + 4 + 1 = **−3**."),
  ("Overflow?", "The inputs have different signs, so overflow is impossible.")],
 check="4 − 7 = −3.",
 trap="Subtracting bit by bit with borrows instead of adding the complement (it works, but it is not what the hardware does).")

C[("N6", 2)] = w(
 ["Try an example: 7 + (−8) in 4 bits. Where does the answer land compared with 7 and −8?",
  "Adding a negative to a positive moves you toward zero.",
  "If both inputs fit in the range, can a number between them fail to fit?"],
 [("Picture it", "A positive plus a negative lands **between** the two numbers."),
  ("Use the range", "Both inputs are inside the range, so anything between them is inside the range too."),
  ("Conclude", "**No**, it can never overflow. That is why hardware only checks when the inputs have the same sign.")],
 check="Extreme case in 4 bits: 7 + (−8) = −1, comfortably in range.",
 trap="Thinking a carry out of the top means overflow here.")

# ---------------- N7
C[("N7", 0)] = w(
 ["Normalised here means 0.1xxx × 2^e: the first bit after the point is 1.",
  "Count how many places the point must move to sit just before the first 1.",
  "Moving the point left by k places adds k to the exponent."],
 [("Find the first 1", "In 101011.0110 the first 1 is the leftmost digit."),
  ("Move the point", "To get 0.1010110110 the point moves **6** places left."),
  ("Fix the exponent", "−4 + 6 = 2."),
  ("Write it", "**0.1010110110 × 2²**.")],
 check="Moving left makes the mantissa smaller, so the exponent must grow to keep the value.",
 trap="Subtracting 6 from the exponent.")

C[("N7", 1)] = w(
 ["Three steps: convert 5.75 to binary, normalise it to 0.1xxx × 2^e, fill the fields.",
  "5.75 = 4 + 1 + 0.5 + 0.25.",
  "The exponent field is 4-bit two's complement; the mantissa field holds the bits after \"0.\"."],
 [("To binary", "5.75 = 4 + 1 + 0.5 + 0.25 = 101.11₂."),
  ("Normalise", "101.11 = 0.10111 × 2³ (point moved 3 places left)."),
  ("Sign field", "Positive → 0."),
  ("Mantissa field", "The bits after the point: 10111."),
  ("Exponent field", "3 in 4-bit two's complement: 0011."),
  ("Assemble", "**0 10111 0011**.")],
 check="0.10111₂ = 0.71875; × 2³ = 5.75.",
 trap="Using a biased exponent (as in IEEE 754) when the question asks for two's complement.")

C[("N7", 2)] = w(
 ["Fixed point is ordinary two's complement with the point at a fixed place.",
  "The leading 1 tells you it is negative. Negate it to find its size.",
  "Negating = flip all bits, add 1 in the last place (0.01)."],
 [("Sign", "Leading bit 1 → negative."),
  ("Flip", "111110.11 → 000001.00."),
  ("Add 0.01", "000001.01 = 1.25."),
  ("Answer", "**−1.25**.")],
 check="Directly: −32 + 16 + 8 + 4 + 2 + 0.5 + 0.25 = −1.25.",
 trap="Adding 1 to the units place instead of the last fractional place.")

# ---------------- N8
C[("N8", 0)] = w(
 ["BCD encodes each **decimal digit** on its own.",
  "Each digit becomes 4 bits (0 = 0000 … 9 = 1001).",
  "Do not convert the whole number to binary."],
 [("86", "8 → 1000, 6 → 0110: **1000 0110**."),
  ("409", "4 → 0100, 0 → 0000, 9 → 1001: **0100 0000 1001**.")],
 terms=[("BCD (binary-coded decimal)", "each decimal digit stored separately in 4 bits")],
 check="The number of 4-bit groups equals the number of decimal digits.",
 trap="Writing 86 = 1010110 (plain binary), which is not BCD.")

C[("N8", 1)] = w(
 ["Split into 4-bit groups from the right.",
  "Each group is one decimal digit, so it must be 0000 … 1001 (0–9).",
  "Check the second number's groups against that limit."],
 [("Split", "0010 | 0101 | 0111."),
  ("Translate", "2, 5, 7 → **257**."),
  ("Check 1100 0011", "1100 = 12, which is not a decimal digit."),
  ("Conclude", "**Not valid** BCD.")],
 check="Only 10 of the 16 four-bit patterns are allowed in BCD.",
 trap="Reading 1100 0011 as plain binary 195 and calling it valid.")

C[("N8", 2)] = w(
 ["Even parity: after adding the parity bit, the total number of 1s must be even.",
  "Count the 1s in each code.",
  "If the count is already even, the parity bit is 0; if odd, it is 1."],
 [("'B' 1000010", "Two 1s, already even → parity bit **0**."),
  ("'C' 1000011", "Three 1s, odd → parity bit **1** (making four).")],
 terms=[("parity bit", "one extra bit that makes the number of 1s even (even parity) or odd (odd parity)")],
 check="With its parity bit, each code has an even number of 1s: B has 2, C has 4.",
 trap="Setting the bit to 1 when the count is already even.")

C[("N8", 3)] = w(
 ["Odd parity: a valid word has an odd number of 1s.",
  "Count the 1s in 1011 0.",
  "Ask: which errors can parity notice, and which slip through?"],
 [("Count", "1 + 0 + 1 + 1 + 0 = 3 ones, an odd number."),
  ("Check result", "It **passes** the odd-parity check."),
  ("Limit", "If two bits flipped, the count stays odd and the error is missed. So passing does not prove it is correct.")],
 check="Parity detects any odd number of flipped bits, never an even number.",
 trap="Saying \"it passes, so it is definitely correct\".")
