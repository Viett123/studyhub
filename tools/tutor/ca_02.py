from h import w, code, table
C = {}
W = {"ca": C}

# ---------------- B1
C[("B1", 0)] = w(
 ["Boolean operators have an order, just like ×, + and − in arithmetic.",
  "NOT works on a single variable first, AND comes next, OR comes last.",
  "Bracket every NOT, then every AND group, and leave the ORs outside."],
 [("Order of operations", "Brackets, then NOT, then AND (·), then OR (+)."),
  ("Do the NOTs", "B' and E' each act on one variable: (B'), (E')."),
  ("Do the ANDs", "(B')·C and D·(E') are the AND groups."),
  ("ORs last", "**A + ((B')·C) + (D·(E'))**.")],
 check="Same as arithmetic: in a + b·c you multiply first.",
 trap="Reading A + B'·C as (A + B')·C.")

C[("B1", 1)] = w(
 ["Simplify one term at a time with the basic laws.",
  "What is anything AND 0? What is 1 AND A?",
  "At the end you will have A OR-ed with itself. What does A + A equal?"],
 [("Term A'·B·0", "Anything AND 0 is 0, so this term is 0."),
  ("Term 1·A", "1 AND A is just A (identity law)."),
  ("What remains", "A + 0 + A."),
  ("Finish", "A + 0 = A, and A + A = A (idempotence), so the expression is **A**.")],
 terms=[("idempotence", "x + x = x and x·x = x")],
 check="Try A = 0: 0 + 0 + 0 = 0. Try A = 1: 1 + 0 + 1 = 1. Equal to A both times.",
 trap="Thinking A + A = 2A: in Boolean algebra 1 + 1 = 1.")

C[("B1", 2)] = w(
 ["Ask for each circuit: does its output depend only on the inputs right now, or also on something it remembers?",
  "A counter shows the next number. What does it need to know to do that?",
  "An adder: if you know both numbers, do you need any history?"],
 [("Define the two kinds", "**Combinational**: output depends only on the current inputs. **Sequential**: output also depends on stored state."),
  ("Counter", "The next count depends on the current count, which must be remembered → **sequential** (flip-flops)."),
  ("4-bit adder", "The sum depends only on the two inputs → **combinational**.")],
 check="A sequential circuit always contains memory elements (flip-flops); an adder has none.",
 trap="Calling the adder sequential because it has a carry: the carry is computed from the inputs, not stored.")

# ---------------- B2
C[("B2", 0)] = w(
 ["The dual swaps two pairs of symbols and leaves variables alone.",
  "Swap + with ·, and 0 with 1.",
  "Keep the brackets so the grouping stays the same."],
 [("Rule", "Dual: + ↔ ·, 0 ↔ 1; variables and their complements stay unchanged."),
  ("Left side", "a + (b·c) → a·(b + c)."),
  ("Right side", "(a + b)·(a + c) → (a·b) + (a·c)."),
  ("Result", "**a·(b + c) = (a·b) + (a·c)**.")],
 terms=[("duality", "if an identity is true, the identity with + ↔ · and 0 ↔ 1 swapped is also true")],
 check="The dual is the familiar distributive law, which is true, as duality promises.",
 trap="Also complementing the variables: that is DeMorgan, not the dual.")

C[("B2", 1)] = w(
 ["Use the distributive law in its unusual form: X + Y·Z = (X + Y)·(X + Z).",
  "Here the second term is X'·Y, so the role of Y is played by X' and Z by Y.",
  "After distributing, one bracket becomes X + X'. What is that?"],
 [("Distribute OR over AND", "X + X'·Y = (X + X')·(X + Y)."),
  ("Complement law", "X + X' = 1."),
  ("Identity law", "1·(X + Y) = **X + Y**.")],
 check="X = 1: both sides are 1. X = 0: left = Y, right = Y.",
 trap="Trying to factor X out, which does not work here.")

C[("B2", 2)] = w(
 ["DeMorgan: (P + Q)' = P'·Q' and (P·Q)' = P' + Q'.",
  "Complement the whole OR first, then each AND-term inside.",
  "Multiply out the result; look for a term that is the consensus of two others."],
 [("Outer DeMorgan", "(x·y' + x'·z)' = (x·y')' · (x'·z)'."),
  ("Inner DeMorgan", "(x·y')' = x' + y and (x'·z)' = x + z'. So F' = (x' + y)(x + z')."),
  ("Multiply out", "x'x + x'z' + yx + yz' = 0 + x'z' + xy + yz'."),
  ("Consensus", "yz' is the consensus of x'z' and xy (x and x' meet; y·z' is what is left), so it drops out."),
  ("Result", "**F' = x'·z' + x·y**.")],
 terms=[("consensus theorem", "XY + X'Z + YZ = XY + X'Z")],
 check="F = 1 on rows 001, 011, 100, 101. F' must be 1 on 000, 010 (x'z') and 110, 111 (xy): exactly the other four rows.",
 trap="Complementing the variables but forgetting to swap + and ·.")

C[("B2", 3)] = w(
 ["Look for two terms that contain a variable and its complement.",
  "Here A appears in AB and A' in A'C. What do the leftovers B and C multiply to?",
  "The consensus theorem removes exactly that third term."],
 [("Match the pattern", "XY + X'Z + YZ with X = A, Y = B, Z = C."),
  ("Apply the theorem", "XY + X'Z + YZ = XY + X'Z, so B·C can go."),
  ("Why BC adds nothing", "If B = C = 1, then either A = 1 (AB = 1) or A = 0 (A'C = 1): already covered."),
  ("Result", "**A·B + A'·C**.")],
 check="Make a truth table for the 8 rows: both expressions agree everywhere.",
 trap="Removing AB or A'C instead of BC.")

# ---------------- B3
C[("B3", 0)] = w(
 ["SOP = OR of AND-terms. POS = AND of OR-terms. Both are at most two levels deep.",
  "A single product or a single sum can count as both.",
  "If an OR sits inside an AND inside an OR, it is neither."],
 [("X'Y + XY' + XYZ", "An OR of AND-terms: **SOP**."),
  ("(X+Y')(X'+Y)(X'+Z')", "An AND of OR-terms: **POS**."),
  ("X' + Y + Z", "One OR-term (a POS with one factor) and also an OR of single literals (an SOP): **both**."),
  ("X·Y·Z'", "One AND-term (SOP) and an AND of single literals (POS): **both**."),
  ("W·X'·Y + V·(X·Z + W')", "The bracket nests an OR inside an AND inside an OR: three levels, so **neither**.")],
 check="Count the levels of operators from the outside in: SOP and POS never need more than two.",
 trap="Calling the last one SOP because its outermost operator is +.")

C[("B3", 1)] = w(
 ["Minterms come from the rows where F = 1; maxterms from the rows where F = 0.",
  "Write each row number in binary as x y z.",
  "Minterm: prime the variables that are 0. Maxterm: prime the variables that are 1."],
 [("Rows with F = 1", "1, 3, 4, 5 → Σm(1, 3, 4, 5)."),
  ("Write the minterms", "001 → x'y'z, 011 → x'yz, 100 → xy'z', 101 → xy'z."),
  ("Rows with F = 0", "The rest: 0, 2, 6, 7 → ΠM(0, 2, 6, 7)."),
  ("Write the maxterms", "000 → (x+y+z), 010 → (x+y'+z), 110 → (x'+y'+z), 111 → (x'+y'+z').")],
 terms=[("minterm", "an AND of all variables that is 1 on exactly one row"), ("maxterm", "an OR of all variables that is 0 on exactly one row")],
 check="The minterm and maxterm row lists together cover 0 … 7 with no overlap.",
 trap="Using the 1-rows for the maxterms.")

C[("B3", 2)] = w(
 ["Write 5 in binary for x, y, z.",
  "For the minterm, a variable is primed where its bit is 0.",
  "For the maxterm it is the opposite, and the variables are joined with +."],
 [("Binary", "5 = 101 → x = 1, y = 0, z = 1."),
  ("Minterm", "Plain where 1, primed where 0: **m₅ = x·y'·z** (1 only on row 5)."),
  ("Maxterm", "Primed where 1, plain where 0: **M₅ = x' + y + z'** (0 only on row 5).")],
 check="By DeMorgan, (x·y'·z)' = x' + y + z', so m₅' = M₅.",
 trap="Priming the same variables in both.")

# ---------------- G1
C[("G1", 0)] = w(
 ["Build the circuit in the order you evaluate the expression.",
  "The first operation is the NOT on A.",
  "Then AND, then OR."],
 [("NOT", "A goes through an inverter to make A'."),
  ("AND", "A' and B go into an AND gate: A'B."),
  ("OR", "That output and C go into an OR gate; its output is F."),
  ("Count", "1 NOT, 1 AND, 1 OR.")],
 check="A = 0, B = 1, C = 0 → A' = 1, A'B = 1, F = 1.",
 trap="ORing B and C first.")

C[("G1", 1)] = w(
 ["Count one gate per operator in the expression.",
  "Without complemented inputs, each primed variable needs its own inverter.",
  "Count: inverters, ANDs, and the final OR."],
 [("Inverters", "x' and y' each need a NOT: 2 gates."),
  ("ANDs", "x·y' and x'·z: 2 gates."),
  ("OR", "One gate joins them."),
  ("Total", "2 + 2 + 1 = **5 gates**.")],
 check="z is never complemented, so it needs no inverter.",
 trap="Forgetting the inverters.")

C[("G1", 2)] = w(
 ["XOR of two bits is 1 when they differ.",
  "With three inputs, apply XOR two at a time.",
  "In general a chain of XORs counts whether the number of 1s is odd."],
 [("First two", "1 ⊕ 1 = 0 (they are equal)."),
  ("With the third", "0 ⊕ 1 = 1."),
  ("Answer", "**1**."),
  ("General rule", "A multi-input XOR is 1 when an **odd** number of inputs are 1, which is a parity generator.")],
 check="Three 1s is an odd count, so the output is 1.",
 trap="Thinking XOR is 1 only when exactly one input is 1 (true for 2 inputs, not for 3).")

C[("G1", 3)] = w(
 ["Write what the NOR gate outputs as an expression.",
  "Then apply the NOT to that whole expression.",
  "Two complements cancel."],
 [("NOR", "(A + B)'."),
  ("NOT", "((A + B)')'."),
  ("Involution", "A double complement cancels: **A + B**, an ordinary OR.")],
 terms=[("involution", "(x')' = x")],
 check="A = 1, B = 0: NOR gives 0, NOT gives 1 = A + B.",
 trap="Answering A' + B' (that would need NOTs on the inputs).")

# ---------------- G2
C[("G2", 0)] = w(
 ["Use DeMorgan to write x + y using only AND and NOT: x + y = (x'·y')'.",
  "(P·Q)' is exactly a NAND of P and Q.",
  "A NAND with both inputs tied together is an inverter."],
 [("Rewrite", "x + y = (x'·y')' = NAND(x', y')."),
  ("Make x'", "NAND(x, x) = (x·x)' = x'."),
  ("Make y'", "NAND(y, y) = y'."),
  ("Final gate", "NAND(x', y') = x + y. **3 NAND gates**.")],
 check="x = y = 0: x' = y' = 1, NAND(1, 1) = 0 = x + y.",
 trap="Using a NOT gate: the exercise allows NAND gates only.")

C[("G2", 1)] = w(
 ["An SOP becomes two levels of NAND gates directly.",
  "Replace every AND and the final OR with NAND gates.",
  "Check with DeMorgan that NAND(NAND, NAND) is an OR of ANDs."],
 [("First level", "NAND(A, B) = (AB)' and NAND(C, D) = (CD)'."),
  ("Second level", "NAND of those: ((AB)'·(CD)')'."),
  ("DeMorgan", "= AB + CD = F."),
  ("Count", "**3 two-input NAND gates**.")],
 check="A = B = 1: first NAND = 0, so the final NAND = 1 = F.",
 trap="Adding inverters: none of the inputs are complemented here.")

C[("G2", 2)] = w(
 ["Start from the simplified SOP, A'B' + BC'.",
  "SOP → NAND–NAND. Complemented inputs need NAND inverters (NAND(x, x) = x').",
  "Count inverters + first-level NANDs + the final NAND."],
 [("Inverters", "A' = NAND(A, A), B' = NAND(B, B), C' = NAND(C, C): 3 gates."),
  ("First level", "NAND(A', B') and NAND(B, C'): 2 gates."),
  ("Second level", "NAND of those two outputs gives A'B' + BC': 1 gate."),
  ("Total NAND", "3 + 2 + 1 = **6 gates**."),
  ("NOR version", "Use the POS form F = (A' + B)(B' + C'): NOR(A', B), NOR(B', C'), a final NOR, plus 3 NOR inverters: also **6 gates**.")],
 check="A = B = 0: A'B' = 1, so F = 1; the circuit outputs 1.",
 trap="Starting NAND-only from a POS form (NAND–NAND only matches SOP).")

# ---------------- K1
C[("K1", 0)] = w(
 ["Look for pairs of terms that share most of their variables, and absorb small terms into bigger ones.",
  "Useful laws: x + xy = x, and x' + xy = x' + y.",
  "Combine bd' with abd first, then work with ab and a'bc'."],
 [("bd' + abd", "= b(d' + ad) = b(d' + a) = bd' + ab."),
  ("Absorb abc", "ab already covers abc, so F = ab + a'bc' + cd + bd'."),
  ("ab + a'bc'", "= b(a + a'c') = b(a + c') = ab + bc'."),
  ("Group the b-terms", "bc' + bd' = b(c' + d') = b·(cd)'. So F = ab + b·(cd)' + cd."),
  ("Use X + X'Y = X + Y", "With X = cd: cd + b·(cd)' = cd + b. Then ab + b = b."),
  ("Result", "**F = b + c·d**.")],
 check="Draw the K-map: the 1s of the original are exactly the 1s of b + cd.",
 trap="Stopping at four terms; keep applying the laws until nothing changes.")

C[("K1", 1)] = w(
 ["Every term contains A. Factor it out.",
  "One term is absorbed by a shorter term that contains it.",
  "Inside the bracket, use B + B'C = B + C."],
 [("Absorb", "ABC' is covered by AB: drop it."),
  ("Combine", "AB + AB'C = A(B + B'C) = A(B + C)."),
  ("Add AC'", "A(B + C) + AC' = A(B + C + C')."),
  ("Simplify", "C + C' = 1, so A·1 = **A**.")],
 check="A = 0 makes every term 0; A = 1 makes at least one of B, C, C' true.",
 trap="Forgetting that AC' also belongs to the A-group.")

C[("K1", 2)] = w(
 ["Use the POS version of distribution: (X + Y)(X + Z) = X + Y·Z.",
  "The first two brackets share A.",
  "Then multiply by (A' + C) and remove anything that is 0 or absorbed."],
 [("First two brackets", "(A + B)(A + B' + C) = A + B(B' + C) = A + BC."),
  ("Multiply by (A' + C)", "(A + BC)(A' + C) = AA' + AC + A'BC + BC."),
  ("Clean up", "AA' = 0; A'BC is absorbed by BC. Left: AC + BC."),
  ("Factor", "**F = (A + B)·C**.")],
 check="C = 0 → F = 0. C = 1 → F = A + B.",
 trap="Treating BB' as B instead of 0.")

C[("K1", 3)] = w(
 ["Look for a consensus pattern: XY + X'Z + YZ.",
  "Also look for two terms that differ only in one variable being primed.",
  "AD and A'D differ only in A."],
 [("Consensus", "AB + A'C + BC: BC is the consensus → remove it."),
  ("Combine", "AD + A'D = D(A + A') = D."),
  ("Result", "**F = AB + A'C + D**.")],
 check="Check one row: A = 0, B = 1, C = 1, D = 0 gives 1 in the original (A'C) and 1 in the result.",
 trap="Leaving AD and A'D as two terms.")

C[("K1", 4)] = w(
 ["With only three variables, it is easier to list the rows where F = 1 than to juggle the algebra.",
  "Expand each term into the rows (minterms) it covers.",
  "Whatever rows are left over are the 0s. Few 0s → write a maxterm."],
 [("(A + B)'C", "= A'B'C → row 1."),
  ("A(B + C)'", "= AB'C' → row 4."),
  ("A'(B + C)", "= A'B + A'C → rows 1, 2, 3."),
  ("ABC'", "→ row 6."),
  ("(A' + B)(A + C')", "= A'C' + AB + BC' → rows 0, 2, 6, 7."),
  ("Union", "Rows 0, 1, 2, 3, 4, 6, 7: only row 5 (A = 1, B = 0, C = 1) is 0."),
  ("Result", "F = M₅ = **A' + B + C'**.")],
 check="A = 1, B = 0, C = 1 → A' + B + C' = 0 + 0 + 0 = 0, and every other row gives 1.",
 trap="Trying to simplify term by term without seeing that only one row is 0.")

# ---------------- K2
C[("K2", 0)] = w(
 ["In a 3-variable K-map the columns are in Gray code (00, 01, 11, 10), so the first and last columns are neighbours.",
  "Two cells can be grouped if they differ in exactly one variable.",
  "A cell with no neighbouring 1 stays as a full minterm."],
 [("Minterms", "m₀ = a'b'c', m₂ = a'bc', m₅ = ab'c."),
  ("Group m₀ and m₂", "000 and 010 differ only in b (wrap-around neighbours) → a'c'."),
  ("m₅ alone", "Its neighbours 100, 111 and 001 are all 0 → stays ab'c."),
  ("Result", "**F = a'c' + ab'c**.")],
 terms=[("Gray code", "an ordering where neighbours differ in one bit: 00, 01, 11, 10")],
 check="Row 0 and row 2: a'c' = 1. Row 5: ab'c = 1. Nowhere else.",
 trap="Missing the wrap-around and writing three separate minterms.")

C[("K2", 1)] = w(
 ["Turn each product term into the cells it covers.",
  "A 2-literal term covers 2 cells in a 3-variable map; a 3-literal term covers 1.",
  "Then check whether any group can be made bigger."],
 [("x·y", "covers 110 and 111 → m₆, m₇."),
  ("y·z'", "covers 010 and 110 → m₂, m₆."),
  ("x'·y'·z", "covers 001 → m₁."),
  ("Map", {"kmap": {"vars": ["x", "y", "z"], "ones": [1, 2, 6, 7], "groups": [{"cells": [6, 7], "label": "x·y"}, {"cells": [2, 6], "label": "y·z'"}, {"cells": [1], "label": "x'·y'·z"}]}}),
  ("Can anything grow?", "m₁'s neighbours (000, 011, 101) are all 0, and no group of 4 exists. So it is already minimal: **x·y + y·z' + x'·y'·z**.")],
 check="F = Σm(1, 2, 6, 7): four 1s, all covered.",
 trap="Grouping m₁ with m₃ even though m₃ is 0.")

C[("K2", 2)] = w(
 ["Place the six 1s on a 3-variable map.",
  "Look for the biggest group first (a group of 4).",
  "Then cover the remaining 1s with groups of 2, using wrap-around if it helps."],
 [("Map", {"kmap": {"vars": ["A", "B", "C"], "ones": [0, 2, 3, 5, 6, 7]}}),
  ("Group of 4", "m₂, m₃, m₆, m₇ all have B = 1 → **B**."),
  ("m₀", "Pair it with m₂ (wrap-around): A'C'."),
  ("m₅", "Pair it with m₇: AC."),
  ("Result", "**F = B + A'C' + AC**.")],
 check="Every 1 is covered: 0 (A'C'), 2, 3, 6, 7 (B), 5 (AC).",
 trap="Writing four pairs instead of using the group of 4.")

C[("K2", 3)] = w(
 ["In a 4-variable map the edges wrap both ways, so the four corners are neighbours.",
  "Look for groups of 4: the corners, a column, a square.",
  "Every 1 must be covered; groups may overlap."],
 [("Map", {"kmap": {"vars": ["A", "B", "C", "D"], "ones": [0, 1, 2, 3, 5, 7, 8, 10, 11, 14, 15]}}),
  ("Corners", "m₀, m₂, m₈, m₁₀ → B'D'."),
  ("Next group", "m₁, m₃, m₅, m₇ → A'D."),
  ("Last group", "m₁₀, m₁₁, m₁₄, m₁₅ → AC."),
  ("Result", "**F = A'D + AC + B'D'**.")],
 check="Tick every minterm in the list against the three groups; each is covered.",
 trap="Missing that the corners form one group of 4.")

# ---------------- K3
C[("K3", 0)] = w(
 ["First turn each product term into the minterms it covers.",
  "Then group the 1s on a 4-variable map, largest groups first.",
  "The corners are one group."],
 [("Find the 1s", "ABC → 14, 15; B'CD' → 2, 10; AD → 9, 11, 13, 15; B'C'D' → 0, 8. So m(0, 2, 8, 9, 10, 11, 13, 14, 15)."),
  ("Corners", "m₀, m₂, m₈, m₁₀ → B'D'."),
  ("AD", "m₉, m₁₁, m₁₃, m₁₅ → AD."),
  ("AC", "m₁₀, m₁₁, m₁₄, m₁₅ → AC (covers m₁₄)."),
  ("Result", "**F = B'D' + AD + AC**.")],
 check="Each 1 appears in a group; ABC and B'C'D' have been absorbed into bigger groups.",
 trap="Keeping ABC as its own term.")

C[("K3", 1)] = w(
 ["Look for sets of terms that list every combination of some variables.",
  "A'B'C, A'BC, AB'C, ABC: every combination of A and B, always with C.",
  "Do the same for the D-terms."],
 [("Four C-terms", "A'B'C + A'BC + AB'C + ABC = C (A and B take every value)."),
  ("D' terms", "A'BD' + ABD' = BD'."),
  ("D terms", "A'B'D + AB'D = B'D."),
  ("Result", "**F = C + BD' + B'D**, which is C + (B ⊕ D).")],
 check="B'D + BD' is 1 exactly when B and D differ: the XOR.",
 trap="Combining only pairs and stopping with two C-terms.")

C[("K3", 2)] = w(
 ["List the minterms of each term first.",
  "Group on a 4-variable map.",
  "A group is essential if it covers a 1 that no other group covers."],
 [("Find the 1s", "ABC' → 12, 13; AB'D → 9, 11; A'BC'D → 5; BCD → 7, 15; ABD' → 12, 14. So m(5, 7, 9, 11, 12, 13, 14, 15)."),
  ("Group AB", "m₁₂–₁₅."),
  ("Group AD", "m₉, m₁₁, m₁₃, m₁₅."),
  ("Group BD", "m₅, m₇, m₁₃, m₁₅."),
  ("Essential?", "m₁₂ only in AB, m₉ only in AD, m₅ only in BD: all three are essential."),
  ("Result", "**F = AB + AD + BD**.")],
 terms=[("essential prime implicant", "a largest possible group that covers some 1 no other group covers")],
 check="Every 1 in the list lies in at least one group.",
 trap="Dropping BD because it overlaps the others: it is the only group for m₅ and m₇.")

C[("K3", 3)] = w(
 ["Recall what makes a prime implicant essential.",
  "After taking every essential one, are all 1s always covered?",
  "If not, which implicants fill the gaps?"],
 [("Essential PIs", "Each covers a 1 no other PI covers, so a minimal SOP must include them."),
  ("Gaps", "Sometimes the essential PIs leave some 1s uncovered."),
  ("Fill the gaps", "You then choose the cheapest PIs that cover the rest. Those are prime but **not** essential."),
  ("Answer", "**Yes**, a minimal SOP can contain a non-essential prime implicant.")],
 check="Lecture Example #1 used A'B'C this way.",
 trap="Assuming the minimal SOP is always exactly the essential PIs.")

# ---------------- K4
C[("K4", 0)] = w(
 ["A don't-care (X) may be treated as 1 when it makes a group bigger, and ignored otherwise.",
  "Look at the corners: some are 1s, one is an X.",
  "You never have to cover an X."],
 [("Map", {"kmap": {"vars": ["A", "B", "C", "D"], "ones": [2, 8, 10, 15], "dc": [0, 1, 3, 7]}}),
  ("Corners", "m₀ (X), m₂, m₈, m₁₀ → use the X: B'D'."),
  ("m₁₅", "Pair it with m₇ (X) → BCD."),
  ("m₁ and m₃?", "They are only X's: no term is needed."),
  ("Result", "**F = B'D' + BCD**.")],
 terms=[("don't-care", "an input combination that never happens, so its output can be chosen freely")],
 check="The four real 1s (2, 8, 10, 15) are all covered.",
 trap="Adding A'B' to cover the X's at m₁ and m₃.")

C[("K4", 1)] = w(
 ["For a minimal POS, group the **0s**: that gives F'.",
  "Then apply DeMorgan to F' to get F as a product of sums.",
  "The 0s are the minterms not in F."],
 [("List the 0s", "F is 1 on 0, 2, 8, 9, 10, 11, 13, 14, 15, so the 0s are 1, 3, 4, 5, 6, 7, 12."),
  ("Group the 0s", "m₁, 3, 5, 7 → A'D; m₄–₇ → A'B; m₄, 12 → BC'D'."),
  ("F'", "A'D + A'B + BC'D'."),
  ("DeMorgan", "Each AND-term becomes an OR-term with every literal complemented."),
  ("Result", "**F = (A + D')(A + B')(B' + C + D)**.")],
 check="A = 0, D = 1 makes the first bracket 0, so F = 0: matches m₁, 3, 5, 7.",
 trap="Grouping the 1s and calling the result a POS.")

C[("K4", 2)] = w(
 ["Find the rows where F = AB + A'C + D is 0.",
  "F = 0 needs D = 0 and neither AB nor A'C to be 1.",
  "Group those 0s, then DeMorgan."],
 [("The 0s", "D = 0 and AB = 0 and A'C = 0: rows 0, 4, 8, 10."),
  ("Group", "m₀, m₄ → A'C'D'; m₈, m₁₀ → AB'D'."),
  ("F'", "A'C'D' + AB'D'."),
  ("DeMorgan", "(A'C'D')' = A + C + D; (AB'D')' = A' + B + D."),
  ("Result", "**F = (A + C + D)(A' + B + D)**.")],
 check="D = 1 makes both brackets 1, so F = 1, matching the D term.",
 trap="Forgetting to complement every literal when applying DeMorgan.")

C[("K4", 3)] = w(
 ["What does \"don't care\" say about the input combination?",
  "If an output is never used, does its value matter?",
  "Each grouping decision is separate."],
 [("Meaning", "A don't-care combination never occurs, or its output is ignored."),
  ("Consequence", "Its value has no effect on correct operation."),
  ("So", "You may use it as 1 in one group and leave it out (as 0) elsewhere. The finished circuit gives it some fixed value, but nothing ever depends on it.")],
 check="Correctness is only judged on the real 1s and 0s.",
 trap="Thinking a don't-care must be the same value in every group.")
