from h import w, code, table
C = {}
W = {"ca": C}

# ---------------- W1 review: number systems
C[("W1", 0)] = w(
 ["One bit is the sign; the rest carry the size.",
  "With k size bits, the size can go from 0 to 2ᵏ − 1.",
  "Put n − 1 for k, then try n = 8."],
 [("Size bits", "n − 1 bits for the magnitude."),
  ("Largest size", "2ⁿ⁻¹ − 1."),
  ("Range", "**−(2ⁿ⁻¹ − 1) to +(2ⁿ⁻¹ − 1)**."),
  ("n = 8", "2⁷ − 1 = 127 → −127 … +127, with two zeros: 00000000 and 10000000.")],
 check="256 patterns = 127 positives + 127 negatives + 2 zeros.",
 trap="Giving −128 as the minimum (that is two's complement).")

C[("W1", 1)] = w(
 ["In sign-and-magnitude, negating changes only one bit.",
  "For 1s complement, start from +12 in 8 bits.",
  "1s complement negative = flip every bit."],
 [("Negate 00100001", "Flip only the sign bit: **10100001** (+33 → −33)."),
  ("Negate 10000101", "Flip only the sign bit: **00000101** (−5 → +5)."),
  ("+12", "12 = 8 + 4 → 00001100."),
  ("Flip for −12", "**11110011**."),
  ("Slide's formula", "−N is stored as (2ⁿ − 1) − N: 255 − 12 = 243 = 11110011. Same answer.")],
 check="Flip 11110011 back: 00001100 = 12.",
 trap="Flipping every bit for sign-and-magnitude negation.")

C[("W1", 2)] = w(
 ["Write each negative number by flipping the bits of the positive one.",
  "Add; if a carry leaves the top bit, add it back at the bottom.",
  "Overflow: same-sign inputs giving a result of the other sign. The 4-bit 1s-complement range is −7 … +7."],
 [("+3 + +4", "0011 + 0100 = **0111** = +7. Fine."),
  ("+5 + −5", "0101 + 1010 = **1111**, which is −0: 1s complement has a second zero."),
  ("−2 + −5", "1101 + 1010 = 1 0111 → add the carry → 0111 + 1 = **1000** = −7. No overflow."),
  ("−3 + −7", "1100 + 1000 = 1 0100 → 0100 + 1 = **0101** = +5."),
  ("Overflow?", "Only −3 + −7: two negatives gave a positive, and −10 is outside −7 … +7.")],
 terms=[("end-around carry", "a carry out of the top bit is added back to the bottom bit")],
 check="1000 in 1s complement: flip → 0111 = 7, so 1000 = −7. ✓",
 trap="Dropping the carry instead of adding it back.")

C[("W1", 3)] = w(
 ["In two's complement, drop any carry out of the top bit.",
  "Overflow only if both inputs have the same sign and the result's sign is different.",
  "The 4-bit range is −8 … +7. −8 fits."],
 [("+3 + +4", "0111 = +7: fine."),
  ("−2 + −6", "1110 + 1010 = 1 1000 → 1000 = −8. −8 is in range: **no overflow**."),
  ("+6 + −3 and +4 + −7", "Different signs → overflow impossible (0011 = +3, 1101 = −3)."),
  ("−3 + −6", "1101 + 1010 = 1 0111 → 0111 = +7. Two negatives gave a positive: **overflow** (−9 < −8)."),
  ("+5 + +6", "0101 + 0110 = 1011 = −5. Two positives gave a negative: **overflow** (11 > 7).")],
 check="The two overflow cases are exactly the ones whose true answers (−9 and 11) lie outside −8 … 7.",
 trap="Calling −2 + −6 an overflow because a carry came out.")

C[("W1", 4)] = w(
 ["Convert each pattern to decimal first (top bit worth −128).",
  "Add in decimal and compare with the 8-bit range −128 … +127.",
  "Then confirm with the sign rule."],
 [("First pair", "01110000 = 112, 00110000 = 48. 112 + 48 = 160 > 127."),
  ("Bits", "The sum bits are 10100000, which read −96: positive + positive gave negative → **overflow**."),
  ("Second pair", "10010000 = −112, 11110000 = −16. Sum −128."),
  ("Bits", "1 10000000 → drop the carry → 10000000 = −128, correct sign → **no overflow**.")],
 check="−128 is the smallest 8-bit value, so it fits exactly.",
 trap="Reading the carry out of bit 7 as overflow in the second sum.")

C[("W1", 5)] = w(
 ["Three steps every time: decimal → binary, normalise to 0.1xxxx × 2^e, fill sign | 5 mantissa bits | 4-bit exponent.",
  "−6.5 = −(4 + 2 + 0.5). 0.1875 = 3/16. 3.75 = 2 + 1 + 0.5 + 0.25.",
  "The exponent is two's complement, so negative exponents start with 1."],
 [("−6.5 in binary", "6.5 = 110.1₂ = 0.1101 × 2³."),
  ("Fields", "Sign 1, mantissa 11010 (pad to 5 bits), exponent 3 = 0011 → **1 11010 0011**."),
  ("0.1875 in binary", "3/16 = 0.0011₂ = 0.11 × 2⁻²."),
  ("Fields", "Sign 0, mantissa 11000, exponent −2 = 1110 → **0 11000 1110**."),
  ("3.75", "11.11₂ = 0.1111 × 2² → **0 11110 0010**.")],
 check="0.11₂ = 0.75; 0.75 × 2⁻² = 0.1875. ✓",
 trap="Writing −2 as 1010 (sign-and-magnitude) instead of 1110.")

C[("W1", 6)] = w(
 ["BCD: each decimal digit on its own, 4 bits each.",
  "Binary: the whole number as powers of 2.",
  "Think about which 4-bit codes BCD never uses, and what happens when two BCD digits add to more than 9."],
 [("BCD", "2 → 0010, 3 → 0011, 4 → 0100: **0010 0011 0100** (12 bits)."),
  ("Binary", "234 = 128 + 64 + 32 + 8 + 2 = **11101010** (8 bits)."),
  ("Why easy", "Each digit converts on its own: great for displays."),
  ("Why bad for arithmetic", "It wastes 6 of 16 codes (1010–1111), uses more bits, and a digit sum above 9 gives an invalid code that needs a +6 correction.")],
 check="11101010 = 234: 128 + 64 + 32 + 8 + 2. ✓",
 trap="Writing 234 in BCD as one 8-bit binary number.")

C[("W1", 7)] = w(
 ["Odd parity: the total number of 1s, including the parity bit, must be odd.",
  "Count the 1s in each code.",
  "For detection, count how many bits flipped between sent and received."],
 [("1011011", "Five 1s, already odd → parity **0**."),
  ("1011100", "Four 1s → parity **1**."),
  ("10011 → 10001", "One bit flipped; the count goes from 3 to 2 (even) → **detected**."),
  ("10011 → 10101", "Two bits flipped; the count stays 3 (odd) → **not detected**.")],
 check="Parity catches an odd number of flipped bits only.",
 trap="Assuming every error is caught.")

# ---------------- W2 review: Boolean algebra
C[("W2", 0)] = w(
 ["Every term contains A: factor it out.",
  "Inside the bracket, use absorption (C' + BC' = C') and X + X'Y = X + Y.",
  "You want to reach something like B + B'."],
 [("Factor", "F = A(B + C' + BC' + B'C)."),
  ("Absorb", "C' + BC' = C' → A(B + C' + B'C)."),
  ("X + X'Y", "C' + B'C = C' + B' → A(B + C' + B')."),
  ("Finish", "B + B' = 1 → **F = A**.")],
 check="F = Σm(4, 5, 6, 7): exactly the rows with A = 1.",
 trap="Leaving AB'C as a separate term.")

C[("W2", 1)] = w(
 ["Merge the first two brackets with (X + Y)(X + Z) = X + YZ.",
  "Then multiply by (A' + C).",
  "Remove AA' and anything absorbed."],
 [("First two", "(A + B)(A + B' + C) = A + B(B' + C) = A + BC."),
  ("Multiply", "(A + BC)(A' + C) = AA' + AC + A'BC + BC."),
  ("Clean", "AA' = 0; A'BC is absorbed by BC → AC + BC."),
  ("Factor", "**F = C(A + B)**.")],
 check="The 1-rows are 011, 101, 111 (m3, 5, 7).",
 trap="Dropping BC because A'BC looked like it covered it (it is the other way round).")

C[("W2", 2)] = w(
 ["Spot the consensus pattern XY + X'Z + YZ.",
  "Spot two terms that differ only in A.",
  "Remove the redundant term and merge the pair."],
 [("Consensus", "BC is the consensus of AB and A'C → remove it."),
  ("Merge", "AD + A'D = D."),
  ("Result", "**F = AB + A'C + D**.")],
 check="Row A = 1, B = 0, C = 1, D = 0: original 0; result 0. ✓",
 trap="Removing AB instead of BC.")

C[("W2", 3)] = w(
 ["Only 3 variables: an 8-row truth table is faster than algebra.",
  "Evaluate F on each row, or list the rows each term covers.",
  "If only one row is 0, F is that single maxterm."],
 [("Rows covered", "(A + B)'C → 1; A(B + C)' → 4; A'(B + C) → 1, 2, 3; ABC' → 6; (A' + B)(A + C') → 0, 2, 6, 7."),
  ("Union", "0, 1, 2, 3, 4, 6, 7. Only row 101 is 0."),
  ("Write the maxterm", "Prime the variables that are 1: **F = A' + B + C'**.")],
 check="A = 1, B = 0, C = 1 → 0 + 0 + 0 = 0; every other row gives 1.",
 trap="Writing the maxterm with the primes the wrong way round (A + B' + C).")

C[("W2", 4)] = w(
 ["Place the six 1s on a 3-variable map.",
  "Find the group of 4 first.",
  "Cover the rest with pairs, using wrap-around."],
 [("Group of 4", "m₂, 3, 6, 7 → **B**."),
  ("m₅", "Pair with m₇ → **AC**."),
  ("m₀", "Pair with m₂ (wrap-around) → **A'C'**."),
  ("Result", "**F = B + AC + A'C'**.")],
 check="All six 1s covered; no group can grow.",
 trap="Missing the wrap-around pair m₀–m₂.")

C[("W2", 5)] = w(
 ["Put the 11 ones on a 4-variable map.",
  "The four corners form one group.",
  "Find two more groups of 4."],
 [("Corners", "m₀, 2, 8, 10 → B'D'."),
  ("Second", "m₁, 3, 5, 7 → A'D."),
  ("Third", "m₁₀, 11, 14, 15 → AC."),
  ("Result", "**F = B'D' + A'D + AC**.")],
 check="Tick all eleven minterms against the three groups.",
 trap="Covering the corners with two pairs instead of one group of 4.")

C[("W2", 6)] = w(
 ["Combine the first two brackets: (x + y)(x + y') = x + yy'.",
  "What is y·y'?",
  "Then multiply by (x' + z)."],
 [("First two", "(x + y)(x + y') = x + y·y' = x + 0 = x."),
  ("Multiply", "x(x' + z) = xx' + xz."),
  ("Clean", "xx' = 0 → **xz**.")],
 check="F = 1 only when x = 1 and z = 1.",
 trap="Multiplying out all three brackets at once and getting lost.")

C[("W2", 7)] = w(
 ["DeMorgan on an OR: complement each term and AND them.",
  "DeMorgan again on each product: complement each literal and OR them.",
  "Multiply out the two sums to get an SOP."],
 [("Outer", "F' = (AB')' · (C'D)'."),
  ("Inner", "(AB')' = A' + B; (C'D)' = C + D'."),
  ("Product of sums", "F' = (A' + B)(C + D')."),
  ("Multiply out", "**F' = A'C + A'D' + BC + BD'**.")],
 check="A = 1, B = 0, C = 0, D = 0: F = 1, and every term of F' is 0. ✓",
 trap="Writing F' = A'B + CD' (complementing literals without swapping operators).")

# ---------------- W3 review: circuits, NAND/NOR
C[("W3", 0)] = w(
 ["One gate per operator; one inverter per primed variable.",
  "Count for each function separately.",
  "A 3-variable product needs one 3-input AND."],
 [("F1 = xyz'", "1 NOT (z'), one 3-input AND."),
  ("F2 = x + y'z", "1 NOT (y'), one AND (y'z), one OR."),
  ("F3 = xy' + x'z", "2 NOTs (x', y'), two ANDs, one OR.")],
 check="F3 has two primed variables, so two inverters.",
 trap="Forgetting the inverters.")

C[("W3", 1)] = w(
 ["Start with NOT: what does a NAND with both inputs tied together give?",
  "AND = NAND followed by NOT. OR comes from DeMorgan: x + y = (x'y')'.",
  "For NOR, swap the roles: NOT is NOR(x, x), OR is NOR + NOT, AND is NOR of the inverted inputs."],
 [("NAND: NOT", "NAND(x, x) = (x·x)' = x'."),
  ("NAND: AND", "NAND(x, y) then a NAND-inverter: ((xy)')' = xy."),
  ("NAND: OR", "NAND(x', y') = (x'y')' = x + y."),
  ("NOR: NOT", "NOR(x, x) = x'."),
  ("NOR: OR", "NOR then a NOR-inverter."),
  ("NOR: AND", "NOR(x', y') = (x' + y')' = xy."),
  ("Why it matters", "NOT, AND and OR can build anything, so NAND alone (or NOR alone) can too: they are universal.")],
 terms=[("universal gate", "a gate type from which every Boolean function can be built")],
 check="NAND(x', y') with x = y = 0: x' = y' = 1, NAND = 0 = x + y. ✓",
 trap="Building OR from NAND without inverting the inputs first.")

C[("W3", 2)] = w(
 ["NOR-only fits a POS: G is already a product of sums.",
  "A NOR of a sum's inputs gives the complement of that sum.",
  "A final NOR of those complements gives the product (DeMorgan)."],
 [("First sum", "NOR(A, B) = (A + B)'."),
  ("Second sum", "NOR(C', D) = (C' + D)'. If C' is not available, make it with NOR(C, C)."),
  ("Single E", "E' = NOR(E, E)."),
  ("Final NOR", "NOR of the three = ((A + B)' + (C' + D)' + E')' = (A + B)(C' + D)E."),
  ("Count", "4 NORs (5 if C' needs its own inverter).")],
 check="E = 0 → E' = 1 → final NOR = 0 = G. ✓",
 trap="Feeding E straight into the final NOR: it must be inverted first.")

C[("W3", 3)] = w(
 ["Write each gate's output as an expression.",
  "NAND(x, y) = (xy)' and NOR(x, z) = (x + z)'. Use DeMorgan on both.",
  "OR them, then look for absorption."],
 [("NAND", "(xy)' = x' + y'."),
  ("NOR", "(x + z)' = x'z'."),
  ("OR", "F = x' + y' + x'z'."),
  ("Absorb", "x'z' is absorbed by x' → **F = x' + y'**.")],
 check="x = y = 1: NAND = 0 and NOR = 0 → F = 0, and x' + y' = 0. ✓",
 trap="Keeping x'z' as a separate term.")

C[("W3", 4)] = w(
 ["Build XOR from NANDs in three layers, starting with t = NAND(x, y).",
  "Use t together with each input in a second layer.",
  "A last NAND joins the two second-layer outputs."],
 [("Layer 1", "t = NAND(x, y)."),
  ("Layer 2", "a = NAND(x, t), b = NAND(y, t)."),
  ("Layer 3", "F = NAND(a, b) = x ⊕ y. **4 NAND gates**."),
  ("Why NAND", "In CMOS a NAND is the cheapest gate (4 transistors, faster than AND), and it alone can build any function.")],
 check="x = 1, y = 0: t = 1, a = NAND(1, 1) = 0, b = NAND(0, 1) = 1, F = NAND(0, 1) = 1. ✓",
 trap="Answering 5 by building XOR from its SOP with separate inverters.")

# ---------------- W4 review: K-maps
C[("W4", 0)] = w(
 ["Read each cell's a b c as a binary number to get its minterm number.",
  "For A, list the cells each product term covers.",
  "A 2-literal term covers 2 cells; a 3-literal term covers 1."],
 [("F's cells", "000 = 0, 010 = 2, 101 = 5 → **F = Σm(0, 2, 5)**."),
  ("xy", "110, 111 → m₆, m₇."),
  ("yz'", "010, 110 → m₂, m₆."),
  ("x'y'z", "001 → m₁."),
  ("A", "**Σm(1, 2, 6, 7)**.")],
 check="m₆ appears twice (xy and yz'), but is listed once.",
 trap="Reading the cell bits in the wrong order (c b a).")

C[("W4", 1)] = w(
 ["First find every prime implicant: every group that cannot be made bigger.",
  "Then, for each 1, count how many PIs cover it. A 1 with only one PI makes that PI essential.",
  "Cover what is left with the fewest extra PIs."],
 [("All PIs", "B'D', B'C, AB', A'C'D', A'CD, AC'D, ACD' (7)."),
  ("Find the lonely 1s", "m₄ is only in A'C'D'; m₇ only in A'CD; m₁₃ only in AC'D; m₁₄ only in ACD'."),
  ("Essentials", "**A'C'D', A'CD, AC'D, ACD'**."),
  ("What is left", "m₂, m₃, m₈, m₉, m₁₀, m₁₁ are still uncovered."),
  ("Cover them", "B'D' (m₂, m₈, m₁₀) and B'C (m₃, m₁₁, and m₂, m₁₀); m₉ is in AC'D. Minimal SOP: the 4 essentials + B'D' + B'C.")],
 terms=[("prime implicant (PI)", "a group of 1s that cannot be made any bigger")],
 check="Every listed minterm is covered by at least one of the 6 terms.",
 trap="Starting with the biggest groups and ending up with extra terms.")

C[("W4", 2)] = w(
 ["Take the essential prime implicants first.",
  "For each 1, ask: how many prime implicants contain it?",
  "There is a big group of 4 here. Check whether you actually need it."],
 [("Lonely 1s", "m₄ only in A'BC'; m₃ only in A'CD; m₉ only in AC'D; m₁₄ only in ABC."),
  ("Take them", "A'BC' + A'CD + AC'D + ABC."),
  ("Check coverage", "These four cover all eight 1s (3, 4, 5, 7, 9, 13, 14, 15)."),
  ("The trap group", "BD (m₅, 7, 13, 15) is a prime implicant, but every one of its 1s is already covered, so adding it only costs."),
  ("Result", "**G = A'BC' + A'CD + AC'D + ABC**.")],
 check="Tick each minterm against the four terms; none is missing.",
 trap="Grabbing the big group BD first, which forces you to keep all four pairs anyway.")

C[("W4", 3)] = w(
 ["SOP: group the 1s. POS: group the 0s to get F', then DeMorgan.",
  "List F's minterms first by expanding each term.",
  "The 0s are the rows not in that list."],
 [("1s", "m(0, 2, 8, 9, 10, 11, 13, 14, 15)."),
  ("SOP groups", "AC (10, 11, 14, 15), AD (9, 11, 13, 15), B'D' (corners) → **F = AC + AD + B'D'**."),
  ("0s", "1, 3, 4, 5, 6, 7, 12."),
  ("Group the 0s", "A'B (4–7), A'D (1, 3, 5, 7), BC'D' (4, 12) → F' = A'B + A'D + BC'D'."),
  ("DeMorgan", "**F = (A + B')(A + D')(B' + C + D)**.")],
 check="A = 0, B = 1 makes the first bracket 0: F = 0 on rows 4–7. ✓",
 trap="Applying DeMorgan without complementing every literal.")

C[("W4", 4)] = w(
 ["Use a don't-care as a 1 only when it makes a group bigger.",
  "X's never have to be covered.",
  "For the POS, group the 0s (and X's that help) to find F'."],
 [("SOP: corners", "m₀ (X), 2, 8, 10 → B'D'."),
  ("SOP: m₁₅", "With m₇ (X) → BCD."),
  ("A'B'?", "**No**: m₁ and m₃ are only X's. **F = B'D' + BCD**."),
  ("POS: group the 0s", "BC' (4, 5, 12, 13), BD' (4, 6, 12, 14), B'D (1, 3, 9, 11 using X's 1 and 3) → F' = BC' + BD' + B'D."),
  ("DeMorgan", "**F = (B' + C)(B' + D)(B + D')**.")],
 check="Real 1s 2, 8, 10, 15 are all covered by the SOP.",
 trap="Adding A'B' just to cover X's.")

C[("W4", 5)] = w(
 ["Look for a group of 4 and check whether one of its 1s is covered by nothing else.",
  "After that, look at each remaining 1 and its possible groups.",
  "Some 1s have only one possible group: take it."],
 [("Essential quad", "BD (m₅, 7, 13, 15): m₁₃ is covered only by BD."),
  ("m₄", "Its only 1-neighbour is m₅, so A'BC' is essential."),
  ("m₈", "Its only 1-neighbour is m₁₀, so AB'D' is essential."),
  ("What is left", "BD, A'BC' and AB'D' cover 4, 5, 7, 8, 10, 13, 15. Still uncovered: m₂ and m₃."),
  ("Cover m₂ and m₃", "One pair covers both: A'B'C (m₂, m₃). The other options (B'CD' or A'CD) would each need a partner term."),
  ("Result", "**F = BD + A'B'C + A'BC' + AB'D'**.")],
 check="Nine minterms: 2, 3 (A'B'C), 4 (A'BC'), 5, 7, 13, 15 (BD), 8, 10 (AB'D'). ✓",
 trap="Pairing m₂ with m₁₀ as B'CD' and then needing an extra term.")

C[("W4", 6)] = w(
 ["A 6-variable map is four 4×4 maps; the same cell in neighbouring maps is adjacent too.",
  "Write each minterm in 6-bit binary.",
  "Look for pairs that differ in exactly one bit, then grow them."],
 [("Binary", "Write 6, 8, 14, … , 61 as ABCDEF."),
  ("Pairs", "Find pairs differing in one bit (e.g. 41 = 101001 and 45 = 101101 differ only in D)."),
  ("Grow", "Join pairs into groups of 4 where possible (41, 45, 57, 61 → A·C·E'·F)."),
  ("Answer (7 terms)", "A'B'CD'E'F' + A'BC'D'EF' + A'B'DEF' + A'BC'DEF + A'BCD'F + ACE'F + BCE'F.")],
 check="This is practice only; it is unlikely on the exam.",
 trap="Forgetting adjacency between the 4×4 halves.")

# ---------------- W5 review: design
C[("W5", 0)] = w(
 ["Translate the rules of the problem into a condition on A, B, C.",
  "Go through the 8 rows one by one and apply the rules.",
  "For 110, say what each variable means."],
 [("Read the variables", "A = vehicle on the main road, B = pedestrian request, C = emergency."),
  ("Table", "000→0, 001→1, 010→1, 011→1, 100→0, 101→1, 110→0, 111→1."),
  ("Row 110", "A vehicle is on the main road (A = 1) and there is no emergency (C = 0), so the warning stays off even though a pedestrian asks (B = 1).")],
 check="Every row with C = 1 gives 1: an emergency always triggers the warning.",
 trap="Setting 110 to 1 because a pedestrian asked.")

C[("W5", 1)] = w(
 ["List the numbers 0–15 divisible by 3, in 4-bit binary.",
  "Two cells can be grouped only if they differ in one bit.",
  "Compare every pair of these patterns."],
 [("Minterms", "0, 3, 6, 9, 12, 15 → 0000, 0011, 0110, 1001, 1100, 1111."),
  ("Compare", "Every pair differs in at least two bits: a checkerboard on the K-map."),
  ("So", "No grouping is possible."),
  ("Answer", "The minimal SOP is all six minterms: 6 four-input ANDs + 1 OR. Say why on the exam.")],
 check="0011 vs 0110: differ in two bits. 0000 vs 0011: two bits. No pair differs in one.",
 trap="Trying to force a group.")

C[("W5", 2)] = w(
 ["List the rows with at least two 1s.",
  "Group on a 3-variable map; each pair overlaps at m₇.",
  "Compare the result with the full adder."],
 [("Rows", "011, 101, 110, 111 → Σm(3, 5, 6, 7)."),
  ("Groups", "(3, 7) BC, (5, 7) AC, (6, 7) AB."),
  ("Result", "**F = AB + AC + BC**: three 2-input ANDs and one 3-input OR."),
  ("Link", "Same function as the full adder's carry.")],
 check="A = 1, B = 0, C = 1 → AC = 1 → F = 1. ✓",
 trap="Including rows with only one 1.")

C[("W5", 3)] = w(
 ["S is 1 when an odd number of the three inputs are 1; C when at least two are.",
  "List those rows for each output.",
  "S's 1s form a checkerboard, so describe it with XOR."],
 [("S rows", "1, 2, 4, 7 → S = Σm(1, 2, 4, 7)."),
  ("S simplified", "No two of those are adjacent: compact form **X ⊕ Y ⊕ Z**."),
  ("C rows", "3, 5, 6, 7 → C = Σm(3, 5, 6, 7)."),
  ("C simplified", "**XY + XZ + YZ**.")],
 check="Row 7 (1 + 1 + 1 = 3 = 11₂): S = 1, C = 1. ✓",
 trap="Writing S = X + Y + Z (OR instead of XOR).")

C[("W5", 4)] = w(
 ["Write the table: input n (0–9) → output n + 3; inputs 10–15 never happen.",
  "Mark 10–15 as don't-cares, then make one K-map per output bit.",
  "Start with the easy outputs: the last bit Z, then Y."],
 [("Table idea", "0 → 3 (0011), 1 → 4 (0100), …, 9 → 12 (1100)."),
  ("Z", "Adding 3 flips the last bit → **Z = D'**."),
  ("Y", "Y is 1 when C and D are equal → **Y = CD + C'D'**."),
  ("X", "From its K-map with don't-cares → **X = B'C + B'D + BC'D'**."),
  ("W", "From its K-map with don't-cares → **W = A + BC + BD**.")],
 terms=[("excess-3", "a code that stores a decimal digit n as the binary of n + 3")],
 check="Input 5 (0101) → 8 (1000): W = 0 + 0 + 1 = 1, X = 0, Y = 0, Z = 0. ✓",
 trap="Leaving 10–15 as 0s, which gives bigger expressions.")

C[("W5", 5)] = w(
 ["Start from Cᵢ₊₁ = Gᵢ + Pᵢ·Cᵢ.",
  "Substitute the previous carry again and again until only C₁ is left.",
  "Then count gate levels for any carry."],
 [("C₂", "G₁ + P₁C₁."),
  ("C₃", "G₂ + P₂C₂ = **G₂ + P₂G₁ + P₂P₁C₁**."),
  ("C₄", "G₃ + P₃C₃ = **G₃ + P₃G₂ + P₃P₂G₁ + P₃P₂P₁C₁**."),
  ("Why faster", "All G and P are ready after one gate delay; each carry is then one AND level + one OR level, whatever its position. Ripple needs 2 delays per bit.")],
 check="C₄ needs a 4-input AND: the price of the speed.",
 trap="Writing C₄ with C₃ still in it.")

# ---------------- W6 review: MSI blocks
C[("W6", 0)] = w(
 ["The highest active input wins (D3 > D2 > D1 > D0); x y is its number.",
  "x is 1 for winners 2 and 3. y is 1 for winners 1 and 3.",
  "Input 1 wins only if D2 and D3 are both 0."],
 [("x", "Winner 2 or 3 → **x = D2 + D3**."),
  ("y", "Winner 3 (D3) or winner 1 (D1·D2'·D3') → D3 + D1D2'D3' = **D3 + D1·D2'**."),
  ("V", "Any input active → **V = D0 + D1 + D2 + D3**.")],
 check="D1 = D3 = 1: winner 3 → x = 1, y = 1. ✓",
 trap="y = D1 + D3, which is wrong when D1 and D2 are both on.")

C[("W6", 1)] = w(
 ["An enable must be able to switch every output off.",
  "Each sub-decoder already has an enable, driven by the high input bit or its complement.",
  "AND the new E into each of those enables."],
 [("3×8 now", "x' enables the decoder for outputs 0–3, x the one for 4–7."),
  ("Add E", "Enables become **E·x'** and **E·x**: two AND gates."),
  ("4×16 now", "w' and w enable the two 3×8 decoders."),
  ("Add E", "**E·w'** and **E·w**.")],
 check="E = 0 → both enables 0 → all outputs 0. ✓",
 trap="Adding E as an extra data input instead of to the enables.")

C[("W6", 2)] = w(
 ["Split the inputs: two high bits pick a block of four outputs, two low bits pick the line.",
  "The first decoder's outputs drive the enables of the other four.",
  "Number line k of decoder j as 4j + k."],
 [("Level 1", "One 2×4 decoder takes w, x."),
  ("Level 2", "Four 2×4 decoders all take y, z; decoder j is enabled by output j of level 1."),
  ("Numbering", "Line k of decoder j is minterm 4j + k.")],
 check="wxyz = 1110 (14): level 1 output 3 → fourth decoder; yz = 10 → line 2 → 12 + 2 = 14. ✓",
 trap="Swapping which bits go to which level.")

C[("W6", 3)] = w(
 ["A 3×8 decoder gives all 8 minterms of X Y Z.",
  "An OR of the minterms where an output is 1 builds that output.",
  "S is 1 on odd counts of 1s; C on two or more 1s."],
 [("S", "Rows 1, 2, 4, 7 → **OR of outputs 1, 2, 4, 7**."),
  ("C", "Rows 3, 5, 6, 7 → **OR of outputs 3, 5, 6, 7**."),
  ("Total", "One decoder + two 4-input ORs.")],
 check="Input 011 (1 + 1 + 0): output 3 is on → S = 0, C = 1. ✓",
 trap="Using output 7 only for S (row 7 belongs to both).")

C[("W6", 4)] = w(
 ["With A B on the selects, each data line handles two rows: C = 0 and C = 1.",
  "For each pair, the data line is 0, 1, C or C'.",
  "Read S on rows (0, 1), (2, 3), (4, 5), (6, 7)."],
 [("AB = 00", "Rows 0, 1 → S = 0, 1 → I0 = **C**."),
  ("AB = 01", "Rows 2, 3 → 1, 0 → I1 = **C'**."),
  ("AB = 10", "Rows 4, 5 → 1, 0 → I2 = **C'**."),
  ("AB = 11", "Rows 6, 7 → 0, 1 → I3 = **C**.")],
 check="A = 0, B = 1, C = 0 → I1 = C' = 1 = S(2). ✓",
 trap="Writing C where the pair is (1, 0).")

C[("W6", 5)] = w(
 ["Split the 8 inputs into two groups of four.",
  "The two low select bits pick inside a group; the top bit picks the group.",
  "So two 4:1 muxes feed one 2:1 mux."],
 [("Level 1", "4:1 mux A takes I0–I3, 4:1 mux B takes I4–I7; both use **S1 S0**."),
  ("Level 2", "A 2:1 mux chooses between A and B with **S2**.")],
 check="S2S1S0 = 110 (6): mux B outputs I6 (S1S0 = 10), and S2 = 1 picks B. ✓",
 trap="Putting S2 on the 4:1 muxes.")
