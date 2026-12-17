from h import mq
Q = {}
M = {"ics": Q}

Q["i56"] = mq(["Use powers of 2: 128, 64, 32, 16, 8, 4, 2, 1.", "Subtract the largest power that fits, then the next."],
 [("Powers used", "190 − 128 = 62; − 32 = 30; − 16 = 14; − 8 = 6; − 4 = 2; − 2 = 0."), ("Bits", "128 64 32 16 8 4 2 1 → 1 0 1 1 1 1 1 0 = **10111110**.")],
 ["That is 191.", "That is 188.", "That is 126 (only 7 bits)."], check="128 + 32 + 16 + 8 + 4 + 2 = 190.")
Q["i57"] = mq(["Divide by 3 repeatedly; the remainders are the digits.", "Read the remainders from the last to the first."],
 [("Divide", "190 ÷ 3 = 63 r 1; 63 ÷ 3 = 21 r 0; 21 ÷ 3 = 7 r 0; 7 ÷ 3 = 2 r 1; 2 ÷ 3 = 0 r 2."), ("Read up", "2 1 0 0 1 → **21001₃**.")],
 ["Remainders read top to bottom.", "Wrong digits.", "Wrong digits."], check="2·81 + 1·27 + 0 + 0 + 1 = 190.")
Q["i58"] = mq(["Multiply the fraction by 2; the whole part is the next bit.", "Keep only the fraction for the next step."],
 [("Steps", "0.8125 × 2 = 1.625 → 1; 0.625 × 2 = 1.25 → 1; 0.25 × 2 = 0.5 → 0; 0.5 × 2 = 1.0 → 1."), ("Read down", "**0.1101**.")],
 ["That is 0.6875.", "That is 0.875.", "That is 0.4375."], check="0.5 + 0.25 + 0.0625 = 0.8125.")
Q["i59"] = mq(["Hex = groups of 4 bits, counted from the right.", "Pad the leftmost group with zeros."],
 [("Group", "11 0101 0001 1011 → 0011 0101 0001 1011."), ("Translate", "3 5 1 B → **351B**.")],
 ["Grouped from the left.", "Last group misread (1011 = B, not 3).", "Grouped from the left."])
Q["i60"] = mq(["Octal = groups of 3 bits from the right.", "Pad on the left if needed."],
 [("Group", "11 010 100 011 011 → 011 010 100 011 011."), ("Translate", "3 2 4 3 3 → **32433**.")],
 ["Grouped from the left.", "Wrong grouping.", "A digit misread."])
Q["i61"] = mq(["A byte is 8 bits and splits into two halves.", "What is half a byte?"],
 [("Byte", "8 bits = high-order half + low-order half."), ("Nibble", "One half = **4 bits**.")],
 ["That is a byte.", "Not a named unit here.", "Two bytes."])
Q["i62"] = mq(["\"Byte-addressable\" tells you what gets its own address.", "Bits have no addresses."],
 [("Rule", "In a byte-addressable machine each byte has its own address."), ("Answer", "**The byte**.")],
 ["Single bits are not addressed.", "Too small to address.", "Only in a word-addressable system."])
Q["i63"] = mq(["Hex places: 16 and 1.", "F = 15."],
 [("Compute", "2 × 16 + 15 = **47**.")] + [("Check", "47 = 32 + 15: 0010 1111 in binary.")],
 ["2 × 16 only.", "Read as decimal digits 2 and 15.", "Forgot that F = 15 (used 16 + 15)."])
Q["i64"] = mq(["The first remainder is the last digit you need.", "Which end is the most significant digit?"],
 [("Why", "The first division gives the least significant digit, the last division the most significant."), ("Rule", "Read **from bottom to top**.")],
 ["That is the rule for fractions.", "Order matters.", "Every remainder is a digit."])
Q["i65"] = mq(["Whole part: 4 2 1. Fraction: 0.5 0.25 0.125.", "Add the places that hold a 1."],
 [("Whole", "101 = 4 + 1 = 5."), ("Fraction", ".011 = 0.25 + 0.125 = 0.375."), ("Total", "**5.375**.")],
 ["Fraction read as .11.", "Not a binary result.", "Whole part wrong."])
Q["i66"] = mq(["Start from +3 = 00000011.", "Two's complement: flip, then add 1."],
 [("Flip", "00000011 → 11111100."), ("Add 1", "**11111101**.")],
 ["That is one's complement.", "That is signed magnitude.", "That is −2."], check="−128 + 125 = −3.")
Q["i67"] = mq(["Start from +3 = 00000011.", "One's complement: just flip."],
 [("Flip", "00000011 → **11111100**.")] + [("Check", "Flip back and you get +3.")],
 ["That is two's complement.", "That is signed magnitude.", "Sign bit not set."])
Q["i68"] = mq(["Signed magnitude: sign bit + the size unchanged.", "Size 3 = 0000011 in 7 bits."],
 [("Sign", "Negative → 1."), ("Magnitude", "0000011."), ("Result", "**10000011**.")],
 ["Two's complement.", "One's complement.", "That is +3."])
Q["i69"] = mq(["Write zero, and \"negative zero\", in each format.", "Which format has no −0?"],
 [("Two zeros", "Signed magnitude: 00000000, 10000000. One's complement: 00000000, 11111111."), ("One zero", "**Two's complement**: only 00000000.")],
 ["Has +0 and −0.", "Has +0 and −0.", "Two of them have two zeros."])
Q["i70"] = mq(["One's complement has a special carry rule.", "Two's complement simply drops the carry."],
 [("Rule", "In one's complement the carry out is **added back** to the result (end-around carry)."), ("Contrast", "Two's complement discards it.")],
 ["That is two's complement.", "Not the overflow test.", "No such rule."])
Q["i71"] = mq(["A carry out alone does not mean overflow: 23 + (−9) has one and is fine.", "Compare the carry into the sign bit with the carry out."],
 [("Rule", "Overflow when the **carry into the sign bit differs from the carry out**."), ("Example", "23 + (−9): carry in 1, carry out 1 → no overflow.")],
 ["A carry out happens in many correct sums.", "Negative results can be correct.", "Not a rule."])
Q["i72"] = mq(["Add 107 + 46 in decimal and compare with 127.", "Then read the 8-bit pattern as signed."],
 [("Decimal", "107 + 46 = 153 > 127: too big."), ("Bits", "01101011 + 00101110 = 10011001."), ("Read as signed", "10011001 = −103: **overflow**.")],
 ["In 8-bit two's complement the bits read −103, and 153 doesn't fit.", "Wrong sum.", "Wrong bits."])
Q["i73"] = mq(["n-bit two's complement: −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1.", "n = 8."],
 [("Formula", "−2⁷ … 2⁷ − 1."), ("Range", "**−128 to +127**.")],
 ["That is signed magnitude.", "That is unsigned.", "+128 does not fit."])
Q["i74"] = mq(["Start from +45 in 8 bits.", "Flip, then add 1."],
 [("+45", "32 + 8 + 4 + 1 → 00101101."), ("Flip", "11010010."), ("Add 1", "**11010011**.")],
 ["Off by one (added 2).", "That is signed magnitude.", "That is one's complement."], check="−128 + 64 + 16 + 2 + 1 = −45.")
Q["i75"] = mq(["Two's complement in base 2 of an n-bit N is 2ⁿ − N.", "Generalise to base r."],
 [("Radix complement", "**rⁿ − N**."), ("Contrast", "rⁿ − 1 − N is the diminished-radix (one's) complement.")],
 ["The one's (diminished-radix) complement.", "Negative of the right answer.", "Not a complement."])
Q["i76"] = mq(["Single = 32 bits; double = 64 bits.", "Bias = 2^(exponent bits − 1) − 1."],
 [("Single", "1 + 8 + 23 = 32; bias 2⁷ − 1 = **127**."), ("Answer", "**1 sign, 8 exponent (bias 127), 23 significand**.")],
 ["That is double precision.", "That is the course's 14-bit Simple Model.", "The bias is 127, not 128."])
Q["i77"] = mq(["Double has an 11-bit exponent.", "Bias = 2¹⁰ − 1."],
 [("Compute", "2¹⁰ − 1 = **1023**.")] + [("Contrast", "Single precision: 2⁷ − 1 = 127.")],
 ["Single precision's bias.", "Off by one.", "The largest 11-bit value."])
Q["i78"] = mq(["4.5 in binary, then normalise to 1.xxx × 2ᵉ.", "Stored exponent = e + 127."],
 [("Binary", "4.5 = 100.1₂ = 1.001 × 2²."), ("Fields", "0 | 129 = 10000001 | 001000…"), ("Hex", "0100 0000 1001 0000 … = **0x40900000**.")],
 ["Exponent too large by one (that is 9).", "Significand missing (that is 2.25).", "Sign bit set (that is −4.5)."])
Q["i79"] = mq(["6.75 = 4 + 2 + 0.5 + 0.25.", "Sign bit 1 for negative."],
 [("Binary", "110.11₂ = 1.1011 × 2²."), ("Fields", "1 | 10000001 | 1011000…"), ("Hex", "1100 0000 1101 1000 … = **0xC0D80000**.")],
 ["Sign bit is 0: that is +6.75.", "Exponent too large by one.", "Significand shifted."])
Q["i80"] = mq(["Split 1 | 8 | 23 bits.", "e = stored exponent − 127; add the implied 1."],
 [("Bits", "0 | 10000001 | 0100…"), ("Exponent", "129 − 127 = 2."), ("Significand", "1.01₂ = 1.25."), ("Value", "1.25 × 4 = **5**.")],
 ["Exponent read as 3.", "Exponent read as 1.", "Forgot the exponent."])
Q["i81"] = mq(["A normalised binary significand always starts with the same digit.", "If it is always the same, store it?"],
 [("Fact", "Normalised significands start with 1."), ("So", "**That leading 1 is not stored**: one extra bit of precision.")],
 ["The sign bit can be 0 or 1.", "Not true.", "Not true."])
Q["i82"] = mq(["The exponent is 6, in 5 bits, no bias.", "6 = 4 + 2."],
 [("Exponent", "6."), ("5 bits", "**00110**.")],
 ["That is 5.", "That is 16.", "That is 12."])
Q["i83"] = mq(["Doing it with programs means imitating the hardware.", "Imitating = emulating."],
 [("Idea", "Software imitates floating-point hardware using integer operations."), ("Name", "**Floating-point emulation**.")],
 ["Normalisation adjusts the exponent.", "Biasing shifts the exponent.", "Truncation drops digits."])
Q["i84"] = mq(["BCD 4, EBCDIC 8, ASCII ?, Unicode 16.", "ASCII came from telex codes."],
 [("Widths", "BCD 4 bits per digit, EBCDIC 8, ASCII 7, Unicode 16 (slides)."), ("Answer", "**7-bit code**.")],
 ["That is EBCDIC.", "That is BCD per digit.", "That is Unicode (slides)."])
Q["i85"] = mq(["The same year as the IBM System/360.", "Mid-1960s."],
 [("Answer", "**1964**: an 8-bit extension of BCD.")] + [("Context", "IBM mainframes used it.")],
 ["Too early.", "Too late.", "That is around Unicode's start."])
Q["i86"] = mq(["Every language → a big code.", "Java uses it by default."],
 [("Answer", "**Unicode**."), ("Link", "Its lowest codes are the ASCII codes.")],
 ["English characters only.", "IBM's 8-bit code.", "Digits only."])
Q["i87"] = mq(["BCD: each decimal digit separately, 4 bits.", "7 and 5."],
 [("Digits", "7 → 0111, 5 → 0101."), ("Answer", "**0111 0101**.")],
 ["That is plain binary 75.", "Wrong digits.", "5 written as 9."])
Q["i88"] = mq(["Count the 1s in 1011001.", "Even parity: make the total even."],
 [("Count", "Four 1s."), ("Bit", "Already even → **0**.")],
 ["That would make five 1s (odd)."])
Q["i89"] = mq(["Count the 1s in 1100001.", "Odd parity: make the total odd."],
 [("Count", "Three 1s."), ("Bit", "Already odd → **0**.")],
 ["That would make four 1s (even)."])
Q["i90"] = mq(["What does one flipped bit do to the count of 1s?", "Does parity say which bit flipped?"],
 [("Detect", "One flip changes odd ↔ even: **detected**."), ("Locate?", "No: it doesn't say which bit."), ("Two flips", "Leave the parity unchanged: missed.")],
 ["It cannot correct.", "Even numbers of errors are missed.", "It cannot locate."])
Q["i91"] = mq(["Upper and lower case differ by a fixed amount.", "That amount is 32."],
 [("Rule", "Lower case = upper case + 32."), ("Compute", "65 + 32 = **97**.")],
 ["That is 'B'.", "That is '['.", "Not ASCII."])
Q["i92"] = mq(["Same as −, ×, + in arithmetic.", "The unary operator binds first."],
 [("Order", "**NOT, then AND, then OR**.")] + [("Example", "x + y'z = x + ((y')·z).")],
 ["NOT must come first.", "Reversed.", "AND comes before OR."])
Q["i93"] = mq(["DeMorgan: complement each variable and swap AND ↔ OR.", "(xy)' has an AND inside."],
 [("Rule", "(xy)' = **x' + y'**."), ("Other form", "(x + y)' = x'y'.")],
 ["That is (x + y)'.", "No complements.", "Not equal in general."])
Q["i94"] = mq(["Is xy ever 1 when x is 0?", "So does xy add anything to x?"],
 [("Observation", "xy = 1 only if x = 1, and then x is already 1."), ("Absorption", "x + xy = **x**.")],
 ["y alone is wrong when x = 1, y = 0.", "Not equal when x = 1, y = 0.", "Not equal when x = 1, y = 0."])
Q["i95"] = mq(["Multiply x into the bracket.", "What is xx'?"],
 [("Distribute", "xx' + xy."), ("Simplify", "xx' = 0 → **xy**.")],
 ["Wrong when y = 0.", "Wrong when x = 0, y = 1.", "Wrong when x = y = 1."])
Q["i96"] = mq(["NOT first: y' = ?", "Then AND, then OR."],
 [("y'", "1."), ("y'z", "1 · 1 = 1."), ("F", "0 + 1 = **1**.")],
 ["y' is 1, not 0."])
Q["i97"] = mq(["DeMorgan on the outer +: complement each part and AND them.", "Then DeMorgan on yz."],
 [("Outer", "(x + yz)' = x' · (yz)'."), ("Inner", "(yz)' = y' + z'."), ("Result", "**x'(y' + z')**.")],
 ["Operators not swapped.", "Forgot to keep y' + z' as a sum.", "Wrong grouping."])
Q["i98"] = mq(["\"Sum\" = OR, \"product\" = AND.", "Sum of products: OR of AND-terms."],
 [("Read the name", "A sum (OR) of products (ANDs)."), ("Answer", "**ORed terms that are each ANDs of variables**.")],
 ["That is product of sums.", "Not the definition.", "Not the definition."])
Q["i99"] = mq(["Boole made the algebra; someone else connected it to circuits.", "His 1937 master's thesis."],
 [("Answer", "**Claude Shannon**."), ("Contrast", "George Boole created the algebra in the 19th century.")],
 ["Created the algebra, not the link to circuits.", "Known for the stored-program model.", "Known for computability."])
Q["i100"] = mq(["Universal = can build any function alone.", "Two gates with an N in front."],
 [("Answer", "**NAND and NOR**."), ("Why", "NOT, AND and OR can all be built from either.")],
 ["Neither can make NOT.", "XOR alone cannot build everything.", "NOT and AND together are a set, not a single universal gate."])
Q["i101"] = mq(["XOR = exclusive OR.", "1 when exactly one is 1, for two inputs."],
 [("Rule", "Output 1 when the **inputs differ**.")] + [("Use", "Adders' sum bits, parity checkers.")],
 ["That is AND.", "That is NOR.", "That is OR."])
Q["i102"] = mq(["NAND = NOT(AND).", "What is AND(1, 1)?"],
 [("AND", "1."), ("NOT", "**0**.")],
 ["That would be AND."])
Q["i103"] = mq(["Feed the same signal into both inputs.", "(x·x)' = ?"],
 [("Tie the inputs", "NAND(x, x) = (x·x)'."), ("Simplify", "x·x = x → **x'**.")],
 ["NAND(x, 0) is always 1.", "That gives x' NAND x = 1.", "It can: NAND is universal."])
Q["i104"] = mq(["NOR = NOT(OR).", "OR(0, 0) = ?"],
 [("OR", "0."), ("NOT", "**1**.")],
 ["That would be OR."])
Q["i105"] = mq(["1 + 1 = 10₂: sum bit 0, carry 1.", "Which gate gives 0 for 11 and 1 for 01/10?"],
 [("Sum", "XOR: x ⊕ y."), ("Carry", "AND: xy."), ("Answer", "**Sum = x ⊕ y, Carry = xy**.")],
 ["OR gives sum 1 for 1 + 1.", "Swapped.", "OR carries for 1 + 0."])
Q["i106"] = mq(["Add the three bits.", "Write the total as two bits: carry, sum."],
 [("Add", "1 + 0 + 1 = 2."), ("Binary", "10₂ → **Sum 0, Carry 1**.")],
 ["That is 1.", "That is 3.", "That is 0."])
Q["i107"] = mq(["n inputs → 2ⁿ outputs.", "n = 4."],
 [("Compute", "2⁴ = **16**.")] + [("Why", "One output per input combination.")],
 ["That is for 3 inputs.", "Equal to the input count.", "That is for 1 input."])
Q["i108"] = mq(["n select lines choose among 2ⁿ inputs.", "2ⁿ = 16 → n = ?"],
 [("Solve", "log₂ 16 = **4**.")] + [("Check", "4 bits name 0 … 15.")],
 ["One per input is not needed.", "That is for 256 inputs.", "That is for 4 inputs."])
Q["i109"] = mq(["Read S₁S₀ as a binary number.", "10₂ = ?"],
 [("Binary", "10₂ = 2."), ("Answer", "**I₂**.")],
 ["That is 01.", "That is 00.", "That is 11."])
Q["i110"] = mq(["Read x y as a binary number, x high.", "11₂ = ?"],
 [("Binary", "11₂ = 3."), ("Answer", "**Output 3**.")],
 ["That is 01.", "That is 10.", "That is 00."])
Q["i111"] = mq(["\"Ripple\" = passing along one by one.", "What does each full adder wait for?"],
 [("Mechanism", "**Each full adder waits for the carry from the previous one**."), ("Consequence", "Slow for wide numbers.")],
 ["That is carry look-ahead's aim.", "Full adders are used.", "There is a carry chain."])
Q["i112"] = mq(["n address bits must pick exactly one of 2ⁿ locations.", "Which circuit turns n bits into one active line?"],
 [("Need", "One active line out of 2ⁿ."), ("Circuit", "**Decoder**.")],
 ["A MUX chooses data, not a location line.", "A flip-flop stores a bit.", "A shifter moves bits."])
Q["i113"] = mq(["Does the circuit remember anything?", "Output depends on inputs and…?"],
 [("Sequential", "Output **depends on the current state as well as the inputs**."), ("How", "It remembers, and updates on the clock.")],
 ["It has inputs.", "Not necessarily faster.", "It uses gates."])
Q["i114"] = mq(["S says set, R says reset. Both at once?", "The JK flip-flop fixes exactly this case."],
 [("Conflict", "Set and reset at the same time."), ("Answer", "**Undefined (unstable)**.")],
 ["That is S = 1, R = 0.", "That is S = 0, R = 1.", "That is JK with J = K = 1."])
Q["i115"] = mq(["J = K = 1 makes a JK flip-flop toggle.", "Toggle 0 → ?"],
 [("Rule", "J = K = 1: Q(t+1) = Q(t)'."), ("Answer", "0' = **1**.")],
 ["That is unchanged.", "That is the SR problem, not JK.", "J = K = 1 changes Q."])
Q["i116"] = mq(["Which flip-flop simply stores its input at the clock?", "Q(t+1) = D."],
 [("Answer", "**D flip-flop**."), ("Use", "Registers and memory cells.")],
 ["Has the undefined state.", "A MUX doesn't store.", "An adder doesn't store."])
Q["i117"] = mq(["Edge = the instant the clock changes.", "Level = while it is high or low."],
 [("Answer", "**Edge-triggered**.")] + [("Contrast", "Level-triggered react to the clock's level.")],
 ["React to a level, not a change.", "No clock at all.", "No shared clock."])
Q["i118"] = mq(["He co-invented the integrated circuit.", "Initials J. K."],
 [("Answer", "**Jack Kilby**."), ("Note", "As stated in the course textbook.")],
 ["Co-created BASIC.", "A comic-book artist.", "Not linked to it."])
Q["i119"] = mq(["How can a circuit remember? Its output goes back to…", "Looping a signal round."],
 [("Mechanism", "An output is looped back to an input."), ("Name", "**Feedback**.")],
 ["A decoder doesn't store.", "XOR doesn't store.", "Parity is error detection."])
