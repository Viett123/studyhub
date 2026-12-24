# Algebra micro-lectures: the plan (64 videos)

Exam: 28 Dec 2026, 90 min, 8-10 questions, no calculator, one two-sided handwritten cheat sheet, pens only. About 45% linear algebra, 55% logic, relations, number theory.
Real papers seen: practice test WS19/20 (PT), final WS20/21 (F20), final WS22/23 (F22). Sheet = the lecturer's exercise sheet.
Columns: file id | lesson (for lesson.py) | title | part | "next" line | scope: what this video teaches, and only this | example to use | exam link

## Block 1 (writer 1)
algebra-V1a | V1 | Dot product, length and angle | Part 1 of 2 | Next: areas with vectors | length from Pythagoras; the dot product as "how much two arrows agree" (positive, zero, negative); right angle exactly when it is 0; cos formula; unit vector in one line | Sheet Q15 angle ABC with A(1,1,1) B(2,2,1) C(2,1,2): 60 degrees | PT Q1, Sheet Q9/Q15: "orthogonal?", "angle?", "unit vector"
algebra-V1b | V1 | Areas with vectors | Part 2 of 2 | Next: linear systems | why ad-bc is the parallelogram's area in the plane (picture); in space use the cross product, its length is the area; triangle = half | F20 Q2(b) u=(2,3), v=(4,1): 10; then triangle ABC from part 1: root 3 over 2 | F20 Q2, Sheet Q10/Q15/Q30
algebra-S1 | S1 | How many solutions? | - | Next: Gaussian elimination | two lines crossing, parallel, identical = one, none, infinitely many; what each looks like in the last row of the echelon form; rank test in words | one small system changed in one number to give all three cases | F22 Q3, PT Q2, Sheet Q3/Q6
algebra-S2a | (done: the model file)
algebra-S2b | S2 | Free variables and parameters | Part 2 of 2 | Next: the null space | what a free variable is (a column without a pivot) and writing the solution as point + t times direction; then a parameter in the last row: ask "can the pivot be 0?" | Class quiz (x,y)=(1+3y,y), then Sheet Q6 with a: last row (0 0 a^2-16 | a-4) | PT Q2 (lambda), Sheet Q6, Q23, Q24
algebra-S3 | S3 | The null space | - | Next: matrix operations | Ax=0: which inputs are crushed to zero; always contains 0; free variables give the basis vectors; dimension = number of free variables | F20 Q3 or F22 Q3 from the lesson | F20 Q3, F22 Q3, PT Q3 (basis and dimension of the solution space)

## Block 2 (writer 2)
algebra-X1 | X1 | Why matrices multiply that way | - | Next: the inverse | row times column as "do B first, then A"; sizes must match (m x n)(n x p); AB is not BA; transpose flips and reverses the order of a product | a 2x3 times 3x2 product, one entry in detail | PT Q1(b), F22 Q2, Sheet Q3/Q7/Q11
algebra-X2 | X2 | The inverse of a matrix | - | Next: determinants | the matrix that undoes A; exists exactly when det is not 0; why (A | I) becomes (I | A inverse): the row steps that turn A into I turn I into the inverse; 2x2 shortcut; use it to solve Ax=b | the lesson's example by Gauss-Jordan | F20 Q4 (invertible, find the inverse, solve), Sheet Q20/Q25/Q27
algebra-D1a | D1 | What a determinant is | Part 1 of 2 | Next: determinant shortcuts | det = by how much the matrix scales area (sign = flip), 0 = everything squashed flat; ad-bc; cofactor expansion with the plus/minus chessboard; pick the row or column with the most zeros | Sheet Q18(a) or the lesson's 3x3 (det 52) | F22 Q4, F20 Q4, Sheet Q18
algebra-D1b | D1 | Determinant shortcuts | Part 2 of 2 | Next: Cramer's rule | swap flips the sign, scaling a row scales det, adding a row multiple changes nothing (why: area picture); triangular = product of the diagonal; det(AB), det(A^T), and det(cA)=c^n det A with why n times | PT Q1(d): 5x5, det M=2, det(-2M^2) = -128; then a 4x4 made triangular if time allows | PT Q1(d), F22 Q4, Sheet Q16/Q19
algebra-D2 | D2 | Cramer's rule | - | Next: vector spaces | when det is not 0 there is exactly one solution, and each unknown is a ratio of two determinants: replace that column by b; when to prefer it (one unknown wanted, parameters) | the lesson's example | PT Q2 (unique solution and Cramer), Sheet Q28

## Block 3 (writer 3)
algebra-W1 | W1 | What is a subspace? | - | Next: span | a flat set through 0 you cannot leave by adding or scaling; the three checks; how to write the proof in exam form; fast ways to say no (0 missing, x>=0, x*y) | a plane or solution set from the lesson/Sheet Q1; one non-example | F20 Q3(b), Sheet Q1, Q8, Q11
algebra-W2a | W2 | Span: what can you reach? | Part 1 of 2 | Next: linear independence | all places you can reach by scaling and adding; one vector a line, two a plane, a third may add nothing; "is b in the span?" = solve a system | (5,6) in Span{(1,2),(3,4)}: -1 and 2 | Sheet Q2/Q3/Q4
algebra-W2b | W2 | Linear independence | Part 2 of 2 | Next: basis and dimension | no vector is wasted; test: only zero coefficients give 0 = a pivot in every column (or det not 0); shortcuts (0 vector, too many vectors, multiples) | PT Q1(c) u,v,w with w=u+v, and h=6 by det if time allows | PT Q1(c), Sheet Q5/Q7/Q9/Q12
algebra-W3 | W3 | Basis and dimension | - | Next: linear maps | a basis reaches everything with nothing wasted; dimension = how many; how to extract a basis from a list by pivots (take the ORIGINAL columns) | the lesson's example | F20 Q3(c), Sheet Q6/Q9/Q10/Q13
algebra-F1a | F1 | Linear maps and their matrix | Part 1 of 2 | Next: kernel and image | grid lines stay straight, parallel and evenly spaced, 0 stays; two tests; columns of the matrix are where e1 and e2 land; finding T from two known values | F22 Q5: T(1,1)=(1,-2), T(2,3)=(-2,5) | F22 Q5, PT Q4 (prove linear), Sheet Q1/Q2
algebra-F1b | F1 | Kernel and image | Part 2 of 2 | Next: rotations and reflections | kernel = inputs crushed to 0, image = outputs you can hit; dim V = dim ker + dim im shown on a picture | A = (0 2; 0 2): kernel span (1,0), image span (1,1) | Sheet Q4/Q5/Q7/Q8
algebra-F1c | F1 | Prove that a map is linear | Part 3 of 3 | Next: rotations and reflections | the proof in the lines you write: letter vectors, put in, sort, split; pull out c; one counterexample for "not linear" | PT Q4 | PT Q4
algebra-F2 | F2 | Rotations, reflections, projections | - | Next: logic | build each matrix by asking where e1 and e2 go; rotation by theta, reflection, projection; do two maps in order = product right to left | F20 Q5: rotation by pi/4 | F20 Q5, Sheet Q3

## Block 4 (writer 4)
algebra-L1 | L1 | Statements and logic | - | Next: not, and, or | what is a statement (true or false, not both); questions/orders/x>3 are not; naming with p, q; translating a sentence | lesson examples | F22 Q6 (translate an argument)
algebra-L2 | L2 | Not, and, or | - | Next: if ... then | truth tables of the three; "or" includes both; negating a sentence correctly | lesson example | PT Q6, Sheet Q1
algebra-L3 | L3 | If p then q | - | Next: bigger truth tables | a promise: broken only when p is true and q is false; why false => anything is true; converse vs contrapositive; iff | lesson example | PT Q6, Sheet Q2/Q3, F20 Q6
algebra-L4 | L4 | Building truth tables | - | Next: Boolean functions | 2^n rows and how to list them without missing one; operator priority (not, and, or, then, iff); work column by column from the inside | Sheet Q2: not p and (p => q), or the lesson's | PT Q6, Sheet Q2/Q4/Q6
algebra-L5 | L5 | Boolean functions | - | Next: equivalence and De Morgan | a formula as a machine from bits to a bit; how many exist: 2^(2^n) and why; reading a function from its table | lesson example | F20/F22 true-false parts
algebra-L6 | L6 | Equivalence and De Morgan | - | Next: CNF and DNF | same truth table = same meaning; De Morgan by meaning (not (rich and famous)); p=>q is not p or q; tautology; proving with laws, naming each law | negate and simplify, Sheet Q5 or lesson | F20 Q6/Q7, F22 Q6, Sheet Q3/Q5

## Block 5 (writer 5)
algebra-L7 | L7 | DNF and CNF | - | Next: satisfiable or not | DNF: one "and" per T row, joined by "or" (why it works); CNF: one "or" per F row with everything negated (why); don't mix them up | lesson example | F20 Q7, exam true-false
algebra-L8 | L8 | Satisfiable, tautology, contradiction | - | Next: valid arguments | at least one T / all T / no T in the last column; how to decide fast without the full table; SAT idea in one line | Sheet Q14 or lesson | F20 Q7, Sheet Q14
algebra-L9 | L9 | Is the argument valid? | - | Next: proofs | premises true forces conclusion true; modus ponens, modus tollens, syllogism; the two famous fallacies; test: find a row with true premises and a false conclusion | one of Sheet Q7-Q10 or F22 Q6 from the lesson | F22 Q6, F20 Q7, Sheet Q7-Q10, Q13
algebra-L9b1 | L9b | Direct proof and contraposition | Part 1 of 2 | Next: contradiction and induction | how to START a proof: assume p, unfold the definition, reach q; when to flip to not q => not p; the layout that earns marks | lesson examples (odd/even or divisibility) | Sheet Q11/Q12
algebra-L9b2 | L9b | Contradiction and induction | Part 2 of 2 | Next: for all, there exists | the two other proof shapes, as far as the lesson covers them (check the lesson; if induction is not there, give the video to contradiction and the lesson's third method); show the skeleton first, then fill it | lesson examples | Sheet Q11/Q12, NT proofs
algebra-L10 | L10 | For all, there exists | - | Next: order and negation | universal = a long "and", existential = a long "or"; the domain decides; one counterexample kills "for all" | lesson example | F20 Q6, Sheet Q15
algebra-L11 | L11 | Order and negation of quantifiers | - | Next: sets | "everyone has a mother" vs "one mother for everyone"; push the "not" inside: flip each quantifier, negate the end | lesson example | F20 Q6, Sheet Q15

## Block 6 (writer 6)
algebra-R1 | R1 | Sets, elements, subsets | - | Next: complement | element vs subset ({1} vs 1 as boxes); empty set is a subset of everything and why; order and repeats don't matter | lesson example | true-false parts
algebra-R2 | R2 | Universe and complement | - | Next: set operations | "not in A" only makes sense inside a universe | lesson example | true-false parts
algebra-R3 | R3 | Union, intersection, difference | - | Next: set laws | the four operations with one Venn picture and one pair of sets; link to or, and, and-not, xor | lesson example | Relations sheet Q9
algebra-R4 | R4 | Set laws and how to prove them | - | Next: Cartesian product | laws are the logic laws in disguise; two ways to prove: element argument, laws step by step | a De Morgan law for sets from the lesson | proof questions
algebra-R5 | R5 | Cartesian product and counting | - | Next: sets as bit strings | ordered pairs as a grid; |A x B| = |A||B| and why; order matters; inclusion-exclusion if the lesson has it | lesson example | Relations sheet Q1/Q2
algebra-R6 | R6 | Sets as bit strings | - | Next: the power set | a switch per element; or/and/xor/not on strings = union/intersection/... ; no loops | Relations sheet Q9 or lesson | F20 Q8, Sheet Q9
algebra-R7 | R7 | The power set | - | Next: relations | all subsets; why 2^n (each element in or out); subsets containing two given elements 2^(n-2) | lesson example, F20 Q2(c) | F20 Q2(c), F22 Q8, Sheet Q2

## Block 7 (writer 7)
algebra-R8 | R8 | What is a relation? | - | Next: operations on relations | a relation is a set of pairs = arrows; three views: pairs, arrows, matrix; number of relations 2^(mn) and why | lesson example | F20 Q2(d), Sheet Q2
algebra-R9 | R9 | Operations and the inverse relation | - | Next: composition | union/intersection/difference/complement of arrow sets; the inverse reverses every arrow | lesson example | Sheet Q13
algebra-R10 | R10 | Composition of relations | - | Next: relation matrices | two steps in a row: a to b, then b to c; the order convention of the lecture (check the lesson); R^2 = two steps | lesson example | Sheet Q13/Q15
algebra-R11 | R11 | Relations as matrices | - | Next: the four properties | entry 1 = arrow; union = or, intersection = and, inverse = transpose, composition = Boolean product (why: is there a middle stop?) and its order | lesson example | F20 Q8, Sheet Q13/Q14, F20 Q2(d)
algebra-R12a, algebra-R12b | R12 | The four properties | Parts 1 and 2 | Next: equivalence relations | reflexive, symmetric, antisymmetric, transitive, each by one picture and one matrix test; "empty" cases count as true and why; antisymmetric is not "not symmetric" | F22 Q7 or lesson | F22 Q7, F20 Q8, PT Q7, Sheet Q5-Q8

## Block 8 (writer 8)
algebra-R13a | R13 | Equivalence relations | Part 1 of 2 | Next: classes and partitions | "same kind": reflexive + symmetric + transitive; how to write the three-step proof for full marks | congruence mod 5 or same length bit strings | F20 Q8, F22 Q8, PT Q7, Sheet Q5/Q10/Q23/Q24
algebra-R13b | R13 | Classes and partitions | Part 2 of 2 | Next: closures | the relation cuts the set into boxes that never overlap (why two classes that touch are equal); from relation to partition and back; counting pairs: sum of squares | partition {1,3,5},{2,4}: 13 pairs, classes mod 5 | F20 Q8, F22 Q8, PT Q7
algebra-R14 | R14 | Closures | - | Next: Warshall's algorithm | add the fewest arrows needed; reflexive: loops; symmetric: reverse arrows; transitive: keep adding shortcuts until nothing new (one round is not enough: show it) | lesson example | PT Q7, Sheet Q16/Q17/Q20/Q21
algebra-R15 | R15 | Warshall's algorithm | - | Next: partial orders | allow one more middle stop at a time; the quick hand method: for step k, every row with a 1 in column k gets row k "or"-ed in | the lesson's 4x4 | Sheet Q19, PT Q7
algebra-R16a | R16 | Partial orders | Part 1 of 2 | Next: Hasse diagrams | reflexive + antisymmetric + transitive = "comes before or equal"; not everything must be comparable (divides, subset); total order | divides on a small set | Sheet Q12/Q25/Q26
algebra-R16b | R16 | Hasse diagrams | Part 2 of 2 | Next: division and mod | draw the graph, drop loops, drop shortcuts, point up; read maximal, minimal, greatest, least from it | divisors of 12 or the lesson's | Sheet Q28

## Block 9 (writer 9)
algebra-T1 | T1 | Division with remainder and mod | - | Next: the gcd | a = q*b + r with 0 <= r < b; negatives: r is never negative (clock picture); a congruent b; calculate with remainders at every step | F20 -2020 mod 7 (it is 3), last digit question Sheet Q1/Q2 | F20 Q1, PT Q5, Sheet Q1/Q2
algebra-T1b | T1 | The check digit | Part 2 of 2 | Next: the gcd | weighted sum mod 11, why it catches a wrong digit or a swap, finding the last digit | F20 Q9 with 12345678, Sheet Q24/Q25 | F20 Q9
algebra-T2a | T2 | Euclid's algorithm | Part 1 of 2 | Next: Bezout backwards | why gcd(a,b)=gcd(b, a mod b) (common divisors survive the subtraction: tiles picture); the table of divisions; last non-zero remainder; lcm from gcd | gcd(252,198)=18, lcm 2772 | F22 t/f, Sheet Q9/Q10
algebra-T2b | T2 | Bezout: Euclid backwards | Part 2 of 2 | Next: inverses mod n | write the gcd as s*a + t*b by substituting upwards; keep the original numbers, never multiply them out; check at the end | 60 and 7: 1 = 2*60 - 17*7 | PT Q8, F20 Q10, F22 Q9, Sheet Q11
algebra-T3a | T3 | Inverses mod n | Part 1 of 3 | Next: Euler's phi | "dividing" on a clock; an inverse exists exactly when gcd=1 (why: ring picture, multiples reach 1 or miss it); get it from Bezout; solve ax=b | 5x=8 in Z11: 6; 2 has none in Z10 | PT Q8(a), F22 Q9, Sheet Q14-Q18
algebra-T3b | T3 | Euler's phi | Part 2 of 3 | Next: big powers mod n | phi counts the invertible numbers; prime, prime power, product of two primes, each with a why (cross out multiples); | phi(75)=40, phi(1024)=512 | PT Q8(b), F20 Q10, Sheet Q8
algebra-T3c | T3 | Big powers mod n by hand | Part 3 of 3 | Next: classical ciphers | Fermat/Euler: powers go round in a cycle, so shrink the exponent; repeated squaring when that doesn't help | 3^100 mod 7 = 4; one repeated-squaring example | F20 Q10, Sheet Q3/Q30

## Block 10 (writer 10)
algebra-T4 | T4 | Caesar and multiplicative ciphers | - | Next: RSA | shift and shift back mod 26; multiply by a key, undo with the inverse; valid key needs gcd 1; transposition in one line only | F22 Q9: Z60, key 7, inverse 43, decrypt 39 to 57 | F22 Q2/Q9, F20 Q2(e), Sheet Q12/Q20-Q23
algebra-T5a | T5 | RSA: how it works | Part 1 of 2 | Next: a full RSA question | a padlock anyone can close; the five key steps and what is public/private; why decryption undoes encryption (e*d is 1 more than a multiple of phi); why it is safe | p=3, q=11 tiny numbers | PT Q8, F20 Q10 theory
algebra-T5b | T5 | A full RSA exam question | Part 2 of 2 | Next: groups | the whole F20 Q10 or p=5,q=11,e=3 by hand: n, phi, valid e, d by Euclid backwards, encrypt, check; the trap gcd(e, phi(n)) not gcd(e, n) | F20 Q10 with n=91, e=7, d=31 | F20 Q10, PT Q8, Sheet Q28/Q29
algebra-T6a, algebra-T6b | T6 | Groups | Parts 1 and 2 | Next: the exam plan | a set with one operation where you can always undo; four checks; (Zn,+) and (Zn*, times); order of an element = steps until back at the start; cyclic = one element reaches all | Z15 order of 3 and 10, Z12* not cyclic, from the lesson | PT Q8, Sheet Q2/Q3/Q7
algebra-E1 | E1 | How to get every point | - | Good luck! | the exam plan from the lesson: order of questions, minutes per point, what earns marks when you're stuck, checking tricks for each type (multiply back, plug in, Bezout check), cheat sheet contents | none (use small real snippets) | whole exam
