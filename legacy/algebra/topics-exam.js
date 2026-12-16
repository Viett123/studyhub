/* Algebra: how the final exam works and how to score full marks (from the WS19/20, WS20/21 and WS22/23 papers) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(
{ id:"E1", part:"Exam prep", title:"How the Algebra final works, and how to get every point",
  nutshell:"**90 minutes, no calculator, one two-sided A4 sheet of your own notes.** About 30 points; roughly half passes. The first questions are **true/false (+1 right, −1 wrong, 0 blank)** and fill-in blanks with no reasoning needed; every later question needs **full working** for full marks.",
  explain:[
    {h:"What every past paper asked"},
    {table:{head:["Block","2019/20","2020/21","2022/23"],rows:[
      ["True/false","10 items","5 items","5 items"],
      ["Matrix product, transpose","AB + 2Cᵀ","2B − Cᵀ","PQ"],
      ["Elimination and null space","basis, dim 2","prove subspace, basis, dim 1","basis, dim 2"],
      ["Determinant / inverse / Cramer","det with λ, Cramer","det, inverse, solve","4 × 4 det, n × n pattern"],
      ["Linear map","prove linear","rotation by π/4","matrix from two values"],
      ["Logic","equivalence, negation","negation, validity, SAT","tautology, word argument"],
      ["Relations","closure, partition","bit strings, partition","transitive?, partition"],
      ["Number theory / crypto","φ, RSA n = 77","RSA n = 91, check digit","multiplicative cipher mod 60"]]}},
    {h:"True/false: the scoring trap"},
    "A wrong answer costs a point, a blank costs nothing, and the block cannot go below 0. Only answer when you are sure. If you are 50:50, leave it blank: guessing gives an expected score of 0 and real risk.",
    "The same traps come back: a **homogeneous** system is never inconsistent; a **translation** is not linear; RSA needs **gcd(e, φ(n)) = 1**, not gcd(e, n) = 1; a **spanning set** can be bigger than the dimension; a negative number mod n is **between 0 and n − 1**.",
    {h:"What to put on your A4 sheet"},
    {ul:["Inference rules and the main equivalences (De Morgan, p → q ≡ ¬p ∨ q, contrapositive).","The four relation properties with a one-line test each, and the closure formulas.","The extended Euclid table layout, φ for pⁿ and for products, Fermat, and the RSA recipe.","Row-operation effects on det, the 2 × 2 inverse formula, Cramer's rule, rank–nullity.","Rotation, reflection and projection matrices, and the \"columns are T(eᵢ)\" rule."]},
    {h:"Getting full marks on worked questions"},
    {ol:["Write every row operation (R₂ ← R₂ − 2R₁): marks are given for the steps, and a slip is easier to find.","Check the answer: multiply A by A⁻¹, put the null-space vector back into Ax = 0, re-encrypt the decrypted message.","With no calculator, keep numbers small: reduce mod n after every multiplication and use square-and-multiply for powers.","Do the questions you are fastest at first. Bonus parts are worth trying once the main parts are done."]}
  ],
  example:[
    "**2022 exam, the 5 true/false items:** F (homogeneous, so consistent), T (det −12), F (T(0) ≠ 0), T (p = q = T), F (2023 = 7 · 17², so gcd = 7). All five are quick if you know the traps above, which is 5 sure points."
  ],
  exercises:[
    {q:"You are 60% sure of a true/false item. Should you answer it?",a:["The expected value is 0.6·(+1) + 0.4·(−1) = +0.2, so it is slightly positive. Answer if you are at least about 60% sure; below that, leave it blank."]},
    {q:"Without a calculator: compute 87⁷ mod 91.",a:["87 ≡ −4 (mod 91). (−4)² = 16, (−4)⁴ = 256 ≡ 256 − 182 = 74 ≡ −17.","(−4)⁷ = (−4)⁴·(−4)²·(−4) ≡ (−17)·16·(−4) = 1088. 1088 − 11·91 = 1088 − 1001 = 87.","So **87⁷ ≡ 87 (mod 91)**. Working with small negative representatives keeps every step mental."]}
  ],
  real:"The +1/−1 rule is a common way to remove the advantage of guessing; the same expected-value reasoning is used to price bets and insurance.",
  visual:[{code:{text:"90 min, ~30 P: 3 min a point\n\nTrue/false   5 P   → 5 min\nFill-ins     4–5 P → 10 min\nWorked       ~20 P → 60 min\nCheck + bonus      → 15 min",cap:"A time budget that matches the points."}}]
}
);
