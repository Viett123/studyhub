/* Computer Architecture: Boolean algebra, gates, simplification (Lec 3, 4, 5) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"B1", part:"Boolean algebra and gates", title:"Boolean algebra: values, operators and laws",
  nutshell:"Boolean algebra works on **0 and 1** with **AND (·)**, **OR (+)** and **NOT (')**. Precedence is **NOT, then AND, then OR**. Its laws (identity, complement, commutative, associative, distributive) let you rewrite circuits without changing what they do.",
  explain:[
    "Digital circuits use two voltage levels: high (1, true, asserted) and low (0, false). They are more reliable than analog circuits and can be designed with Boolean algebra.",
    "**Combinational** circuits have no memory: the output depends only on the current input (gates, decoders, multiplexers, adders). **Sequential** circuits have memory: the output depends on the input **and** the current state (counters, registers, memories).",
    {table:{head:["Law","OR form","AND form"],rows:[
      ["Identity","A + 0 = A","A · 1 = A"],
      ["Complement","A + A' = 1","A · A' = 0"],
      ["Commutative","A + B = B + A","A · B = B · A"],
      ["Associative","A + (B + C) = (A + B) + C","A · (B · C) = (A · B) · C"],
      ["Distributive","A + (B · C) = (A + B) · (A + C)","A · (B + C) = A·B + A·C"]
    ]}},
    {note:"The OR-over-AND distributive law A + B·C = (A + B)(A + C) has no counterpart in ordinary arithmetic. It is the one students forget most often."},
    "Precedence examples: A·B + C = (A·B) + C, and P + Q'·R = P + ((Q')·R). Use brackets to override: (P + Q)'·R. The lecturer asks you to write the · explicitly, because ab could also mean a 2-bit value."
  ],
  example:[
    "Proof of x·(y + z) = x·y + x·z by truth table: both columns are 1 exactly on rows 101, 110 and 111.",
    {tt:"x ∧ (y ∨ z)",vs:"(x ∧ y) ∨ (x ∧ z)"}
  ],
  exercises:[
    {q:"Add brackets to show the order of evaluation in A + B'·C + D·E'.",a:["NOT first, then AND, then OR: **A + ((B')·C) + (D·(E'))**."]},
    {q:"Use the laws to show that A + A'·B·0 + 1·A = A.",a:["A'·B·0 = 0 (A·0 = 0 is the dual of A + 1 = 1), and 1·A = A (identity). So the expression is A + 0 + A = A + A = **A** (identity, idempotency)."]},
    {q:"Is the circuit for a counter combinational or sequential? And a 4-bit adder?",a:["A counter must remember its current value: **sequential**. An adder's output depends only on its inputs: **combinational**."]}
  ],
  real:"Search engines use the same algebra: \"(cats OR dogs) AND NOT fish\". Database queries and spreadsheet filters do too.",
  visual:[{switches:{vars:["x","y"],outs:["x ∧ y","x ∨ y","¬x"],circuit:true,cap:"Switch x and y. Series switches behave like AND, parallel switches like OR."}}]
},

{ id:"B2", part:"Boolean algebra and gates", title:"Duality and the basic theorems",
  nutshell:"**Duality:** swap AND↔OR and 0↔1 in a valid equation and it stays valid, so every theorem comes in a pair. Key theorems: **idempotency, null element, involution, absorption, DeMorgan, consensus**.",
  explain:[
    {table:{head:["Theorem","Form","Dual"],rows:[
      ["Idempotency","X + X = X","X · X = X"],
      ["Zero/one element","X + 1 = 1","X · 0 = 0"],
      ["Involution","(X')' = X","—"],
      ["Absorption","X + X·Y = X","X·(X + Y) = X"],
      ["Absorption (variant)","X + X'·Y = X + Y","X·(X' + Y) = X·Y"],
      ["DeMorgan","(X + Y)' = X'·Y'","(X·Y)' = X' + Y'"],
      ["Consensus","XY + X'Z + YZ = XY + X'Z","(X+Y)(X'+Z)(Y+Z) = (X+Y)(X'+Z)"]
    ]}},
    "DeMorgan generalises: (A + B + … + Z)' = A'·B'·…·Z'.",
    {note:"Duality does not say the two sides are equal to each other. (x + y + z)' and (x·y·z)' are different functions; duality only says that if one equation holds, its dual equation also holds."},
    "The **complement** F' of a function swaps every output 0 ↔ 1. Find it by DeMorgan: complement each literal and swap · and +."
  ],
  example:[
    "**Proof of absorption X + X·Y = X (lecture):** X + XY = X·1 + X·Y (identity) = X·(1 + Y) (distributive) = X·(Y + 1) (commutative) = X·1 (one element) = X (identity). By duality, X·(X + Y) = X comes for free.",
    "**Complement:** F1 = x·y·z' gives F1' = x' + y' + z."
  ],
  exercises:[
    {q:"Write the dual of a + (b·c) = (a + b)·(a + c).",a:["Swap + and ·: **a·(b + c) = (a·b) + (a·c)**."]},
    {q:"Prove X + X'·Y = X + Y algebraically.",a:["X + X'Y = (X + X')(X + Y) (distributive, OR over AND) = 1·(X + Y) (complement) = **X + Y** (identity)."]},
    {q:"Find the complement of F = x·y' + x'·z.",a:["F' = (x·y')'·(x'·z)' = (x' + y)·(x + z') (DeMorgan).","Expanding gives x'z' + xy + yz', and by consensus the yz' term drops out: **F' = x'·z' + x·y**."]},
    {q:"Simplify A·B + A'·C + B·C using a theorem.",a:["This is the consensus theorem with X = A, Y = B, Z = C: **A·B + A'·C**."]}
  ],
  real:"Chip-design software applies these theorems millions of times to shrink circuits before manufacturing. Fewer gates means a cheaper, cooler, faster chip.",
  visual:[{pair:{items:[{venn:{op:"compU",a:"X",b:"Y",cap:"(X + Y)': outside both"}},{venn:{op:"compU",a:"X",b:"Y",cap:"X'·Y': the same region"}}]}}]
},

{ id:"B3", part:"Boolean algebra and gates", title:"SOP, POS, minterms and maxterms",
  nutshell:"**SOP** = OR of AND-terms; **POS** = AND of OR-terms. A **minterm** mᵢ is an AND of all n variables that is 1 on exactly row i; a **maxterm** Mᵢ is an OR that is 0 on exactly row i. **F = Σm(rows where F = 1) = ΠM(rows where F = 0)**.",
  explain:[
    "A **literal** is a variable or its complement (x, x'). A **product term** is an AND of literals; a **sum term** is an OR of literals.",
    "With n variables there are 2ⁿ minterms and 2ⁿ maxterms. For row i, mᵢ uses x where the bit is 1 and x' where it is 0. Mᵢ does the opposite: x where the bit is 0, x' where it is 1.",
    {table:{head:["x y","Minterm","Maxterm"],rows:[["0 0","m₀ = x'·y'","M₀ = x + y"],["0 1","m₁ = x'·y","M₁ = x + y'"],["1 0","m₂ = x·y'","M₂ = x' + y"],["1 1","m₃ = x·y","M₃ = x' + y'"]]}},
    "**mᵢ' = Mᵢ.** For example m₂' = (x·y')' = x' + y = M₂.",
    "Sum-of-minterms and product-of-maxterms are **canonical** forms: every function has exactly one of each. Converting: F = Σm(listed rows) = ΠM(all other rows)."
  ],
  example:[
    "From the lecture's truth table, F2 is 1 on rows 1, 4, 5, 6, 7 and 0 on rows 0, 2, 3.",
    "So F2 = **Σm(1, 4, 5, 6, 7) = ΠM(0, 2, 3)** = (x + y + z)(x + y' + z)(x + y' + z').",
    "Why: F2' = m₀ + m₂ + m₃, so F2 = (m₀ + m₂ + m₃)' = m₀'·m₂'·m₃' = M₀·M₂·M₃."
  ],
  exercises:[
    {q:"Which of these are SOP, POS, both or neither? X'Y + XY' + XYZ; (X+Y')(X'+Y)(X'+Z'); X' + Y + Z; X·Y·Z'; W·X'·Y + V·(X·Z + W').",a:["X'Y + XY' + XYZ: **SOP**.","(X+Y')(X'+Y)(X'+Z'): **POS**.","X' + Y + Z: **both** (one sum term is a POS; a sum of single literals is an SOP).","X·Y·Z': **both**.","W·X'·Y + V·(X·Z + W'): **neither** (the brackets nest an OR inside an AND inside an OR)."]},
    {q:"F3 is 1 on rows 1, 3, 4, 5. Write it as a sum of minterms and as a product of maxterms.",a:["F3 = Σm(1, 3, 4, 5) = x'y'z + x'yz + xy'z' + xy'z.","F3 = ΠM(0, 2, 6, 7) = (x+y+z)(x+y'+z)(x'+y'+z)(x'+y'+z')."]},
    {q:"Write m₅ and M₅ for variables x, y, z.",a:["5 = 101: **m₅ = x·y'·z** and **M₅ = x' + y + z'**."]}
  ],
  tools:["kmap"],
  real:"A ROM chip stores a function as its full truth table, which is a sum of minterms in hardware. FPGA lookup tables do the same thing.",
  visual:[{kmap:{vars:["x","y","z"],ones:[1,4,5,6,7],showZeros:true,cap:"F2 = Σm(1,4,5,6,7). The 1-cells are the minterms, the 0-cells (m0, m2, m3) are the maxterms."}}]
},

{ id:"G1", part:"Boolean algebra and gates", title:"Logic gates and drawing circuits",
  nutshell:"A **gate** is the hardware for one Boolean operator: **NOT, AND, OR, NAND, NOR, XOR, XNOR**. To build a circuit, draw one gate per operator; to **analyse** one, label each wire with its expression and work towards the output.",
  explain:[
    "**Fan-in** = the number of inputs of a gate. Gates can have more than 2 inputs, for example a 3-input AND for F1 = x·y·z'.",
    "**XOR** x ⊕ y = x'y + xy' is 1 when the inputs differ. **XNOR** (x ⊕ y)' is 1 when they are equal.",
    "NAND has a second symbol, the **negative-OR** (an OR with bubbles on its inputs), because (A·B)' = A' + B'. Likewise NOR = **negative-AND**: (A + B)' = A'·B'.",
    "Every input must be connected in a working circuit. If the complemented literals (y', x') are not available as inputs, add NOT gates."
  ],
  example:[
    "F2 = x + y'·z needs a NOT for y', an AND for y'·z and an OR. F3 = x·y' + x'·z needs two NOTs, two ANDs and one OR.",
    "**Analysis (lecture Lec 6):** a circuit computes F1 = (A + B)·(A' + B') and F2 = (A' + B')'. Its truth table shows F1 = A ⊕ B and F2 = A·B: it is a **half adder**."
  ],
  exercises:[{q:"Draw the circuit for F = A'B + C.",a:["One NOT on A, one AND for A'B, one OR with C.",CIRC.trafficLight("The answer drawing.")]},
    {q:"Draw (describe) the circuit for F = x·y' + x'·z when complemented inputs are not available. How many gates?",a:["2 NOT gates (x', y'), 2 AND gates (x·y', x'·z), 1 OR gate: **5 gates**."]},
    {q:"What is the output of a 3-input XOR for inputs 1, 1, 1? What does XOR compute in general?",a:["1 ⊕ 1 ⊕ 1 = 0 ⊕ 1 = **1**. A multi-input XOR is 1 when an **odd** number of inputs are 1, which is exactly a parity generator."]},
    {q:"A circuit feeds A and B into a NOR gate and its output into a NOT gate. What is the final output?",a:["((A + B)')' = **A + B** by involution: it is just an OR."]}
  ],
  real:"The 74LS00 chip in the lecture holds four NAND gates in one package; a modern CPU holds billions of gates built from transistors a few nanometres wide.",
  visual:[CIRC.trafficLight(),CIRC.majority(),{gates:{list:["AND","OR","NOT","NAND","NOR","XOR","XNOR"],cap:"The seven gate symbols with their truth tables (inputs → output)."}}]
},

{ id:"G2", part:"Boolean algebra and gates", title:"Universal gates: NAND and NOR circuits",
  nutshell:"**{NAND}** alone and **{NOR}** alone are **complete**: each can build NOT, AND and OR. An **SOP** becomes a **2-level NAND** circuit, and a **POS** becomes a **2-level NOR** circuit, just by swapping the gates.",
  explain:[
    "{AND, OR, NOT} is a complete set. NAND and NOR are also complete, which makes them economical: a whole chip can use one gate type.",
    {table:{head:["Build","With NAND only","With NOR only"],rows:[
      ["NOT x","(x·x)' = x'","(x + x)' = x'"],
      ["x·y","((x·y)'·(x·y)')' = x·y","((x+x)' + (y+y)')' = x·y"],
      ["x + y","((x·x)'·(y·y)')' = x + y","((x+y)' + (x+y)')' = x + y"]
    ]}},
    "**SOP → NAND:** replace every AND and the final OR with NAND gates. F = AB + C'D + E becomes NAND(NAND(A,B), NAND(C',D), E'), where the single literal E must be inverted.",
    "**POS → NOR:** replace every OR and the final AND with NOR gates. G = (A+B)(C'+D)E becomes NOR(NOR(A,B), NOR(C',D), E').",
    "**PLA and ROM (appendix):** a programmable logic array has an AND plane (product terms) and an OR plane (outputs) whose connections can be burned. A ROM is fully decoded, so it can implement any mapping; a PLA may run out of product terms."
  ],
  example:[
    "Why the NAND–NAND circuit works: ((AB)'·(C'D)'·E')' = (AB)'' + (C'D)'' + E'' = AB + C'D + E, by DeMorgan and involution."
  ],
  exercises:[
    {q:"Implement x + y with NAND gates only. How many gates?",a:["NAND(x,x) = x', NAND(y,y) = y', then NAND(x', y') = (x'·y')' = x + y: **3 NAND gates**."]},
    {q:"Implement F = A·B + C·D with NAND gates only.",a:["F = NAND(NAND(A,B), NAND(C,D)): **3 two-input NAND gates**."]},
    {q:"Sheet 2, Q3d/e: F(A,B,C) = ((A + B)(B' + C))' + A·B·C' simplifies to A'B' + BC'. Implement it with 2-input NAND gates only.",a:["F = A'B' + BC' is an SOP, so use NAND–NAND: inverters A' = NAND(A,A), B' = NAND(B,B), C' = NAND(C,C), then NAND(A',B'), NAND(B,C'), and a final NAND of those two.","That is **6 two-input NAND gates**. With NOR gates, use the POS form F = (A' + B)(B' + C'): NOR(A',B) and NOR(B',C') feed a final NOR, plus 3 NOR inverters for A', B', C', also **6 gates**."]}
  ],
  real:"Flash memory in USB sticks and SSDs is called NAND flash because its memory cells are wired like NAND gates.",
  visual:[CIRC.nandXor("X","Y"),CIRC.nandUniversal("x","y"),{blocks:{w:320,h:190,nodes:[{id:"a",label:"A,B",x:8,y:14,w:54,h:34},{id:"c",label:"C',D",x:8,y:76,w:54,h:34},{id:"e",label:"E'",x:8,y:138,w:54,h:34},{id:"n1",label:"NAND",x:110,y:14,w:70,h:34},{id:"n2",label:"NAND",x:110,y:76,w:70,h:34},{id:"n3",label:"NAND",x:230,y:76,w:78,h:34,hi:1}],wires:[["a","n1"],["c","n2"],["n1","n3"],["n2","n3"],["e","n3"]],cap:"F = AB + C'D + E as a 2-level NAND circuit."}}]
},

{ id:"K1", part:"Simplification", title:"Algebraic simplification",
  nutshell:"**Simplify** to use fewer gates: fewer **literals** and fewer **terms** make a circuit cheaper, smaller, lower-power and often faster. Algebra works for any size, but needs skill; K-maps (next topics) are mechanical but limited to about 6 variables.",
  explain:[
    "Techniques: algebra with the theorems (open-ended), Karnaugh maps (easy, up to 6 variables), Quine–McCluskey (suitable for computers, not covered in the course).",
    "Useful moves: factor out common literals, use X + X'Y = X + Y, absorption X + XY = X, consensus, and XX' = 0.",
    "**Half adder:** C = X·Y and S = X'Y + XY' = **X ⊕ Y** (no longer an SOP, but cheaper)."
  ],
  example:[
    "**Lecture Example 1:** (x + y)(x + y')(x' + z) = (x + y·y')(x' + z) = x·(x' + z) = x·x' + x·z = **x·z**. Literals drop from 6 to 2.",
    "**Lecture Example 2:** F = x'y(z + y'x) + y'z = x'yz + x'yy'x + y'z = x'yz + y'z = z(x'y + y') = z(x' + y'). Minimal SOP **x'z + y'z**, minimal POS **z·(x' + y')**."
  ],
  exercises:[
    {q:"Lecture Example 3: find the minimal SOP of F = abc + abd + a'bc' + cd + bd'.",a:["bd' + abd = b(d' + ad) = b(d' + a) = bd' + ab, and ab absorbs abc. So F = ab + a'bc' + cd + bd'.","ab + a'bc' = b(a + a'c') = b(a + c') = ab + bc'. So F = ab + b(c' + d') + cd = ab + b·(cd)' + cd.","By X + X'Y = X + Y with X = cd and Y = b: b·(cd)' + cd = b + cd. Then ab + b = b.","**F = b + c·d**."]},
    {q:"Sheet 1, Q1: simplify F = AB + AC' + ABC' + AB'C.",a:["ABC' is absorbed by AB. AB + AB'C = A(B + B'C) = A(B + C).","F = A(B + C) + AC' = A(B + C + C') = A·1 = **A**."]},
    {q:"Sheet 1, Q2: simplify F = (A + B)(A + B' + C)(A' + C).",a:["(A + B)(A + B' + C) = A + B(B' + C) = A + BC.","F = (A + BC)(A' + C) = AA' + AC + A'BC + BC·C = AC + A'BC + BC = AC + BC.","So **F = AC + BC = (A + B)·C**."]},
    {q:"Sheet 1, Q3: simplify F = AB + A'C + BC + AD + A'D.",a:["Consensus removes BC (from AB + A'C). AD + A'D = D.","**F = AB + A'C + D**."]},
    {q:"Sheet 1, Q4: simplify F = (A + B)'C + A(B + C)' + A'(B + C) + ABC' + (A' + B)(A + C').",a:["Expand each term: A'B'C covers m₁; AB'C' covers m₄; A'B + A'C covers m₁, m₂, m₃; ABC' covers m₆; (A' + B)(A + C') = A'C' + AB + BC' covers m₀, m₂, m₆, m₇.","Together F = Σm(0, 1, 2, 3, 4, 6, 7): the only 0 is row 101 (A = 1, B = 0, C = 1).","So F = M₅ = **A' + B + C'**."]}
  ],
  tools:["kmap"],
  real:"Synthesis tools like Yosys or Vivado do this automatically when you compile hardware code (Verilog or VHDL) for an FPGA.",
  visual:[{chain:{steps:[["6 literals","(x+y)(x+y')(x'+z)"],["x·(x'+z)","x + y·y' = x"],["xx' + xz","distribute"],["x·z","2 literals"]],hi:[3],cap:"Lecture Example 1, step by step."}}]
},

{ id:"K2", part:"Simplification", title:"Karnaugh maps: 2, 3 and 4 variables",
  nutshell:"A **K-map** is a truth table drawn as a grid in **Gray-code order** (00, 01, 11, 10), so neighbouring cells differ in **one variable**. Circle groups of 1s of size **1, 2, 4, 8 or 16** (rectangles, wrap-around allowed). Each group becomes one product term; bigger groups give fewer literals.",
  explain:[
    "Cells hold the minterm numbers: in a 4-variable map with rows wx and columns yz, row 00 holds m₀ m₁ m₃ m₂, row 01 holds m₄ m₅ m₇ m₆, row 11 holds m₁₂ m₁₃ m₁₅ m₁₄, row 10 holds m₈ m₉ m₁₁ m₁₀.",
    "**Wrap-around:** the left and right edges are neighbours, and so are the top and bottom. In a 4-variable map every cell has 4 neighbours (m₀: m₁, m₂, m₄, m₈).",
    {table:{head:["Group size (4 variables)","Literals in the term","Example"],rows:[["1 cell","4","w·x·y·z"],["2 cells","3","w·x·y"],["4 cells","2","w·x"],["8 cells","1","y'"],["16 cells","0","1"]]}},
    "**Reading a group:** keep only the variables that stay constant across the whole group.",
    "If the function is not in minterm form, expand it to SOP first, or fill the map straight from each product term (a term with missing variables covers several cells)."
  ],
  example:[
    "**Lecture:** F(w,x,y,z) = Σm(4, 5, 10, 11, 14, 15).",
    {kmap:{vars:["w","x","y","z"],ones:[4,5,10,11,14,15],groups:[{cells:[4,5],label:"w'·x·y'"},{cells:[10,11,14,15],label:"w·y"}],cap:"Two groups: F = w'·x·y' + w·y."}}
  ],
  exercises:[
    {q:"Lecture quick review: a 3-variable map has 1s on cells m₀, m₂ and m₅. Write F as a sum of minterms and simplify it.",a:["F = Σm(0, 2, 5) = a'b'c' + a'bc' + ab'c.","m₀ and m₂ are neighbours (wrap-around): a'c'. m₅ stays alone: ab'c. **F = a'c' + ab'c**."]},
    {q:"Draw the K-map for A(x, y, z) = x·y + y·z' + x'·y'·z and simplify it.",a:["x·y covers m₆, m₇; y·z' covers m₂, m₆; x'y'z covers m₁. So A = Σm(1, 2, 6, 7).",{kmap:{vars:["x","y","z"],ones:[1,2,6,7],groups:[{cells:[6,7],label:"x·y"},{cells:[2,6],label:"y·z'"},{cells:[1],label:"x'·y'·z"}]}},"It is already minimal: **x·y + y·z' + x'·y'·z**."]},
    {q:"Sheet 1, Q5: minimise F(A,B,C) = Σm(0, 2, 3, 5, 6, 7).",a:[{kmap:{vars:["A","B","C"],ones:[0,2,3,5,6,7],groups:[{cells:[2,3,6,7],label:"B"},{cells:[0,2],label:"A'·C'"},{cells:[5,7],label:"A·C"}]}},"**F = B + A'C' + AC**."]},
    {q:"Sheet 1, Q6: minimise F(A,B,C,D) = Σm(0,1,2,3,5,7,8,10,11,14,15).",a:[{kmap:{vars:["A","B","C","D"],ones:[0,1,2,3,5,7,8,10,11,14,15],groups:[{cells:[0,2,8,10],label:"B'·D'"},{cells:[1,3,5,7],label:"A'·D"},{cells:[10,11,14,15],label:"A·C"}]}},"**F = A'D + AC + B'D'** (the corners form one group of 4 by wrap-around)."]}
  ],
  tools:["kmap"],
  real:"Gray code, the ordering behind K-maps, is also used in rotary encoders (volume knobs, robot wheels) so that only one bit changes per step and no false reading appears in between.",
  visual:[{kmap:{vars:["w","x","y","z"],ones:[],showZeros:false,cap:"Empty 4-variable map. Each cell shows its minterm number. Note the order 00, 01, 11, 10 on both edges."}},{kmap:{vars:["A","B","C","D"],ones:[0,2,8,10],groups:[{cells:[0,2,8,10],label:"B'·D'"}],cap:"The four corners are neighbours: together they are B'·D'."}}]
},

{ id:"K3", part:"Simplification", title:"Prime implicants and the minimal SOP",
  nutshell:"An **implicant** is any valid group. A **prime implicant (PI)** is a group that cannot be made bigger. An **essential PI (EPI)** is a PI that covers some 1 no other PI covers. **Minimal SOP = all EPIs + as few other PIs as needed to cover the rest.**",
  explain:[
    {ol:["Circle **all prime implicants** on the map.","Select every **essential** prime implicant.","Cover the remaining 1s with the **smallest number** of other prime implicants (prefer larger ones)."]},
    "A minimal SOP has the fewest product terms, and among those the fewest literals.",
    "Common mistakes: using a group that is not a power of 2 in size, using a non-rectangular group, and keeping a redundant group whose 1s are all covered by others."
  ],
  example:[
    "**Lecture Example #1:** F(A,B,C,D) = Σm(2,3,4,5,7,8,10,13,15).",
    {kmap:{vars:["A","B","C","D"],ones:[2,3,4,5,7,8,10,13,15],groups:[{cells:[5,7,13,15],label:"B·D (EPI)"},{cells:[4,5],label:"A'·B·C' (EPI)"},{cells:[8,10],label:"A·B'·D' (EPI)"},{cells:[2,3],label:"A'·B'·C"}]}},
    "B·D, A'BC' and AB'D' are essential. The 1s at m₂ and m₃ remain; A'B'C covers both. **F = BD + A'BC' + AB'D' + A'B'C**."
  ],
  exercises:[
    {q:"Lecture Example #2: F(A,B,C,D) = ABC + B'CD' + AD + B'C'D'. Find the minimal SOP.",a:["The 1s are m(0, 2, 8, 9, 10, 11, 13, 14, 15).",{kmap:{vars:["A","B","C","D"],ones:[0,2,8,9,10,11,13,14,15],groups:[{cells:[0,2,8,10],label:"B'·D'"},{cells:[9,11,13,15],label:"A·D"},{cells:[10,11,14,15],label:"A·C"}]}},"**F = B'D' + AD + AC**."]},
    {q:"Sheet 1, Q7: F = A'B'C + A'BC + AB'C + ABC + A'BD' + ABD' + A'B'D + AB'D. Simplify.",a:["The first four terms together are C (C with every A, B combination). A'BD' + ABD' = BD'. A'B'D + AB'D = B'D.","**F = C + BD' + B'D = C + (B ⊕ D)**."]},
    {q:"Sheet 2, Q1: simplify F = ABC' + AB'D + A'BC'D + BCD + ABD'.",a:["The 1s are m(5, 7, 9, 11, 12, 13, 14, 15).",{kmap:{vars:["A","B","C","D"],ones:[5,7,9,11,12,13,14,15],groups:[{cells:[12,13,14,15],label:"A·B"},{cells:[9,11,13,15],label:"A·D"},{cells:[5,7,13,15],label:"B·D"}]}},"**F = AB + AD + BD** (all three groups are essential)."]},
    {q:"Can a minimal SOP contain a prime implicant that is not essential? Give the reason.",a:["Yes. After taking all EPIs, some 1s may still be uncovered, and you choose among non-essential PIs to cover them (as with A'B'C in Example #1)."]}
  ],
  tools:["kmap"],
  real:"Prime implicants are the core idea of logic minimisers like Espresso, which shipped in chip-design tools for decades.",
  visual:[{kmap:{vars:["A","B","C","D"],ones:[2,3,4,5,7,8,10,13,15],groups:[{cells:[5,7,13,15],label:"BD"},{cells:[4,5],label:"A'BC'"},{cells:[8,10],label:"AB'D'"},{cells:[2,3],label:"A'B'C"}],cap:"Each colour is one prime implicant in the minimal cover."}}]
},

{ id:"K4", part:"Simplification", title:"POS from K-maps and don't-care conditions",
  nutshell:"**POS:** group the **0s** to get an SOP of F', then apply **DeMorgan**. **Don't-cares (X)** are inputs that never happen or whose output does not matter; treat each X as 1 or 0, whichever makes the groups bigger, and never cover an X on its own.",
  explain:[
    "Steps for minimal POS: draw the K-map of F, group the 0s (that is the SOP of F'), then complement: F = (F')'. Each group of 0s becomes one sum term.",
    "Don't-cares come from impossible inputs. Example from the lecture: an odd-parity generator for BCD digits, where the 6 codes 1010–1111 never occur."
  ],
  example:[
    "**Lecture POS example:** F = Σm(0,1,2,3,5,7,8,9,10,11). Grouping the 0s gives F' = B·D' + A·B.",
    "By DeMorgan, **F = (B' + D)·(A' + B')**.",
    {kmap:{vars:["A","B","C","D"],ones:[0,1,2,3,5,7,8,9,10,11],showZeros:true,groups:[{cells:[4,6,12,14],label:"0s: B·D'"},{cells:[12,13,14,15],label:"0s: A·B"}]}}
  ],
  exercises:[
    {q:"Lecture Example #3: F = Σm(2, 8, 10, 15) + d(0, 1, 3, 7). Find the minimal SOP. Do you need an extra term to cover the X's at m₁ and m₃?",a:[{kmap:{vars:["A","B","C","D"],ones:[2,8,10,15],dc:[0,1,3,7],groups:[{cells:[0,2,8,10],label:"B'·D' (uses X at m0)"},{cells:[7,15],label:"B·C·D (uses X at m7)"}]}},"**F = B'D' + BCD**. No: don't-cares never need to be covered, so A'B' is not needed."]},
    {q:"Find the minimal POS of Lecture Example #2, F = ABC + B'CD' + AD + B'C'D'.",a:["F' = Σm(1,3,4,5,6,7,12). Grouping: F' = A'D + A'B + BC'D'.","F = (A + D')(A + B')(B' + C + D)."]},
    {q:"Sheet 1, Q3 asks for an SOP. Give the minimal POS of F = AB + A'C + D as well.",a:["F is 0 on m(0, 4, 8, 10). Group the 0s: m₀, m₄ give A'C'D'; m₈, m₁₀ give AB'D'. So F' = A'C'D' + AB'D'.","DeMorgan: **F = (A + C + D)(A' + B + D)**."]},
    {q:"Why may a don't-care be 1 in one group and 0 elsewhere?",a:["Because its output is never used. The circuit you build gives it some fixed value, but whichever value that is, it does not matter for correct operation."]}
  ],
  tools:["kmap"],
  real:"Don't-cares save real hardware: a BCD-to-7-segment decoder never sees inputs 10–15, so designers use those six cells to shrink every segment's circuit.",
  visual:[{kmap:{vars:["A","B","C","D"],ones:[2,8,10,15],dc:[0,1,3,7],groups:[{cells:[0,2,8,10],label:"B'·D'"},{cells:[7,15],label:"B·C·D"}],cap:"X cells are used only when they help make a group bigger."}}]
}

);
