/* Material added from the whiteboard photos (Algebra.zip). Merged into topics by app.js. */
window.CLASS_ADD = {

R8:{
  explain:[{board:[
    {h:"n-ary relations"},
    "**Definition.** An **m-ary relation** on A₁, A₂, …, Aₘ, where every Aᵢ is a non-empty set, is a subset of the product A₁ × A₂ × … × Aₘ. A binary relation is the case m = 2.",
    "So a relation can link more than two things. Students ⟷ GPA ⟷ scholarship is a 3-ary relation: a subset of Students × GPAs × Scholarships."
  ]}],
  example:[{board:[
    {table:{head:["Relation","Sets","Pairs"],rows:[
      ["Fruits ⟷ tastes","A₁ = fruits, A₂ = tastes","R = {(L, s), (C, f), (O, s), …}"],
      ["Same age","A₁ = A₂ = students","two students are related if they have the same age"],
      ["Less than or equal to","A₁ = A₂ = ℝ","R = {(x, y) ∈ ℝ² : x ≤ y}"]
    ]}}
  ]}],
  exercises:[
    {board:true,q:"Write \"student, GPA, scholarship\" as a 3-ary relation and give one element of it.",
     a:["It is a subset R ⊆ Students × GPAs × Scholarships. An element is a triple, for example (An, 3.6, merit scholarship), meaning the student An has GPA 3.6 and receives the merit scholarship."]}
  ]
},

R9:{
  explain:[{board:[
    {h:"The same operations in set-builder form"},
    {ul:[
      "R₁ ∪ R₂ = {(a, b) ∈ A × B : a R₁ b **or** a R₂ b}",
      "R₁ ∩ R₂ = {(a, b) ∈ A × B : a R₁ b **and** a R₂ b}",
      "R₁ \\ R₂ = {(a, b) ∈ A × B : a R₁ b **but not** a R₂ b}",
      "R₁ ⊕ R₂ = (R₁ \\ R₂) ∪ (R₂ \\ R₁)",
      "R⁻¹ = {(b, a) ∈ B × A : (a, b) ∈ R}"
    ]}
  ]}],
  example:[{board:[
    "A = {a, b, c}, B = {1, 2}. R = {(a, 1), (a, 2), (c, 1)} and R′ = {(c, 1), (b, 2), (a, 1)}.",
    {table:{head:["Set","Result"],rows:[
      ["R̄ (complement in A × B)","{(b, 1), (b, 2), (c, 2)}"],
      ["R ∪ R′","{(a, 1), (a, 2), (c, 1), (b, 2)}"],
      ["R ∩ R′","{(a, 1), (c, 1)}"],
      ["R⁻¹","{(1, a), (2, a), (1, c)}"]
    ]}}
  ]}],
  exercises:[
    {board:true,q:"With the board example above, find R \\ R′, R′ \\ R and R ⊕ R′.",
     a:["R \\ R′ = {(a, 2)}.","R′ \\ R = {(b, 2)}.","R ⊕ R′ = {(a, 2), (b, 2)}."]}
  ]
},

R11:{
  explain:[{board:[
    {h:"Theorem from the board"},
    "Let R₁, R₂ ⊆ A × B with matrices M_{R₁} = (aᵢⱼ) and M_{R₂} = (bᵢⱼ), both m × n. Then:",
    {ol:[
      "M_{R₁⁻¹} = (M_{R₁})ᵀ  (homework)",
      "M_{R̄₁} = J − M_{R₁}, where J is the m × n matrix of all 1s. In words: flip every entry.",
      "M_{R₁ ∪ R₂} = M_{R₁} ∨ M_{R₂} = (aᵢⱼ ∨ bᵢⱼ)",
      "M_{R₁ ∩ R₂} = M_{R₁} ∧ M_{R₂} = (aᵢⱼ ∧ bᵢⱼ)",
      "If S ⊆ B × C has M_S = (sᵢⱼ), n × p, then M_{S∘R} = M_R ⊙ M_S = (cᵢⱼ), m × p, with cᵢⱼ = ⋁ₖ₌₁ⁿ (aᵢₖ ∧ sₖⱼ)."
    ]},
    "**Notation.** For R ⊆ A × A, write Rᵏ = R ∘ R ∘ … ∘ R (k times)."
  ]}],
  example:[{board:[
    "People {A, N, K}, fruits {M, B, A}, tastes {Sw, S}.",
    {table:{cls:"mat",head:["M_R","M","B","A"],rows:[["A","1","0","1"],["N","0","0","1"],["K","0","1","0"]]}},
    {table:{cls:"mat",head:["M_S","Sw","S"],rows:[["M","1","1"],["B","1","0"],["A","0","1"]]}},
    "One entry worked out: c_{A,Sw} = (a_{AM} ∧ b_{M,Sw}) ∨ (a_{AB} ∧ b_{B,Sw}) ∨ (a_{AA} ∧ b_{A,Sw}) = (1 ∧ 1) ∨ (0 ∧ 1) ∨ (1 ∧ 0) = 1.",
    {table:{cls:"mat",head:["M_{S∘R}","Sw","S"],rows:[["A","1","1"],["N","0","1"],["K","1","0"]]}},
    "So S ∘ R = {(A, Sw), (A, S), (N, S), (K, Sw)}."
  ]}],
  exercises:[
    {board:true,q:"A = {a, b, c}, B = {1, 2}, R = {(a, 1), (a, 2), (c, 1)}. Write M_R, then use J − M_R to get the matrix of R̄.",
     a:[{table:{cls:"mat",head:["M_R","1","2"],rows:[["a","1","1"],["b","0","0"],["c","1","0"]]}},{table:{cls:"mat",head:["M_{R̄}","1","2"],rows:[["a","0","0"],["b","1","1"],["c","0","1"]]}},"So R̄ = {(b, 1), (b, 2), (c, 2)}, as on the board."]},
    {board:true,q:"In the people–fruits–tastes example, compute c_{N,Sw} and c_{K,S} by the ⋁ formula.",
     a:["c_{N,Sw} = (0 ∧ 1) ∨ (0 ∧ 1) ∨ (1 ∧ 0) = 0.","c_{K,S} = (0 ∧ 1) ∨ (1 ∧ 0) ∨ (0 ∧ 1) = 0.","Both match the two circled 0s on the board."]}
  ]
},

R12:{
  example:[{board:[
    "The four relations classified in class:",
    {table:{head:["Relation","Refl.","Sym.","Antisym.","Trans.","So it is"],rows:[
      ["Same age (students)","yes","yes","no","yes","an equivalence relation"],
      ["x ≤ y on ℝ","yes","no","yes","yes","a partial order"],
      ["Congruence mod n","yes","yes","no","yes","an equivalence relation"],
      ["Influence (people)","—","no","no","no","neither"]
    ]}}
  ]}]
},

R13:{
  explain:[{board:[
    {h:"Euclid's division theorem (used to find the class)"},
    "For integers a and b > 0 there are unique k and r with **a = k · b + r** and **0 ≤ r < b**. The remainder r tells you the class mod b. For example −3 = (−1) · 5 + 2, so −3 ∈ [2]₅.",
    {h:"Proof of the class theorem (board version)"},
    "Recall [a] = {b ∈ A : a ∼ b}. We show (i) ⇒ (ii) ⇒ (iii) ⇒ (i).",
    {ul:[
      "**(i) ⇒ (ii).** Assume a ∼ b. Let c ∈ [a], so a ∼ c. By symmetry b ∼ a, and by transitivity b ∼ c, so c ∈ [b]. Hence [a] ⊆ [b]. The same argument gives [b] ⊆ [a], so [a] = [b].",
      "**(ii) ⇒ (iii).** By reflexivity a ∈ [a] = [b], so a ∈ [a] ∩ [b] and the intersection is not empty.",
      "**(iii) ⇒ (i).** Take c ∈ [a] ∩ [b]. Then a ∼ c and b ∼ c. Symmetry gives c ∼ b, and transitivity gives a ∼ b."
    ]}
  ]}],
  example:[{board:[
    "All five classes of congruence mod 5:",
    {table:{head:["Class","Elements"],rows:[
      ["[0]₅","{…, −10, −5, 0, 5, 10, …}"],
      ["[1]₅","{…, −9, −4, 1, 6, 11, …}"],
      ["[2]₅","{…, −8, −3, 2, 7, 12, 17, …}"],
      ["[3]₅","{…, −7, −2, 3, 8, 13, …}"],
      ["[4]₅","{…, −6, −1, 4, 9, 14, …}"]
    ]}},
    "7 ≁ −2 because 7 − (−2) = 9 is not divisible by 5.",
    "**Partition to relation.** {a, b, c, d, e} = {a, b} ∪ {c, d} ∪ {e}. Each block gives all its pairs: R = {(a,a), (a,b), (b,a), (b,b), (c,c), (c,d), (d,c), (d,d), (e,e)}, and [a] = [b], [c] = [d], [e] are the classes."
  ]}],
  exercises:[
    {board:true,q:"Use Euclid's theorem to find the class mod 5 of −13 and of 23.",
     a:["−13 = (−3) · 5 + 2, so −13 ∈ [2]₅.","23 = 4 · 5 + 3, so 23 ∈ [3]₅."]},
    {board:true,q:"Is 7 ∼ −2 for congruence mod 3?",
     a:["7 − (−2) = 9, which is divisible by 3. So yes, 7 ∼ −2 mod 3 (both are in [1]₃). The answer changes with n: mod 5 they are not related."]}
  ]
},

R14:{
  explain:[{board:[
    {h:"Connectivity relation (board definition)"},
    "For R ⊆ A × A, the connectivity relation is **R* = R ∪ R² ∪ R³ ∪ …**. A pair (a, b) is in Rᵏ when there is a path of exactly k steps from a to b.",
    "**Theorem.** R* is transitive, and it is the smallest transitive relation that contains R. That is why R* is also called the **transitive closure** of R.",
    {ul:[
      "**Transitive:** if a R* b and b R* c, there are m, n with a Rᵐ b and b Rⁿ c. Joining the paths gives a R^{m+n} c, so a R* c.",
      "**Smallest (homework):** let S be any transitive relation with S ⊇ R. Transitivity means S² ⊆ S, so by induction Rᵏ ⊆ Sᵏ ⊆ S for every k. Therefore R* ⊆ S."
    ]},
    "**Theorem.** If |A| = n then R* = R ∪ R² ∪ … ∪ Rⁿ (homework). Idea: a path longer than n steps visits some point twice, so you can cut out the loop and get a shorter path between the same two points.",
    "**Corollary.** M_{R*} = M_R ∨ M_R^{[2]} ∨ … ∨ M_R^{[n]}, where M_R^{[k]} is M_R ⊙ … ⊙ M_R (k times).",
    "**Remark.** Each Boolean product costs about n² · n steps and there are about n of them, so this costs O(n⁴). Warshall's algorithm (next topic) does better."
  ]}],
  example:[{board:[
    "**Direct-flight relation.** R = the blue connections (direct flights) and R* = blue plus red connections (every trip you can make with one or more flights).",
    "If the flights are two-way and the cities split into connected groups {a, b, c} and {d, e}, then [a] = {a, b, c} and [d] = [e] = {d, e}. The classes of R* are exactly the **connected components** of the graph: {a, b, c, d, e} = {a, b, c} ∪ {d, e}."
  ]}]
},

R16:{
  exercises:[
    {board:true,q:"Class exercise 3c: for the containment relation R on P({1, 2}), find R².",
     a:["R² ⊆ R because R is transitive (B ⊆ C ⊆ D gives B ⊆ D).","R ⊆ R² because R is reflexive: (B, C) = (B, B) ∘ (B, C).","So **R² = R**, and M_R ⊙ M_R = M_R."]}
  ]
}
};

window.TOPICS = window.TOPICS || [];
window.TOPICS.push({
  id:"R17", part:"Relations", title:"Class exercise sheet",
  nutshell:"The five exercises your lecturer wrote on the board, with full solutions. Try each one before you open the solution.",
  explain:[
    "To check a property, use the definition directly: one counterexample is enough to show it fails, and you must argue for every case to show it holds.",
    {ul:["Equivalence relation = reflexive + symmetric + transitive.","Partial order = reflexive + antisymmetric + transitive."]}
  ],
  example:[
    "The board's counterexample for transitivity: page a links to VGU and so does page b, so (a, b) ∈ R. Page b links to DAAD and so does page c, so (b, c) ∈ R. But a and c share no link, so (a, c) ∉ R."
  ],
  exercises:[
    {board:true,q:"1) A = set of webpages, R = {(a, b) ∈ A × A : a and b have at least one common link}. Check whether R is reflexive, symmetric, antisymmetric, transitive, an equivalence relation, a partial order.",
     a:[{table:{head:["Property","Answer","Reason"],rows:[
       ["Reflexive","yes","a page shares its links with itself (assuming every page has at least one link)"],
       ["Symmetric","yes","\"a and b share a link\" says the same as \"b and a share a link\""],
       ["Antisymmetric","no","two different pages can both link to VGU, so (a,b) and (b,a) are in R with a ≠ b"],
       ["Transitive","no","a, b share VGU; b, c share DAAD; a, c may share nothing"],
       ["Equivalence","no","not transitive"],
       ["Partial order","no","not antisymmetric"]
     ]}}]},
    {board:true,q:"2) A = set of cities, R = {(a, b) ∈ A × A : there is a direct flight between a and b}. Explain the meaning of R², R³ and Rⁿ.",
     a:["(a, b) ∈ R² when you can fly from a to b with **exactly 2 flights** (one stop in between).","(a, b) ∈ R³ when you can do it with exactly 3 flights (two stops).","(a, b) ∈ Rⁿ when you can do it with exactly n flights. Stops may repeat, for example a → c → a is a trip in R².","Then R* = R ∪ R² ∪ … is \"you can get from a to b by plane at all\"."]},
    {board:true,q:"3) A = {1, 2}, R = {(B, C) ∈ 2^A × 2^A : B ⊆ C} (containment relation). a) Find M_R. b) Investigate its properties. c) Find R².",
     a:[{table:{cls:"mat",head:["M_R","∅","{1}","{2}","{1,2}"],rows:[["∅","1","1","1","1"],["{1}","0","1","0","1"],["{2}","0","0","1","1"],["{1,2}","0","0","0","1"]]}},
        "b) Reflexive (diagonal all 1), **not** symmetric (M ≠ Mᵀ), antisymmetric, transitive. So R is a **partial order**, with this Hasse diagram:",
        {hasse:{nodes:{"∅":[1,0],"{1}":[0,1],"{2}":[2,1],"{1,2}":[1,2]},edges:[["∅","{1}"],["∅","{2}"],["{1}","{1,2}"],["{2}","{1,2}"]]}},
        "c) R² = R (reflexive gives R ⊆ R², transitive gives R² ⊆ R)."]},
    {board:true,q:"4) R = {(A, B) ∈ M₂ₓ₂ × M₂ₓ₂ : there is an invertible P with A = P⁻¹ B P}. Show that R is an equivalence relation.",
     a:["**Reflexive:** A = I⁻¹ A I with P = I.","**Symmetric:** if A = P⁻¹ B P then B = P A P⁻¹ = (P⁻¹)⁻¹ A (P⁻¹), so take the invertible matrix P⁻¹.","**Transitive:** if A = P⁻¹ B P and B = Q⁻¹ C Q then A = P⁻¹ Q⁻¹ C Q P = (QP)⁻¹ C (QP), and QP is invertible.","So R is an equivalence relation (\"A is similar to B\")."]},
    {board:true,q:"5) R is given by the matrix with rows (1, 1, 1), (0, 1, 0), (1, 0, 1) on {1, 2, 3}. Is R transitive?",
     pre:{table:{cls:"mat",head:["M_R","1","2","3"],rows:[["1","1","1","1"],["2","0","1","0"],["3","1","0","1"]]}},
     a:["Compute M_R ⊙ M_R:",{table:{cls:"mat",head:["M_R^{[2]}","1","2","3"],rows:[["1","1","1","1"],["2","0","1","0"],["3","1","1","1"]]}},"Entry (3, 2) is 1 in M_R^{[2]} but 0 in M_R, so R² ⊄ R and R is **not transitive**.","Concretely: (3, 1) ∈ R and (1, 2) ∈ R, but (3, 2) ∉ R.","(The matrix is read from a blurry photo. If your notes show a different matrix, paste it into the relation checker.)"]}
  ]
});
