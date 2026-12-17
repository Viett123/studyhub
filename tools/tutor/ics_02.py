from h import w, code, table
C = {}
W = {"ics": C}

# ---------------- D1 bases
C[("D1", 0)] = w(
 ["Build up from the smallest unit: 1 bit, then 4, then 8, then a group of bytes.",
  "Which unit gets its own address in a byte-addressable memory?",
  "The name of the memory type tells you."],
 [("Bit", "One on/off value (0 or 1)."),
  ("Nibble", "4 bits."),
  ("Byte", "8 bits = two nibbles (high-order and low-order)."),
  ("Word", "A group of bytes, commonly 16, 32 or 64 bits."),
  ("Smallest addressable unit", "The **byte** (in a word-addressable system, the word).")],
 check="1 byte = 2 nibbles = 8 bits.",
 trap="Saying the bit is addressable.")

C[("D1", 1)] = w(
 ["First convert to binary using powers of 2 (128, 64, 32, 16, 8, 4, 2, 1).",
  "Octal: group the bits in threes from the right. Hex: group in fours from the right.",
  "Pad with zeros on the left to complete the last group."],
 [("Binary", "156 = 128 + 16 + 8 + 4 → **10011100₂**."),
  ("Octal", "010 | 011 | 100 → 2 3 4 → **234₈**."),
  ("Hex", "1001 | 1100 → 9 C → **9C₁₆**.")],
 check="9C = 9 × 16 + 12 = 156. ✓",
 trap="Grouping from the left.")

C[("D1", 2)] = w(
 ["Divide by 5 again and again; each remainder is a digit.",
  "Stop when the quotient reaches 0.",
  "Read the remainders from the last one up."],
 [("213 ÷ 5", "42 r **3**."),
  ("42 ÷ 5", "8 r **2**."),
  ("8 ÷ 5", "1 r **3**."),
  ("1 ÷ 5", "0 r **1**."),
  ("Read up", "**1323₅**.")],
 check="1·125 + 3·25 + 2·5 + 3 = 213. ✓",
 trap="Reading the remainders downwards (3231).")

C[("D1", 3)] = w(
 ["Multiply the fraction by 2. The whole-number part is the next bit.",
  "Keep only the fraction part for the next multiplication.",
  "Stop when the fraction part becomes 0."],
 [("0.6875 × 2", "1.375 → bit **1**, keep 0.375."),
  ("0.375 × 2", "0.75 → bit **0**."),
  ("0.75 × 2", "1.5 → bit **1**, keep 0.5."),
  ("0.5 × 2", "1.0 → bit **1**, done."),
  ("Read top to bottom", "**0.1011₂**.")],
 check="0.5 + 0.125 + 0.0625 = 0.6875. ✓",
 trap="Reading the bits bottom to top.")

C[("D1", 4)] = w(
 ["One hex digit = 4 bits; A = 10.",
  "For decimal, use place values 256, 16, 1.",
  "Multiply each digit by its place value and add."],
 [("Binary", "3 → 0011, A → 1010, 7 → 0111: **0011 1010 0111₂**."),
  ("Decimal", "3·256 + 10·16 + 7 = 768 + 160 + 7 = **935**.")],
 check="935 = 512 + 256 + 128 + 32 + 4 + 2 + 1 matches the bits 11 1010 0111.",
 trap="Using 100 and 10 as place values.")

C[("D1", 5)] = w(
 ["Do the whole part and the fraction separately.",
  "Whole part: place values 64, 32, 16, 8, 4, 2, 1.",
  "Fraction: 0.5, 0.25, 0.125 after the point."],
 [("1011011", "64 + 16 + 8 + 2 + 1 = 91."),
  (".101", "0.5 + 0.125 = 0.625."),
  ("Total", "**91.625**.")],
 check="Seven bits before the point: the first is worth 64.",
 trap="Treating .101 as 0.101 decimal.")

# ---------------- D3 floating point
C[("D3", 0)] = w(
 ["Total sizes: single = 32 bits, double = 64 bits. One sign bit each.",
  "Single: 8-bit exponent. Double: 11-bit exponent. The rest is the significand.",
  "Bias = 2^(exponent bits − 1) − 1."],
 [("Single", "1 sign + 8 exponent + 23 significand = 32; bias 2⁷ − 1 = **127**."),
  ("Double", "1 sign + 11 exponent + 52 significand = 64; bias 2¹⁰ − 1 = **1023**.")],
 check="1 + 8 + 23 = 32 and 1 + 11 + 52 = 64. ✓",
 trap="Giving single precision 24 significand bits (that includes the hidden 1).")

C[("D3", 1)] = w(
 ["Convert 12.25 to binary, then normalise to 1.xxx × 2ᵉ.",
  "Stored exponent = e + 127. The significand field holds the bits after \"1.\".",
  "Write sign | exponent | significand, then group into hex."],
 [("Binary", "12.25 = 8 + 4 + 0.25 = 1100.01₂."),
  ("Normalise", "1.10001 × 2³."),
  ("Fields", "Sign 0; exponent 3 + 127 = 130 = 10000010; significand 10001000…0."),
  ("Bits", "0 10000010 10001000000000000000000."),
  ("Hex", "0100 0001 0100 0100 0000 … = **0x41440000**.")],
 terms=[("bias", "a constant added to the exponent so it can be stored as an unsigned number")],
 check="1.10001₂ = 1.53125; × 8 = 12.25. ✓",
 trap="Storing the leading 1 in the significand.")

C[("D3", 2)] = w(
 ["Convert 0.75 to binary and normalise; the exponent will be negative.",
  "Stored exponent = e + 127.",
  "The sign bit is 1 for a negative number."],
 [("Binary", "0.75 = 0.11₂."),
  ("Normalise", "1.1 × 2⁻¹."),
  ("Fields", "Sign 1; exponent −1 + 127 = 126 = 01111110; significand 1000…0."),
  ("Hex", "1 01111110 1000… = 1011 1111 0100 0000 … = **0xBF400000**.")],
 check="1.1₂ × 2⁻¹ = 1.5 / 2 = 0.75. ✓",
 trap="Storing the exponent as −1 in two's complement.")

C[("D3", 3)] = w(
 ["The Simple Model normalises to 0.1xxx × 2ⁿ (not 1.xxx), with no bias.",
  "Convert 20 to binary, then move the point to just before the first 1.",
  "Fields: 1 sign | 5 exponent | 8 significand."],
 [("Binary", "20 = 10100₂."),
  ("Normalise", "0.10100 × 2⁵."),
  ("Fields", "Sign 0; exponent 5 = 00101; significand 10100000 (pad to 8 bits)."),
  ("Result", "**0 00101 10100000**.")],
 check="0.101₂ = 0.625; × 32 = 20. ✓",
 trap="Using IEEE's 1.xxx form or adding a bias.")

C[("D3", 4)] = w(
 ["In a normalised IEEE number, what is the first digit of the significand always?",
  "If it is always the same, do you need to store it?",
  "What can you do with the bit you saved?"],
 [("Always 1", "A normalised binary significand always starts with 1."),
  ("Not stored", "So the 1 is implied and left out."),
  ("Gain", "**One extra bit of precision** for free.")],
 check="Single precision stores 23 bits but has 24 bits of precision.",
 trap="Thinking the implied 1 changes the value.")

C[("D3", 5)] = w(
 ["Write the hex as 32 bits and split 1 | 8 | 23.",
  "Exponent e = stored value − 127.",
  "Value = (1 + fraction) × 2ᵉ, with the sign applied."],
 [("Bits", "0x40A00000 = 0100 0000 1010 0000 …"),
  ("Split", "Sign 0 | exponent 10000001 | significand 0100…"),
  ("Exponent", "10000001 = 129 → e = 2."),
  ("Significand", "1.01₂ = 1.25."),
  ("Value", "1.25 × 2² = **5**.")],
 check="5 = 101₂ = 1.01 × 2². ✓",
 trap="Forgetting the implied 1 (getting 0.25 × 4 = 1).")

# ---------------- D4 codes and parity
C[("D4", 0)] = w(
 ["BCD: each decimal digit separately, 4 bits each.",
  "Binary: the whole number as a sum of powers of 2.",
  "For 739 the largest power of 2 is 512."],
 [("BCD", "7 → 0111, 3 → 0011, 9 → 1001: **0111 0011 1001**."),
  ("Binary", "739 = 512 + 128 + 64 + 32 + 2 + 1 → **1011100011**.")],
 check="512 + 128 + 64 + 32 + 3 = 739. ✓",
 trap="Writing the BCD as one binary number.")

C[("D4", 1)] = w(
 ["Start with the oldest: 4 bits per decimal digit.",
  "IBM's 8-bit code came next (1964), then the 7-bit code from telex, then the code for every language.",
  "Attach the bit width the slides give."],
 [("1", "**BCD**: 4 bits per digit."),
  ("2", "**EBCDIC**: 8 bits, 1964, IBM mainframes."),
  ("3", "**ASCII**: 7 bits."),
  ("4", "**Unicode**: 16 bits (in the slides), every language.")],
 check="Unicode's lowest codes are the ASCII codes.",
 trap="Giving ASCII 8 bits.")

C[("D4", 2)] = w(
 ["Count the 1s in each code.",
  "Even parity: make the total even. Odd parity: make it odd.",
  "If the count is already even, the even-parity bit is 0."],
 [("1101001", "Four 1s → even parity **0**, odd parity **1**."),
  ("0110110", "Four 1s → even parity **0**, odd parity **1**.")],
 check="The even and odd parity bits are always opposites.",
 trap="Counting the 0s.")

C[("D4", 3)] = w(
 ["Even parity: a correct word has an even number of 1s.",
  "Count the 1s in all 8 bits.",
  "What kinds of errors can parity miss?"],
 [("Count", "1+0+1+1+0+1+1+1 = 6."),
  ("Check", "Even → **no error detected**."),
  ("Limit", "Two flipped bits also keep the count even, so parity cannot be sure.")],
 check="Parity detects only an odd number of flipped bits.",
 trap="Leaving out the parity bit when counting.")

C[("D4", 4)] = w(
 ["'A' is 65 in ASCII, and the letters follow in order.",
  "G is the 7th letter. How far is it from A?",
  "Lowercase letters are 32 higher than uppercase."],
 [("'G'", "65 + 6 = **71**."),
  ("Binary", "71 = 64 + 4 + 2 + 1 → **1000111**."),
  ("'g'", "71 + 32 = **103** = 1100111.")],
 check="Uppercase and lowercase differ only in bit 5 (the 32s bit).",
 trap="65 + 7 = 72 (that is H).")

# ---------------- L1 Boolean algebra
C[("L1", 0)] = w(
 ["Order: NOT first, then AND, then OR.",
  "Work out y' first, then y'z, then OR with x.",
  "Do the two input sets separately."],
 [("(0, 1, 1)", "y' = 0 → y'z = 0 → F = 0 + 0 = **0**."),
  ("(0, 0, 1)", "y' = 1 → y'z = 1 → F = 0 + 1 = **1**.")],
 check="F = 1 needs x = 1, or y = 0 with z = 1.",
 trap="Doing x + y' first.")

C[("L1", 1)] = w(
 ["DeMorgan: (A + B)' = A'·B' and (AB)' = A' + B'.",
  "Apply it to the outer +, then to the inner product.",
  "(z')' = z."],
 [("Outer", "(xy + z')' = (xy)' · (z')'."),
  ("Inner", "(xy)' = x' + y'; (z')' = z."),
  ("Result", "**F' = (x' + y')z**.")],
 check="x = y = 1, z = 0: F = 1, F' = 0·0 = 0. ✓",
 trap="Writing x'y' + z.")

C[("L1", 2)] = w(
 ["Multiply x into the bracket.",
  "What is x·x'?",
  "Name each law as you use it."],
 [("Distributive", "x(x' + y) = xx' + xy."),
  ("Inverse", "xx' = 0 → 0 + xy."),
  ("Identity", "0 + xy = **xy**.")],
 check="x = 1, y = 1 → 1; x = 0 → 0. Matches xy.",
 trap="Writing x + y.")

C[("L1", 3)] = w(
 ["Canonical SOP: one AND-term (minterm) per row where F = 1.",
  "In each minterm, a variable is primed when its bit is 0.",
  "Join the three minterms with +."],
 [("011", "x'yz."),
  ("101", "xy'z."),
  ("111", "xyz."),
  ("F", "**x'yz + xy'z + xyz**.")],
 check="It simplifies to z(x + y), but the canonical form keeps one term per row.",
 trap="Simplifying when the question asks for the canonical form.")

C[("L1", 4)] = w(
 ["Write x as x·1 so both terms contain x.",
  "Factor x out.",
  "What is 1 + y?"],
 [("Identity", "x + xy = x·1 + xy."),
  ("Distributive", "= x(1 + y)."),
  ("Null law", "1 + y = 1 → x·1."),
  ("Identity", "= **x**.")],
 check="Truth table: x = 0 → 0; x = 1 → 1.",
 trap="Cancelling x from both terms like in ordinary algebra.")

# ---------------- L2 gates
C[("L2", 0)] = w(
 ["List the four input rows: 00, 01, 10, 11.",
  "XOR is 1 when the inputs differ.",
  "NAND is NOT AND: 0 only when both inputs are 1."],
 [("XOR", "00 → 0, 01 → 1, 10 → 1, 11 → 0."),
  ("NAND", "00 → 1, 01 → 1, 10 → 1, 11 → 0.")],
 check="NAND is exactly the opposite of AND in every row.",
 trap="Confusing XOR with OR in row 11.")

C[("L2", 1)] = w(
 ["\"Universal\" means you can build anything from just that one gate.",
  "If you can make NOT, AND and OR, can you make every function?",
  "There is also a practical reason."],
 [("Reason", "NOT, AND and OR can all be built from only NAND (or only NOR) gates."),
  ("So", "Any Boolean function can be built from them alone."),
  ("Practical", "They are cheap to manufacture.")],
 check="NAND(x, x) = x' is the first step.",
 trap="Saying they are universal because they are the fastest.")

C[("L2", 2)] = w(
 ["NOR with both inputs tied together gives NOT.",
  "OR = NOT of NOR.",
  "Use the NOR-inverter on the output of NOR(x, y)."],
 [("NOT x", "NOR(x, x) = (x + x)' = x'."),
  ("x OR y", "NOR(x, y) = (x + y)'; invert it with another NOR: NOR(NOR(x, y), NOR(x, y)) = x + y.")],
 check="x = 0, y = 1: NOR = 0 → NOR(0, 0) = 1 = x + y. ✓",
 trap="Using a NOT gate.")

C[("L2", 3)] = w(
 ["One gate per operator in the expression.",
  "y' needs a NOT.",
  "Then one AND and one OR."],
 [("NOT", "1 (for y')."),
  ("AND", "1 (x·y')."),
  ("OR", "1 (+ z)."),
  ("Total", "**3 gates**.")],
 check="x = 1, y = 0, z = 0: y' = 1, xy' = 1, F = 1.",
 trap="Forgetting the NOT.")

C[("L2", 4)] = w(
 ["\"Exactly one input is 1\" for two inputs means the inputs differ.",
  "Which gate is 1 when its inputs differ?",
  "Think of where a sum bit or a parity check is needed."],
 [("Gate", "**XOR**."),
  ("Uses", "The sum bit of half and full adders; parity checkers.")],
 check="1 + 1 in binary has sum bit 0: XOR(1, 1) = 0. ✓",
 trap="Answering OR (it is also 1 for 11).")

# ---------------- L3 combinational circuits
C[("L3", 0)] = w(
 ["A 2-to-4 decoder has one output per combination of its two inputs: each output is a minterm.",
  "A 4-to-1 MUX passes the data line whose number is on the selects: one AND per data line, then an OR.",
  "Both need inverters for the complemented inputs."],
 [("Decoder", "Inverters make x' and y'; four ANDs give x'y', x'y, xy', xy."),
  ("MUX", "Inverters for S₁', S₀'; four 3-input ANDs (Iₖ with its select minterm); one 4-input OR."),
  ("Check the decoder", "x = 1, y = 0 → only xy' (output 2) is 1."),
  ("Check the MUX", "S₁S₀ = 10 → only the AND with I₂ can be 1 → Y = I₂.")],
 check="The MUX is a decoder whose outputs are each ANDed with a data line, then ORed.",
 trap="Leaving the data inputs out of the MUX ANDs.")

C[("L3", 1)] = w(
 ["Half adder: sum = 1 when the inputs differ; carry = 1 when both are 1.",
  "Full adder: the sum is an XOR of all three; the carry is 1 when at least two are 1.",
  "The full adder's carry can reuse the first XOR: xy + z(x ⊕ y)."],
 [("Half adder", "XOR for the sum, AND for the carry."),
  ("Full adder sum", "Two XORs: (x ⊕ y) ⊕ z."),
  ("Full adder carry", "AND for xy, AND for (x ⊕ y)z, OR to join them.")],
 check="x = y = 1, z = 0: sum 0, carry 1. ✓",
 trap="Using OR for the half adder's sum.")

C[("L3", 2)] = w(
 ["Half adder: two outputs from two inputs.",
  "Full adder: three inputs; the sum is an odd-count check, the carry an at-least-two check.",
  "Use ⊕ for XOR."],
 [("Half adder", "Sum = x ⊕ y; Carry = xy."),
  ("Full adder", "Sum = x ⊕ y ⊕ z; Carry = xy + z(x ⊕ y), equivalently xy + xz + yz.")],
 check="x = 1, y = 0, z = 1: sum 0, carry 1 (1 + 0 + 1 = 10₂). ✓",
 trap="Writing the carry as xyz.")

C[("L3", 3)] = w(
 ["Add the three bits as ordinary numbers.",
  "Write the total in binary with two digits.",
  "Left digit = carry, right digit = sum."],
 [("Add", "1 + 1 + 1 = 3."),
  ("Binary", "11₂."),
  ("Answer", "**Sum = 1, Carry = 1**.")],
 check="Row 111 of the full-adder table.",
 trap="Sum 0, carry 1 (that is 1 + 1).")

C[("L3", 4)] = w(
 ["A decoder with n inputs has 2ⁿ outputs.",
  "A MUX with n select lines chooses among 2ⁿ inputs.",
  "Work out 2⁵, and find n with 2ⁿ = 32."],
 [("Decoder", "2⁵ = **32 outputs**."),
  ("MUX", "log₂ 32 = **5 select lines**.")],
 check="Both use 5 bits to name one of 32 lines.",
 trap="Answering 32 select lines.")

C[("L3", 5)] = w(
 ["Read x y z as a binary number, x being the high bit.",
  "The decoder's active output is that number.",
  "110₂ = ?"],
 [("Binary", "110₂ = 4 + 2 = 6."),
  ("Answer", "**Output 6**.")],
 check="Exactly one output of a decoder is 1.",
 trap="Reading z as the high bit (011 = 3).")

C[("L3", 6)] = w(
 ["The selects form a binary number.",
  "That number is the index of the input that reaches the output.",
  "101₂ = ?"],
 [("Binary", "101₂ = 4 + 1 = 5."),
  ("Answer", "**Input I₅**.")],
 check="An 8-to-1 MUX needs 3 select lines: 000 … 111.",
 trap="Counting the inputs from 1.")

C[("L3", 7)] = w(
 ["How does a ripple-carry adder pass its carries?",
  "Can bit 64 finish before bit 63's carry arrives?",
  "How many stages must the carry go through?"],
 [("Chain", "Each full adder waits for the carry from the one before it."),
  ("64 bits", "The carry may have to ripple through all 64 stages."),
  ("So", "The top bits are correct only after the longest chain of delays: slow.")],
 check="Carry look-ahead fixes this by computing the carries in parallel.",
 trap="Saying the full adders themselves are slow.")

# ---------------- L4 sequential circuits
C[("L4", 0)] = w(
 ["Ask: does the circuit remember anything?",
  "Combinational: output from current inputs only. Sequential: also from stored state, updated by a clock.",
  "Pick an example from each group."],
 [("Combinational", "Output depends only on current inputs, no memory: adder, decoder, MUX."),
  ("Sequential", "Output depends on inputs and stored state, changes on the clock: flip-flop, register, counter.")],
 check="A counter must remember its count, so it is sequential.",
 trap="Calling an adder sequential because of the carry.")

C[("L4", 1)] = w(
 ["Picture the clock signal as a square wave: flat high parts, flat low parts, and the jumps between them.",
  "Edge-triggered reacts to a jump; level-triggered reacts to a flat part.",
  "Say which part of the wave each one uses."],
 [("Edge-triggered", "Changes state on the **rising or falling edge** of the clock."),
  ("Level-triggered", "Changes while the clock is at its **high (or low) level**.")],
 check="An edge lasts an instant; a level lasts half a cycle.",
 trap="Swapping the two.")

C[("L4", 2)] = w(
 ["S means set (Q = 1), R means reset (Q = 0). What does S = R = 1 ask for?",
  "Can a flip-flop do both at once?",
  "The JK flip-flop gives J = K = 1 a defined meaning."],
 [("SR problem", "S = R = 1 asks to set and reset at once: the next state is undefined (unstable)."),
  ("JK solution", "J = K = 1 makes the output **toggle**: Q becomes Q'.")],
 check="JK with J = K = 1 and Q = 0 → Q = 1 after the clock.",
 trap="Saying JK forbids J = K = 1.")

C[("L4", 3)] = w(
 ["A D flip-flop copies D into Q at each clock tick.",
  "The starting Q does not matter for the next value.",
  "Apply Q(t+1) = D three times."],
 [("Tick 1", "D = 0 → Q = **0**."),
  ("Tick 2", "D = 0 → Q = **0**."),
  ("Tick 3", "D = 1 → Q = **1**.")],
 check="Q always follows D, one tick later.",
 trap="Toggling Q on each tick.")

C[("L4", 4)] = w(
 ["Which flip-flop simply stores whatever is on its input at the clock?",
  "One flip-flop stores one bit.",
  "A register stores several bits, all updated together."],
 [("Fundamental memory cell", "The **D flip-flop**."),
  ("4-bit register", "Four D flip-flops, one per bit, sharing the same clock.")],
 check="A 32-bit register would need 32 D flip-flops.",
 trap="Naming the JK flip-flop.")

C[("L4", 5)] = w(
 ["A counter adds 1 per pulse.",
  "3 bits go from 000 to 111 (0–7), then wrap around to 000.",
  "For 9 pulses, take 9 mod 8."],
 [("5 pulses", "0 + 5 = 5 = **101**."),
  ("9 pulses", "9 mod 8 = 1 → **001**.")],
 check="After 8 pulses it is back at 000.",
 trap="Writing 1001 for 9 (that needs 4 bits).")
