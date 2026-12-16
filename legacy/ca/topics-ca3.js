/* Computer Architecture: combinational circuits, MSI components, exercise-sheet design problems (Lec 6, 7) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"A1", part:"Combinational circuits", title:"Analysis, design procedure, half and full adders",
  nutshell:"**Design:** state the problem → name inputs and outputs → truth table → simplify → draw. A **half adder** adds 2 bits: **S = X ⊕ Y, C = X·Y**. A **full adder** also adds a carry-in Z: **S = X ⊕ Y ⊕ Z, C = X·Y + (X ⊕ Y)·Z**.",
  explain:[
    "**Analysis** (circuit → function): label the inputs and outputs, write the expression at every intermediate wire, build the truth table, then say what the circuit does.",
    "Design aims: low cost (few gates, or few IC packages for big circuits), high speed, and simplicity (reuse blocks).",
    {table:{head:["X Y Z","C S"],rows:[["0 0 0","0 0"],["0 0 1","0 1"],["0 1 0","0 1"],["0 1 1","1 0"],["1 0 0","0 1"],["1 0 1","1 0"],["1 1 0","1 0"],["1 1 1","1 1"]]}},
    "From the K-maps: C = XY + XZ + YZ, and S = Σm(1, 2, 4, 7), which has no groups at all; algebra turns it into X ⊕ Y ⊕ Z.",
    "**Two half adders + one OR gate = a full adder:** the first half adder gives X ⊕ Y and X·Y; the second adds Z, giving S = (X ⊕ Y) ⊕ Z and (X ⊕ Y)·Z; the OR combines the two carries."
  ],
  example:[
    "Rewriting the carry (lecture): C = XY + XZ + YZ = XY + (X + Y)Z = XY + ((X ⊕ Y) + XY)Z = XY + (X ⊕ Y)Z + XYZ = **XY + (X ⊕ Y)Z**.",
    "Rewriting the sum: S = X'(Y'Z + YZ') + X(Y'Z' + YZ) = X'(Y ⊕ Z) + X(Y ⊕ Z)' = **X ⊕ (Y ⊕ Z)**."
  ],
  exercises:[{q:"Draw a full adder at gate level (inputs X, Y, Z; outputs S, C). Label every intermediate wire.",a:["Two XORs in series give S; two ANDs and an OR give C. Press the inputs below to check any row of the truth table.",CIRC.fullAdder("X","Y","Z","The answer drawing: X ⊕ Y feeds both the second XOR and the second AND.")]},
    {q:"Add 1 + 1 + 1 in a full adder. What are S and C?",a:["Three 1s make 3 = 11₂: **S = 1, C = 1** (row 111 of the table)."]},
    {q:"Why can't you design a 4-bit adder with one truth table?",a:["It has 9 inputs (4 + 4 bits plus a carry-in), so the truth table has 2⁹ = **512 rows**, far too many to simplify by hand. Use block-level design instead: chain 4 full adders."]},
    {q:"Sheet 1 II.3 (majority): design a circuit with inputs A, B, C whose output is 1 when at least two inputs are 1.",a:["F = Σm(3, 5, 6, 7).",{kmap:{vars:["A","B","C"],ones:[3,5,6,7],groups:[{cells:[3,7],label:"B·C"},{cells:[5,7],label:"A·C"},{cells:[6,7],label:"A·B"}]}},"**F = AB + AC + BC**: three 2-input ANDs and one 3-input OR. It is the same function as the full adder's carry.",CIRC.majority()]}
  ],
  real:"Every ALU in every processor contains a chain of full adders. Adding two 64-bit numbers in your laptop uses 64 of them (or a faster equivalent).",
  visual:[CIRC.halfAdder("X","Y"),CIRC.fullAdder("X","Y","Z"),
    {blocks:{w:320,h:170,nodes:[{id:"in",label:"X, Y",x:8,y:20,w:56,h:34},{id:"h1",label:"half adder 1",x:90,y:20,w:96,h:34},{id:"z",label:"Z",x:8,y:100,w:56,h:34},{id:"h2",label:"half adder 2",x:90,y:100,w:96,h:34},{id:"or",label:"OR → C",x:222,y:60,w:90,h:34,hi:1},{id:"s",label:"S",x:222,y:120,w:90,h:34}],wires:[["in","h1"],["h1","h2","X⊕Y"],["z","h2"],["h1","or","XY"],["h2","or"],["h2","s"]],cap:"Full adder = two half adders + an OR gate."}}]
},

{ id:"A2", part:"Combinational circuits", title:"Parallel adders, circuit delay and carry look-ahead",
  nutshell:"A **ripple-carry adder** chains n full adders; each carry waits for the one before it, so the delay grows **linearly**: Sₙ = 2n·t and Cₙ₊₁ = (2n + 1)·t. A **carry look-ahead** adder computes every carry directly from **Gᵢ = XᵢYᵢ** and **Pᵢ = Xᵢ ⊕ Yᵢ**, so its delay does not grow with n.",
  explain:[
    "**4-bit parallel adder:** full adder i takes Xᵢ, Yᵢ and Cᵢ and gives Sᵢ and Cᵢ₊₁. Four 4-bit adders cascade into a 16-bit adder (C₅ → C₉ → C₁₃ → C₁₇).",
    "**Delay (lecture model):** every gate has delay t and all inputs arrive at time 0. Then S₁ = 2t, C₂ = 3t, S₂ = 4t, C₃ = 5t, S₃ = 6t, C₄ = 7t, S₄ = 8t, C₅ = 9t.",
    "Three ways to go faster: better technology (expensive, physical limits), flattening to 2-level SOP (needs gates with huge fan-in), or clever look-ahead.",
    {h:"Carry look-ahead"},
    "Generate Gᵢ = Xᵢ·Yᵢ (this position makes a carry by itself) and propagate Pᵢ = Xᵢ ⊕ Yᵢ (this position passes an incoming carry on). Then Cᵢ₊₁ = Gᵢ + Pᵢ·Cᵢ. Expanding removes the chain:",
    {ul:["C₂ = G₁ + P₁C₁","C₃ = G₂ + P₂G₁ + P₂P₁C₁","C₄ = G₃ + P₃G₂ + P₃P₂G₁ + P₃P₂P₁C₁","C₅ = G₄ + P₄G₃ + P₄P₃G₂ + P₄P₃P₂G₁ + P₄P₃P₂P₁C₁"]},
    "Each carry is now a 2-level AND–OR expression of G's, P's and C₁, so all carries are ready at the same time. The price is more gates with larger fan-in."
  ,
    CIRC.cla()],
  example:[
    "X = 1010, Y = 1111, C₁ = 0: carries 1 1 0 0, sum **1 1001** (10 + 15 = 25 ✓).",
    "Ripple delay for 16 bits: C₁₇ = (2·16 + 1)·t = **33t**, and the last sum bit S₁₆ = 32t."
  ],
  exercises:[{q:"Draw a 4-bit ripple-carry adder from full-adder blocks and mark where the carries go.",a:["Four FA blocks stacked: FAᵢ takes Xᵢ, Yᵢ and Cᵢ, gives Sᵢ and Cᵢ₊₁; C₁ is the input carry and C₅ the final carry out.",CIRC.ripple4("The answer drawing. Try X = 1010, Y = 1111: the sum is 1 1001.")]},
    {q:"For an n-bit ripple-carry adder in the lecture's model, give the delay of Sₙ and Cₙ₊₁, and the maximum delay.",a:["Sₙ = **2n·t**, Cₙ₊₁ = **(2n + 1)·t**. The maximum is (2n + 1)·t, set by the final carry."]},
    {q:"Write C₃ in look-ahead form and explain each term in words.",a:["C₃ = G₂ + P₂G₁ + P₂P₁C₁.","A carry leaves position 2 if position 2 generates one (G₂), or position 1 generated one and position 2 propagates it (P₂G₁), or the input carry passes through both positions (P₂P₁C₁)."]},
    {q:"How do you turn a 4-bit adder into an adder/subtractor?",a:["Feed each Yᵢ through an XOR with a control line M, and use M as the carry-in. M = 0 gives X + Y. M = 1 inverts Y and adds 1, which is X + (2s complement of Y) = X − Y."]}
  ],
  real:"Real CPUs use look-ahead ideas (Kogge–Stone, Brent–Kung adders) because a 64-bit ripple adder would be far too slow for a multi-GHz clock.",
  visual:[CIRC.ripple4(),{blocks:{w:330,h:120,nodes:[{id:"f4",label:"FA 4",x:6,y:40,w:62,h:40},{id:"f3",label:"FA 3",x:90,y:40,w:62,h:40},{id:"f2",label:"FA 2",x:174,y:40,w:62,h:40},{id:"f1",label:"FA 1",x:258,y:40,w:62,h:40,hi:1}],wires:[["f1","f2","C2=3t"],["f2","f3","C3=5t"],["f3","f4","C4=7t"]],cap:"Ripple carry: each full adder waits for the carry from its right neighbour. C5 comes out at 9t."}}]
},

{ id:"M1", part:"Combinational circuits", title:"Decoders and encoders",
  nutshell:"An **n : 2ⁿ decoder** turns an n-bit code into **one active output line** (it produces all 2ⁿ minterms). An **encoder** does the reverse: exactly one of 2ⁿ input lines is 1 and it outputs that line's n-bit code. A **priority encoder** handles several active inputs by choosing the highest-priority one.",
  explain:[
    "**2×4 decoder:** F₀ = X'Y', F₁ = X'Y, F₂ = XY', F₃ = XY. A **3×8 decoder** gives F₀ = x'y'z' … F₇ = xyz.",
    "**Any function with a decoder:** an n-input, m-output circuit = one n : 2ⁿ decoder + m OR gates (OR the minterms of each output). Good when there are many outputs, each with few minterms. If a function has many minterms, NOR its 0-rows instead: f = (m₂ + m₃ + m₅)' = M₂·M₃·M₅.",
    "**Enable input:** a decoder with enable E works only when E = 1 (or 0, for active-low). Larger decoders are built from smaller ones: a 3×8 from two 2×4 decoders with enable plus an inverter on the top input w (w' enables the first, w the second).",
    "**8-to-3 (octal-to-binary) encoder:** x = D₄ + D₅ + D₆ + D₇, y = D₂ + D₃ + D₆ + D₇, z = D₁ + D₃ + D₅ + D₇. It works only if exactly one input is 1."
  ],
  example:[
    "**Full adder from a 3×8 decoder (lecture):** S = Σm(1, 2, 4, 7) → OR decoder outputs 1, 2, 4, 7. C = Σm(3, 5, 6, 7) → OR outputs 3, 5, 6, 7.",
    "**4-to-2 priority encoder (D₃ highest):** inputs X 1 0 0 give code 01 because D₁ beats D₀; V = 0 means no input is active."
  ],
  exercises:[{q:"Draw a 2×4 decoder using only NOT and AND gates.",a:["Two inverters give X' and Y'; four 2-input ANDs give the four minterms X'Y', X'Y, XY', XY.",CIRC.decoder2("X","Y","The answer drawing.")]},
    {q:"Lecture exercise: find simplified expressions for x, y and V of the 4-to-2 priority encoder (D₃ highest).",a:["x = 1 when D₂ or D₃ wins: **x = D₂ + D₃**.","y = 1 when D₃ wins, or D₁ wins (D₁ = 1 and D₂ = D₃ = 0): y = D₃ + D₁D₂'D₃' = **D₃ + D₁D₂'**.","**V = D₀ + D₁ + D₂ + D₃** (some input is active)."]},
    {q:"Lecture exercise: build a 4×16 decoder from five 2×4 decoders with enable, and no other gates.",a:["Feed w, x into one 2×4 decoder. Its four outputs enable four more 2×4 decoders, each fed with y, z.","Output k of the first decoder enables the decoder that produces minterms 4k … 4k + 3."]},
    {q:"Implement f(Q, X, P) = Σm(0, 1, 4, 6, 7) with a 3×8 decoder in two ways.",a:["OR gate on outputs 0, 1, 4, 6, 7 (5 inputs).","Or a NOR gate on outputs 2, 3, 5: f = (m₂ + m₃ + m₅)' = ΠM(2, 3, 5). The NOR version needs only 3 inputs."]}
  ],
  real:"Memory chips use decoders to pick one row out of millions from the address bits, and keyboards use encoders to turn the pressed key into a code.",
  visual:[CIRC.decoder2("X","Y"),CIRC.encoder4(),{table:{cls:"mat",head:["X Y","F0","F1","F2","F3"],rows:[["0 0","1","0","0","0"],["0 1","0","1","0","0"],["1 0","0","0","1","0"],["1 1","0","0","0","1"]]}},{blocks:{w:300,h:150,nodes:[{id:"in",label:"code X Y",x:10,y:55,w:70,h:40},{id:"d",label:"2×4\ndecoder",x:110,y:45,w:80,h:60,hi:1},{id:"b0",label:"bulb 0",x:220,y:4,w:72,h:28},{id:"b1",label:"bulb 1",x:220,y:42,w:72,h:28},{id:"b2",label:"bulb 2",x:220,y:80,w:72,h:28},{id:"b3",label:"bulb 3",x:220,y:118,w:72,h:28}],wires:[["in","d"],["d","b0"],["d","b1"],["d","b2"],["d","b3"]],cap:"The lecture's light-bulb example: a 2-bit code switches on exactly one of four bulbs."}}]
},

{ id:"M2", part:"Combinational circuits", title:"Multiplexers and demultiplexers",
  nutshell:"A **2ⁿ : 1 multiplexer (MUX)** uses n **select lines** to pass one of 2ⁿ data inputs to the output: a data selector. A **demultiplexer** sends one input to one of 2ⁿ outputs; it is the same circuit as a **decoder with enable**. A 2ⁿ:1 MUX can implement any function of n variables, and a **2ⁿ⁻¹ : 1** MUX is enough.",
  explain:[
    "**4:1 MUX:** Y = I₀·S₁'S₀' + I₁·S₁'S₀ + I₂·S₁S₀' + I₃·S₁S₀, the sum of (data line × select minterm).",
    "**1-to-4 demux:** Y₀ = D·S₁'S₀', Y₁ = D·S₁'S₀, Y₂ = D·S₁S₀', Y₃ = D·S₁S₀. Compare with a 2×4 decoder whose enable is D.",
    {h:"Function with a 2ⁿ:1 MUX"},
    {ol:["Write F as a sum of minterms.","Connect the n variables to the select lines.","Put 1 on data line i if mᵢ is in F, else 0."]},
    {h:"Function with a smaller 2ⁿ⁻¹:1 MUX"},
    {ol:["Keep one variable (usually the last) for the data lines; the others drive the selects.","For each pair of rows (that variable = 0, = 1), the data line is 0, 1, the variable, or its complement."]},
    "Larger MUXes come from smaller ones: an 8:1 from two 4:1 MUXes and a 2:1, or from four 2:1 MUXes and a 4:1."
  ],
  example:[
    "**Lecture:** F(A,B,C) = Σm(0, 1, 3, 6) with a 4:1 MUX, selects A, B:",
    {table:{head:["A B","rows","F","data line"],rows:[["0 0","m0, m1","1, 1","1"],["0 1","m2, m3","0, 1","C"],["1 0","m4, m5","0, 0","0"],["1 1","m6, m7","1, 0","C'"]]}}
  ],
  exercises:[{q:"Draw a 4:1 multiplexer at gate level (data I₀–I₃, selects S₁ S₀).",a:["Invert both selects; four 3-input ANDs, one per data line with its select minterm; one 4-input OR.",CIRC.mux4("The answer drawing.")]},
    {q:"Implement F(A,B,C) = Σm(1, 3, 5, 6) with an 8:1 MUX, then with a 4:1 MUX.",a:["8:1, selects A B C: data lines 0 1 0 1 0 1 1 0.","4:1, selects A B: I₀ = C (m₁), I₁ = C (m₃), I₂ = C (m₅), I₃ = C' (m₆)."]},
    {q:"Sheet 2, Q5: implement F₁ = Σm(1,3,4,7,9,11,12,15), F₂ = Σm(0,2,5,7,8,10,13,15) and F₃ = Σm(2,3,6,7,12,13,14,15) using only MSI blocks.",a:["**With one 4×16 decoder:** feed A B C D in; F₁ = OR of outputs 1, 3, 4, 7, 9, 11, 12, 15; F₂ = OR of 0, 2, 5, 7, 8, 10, 13, 15; F₃ = OR of 2, 3, 6, 7, 12, 13, 14, 15.","**With three 8:1 MUXes** (selects A, B, C; D goes to the data lines):",{table:{head:["ABC","000","001","010","011","100","101","110","111"],rows:[["F₁","D","D","D'","D","D","D","D'","D"],["F₂","D'","D'","D","D","D'","D'","D","D"],["F₃","0","1","0","1","0","0","1","1"]]}},"(As a check, the minimal SOPs are F₂ = BD + B'D' and F₃ = AB + A'C.)"]},
    {q:"Why is a demultiplexer the same circuit as a decoder with enable?",a:["Both compute D·(select minterm) on each output line. Call the data input D the enable E, and the select lines the code inputs, and the two truth tables are identical."]}
  ],
  real:"A CPU's register file uses multiplexers to choose which register's value goes to the ALU; that choice is made by the register numbers inside each instruction.",
  visual:[CIRC.mux4(),{blocks:{w:300,h:180,nodes:[{id:"i0",label:"I0 = 1",x:6,y:6,w:70,h:30},{id:"i1",label:"I1 = C",x:6,y:48,w:70,h:30},{id:"i2",label:"I2 = 0",x:6,y:90,w:70,h:30},{id:"i3",label:"I3 = C'",x:6,y:132,w:70,h:30},{id:"m",label:"4:1\nMUX",x:120,y:50,w:70,h:70,hi:1},{id:"y",label:"F",x:228,y:70,w:56,h:30},{id:"s",label:"A, B",x:120,y:142,w:70,h:30}],wires:[["i0","m"],["i1","m"],["i2","m"],["i3","m"],["m","y"],["s","m","select"]],cap:"F = Σm(0,1,3,6) with a 4:1 MUX: A and B choose the line, C goes into the data."}}]
},

{ id:"M3", part:"Combinational circuits", title:"Sequential circuits: the D flip-flop",
  nutshell:"A **sequential circuit** has **memory**: its output depends on the inputs and the stored **state**. The basic memory element is the **D flip-flop**: at each active **clock edge** it copies its input D to its output Q, and holds Q until the next edge.",
  explain:[
    "Combinational blocks (gates, adders, MUXes) forget everything; sequential blocks (registers, counters, memories) are combinational logic plus flip-flops.",
    "**D flip-flop:** inputs D and the clock; output Q (and often Q'). Between clock edges Q does not change even if D changes. One flip-flop stores **1 bit**; n flip-flops sharing a clock form an **n-bit register**.",
    "Next-state view: Q(next) = D. To build a counter or state machine, compute D from the current state with combinational logic, so Q(next) = f(Q, inputs)."
  ],
  example:[
    "A 1-bit **toggle**: connect Q' back into D. On every clock edge Q flips: 0, 1, 0, 1 … which divides the clock frequency by 2."
  ],
  exercises:[
    {q:"Q = 0 and D changes 0 → 1 → 0 between two clock edges. What is Q after the next edge?",a:["Only the value of D **at the edge** counts. D = 0 at the edge, so Q stays **0**."]},
    {q:"How many D flip-flops do you need for a register holding one MIPS word?",a:["A MIPS word is 32 bits: **32 flip-flops**."]},
    {q:"Is a ROM combinational or sequential?",a:["Reading a ROM is a fixed mapping from address to data with no state, so it behaves as **combinational** logic (like a programmed truth table)."]}
  ],
  real:"All 32 MIPS registers, the program counter and the pipeline registers in a CPU are made of flip-flops that update on each tick of the clock.",
  visual:[CIRC.srLatch("Inside memory: an SR latch made of two NOR gates. The feedback wires hold one bit; a D flip-flop is built from latches like this plus clock control. Try S = 1, then S = 0: Q stays 1."),{blocks:{w:300,h:140,nodes:[{id:"d",label:"D",x:10,y:30,w:50,h:32},{id:"ff",label:"D flip-flop",x:100,y:20,w:100,h:54,hi:1},{id:"q",label:"Q",x:240,y:30,w:50,h:32},{id:"clk",label:"clock",x:100,y:100,w:100,h:30}],wires:[["d","ff"],["ff","q"],["clk","ff","edge"]],cap:"Q takes the value of D only at the clock edge, then holds it."}}]
},

{ id:"X1", part:"Exercise sheets", title:"Sheet 1, part II: design problems",
  nutshell:"The three design problems from Sheet 1, solved with the full method: **truth table → Σm → K-map → minimal expression → circuit**. Try each one on paper before you open the solution.",
  explain:[
    "Translate the English rules into rows of the truth table one input combination at a time. \"However\" or \"must remain off\" usually describes rows that override the main rule.",
    "When no two 1s are adjacent on the K-map (like divisibility by 3), the minimal SOP is just the list of minterms, and XOR/XNOR forms may give a smaller circuit."
  ],
  example:[
    "**Traffic warning (II.1).** A = car on the main road, B = pedestrian request, C = emergency vehicle. F turns on for B or C, but must stay off when A = 1 and C = 0.",
    {table:{head:["A B C","F","why"],rows:[["0 0 0","0","no request"],["0 0 1","1","emergency"],["0 1 0","1","pedestrian"],["0 1 1","1","both"],["1 0 0","0","no request"],["1 0 1","1","emergency beats the car"],["1 1 0","0","car and no emergency: off"],["1 1 1","1","emergency"]]}},
    {kmap:{vars:["A","B","C"],ones:[1,2,3,5,7],groups:[{cells:[1,3,5,7],label:"C"},{cells:[2,3],label:"A'·B"}]}},
    "**F = A'B + C**: one NOT, one AND, one OR."
  ],
  exercises:[
    {q:"II.2: a 4-bit unsigned number ABCD (A is the MSB). F = 1 if the number is divisible by 3, including 0. Find F.",a:["Multiples of 3 in 0–15: 0, 3, 6, 9, 12, 15, so F = Σm(0, 3, 6, 9, 12, 15).",{kmap:{vars:["A","B","C","D"],ones:[0,3,6,9,12,15]}},"No two 1s are adjacent, so the minimal SOP has six 4-literal terms: F = A'B'C'D' + A'B'CD + A'BCD' + AB'C'D + ABC'D' + ABCD.","Circuit: four NOT gates, six 4-input AND gates and one 6-input OR gate. For full marks show the truth table, the minterm list, the K-map (to show no grouping is possible) and the circuit."]},
    {q:"II.3: the majority circuit. Give F and the gate count.",a:["F = AB + AC + BC: three 2-input AND gates and one 3-input OR gate (see topic A1)."]},
    {q:"II.1 again: implement F = A'B + C with NAND gates only.",a:["F = NAND(NAND(A', B), C'), with A' = NAND(A, A) and C' = NAND(C, C): **4 NAND gates**."]}
  ],
  real:"Real traffic controllers start exactly like this: list every sensor combination, decide the output for each, then let the logic be minimised.",
  visual:[{switches:{vars:["a","b","c"],outs:["(¬a ∧ b) ∨ c"],cap:"Traffic light F = A'B + C. a = car, b = pedestrian, c = emergency. Try a = 1, b = 1, c = 0: the light stays off."}}]
},

{ id:"X2", part:"Exercise sheets", title:"Sheet 2: equivalence, derivatives and a control unit",
  nutshell:"Sheet 2 goes beyond simplification: prove two circuits are **equivalent**, find **Boolean derivatives** (which input can flip the output), and design an **arithmetic unit** from adders and multiplexers.",
  explain:[
    "**Equivalence:** two functions are equal if they agree on every row of the truth table, or if algebra turns one into the other. Minimising both to the same minimal form also proves it.",
    "**Boolean derivative:** ∂F/∂A = F(0, B, C, D) ⊕ F(1, B, C, D). It is 1 exactly for the inputs where flipping A flips F, so it tells you when A matters (sensitivity analysis, used in testing chips)."
  ],
  example:[
    "**Q2.** F₁ = AB + A'C + BC and F₂ = (A + C)(A' + B)(B + C).",
    "Consensus removes BC from F₁: F₁ = AB + A'C. For F₂: (A + C)(A' + B) = AA' + AB + A'C + BC = AB + A'C (consensus again), and multiplying by (B + C) changes nothing, so F₂ = AB + A'C.",
    {tt:"(a ∧ b) ∨ (¬a ∧ c) ∨ (b ∧ c)",vs:"(a ∨ c) ∧ (¬a ∨ b) ∧ (b ∨ c)"},
    "**F₁ ≡ F₂ = AB + A'C.** Gate count: both originals need 3 two-input gates + one 3-input gate + one NOT (5 gates); the minimal form needs 2 AND + 1 OR + 1 NOT (4 gates)."
  ],
  exercises:[
    {q:"Q3: F(A,B,C) = ((A + B)(B' + C))' + ABC'. Simplify F, find F', and give both as minimal SOPs.",a:["DeMorgan: ((A + B)(B' + C))' = (A + B)' + (B' + C)' = A'B' + BC'. ABC' is absorbed by BC'.","**F = A'B' + BC'** = Σm(0, 1, 2, 6).","**F' = AB' + BC** = Σm(3, 4, 5, 7)."]},
    {q:"Q4: for F = AB + A'C + BD, compute and simplify ∂F/∂A, ∂F/∂B, ∂F/∂C and ∂F/∂D.",a:["∂F/∂A: F(A=0) = C + BD, F(A=1) = B. XOR gives **B'C + BC'D'**.","∂F/∂B: F(B=0) = A'C, F(B=1) = A + C + D. XOR gives **A + C'D**.","∂F/∂C: F(C=0) = AB + BD, F(C=1) = A' + B. XOR gives **A'B' + A'D'**.","∂F/∂D: F(D=0) = AB + A'C, F(D=1) = AB + A'C + B. XOR gives **A'BC'**: D only matters when A = 0, B = 1, C = 0."]},
    {q:"Q6: design the arithmetic unit R = A + B (OP = 00), A − B (01), A + 1 (10), A − 1 (11), where A and B are decimal digits from two 10-to-4 encoders.",a:["a) Each 10-to-4 encoder turns the one active key line Dₖ into the 4-bit BCD code of k (for example D₇ → 0111): bit 3 = D₈ + D₉, bit 2 = D₄ + D₅ + D₆ + D₇, bit 1 = D₂ + D₃ + D₆ + D₇, bit 0 = D₁ + D₃ + D₅ + D₇ + D₉.","b) Use **one** 4-bit adder (5-bit result with the carry, since A + B can reach 18). Choose its second operand and carry-in with OP: A + B → (B, 0); A − B → (B', 1), the 2s complement of B; A + 1 → (0001, 0); A − 1 → (1111, 0), which is −1 in 2s complement.","c) A 4:1 MUX per operand bit, with OP as the select lines, picks B, B', 0001 or 1111, and a 4:1 MUX picks the carry-in 0, 1, 0, 0. The adder output is R. (A design with four separate units and a 4:1 MUX on each result bit is also correct, but needs more hardware.)"]}
  ],
  real:"This is a tiny ALU: a real one also uses OP bits to pick between adding, AND, OR and comparison. In MIPS, the funct field of an R-format instruction plays the role of OP.",
  visual:[{blocks:{w:330,h:190,nodes:[{id:"a",label:"A (BCD)",x:6,y:10,w:80,h:32},{id:"b",label:"B, B', 0001, 1111",x:6,y:80,w:132,h:34},{id:"op",label:"OP",x:6,y:150,w:60,h:30},{id:"mx",label:"4:1 MUX\nper bit",x:160,y:72,w:74,h:50,hi:1},{id:"add",label:"4-bit\nadder",x:252,y:30,w:70,h:56},{id:"r",label:"R",x:252,y:130,w:70,h:30}],wires:[["a","add"],["b","mx"],["op","mx","select"],["mx","add"],["add","r"]],cap:"One adder, with a MUX choosing the second operand (and the carry-in) by OP."}}]
}

);
