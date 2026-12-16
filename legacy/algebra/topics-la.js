/* Algebra: linear algebra (typed slides "Algebra", lecture notes Linear Systems, Matrices, Vector Spaces; exercise sheets) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"V1", part:"Linear algebra", title:"Vectors in R² and R³: dot product, length, angle, area",
  nutshell:"A vector has a size and a direction. **u·v = u₁v₁ + u₂v₂ (+ u₃v₃)**; **|u| = √(u·u)**; **cos θ = u·v / (|u||v|)**; u ⊥ v exactly when **u·v = 0**. The parallelogram spanned by u, v in R² has **area |det[u v]|**, and in R³ area |u × v|.",
  explain:[
    "The vector from A to B is B − A. Add vectors and multiply by scalars component by component.",
    "**Unit vector:** length 1. Normalise u by u / |u|. **Distance** between points A and B is |B − A|.",
    "Dot-product rules: u·v = v·u, u·(v + w) = u·v + u·w, (cu)·v = c(u·v), and u·u = |u|² ≥ 0.",
    "**Cross product** (R³ only): u × v = (u₂v₃ − u₃v₂, u₃v₁ − u₁v₃, u₁v₂ − u₂v₁). It is perpendicular to both, and its length is the parallelogram's area. A triangle has half that area."
  ],
  example:[
    "**Practice test Q1(a):** (1, −3, 2, 9)·(2, −2, 1, 0) = 2 + 6 + 2 + 0 = **10**.",
    "**2020 exam Q2(b):** u = (2, 3), v = (4, 1): area = |det[[2, 4],[3, 1]]| = |2 − 12| = **10**."
  ],
  exercises:[
    {q:"Vectors sheet Q9: which of a = (−1, 1, 1), b = (2, 1, 3), c = (−1, −1, 1) are orthogonal?",a:["a·b = −2 + 1 + 3 = 2, a·c = 1 − 1 + 1 = 1, b·c = −2 − 1 + 3 = **0**. Only **b ⊥ c**."]},
    {q:"Vectors sheet Q15: the angle ∠ABC and the area of triangle A = (1,1,1), B = (2,2,1), C = (2,1,2).",a:["BA = (−1, −1, 0), BC = (0, −1, 1). BA·BC = 1, |BA| = |BC| = √2, so cos θ = 1/2 and **θ = 60°**.","BA × BC = (−1, 1, 1) with length √3, so the area is **√3 / 2**."]},
    {q:"Vectors sheet Q4: the distance between A = (0, 0, 1) and B = (1, 1, 2).",a:["B − A = (1, 1, 1), distance **√3**."]}
  ],
  real:"Game engines use the dot product to decide whether an enemy is in front of you (positive) or behind you (negative), and recommendation systems use it to measure how similar two users are.",
  visual:[{plane:{range:5,vectors:[{x:2,y:3,label:"u"},{x:4,y:1,label:"v",dy:14}],polys:[{pts:[[0,0],[2,3],[6,4],[4,1]]}],cap:"The parallelogram spanned by u = (2, 3) and v = (4, 1) has area |2·1 − 3·4| = 10."}}]
},

{ id:"S1", part:"Linear algebra", title:"Linear systems, augmented matrices and solution existence",
  nutshell:"A **linear system** has equations of the form a₁x₁ + … + aₙxₙ = b. Write it as **Ax = b** with the **augmented matrix [A | b]**. Every system has **no solution, exactly one, or infinitely many**. A **homogeneous** system Ax = 0 is **always consistent** (x = 0 works).",
  explain:[
    "Linear means no products, powers or roots of variables: √2·x₁ is fine, but √x₁ or x₁x₂ is not.",
    "**Consistent** = at least one solution. In echelon form, the system is **inconsistent** exactly when a row reads [0 … 0 | c] with c ≠ 0.",
    "If consistent: **pivot (dependent) variables** are solved in terms of the **free variables**. No free variables → unique solution; at least one → infinitely many.",
    "For square A: **det A ≠ 0 ⇔ unique solution for every b** (see topic D2)."
  ],
  example:[
    "**2022 exam (t/f):** 2x − y = 0, 10x − 5y = 0 is inconsistent? It is homogeneous, so x = y = 0 solves it. **False** (in fact it has infinitely many solutions: the second equation is 5 times the first).",
    "**2020 exam (t/f):** det A = 0 ⇒ Ax = 0 is inconsistent? **False**: a homogeneous system is never inconsistent; det A = 0 means it has infinitely many solutions."
  ],
  exercises:[
    {q:"Linear Systems sheet Q1: is x₁ + 5x₂ − x₃ = 1 with an extra term √x₂ linear? Is πx₁ − √2·x₂ + x₃/3 = 7^(1/3) linear?",a:["Any equation with √x₂ (a root of a variable) is **not** linear.","πx₁ − √2·x₂ + x₃/3 = 7^(1/3) **is** linear: the coefficients may be any real numbers."]},
    {q:"Practice test Q2(a): write the coefficient and augmented matrices of x₁ + 2x₂ + λx₃ = −3, −2x₁ + x₂ − 2λx₃ = 6, 2x₁ + 5x₂ − x₃ = 3.",a:["A = [[1, 2, λ], [−2, 1, −2λ], [2, 5, −1]], and [A | b] adds the column (−3, 6, 3)."]},
    {q:"Practice test (t/f): \"It is false that the solution set of an inhomogeneous linear system always has at least one element.\"",a:["An inhomogeneous system can be inconsistent (for example x = 1 and x = 2), so \"always has a solution\" is false, and the statement is **true**."]}
  ],
  real:"Balancing chemical equations, mixing ingredients to hit a nutrition target, and computing currents in a circuit (Kirchhoff's laws) are all linear systems.",
  visual:[{plane:{range:4,lines:[{p:[-2,4],q:[4,-2],label:"x + y = 2",at:[4,-2.8]},{p:[-4,-4],q:[4,4],label:"x − y = 0",at:[3.0,3.7]},{p:[-4,1],q:[1,-4],alt:1,label:"x + y = −3",at:[-3.9,1.5],anchor:"start"}],points:[[1,1,"(1, 1)"]],cap:"x + y = 2 and x − y = 0 meet once: a unique solution. x + y = 2 and x + y = −3 are parallel: no solution. A line paired with itself: infinitely many."}},{table:{head:["Echelon form shows","Solutions"],rows:[["a row [0 … 0 | c], c ≠ 0","none"],["pivot in every variable column","exactly one"],["at least one free variable","infinitely many"]]}}]
},

{ id:"S2", part:"Linear algebra", title:"Gaussian and Gauss–Jordan elimination",
  nutshell:"Use **elementary row operations** (swap two rows, multiply a row by c ≠ 0, add a multiple of one row to another) to reach **row-echelon form** (staircase of pivots, zeros below), then solve by **back-substitution**. Gauss–Jordan goes on to **reduced** echelon form (pivots 1, zeros above and below).",
  explain:[
    "Row operations do not change the solution set, so you can always work on [A | b].",
    "**Echelon form:** every non-zero row starts with a pivot further right than the row above; zero rows are at the bottom. **Reduced:** each pivot is 1 and is the only non-zero entry in its column.",
    "Write down every operation (R₂ ← R₂ − 2R₁, …): the exam gives marks for the steps.",
    "**Parameters:** for a system with a parameter (like a or λ), eliminate as usual, then look at the last row: it decides between none, one or infinitely many solutions."
  ],
  example:[
    "**Linear Systems sheet Q6:** x + 2y − 3z = 4, 3x − y + 5z = 2, 4x + y + (a² − 14)z = a + 2.",
    "R₂ − 3R₁ and R₃ − 4R₁, then R₃ − R₂ give a last row [0 0 (a² − 16) | a − 4].",
    {ul:["a² − 16 ≠ 0, i.e. **a ≠ ±4**: exactly one solution.","**a = −4**: the row is [0 0 0 | −8], no solution.","**a = 4**: the row is all zeros, infinitely many solutions."]}
  ],
  exercises:[
    {q:"Linear Systems sheet Q5(a): solve x + y + 2z = 0, 2x + 4y − 3z = 1, 3x + 6y − 5z = 0.",a:["R₂ − 2R₁: 2y − 7z = 1. R₃ − 3R₁: 3y − 11z = 0. Then 2·R₃ − 3·R₂: −22z + 21z = −3, so **z = 3**.","2y = 1 + 21 = 22 → **y = 11**. x = −y − 2z = **−17**."]},
    {q:"Linear Systems sheet Q2(b): solve x₁ − 2x₂ − x₃ + 3x₄ = 0, x₃ + x₄ = 3, x₄ = 5 by back-substitution.",a:["x₄ = 5, x₃ = 3 − 5 = −2, and x₂ is free.","x₁ = 2x₂ + x₃ − 3x₄ = 2x₂ − 2 − 15 = 2x₂ − 17.","**(x₁, x₂, x₃, x₄) = (−17, 0, −2, 5) + x₂·(2, 1, 0, 0)**, x₂ ∈ ℝ."]},
    {q:"Practice test Q2(b): for which λ does the system in S1 have a unique solution?",a:["Expanding along the first row: det A = −10λ − 5.","Unique solution ⇔ det A ≠ 0 ⇔ **λ ≠ −1/2**."]}
  ],
  real:"Gaussian elimination (in an optimised form called LU decomposition) is what Python's numpy.linalg.solve and MATLAB's backslash do under the hood.",
  visual:[{code:{text:"[ 1  2 -3 |  4 ]\n[ 3 -1  5 |  2 ]   R2 ← R2 − 3R1\n[ 4  1  a²−14 | a+2 ]   R3 ← R3 − 4R1, then R3 ← R3 − R2\n\n[ 1  2  -3     |  4   ]\n[ 0 -7  14     | -10  ]\n[ 0  0  a²−16  |  a−4 ]",cap:"The last row decides how many solutions there are."}}]
},

{ id:"S3", part:"Linear algebra", title:"Homogeneous systems and the null space",
  nutshell:"The solutions of **Ax = 0** form the **null space Nul(A)**, a subspace. Reduce A to echelon form: **dim Nul(A) = number of free variables = n − (number of pivots)**. A basis has **one vector per free variable**: set that free variable to 1 and the others to 0.",
  explain:[
    "Why it is a subspace: 0 is a solution; if Ax = 0 and Ay = 0 then A(x + y) = 0 and A(cx) = 0. That is exactly the proof asked in the 2020 exam Q3(b).",
    {h:"Recipe for a basis of Nul(A)"},
    {ol:["Row-reduce A (you do not need the zero column of b).","Mark pivot columns; the other variables are free.","Solve the pivot variables in terms of the free ones.","Write x = (free var₁)·v₁ + (free var₂)·v₂ + …; the vectors vᵢ are the basis."]},
    "**Rank–nullity:** rank A + dim Nul(A) = n (the number of columns)."
  ],
  example:[
    "**2022 exam Q3:** A has rows (1, 0, 2, 0, −1), (0, 1, 3, 0, 2), (0, 0, 0, 3, 9), (1, 0, 2, 0, −1).",
    "R₄ − R₁ = 0 and R₃ / 3 give pivots in columns 1, 2, 4; x₃ and x₅ are free.",
    "x₁ = −2x₃ + x₅, x₂ = −3x₃ − 2x₅, x₄ = −3x₅.",
    "**x = x₃·(−2, −3, 1, 0, 0) + x₅·(1, −2, 0, −3, 1)**: those two vectors are a basis and **dim Nul(A) = 2**."
  ],
  exercises:[
    {q:"2020 exam Q3: x + 2y − z + 2t = 0, 2x + 4y + z − 2t = 0, 3x + 6y + 2z − 6t = 0. (a) Coefficient matrix, (b) prove W = solution set is a subspace of R⁴, (c) basis and dimension.",a:["(a) A = [[1, 2, −1, 2], [2, 4, 1, −2], [3, 6, 2, −6]].","(b) 0 ∈ W; if u, v ∈ W then A(u + v) = Au + Av = 0 and A(cu) = c·Au = 0, so W is closed under addition and scalar multiplication.","(c) The reduced form has rows (1, 2, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1): z = t = 0 and x = −2y with y free.","**Basis {(−2, 1, 0, 0)}, dim W = 1.**"]},
    {q:"Practice test Q3: A has rows (0, 0, 0, 3, 1), (2, 1, −2, 0, 0), (−4, −2, 4, 0, 0), (0, 0, 2, −3, 0). Find dim Nul(A) and a basis.",a:["Row 3 = −2·Row 2, so there are 3 pivots (columns 1, 3, 4) and 2 free variables (x₂, x₅): **dim Nul(A) = 2**.","Solving: x₄ = −x₅/3, x₃ = 3x₄/2 = −x₅/2, x₁ = (−x₂ + 2x₃)/2 = −x₂/2 − x₅/2.","Basis (scaled to integers): **(−1, 2, 0, 0, 0) and (−3, 0, −3, −2, 6)**."]},
    {q:"Vector Spaces sheet Q11: a basis and the dimension of the solution space of Ax = 0 for A = [[3, 1, 0], [1, −3, 2], [4, −2, 2]].",a:["Row 3 = Row 1 + Row 2, so rank 2 and one free variable.","Basis **{(−1/5, 3/5, 1)}** (or (−1, 3, 5)), dimension **1**."]}
  ],
  real:"Null spaces show up in Google's PageRank (the ranking vector satisfies (A − I)x = 0) and in balancing chemical reactions, whose coefficients form a null-space vector.",
  visual:[{blocks:{w:320,h:150,nodes:[{id:"a",label:"A (4 × 5)",x:10,y:50,w:80,h:40},{id:"r",label:"echelon form\n3 pivots",x:120,y:44,w:96,h:52,hi:1},{id:"n",label:"5 − 3 = 2\nfree variables",x:236,y:44,w:78,h:52}],wires:[["a","r","row ops"],["r","n"]],cap:"Rank–nullity: dim Nul(A) = columns − pivots."}}]
},

{ id:"X1", part:"Linear algebra", title:"Matrix operations: sum, product, transpose",
  nutshell:"Add matrices of the **same size** entrywise. The product **AB** is defined when **A is m × n and B is n × p**; entry (i, j) is **row i of A · column j of B**, and the result is m × p. In general **AB ≠ BA**. The transpose swaps rows and columns, and **(AB)ᵀ = BᵀAᵀ**.",
  explain:[
    "Scalar multiple cA multiplies every entry. The identity I has 1s on the diagonal and AI = IA = A.",
    "Product rules: (AB)C = A(BC), A(B + C) = AB + AC, but **AB ≠ BA** in general, and AB = 0 does not force A = 0 or B = 0.",
    "Expanding: (A + B)² = A² + AB + BA + B², **not** A² + 2AB + B² (that needs AB = BA).",
    "**Symmetric:** Aᵀ = A."
  ],
  example:[
    "**2020 exam Q2(a):** B = [[1, 3], [2, −4], [3, 5]], C = [[−1, 2, −4], [5, 3, −1]].",
    "Cᵀ = [[−1, 5], [2, 3], [−4, −1]], so **2B − Cᵀ = [[3, 1], [2, −11], [10, 11]]**."
  ],
  exercises:[
    {q:"2022 exam Q2(a): P = [[−1, 2, −3], [4, −5, 6]], Q = [[6, −5], [4, −3], [2, −1]]. Find PQ.",a:["Row 1: (−6 + 8 − 6, 5 − 6 + 3) = (−4, 2). Row 2: (24 − 20 + 12, −20 + 15 − 6) = (16, −11).","**PQ = [[−4, 2], [16, −11]]**."]},
    {q:"Practice test Q1(b): A = [[1, 2, −1], [2, 3, 0], [−1, 3, 2]], B = [[1, 0], [1, −1], [2, 1]], C = [[−1, 2, 0], [1, 0, −3]]. Find AB + 2Cᵀ.",a:["AB = [[1, −3], [5, −3], [6, −1]] and 2Cᵀ = [[−2, 2], [4, 0], [0, −6]].","**AB + 2Cᵀ = [[−1, −1], [9, −3], [6, −7]]**."]},
    {q:"Matrices sheet Q8(a): expand (A + B)² for square matrices.",a:["(A + B)(A + B) = **A² + AB + BA + B²**. It equals A² + 2AB + B² only if AB = BA."]}
  ],
  real:"Every photo filter, 3D game frame and neural network layer is a pile of matrix products; GPUs exist mostly to do them fast.",
  visual:[{code:{text:"(2×3)·(3×2) = (2×2)\n\nrow 1 of P · col 1 of Q\n= (−1)(6) + (2)(4) + (−3)(2) = −4",cap:"The inner sizes must match; the outer sizes give the result."}}]
},

{ id:"X2", part:"Linear algebra", title:"The inverse of a matrix",
  nutshell:"A square A is **invertible** if some A⁻¹ has **AA⁻¹ = A⁻¹A = I**, which holds **⇔ det A ≠ 0**. Find A⁻¹ by row-reducing **[A | I] → [I | A⁻¹]**. For 2 × 2: **[[a, b], [c, d]]⁻¹ = 1/(ad − bc)·[[d, −b], [−c, a]]**. Then Ax = b has the unique solution **x = A⁻¹b**.",
  explain:[
    "Rules: (A⁻¹)⁻¹ = A, **(AB)⁻¹ = B⁻¹A⁻¹** (order reverses), **(Aᵀ)⁻¹ = (A⁻¹)ᵀ**, det(A⁻¹) = 1/det A.",
    "So the transpose of an invertible matrix is invertible (2020 exam t/f: **true**).",
    "A matrix with a zero row (or two equal rows) has det 0 and is **not** invertible."
  ],
  example:[
    "**2020 exam Q4:** A = [[2, 1, 2], [0, 3, −1], [4, 1, 1]].",
    "(a) det A = 2(3 + 1) − 1(0 + 4) + 2(0 − 12) = 8 − 4 − 24 = **−20 ≠ 0**, so A is invertible.",
    "(b) Gauss–Jordan on [A | I] gives **A⁻¹ = (1/20)·[[−4, −1, 7], [4, 6, −2], [12, −2, −6]]**.",
    "(c) x = A⁻¹(1, 2, 1) = (1/20)(1, 14, 2) = **(1/20, 7/10, 1/10)**."
  ],
  exercises:[
    {q:"2022 exam (t/f): is [[−2, 8], [1, 2]] invertible?",a:["det = (−2)(2) − (8)(1) = −12 ≠ 0: **true**."]},
    {q:"Find the inverse of [[3, 1], [5, 2]].",a:["det = 6 − 5 = 1, so A⁻¹ = [[2, −1], [−5, 3]]."]},
    {q:"Matrices sheet Q15: true or false, with a reason: (a) a 4 × 4 matrix with a row of zeros is invertible; (b) if A is invertible then A⁻¹ is invertible; (c) if Aᵀ is invertible then A is invertible.",a:["(a) **False**: det = 0.","(b) **True**: its inverse is A.","(c) **True**: det A = det Aᵀ ≠ 0."]}
  ],
  real:"Undoing a transformation, for example removing a known blur from a photo or recovering a signal, means applying an inverse matrix.",
  visual:[{code:{text:"[ A | I ]  --row ops-->  [ I | A⁻¹ ]\n\n2 × 2 shortcut:\n[a b]⁻¹ =   1    [ d −b]\n[c d]    ad − bc [−c  a]",cap:"Two ways to find an inverse."}}]
},

{ id:"D1", part:"Linear algebra", title:"Determinants: cofactor expansion and properties",
  nutshell:"**det** of a square matrix is one number. 2 × 2: **ad − bc**. Larger: **expand along any row or column**, det A = Σ aᵢⱼ·(−1)ⁱ⁺ʲ·det(Mᵢⱼ). Key properties: **det(AB) = det A·det B**, **det Aᵀ = det A**, **det(cA) = cⁿ det A** for n × n A, and a triangular matrix's det is the product of its diagonal.",
  explain:[
    "Effect of row operations: **swapping** two rows flips the sign; **multiplying** a row by c multiplies det by c; **adding** a multiple of one row to another leaves det unchanged. So reduce to triangular form and multiply the diagonal, tracking swaps.",
    "Two equal rows, a zero row, or one row a combination of others → det = 0.",
    "Expand along the row or column with the most zeros to save work. No calculator is allowed in the exam, so this matters."
  ],
  example:[
    "**Practice test Q1(d):** M is 5 × 5 with det M = 2. Then det Mᵀ = **2** and det(−2M²) = (−2)⁵·(det M)² = −32·4 = **−128**.",
    "**Matrices sheet Q16:** det A = 7 for 3 × 3 A. det(3A) = 27·7 = **189**, det(2A⁻¹) = 8/7, det((2A)⁻¹) = 1/56, det Aᵀ = 7, det A² = 49."
  ],
  exercises:[
    {q:"2022 exam Q4: det of the 4 × 4 tridiagonal matrix with 2 on the diagonal and −1 next to it. Bonus: the n × n version.",a:["Expanding along the first row gives the recursion Dₙ = 2Dₙ₋₁ − Dₙ₋₂ with D₁ = 2, D₂ = 3.","D₃ = 4, **D₄ = 5**, and in general **Dₙ = n + 1** (proof by induction from the recursion)."]},
    {q:"Matrices sheet Q18(a): det of [[0, −1, 3], [2, −6, 4], [3, 1, 2]].",a:["Expand along row 1: 0 − (−1)·(2·2 − 4·3) + 3·(2·1 − (−6)·3) = (4 − 12) + 3·20 = −8 + 60 = **52**."]},
    {q:"Matrices sheet Q19: for which x, y, z is det [[1,1,1,1],[1,x,1,1],[1,1,y,1],[1,1,1,z]] = 0?",a:["Subtract row 1 from the others: the matrix becomes triangular with diagonal 1, x − 1, y − 1, z − 1.","det = (x − 1)(y − 1)(z − 1) = 0 ⇔ **x = 1 or y = 1 or z = 1**."]}
  ],
  real:"The determinant is the factor by which a matrix scales area or volume; 3D graphics code checks its sign to tell whether a shape was mirrored.",
  visual:[{plane:{range:4,vectors:[{x:1,y:0,label:"e₁",dy:14},{x:0,y:1,label:"e₂"},{x:2,y:1,label:"Ae₁",alt:1},{x:1,y:3,label:"Ae₂",alt:1}],polys:[{pts:[[0,0],[1,0],[1,1],[0,1]]},{pts:[[0,0],[2,1],[3,4],[1,3]],alt:1}],cap:"A = [[2, 1], [1, 3]] maps the unit square (area 1) to a parallelogram of area det A = 5."}}]
},

{ id:"D2", part:"Linear algebra", title:"Determinants and solutions: Cramer's rule",
  nutshell:"For square A: **det A ≠ 0 ⇔ A invertible ⇔ Ax = b has exactly one solution for every b ⇔ Ax = 0 has only x = 0**. **Cramer's rule:** then **xᵢ = det Aᵢ / det A**, where Aᵢ is A with column i replaced by b.",
  explain:[
    "Cramer's rule is good for one variable of a small system; for the whole solution, elimination is faster.",
    "If det A = 0, Cramer does not apply: the system has no solution or infinitely many; use elimination to decide."
  ],
  example:[
    "**Practice test Q2(c):** λ = 1, so A = [[1, 2, 1], [−2, 1, −2], [2, 5, −1]], det A = −15, b = (−3, 6, 3).",
    "A₂ = [[1, −3, 1], [−2, 6, −2], [2, 3, −1]]: columns 1 and 3 are equal, so det A₂ = 0 and **x₂ = 0**."
  ],
  exercises:[
    {q:"Solve 2x + y = 5, x − 3y = −1 with Cramer's rule.",a:["det A = 2(−3) − 1·1 = −7.","x = det[[5, 1], [−1, −3]] / (−7) = (−15 + 1)/(−7) = **2**.","y = det[[2, 5], [1, −1]] / (−7) = (−2 − 5)/(−7) = **1**."]},
    {q:"For which k does kx + y = 1, x + ky = 1 have a unique solution?",a:["det = k² − 1 ≠ 0 ⇔ **k ≠ ±1**."]}
  ],
  real:"Cramer's rule is rarely used by computers (it is slow for big systems), but it is the quickest way to get one unknown by hand in an exam without a calculator.",
  visual:[{code:{text:"x₂ = det A₂ / det A\n\nA₂ = A with column 2 replaced by b",cap:"Cramer's rule for one unknown."}}]
},

{ id:"W1", part:"Linear algebra", title:"Vector spaces and subspaces",
  nutshell:"A **vector space** is a set with addition and scalar multiplication obeying the usual rules (the 10 axioms). A subset H of V is a **subspace** iff **0 ∈ H**, H is **closed under addition**, and **closed under scalar multiplication**. Examples: lines and planes **through the origin**, null spaces, spans.",
  explain:[
    "Examples of vector spaces: Rⁿ, all m × n matrices, all polynomials of degree ≤ n, all functions ℝ → ℝ.",
    "**Span{v₁, …, vₖ}** = all linear combinations c₁v₁ + … + cₖvₖ. A span is always a subspace.",
    {note:"Quick test: if 0 ∉ H, it is not a subspace. A line or plane not through the origin, or {(x, y): x ≥ 0}, fails."}
  ],
  example:[
    "**Vector Spaces sheet Q1:** W = {(6a − b, a + b, −7a) : a, b ∈ ℝ} = {a(6, 1, −7) + b(−1, 1, 0)}.",
    "So **W = Span{(6, 1, −7), (−1, 1, 0)}**, and a span is a subspace of R³."
  ],
  exercises:[
    {q:"Is H = {(x, y, z) : x + y + z = 1} a subspace of R³?",a:["(0, 0, 0) gives 0 ≠ 1, so 0 ∉ H: **not** a subspace."]},
    {q:"Vector Spaces sheet Q2: for which h is (−4, 3, h) in Span{(1, −1, −2), (5, −4, −7), (−3, 1, 0)}?",a:["Row-reduce the augmented matrix [v₁ v₂ v₃ | v]. The last row becomes [0 0 0 | h − 5].","Consistent ⇔ **h = 5**."]},
    {q:"Vector Spaces sheet Q3: the solutions of [[1, 1, 1], [1, 0, 2]]x = 0 form which of: a plane, a line, a point, a subspace, the null space of A, the column space of A?",a:["Rank 2 in R³ leaves 1 free variable: a **line** through 0, which is a **subspace** and the **null space of A** (answers b, d, e)."]}
  ],
  real:"Signal processing treats sounds as vectors in a space of functions; MP3 compression keeps only the components of a few basis signals.",
  visual:[{plane:{range:4,lines:[{p:[-4,-2],q:[4,2]},{p:[-4,0],q:[4,4],alt:1,label:"y = x/2 + 2",at:[-3.8,2.4],anchor:"start"}],vectors:[{x:3,y:1.5,label:"u"},{x:-2,y:-1,label:"−⅔u",alt:1,dy:18}],points:[[0,0,"0"]],cap:"The solid line through 0 is a subspace: sums and multiples of its vectors stay on it. The dashed line misses 0, so it is not."}}]
},

{ id:"W2", part:"Linear algebra", title:"Linear independence and spanning sets",
  nutshell:"v₁, …, vₖ are **linearly independent** if **c₁v₁ + … + cₖvₖ = 0 only for c₁ = … = cₖ = 0**; otherwise one of them is a combination of the others (**dependent**). Test: put them as **columns** of a matrix and row-reduce; independent **⇔ a pivot in every column**.",
  explain:[
    "Shortcuts: any set containing 0 is dependent; two vectors are dependent iff one is a multiple of the other; more than n vectors in Rⁿ are always dependent.",
    "n vectors in Rⁿ: independent ⇔ det[v₁ … vₙ] ≠ 0.",
    "**Spanning set** of V: every vector of V is a combination of them. In Rⁿ you need a pivot in every **row**."
  ],
  example:[
    "**Practice test Q1(c):** u = (1, 0, 0), v = (0, 1, 1), w = (1, 1, 1). Since **w = u + v**, they are **dependent**."
  ],
  exercises:[
    {q:"Vector Spaces sheet Q7(a, b): are (1, 3, 2), (2, 1, 3), (3, 2, 1) independent? And (1, −3, 2), (2, 1, −3), (−3, 2, 1)?",a:["det[[1, 2, 3], [3, 1, 2], [2, 3, 1]] = 18 ≠ 0: **independent**.","For the second set, the components of each vector add to 0, and v₁ + v₂ + v₃ = 0: **dependent**."]},
    {q:"Vector Spaces sheet Q12: w₁, w₂, w₃ are independent. Are v₁ = w₁ − w₂, v₂ = w₂ − w₃, v₃ = w₃ − w₁ independent?",a:["**Dependent**: v₁ + v₂ + v₃ = 0.","(For v₁ = w₁ + w₂, v₂ = w₂ + w₃, v₃ = w₃ + w₁ the answer is independent.)"]},
    {q:"Can two vectors span R³?",a:["No: a 3 × 2 matrix has at most 2 pivots, so it cannot have a pivot in all 3 rows."]}
  ],
  real:"In data science, dependent features (for example price in VND and price in USD) carry no new information and break regression models, so analysts remove them.",
  visual:[{plane:{range:4,vectors:[{x:2,y:1,label:"u"},{x:-1,y:2,label:"v"},{x:1,y:3,label:"u + v",alt:1}],polys:[],cap:"u and v are independent (not multiples); u + v lies in their span."}}]
},

{ id:"W3", part:"Linear algebra", title:"Basis and dimension",
  nutshell:"A **basis** of V is a set that is **linearly independent and spans V**. All bases of V have the same size, the **dimension dim V**. In an n-dimensional space, **n independent vectors are automatically a basis**, and so are n spanning vectors.",
  explain:[
    "dim Rⁿ = n; the standard basis is e₁, …, eₙ. dim of a line through 0 is 1, of a plane through 0 is 2, dim{0} = 0.",
    {note:"2020 exam (t/f): \"if S spans V then dim V = |S|\" is **false**: a spanning set may contain extra, dependent vectors. Only an independent spanning set (a basis) has exactly dim V elements."},
    "To get a basis from a spanning set: put the vectors as columns, row-reduce, and keep the original vectors in the **pivot columns**."
  ],
  example:[
    "**Vector Spaces sheet Q6:** (1, 2, 2), (−1, 2, 1), (0, 8, 0): det = −24 ≠ 0, so they are a **basis** of R³. With (0, 8, 6) instead, det = 0, so **not** a basis."
  ],
  exercises:[
    {q:"Vector Spaces sheet Q10(b): a basis for the plane x − 3y + 2z = 0 in R³.",a:["x = 3y − 2z with y, z free: (x, y, z) = y(3, 1, 0) + z(−2, 0, 1).","Basis **{(3, 1, 0), (−2, 0, 1)}**, dimension 2."]},
    {q:"Vector Spaces sheet Q13(b): a basis for all vectors in R⁴ whose components add to zero.",a:["x₄ = −x₁ − x₂ − x₃ with three free variables: **{(1, 0, 0, −1), (0, 1, 0, −1), (0, 0, 1, −1)}**, dimension 3."]},
    {q:"Vector Spaces sheet Q9: v₁ = (0, 2, −1), v₂ = (2, 2, 0), v₃ = (6, 16, −5). Independent? Basis of their span?",a:["v₃ = 5v₁ + 3v₂ (check: (6, 16, −5)), so they are **dependent**.","{v₁, v₂} is a basis of the span (dimension 2). The sheet's key gives the equivalent basis {(1, 0, 1/2), (0, 1, −1/2)}."]}
  ],
  real:"Colour on screens uses the basis red, green, blue: every displayable colour is a combination of those three, so colour space has dimension 3.",
  visual:[{plane:{range:3,vectors:[{x:1,y:0,label:"e₁",dy:14},{x:0,y:1,label:"e₂"},{x:2,y:1,label:"(2, 1) = 2e₁ + e₂",alt:1,dx:-30,dy:-10}],polys:[],cap:"Every vector of R² is one combination of the basis e₁, e₂, so dim R² = 2."}}]
},

{ id:"F1", part:"Linear algebra", title:"Linear maps and their matrices",
  nutshell:"T : V → W is **linear** if **T(u + v) = T(u) + T(v)** and **T(cu) = cT(u)**. Then **T(0) = 0**. Every linear T : Rⁿ → Rᵐ is **T(x) = Ax**, where the **columns of A are T(e₁), …, T(eₙ)**. Composition matches the matrix product: the matrix of S∘T is B·A.",
  explain:[
    "Quick non-linearity checks: T(0) ≠ 0 (translations, adding a constant), products or powers of coordinates (xy, x²), max, absolute value.",
    "**Kernel** ker T = {v : T(v) = 0} (a subspace of V) and **image** im T = {T(v)} (a subspace of W). **dim V = dim ker T + dim im T**.",
    "**Finding A from two values** (2022 exam Q5): write e₁, e₂ as combinations of the given input vectors, then use linearity."
  ],
  example:[
    "**Practice test Q4:** T(x, y, z) = (2x + y, 2y − z). T(u + v) = (2(x + x') + (y + y'), 2(y + y') − (z + z')) = T(u) + T(v), and T(αu) = αT(u), so T is linear. Its matrix is [[2, 1, 0], [0, 2, −1]].",
    "**2022 exam (t/f):** the translation (x, y) ↦ (x, y) + (1, 1) is linear? T(0) = (1, 1) ≠ 0: **false**."
  ],
  exercises:[
    {q:"2022 exam Q5: T(1, 1) = (1, −2) and T(2, 3) = (−2, 5). Find T(e₁), T(e₂) and the matrix of T.",a:["e₁ = 3(1, 1) − (2, 3) and e₂ = (2, 3) − 2(1, 1).","T(e₁) = 3(1, −2) − (−2, 5) = **(5, −11)**. T(e₂) = (−2, 5) − 2(1, −2) = **(−4, 9)**.","**A = [[5, −4], [−11, 9]]**. Check: A(1, 1) = (1, −2) ✓ and A(2, 3) = (−2, 5) ✓."]},
    {q:"Linear Maps sheet Q1: which are linear? (b) L(x, y, z) = (x, y − 1, z); (c) L(x, y) = xy; (d) L(x, y) = (x, −y); (g) L(A) = Aᵀ.",a:["(b) No: L(0) = (0, −1, 0) ≠ 0. (c) No: L(2·(1, 1)) = 4 ≠ 2·L(1, 1) = 2. (d) **Yes** (reflection). (g) **Yes**: (A + B)ᵀ = Aᵀ + Bᵀ and (cA)ᵀ = cAᵀ."]},
    {q:"Linear Maps sheet Q2: T(1, 1) = (2, 2) and T(2, 0) = (0, 0). Find T(3, 1) and the matrix of T.",a:["T(e₁) = T(2, 0)/2 = (0, 0) and T(e₂) = T(1, 1) − T(e₁) = (2, 2).","A = [[0, 2], [0, 2]], so **T(3, 1) = (2, 2)**."]}
  ],
  real:"A neural-network layer is a linear map (a matrix) followed by a non-linear step; without that step, stacking layers would collapse into one single matrix.",
  visual:[{plane:{range:4,vectors:[{x:1,y:0,label:"e₁",dy:14},{x:0,y:1,label:"e₂"},{x:2,y:0,label:"T(e₁)",alt:1,dy:14},{x:1,y:2,label:"T(e₂)",alt:1}],polys:[{pts:[[0,0],[1,0],[1,1],[0,1]]},{pts:[[0,0],[2,0],[3,2],[1,2]],alt:1}],cap:"A linear map is fixed by where it sends e₁ and e₂: here A = [[2, 1], [0, 2]], whose columns are T(e₁) and T(e₂)."}}]
},

{ id:"F2", part:"Linear algebra", title:"Geometric maps: rotation, reflection, projection, dilation",
  nutshell:"**Rotation by φ:** [[cos φ, −sin φ], [sin φ, cos φ]]. **Reflection in the x-axis:** [[1, 0], [0, −1]]. **Projection onto the x-axis:** [[1, 0], [0, 0]]. **Dilation by k:** kI. Applying T twice uses **A²**; two rotations add their angles.",
  explain:[
    "Derive any of these by asking where e₁ and e₂ go, and writing those images as columns.",
    "In R³: projection onto the xy-plane is [[1, 0, 0], [0, 1, 0], [0, 0, 0]] and reflection through the xy-plane is diag(1, 1, −1).",
    "Rotation by 90°: (x, y) ↦ (−y, x). Applying it twice gives −v (rotation by 180°)."
  ],
  example:[
    "**2020 exam Q5:** T = rotation by π/4. T(e₁) = (√2/2, √2/2) and T(e₂) = (−√2/2, √2/2), so A = (√2/2)·[[1, −1], [1, 1]].",
    "T² is rotation by π/2: T²(3e₁ − 2e₂) = T²(3, −2) = (2, 3)."
  ],
  exercises:[
    {q:"Linear Maps sheet Q3(c): the matrix of L(x, y) = (2x − y, 3x + 4y, x − 5y).",a:["Columns L(e₁) = (2, 3, 1) and L(e₂) = (−1, 4, −5): **[[2, −1], [3, 4], [1, −5]]**."]},
    {q:"Linear Maps sheet Q4(d): kernel and image of T(v₁, v₂) = (v₁, v₁).",a:["ker T: v₁ = 0, the line **x = 0** (the y-axis). im T: the line **y = x**. Check: 1 + 1 = 2 = dim R²."]},
    {q:"What is the matrix of reflection in the line y = x?",a:["e₁ ↦ e₂ and e₂ ↦ e₁: **[[0, 1], [1, 0]]**."]}
  ],
  real:"Rotating your phone screen, mirroring a selfie and casting a shadow in a game are exactly these matrices applied to every pixel or vertex.",
  visual:[{plane:{range:4,vectors:[{x:3,y:-2,label:"v = (3, −2)",dy:16},{x:2,y:3,label:"T²(v) = (2, 3)",alt:1}],polys:[],cap:"T² = rotation by 90° sends (3, −2) to (2, 3)."}}]
}

);
