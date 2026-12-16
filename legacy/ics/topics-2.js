/* Introduction to Computer Science: data representation and digital logic (Weeks 3-4, parts 2 and 3) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"D1", part:"Data representation", title:"Bits, bytes and converting between bases",
  nutshell:"A **bit** is on/off (1/0); a **nibble** is 4 bits; a **byte** is 8 bits, the smallest **addressable** unit; a **word** is a group of bytes (16, 32 or 64 bits). In a **positional** system each digit is multiplied by a power of the **radix**. Convert integers by **repeated division**, fractions by **repeated multiplication**, and binary ↔ hex/octal by **grouping 4 or 3 bits**.",
  explain:[
    {h:"Positional notation"},
    "947 = 9·10² + 4·10¹ + 7·10⁰. 5836.47 = 5·10³ + 8·10² + 3·10¹ + 6·10⁰ + 4·10⁻¹ + 7·10⁻². In binary: 11001₂ = 16 + 8 + 0 + 0 + 1 = **25₁₀**. A subscript shows the base.",
    {h:"Decimal integer → base r: divide repeatedly"},
    "Divide by r, write the remainder, divide the quotient again, until the quotient is 0. **Read the remainders from bottom to top.**",
    {table:{head:["Division","Quotient","Remainder"],rows:[["190 ÷ 3","63","1"],["63 ÷ 3","21","0"],["21 ÷ 3","7","0"],["7 ÷ 3","2","1"],["2 ÷ 3","0","2  ← read upward"]]}},
    "So 190₁₀ = **21001₃**. Check: 2·81 + 1·27 + 0 + 0 + 1 = 190. The same method gives 190₁₀ = **10111110₂**.",
    {h:"Decimal fraction → base r: multiply repeatedly"},
    "Multiply the fraction by r; the integer part is the next digit; keep the fraction. Stop at 0 or when you have enough places. **Read the digits from top to bottom.** 0.8125 × 2 = **1**.625 → 0.625 × 2 = **1**.25 → 0.25 × 2 = **0**.5 → 0.5 × 2 = **1**.0. So 0.8125₁₀ = **0.1101₂**.",
    {h:"Binary ↔ hexadecimal and octal"},
    "16 = 2⁴, so one hex digit = 4 bits; 8 = 2³, so one octal digit = 3 bits. Group from the binary point outward and **pad with zeros on the left**.",
    {table:{head:["Binary 11010100011011₂","Grouping","Result"],rows:[["hex (groups of 4)","0011 0101 0001 1011","**351B₁₆**"],["octal (groups of 3)","011 010 100 011 011","**32433₈**"],["decimal","3·4096 + 5·256 + 1·16 + 11","**13595₁₀**"]]}},
    {note:"Two traps: reading the division remainders top-down (wrong order), and forgetting to pad the **leftmost** group (11 0101 is 0011 0101 = 35₁₆, not 3 5 shifted)."}
  ],
  example:[
    "Convert 45.375 to binary and hex. 45 ÷ 2 gives remainders 1, 0, 1, 1, 0, 1 → read up: 101101. 0.375 × 2 = 0.75 (0), × 2 = 1.5 (1), 0.5 × 2 = 1.0 (1) → .011. So 45.375 = **101101.011₂** = 0010 1101 . 0110 = **2D.6₁₆**."
  ],
  exercises:[
    {q:"Define bit, nibble, byte and word. Which is the smallest addressable unit in a byte-addressable machine?",a:["Bit: one on/off value. Nibble: 4 bits. Byte: 8 bits (two nibbles: high-order and low-order). Word: a contiguous group of bytes, commonly 16, 32 or 64 bits. The **byte** is the smallest addressable unit (in a word-addressable system it is the word)."]},
    {q:"Convert 156₁₀ to binary, octal and hexadecimal.",a:["156 = 128 + 16 + 8 + 4 → **10011100₂**. Groups of 3: 010 011 100 → **234₈**. Groups of 4: 1001 1100 → **9C₁₆**."]},
    {q:"Convert 213₁₀ to base 5 by repeated division.",a:["213 ÷ 5 = 42 r 3; 42 ÷ 5 = 8 r 2; 8 ÷ 5 = 1 r 3; 1 ÷ 5 = 0 r 1. Read up: **1323₅**. Check: 125 + 3·25 + 2·5 + 3 = 213."]},
    {q:"Convert 0.6875₁₀ to binary.",a:["× 2: 1.375 (1), 0.75 (0), 1.5 (1), 1.0 (1). **0.1011₂**."]},
    {q:"Convert 3A7₁₆ to binary and decimal.",a:["0011 1010 0111₂. Decimal: 3·256 + 10·16 + 7 = **935**."]},
    {q:"Convert 1011011.101₂ to decimal.",a:["64 + 16 + 8 + 2 + 1 = 91; .101 = 0.5 + 0.125 = 0.625. **91.625**."]}
  ],
  real:"Colours in web pages are hex: #4F46E5 is three bytes, 4F = 79 red, 46 = 70 green, E5 = 229 blue. Each pair of hex digits is exactly one byte.",
  visual:[{bitfield:{fields:[{name:"high nibble",w:4,val:"1011"},{name:"low nibble",w:4,val:"1110"}],hex:"BE₁₆ = 190₁₀",cap:"One byte = two nibbles = two hex digits."}}],
  tools:["base"]
},

{ id:"D2", part:"Data representation", title:"Signed integers: sign-magnitude, 1's and 2's complement, overflow",
  nutshell:"The leftmost bit is the **sign** (0 = +, 1 = −). **Signed magnitude**: sign + absolute value. **One's complement**: flip every bit of the positive number. **Two's complement**: one's complement **+ 1**. Two's complement has **one zero** and simple addition, so computers use it. Overflow happens when the **carry into the sign bit differs from the carry out**.",
  explain:[
    {table:{head:["8-bit","+3","−3","Zeros","Range (8 bits)"],rows:[["Signed magnitude","00000011","10000011","+0 and −0","−127 … +127"],["One's complement","00000011","11111100","+0 and −0","−127 … +127"],["Two's complement","00000011","11111101","one zero","**−128 … +127**"]]}},
    {h:"Adding"},
    {ul:["**Signed magnitude**: like pencil and paper — add or subtract the magnitudes, then attach the sign. Easy for people, complicated hardware, and two zeros.","**One's complement**: subtraction becomes adding the complement. If a carry comes out of the left, **carry it around** and add it to the result (end-around carry).","**Two's complement**: just add, and **discard** any carry out of the leftmost bit."]},
    "48 + (−19) in one's complement: 00110000 + 11101100 = 1 00011100 → add the carry back: 00011100 + 1 = **00011101 = 29**.",
    "48 + (−19) in two's complement: 00110000 + 11101101 = 1 00011101 → drop the carry: **00011101 = 29**.",
    "Two's complement is the **radix complement**: for a number N with d digits in base r it is r^{d} − N. For 8 bits, −19 is 2⁸ − 19 = 237 = 11101101.",
    {h:"Overflow"},
    "With a fixed number of bits a result can be too big or too small. You cannot always prevent overflow, but you can always **detect** it.",
    {ul:["107 + 46 in 8 bits: 01101011 + 00101110 = 10011001 = **−103**. Carry into the sign bit is 1, carry out is 0: they differ → **overflow** (153 > 127).","23 + (−9): 00010111 + 11110111 = 1 00001110 = **14**. Carry in = 1, carry out = 1: equal → **no overflow**, the answer is right."]},
    {note:"A carry out of the sign bit is **not** overflow by itself (23 + (−9) has one and is correct). The rule is: carry in ≠ carry out. Equivalent quick check: two positives giving a negative, or two negatives giving a positive."}
  ],
  example:[
    "Write −45 in 8-bit two's complement: 45 = 00101101 → flip: 11010010 → +1: **11010011**. Check: −128 + 64 + 16 + 2 + 1 = −45."
  ],
  exercises:[
    {q:"Write −37 in 8-bit signed magnitude, one's complement and two's complement.",a:["37 = 00100101. Signed magnitude: **10100101**. One's complement: **11011010**. Two's complement: **11011011**."]},
    {q:"Why do computers prefer two's complement over signed magnitude and one's complement?",a:["Signed magnitude needs complicated hardware and has two zeros. One's complement has two zeros and needs the end-around carry. Two's complement has **one zero** and addition is plain binary addition with the carry discarded."]},
    {q:"Compute 25 + (−12) in 8-bit one's complement, showing the end-around carry.",a:["25 = 00011001; −12 = 11110011. Sum: 1 00001100 → carry around: 00001100 + 1 = **00001101 = 13**."]},
    {q:"Compute 90 + 60 in 8-bit two's complement. Is there overflow? Use the carry rule.",a:["01011010 + 00111100 = 10010110 (reads as −106). Carry into the sign bit = 1, carry out = 0: **overflow** (150 > 127)."]},
    {q:"Compute (−50) + (−70) in 8-bit two's complement and check for overflow.",a:["−50 = 11001110, −70 = 10111010. Sum: 1 10001000 → drop the carry: 10001000 = −120. Both carries (into and out of the sign bit) are 1, so they are equal: **no overflow**. Quick check: two negatives gave a negative, and −120 ≥ −128."]},
    {q:"What range can an n-bit two's complement number hold? Give it for 16 bits.",a:["−2^{n−1} to 2^{n−1} − 1. For 16 bits: **−32 768 to 32 767**."]}
  ],
  real:"In 2014 a YouTube video passed 2 147 483 647 views — the largest 32-bit two's complement number — and the counter had to be changed to 64 bits.",
  visual:[{bitfield:{fields:[{name:"sign",w:1,val:"1"},{name:"value bits",w:7,val:"1010011"}],hex:"11010011 = −128 + 83 = −45",cap:"In two's complement the sign bit is worth −128 (for 8 bits)."}}],
  tools:["signed"]
},

{ id:"D3", part:"Data representation", title:"Floating-point numbers and IEEE 754",
  nutshell:"Floating point stores real numbers in **scientific notation**: a **sign**, an **exponent** and a **significand** (fraction, also called mantissa). **IEEE 754 single precision**: 1 sign bit, **8-bit exponent with bias 127**, **23-bit significand**. Double: 11-bit exponent, bias **1023**, 52-bit significand. The significand has an **implied 1** before the point: 1.xxx…",
  explain:[
    "Integer formats cannot hold 0.125 or 5 000 000.0 efficiently. Scientific notation can: 0.125 = 1.25 × 10⁻¹, 5 000 000 = 5.0 × 10⁶. A floating-point number has three fixed-size fields: **sign | exponent | significand**.",
    "**Floating-point emulation**: doing floating-point arithmetic in software using integer formats. Most computers today have dedicated floating-point hardware instead.",
    {h:"The lecture's 14-bit Simple Model"},
    "1 sign bit, **5-bit exponent**, **8-bit significand**, normalised as 0.1xxx × 2ⁿ. Example: 32 = 1.0 × 2⁵ = **0.1 × 2⁶** → exponent field 00110 (6), significand 10000000, sign 0.",
    {note:"The Simple Model on the slide stores the exponent without a bias. The textbook later adds a bias (excess-16) so negative exponents fit. If an exam question gives a bias, add it to the exponent before writing the field."},
    {h:"IEEE 754 single precision, step by step"},
    {ol:["Write the number in binary.","Normalise to **1.xxx × 2ᵉ**.","Sign bit: 0 for +, 1 for −.","Exponent field = e + **127**, in 8 bits.","Significand field = the bits **after** the leading 1 (the 1 is implied), padded to 23 bits."]},
    {table:{head:["Number","Normalised","Sign","Exponent (e + 127)","Significand","Hex"],rows:[["4.5 = 100.1₂","1.001 × 2²","0","129 = 10000001","001000…","**40900000**"],["−6.75 = 110.11₂","1.1011 × 2²","1","129 = 10000001","1011000…","**C0D80000**"],["0.15625 = 0.00101₂","1.01 × 2⁻³","0","124 = 01111100","01000…","**3E200000**"]]}},
    {note:"Trap: the slide writes 4.5 = .1001 × 2³ (the Simple Model's style) and = 1.001 × 2² (IEEE style). Same number, different normalisation. IEEE always uses 1.xxx, and the 1 is **not stored**."}
  ],
  example:[
    "Decode 0xC1200000: 1100 0001 0010 0000 … → sign 1, exponent 10000010 = 130 → e = 3, significand 0100… → 1.01₂ = 1.25. Value = −1.25 × 2³ = **−10**."
  ],
  exercises:[
    {q:"Give the field sizes and the bias of IEEE 754 single and double precision.",a:["Single (32 bits): 1 sign, 8 exponent, bias 127, 23 significand. Double (64 bits): 1 sign, 11 exponent, bias 1023, 52 significand."]},
    {q:"Encode 12.25 in IEEE 754 single precision. Give the fields and the hex.",a:["12.25 = 1100.01₂ = 1.10001 × 2³. Sign 0, exponent 3 + 127 = 130 = 10000010, significand 10001000…","0 10000010 10001000000000000000000 = **0x41440000**."]},
    {q:"Encode −0.75 in IEEE 754 single precision.",a:["0.75 = 0.11₂ = 1.1 × 2⁻¹. Sign 1, exponent −1 + 127 = 126 = 01111110, significand 1000…","1 01111110 1000… = **0xBF400000**."]},
    {q:"Express 20 in the 14-bit Simple Model (1 sign, 5 exponent, 8 significand, form 0.1xxx × 2ⁿ, no bias).",a:["20 = 10100₂ = 0.10100 × 2⁵. Sign 0, exponent 00101, significand 10100000.","**0 00101 10100000**."]},
    {q:"What does \"implied 1\" mean and what does it gain?",a:["In normalised IEEE numbers the significand always starts with 1., so that 1 is not stored. The format gets **one extra bit of precision** for free."]},
    {q:"Decode the IEEE single-precision value 0x40A00000.",a:["0100 0000 1010 0000… → sign 0, exponent 10000001 = 129 → e = 2, significand 0100… → 1.01₂ = 1.25. Value = 1.25 × 4 = **5**."]}
  ],
  real:"In JavaScript, 0.1 + 0.2 shows 0.30000000000000004 because 0.1 has no exact binary fraction; it is stored as the nearest IEEE double.",
  visual:[{bitfield:{fields:[{name:"sign",w:1,val:"1"},{name:"exponent (bias 127)",w:8,val:"10000001"},{name:"significand (23)",w:23,val:"1011000…0"}],hex:"C0D80000 = −6.75",cap:"IEEE 754 single precision: −6.75 = −1.1011 × 2²."}}]
},

{ id:"D4", part:"Data representation", title:"Character codes and parity",
  nutshell:"Characters become bit patterns through a **character code**. **BCD** (4 bits per decimal digit, IBM 1950s–60s) → **EBCDIC** (8-bit, 1964, IBM mainframes) → **ASCII** (7-bit, from telex codes) → **Unicode** (16-bit in the slides, every language; its lowest codes are ASCII). A **parity bit** makes the number of 1s even (or odd) so single-bit errors can be detected.",
  explain:[
    {table:{head:["Code","Bits","Notes"],rows:[["**BCD** (binary-coded decimal)","4 per digit","8421 weights: 0 = 0000 … 9 = 1001; IBM mainframes, 1950s–1960s"],["**EBCDIC**","8","Extended BCD Interchange Code, 1964; upper and lower case, punctuation, control characters; based on punched-card codes; still on IBM mainframes"],["**ASCII**","7","American Standard Code for Information Interchange; based on telecommunications (telex) codes; dominant outside IBM mainframes"],["**Unicode**","16 (slide)","encodes the characters of every language; Java's default; codespace in six parts, the first for Western alphabets (English, Greek, Russian); lowest codes = ASCII, highest = user-defined"]]}},
    "Useful ASCII values: '0' = 48, 'A' = 65, 'a' = 97 (lower case = upper case + 32). 'O' = 79 = 01001111, 'K' = 75 = 01001011 (the UART example).",
    {h:"Parity"},
    {ul:["**Even parity**: if the data has an **odd** number of 1s, the parity bit is 1, making the total even. If the count is already even, the parity bit is 0.","**Odd parity**: the reverse — the parity bit makes the total number of 1s odd."]},
    "The receiver counts the 1s again. A mismatch means an error. Parity **detects** any single-bit error but cannot say **which** bit, and misses two flipped bits.",
    {note:"BCD is not binary: 25 in BCD is 0010 0101 (one nibble per decimal digit), but 25 in binary is 11001."}
  ],
  example:[
    "Send 'K' = 1001011 (7-bit ASCII, four 1s) with even parity: the count is already even, so the parity bit is **0**. With odd parity it would be **1**."
  ],
  exercises:[
    {q:"Write 739 in BCD and in binary.",a:["BCD: **0111 0011 1001**. Binary: 739 = 512 + 128 + 64 + 32 + 2 + 1 = **1011100011**."]},
    {q:"Put BCD, ASCII, EBCDIC and Unicode in historical order and give the bit width the slides use for each.",a:["BCD (4 bits per digit) → EBCDIC (8 bits, 1964) → ASCII (7 bits) → Unicode (16 bits). (ASCII was standardised in 1963, about the same time as EBCDIC; the slides present it as the replacement for 6-bit codes outside IBM.)"]},
    {q:"Find the even and the odd parity bit for 1101001 and for 0110110.",a:["1101001 has four 1s → even parity **0**, odd parity **1**. 0110110 has four 1s → even **0**, odd **1**."]},
    {q:"A receiver uses even parity and gets the 8 bits 10110111. Is there an error?",a:["Count the 1s: 1+0+1+1+0+1+1+1 = 6, which is even, so **no error detected**. (Two flipped bits would also give an even count, so parity cannot be sure.)"]},
    {q:"What is the ASCII code of 'G' in decimal and binary, and of 'g'?",a:["'A' = 65, so 'G' = 71 = **1000111**. 'g' = 71 + 32 = **103** = 1100111."]}
  ],
  real:"Every emoji is a Unicode character. 😀 is U+1F600 — beyond 16 bits, which is why modern Unicode goes up to 21 bits and uses encodings such as UTF-8.",
  visual:[{bitfield:{fields:[{name:"start",w:1,val:"0"},{name:"'K' = 1001011 (7 bits)",w:7,val:"1101001 (LSB first)"},{name:"parity (even)",w:1,val:"0"},{name:"stop",w:1,val:"1"}],cap:"Parity on the wire: a 7E1 UART frame carrying 'K', bits sent least significant first."}}],
  tools:["base"]
},

{ id:"L1", part:"Digital logic", title:"Boolean algebra: operators, identities, DeMorgan, canonical forms",
  nutshell:"**Boolean algebra** works on variables that are 0 or 1 with **AND** (product, ·), **OR** (sum, +) and **NOT** (overbar or prime x'). Precedence: **NOT, then AND, then OR**. Identities and **DeMorgan's law** — (xy)' = x' + y', (x + y)' = x'y' — simplify expressions. Canonical forms: **sum of products (SOP)** and **product of sums (POS)**.",
  explain:[
    "George Boole proposed in the 19th century that logical thought could be written as equations. John Atanasoff and **Claude Shannon** saw that computers are implementations of Boole's laws.",
    "A **Boolean function** has at least one Boolean variable, at least one operator, and inputs from {0, 1}; its output is in {0, 1}. A **truth table** describes it completely.",
    {table:{head:["Identity","AND form","OR form"],rows:[["Identity","1x = x","0 + x = x"],["Null (domination)","0x = 0","1 + x = 1"],["Idempotent","xx = x","x + x = x"],["Inverse","xx' = 0","x + x' = 1"],["Commutative","xy = yx","x + y = y + x"],["Associative","(xy)z = x(yz)","(x + y) + z = x + (y + z)"],["Distributive","x + yz = (x + y)(x + z)","x(y + z) = xy + xz"],["Absorption","x(x + y) = x","x + xy = x"],["DeMorgan","(xy)' = x' + y'","(x + y)' = x'y'"],["Double complement","(x')' = x",""]]}},
    {h:"DeMorgan for a whole function"},
    "To complement a function: **replace each variable by its complement and swap AND with OR**. (x + y'z)' = x'(y + z').",
    {h:"Canonical SOP from a truth table"},
    "Take each row where F = 1, write the AND of the variables (complemented where the variable is 0), and OR these terms together. The result is canonical, **not** necessarily simplest.",
    {note:"Precedence trap: x + yz means x + (yz), because AND comes before OR. And (xy)' is **not** x'y' — that is the most common DeMorgan mistake."}
  ],
  example:[
    "Simplify F = x'yz + x'yz' + xz. First two terms: x'y(z + z') = x'y·1 = x'y (distributive, inverse, identity). So **F = x'y + xz**.",
    {tt:"¬x∧y∧z ∨ ¬x∧y∧¬z ∨ x∧z",vs:"¬x∧y ∨ x∧z",verdict:true}
  ],
  exercises:[
    {q:"Evaluate F = x + y'z for x = 0, y = 1, z = 1. Then for x = 0, y = 0, z = 1.",a:["NOT first, then AND, then OR. (0,1,1): y' = 0, y'z = 0, F = 0 + 0 = **0**. (0,0,1): y' = 1, y'z = 1, F = **1**."]},
    {q:"Use DeMorgan's law to find the complement of F = xy + z'.",a:["F' = (xy + z')' = (xy)'·(z')' = **(x' + y')z**."]},
    {q:"Simplify x(x' + y) and name each law.",a:["x(x' + y) = xx' + xy (distributive) = 0 + xy (inverse) = **xy** (identity)."]},
    {q:"F(x, y, z) is 1 exactly on the rows 011, 101 and 111. Write F in canonical SOP form.",a:["**F = x'yz + xy'z + xyz**. (It simplifies to yz + xz = z(x + y), but the canonical form keeps one term per row.)"]},
    {q:"Prove the absorption law x + xy = x with the other identities.",a:["x + xy = x·1 + xy (identity) = x(1 + y) (distributive) = x·1 (null) = **x** (identity)."]}
  ],
  real:"A search filter like \"(price < 50 AND in stock) OR on sale\" is a Boolean function; databases rewrite such conditions with these same laws to run them faster.",
  visual:[{tt:"¬(x ∨ y)",vs:"¬x ∧ ¬y",verdict:true},"The truth table proves DeMorgan: (x + y)' and x'y' agree on every row. In the table ∧ is AND, ∨ is OR and ¬ is NOT."]
},

{ id:"L2", part:"Digital logic", title:"Logic gates and universal gates",
  nutshell:"A **gate** is an electronic device that implements a Boolean operator (built from one to six transistors). Basic gates: **AND, OR, NOT**; plus **XOR** (1 when the inputs differ). **NAND** and **NOR** are **universal**: any Boolean function can be built from only NAND gates, or only NOR gates, and they are cheap to make.",
  explain:[
    {gates:{list:["AND","OR","NOT","XOR","NAND","NOR"]}},
    "XOR (⊕) is 1 **only when the inputs differ**. It is used in **adders** and **parity checkers**.",
    "Gates can have more than two inputs and sometimes a second output carrying the complement. **Integrated circuits** hold collections of gates for a purpose.",
    {h:"Why NAND is universal"},
    {ul:["NOT x = NAND(x, x).","x AND y = NOT(NAND(x, y)) = NAND(NAND(x, y), NAND(x, y)).","x OR y = NAND(x', y') = NAND(NAND(x, x), NAND(y, y))."]},
    "We simplify Boolean expressions so the circuit needs **fewer gates**: cheaper, smaller, faster."
  ],
  example:[
    "Draw F = x + y'z as a circuit: one NOT gate for y', one AND gate for y'·z, one OR gate for x + (y'z). Three gates. The circuit is just the expression with NOT, AND, OR in order of precedence."
  ],
  exercises:[
    {q:"Give the truth tables of XOR and NAND.",a:["XOR: 00→0, 01→1, 10→1, 11→0. NAND: 00→1, 01→1, 10→1, 11→0."]},
    {q:"Why are NAND and NOR called universal gates?",a:["Any Boolean function can be built using **only NAND** gates, or **only NOR** gates, because NOT, AND and OR can all be made from them. They are also inexpensive to manufacture."]},
    {q:"Build NOT x and x OR y using only NOR gates.",a:["NOT x = NOR(x, x). x OR y = NOT(NOR(x, y)) = NOR(NOR(x, y), NOR(x, y))."]},
    {q:"How many gates of each type do you need to build F = xy' + z directly?",a:["1 NOT (y'), 1 AND (x·y'), 1 OR (+ z): **three gates**."]},
    {q:"Which gate outputs 1 when exactly one of its two inputs is 1, and where is it used?",a:["**XOR**. Used in half and full adders (the sum bit) and in parity checkers."]}
  ],
  real:"The flash memory in your phone is mostly NAND flash — named after the NAND structure of its memory cells.",
  visual:[CIRC.exprXYZ(),CIRC.nandUniversal("x","y"),{gates:{list:["NAND","NOR","XOR"],cap:"The two universal gates and XOR."}}]
},

{ id:"L3", part:"Digital logic", title:"Combinational circuits: adders, decoders, multiplexers",
  nutshell:"A **combinational circuit**'s output depends only on its **current inputs** (almost instantly). Key examples: the **half adder** (sum = x ⊕ y, carry = xy), the **full adder** (adds a carry-in too), the **ripple-carry adder** (full adders in a chain), the **decoder** (n inputs select one of 2ⁿ outputs) and the **multiplexer** (log₂n select lines choose one of n inputs).",
  explain:[
    {h:"Half adder and full adder"},
    {table:{head:["x","y","Sum","Carry"],rows:[["0","0","0","0"],["0","1","1","0"],["1","0","1","0"],["1","1","0","1"]]}},
    "Half adder: **Sum = x ⊕ y, Carry = xy**. Full adder (inputs x, y and carry-in z): **Sum = x ⊕ y ⊕ z, Carry = xy + z(x ⊕ y)** — two half adders plus an OR gate.",
    "**Ripple-carry adder**: n full adders in series; each carry ripples to the next. Simple but slow for many bits, so modern systems use faster adders.",
    {h:"Decoder"},
    "An n-input decoder has 2ⁿ outputs; exactly one is 1, the one whose number matches the input. Used to **select a memory location** from the address on the bus.",
    {h:"Multiplexer (MUX)"},
    "The opposite of a decoder: it selects **one input** out of several and passes it to the single output. To choose among n inputs it needs **log₂ n** control (select) lines. A 4-to-1 MUX has 2 select lines: S₁S₀ = 00 → I₀, 01 → I₁, 10 → I₂, 11 → I₃.",
    "A **shifter** moves the bits of a word one position left or right, chosen by a control line S.",
    {note:"Decoder vs MUX, the swap trap: a **decoder** turns n bits into one active line out of 2ⁿ. A **MUX** uses select bits to pick one data input and send it out."}
  ],
  example:[
    "2-to-4 decoder with inputs x = 0, y = 1 (x is the high bit): the binary number xy = 01 = 1, so **output line 1** is enabled. 4-to-1 MUX with S₀ = 1, S₁ = 0: S₁S₀ = 01 = 1, so **input I₁** goes to the output."
  ],
  exercises:[{q:"Draw a 2-to-4 decoder and a 4-to-1 multiplexer at gate level.",a:[CIRC.decoder2("x","y","Decoder (answer): inverters plus one AND per minterm."),CIRC.mux4("Multiplexer (answer): one AND per data line, one OR.")]},{q:"Draw a half adder and a full adder at gate level.",a:["Half adder: XOR for the sum, AND for the carry.",CIRC.halfAdder("x","y","Half adder (answer)."),"Full adder: two XORs for the sum; two ANDs and an OR for the carry.",CIRC.fullAdder("x","y","z","Full adder (answer).")]},
    {q:"Write the Boolean expressions of a half adder and of a full adder.",a:["Half adder: Sum = x ⊕ y, Carry = xy. Full adder: Sum = x ⊕ y ⊕ z, Carry = xy + z(x ⊕ y) (equivalently xy + xz + yz)."]},
    {q:"Full adder inputs x = 1, y = 1, carry-in = 1. Give Sum and Carry.",a:["1 + 1 + 1 = 3 = 11₂: **Sum = 1, Carry = 1**."]},
    {q:"How many outputs does a decoder with 5 inputs have? How many select lines does a 32-to-1 multiplexer need?",a:["2⁵ = **32 outputs**. log₂ 32 = **5 select lines**."]},
    {q:"A 3-to-8 decoder receives x = 1, y = 1, z = 0 (x is the high bit). Which output is 1?",a:["110₂ = 6: **output 6**."]},
    {q:"An 8-to-1 MUX has select lines S₂S₁S₀ = 101. Which input reaches the output?",a:["101₂ = 5: **input I₅**."]},
    {q:"Why is a ripple-carry adder slow for 64-bit numbers?",a:["Each full adder must wait for the carry from the one before it, so the carry ripples through all 64 stages before the top bits are correct."]}
  ],
  real:"Every memory chip contains decoders: the address bits you send pick exactly one row out of millions, the same way a 2-to-4 decoder picks one of four lines.",
  visual:[CIRC.halfAdder("x","y"),CIRC.fullAdder("x","y","z"),CIRC.decoder2("x","y"),CIRC.mux4(),{blocks:{w:330,h:150,nodes:[{id:"x",label:"x",x:6,y:20,w:40,h:30},{id:"y",label:"y",x:6,y:90,w:40,h:30},{id:"xor",label:"XOR",x:120,y:14,w:70,h:40,hi:1},{id:"and",label:"AND",x:120,y:86,w:70,h:40},{id:"s",label:"Sum",x:256,y:18,w:66,h:32},{id:"c",label:"Carry",x:256,y:90,w:66,h:32}],wires:[["x","xor"],["y","xor"],["x","and"],["y","and"],["xor","s"],["and","c"]],cap:"Half adder: one XOR for the sum, one AND for the carry."}}]
},

{ id:"L4", part:"Digital logic", title:"Sequential circuits: clocks and flip-flops",
  nutshell:"A **sequential circuit**'s output depends on its inputs **and its current state** — it remembers. It changes state only when the **clock** ticks (**edge-triggered**: on the rising or falling edge; **level-triggered**: while the clock is high or low). Memory comes from **feedback**. The flip-flops to know: **SR, JK, D**. The **D flip-flop** is the basic cell of computer memory.",
  explain:[
    "**Feedback**: an output looped back to an input. In the simplest loop, if Q is 0 it stays 0, and if it is 1 it stays 1 — that is one stored bit.",
    {table:{head:["Inputs","SR: Q(t+1)","JK: Q(t+1)"],rows:[["0 0","Q(t) (no change)","Q(t) (no change)"],["0 1","0 (reset)","0 (reset)"],["1 0","1 (set)","1 (set)"],["1 1","**undefined** (unstable)","**Q(t)'** (toggle)"]]}},
    "Q(t) is the output now; Q(t+1) is the output after the next clock pulse. The SR flip-flop really has three inputs (S, R and Q), and S = R = 1 makes it **unstable**. The **JK** flip-flop (named in honour of **Jack Kilby**) fixes this: J = K = 1 **toggles** the output.",
    "**D flip-flop**: Q(t+1) = D. The output only changes when D changes; it stores whatever D was at the clock edge. Four D flip-flops side by side form a **4-bit register**.",
    "**Binary counter** (slide wording): the low-order bit is complemented at each clock pulse; whenever it changes from 0 to 1, the next bit is complemented, and so on through the other flip-flops. Counting up from 000 it shows 001, 010, 011, … and wraps after 111.",
    {note:"Combinational vs sequential is the core distinction: an adder (combinational) forgets; a register (sequential) remembers and needs a clock."}
  ],
  example:[
    "A JK flip-flop starts with Q = 0. Clock pulses with (J, K) = (1, 0), (1, 1), (1, 1), (0, 0), (0, 1): Q becomes 1 (set), 0 (toggle), 1 (toggle), 1 (hold), 0 (reset)."
  ],
  exercises:[
    {q:"What is the difference between combinational and sequential circuits? Give one example of each.",a:["Combinational: output depends only on current inputs, no memory (adder, decoder, MUX). Sequential: output depends on inputs and the stored state, changes on the clock (flip-flop, register, counter)."]},
    {q:"Explain edge-triggered and level-triggered.",a:["Edge-triggered circuits change state on the **rising or falling edge** of the clock pulse. Level-triggered circuits change when the clock voltage is at its **high (or low) level**."]},
    {q:"Why is S = R = 1 a problem for the SR flip-flop, and how does the JK flip-flop solve it?",a:["S = R = 1 makes the SR flip-flop unstable: its next state is undefined. The JK flip-flop makes J = K = 1 a defined operation: the output **toggles** (Q becomes Q')."]},
    {q:"A D flip-flop has Q = 1. The clock ticks with D = 0, then D = 0, then D = 1. Give Q after each tick.",a:["Q(t+1) = D: **0, 0, 1**."]},
    {q:"Which flip-flop is the fundamental circuit of computer memory, and how is a 4-bit register built?",a:["The **D flip-flop**. A 4-bit register is four D flip-flops sharing the same clock, one per bit."]},
    {q:"A 3-bit binary counter starts at 000. What does it show after 5 clock pulses? After 9?",a:["5 → **101**. 9 mod 8 = 1 → **001** (it wraps around after 111)."]}
  ],
  real:"The registers inside a CPU and its cache memory (SRAM) are built from flip-flop-like cells, clocked billions of times a second.",
  visual:[CIRC.srLatch(),{blocks:{w:320,h:130,nodes:[{id:"d",label:"D",x:6,y:20,w:50,h:32},{id:"clk",label:"clock",x:6,y:78,w:50,h:32},{id:"ff",label:"D flip-flop\nQ(t+1) = D",x:110,y:24,w:110,h:70,hi:1},{id:"q",label:"Q",x:264,y:42,w:50,h:32}],wires:[["d","ff"],["clk","ff","edge"],["ff","q"]],cap:"A D flip-flop copies D to Q at each clock edge and holds it until the next one."}}]
}
);
