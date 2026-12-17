from h import w, code, table
C = {}
W = {"ca": C}

# ---------------- A1
C[("A1", 0)] = w(
 ["Write the two outputs as equations first: when is the sum bit 1, and when is there a carry?",
  "S is 1 when an odd number of inputs are 1, which is a chain of XORs. C is 1 when at least two inputs are 1.",
  "C can reuse the first XOR: C = XY + Z·(X ⊕ Y)."],
 [("Sum equation", "S = X ⊕ Y ⊕ Z: two XOR gates in a row. Label the first output X ⊕ Y."),
  ("Carry equation", "A carry comes out if X and Y are both 1 (XY), or if exactly one of them is 1 and Z is 1 (Z·(X ⊕ Y))."),
  ("Carry gates", "One AND for XY, one AND for (X ⊕ Y)·Z (reusing the first XOR), one OR to join them."),
  ("Total", "2 XOR + 2 AND + 1 OR. Label wires X ⊕ Y, XY, (X ⊕ Y)Z, S and C.")],
 terms=[("full adder", "adds three bits (X, Y and a carry-in Z) and gives a sum bit S and a carry-out C")],
 check="X = 1, Y = 1, Z = 0: X ⊕ Y = 0, so S = 0; XY = 1, so C = 1. 1 + 1 = 10₂. ✓",
 trap="Building C as a separate 3-input majority circuit when the XOR can be shared.")

C[("A1", 1)] = w(
 ["A full adder just adds three bits. What is 1 + 1 + 1 in decimal?",
  "Write that number as two binary digits: carry, then sum.",
  "C is the left digit, S the right digit."],
 [("Add", "1 + 1 + 1 = 3."),
  ("To binary", "3 = 11₂."),
  ("Read it", "Left digit = C = **1**, right digit = S = **1**.")],
 check="Row 111 of the full-adder truth table: S = 1, C = 1.",
 trap="Answering S = 0, C = 1 (that is 1 + 1 + 0).")

C[("A1", 2)] = w(
 ["Count the inputs a 4-bit adder has.",
  "A truth table has one row per input combination: 2^(number of inputs).",
  "Compare that number with what you can simplify by hand."],
 [("Count inputs", "4 bits of X + 4 bits of Y + 1 carry-in = 9 inputs."),
  ("Count rows", "2⁹ = **512 rows**, with 5 outputs each."),
  ("Too big", "K-maps work up to about 4–6 variables; 512 rows cannot be simplified by hand."),
  ("Better way", "Design one bit (the full adder) and chain 4 of them: hierarchical design.")],
 check="2⁹ = 2⁸ × 2 = 256 × 2 = 512.",
 trap="Counting only 8 inputs and forgetting the carry-in.")

C[("A1", 3)] = w(
 ["List the input rows that have at least two 1s.",
  "Put those rows on a 3-variable K-map.",
  "Each 1-cell next to m₇ can pair with it."],
 [("Rows with two or three 1s", "011, 101, 110, 111 → F = Σm(3, 5, 6, 7)."),
  ("Map", {"kmap": {"vars": ["A", "B", "C"], "ones": [3, 5, 6, 7]}}),
  ("Group", "m₃ + m₇ = BC; m₅ + m₇ = AC; m₆ + m₇ = AB."),
  ("Write it", "**F = AB + AC + BC**."),
  ("Gates", "Three 2-input ANDs and one 3-input OR.")],
 terms=[("majority function", "output 1 when most of the inputs are 1")],
 check="A = 1, B = 1, C = 0: AB = 1 → F = 1. Only A = 1: all products 0 → F = 0.",
 trap="Using a 3-input AND for each pair: each group only needs two variables.")

# ---------------- A2
C[("A2", 0)] = w(
 ["Use one full adder for each bit position.",
  "Each full adder's carry-out goes somewhere specific: to the next bit up.",
  "The first carry-in is the adder's input carry; the last carry-out is the adder's carry out."],
 [("One block per bit", "FA1 for bit 1, …, FA4 for bit 4. FAᵢ takes Xᵢ and Yᵢ."),
  ("Wire the carries", "Cᵢ₊₁ from FAᵢ goes into the carry-in of FAᵢ₊₁."),
  ("Ends", "C₁ is the input carry (0 when adding); C₅ from FA4 is the final carry out."),
  ("Outputs", "Each FAᵢ gives its sum bit Sᵢ.")],
 terms=[("ripple carry", "the carry passes (ripples) through every stage, one after another")],
 check="X = 1010, Y = 1111: the sum is 1 1001 (C₅ = 1).",
 trap="Feeding the carries downward, from bit 4 to bit 1.")

C[("A2", 1)] = w(
 ["In the lecture's model every gate level costs one delay t.",
  "The carry has to pass through every stage, two gate levels per stage.",
  "Use the lecture's formulas; the last carry is the slowest signal."],
 [("Per stage", "Once a carry arrives, a full adder needs 2 gate levels to produce its own carry."),
  ("Sum of the last stage", "Sₙ is ready at **2n·t**."),
  ("Last carry", "Cₙ₊₁ is ready at **(2n + 1)·t**."),
  ("Maximum", "The whole adder is as slow as its last carry: (2n + 1)·t.")],
 check="Delay grows linearly with n: twice as many bits, roughly twice as slow.",
 trap="Taking the sum delay as the maximum; the final carry is one level later.")

C[("A2", 2)] = w(
 ["Define two signals per bit: G (this bit creates a carry) and P (this bit passes an incoming carry on).",
  "Start from C₃ = G₂ + P₂·C₂.",
  "Substitute C₂ = G₁ + P₁·C₁ and multiply out."],
 [("Definitions", "Gᵢ = XᵢYᵢ (both bits 1 → carry made here). Pᵢ = Xᵢ ⊕ Yᵢ (exactly one bit 1 → an incoming carry passes on)."),
  ("One stage", "C₃ = G₂ + P₂·C₂."),
  ("Substitute", "C₃ = G₂ + P₂(G₁ + P₁C₁) = **G₂ + P₂G₁ + P₂P₁C₁**."),
  ("In words", "A carry reaches position 3 if position 2 makes one, or position 1 makes one and position 2 passes it, or the input carry passes through both.")],
 terms=[("generate (G)", "this bit position creates a carry by itself"), ("propagate (P)", "this bit position passes an incoming carry on")],
 check="Every term uses only inputs and C₁, so all can be computed at once: no waiting for a ripple.",
 trap="Writing C₃ in terms of C₂: that is still ripple, not look-ahead.")

C[("A2", 3)] = w(
 ["X − Y = X + (−Y), and in two's complement −Y = Y' + 1.",
  "You need a way to choose, with one control line, between Y and Y'.",
  "XOR with a control bit M gives Y when M = 0 and Y' when M = 1. Where can the +1 come from?"],
 [("The maths", "X − Y = X + Y' + 1."),
  ("Invert on demand", "Put each Yᵢ through an XOR with control line M: Yᵢ ⊕ 0 = Yᵢ, Yᵢ ⊕ 1 = Yᵢ'."),
  ("The +1", "Feed M into the carry-in C₁ as well."),
  ("Result", "M = 0: X + Y. M = 1: X + Y' + 1 = X − Y.")],
 check="M = 1, X = 0101 (5), Y = 0011 (3): 0101 + 1100 + 1 = 1 0010 → 0010 = 2. ✓",
 trap="Forgetting the +1, which gives X − Y − 1 (1s complement).")

# ---------------- M1
C[("M1", 0)] = w(
 ["A 2×4 decoder has one output per combination of its two inputs.",
  "Each output is a minterm: an AND of X or X' with Y or Y'.",
  "You need inverters for X' and Y', then four ANDs."],
 [("Inverters", "Two NOT gates make X' and Y'."),
  ("Outputs", "F₀ = X'Y', F₁ = X'Y, F₂ = XY', F₃ = XY (X is the high bit)."),
  ("Gates", "Four 2-input ANDs, one per output.")],
 terms=[("decoder", "a circuit with n inputs and 2ⁿ outputs where exactly one output is 1: the one numbered by the input")],
 check="X = 1, Y = 0 (binary 2): only F₂ = XY' is 1.",
 trap="Ordering the outputs with Y as the high bit.")

C[("M1", 1)] = w(
 ["In a priority encoder the highest active input wins; x y is the winner's number in binary.",
  "x is the high bit: which winners (0, 1, 2 or 3) have a high bit of 1?",
  "y is the low bit: winners 1 and 3. Write when each of them wins."],
 [("x (high bit)", "Winners 2 and 3 have x = 1. Input 2 or 3 is the winner whenever D₂ or D₃ is 1 → **x = D₂ + D₃**."),
  ("When does 3 win?", "Whenever D₃ = 1."),
  ("When does 1 win?", "D₁ = 1 and D₂ = 0 and D₃ = 0 → D₁D₂'D₃'."),
  ("y", "y = D₃ + D₁D₂'D₃'. By X + X'Y = X + Y (X = D₃): **y = D₃ + D₁D₂'**."),
  ("V", "Some input is active: **V = D₀ + D₁ + D₂ + D₃**.")],
 check="D₁ = D₂ = 1: winner 2 → x = 1, y = 0 + 1·0 = 0 → \"10\". ✓",
 trap="Writing y = D₁ + D₃, which gives 3 instead of 2 when D₁ and D₂ are both on.")

C[("M1", 2)] = w(
 ["Split the 4 inputs into two high bits and two low bits.",
  "The high bits choose which block of four outputs is active; the low bits choose the line inside the block.",
  "\"Choose a block\" means turning on that decoder's enable."],
 [("First level", "One 2×4 decoder takes w, x. Its four outputs are enables."),
  ("Second level", "Four 2×4 decoders all take y, z. Decoder k is enabled by output k of the first one."),
  ("Numbering", "Line j of the decoder enabled by k is minterm 4k + j."),
  ("Total", "1 + 4 = 5 decoders, no other gates.")],
 terms=[("enable", "an input that switches a decoder on; when it is 0 every output is 0")],
 check="wxyz = 1001 (9): first decoder output 2 → the third decoder; yz = 01 → its line 1 → 4·2 + 1 = 9. ✓",
 trap="Feeding y, z to the first decoder (the high bits must pick the block).")

C[("M1", 3)] = w(
 ["A 3×8 decoder already makes every minterm of Q, X, P.",
  "Way 1: OR together the outputs where f = 1.",
  "Way 2: look at the outputs where f = 0. Fewer of them? Use a NOR."],
 [("Way 1", "OR of outputs 0, 1, 4, 6, 7 (a 5-input OR)."),
  ("Find the 0s", "Rows not listed: 2, 3, 5."),
  ("Way 2", "OR of 2, 3, 5 gives f'; a **NOR** of 2, 3, 5 gives f directly (3 inputs)."),
  ("Choose", "Use whichever set is smaller to save gate inputs.")],
 check="Row 2 (010): output 2 is 1, so the NOR gives 0 = f(2). ✓",
 trap="Using an AND for the 0-rows instead of a NOR.")

# ---------------- M2
C[("M2", 0)] = w(
 ["A 4:1 MUX outputs the data line whose number is on S₁ S₀.",
  "Each data line needs an AND that is open only for its own select code.",
  "That means each AND also takes S₁ or S₁' and S₀ or S₀'."],
 [("Equation", "Y = S₁'S₀'I₀ + S₁'S₀I₁ + S₁S₀'I₂ + S₁S₀I₃."),
  ("Inverters", "Two NOTs make S₁' and S₀'."),
  ("ANDs", "Four 3-input ANDs, one per term."),
  ("OR", "One 4-input OR joins them into Y.")],
 terms=[("multiplexer (MUX)", "a selector: the select inputs choose which data input reaches the output")],
 check="S₁S₀ = 10: only the third AND can be 1, so Y = I₂.",
 trap="Forgetting the data input in each AND (that would just be a decoder).")

C[("M2", 1)] = w(
 ["With an 8:1 MUX, put all of A B C on the selects; each data line is F's value on that row.",
  "With a 4:1 MUX, put only A B on the selects. Look at F on the two rows that share each A B value.",
  "For each pair (C = 0, C = 1) the data line is one of 0, 1, C or C'."],
 [("8:1", "Data lines 0–7 get F's values on rows 0–7: **0 1 0 1 0 1 1 0**."),
  ("4:1: AB = 00", "Rows 0, 1 → F = 0, 1 → I₀ = **C**."),
  ("AB = 01", "Rows 2, 3 → 0, 1 → I₁ = **C**."),
  ("AB = 10", "Rows 4, 5 → 0, 1 → I₂ = **C**."),
  ("AB = 11", "Rows 6, 7 → 1, 0 → I₃ = **C'**.")],
 check="A = 1, B = 1, C = 0 selects I₃ = C' = 1 = F(6). ✓",
 trap="Putting C on the selects and A on the data lines without redoing the table.")

C[("M2", 2)] = w(
 ["A 4×16 decoder makes all 16 minterms; each function is an OR of its own outputs.",
  "With 8:1 MUXes, put A B C on the selects and look at row pairs (D = 0, D = 1).",
  "Each data input is then 0, 1, D or D'."],
 [("Decoder way", "One 4×16 decoder, three OR gates: F₁ ORs outputs 1, 3, 4, 7, 9, 11, 12, 15; F₂ ORs 0, 2, 5, 7, 8, 10, 13, 15; F₃ ORs 2, 3, 6, 7, 12, 13, 14, 15."),
  ("MUX way: method", "ABC = 010 for F₁: minterm 4 (D = 0) is 1 and minterm 5 (D = 1) is 0 → data input D'."),
  ("MUX tables", table(["ABC", "000", "001", "010", "011", "100", "101", "110", "111"], [["F₁", "D", "D", "D'", "D", "D", "D", "D'", "D"], ["F₂", "D'", "D'", "D", "D", "D'", "D'", "D", "D"], ["F₃", "0", "1", "0", "1", "0", "0", "1", "1"]])),
  ("Cross-check", "F₂ = BD + B'D' and F₃ = AB + A'C agree with the tables.")],
 terms=[("MSI block", "a ready-made medium-sized building block: decoder, MUX, adder")],
 check="F₃, ABC = 110: minterms 12 and 13 are both in F₃ → data input 1. ✓",
 trap="Treating each function separately with its own decoder: one decoder serves all three.")

C[("M2", 3)] = w(
 ["Write the equation of output k of a demultiplexer.",
  "Write the equation of output k of a decoder with enable E.",
  "Compare them, renaming D as E."],
 [("Demux output k", "D · (minterm k of the selects): the data goes to the chosen line."),
  ("Decoder output k", "E · (minterm k of the inputs)."),
  ("Compare", "Same equation: call the data input the enable and the selects the code inputs."),
  ("Conclusion", "One circuit, two names.")],
 check="Select = 2, D = 1: only line 2 is 1, exactly like a decoder with input 2 and E = 1.",
 trap="Thinking a demux needs extra gates beyond a decoder.")

# ---------------- M3
C[("M3", 0)] = w(
 ["An edge-triggered D flip-flop only looks at D at one moment.",
  "What is D at the next clock edge?",
  "Changes between edges are ignored."],
 [("Sampling rule", "Q takes the value of D **at the clock edge**."),
  ("Value at the edge", "D has gone back to 0 by then."),
  ("Answer", "Q stays **0**.")],
 terms=[("clock edge", "the instant the clock signal changes (e.g. 0 → 1), when a flip-flop updates")],
 check="The 1 that came and went between edges leaves no trace.",
 trap="Thinking the flip-flop remembers the short 1: that would be a latch.")

C[("M3", 1)] = w(
 ["One D flip-flop stores one bit.",
  "How many bits is one MIPS word?",
  "One flip-flop per bit."],
 [("Word size", "A MIPS word is 32 bits."),
  ("Flip-flops", "**32**, all clocked together."),
  ("Bonus", "The register file has 32 such registers: 32 × 32 = 1024 flip-flops.")],
 check="Bits stored = flip-flops used.",
 trap="Answering 4 (the number of bytes).")

C[("M3", 2)] = w(
 ["Combinational: output depends only on the inputs now. Sequential: also on stored state that changes.",
  "When you read a ROM, what decides the output?",
  "Does the ROM's content change while the circuit runs?"],
 [("What goes in and out", "An address goes in; the stored word for that address comes out."),
  ("No changing state", "The contents are fixed, so the output is a fixed function of the address."),
  ("Answer", "It behaves as **combinational** logic: a stored truth table.")],
 check="Same address in → always the same data out.",
 trap="\"It is memory, so it is sequential\": that is true for a RAM you write to, not for reading a ROM.")
