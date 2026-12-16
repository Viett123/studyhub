/* Part 1 tutor course: Lec2–Lec7 built around the lecturer's own questions (the "Question:" prompts,
   Quick Review Questions, "Exercise:" slides) and the two Boolean sheets. All minimal forms checked
   with sympy and the hub's Quine–McCluskey solver; K-maps re-read from the slide images. */
(function(){
var C=window.CIRC||{};
window.TOPICS = window.TOPICS || [];
window.TOPICS.push.apply(window.TOPICS, [

{ id:"W1", part:"Part 1 course (review)", title:"Review 1 (Lec2): number systems, signed numbers, floating point, parity",
  nutshell:"Five skills from Lec2, each with a fixed recipe: **convert** (divide by R for the integer part, multiply by R for the fraction), **negate** (sign-magnitude: flip the sign bit; 1s: invert all bits; 2s: invert and add 1), **add/subtract** (1s: add the end-around carry; 2s: drop the carry), **detect overflow** (two operands with the same sign give a result with the other sign), **normalise floating point** (0.1… × 2ᵉ).",
  explain:[
    {h:"Ranges for n bits (the slide's Question)"},
    {table:{head:["System","Range","Zeros"],rows:[["Unsigned","0 … 2ⁿ − 1","one"],["Sign-magnitude","−(2ⁿ⁻¹ − 1) … +(2ⁿ⁻¹ − 1)","two (+0, −0)"],["1s complement","−(2ⁿ⁻¹ − 1) … +(2ⁿ⁻¹ − 1)","two"],["2s complement","−2ⁿ⁻¹ … +(2ⁿ⁻¹ − 1)","one"]]}},
    {h:"Add and subtract: the two algorithms"},
    {ol:["1s complement: add; if there is a carry out of the MSB, **add 1** to the result (end-around carry).","2s complement: add; **ignore** the carry out of the MSB.","A − B = A + (−B) in both.","Overflow: positive + positive gives negative, or negative + negative gives positive. (2s: carry into MSB ≠ carry out of MSB.)"]},
    {h:"Floating point, the lecture's format"},
    "1 sign bit, **5-bit normalised mantissa** (0.1xxxx, the first bit after the point is 1), **4-bit exponent** in 1s or 2s complement. Steps: convert to binary → shift the point until the number is 0.1… × 2ᵉ → write sign, the 5 mantissa bits, then e in 4 bits."
  ],
  example:["**Slide:** −6.5 = −110.1₂ = −0.1101 × 2³ → sign 1, mantissa 11010, exponent +3 = 0011 → **1 11010 0011**.",
    "**Slide:** 0.1875 = 0.0011₂ = 0.11 × 2⁻² → sign 0, mantissa 11000, exponent −2 = **1101** (1s complement) or **1110** (2s complement)."],
  exercises:[
    {src:"Lec2 Question",q:"Lec2 question: for an n-bit sign-and-magnitude representation, what is the range? Check with n = 8.",a:["**−(2ⁿ⁻¹ − 1) to +(2ⁿ⁻¹ − 1)**. n = 8: −127 to +127 (and two zeros: 00000000 and 10000000)."]},
    {src:"Lec2 slide",q:"Negate in sign-magnitude: 00100001 and 10000101. Then write −12 in 8-bit 1s complement (slide example).",hint:"1s complement: −x = 2ⁿ − x − 1, or just invert every bit of +12 = 00001100.",a:["00100001 (33) → **10100001** (−33). 10000101 (−5) → **00000101** (+5).","−12 = 2⁸ − 12 − 1 = 243 = **11110011**."]},
    {src:"Lec2 slide",q:"4-bit 1s complement (slide): compute and say if any overflow: +3 + +4, +5 + −5, −2 + −5, −3 + −7.",hint:"Write −2 = 1101, −5 = 1010, −3 = 1100, −7 = 1000. Add, then add the end-around carry if there is one.",a:["0011 + 0100 = **0111** (+7).","0101 + 1010 = **1111** (−0: the 1s complement minus zero).","1101 + 1010 = 1 0111 → 0111 + 1 = **1000** (−7). No overflow.","1100 + 1000 = 1 0100 → 0100 + 1 = **0101** (+5). **Overflow**: −10 is outside −7…+7, two negatives gave a positive."]},
    {src:"Lec2 Question",q:"Slide question \"Which of the above is/are overflow(s)?\" (4-bit 2s complement): +3 + +4 = 0111; −2 + −6 = 1110 + 1010; +6 + −3 = 0110 + 1101; +4 + −7 = 0100 + 1001; and the next slide: −3 + −6 = 1101 + 1010; +5 + +6 = 0101 + 0110.",hint:"Range is −8 … +7. Only same-sign operands can overflow.",a:["−2 + −6 = 1 1000 → **1000 = −8**: fits, **no overflow**. +6 + −3 = 1 0011 → 0011 = +3, no overflow. +4 + −7 = 1101 = −3, no overflow. +3 + +4 = +7, no overflow.","**Overflows:** −3 + −6 = 1 0111 → 0111 = +7 (should be −9); +5 + +6 = 1011 = −5 (should be +11)."]},
    {q:"Same style: 8-bit 2s complement. Compute 01110000 + 00110000 and 10010000 + 11110000. Overflow?",a:["112 + 48 = 160 > 127: 10100000 = −96 → **overflow** (positive + positive gave negative).","−112 + (−16) = −128: 1 10000000 → 10000000 = −128 → **no overflow** (−128 is in range)."]},
    {src:"Lec2 slide",q:"Express −6.5 and 0.1875 in the lecture's format (1-bit sign, 5-bit normalised mantissa, 4-bit exponent in 2s complement). Then do 3.75 the same way.",hint:"3.75 = 11.11₂.",a:["−6.5: **1 11010 0011**. 0.1875: **0 11000 1110**.","3.75 = 11.11₂ = 0.1111 × 2² → **0 11110 0010**."]},
    {src:"Lec2 slide",q:"(234)₁₀ in BCD and in binary (slide). Why is BCD easy to convert but bad for arithmetic?",a:["BCD: **0010 0011 0100** (12 bits). Binary: **11101010** (8 bits).","Each decimal digit maps to 4 bits directly, but BCD wastes 6 of the 16 codes and adding needs correction (+6) when a digit exceeds 9."]},
    {src:"Lec2 slide",q:"Odd parity: give the parity bit for 1011011 and 1011100. With odd parity, is 10011 → 10001 detected? 10011 → 10101?",hint:"Odd parity: the total number of 1s, including the parity bit, must be odd.",a:["1011011 has five 1s (odd) → parity **0**. 1011100 has four 1s → parity **1**.","10011 → 10001: one bit flipped, the count goes from 3 to 2 (even) → **detected**. 10011 → 10101: two bits flipped, count stays 3 → **not detected** (parity catches odd numbers of errors only)."]}
  ],
  tools:["base","signed"],
  real:"Every int in C or Java is 2s complement, and an overflow silently wraps exactly like +5 + +6 = −5 in 4 bits.",
  visual:[{table:{head:["4-bit","Unsigned","Sign-mag","1s","2s"],rows:[["0111","7","+7","+7","+7"],["1000","8","−0","−7","−8"],["1001","9","−1","−6","−7"],["1111","15","−7","−0","−1"]]}}]
},

{ id:"W2", part:"Part 1 course (review)", title:"Review 2 (Lec3 + Sheet I): Boolean algebra and algebraic simplification",
  nutshell:"Simplify with a small toolbox, in this order: **(1) factor out a common literal**, **(2) X + X'Y = X + Y** and **X + XY = X** (absorption), **(3) consensus: XY + X'Z + YZ = XY + X'Z** (YZ is redundant), **(4) De Morgan to push NOTs down to single variables**. Minterms/maxterms: **F = Σm(…)** lists the 1-rows, **F = ΠM(…)** the 0-rows, so Σm and ΠM use complementary index sets.",
  explain:[
    {h:"The laws you use most"},
    {table:{head:["Name","Law"],rows:[["Absorption","X + XY = X;  X(X + Y) = X"],["Simplification","X + X'Y = X + Y;  X(X' + Y) = XY"],["Consensus","XY + X'Z + YZ = XY + X'Z"],["De Morgan","(X + Y)' = X'Y';  (XY)' = X' + Y'"],["Distributive (OR over AND)","X + YZ = (X + Y)(X + Z)"]]}},
    {note:"Exam habit: name the law at each step (\"absorption\", \"consensus\"). The lecturer gives marks for the steps, and a K-map at the end is a fast check of your answer."},
    {h:"Slide proof: absorption X + XY = X"},
    "X + XY = X·1 + X·Y = X(1 + Y) = X·1 = X."
  ],
  example:["**Slide:** F2 = Σm(1,4,5,6,7) = ΠM(0,2,3): the maxterm list is every index **not** in the minterm list.",
    {kmap:{vars:["A","B","C"],ones:[1,4,5,6,7],groups:[{cells:[4,5,6,7],label:"A"},{cells:[1,5],label:"B'C"}],cap:"F2 = A + B'C (checked)."}}],
  exercises:[
    {src:"Sheet I.1",q:"Sheet I.1: simplify F = AB + AC' + ABC' + AB'C.",hint:["Every term contains A: factor it out.","Inside the bracket: B + C' + BC' + B'C. Absorption removes BC'; then C' + B'C = C' + B'."],a:["F = A(B + C' + BC' + B'C) = A(B + C' + B'C)  (absorption: C' + BC' = C')","= A(B + C' + B')  (C' + C·B' = C' + B')","= A(1) = **A**. Check: F = Σm(4,5,6,7)."]},
    {src:"Sheet I.2",q:"Sheet I.2: simplify F = (A + B)(A + B' + C)(A' + C).",hint:["(A + B)(A + B' + C) = A + B(B' + C) by the distributive law.","Then multiply out with (A' + C) and use consensus."],a:["(A + B)(A + B' + C) = A + B(B' + C) = A + BC.","(A + BC)(A' + C) = AA' + AC + A'BC + BC = AC + BC(A' + 1) = AC + BC = **C(A + B)**. Minterms 3, 5, 7."]},
    {src:"Sheet I.3",q:"Sheet I.3: simplify F = AB + A'C + BC + AD + A'D.",hint:"Two moves: consensus on AB + A'C + BC, and factoring AD + A'D.",a:["BC is the consensus of AB and A'C → remove it.","AD + A'D = D(A + A') = D.","F = **AB + A'C + D**."]},
    {src:"Sheet I.4",q:"Sheet I.4: simplify F = (A + B)'C + A(B + C)' + A'(B + C) + ABC' + (A' + B)(A + C').",hint:"Long: list the minterms (truth table) and use a K-map instead. Which row is 0?",a:["Truth table: F = 1 everywhere except **ABC = 101** (A = 1, B = 0, C = 1): F = Σm(0,1,2,3,4,6,7) = ΠM(5).","So F = **A' + B + C'** (one maxterm). Lesson: when algebra gets long, a truth table of 8 rows is faster and safer."]},
    {src:"Sheet I.5",q:"Sheet I.5: F(A,B,C) = Σm(0,2,3,5,6,7): minimal SOP.",a:[{kmap:{vars:["A","B","C"],ones:[0,2,3,5,6,7],groups:[{cells:[2,3,6,7],label:"B"},{cells:[5,7],label:"AC"},{cells:[0,2],label:"A'C'"}]}},"F = **B + AC + A'C'**."]},
    {src:"Sheet I.6",q:"Sheet I.6: F(A,B,C,D) = Σm(0,1,2,3,5,7,8,10,11,14,15): minimal SOP.",a:[{kmap:{vars:["A","B","C","D"],ones:[0,1,2,3,5,7,8,10,11,14,15],groups:[{cells:[0,2,8,10],label:"B'D'"},{cells:[1,3,5,7],label:"A'D"},{cells:[10,11,14,15],label:"AC"}]}},"F = **B'D' + A'D + AC** (3 groups of 4)."]},
    {src:"Lec5 Example 1",q:"Lecture example: simplify (x + y)(x + y')(x' + z).",a:["(x + y)(x + y') = x + yy' = x. Then x(x' + z) = xx' + xz = **xz**."]},
    {q:"Use De Morgan: write the complement of F = AB' + C'D in SOP.",a:["F' = (AB')'·(C'D)' = (A' + B)(C + D') = **A'C + A'D' + BC + BD'**."]}
  ],
  tools:["kmap"],
  real:"Each removed literal is one fewer gate input on a chip; synthesis tools run exactly these laws (plus K-map-like algorithms) on millions of gates.",
  visual:[{table:{head:["A B C","m","M"],rows:[["000","m0 = A'B'C'","M0 = A + B + C"],["001","m1 = A'B'C","M1 = A + B + C'"],["101","m5 = AB'C","M5 = A' + B + C'"],["111","m7 = ABC","M7 = A' + B' + C'"]]}},"A minterm uses the variable where the bit is 1; a maxterm uses it where the bit is 0."]
},

{ id:"W3", part:"Part 1 course (review)", title:"Review 3 (Lec4): circuits from expressions, NAND/NOR-only circuits",
  nutshell:"**Expression → circuit:** NOTs first, then one AND gate per product term, then one OR gate. **Circuit → expression:** label every gate output from left to right. **SOP → NAND–NAND** (replace every AND and the OR by NAND, same wiring; a single literal into the OR gets inverted). **POS → NOR–NOR** (the same idea for OR–AND). NAND alone (or NOR alone) can build NOT, AND, OR: they are **universal**.",
  explain:[
    {h:"The universal-gate tricks (slide proofs)"},
    {table:{head:["Gate","With NAND only","With NOR only"],rows:[["NOT x","x NAND x","x NOR x"],["x AND y","(x NAND y) NAND (x NAND y)","(x NOR x) NOR (y NOR y)"],["x OR y","(x NAND x) NAND (y NAND y)","(x NOR y) NOR (x NOR y)"]]}},
    {h:"Why NAND–NAND works for SOP"},
    "F = AB + C'D + E = ((AB)'·(C'D)'·E')' by De Morgan. So: first level NANDs make (AB)' and (C'D)'; the lone literal E enters the output NAND as **E'**; the output NAND gives F.",
    {note:"The slide's PLA and ROM pages are recognition only: a PLA = programmable AND array + OR array (only the product terms you program); a ROM = full decoder of all minterms + OR array (any function, more hardware)."}
  ],
  example:["**Slide:** F = AB + C'D + E. AND–OR on the left, NAND–NAND on the right: same layout, every gate replaced, and E inverted.",
    C.sop?C.sop({w:560,h:250,railGap:34,inputs:[{n:"A"},{n:"B"},{n:"C",neg:true},{n:"D"},{n:"E",neg:true}],gates:[{id:"g1",t:"NAND",x:360,y:70,in:["A","B"],lab:"(AB)'"},{id:"g2",t:"NAND",x:360,y:145,in:["C'","D"],lab:"(C'D)'"},{id:"f",t:"NAND",x:480,y:150,in:[{s:"g1"},{s:"g2"},"E'"],lab:"F"}],outs:[{n:"F",s:"f"}],cap:"F = AB + C'D + E as NAND–NAND. Toggle inputs: F matches AB + C'D + E for all 32 rows."}):"F = ((AB)'(C'D)'E')'"],
  exercises:[
    {src:"Lec4 slide",q:"Draw F1 = xyz', F2 = x + y'z and F3 = xy' + x'z (slide examples). How many gates of each type?",a:["F1: 1 NOT (z), one 3-input AND.","F2: 1 NOT (y), one AND (y'z), one OR.","F3: 2 NOTs (x', y'), two ANDs, one OR."]},
    {src:"Lec4 slide",q:"Slide proof: build NOT, AND and OR using only NAND gates. Then only NOR gates.",a:["See the table in the explanation: NOT = x NAND x; AND = NOT of NAND; OR = NAND of the two inverted inputs. NOR: NOT = x NOR x; OR = NOT of NOR; AND = NOR of the two inverted inputs."]},
    {src:"Lec4 slide",q:"Implement G = (A + B)(C' + D)E with NOR gates only.",hint:"POS → NOR–NOR: each sum becomes a NOR, the AND becomes a NOR, the lone literal E enters inverted.",a:["G = ((A + B)' + (C' + D)' + E')' → first level: NOR(A,B), NOR(C',D); E' (a NOR used as NOT); output: NOR of the three. 4 NOR gates (+1 for C' if needed)."]},
    {q:"Write the expression of a circuit where x and y go into a NAND, x and z go into a NOR, and both outputs go into an OR.",a:["F = (xy)' + (x + z)' = **x' + y' + x'z'** = x' + y' (absorption: x' + x'z' = x')."]},
    {q:"How many 2-input NAND gates for XOR, and why does the lecturer like NAND?",a:["**4** NANDs: t = (xy)', then x ⊕ y = (x·t)' NAND (y·t)'. NAND is the cheapest gate in CMOS (fewest transistors), and every function can be built from it alone."]}
  ],
  real:"Chip makers sell 74LS00 chips (slide): four 2-input NAND gates in one package; whole processors have been built from NANDs only.",
  visual:[C.nandUniversal?C.nandUniversal():{table:{head:["",""],rows:[["NAND","universal"]]}}]
},

{ id:"W4", part:"Part 1 course (review)", title:"Review 4 (Lec5): K-maps, prime implicants, minimal SOP and POS, don't-cares",
  nutshell:"K-map recipe: **(1) fill the 1s** (minterm index = row/column bits, Gray order 00 01 11 10), **(2) find every prime implicant** (largest groups of 1, 2, 4, 8 adjacent 1s, wrapping around the edges), **(3) take the essential PIs** (a PI that is the only cover for some 1), **(4) cover the remaining 1s with as few and as large PIs as possible**. **POS:** group the 0s to get F', then De Morgan. **Don't-cares X:** use them only if they make a group bigger.",
  explain:[
    {h:"Index of a cell"},
    "4 variables AB (columns) and CD (rows): the cell in column AB = 10 and row CD = 11 is **m11** (1011). Columns and rows go **00, 01, 11, 10**: only one bit changes between neighbours, and the first and last column are neighbours too.",
    {h:"Group size → literals (slide)"},
    {table:{head:["Cells","4-variable term has"],rows:[["1","4 literals"],["2","3 literals"],["4","2 literals"],["8","1 literal"],["16","the constant 1"]]}},
    {note:"An implicant is **essential** if it covers a 1 that no other prime implicant covers. Mark those first: they must be in every minimal answer."}
  ],
  example:["**Quick Review (2), 3-variable map:** F = Σm(0,1,2,5). PIs: a'b' (m0, m1), a'c' (m0, m2), b'c (m1, m5). Essential: **a'c'** (only cover of m2) and **b'c** (only cover of m5). They already cover everything: **F = a'c' + b'c**.",
    {kmap:{vars:["a","b","c"],ones:[0,1,2,5],groups:[{cells:[0,2],label:"a'c'"},{cells:[1,5],label:"b'c"}]}}],
  exercises:[
    {src:"Lec5 Quick Review (1)",q:"Quick Review (1): the 3-variable K-map has 1s at (a = 0, bc = 00), (a = 0, bc = 10) and (a = 1, bc = 01). Write F as a sum of minterms. Then draw the K-map of A(x, y, z) = xy + yz' + x'y'z.",hint:"Index = a b c as a binary number.",a:["F = **Σm(0, 2, 5)** (000, 010, 101).","A: xy → m6, m7; yz' → m2, m6; x'y'z → m1. So A = **Σm(1, 2, 6, 7)**: 1s at 001, 010, 110, 111."]},
    {src:"Lec5 Quick Review (2)",q:"Quick Review (2), 4-variable map: F = Σm(0,2,3,4,7,8,9,10,11,13,14). Identify all prime implicants and the essential ones.",hint:["Corners m0, m2, m8, m10 form B'D'.","Each of m4, m7, m13, m14 has only one PI covering it."],a:["PIs (7): **B'D', B'C, AB', A'C'D', A'CD, AC'D, ACD'**.","Essential (4): **A'C'D'** (only cover of m4), **A'CD** (m7), **AC'D** (m13), **ACD'** (m14).","Minimal SOP: the 4 essentials + B'D' + B'C = 6 terms."]},
    {src:"Lec5 Q 5-4",q:"Quick Review 5-4: G(A,B,C,D) = Σm(3,4,5,7,9,13,14,15). Find the minimal SOP.",hint:["BD (m5, m7, m13, m15) is a prime implicant, but is it needed?","Check the essentials first: m3, m4, m9, m14."],a:[{kmap:{vars:["A","B","C","D"],ones:[3,4,5,7,9,13,14,15],groups:[{cells:[3,7],label:"A'CD"},{cells:[4,5],label:"A'BC'"},{cells:[9,13],label:"AC'D"},{cells:[14,15],label:"ABC"}]}},"G = **A'BC' + A'CD + AC'D + ABC**. The big group **BD is a trap**: all four of its 1s are already covered by the essentials, so adding it costs literals."]},
    {src:"Lec5 Example #2",q:"Lecture Example #2: F(A,B,C,D) = ABC + B'CD' + AD + B'C'D'. Minimal SOP, then minimal POS (via F').",hint:"Fill the 1s term by term first: you get Σm(0,2,8,9,10,11,13,14,15).",a:["SOP: **F = AC + AD + B'D'** (AB' is a PI but not needed).","F' = Σm(1,3,4,5,6,7,12) = A'B + A'D + BC'D'. De Morgan: **F = (A + B')(A + D')(B' + C + D)**."]},
    {src:"Lec5 Example #3",q:"Lecture Example #3 (don't-cares): F = Σm(2,8,10,15) + d(0,1,3,7). Minimal SOP. Do we need A'B' to cover the remaining X's? Then minimal POS.",hint:"Don't-cares are used only when they help; they never need to be covered.",a:["SOP: **F = B'D' + BCD** (B'D' uses X at m0; BCD uses X at m7). **No**, A'B' is not needed: X's never have to be covered.","F' = Σm(4,5,6,9,11,12,13,14) + d(0,1,3,7) → F' = BC' + BD' + B'D → **F = (B' + C)(B' + D)(B + D')**."]},
    {src:"Lec5 Example #1",q:"Lecture Example #1: F(A,B,C,D) = Σm(2,3,4,5,7,8,10,13,15). Minimal SOP.",a:["F = **BD + A'B'C + A'BC' + AB'D'** (BD is essential; each other term is the only cover of m3, m4, m8). Checked by computer."]},
    {src:"Lec5 appendix",q:"Stretch (appendix, 6 variables): Σm(6,8,14,18,23,25,27,29,41,45,57,61). Only if you have time: find the minimal SOP.",a:["Minimal SOP (7 terms): A'B'CD'E'F' + A'BC'D'EF' + A'B'DEF' + A'BC'DEF + A'BCD'F + ACE'F + BCE'F. Mostly for practice in seeing adjacencies across the two 4×4 halves."]}
  ],
  tools:["kmap"],
  real:"Hardware synthesis tools still start from the same idea (prime implicants and covering), scaled up with the Espresso algorithm.",
  visual:[{kmap:{vars:["A","B","C","D"],ones:[2,8,10,15],dc:[0,1,3,7],groups:[{cells:[0,2,8,10],label:"B'D'"},{cells:[7,15],label:"BCD"}],cap:"Example #3: X's are used only where they enlarge a group."}}]
},

{ id:"W5", part:"Part 1 course (review)", title:"Review 5 (Lec6 + Sheet II): designing combinational circuits",
  nutshell:"The lecturer's **design procedure**: (1) name inputs and outputs, (2) **truth table**, (3) **K-map → simplified expression** per output, (4) **draw the circuit**. For bigger circuits use **blocks** (full adders, 4-bit adders) instead of gates. Carry look-ahead: **Gᵢ = AᵢBᵢ, Pᵢ = Aᵢ ⊕ Bᵢ, Cᵢ₊₁ = Gᵢ + PᵢCᵢ**, expanded so every carry is two gate levels.",
  explain:[
    {h:"Adders"},
    {ul:["Half adder: S = X ⊕ Y, C = XY.","Full adder: S = X ⊕ Y ⊕ Z, C = XY + XZ + YZ = XY + Z(X ⊕ Y).","4-bit ripple adder: carry passes through 4 full adders (slow: delay grows with n).","Look-ahead: C₂ = G₁ + P₁C₁, C₃ = G₂ + P₂G₁ + P₂P₁C₁, … each in two levels."]},
    {h:"Block-level tricks (slides)"},
    {ul:["16-bit adder = four 4-bit adders, carry out → carry in.","Subtractor: A − B = A + B' + 1: XOR each B bit with a control line M and feed M into C₁ (M = 0 add, M = 1 subtract).","BCD → Excess-3: add 0011 with a 4-bit adder, or design gates (below)."]}
  ],
  example:["**Sheet II.1 (traffic warning):** A = vehicle on main road, B = pedestrian request, C = emergency. Light on if B or C, but off when A = 1 and C = 0. Truth table 1s: m1, m2, m3, m5, m7.",
    {kmap:{vars:["A","B","C"],ones:[1,2,3,5,7],groups:[{cells:[1,3,5,7],label:"C"},{cells:[2,3],label:"A'B"}]}},
    "F = **C + A'B**.",C.trafficLight?C.trafficLight():""],
  exercises:[
    {src:"Sheet II.1",q:"Sheet II.1 (traffic warning): write the truth table and check the K-map above. Why is row ABC = 110 a 0?",a:["Rows 000→0, 001→1, 010→1, 011→1, 100→0, 101→1, 110→0, 111→1. Row 110: a vehicle is on the main road (A = 1) and there is no emergency (C = 0), so the light must stay off even though a pedestrian asks (B = 1)."]},
    {src:"Sheet II.2",q:"Sheet II.2 (divisible by 3): 4-bit ABCD, F = 1 for 0, 3, 6, 9, 12, 15. Minimal SOP?",hint:"Plot the six 1s. Are any two adjacent?",a:["F = Σm(0,3,6,9,12,15). **No two 1s are adjacent** (they form a checkerboard pattern), so the minimal SOP is all six minterms: A'B'C'D' + A'B'CD + A'BCD' + AB'C'D + ABC'D' + ABCD."," On the exam: say \"no two 1s are adjacent, so no simplification in SOP\" and draw 6 four-input ANDs + 1 OR."]},
    {src:"Sheet II.3",q:"Sheet II.3 (majority of 3): F = 1 when at least two inputs are 1.",a:["F = Σm(3,5,6,7) = **AB + AC + BC** (same as the full adder's carry).",C.majority?C.majority():""]},
    {src:"Lec6 slides",q:"Design the full adder from its truth table (lecture): give S and C as sums of minterms and simplified.",a:["S = Σm(1,2,4,7) = X ⊕ Y ⊕ Z (no K-map groups: checkerboard).","C = Σm(3,5,6,7) = XY + XZ + YZ."]},
    {src:"Lec6 appendix",q:"BCD → Excess-3 code converter (lecture example): inputs ABCD (0–9), outputs WXYZ = input + 3. Use don't-cares for 10–15.",hint:"Write the table for 0–9 first, then one K-map per output with X in m10–m15.",a:["W = **A + BC + BD**, X = **B'C + B'D + BC'D'**, Y = **CD + C'D'** (= (C ⊕ D)'), Z = **D'**. (All four checked with don't-cares 10–15.)"]},
    {src:"Lec6 slides",q:"Carry look-ahead: write C₃ and C₄ in terms of G, P and C₁, and say why it is faster than ripple.",a:["C₃ = G₂ + P₂G₁ + P₂P₁C₁; C₄ = G₃ + P₃G₂ + P₃P₂G₁ + P₃P₂P₁C₁.","Each carry is an AND level then an OR level (2 gate delays), no matter the bit position; ripple needs 2 delays per bit."]}
  ],
  tools:["kmap"],
  real:"The adder in every ALU (including the MIPS ALU in Lesson 13) is a carry-look-ahead design of exactly this kind.",
  visual:[C.fullAdder?C.fullAdder("X","Y","Z"):""]
},

{ id:"W6", part:"Part 1 course (review)", title:"Review 6 (Lec7): decoders, encoders, multiplexers as building blocks",
  nutshell:"**Decoder n×2ⁿ:** each output is one minterm, so any function = **OR of its minterm outputs**. **Bigger decoders** come from smaller ones with **enable** inputs (the extra input bit selects which one is enabled). **Priority encoder:** the highest active input wins; V = 1 if any input is active. **Multiplexer 2ⁿ:1** implements any n-variable function; with the lecture trick, a **2ⁿ⁻¹:1 mux** does it too: keep the last variable for the data inputs (each input is 0, 1, C or C').",
  explain:[
    {h:"Function with a 4:1 mux (slide procedure)"},
    {ol:["Write F as Σm.","Use A, B as select lines, keep C for the data inputs.","For each AB pair, compare F with C in the two rows: F = 0,0 → 0; 1,1 → 1; F = C → C; F = C' → C'."]},
    {h:"Priority encoder (slide exercise)"},
    {table:{head:["D0","D1","D2","D3","x","y","V"],rows:[["0","0","0","0","X","X","0"],["1","0","0","0","0","0","1"],["X","1","0","0","0","1","1"],["X","X","1","0","1","0","1"],["X","X","X","1","1","1","1"]]}}
  ],
  example:["**Slide:** F(A,B,C) = Σm(0,1,3,6) with a 4:1 mux: AB = 00 → F = 1, 1 → **I0 = 1**; AB = 01 → F = 0, 1 = C → **I1 = C**; AB = 10 → 0, 0 → **I2 = 0**; AB = 11 → 1, 0 = C' → **I3 = C'**.",C.mux4?C.mux4():""],
  exercises:[
    {src:"Lec7 Exercise",q:"Lec7 exercise: obtain the simplified expressions for x, y and V of the 4-to-2 priority encoder (table above, D3 highest).",hint:"x = 1 when D2 or D3 wins. y = 1 when D3 wins, or D1 wins (D1 = 1 with D2 = D3 = 0).",a:["**x = D2 + D3**, **y = D3 + D1·D2'**, **V = D0 + D1 + D2 + D3**."]},
    {src:"Lec7 Exercise",q:"Lec7 exercise: what modifications give an ENABLE input to the 3×8 decoder built from two 2×4 decoders, and to the 4×16 decoder built from two 3×8 decoders?",a:["3×8 (the most significant input, say x, selects): the two 2×4 decoders are enabled by x' and x. Add E: enable of the upper decoder = **E·x'**, of the lower = **E·x** (two AND gates).","4×16 (w selects): enables become **E·w'** and **E·w**."]},
    {src:"Lec7 Exercise",q:"Lec7 exercise: build a 4×16 decoder from five 2×4 decoders with enable, no other gates.",hint:"One decoder decides WHICH of the other four is enabled.",a:["The first 2×4 decoder takes **w, x** (the two high bits) and its 4 outputs drive the **enables** of four 2×4 decoders. Those four all take **y, z**. Output k of decoder j is minterm 4j + k."]},
    {src:"Lec7 slide",q:"Implement the full adder with one 3×8 decoder and OR gates (slide).",a:["S = OR of decoder outputs **1, 2, 4, 7**; C = OR of outputs **3, 5, 6, 7**. Two OR gates (4 inputs each)."]},
    {q:"Same lecture trick: implement S = Σm(1,2,4,7) (full-adder sum) with a 4:1 mux, A and B on the select lines.",a:["AB = 00: F = C → I0 = **C**; 01: F = C' → I1 = **C'**; 10: I2 = **C'**; 11: I3 = **C**."]},
    {src:"Lec7 slide",q:"Build an 8:1 mux from 4:1 and 2:1 muxes (slide). Which select line goes where?",a:["Two 4:1 muxes take I0–I3 and I4–I7 with select **S1 S0**; a 2:1 mux chooses between them with **S2**."]}
  ],
  real:"The register file and the PCSrc/ALUSrc muxes of the MIPS datapath (Lesson 11) are exactly these blocks: a decoder picks the register to write, muxes pick the values to read.",
  visual:[C.decoder2?C.decoder2():""]
}

]);
})();
