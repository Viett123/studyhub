/* Board captures, Sep–Dec 2026 (second batch): linear algebra and number theory examples from class.
   Every answer recomputed with sympy. Merged into the existing topics by app.js through CLASS_ADD. */
(function(){
var add = {

S1:{
  example:[{board:[
    {h:"Class example: three machines (14 Sep)"},
    "A firm makes products A, B, C on machines M₁, M₂, M₃. Hours per unit: M₁: 3, 1, 2; M₂: 1, 2, 1; M₃: 2, 4, 1. M₁ is available 440 h, M₂ 310 h, M₃ 560 h. How many units of each product use all the hours?",
    "**Model:** x, y, z = units of A, B, C. 3x + y + 2z = 440, x + 2y + z = 310, 2x + 4y + z = 560.",
    "**Board steps:** R₁ ↔ R₂, then R₂ → R₂ − 3R₁, R₃ → R₃ − 2R₁, then R₂ → −R₂ and R₃ → −R₃ gives [1 2 1 | 310; 0 5 1 | 490; 0 0 1 | 60]. Back-substitution: **z = 60, y = 86, x = 78**."
  ]}],
  exercises:[
    {board:true,q:"Board problem ④: an investment company sells three funds. One unit of Standard holds 12 shares of stock A, 16 of B, 8 of C; Deluxe holds 20, 12, 28; Gold Star holds 32, 28, 36. An investor wants exactly 220 shares of A, 176 of B and 264 of C. Model and solve.",
     a:["s, d, g = units of Standard, Deluxe, Gold Star: 12s + 20d + 32g = 220, 16s + 12d + 28g = 176, 8s + 28d + 36g = 264.","Reduced form: [1 0 1 | 5; 0 1 1 | 8; 0 0 0 | 0]. So **g is free**: s = 5 − g, d = 8 − g.","Units must be whole and ≥ 0, so g ∈ {0, 1, 2, 3, 4, 5}: **6 possible portfolios**, e.g. (s, d, g) = (5, 8, 0) or (2, 5, 3). Always say why you restrict the free variable in a word problem."]}
  ]
},

S2:{
  explain:[{board:[
    {h:"Gaussian elimination, the board's recipe (21 Sep)"},
    {ol:["Start with the left-most non-zero column.","Move a row with a non-zero entry there to the top (this entry is the pivot).","Use that row to make every entry below the pivot 0.","Cover that row and repeat on the smaller matrix."]},
    "**Free variables** belong to columns without a pivot; **dependent variables** to pivot columns. Back-substitution solves the dependent ones in terms of the free ones, from the bottom row up.",
    "**Consistent** ⇔ rank(A) = rank(A | b)."
  ]}],
  example:[{board:[
    {h:"Board example: two free variables"},
    "[A | b] = [1 2 3 4 5 | 2; 0 1 0 1 1 | 1; 0 0 0 2 1 | 2; 0 0 0 0 0 | 0] in variables x, y, z, t, w. Pivots in columns x, y, t, so **z, w are free**.",
    "Row 3: 2t + w = 2 ⇒ t = (2 − w)/2. Row 2: y = 1 − t − w = −w/2. Row 1: x = 2 − 2y − 3z − 4t − 5w = −2 − 3z − 2w.",
    "**Column-vector form:** (x, y, z, t, w) = (−2, 0, 0, 1, 0) + z(−3, 0, 1, 0, 0) + w(−2, −½, 0, −½, 1)."
  ]}],
  exercises:[
    {board:true,q:"Class quiz (17 Sep): reduce M = [1 4 | 3; 2 9 | 5] to row-echelon form and solve.",a:["R₂ → R₂ − 2R₁: [1 4 | 3; 0 1 | −1]. y = −1, x = 3 − 4(−1) = **7**. So **x = 7, y = −1**."]},
    {board:true,q:"Class quiz: 2x + 7y = −5, 7x + 11y = −4. Use the standard method (make each pivot 1).",a:["R₁ → R₁/2: [1 7/2 | −5/2]. R₂ → R₂ − 7R₁: [0 −27/2 | 27/2], then R₂ → R₂·(−2/27): [0 1 | −1].","Echelon form [1 7/2 | −5/2; 0 1 | −1]: **y = −1, x = 1**."]},
    {board:true,q:"Class quiz: x − 3y = −8, 2x + 4y = 4.",a:["R₂ − 2R₁: 10y = 20 ⇒ [1 −3 | −8; 0 1 | 2]. **y = 2, x = −2**."]},
    {board:true,q:"Class quiz: M = [1 −3 | 1; 4 −12 | 4]. Give the general solution.",a:["R₂ − 4R₁ = [0 0 | 0]. One equation, y free: **(x, y) = (1 + 3y, y), y ∈ ℝ**.","Quiz trap: the options (1 − 3y, y) and (−1 + 3y, y) differ only by signs. Check by plugging y = 1: (4, 1) gives 4 − 3 = 1 ✓."]},
    {board:true,q:"Class quiz: M = [1 −1 | 3; −3 3 | −9]. General solution?",a:["R₂ + 3R₁ = 0. x − y = 3: **(x, y) = (3 + y, y), y ∈ ℝ**."]}
  ]
},

X1:{
  example:[{board:[
    {h:"AB ≠ BA (28 Sep)"},
    "A = [1 2; 3 4], B = [5 6; 7 8]: AB = [19 22; 43 50] but BA = [23 34; 31 46].",
    "If A is 2×3 and B is 3×4, AB exists (2×4) but **BA does not exist**.",
    {h:"Matrices for recurrences: Fibonacci"},
    "f₀ = f₁ = 1, fₙ = fₙ₋₁ + fₙ₋₂. With A = [1 1; 1 0]: (fₙ, fₙ₋₁) = A·(fₙ₋₁, fₙ₋₂) = … = **Aⁿ⁻¹·(f₁, f₀)**. Computing Aⁿ⁻¹ by repeated squaring gives fₙ fast (A³² = A¹⁶·A¹⁶ …)."
  ]}],
  exercises:[
    {board:true,q:"Show that AC = BC does not imply A = B (hint: AC = 0 with A, C ≠ 0).",a:["[1 1; 1 1]·[1 1; −1 −1] = [0 0; 0 0]. So A·C = 0·C with A ≠ 0: you **cannot cancel** a matrix unless it is invertible."]},
    {board:true,q:"Use A = [1 1; 1 0] to find f₁₀ (f₀ = f₁ = 1).",a:["A⁹ = [55 34; 34 21]. (f₁₀, f₉) = A⁹·(1, 1) = (89, 55): **f₁₀ = 89**."]}
  ]
},

X2:{
  explain:[{board:[
    {h:"Inverse rules from the board (28 Sep)"},
    {ul:["The inverse is **unique**: if AB₁ = I and B₂A = I then B₂ = B₂(AB₁) = (B₂A)B₁ = B₁.","(AB)⁻¹ = **B⁻¹A⁻¹** (order flips); (Aᵀ)⁻¹ = (A⁻¹)ᵀ; (A⁻¹)⁻¹ = A; (λA)⁻¹ = (1/λ)A⁻¹ for λ ≠ 0.","A is invertible ⇔ A row-reduces to I, and **(A | I) → (I | A⁻¹)**.","If Ax = b and A is invertible: x = A⁻¹b.","If A = PDP⁻¹ (D diagonal), then **Aᵏ = PDᵏP⁻¹**, and Dᵏ just raises each diagonal entry to k."]}
  ]}],
  example:[{board:[
    "**Board example:** A = [1 2; 4 5]. (A | I) = [1 2 | 1 0; 4 5 | 0 1]. R₂ − 4R₁: [0 −3 | −4 1]. R₂/(−3): [0 1 | 4/3 −1/3]. R₁ − 2R₂: [1 0 | −5/3 2/3].",
    "**A⁻¹ = [−5/3 2/3; 4/3 −1/3]**. Check: A·A⁻¹ = I."
  ]}]
},

D1:{
  example:[{board:[
    {h:"Determinant by row operations (12 Oct)"},
    "|2 −1 0 0; −1 2 −1 0; 0 −1 2 −1; −1 0 −1 2|. R₁ ↔ R₂ (sign changes): −|−1 2 −1 0; 2 −1 0 0; 0 −1 2 −1; −1 0 −1 2|.",
    "R₂ + 2R₁, R₄ − R₁, then expand down column 1 (entry −1): (−1)·(−1)·|3 −2 0; −1 2 −1; −2 0 2| = 1·(3·4 + 2·(−2 − 2)) … = **4**.",
    {note:"Rules used: swapping rows flips the sign; adding a multiple of a row changes nothing; scaling a row by k scales det by k; a zero row gives det 0; triangular/diagonal: det = product of the diagonal."}
  ]}],
  exercises:[
    {board:true,q:"Compute det of [2 −1 0 0; −1 2 −1 0; 0 −1 2 −1; −1 0 −1 2] yourself with row operations.",a:["**4** (any correct route; check by cofactor expansion along row 1)."]}
  ]
},

D2:{
  example:[{board:[
    {h:"Cramer's rule, board example (12 Oct)"},
    "2x + 5y = 1, 3x + 8y = 7. det A = |2 5; 3 8| = 1 ≠ 0.",
    "x = |1 5; 7 8| / 1 = 8 − 35 = **−27**, y = |2 1; 3 7| / 1 = 14 − 3 = **11**.",
    {h:"Area and volume"},
    "Area of the parallelogram spanned by v₁ = (1, 2), v₂ = (3, 4): |det[1 2; 3 4]| = |−2| = **2**. In 3D: volume of the parallelepiped = |det of the three vectors|.",
    "Also from the board: **A⁻¹ = (1/det A)·(Cᵢⱼ)ᵀ**, where Cᵢⱼ are the cofactors."
  ]}],
  exercises:[
    {board:true,q:"Find the volume of the parallelepiped spanned by (1, 1, 0), (2, −1, −1), (4, 1, 0).",a:["det = 1·(0 + 1) − 1·(0 + 4) + 0 = −3. **Volume = 3**."]}
  ]
},

W1:{
  example:[{board:[
    {h:"Subspace or not? (19 Oct)"},
    "L = {(x, y) : 2x + y = 1} is **not** a vector space: (0, 0) ∉ L.",
    "N = {(x, y, z) : x + y + z = 0, 2x + y + 3z = 0} **is** a subspace (solutions of a homogeneous system). [1 1 1 | 0; 2 1 3 | 0] → [1 0 2 | 0; 0 1 −1 | 0], so x = −2z, y = z: **N = Span{(−2, 1, 1)}**.",
    "Other spaces from the board: ℓ^∞ (infinite sequences), Pₙ(x) (polynomials of degree ≤ n), Mₘₓₙ. The intersection of two subspaces is a subspace."
  ]}],
  exercises:[
    {board:true,q:"Find a spanning set for L = {(x, y) : 2x + y = 0}.",a:["y = −2x: (x, y) = x(1, −2). **L = Span{(1, −2)}**."]}
  ]
},

W2:{
  example:[{board:[
    {h:"Membership and independence (19 Oct)"},
    "Is (5, 6) ∈ Span{(1, 2), (3, 4)}? Solve α + 3β = 5, 2α + 4β = 6: **α = −1, β = 2**, so yes.",
    "{(1, 2), (5, 10)} is **dependent**: −5(1, 2) + 1(5, 10) = (0, 0). {(1, 2), (3, 4)} is independent: α(1, 2) + β(3, 4) = 0 forces α = β = 0.",
    {h:"A different basis of Pₙ (26 Oct)"},
    "S′ = {1, 1 + x, (1 + x)², …, (1 + x)ⁿ} spans Pₙ: x = −1·1 + 1·(1 + x), x² = 1 − 2(1 + x) + (1 + x)². Independence: set x = −1 to get α₀ = 0, then differentiate and repeat."
  ]}],
  exercises:[
    {board:true,q:"Write x² + 3x in the basis {1, 1 + x, (1 + x)²}.",a:["x² = 1 − 2(1 + x) + (1 + x)² and x = −1 + (1 + x). Sum: x² + 3x = (1 − 3) + (−2 + 3)(1 + x) + (1 + x)² = **−2 + (1 + x) + (1 + x)²**."]}
  ]
},

W3:{
  explain:[{board:[
    {h:"Null space and column space (26 Oct)"},
    "N(A) = {x : Ax = 0}, C(A) = Span of the columns. **dim N(A) = number of free variables = n − #pivots**; **dim C(A) = #pivots**, and a basis is the pivot columns of the original A.",
    "**Ax = b is consistent ⇔ b ∈ C(A)**, and then every solution is **x = x_p + N(A)** (one particular solution plus the null space). Picture: x − 2y = 1 is the line x − 2y = 0 shifted by x_p = (1, 0).",
    "dim ℝⁿ = n, dim Mₘₓₙ = mn, dim Pₙ = n + 1, dim ℓ^∞ = ∞."
  ]}],
  exercises:[
    {board:true,q:"A = [1 4 7 10; 2 5 8 11; 3 6 9 12]. Find bases and dimensions of N(A) and C(A).",a:["RREF: [1 0 −1 −2; 0 1 2 3; 0 0 0 0]. Pivots in columns 1, 2; z, t free.","**N(A) = Span{(1, −2, 1, 0), (2, −3, 0, 1)}**, dim 2.","**C(A) = Span{(1, 2, 3), (4, 5, 6)}**, dim 2. Check: 2 + 2 = 4 columns."]},
    {board:true,q:"Solve x − 2y = 1 in the form x_p + N(A).",a:["N(A): x = 2y, Span{(2, 1)}. Particular: (1, 0). **{(1, 0) + y(2, 1) : y ∈ ℝ}**."]}
  ]
},

F1:{
  example:[{board:[
    {h:"Board examples of linear maps (2 Nov)"},
    {ul:["Centre symmetry C(x, y) = (−x, −y): C(e₁) = (−1, 0), C(e₂) = (0, −1), matrix [−1 0; 0 −1].","Derivative D: Pₙ → Pₙ₋₁, e.g. x³ + 2x ↦ 3x² + 2, is linear.","Projection P(x₁, …, xₙ) = (x₁, …, xₙ₋₁) and the inner product with a fixed u, Lᵤ(v) = u·v, are linear.","T: Mₙₓₙ → Mₙₓₙ, A ↦ (A − Aᵀ)/2: **Ker T = symmetric matrices** (dim n(n + 1)/2), **Im T = skew-symmetric** (aᵢᵢ = 0, aᵢⱼ = −aⱼᵢ, dim n(n − 1)/2)."]},
    "**Any linear map is fixed by the images of a basis:** T(α₁v₁ + … + αₙvₙ) = α₁T(v₁) + … + αₙT(vₙ). Also T(0) = 0 and T(−v) = −T(v).",
    "**Coordinates:** (1, 2) in the basis {(1, 0), (1, 1)}: α(1, 0) + β(1, 1) = (1, 2) ⇒ β = 2, α = −1, coordinates **(−1, 2)**."
  ]}],
  exercises:[
    {board:true,q:"Exercise sheet style: which are linear? (a) L(x, y, z) = (2x − y + z, x − 3y); (b) L(x, y, z) = (x, y + 2, z); (c) L(x, y) = xy; (d) L(x, y) = (y, x); (e) L(x, y) = min{x, y}; (f) L(x, y) = (1, 0); (g) L(A) = Aᵀ.",a:["Linear: **(a), (d), (g)**.","Not linear: (b) L(0) ≠ 0; (c) L(2(1, 1)) = 4 ≠ 2L(1, 1); (e) min(1, 0) + min(0, 1) = 0 but min(1, 1) = 1; (f) L(0) ≠ 0.","Fast test first: does L(0) = 0? If not, stop: not linear."]},
    {board:true,q:"Sheet Q2: T is linear with T(1, 1) = (2, 2) and T(2, 0) = (0, 0). Find T(2, 2), T(3, 1), the matrix of T, T(a, b), T²(2, 2), Ker T and Im T.",a:["T(2, 2) = 2T(1, 1) = **(4, 4)**. (3, 1) = (1, 1) + (2, 0) ⇒ T(3, 1) = **(2, 2)**.","T(e₁) = ½T(2, 0) = (0, 0); T(e₂) = T(1, 1) − T(e₁) = (2, 2). **A = [0 2; 0 2]**, T(a, b) = (2b, 2b).","A² = [0 4; 0 4] ⇒ T²(2, 2) = **(8, 8)**.","**Ker T = Span{(1, 0)}**, **Im T = Span{(1, 1)}** (1 + 1 = 2 = dim ℝ²)."]}
  ]
},

T1:{
  example:[{board:[
    {h:"Division with negatives and big powers (7 Dec)"},
    "b = aq + r with **0 ≤ r < |a|**: 100 = 3·33 + 1; −100 = 3·(−34) + **2** (not −1!); 100 = (−3)·(−33) + 1.",
    "Rules: (a + b) mod n = ((a mod n) + (b mod n)) mod n; same for ·; aᵏ mod n = (a mod n)ᵏ mod n.",
    "**2²⁰²⁶ mod 5:** 2⁴ = 16 ≡ 1, 2026 = 4·506 + 2, so 2²⁰²⁶ ≡ 1⁵⁰⁶·2² = **4**. **2²⁰²⁶ mod 3:** 2 ≡ −1, so (−1)²⁰²⁶ = **1**.",
    "10³ mod 7 = 6, 10⁴ mod 7 = 4, 10⁷ = 10³·10⁴ ⇒ 6·4 = 24 ≡ **3** (mod 7)."
  ]}],
  exercises:[
    {board:true,q:"Compute 3²⁰²⁷ mod 4 and 7¹⁰⁰ mod 5.",a:["3 ≡ −1 (mod 4), 2027 odd: **3**.","7 ≡ 2, 2⁴ ≡ 1 (mod 5), 100 = 4·25: **1**."]}
  ]
},

T2:{
  example:[{board:[
    {h:"Euclid and Bézout, board layout (7 Dec)"},
    "gcd(250, 106): 250 = 2·106 + 38, 106 = 2·38 + 30, 38 = 1·30 + 8, 30 = 3·8 + 6, 8 = 1·6 + 2, 6 = 3·2 + **0** → gcd = **2**.",
    "Bézout table: start (s₀, t₀) = (1, 0), (s₁, t₁) = (0, 1); each step **sᵢ = sᵢ₋₂ − qᵢ₋₁sᵢ₋₁**, same for t. Result: **2 = 14·250 − 33·106**.",
    "Factor method: 106 = 2·53, 250 = 2·5³. gcd = 2 (min powers), **lcm = 2·5³·53 = 13 250** (max powers). Check: gcd·lcm = 26 500 = 250·106.",
    {note:"Factoring big numbers is hard (that is why RSA is safe); Euclid's algorithm is fast, about log(a) steps."}
  ]}],
  exercises:[
    {board:true,q:"Board: gcd(54321, 12345) with Euclid, then write it as s·54321 + t·12345.",a:["54321 = 4·12345 + 4941; 12345 = 2·4941 + 2463; 4941 = 2·2463 + 15; 2463 = 164·15 + 3; 15 = 5·3 + 0. **gcd = 3**.","Back-substitute (or use the s, t table): **3 = −822·54321 + 3617·12345**."]}
  ]
},

T3:{
  example:[{board:[
    {h:"Inverses in Zₙ and a multiplication cipher (14 Dec)"},
    "a has an inverse in Zₙ ⇔ **gcd(a, n) = 1** (Bézout: 1 = sn + ta ⇒ a⁻¹ = t mod n). In Z₉: 4·7 = 28 ≡ 1, so 4⁻¹ = 7. 3 has no inverse in Z₉ or Z₁₂ (3x − 1 would be divisible by 3).",
    "In Z₁₂: 6·9 = 54 ≡ 6 and 7·5 = 35 ≡ 11.",
    "**Cipher E: Z₆₃ → Z₆₃, m ↦ 11m mod 63.** Key 11 is valid because gcd(63, 11) = 1. Decrypt with 11⁻¹ = **23** (11·23 = 253 = 4·63 + 1). For m′ = 8: m = 8·23 mod 63 = **58** (check: 11·58 = 638 ≡ 8).",
    "φ(p) = p − 1, φ(pᵏ) = pᵏ − pᵏ⁻¹, φ(pq) = (p − 1)(q − 1), φ(n) = n·∏(1 − 1/p)."
  ]}],
  exercises:[
    {board:true,q:"Encryption m ↦ 5m mod 26. Is 5 a valid key? Decrypt m′ = 17.",a:["gcd(26, 5) = 1: valid. 5⁻¹ = 21 (5·21 = 105 = 4·26 + 1).","m = 17·21 mod 26 = 357 mod 26 = **19** (check 5·19 = 95 ≡ 17)."]},
    {board:true,q:"Compute φ(63) and φ(100).",a:["63 = 3²·7: 63·(2/3)·(6/7) = **36**.","100 = 2²·5²: 100·(1/2)·(4/5) = **40**."]}
  ]
},

T4:{
  example:[{board:[
    "**Caesar cipher (14 Dec):** shift right by the key k = 3: HELLO → **KHOOR**. Decryption shifts left by 3 (adds n − k mod 26). An attacker without the key can try all 25 shifts (brute force) or count letter frequencies."
  ]}],
  exercises:[
    {board:true,q:"Encrypt VGU with k = 3, and decrypt WKHRUB with k = 3.",a:["V→Y, G→J, U→X: **YJX**.","Shift left 3: **THEORY**."]}
  ]
},

T6:{
  example:[{board:[
    {h:"Which are groups? (14 Dec)"},
    {table:{head:["Set, operation","Group?","Why"],rows:[["(Zₙ, +ₙ)","yes","0 is neutral, the opposite of a is n − a"],["(Zₙ, ·ₙ)","no","0 has no inverse"],["(Mₘₓₙ, +), (ℝ, +), (ℤ, +)","yes","additive inverses exist"],["(ℚ*, ·)","yes","p/q has inverse q/p"],["(ℤ*, ·)","no","2·x = 1 has no integer solution"],["(Mₙₓₙ, ·)","no","singular matrices have no inverse"],["(GLₙ, ·) invertible matrices","yes","(AB)⁻¹ = B⁻¹A⁻¹ keeps you inside"]]}}
  ]}]
}

};
var C = window.CLASS_ADD = window.CLASS_ADD || {};
Object.keys(add).forEach(function(k){
  var x = C[k] = C[k] || {};
  ["explain","example","exercises"].forEach(function(f){ if(add[k][f]) x[f] = (x[f] || []).concat(add[k][f]); });
});
})();
