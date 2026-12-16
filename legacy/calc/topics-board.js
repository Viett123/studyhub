/* From the board captures: the past exam shown in class (exam code 61CSE10202) and the lecturer's worked examples on 4 and 11 Dec 2026. Answers checked with sympy. Textbook exercises are adapted, not copied. */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push.apply(window.TOPICS, [
{ id:"X2", part:"Exam prep", title:"The past exam shown in class (61CSE10202): sequences, 10 points",
  nutshell:"The lecturer showed a real paper: **3 questions, 10 points**, all on sequences. **Q1 (5 pts)** bounded + monotone, then the limit. **Q2 (4 pts)** prove a limit with the **Squeeze Theorem**. **Q3 (1 pt)** recursive sequence: **induction** for the bound and for increasing, then **Monotone Convergence** and solve L = f(L). The words “justify your answer” mean: every claim needs a reason written down.",
  explain:[
    {h:"What earns the points"},
    {table:{head:["Question type","Write these steps","Common loss of points"],rows:[["Bounded and monotone","Rewrite a_n (divide out), compare a_{n+1} with a_n or use f′(x), state both bounds","Saying \"clearly increasing\" without a reason"],["Squeeze Theorem","Bound the oscillating part (−1 ≤ cos n ≤ 1), build b_n ≤ a_n ≤ c_n, show b_n and c_n have the same limit, name the theorem","Forgetting to say both outer limits are equal"],["Recursive + induction","Base case, induction hypothesis, step, conclusion; then the limit equation and which root to keep","Solving L = f(L) before proving convergence; keeping the wrong root"]]}},
    {note:"The final covers all seven chapters, so this paper shows the **style** (points, proofs, justify), not the full content. Mocks A and B cover the rest; the new mock C copies this paper's format with new numbers."}
  ],
  example:[
    "**Q1.** a_n = (4n + 3)/(2n + 5), n ≥ 1. (a) Bounded and monotone? (b) Convergent? Find the limit.",
    "**Model answer.** Divide: a_n = 2 − 7/(2n + 5). As n grows, 2n + 5 grows, so 7/(2n + 5) shrinks and **a_n is strictly increasing** (or: f(x) = (4x + 3)/(2x + 5) has f′(x) = 14/(2x + 5)² > 0). Since 7/(2n + 5) > 0, a_n < 2; since a_n increases, a_n ≥ a₁ = 1. **Bounded: 1 ≤ a_n < 2.** (b) Bounded and monotone ⇒ convergent (Monotone Convergence Theorem); **lim a_n = 4/2 = 2**.",
    "**Q2.** Prove lim (3n + cos n)/(5n + 2) = 3/5.",
    "**Model answer.** −1 ≤ cos n ≤ 1, so (3n − 1)/(5n + 2) ≤ (3n + cos n)/(5n + 2) ≤ (3n + 1)/(5n + 2). Both outer sequences → 3/5 (divide by n). By the **Squeeze Theorem** the middle → **3/5**.",
    "**Q3.** a₁ = 2, a_{n+1} = √(3a_n + 4). (a) Induction: a_n < 4, and (a_n) strictly increasing. (b) Convergent? Limit?",
    "**Model answer.** Bound: a₁ = 2 < 4. If a_k < 4 then 3a_k + 4 < 16, so a_{k+1} < 4. Increasing: a₂ = √10 > 2 = a₁. If a_{k+1} > a_k then 3a_{k+1} + 4 > 3a_k + 4, so a_{k+2} > a_{k+1}. (b) Increasing and bounded above ⇒ convergent. L = √(3L + 4) ⇒ L² − 3L − 4 = 0 ⇒ (L − 4)(L + 1) = 0. Every a_n ≥ 2, so L ≥ 2: **L = 4**."
  ],
  exercises:[
    {q:"Same format, new numbers: a_n = (5n + 1)/(3n + 4). Bounded and monotone? Limit?",a:["a_n = 5/3 − (17/3)/(3n + 4) (check: f′(x) = 17/(3x + 4)² > 0): **strictly increasing**.","a₁ = 6/7 ≤ a_n < 5/3: **bounded**. Converges, **limit 5/3**."]},
    {q:"Squeeze: prove lim (4n − sin n)/(7n + 3) = 4/7.",a:["−1 ≤ sin n ≤ 1 ⇒ (4n − 1)/(7n + 3) ≤ a_n ≤ (4n + 1)/(7n + 3). Both bounds → 4/7, so by the Squeeze Theorem **a_n → 4/7**."]},
    {q:"a₁ = 1, a_{n+1} = √(2a_n + 8). Prove a_n < 4 and increasing; find the limit.",a:["a₁ = 1 < 4; a_k < 4 ⇒ 2a_k + 8 < 16 ⇒ a_{k+1} < 4.","a₂ = √10 > 1; a_{k+1} > a_k ⇒ 2a_{k+1} + 8 > 2a_k + 8 ⇒ a_{k+2} > a_{k+1}.","L² − 2L − 8 = 0 ⇒ (L − 4)(L + 2) = 0, L ≥ 1 ⇒ **L = 4**."]},
    {q:"Twist: a₁ = 6, a_{n+1} = √(2a_n + 8). What changes in the proof?",a:["Now the sequence comes **down** to 4: prove **a_n > 4** (6 > 4; a_k > 4 ⇒ 2a_k + 8 > 16 ⇒ a_{k+1} > 4) and **decreasing** (a₂ = √20 ≈ 4.47 < 6; same induction step with >). Decreasing and bounded below ⇒ converges, **L = 4**. (Values: 6, 4.47, 4.12, 4.03, …)"]}
  ],
  real:"Recursive sequences like a_{n+1} = √(3a_n + 4) are fixed-point iterations: computers solve equations L = f(L) exactly this way, and the proof shows when the iteration is safe.",
  visual:[{table:{head:["n","a_n = (4n + 3)/(2n + 5)","Recursive a_n (a₁ = 2)"],rows:[["1","1","2"],["2","1.2222","3.1623"],["3","1.3636","3.6724"],["4","1.4615","3.8752"],["10","1.72","3.9999"],["→ ∞","→ 2","→ 4"]]}}]
},
{ id:"X3", part:"Exam prep", title:"Lecturer's board methods: FTC with the chain rule, exponent limits, improper integrals",
  nutshell:"Three methods the lecturer worked on the board. **FTC part 1 with a variable limit:** write g(x) = G(u(x)) − G(a) with G′ = f, so **g′(x) = f(u(x))·u′(x)**. **Limits like (tan x)^{2cos x}:** set L = the limit, take **ln L**, turn it into a quotient and use **L'Hospital**. **Improper integral to ∞:** replace ∞ by t, integrate (substitution), then take **lim_{t→∞}**.",
  explain:[
    {h:"1. FTC part 1, the lecturer's way (11 Dec)"},
    "g(x) = ∫₀^{x²} √(1 + t³) dt = G(t = x²) − G(t = 0) where dG/dt = √(1 + t³). The second term is a constant, so dg/dx = (dG/dt at t = x²)·(dt/dx) = √(1 + (x²)³)·2x = **2x√(1 + x⁶)**.",
    {note:"Lower limit variable too: ∫_{v(x)}^{u(x)} f(t) dt has derivative **f(u)·u′ − f(v)·v′**. A lower limit like sin x gives a minus sign."},
    {h:"2. Exponent limits (4 Dec)"},
    "lim_{x→π/2⁻} (tan x)^{2cos x}: form ∞⁰. ln L = lim 2cos x·ln(tan x) = lim ln(tan x)/(1/(2cos x)) (form ∞/∞). L'Hospital and simplify: the limit is **0**, so ln L = 0 and **L = e⁰ = 1**.",
    {h:"3. Improper integral (board)"},
    "I = ∫₀^{∞} 2arctan(2x)/(1 + 4x²) dx = lim_{t→∞} ∫₀^{t} … dx. Put u = arctan 2x, du = 2/(1 + 4x²) dx; x: 0 → t gives u: 0 → arctan 2t. So I = lim ½(arctan 2t)² = ½(π/2)² = **π²/8**. Write the sentence: “Hence I is convergent and equals π²/8.”"
  ],
  example:[
    {table:{head:["g(x)","g′(x)"],rows:[["∫₀^{x²} √(1 + t³) dt","2x√(1 + x⁶)"],["∫₀^{x} t² dt = x³/3","x²  (check by FTC part 2)"],["∫₁^{x³} cos(t²) dt","3x² cos(x⁶)"],["∫_{sin x}^{2} √(1 + t⁴) dt","−cos x·√(1 + sin⁴x)"],["∫_{√x}^{x²} e^{t²} dt","2x·e^{x⁴} − e^{x}/(2√x)"]]}}
  ],
  exercises:[
    {q:"Find g′(x) for g(x) = ∫₁^{x³} cos(t²) dt.",a:["f(t) = cos(t²), u = x³, u′ = 3x²: **g′(x) = 3x² cos(x⁶)**."]},
    {q:"Find h′(x) for h(x) = ∫_{sin x}^{2} √(1 + t⁴) dt.",a:["Flip: h(x) = −∫₂^{sin x} √(1 + t⁴) dt, so **h′(x) = −√(1 + sin⁴x)·cos x**."]},
    {q:"Find y′ for y = ∫_{√x}^{x²} e^{t²} dt.",a:["Upper minus lower: e^{x⁴}·2x − e^{x}·1/(2√x) = **2x e^{x⁴} − e^{x}/(2√x)**."]},
    {q:"Compute lim_{x→0} (cos 3x)^{1/x²}.",a:["Form 1^∞. ln L = lim ln(cos 3x)/x² (0/0). L'Hospital: lim (−3 tan 3x)/(2x) = −9/2.","**L = e^{−9/2}**."]},
    {q:"Evaluate ∫₀^{∞} arctan(3x)/(1 + 9x²) dx or show it diverges.",a:["u = arctan 3x, du = 3/(1 + 9x²) dx: I = lim_{t→∞} (1/3)·½(arctan 3t)² = (1/6)(π/2)² = **π²/24**, convergent."]}
  ],
  tools:["graph"],
  real:"FTC part 1 is how physics turns a rate into a running total: if t is time and f is the rate, g(x) is the total so far, and g′ gives the rate back.",
  visual:[{fn:{f:["2*atan(2*x)/(1+4*x^2)"],x:[-0.2,6],y:[-0.1,0.9],shade:[{a:0,b:6}],cap:"The area under 2arctan(2x)/(1 + 4x²) from 0 to ∞ is finite: π²/8 ≈ 1.234."}}]
}
]);
