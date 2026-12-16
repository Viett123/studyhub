window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"R1", part:"Relations", title:"Sets, elements and subsets",
  nutshell:"A **set** is an unordered collection of objects (its elements). **x ∈ X** means x belongs to X. **Y ⊆ X** means every element of Y is also in X.",
  explain:[
    "Name sets with capital letters (A, B, X, Y) and list elements in curly brackets {…}. Order and repeats do not matter. **|X|** is the number of elements, and |X| = +∞ if there are infinitely many.",
    "You can describe a set by listing it, X = {0, 2, 4, …}, or by a property, X = \"all even natural numbers\".",
    "**Subset:** Y ⊆ X if ∀y ∈ Y, y ∈ X. Every set is a subset of itself, and the empty set ∅ is a subset of every set. Use **∉** and **⊄** for \"not in\" and \"not a subset of\".",
    "To show Y ⊄ X, find one element of Y that is not in X."
  ],
  example:[
    "X = even natural numbers, so 10 ∈ X and 11 ∉ X. Y = {2, 4} ⊆ X. Z = natural numbers divisible by 4, so Z ⊆ X.",
    "Z ⊄ Y because 8 ∈ Z but 8 ∉ Y. Y ⊄ Z because 2 ∈ Y but 2 ∉ Z."
  ],
  exercises:[
    {q:"A = {1, 2, 3}, B = {2, 3}. True or false: B ⊆ A, A ⊆ B, 2 ∈ B, {2} ∈ B, {2} ⊆ B.",
     a:["B ⊆ A: **T**. A ⊆ B: **F** (1 ∈ A, 1 ∉ B). 2 ∈ B: **T**.","{2} ∈ B: **F**, because {2} is a set, not one of the elements of B. {2} ⊆ B: **T**."]},
    {q:"Is ∅ ⊆ A for every set A?",
     a:["Yes. ∅ ⊆ A says \"every element of ∅ is in A\". ∅ has no elements, so nothing can break this."]}
  ]
},

{ id:"R2", part:"Relations", title:"Universal set and complement",
  nutshell:"The **complement** X̄ is everything in the universal set U that is **not** in X. It only makes sense relative to U.",
  explain:[
    "The **universal set** U contains all the objects we are talking about. For X ⊆ U, the complement X̄ = {u ∈ U : u ∉ X}.",
    "Same U matters: the complement of the even numbers is the odd numbers if U = ℕ, but a different set if U = ℤ. Taking the complement twice gets you back: the complement of X̄ is X."
  ],
  example:[
    "U = ℕ, X = even natural numbers (|X| = +∞). Then X̄ = odd natural numbers."
  ],
  exercises:[
    {q:"U = {1, …, 8}, X = {2, 3, 5, 7}. Find X̄.",
     a:["X̄ = {1, 4, 6, 8}."]},
    {q:"What is the complement of U itself, and of ∅?",
     a:["The complement of U is ∅, and the complement of ∅ is U."]},
    {q:"U = ℕ and X = multiples of 3. Describe X̄.",
     a:["All natural numbers not divisible by 3 (remainder 1 or 2 when divided by 3)."]}
  ]
},

{ id:"R3", part:"Relations", title:"Union, intersection, difference, symmetric difference",
  nutshell:"**∪** = in X or Y (or both). **∩** = in both. **X \\ Y** = in X but not in Y. **X ⊕ Y** = in exactly one of them.",
  explain:[
    {table:{head:["Operation","Symbol","Elements","Logic twin"],rows:[
      ["Union","X ∪ Y","in X or Y (or both)","∨"],
      ["Intersection","X ∩ Y","in both X and Y","∧"],
      ["Difference","X \\ Y","in X but not in Y","x ∈ X ∧ x ∉ Y"],
      ["Symmetric difference","X ⊕ Y","in X \\ Y or in Y \\ X","exclusive or"]
    ]}},
    "Two useful forms of the symmetric difference: X ⊕ Y = (X \\ Y) ∪ (Y \\ X) = (X ∪ Y) \\ (X ∩ Y).",
    "Counting rule for finite sets: |X ∪ Y| = |X| + |Y| − |X ∩ Y|."
  ],
  example:[
    "X = {1, 2, 3, 5}, Y = {1, 3, 4, 6}.",
    {table:{head:["Set","Result","Size"],rows:[
      ["X ∪ Y","{1, 2, 3, 4, 5, 6}","6"],
      ["X ∩ Y","{1, 3}","2"],
      ["X \\ Y","{2, 5}","2"],
      ["Y \\ X","{4, 6}","2"],
      ["X ⊕ Y","{2, 4, 5, 6}","4"]
    ]}}
  ],
  exercises:[
    {q:"A = {a, b, c, d}, B = {c, d, e}. Find A ∪ B, A ∩ B, A \\ B, B \\ A and A ⊕ B.",
     a:["A ∪ B = {a, b, c, d, e}. A ∩ B = {c, d}. A \\ B = {a, b}. B \\ A = {e}. A ⊕ B = {a, b, e}."]},
    {q:"|X| = 10, |Y| = 7 and |X ∩ Y| = 3. Find |X ∪ Y|.",
     a:["|X ∪ Y| = 10 + 7 − 3 = **14**."]},
    {q:"Simplify X ⊕ X and X ⊕ ∅.",
     a:["X ⊕ X = ∅ (nothing is in exactly one of two identical sets). X ⊕ ∅ = X."]}
  ],
  tools:["set"]
},

{ id:"R4", part:"Relations", title:"Set laws and how to prove them",
  nutshell:"Sets obey the same laws as logic: **De Morgan, distributive, associative**. To prove two sets are equal, show each is a subset of the other.",
  explain:[
    {ul:["**De Morgan:** the complement of X ∪ Y is X̄ ∩ Ȳ, and the complement of X ∩ Y is X̄ ∪ Ȳ.","**Double complement:** the complement of X̄ is X.","**Distributive:** X ∪ (Y ∩ Z) = (X ∪ Y) ∩ (X ∪ Z) and X ∩ (Y ∪ Z) = (X ∩ Y) ∪ (X ∩ Z).","**Associative:** X ∪ (Y ∪ Z) = (X ∪ Y) ∪ Z and X ∩ (Y ∩ Z) = (X ∩ Y) ∩ Z."]},
    "The match with logic: ∪ ↔ ∨, ∩ ↔ ∧, complement ↔ ¬. So set laws can be checked by translating \"x ∈ …\" into logic.",
    "**Proof recipe:** to show X = Y, show X ⊆ Y and Y ⊆ X. Or chain ⇔ steps on \"x ∈ …\" that work in both directions."
  ],
  example:[
    "**Proof of De Morgan (lecture homework).** For any x: x ∈ complement of (X ∪ Y) ⇔ x ∉ X ∪ Y ⇔ (x ∉ X and x ∉ Y) ⇔ (x ∈ X̄ and x ∈ Ȳ) ⇔ x ∈ X̄ ∩ Ȳ. Every step is an equivalence, so the two sets are equal."
  ],
  exercises:[
    {q:"Check De Morgan with U = {1, 2, 3, 4}, X = {1, 2}, Y = {2, 3}.",
     a:["X ∪ Y = {1, 2, 3}, so its complement is {4}.","X̄ = {3, 4} and Ȳ = {1, 4}, so X̄ ∩ Ȳ = {4}. Same set ✓."]},
    {q:"Simplify (X ∪ Y) ∩ (X ∪ Ȳ).",
     a:["Distributive law backwards: = X ∪ (Y ∩ Ȳ) = X ∪ ∅ = **X**."]},
    {q:"Prove X \\ Y = X ∩ Ȳ.",
     a:["x ∈ X \\ Y ⇔ (x ∈ X and x ∉ Y) ⇔ (x ∈ X and x ∈ Ȳ) ⇔ x ∈ X ∩ Ȳ. ∎"]}
  ]
},

{ id:"R5", part:"Relations", title:"Cartesian product and cardinality",
  nutshell:"**X × Y** is the set of all **ordered pairs (x, y)** with x ∈ X and y ∈ Y. If both are finite then **|X × Y| = |X| · |Y|**.",
  explain:[
    "Order matters inside a pair: (a, b) ≠ (b, a) unless a = b. In general X × Y ≠ Y × X, though both have the same size.",
    "Counting: pick the first component in |X| ways and the second in |Y| ways."
  ],
  example:[
    "X = {Vy, Khoa, Nam}, Y = {1.5, 1.7} gives six pairs: (Vy, 1.5), (Vy, 1.7), (Khoa, 1.5), (Khoa, 1.7), (Nam, 1.5), (Nam, 1.7). Check: 3 · 2 = 6.",
    "X = {Apple, Orange, Durian}, Y = {sweet, sour, bitter}: 3 · 3 = 9 pairs, such as (Apple, sweet) and (Apple, sour)."
  ],
  exercises:[
    {q:"X = {1, 2}, Y = {a, b, c}. List X × Y and give |X × Y|.",
     a:["X × Y = {(1,a), (1,b), (1,c), (2,a), (2,b), (2,c)}, so |X × Y| = 6."]},
    {q:"|X| = 5 and |Y| = 4. Find |X × Y| and |Y × X|.",
     a:["Both are 20. They are different sets of pairs but have the same size."]},
    {q:"When is X × Y = Y × X?",
     a:["When X = Y, or when one of the sets is empty (then both products are empty)."]}
  ],
  tools:["set"]
},

{ id:"R6", part:"Relations", title:"Binary strings for sets",
  nutshell:"Fix an order of the universal set U = {u₁, …, uₙ}. A subset X is stored as bits x₁x₂…xₙ with xᵢ = 1 if uᵢ ∈ X. Then **∪ = OR, ∩ = AND, ⊕ = XOR** bit by bit.",
  explain:[
    "A **binary string** of length n is a sequence b₁b₂…bₙ with each bᵢ ∈ {0, 1}. For n = 0 there is just the empty string ε. In general there are **2ⁿ** binary strings of length n (two choices for each position).",
    {ul:["The string for X ∪ Y is x ∨ y, computed position by position: zᵢ = xᵢ ∨ yᵢ.","The string for X ∩ Y is x ∧ y: zᵢ = xᵢ ∧ yᵢ.","The string for X ⊕ Y is x ⊕ y (homework in the lecture): zᵢ = xᵢ ⊕ yᵢ, which is 1 when the bits differ."]},
    "This is how a computer stores a small set: as a bit mask."
  ],
  example:[
    "U = {1, 3, 5, 7, 9}, |U| = 5. X = {1, 5, 9} gives 10101. Y = {1, 3, 9} gives 11001.",
    {table:{head:["","1","3","5","7","9","Set"],rows:[
      ["X","1","0","1","0","1","{1, 5, 9}"],
      ["Y","1","1","0","0","1","{1, 3, 9}"],
      ["X ∪ Y (OR)","1","1","1","0","1","{1, 3, 5, 9}"],
      ["X ∩ Y (AND)","1","0","0","0","1","{1, 9}"],
      ["X ⊕ Y (XOR)","0","1","1","0","0","{3, 5}"]
    ]}}
  ],
  exercises:[
    {q:"U = {1, 2, 3, 4, 5, 6}. Write X = {2, 4, 6} as a binary string.",
     a:["Positions 2, 4, 6 are 1: **010101**."]},
    {q:"With the same U, what set does 110010 represent?",
     a:["Positions 1, 2 and 5 are 1: {1, 2, 5}."]},
    {q:"Use bit strings to compute X ∩ Y, X ∪ Y and X ⊕ Y for X = 010101 and Y = 110010.",
     a:["AND: 010000 = {2}. OR: 110111 = {1, 2, 4, 5, 6}. XOR: 100111 = {1, 4, 5, 6}."]},
    {q:"How many subsets does a 5-element set have?",
     a:["One binary string of length 5 per subset: 2⁵ = **32**."]}
  ],
  tools:["set"]
},

{ id:"R7", part:"Relations", title:"Power set",
  nutshell:"The **power set P(X)** (also written 2^X) is the set of **all subsets** of X, including ∅ and X itself. If |X| is finite, **|P(X)| = 2^|X|**.",
  explain:[
    "Why 2ⁿ? A subset of an n-element set is decided by saying \"in\" or \"out\" for each element. That is exactly a binary string of length n, and there are 2ⁿ of those. So there is a one-to-one correspondence between P(X) and binary strings of length n.",
    "The elements of P(X) are sets. So {a} ∈ P({a}), but a ∉ P({a})."
  ],
  example:[
    "X = {a}: P(X) = {∅, {a}}.",
    "X = {A, O}: P(X) = {∅, {A}, {O}, {A, O}}, matching strings 00, 10, 01, 11. So |P(X)| = 4 = 2²."
  ],
  exercises:[
    {q:"List P({1, 2, 3}).",
     a:["∅, {1}, {2}, {3}, {1,2}, {1,3}, {2,3}, {1,2,3}. That is 8 = 2³ subsets."]},
    {q:"|P(X)| = 64. How many elements does X have?",
     a:["2ⁿ = 64 gives n = **6**."]},
    {q:"Challenge: find |P(P(∅))|.",
     a:["P(∅) = {∅} has 1 element. P({∅}) = {∅, {∅}} has 2 elements. So |P(P(∅))| = **2**."]}
  ]
},

{ id:"R8", part:"Relations", title:"Binary relations",
  nutshell:"A **binary relation R from X to Y** is just a **subset of X × Y**: the set of pairs that are \"related\". If X = Y we say R is a relation **on** X.",
  explain:[
    "We write (x, y) ∈ R, or sometimes x R y. In everyday terms a relation says how two collections of objects are connected: students and GPAs, fruits and tastes, lecturers and students.",
    "Because a relation is a set of pairs, you describe it either by listing pairs or by a rule."
  ],
  example:[
    {table:{head:["Relation","Rule or pairs","Notes"],rows:[
      ["Fruits → tastes","R = {(A, So), (A, Sw), (D, B)} from {A, O, D} to {Sw, So, B}","A pair is in R if the fruit has that taste"],
      ["Divisibility on {1,…,15}","R = {(x, y) : x is divisible by y}","(4,2) ∈ R, (6,3) ∈ R, (x,1) ∈ R; (6,4) ∉ R, (5,4) ∉ R"],
      ["Order on ℝ","R = {(x, y) : x ≤ y}","an order relation"],
      ["Congruence mod n on ℤ","R = {(x, y) : x ≡ y (mod n)}, i.e. n divides x − y","n = 5: (7,2), (23,3), (−2,3), (15,10) ∈ R"],
      ["Siblings in a family","R = {(x, y) : x and y are brothers or sisters}","R⁻¹ = R"]
    ]}}
  ],
  exercises:[
    {q:"X = {1, 2, 3}. List the relation R on X given by x < y.",
     a:["R = {(1,2), (1,3), (2,3)}."]},
    {q:"Congruence mod 4 on ℤ. Is (10, 2) in R? Is (7, 2) in R?",
     a:["10 − 2 = 8 is divisible by 4, so (10, 2) ∈ R. 7 − 2 = 5 is not, so (7, 2) ∉ R."]},
    {q:"How many different relations are there from a 2-element set X to a 3-element set Y?",
     a:["A relation is a subset of X × Y, which has 6 elements. So there are 2⁶ = **64** relations."]}
  ],
  tools:["rel"]
},

{ id:"R9", part:"Relations", title:"Operations on relations and the inverse",
  nutshell:"Relations are sets, so ∪, ∩, complement, difference and ⊕ all work on them. The **inverse R⁻¹** flips every pair.",
  explain:[
    "Let R₁, R₂ ⊆ X × Y. Then R₁ ∪ R₂, R₁ ∩ R₂, R₁ \\ R₂ and R₁ ⊕ R₂ are again relations from X to Y. The **complement** is R̄₁ = (X × Y) \\ R₁ = {(x, y) ∈ X × Y : (x, y) ∉ R₁}.",
    "**Inverse relation:** for R ⊆ X × Y, R⁻¹ = {(y, x) ∈ Y × X : (x, y) ∈ R}, a relation from Y to X.",
    "R and R⁻¹ live in different products (X × Y and Y × X), so they are not equal in general. If R is symmetric, R⁻¹ = R. Example: the inverse of ≤ is ≥."
  ],
  example:[
    "R = {(A, So), (A, Sw), (D, B)}, then R⁻¹ = {(So, A), (Sw, A), (B, D)}."
  ],
  exercises:[
    {q:"X = Y = {1, 2, 3}, R₁ = {(1,2), (2,3)}, R₂ = {(2,3), (3,1)}. Find R₁ ∪ R₂, R₁ ∩ R₂, R₁ \\ R₂, R₁ ⊕ R₂ and R₁⁻¹.",
     a:["R₁ ∪ R₂ = {(1,2), (2,3), (3,1)}. R₁ ∩ R₂ = {(2,3)}. R₁ \\ R₂ = {(1,2)}.","R₁ ⊕ R₂ = {(1,2), (3,1)}. R₁⁻¹ = {(2,1), (3,2)}."]},
    {q:"R is the relation \"x < y\" on ℝ. What is R⁻¹?",
     a:["R⁻¹ = {(y, x) : x < y} = {(a, b) : a > b}, the relation \"a > b\"."]}
  ],
  tools:["rel"]
},

{ id:"R10", part:"Relations", title:"Composition of relations",
  nutshell:"**S ∘ R** chains two relations: (x, z) ∈ S ∘ R if you can go from x to some y by R, and from that y to z by S.",
  explain:[
    "Take R ⊆ X × Y and S ⊆ Y × Z. Then **S ∘ R = {(x, z) ∈ X × Z : ∃y ∈ Y with (x, y) ∈ R and (y, z) ∈ S}**.",
    "Read it right to left, like functions: R acts first, S second. In general **S ∘ R ≠ R ∘ S**, and R ∘ S may not even be defined.",
    "Powers: R² = R ∘ R, and Rⁿ = R ∘ R ∘ … ∘ R (n times). They matter for transitivity and closures later."
  ],
  example:[
    "People → fruits by R = {(V, B), (N, A), (N, O)}. Fruits → tastes by S = {(A, So), (A, Sw), (O, So), (B, Sw)}.",
    "V goes to B, B goes to Sw, so (V, Sw). N goes to A, then So and Sw; N also goes to O, then So. Result: **S ∘ R = {(V, Sw), (N, So), (N, Sw)}**."
  ],
  exercises:[
    {q:"R = {(1,a), (2,a), (3,b)} from {1,2,3} to {a,b}. S = {(a,x), (b,y), (b,z)} from {a,b} to {x,y,z}. Find S ∘ R.",
     a:["1 → a → x, 2 → a → x, 3 → b → y and 3 → b → z.","S ∘ R = {(1,x), (2,x), (3,y), (3,z)}."]},
    {q:"R = {(1,2), (2,3)} on {1, 2, 3}. Find R ∘ R.",
     a:["Only 1 → 2 → 3 works. R² = {(1,3)}."]}
  ],
  tools:["rel"]
},

{ id:"R11", part:"Relations", title:"Matrix representation",
  nutshell:"Fix an order of X and Y. R becomes an m × n **0/1 matrix** with entry 1 exactly when (xᵢ, yⱼ) ∈ R. Relation operations become matrix operations.",
  explain:[
    "For R ⊆ X × Y with |X| = m and |Y| = n, M_R = (aᵢⱼ) with aᵢⱼ = 1 if (xᵢ, yⱼ) ∈ R, else 0. The number of pairs |R| is the number of 1s.",
    {table:{head:["Relation operation","Matrix operation"],rows:[
      ["Inverse R⁻¹","transpose: M_{R⁻¹} = (M_R)ᵀ"],
      ["Union R ∪ S","entrywise OR: M_R ∨ M_S"],
      ["Intersection R ∩ S","entrywise AND: M_R ∧ M_S"],
      ["Difference R \\ S","entrywise a \\ b (1 only where a = 1 and b = 0)"],
      ["Symmetric difference R ⊕ S","entrywise XOR"],
      ["Composition S ∘ R","Boolean product: M_R ⊙ M_S"]
    ]}},
    "**Boolean product** A ⊙ B for A (m × n) and B (n × p): cᵢⱼ = (aᵢ₁ ∧ b₁ⱼ) ∨ (aᵢ₂ ∧ b₂ⱼ) ∨ … ∨ (aᵢₙ ∧ bₙⱼ). It is ordinary matrix multiplication with ∧ for × and ∨ for +.",
    {note:"Order trap: the matrix of S ∘ R is M_R ⊙ M_S (R first). The matrices appear in the same order as you apply the relations, even though the relation symbol is written the other way."}
  ],
  example:[
    "People {V, N}, fruits {A, O, B}, tastes {So, Sw}. R = {(V,B), (N,A), (N,O)} and S as in the composition topic.",
    {table:{cls:"mat",head:["M_R","A","O","B"],rows:[["V","0","0","1"],["N","1","1","0"]]}},
    {table:{cls:"mat",head:["M_S","So","Sw"],rows:[["A","1","1"],["O","1","0"],["B","0","1"]]}},
    {table:{cls:"mat",head:["M_R ⊙ M_S","So","Sw"],rows:[["V","0","1"],["N","1","1"]]}},
    "The 1s give S ∘ R = {(V, Sw), (N, So), (N, Sw)}, as before.",
    "Divisibility (a | b) on {1, 2, 3, 4}:",
    {table:{cls:"mat",head:["a | b","1","2","3","4"],rows:[["1","1","1","1","1"],["2","0","1","0","1"],["3","0","0","1","0"],["4","0","0","0","1"]]}}
  ],
  exercises:[
    {q:"X = {1, 2, 3}, R = {(1,1), (1,3), (2,2), (3,1)}. Write M_R.",
     a:[{table:{cls:"mat",head:["","1","2","3"],rows:[["1","1","0","1"],["2","0","1","0"],["3","1","0","0"]]}}]},
    {q:"Compute the Boolean product [[1,0],[1,1]] ⊙ [[0,1],[1,0]].",
     a:["Row 1: (1∧0)∨(0∧1) = 0 and (1∧1)∨(0∧0) = 1. Row 2: (1∧0)∨(1∧1) = 1 and (1∧1)∨(1∧0) = 1.",{table:{cls:"mat",head:["","c1","c2"],rows:[["r1","0","1"],["r2","1","1"]]}}]},
    {q:"How do you read R⁻¹ off the matrix M_R?",
     a:["Transpose it: swap rows and columns. A 1 at row i, column j becomes a 1 at row j, column i."]}
  ],
  tools:["rel"]
},

{ id:"R12", part:"Relations", title:"Reflexive, symmetric, antisymmetric, transitive",
  nutshell:"For a relation R on X: **reflexive** (every x relates to itself), **symmetric** (x R y ⇒ y R x), **antisymmetric** (x R y and y R x ⇒ x = y), **transitive** (x R y and y R z ⇒ x R z).",
  explain:[
    {table:{head:["Property","Definition","Matrix test","Graph picture"],rows:[
      ["Reflexive","(x, x) ∈ R for all x","all 1s on the main diagonal","a loop at every point"],
      ["Symmetric","(x, y) ∈ R ⇒ (y, x) ∈ R","M = Mᵀ (also R⁻¹ = R)","every arrow has a return arrow"],
      ["Antisymmetric","(x, y) ∈ R and (y, x) ∈ R ⇒ x = y","no 1 whose mirror entry is also 1, off the diagonal","no two-way arrows between different points"],
      ["Transitive","(x, y) ∈ R and (y, z) ∈ R ⇒ (x, z) ∈ R","R² ⊆ R, i.e. M ⊙ M ≤ M","every two-step path has a shortcut"]
    ]}},
    "**Common mistakes.** Symmetric and antisymmetric are not opposites: the equality relation is both, and some relations are neither. To show a property fails, give one counterexample. To show it holds, check every case.",
    {h:"Lecture examples"},
    {table:{head:["Relation","Refl.","Sym.","Antisym.","Trans."],rows:[
      ["\"a divides b\" on positive integers","yes","no","yes","yes"],
      ["\"friends\" on Facebook","no (you cannot friend yourself)","yes","no","no"],
      ["x ≤ y on ℝ","yes","no","yes","yes"],
      ["x ≡ y (mod n) on ℤ","yes","yes","no","yes"]
    ]}},
    "Friends is not transitive because a–b and b–c friends does not make a–c friends. Divides is not symmetric because 2 divides 4 but 4 does not divide 2."
  ],
  example:[
    "R = {(1,1), (2,2), (3,3), (1,2), (2,1)} on {1, 2, 3}. Reflexive: yes. Symmetric: yes. Antisymmetric: **no**, because (1,2) and (2,1) are both in R with 1 ≠ 2. Transitive: yes (for example (1,2),(2,1) force (1,1), which is there)."
  ],
  exercises:[
    {q:"Decide the four properties of x < y on ℝ.",
     a:["Reflexive: **no** (x < x is false). Symmetric: **no** (1 < 2 but not 2 < 1).","Antisymmetric: **yes**, the condition (x,y) and (y,x) both in R never happens, so nothing can break it. Transitive: **yes**."]},
    {q:"On ℤ let x R y mean \"x + y is even\". Which properties hold?",
     a:["Reflexive: x + x = 2x is even. **Yes.** Symmetric: x + y = y + x. **Yes.**","Antisymmetric: (1,3) and (3,1) are both in R, so **no**.","Transitive: (x + y) + (y + z) is even, and it equals x + z + 2y, so x + z is even. **Yes.** So R is an equivalence relation (same parity)."]},
    {q:"A relation on {a, b, c} has the matrix with 1s only on the main diagonal. Which properties hold?",
     a:["It is the equality relation. Reflexive, symmetric, antisymmetric and transitive all hold."]}
  ],
  tools:["rel"]
},

{ id:"R13", part:"Relations", title:"Equivalence relations, classes, partitions",
  nutshell:"An **equivalence relation** is reflexive + symmetric + transitive: it means \"same kind\". It splits the set into non-overlapping **classes** (a **partition**), and every partition gives an equivalence relation back.",
  explain:[
    "Write a ~ b for (a, b) ∈ R. The **equivalence class** of a is [a] = {b ∈ X : a ~ b}, and a is a **representative** of that class.",
    "**Theorem.** For an equivalence relation, these are equivalent: a ~ b, [a] = [b], [a] ∩ [b] ≠ ∅. So any two classes are either **equal** or **disjoint**.",
    "A **partition** of a non-empty set X into k blocks is a set of k subsets B₁, …, B_k with X = B₁ ∪ … ∪ B_k, Bᵢ ∩ Bⱼ = ∅ for i ≠ j, and every Bᵢ ≠ ∅.",
    "**Theorem (one-to-one correspondence).** Equivalence relations on X ⟷ partitions of X. In graph language the blocks are the connected components.",
    "A relation that is reflexive and transitive but not symmetric (like \"divides\") is not an equivalence relation."
  ],
  example:[
    "**Congruence mod 5 on ℤ.** The classes are [0], [1], [2], [3], [4], and ℤ = [0] ∪ [1] ∪ [2] ∪ [3] ∪ [4].",
    "[2] = {…, −3, 2, 7, 12, 17, …} = [7] = [−3]. Also [0] = {…, −5, 0, 5, 10, …} and [1] = {…, −4, 1, 6, …}. The number 6 lies in [1], so [6] = [1].",
    "**Same city.** X = students, a ~ b if they come from the same city. This is an equivalence relation and the classes are the students from HN, HCM, VT, …",
    "**Small partition.** X = {a, b, c, d} with blocks {a, b, c} and {d}. The relation has (a,a), (b,b), (c,c), (a,b), (b,a), (a,c), (c,a), (b,c), (c,b), (d,d)."
  ],
  exercises:[
    {q:"Congruence mod 3 on ℤ. How many classes are there? Write [5] and [0].",
     a:["Three classes: [0], [1], [2].","[5] = [2] = {…, −4, −1, 2, 5, 8, …}. [0] = {…, −6, −3, 0, 3, 6, …}."]},
    {q:"Partition {1,2,3,4,5} into blocks {1,3,5} and {2,4}. How many pairs are in the equivalence relation?",
     a:["Every pair inside a block: 3·3 + 2·2 = 9 + 4 = **13** pairs. For example (1,1), (1,3), (1,5), (3,1), …, (2,4), (4,2)."]},
    {q:"Matrices: A ~ B if A = P B P⁻¹ for some invertible P. Show it is an equivalence relation.",
     a:["Reflexive: A = I · A · I⁻¹.","Symmetric: if A = P B P⁻¹ then B = P⁻¹ A P = P⁻¹ A (P⁻¹)⁻¹.","Transitive (lecture homework): if A = P B P⁻¹ and B = Q C Q⁻¹ then A = (PQ) C (PQ)⁻¹. ∎"]}
  ],
  tools:["rel"]
},

{ id:"R14", part:"Relations", title:"Closures of a relation",
  nutshell:"The **closure** of R is the smallest relation containing R that has the property you want (reflexive, symmetric or transitive). You build it by adding as few pairs as possible.",
  explain:[
    "Think of R as train routes. If it lacks a property, \"construct new railways\" so the new network has it, using as few new lines as possible.",
    {table:{head:["Closure","Formula","Matrix form"],rows:[
      ["Reflexive","R ∪ {(x, x) : x ∈ X}","M_R ∨ Iₙ"],
      ["Symmetric","R ∪ R⁻¹","M_R ∨ (M_R)ᵀ"],
      ["Transitive","R ∪ R² ∪ R³ ∪ … ∪ Rⁿ  (n = |X|)","M_R ∨ M_R^[2] ∨ … ∨ M_R^[n]"]
    ]}},
    "The transitive closure is also the **connectivity relation** R* : (x, y) ∈ R* exactly when there is a path from x to y in the graph of R. A shortest path never needs more than n steps, which is why you stop at Rⁿ.",
    "Test for transitivity: R is transitive ⇔ R² ⊆ R, because R² holds the pairs reachable in two steps and transitivity says these must already be in R."
  ],
  example:[
    "R = {(a,b), (a,c), (b,a)} on {a, b, c}.",
    {ul:["**Symmetric closure:** add (c, a). Result {(a,b), (a,c), (b,a), (c,a)}.","**Reflexive closure:** add (a,a), (b,b), (c,c).","**Transitive closure:** R² = {(a,a), (b,b), (b,c)}. Adding it gives {(a,a), (a,b), (a,c), (b,a), (b,b), (b,c)}, and R³ adds nothing new."]}
  ],
  exercises:[
    {q:"R = {(1,2), (2,3)} on {1, 2, 3}. Find the symmetric, reflexive and transitive closures.",
     a:["Symmetric: {(1,2), (2,1), (2,3), (3,2)}.","Reflexive: R plus (1,1), (2,2), (3,3).","Transitive: add (1,3) because 1 → 2 → 3. Result {(1,2), (2,3), (1,3)}."]},
    {q:"R = {(1,2), (2,3), (3,1)}. Find the transitive closure.",
     a:["It is a cycle, so every point reaches every point, including itself. The closure is all 9 pairs of {1,2,3} × {1,2,3}."]},
    {q:"Why is the symmetric closure R ∪ R⁻¹?",
     a:["Symmetry needs (y, x) for every (x, y) ∈ R, and those pairs are exactly R⁻¹. Adding nothing more keeps the closure as small as possible."]}
  ],
  tools:["rel"]
},

{ id:"R15", part:"Relations", title:"Warshall's algorithm",
  nutshell:"Warshall's algorithm finds the **transitive closure** by adding **one intermediate point at a time**. It needs about n³ steps, much better than the n⁴ of the naive method.",
  explain:[
    "Naive way: compute M ∨ M^[2] ∨ … ∨ M^[n]. That means n − 1 matrix products, each costing about n³, so roughly **n⁴** operations in total.",
    {h:"Warshall (recursive)"},
    {ol:["Start with W₀ = M_R.","For k = 1, 2, …, n: **W_k = W_{k−1} ∨ (k-th column of W_{k−1} ⊙ k-th row of W_{k−1})**.","M_{R*} = W_n."]},
    "Meaning: W_k has a 1 at (i, j) when i is connected to j using only intermediate points among 1, …, k. The product (column k ⊙ row k) has a 1 at (i, j) exactly when i reaches k and k reaches j, so we add (i, j) with k as the middle. Each step costs about n², so the total is about **n³**."
  ],
  example:[
    "R = {(a,b), (a,c), (b,a)} on {a, b, c} (order a, b, c).",
    {table:{cls:"mat",head:["W₀ = M_R","a","b","c"],rows:[["a","0","1","1"],["b","1","0","0"],["c","0","0","0"]]}},
    "k = 1 (point a): column a = (0,1,0), row a = (0,1,1). Their product has 1s at (b,b) and (b,c), so we add (b,b), (b,c).",
    {table:{cls:"mat",head:["W₁","a","b","c"],rows:[["a","0","1","1"],["b","1","1","1"],["c","0","0","0"]]}},
    "k = 2 (point b): column b = (1,1,0), row b = (1,1,1). Their product has 1s in rows a and b, but only (a, a) is new, so we add (a, a) and rows a and b are now all 1.",
    {table:{cls:"mat",head:["W₂","a","b","c"],rows:[["a","1","1","1"],["b","1","1","1"],["c","0","0","0"]]}},
    "k = 3 (point c): row c is all 0, so nothing is added. W₃ = W₂ = M_{R*}."
  ],
  exercises:[
    {q:"Apply Warshall to the relation 1 → 2 → 3 (matrix rows (0,1,0), (0,0,1), (0,0,0)).",
     a:["k = 1: column 1 is all 0, nothing added.","k = 2: column 2 = (1,0,0), row 2 = (0,0,1). Add (1,3).",{table:{cls:"mat",head:["W₂","1","2","3"],rows:[["1","0","1","1"],["2","0","0","1"],["3","0","0","0"]]}},"k = 3: row 3 is all 0, nothing more. The closure is {(1,2), (2,3), (1,3)}."]},
    {q:"For n = 100, roughly how many times fewer basic steps does Warshall use than the naive way?",
     a:["Naive ≈ n⁴ = 10⁸, Warshall ≈ n³ = 10⁶, so about 100 times fewer (n times fewer in general)."]}
  ],
  tools:["rel"]
},

{ id:"R16", part:"Relations", title:"Partial orders, posets, Hasse diagrams",
  nutshell:"A **partial order** is reflexive + **antisymmetric** + transitive: a \"≤\"-like ordering where some elements can be incomparable. A **Hasse diagram** draws it with only the \"cover\" edges, smaller elements lower.",
  explain:[
    "A relation R on X that is reflexive, antisymmetric and transitive is a partial order (p.o.r.), and (X, R) is called a **poset**.",
    {table:{head:["","Equivalence relation","Partial order"],rows:[["Reflexive","yes","yes"],["Symmetric","yes","no (antisymmetric instead)"],["Transitive","yes","yes"],["Typical example","congruence mod n","divides, ≤, ⊆"]]}},
    "Examples of posets: (ℝ, ≤); divisibility on the positive integers; (P(X), ⊆); words in dictionary (lexicographic) order, e.g. Hoang < Thanh < Toan. Applications include scheduling (what must come before what) and information flow.",
    {note:"Check the set when you write (ℤ, |). On all of ℤ, divisibility is not antisymmetric because 2 | −2 and −2 | 2. Use the positive integers."},
    {h:"Hasse diagrams"},
    {ul:["Smaller elements are drawn below larger ones.","Draw an edge between a and b if **b covers a**: a ≠ b, (a, b) ∈ R, and there is no c with (a, c) ∈ R and (c, b) ∈ R, other than a and b themselves.","Leave out loops and any edge that follows from transitivity."]}
  ],
  example:[
    "Divisibility on X = {3, 4, 6, 12}. 6 covers 3. 12 covers 4 and 6. 12 does **not** cover 3 because 3 | 6 and 6 | 12.",
    {hasse:{nodes:{"3":[0,0],"4":[2,0],"6":[0,1],"12":[1,2]},edges:[["3","6"],["6","12"],["4","12"]]}},
    "(P({a, b}), ⊆), where ⊆ is the containment relation, gives a diamond:",
    {hasse:{nodes:{"∅":[1,0],"{a}":[0,1],"{b}":[2,1],"{a,b}":[1,2]},edges:[["∅","{a}"],["∅","{b}"],["{a}","{a,b}"],["{b}","{a,b}"]]}}
  ],
  exercises:[
    {q:"Is x ≤ y on ℕ a partial order? Is it an equivalence relation?",
     a:["Reflexive, antisymmetric and transitive: **a partial order**. Not symmetric (1 ≤ 2 but not 2 ≤ 1), so **not** an equivalence relation."]},
    {q:"Describe the Hasse diagram of divisibility on {1, 2, 3, 6}.",
     a:["1 at the bottom, 2 and 3 above it, 6 at the top. Edges: 1–2, 1–3, 2–6, 3–6. There is no 1–6 edge because it follows from 1 | 2 | 6.",{hasse:{nodes:{"1":[1,0],"2":[0,1],"3":[2,1],"6":[1,2]},edges:[["1","2"],["1","3"],["2","6"],["3","6"]]}}]},
    {q:"Divisibility on {2, 3, 4, 6, 12}. Which elements does 12 cover?",
     a:["12 covers **4** and **6**. It does not cover 2 (2 | 4 | 12) or 3 (3 | 6 | 12)."]},
    {q:"Lecture exercise: X = {1, 2}, R = {(B, C) : B ⊆ C} on P(X). Which properties hold?",
     a:["Elements: ∅, {1}, {2}, {1,2}. The matrix is:",{table:{cls:"mat",head:["","∅","{1}","{2}","{1,2}"],rows:[["∅","1","1","1","1"],["{1}","0","1","0","1"],["{2}","0","0","1","1"],["{1,2}","0","0","0","1"]]}},"Reflexive: yes (diagonal all 1). Symmetric: no (M ≠ Mᵀ). Antisymmetric: yes. Transitive: yes (B ⊆ C ⊆ D gives B ⊆ D).","So R is a **partial order**, not an equivalence relation. |R| = 9 (number of 1s)."]}
  ]
}

);
