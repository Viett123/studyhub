/* Calculus: sequences and series (Chapter 1 slides, Stewart Ch. 11) and functions (Chapter 2a) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"Q1", part:"Sequences and series", title:"Sequences: general term, limit, convergence",
  nutshell:"A **sequence** {a_n} is a list of numbers in a definite order. It **converges** to L if its terms get and stay arbitrarily close to L: **for every ε > 0 there is N such that |a_n − L| < ε for all n > N**. If the limit is ±∞ it **diverges to infinity**; if there is no limit (e.g. it oscillates) it is simply **divergent**.",
  explain:[
    {h:"Finding the general term"},
    "Look separately at the numerator, the denominator and the sign. 3/5, −4/25, 5/125, −6/625, …: numerators go up by 1, denominators are powers of 5, signs alternate. Starting at n = 1: **a_n = (−1)^{n−1}(n + 2)/5ⁿ**. The formula changes if n starts at 0 or 2, so say where n starts.",
    {table:{head:["Type","Form","General term"],rows:[["Arithmetic","a, a + d, a + 2d, …","a_n = a + (n − 1)d"],["Geometric","a, ar, ar², …","a_n = ar^{n−1}"],["Recursive","defined from earlier terms","Fibonacci: f_n = f_{n−1} + f_{n−2}, f₁ = f₂ = 1"]]}},
    {h:"The ε–N definition, used once"},
    "Claim: n/(n + 1) → 1. We have |a_n − 1| = 1/(n + 1). Given ε > 0, choose N > 1/ε; then for n > N, 1/(n + 1) < 1/N < ε. Done.",
    {h:"Limit laws (when lim a_n = A and lim b_n = B exist)"},
    "lim(a_n ± b_n) = A ± B; lim(c·a_n) = cA; lim(a_n b_n) = AB; lim(a_n/b_n) = A/B if B ≠ 0. Also: if a_n < b_n for large n, then lim a_n ≤ lim b_n (order preservation).",
    {h:"Standard limits to know"},
    {ul:["1/n → 0, and 1/n^{p} → 0 for p > 0.","**rⁿ → 0 if |r| < 1**; rⁿ → ∞ if r > 1; (−1)ⁿ has no limit.","(1 + 1/n)ⁿ → **e**.","Rational in n: divide top and bottom by the highest power of n. (3 + 5n²)/(n + n²) → 5."]},
    {note:"\"Divergent\" does not mean \"goes to infinity\". (−1)ⁿ is bounded and still divergent because it never settles."}
  ],
  example:[
    "Decide convergence: a_n = (2n² − n)/(4n² + 7). Divide by n²: (2 − 1/n)/(4 + 7/n²) → **2/4 = 1/2**, convergent. a_n = (1.1)ⁿ: r = 1.1 > 1, **diverges to ∞**. a_n = 1 + (−1)ⁿ: takes values 0, 2, 0, 2, … — **divergent** (oscillates)."
  ],
  exercises:[
    {q:"Find a general term (n starting at 1) for 1, −2/3, 4/9, −8/27, … (exercise sheet 2a, same idea).",a:["Ratio −2/3 each time: geometric. **a_n = (−2/3)^{n−1}**."]},
    {q:"Find a general term for 4, 9, 14, 19, … and its 20th term.",a:["Arithmetic, a = 4, d = 5: a_n = 4 + 5(n − 1) = **5n − 1**; a₂₀ = **99**."]},
    {q:"Convergent or divergent? Give the limit if it exists: (a) (4 + 3n²)/(2n + n²); (b) (−1)ⁿ n/(n² + 1); (c) (0.8)ⁿ; (d) n/√(n + 1).",a:["(a) divide by n²: → **3**. (b) |a_n| = n/(n² + 1) → 0, so a_n → **0**. (c) |r| < 1: → **0**. (d) ≈ √n → **∞**, diverges."]},
    {q:"Use the ε–N definition to prove 3/n → 0. What N works for ε = 0.01?",a:["|3/n − 0| = 3/n < ε when n > 3/ε. Choose N > 3/ε. For ε = 0.01: **N = 300** (any n > 300 works)."]},
    {q:"Compute lim (2 − 1/2ⁿ)(3 + 1/2ⁿ).",a:["Each factor converges: 2 · 3 = **6** (product law)."]}
  ],
  real:"Computer algorithms produce sequences all the time: the approximations of an iterative solver, or a loss that should converge as training runs. \"Does it converge, and to what?\" is exactly this topic.",
  visual:[{fn:{f:[{e:"1",dash:1,c:3}],x:[0,12],y:[0,1.3],pts:[[1,0.5],[2,0.667],[3,0.75],[4,0.8],[5,0.833],[6,0.857],[7,0.875],[8,0.889],[9,0.9],[10,0.909],[11,0.917]],cap:"a_n = n/(n + 1): the terms climb towards the dashed line y = 1 but never reach it."}}]
},

{ id:"Q2", part:"Sequences and series", title:"Bounded, monotone, squeeze: proving a sequence converges",
  nutshell:"**Weierstrass (monotone convergence) theorem**: every **bounded monotone** sequence converges. **Squeeze theorem**: if a_n ≤ b_n ≤ c_n and a_n, c_n → L, then b_n → L. Two more tools: if the **even and odd subsequences** have the same limit, so does a_n (different limits → divergent); and **|a_n| → 0 implies a_n → 0**.",
  explain:[
    {h:"Definitions"},
    {ul:["**Bounded**: |a_n| ≤ M for all n.","**Increasing**: a_{n+1} ≥ a_n; **decreasing**: a_{n+1} ≤ a_n; **monotone**: one of the two.","Test monotonicity with a_{n+1} − a_n (sign) or a_{n+1}/a_n (compare with 1, positive terms)."]},
    "Weierstrass in action: a_n = 1 − 1/n is increasing and bounded above by 1, so it converges (to 1). a_n = n is monotone but unbounded: diverges. sin n is bounded but not monotone: no conclusion (it does not converge).",
    {h:"Recursive sequences: the three-step method from the slides"},
    {ol:["Show **bounded** (usually by induction).","Show **monotone** (sign of a_{n+1} − a_n).","Let L = lim a_n, take limits on both sides of the recursion, solve for L, and keep the root inside the bounds."]},
    "Slide example: a₁ = 1, a_{n+1} = 3 − 1/a_n. Bounded: 1 ≤ a_n < 3. Increasing: a_{n+1} − a_n = −(a_n² − 3a_n + 1)/a_n > 0. Limit: L = 3 − 1/L → L² − 3L + 1 = 0 → **L = (3 + √5)/2** (the other root is below 1).",
    {h:"Squeeze"},
    "sin n / n: −1/n ≤ sin n/n ≤ 1/n, both sides → 0, so **sin n/n → 0**. (−1)ⁿ/(2√n) → 0 the same way.",
    {h:"Even/odd subsequences"},
    "(−1)ⁿ n/(n + √n): even terms → 1, odd terms → −1, different, so the sequence **diverges**.",
    {note:"Keep the root that fits the bounds. In the example, (3 − √5)/2 ≈ 0.38 is also a solution of L² − 3L + 1 = 0 but contradicts a_n ≥ 1."}
  ],
  example:[
    "a₁ = 2, a_{n+1} = 1/(3 − a_n) (exercise sheet 7). Terms: 2, 1, 0.5, 0.4, 0.385… — decreasing and bounded below by 0. Induction: if 0 < a_n ≤ 2 then 1 ≤ 3 − a_n < 3, so 1/3 < a_{n+1} ≤ 1, inside (0, 2]. Limit: L = 1/(3 − L) → L² − 3L + 1 = 0 → **L = (3 − √5)/2 ≈ 0.382** (the other root ≈ 2.62 is above the terms)."
  ],
  exercises:[
    {q:"Is a_n = 1/(2n + 3) increasing or decreasing? Bounded? Convergent?",a:["a_{n+1} − a_n = 1/(2n + 5) − 1/(2n + 3) < 0: **decreasing**. 0 < a_n ≤ 1/5: **bounded**. Weierstrass → **converges** (to 0)."]},
    {q:"Use the squeeze theorem: lim cos²n / 2ⁿ.",a:["0 ≤ cos²n/2ⁿ ≤ 1/2ⁿ → 0, so the limit is **0**."]},
    {q:"Find lim (−3)ⁿ/n! using |a_n| → 0.",a:["|a_n| = 3ⁿ/n!. For n ≥ 4, 3ⁿ/n! = (3·3·3/6)·(3/4)(3/5)…(3/n) ≤ 4.5·(3/4)^{n−3} → 0. So a_n → **0**."]},
    {q:"a₁ = 1, a_{n+1} = √(2 + a_n). Assume it is increasing and bounded by 2. Find its limit.",a:["L = √(2 + L) → L² − L − 2 = 0 → L = 2 or −1. Terms are positive: **L = 2**."]},
    {q:"Does a_n = n cos(nπ) converge? Use subsequences.",a:["cos(nπ) = (−1)ⁿ, so a_n = (−1)ⁿ n: even terms → +∞, odd → −∞. **Divergent**."]},
    {q:"Show that a_n = 1/(n+1) + 1/(n+2) + … + 1/(2n) is increasing (exercise sheet 9).",a:["a_{n+1} − a_n = 1/(2n+1) + 1/(2n+2) − 1/(n+1) = 1/(2n+1) − 1/(2n+2) > 0. **Increasing**; it is bounded by n·1/(n+1) < 1, so it converges (to ln 2)."]}
  ],
  real:"Newton's method and many machine-learning updates are recursive sequences x_{n+1} = g(x_n). Proving they settle uses exactly these steps: bounded, monotone, then solve L = g(L).",
  visual:[{fn:{f:[{e:"1/x",dash:1},{e:"-1/x",dash:1},{e:"sin(x)/x",c:1}],x:[0.5,20],y:[-1,1.2],cap:"Squeeze: sin x / x is trapped between −1/x and 1/x, which both go to 0."}}]
},

{ id:"Q3", part:"Sequences and series", title:"Series: partial sums, geometric and telescoping series, divergence test",
  nutshell:"A **series** Σa_n is the limit of its **partial sums** s_n = a₁ + … + a_n. It **converges** to s if s_n → s. **Geometric series**: Σ_{n=0}^{∞} arⁿ = **a/(1 − r) if |r| < 1**, diverges if |r| ≥ 1. **Divergence test**: if a_n does **not** → 0, the series diverges (but a_n → 0 alone proves nothing).",
  explain:[
    {h:"Telescoping"},
    "Σ 1/(n(n + 1)): split 1/(n(n + 1)) = 1/n − 1/(n + 1). Then s_n = (1 − ½) + (½ − ⅓) + … + (1/n − 1/(n+1)) = 1 − 1/(n + 1) → **1**.",
    {h:"Harmonic series diverges"},
    "Σ 1/n: group the terms 1 + ½ + (⅓ + ¼) + (⅕ + … + ⅛) + … ≥ 1 + ½ + ½ + ½ + …, so s_n → ∞, even though 1/n → 0.",
    {h:"Geometric series"},
    {table:{head:["Series","a","r","Sum"],rows:[["1 + ½ + ¼ + …","1","½","1/(1 − ½) = **2**"],["0.525252… = Σ 52/100ⁿ (n ≥ 1)","52/100","1/100","(52/100)/(99/100) = **52/99**"],["5 − 10/3 + 20/9 − …","5","−2/3","5/(5/3) = **3**"],["1 + 2 + 4 + …","1","2","**diverges**"]]}},
    "Watch the starting index: Σ_{n=1}^{∞} arⁿ = ar/(1 − r). In general: **sum = first term / (1 − r)**.",
    {h:"Rules"},
    "Σ(a_n ± b_n) = Σa_n ± Σb_n and Σ c·a_n = cΣa_n for **convergent** series. Bouncing ball dropped from H, each bounce r times the last: total distance D = H + 2(rH + r²H + …) = **H(1 + r)/(1 − r)**.",
    {note:"Divergence-test trap: Σ 1/n has terms → 0 and still diverges. The test only ever proves divergence."}
  ],
  example:[
    "Σ_{n=1}^{∞} 2/(n² + 4n + 3). Partial fractions: 2/((n + 1)(n + 3)) = 1/(n + 1) − 1/(n + 3). Telescoping leaves the first two positive terms: 1/2 + 1/3 = **5/6**."
  ],
  exercises:[
    {q:"Sum Σ_{n=1}^{∞} (−6)^{n−1}/5^{n−1}, or show it diverges.",a:["Geometric with r = −6/5, |r| > 1: **diverges**."]},
    {q:"Write 0.737373… as a fraction using a geometric series.",a:["0.73 + 0.0073 + … : a = 0.73, r = 0.01: 0.73/0.99 = **73/99**."]},
    {q:"Find Σ_{n=1}^{∞} 1/((2n − 1)(2n + 1)).",a:["1/((2n−1)(2n+1)) = ½(1/(2n−1) − 1/(2n+1)). s_n = ½(1 − 1/(2n+1)) → **1/2**."]},
    {q:"Σ_{n=1}^{∞} (1 + 2ⁿ)/3ⁿ: converge? Sum?",a:["Split: Σ(1/3)ⁿ + Σ(2/3)ⁿ = (1/3)/(2/3) + (2/3)/(1/3) = 1/2 + 2 = **5/2**."]},
    {q:"Does Σ n/(n + 1) converge?",a:["a_n → 1 ≠ 0: **diverges** by the divergence test."]},
    {q:"The partial sums of Σa_n are s_n = 3 − n·2^{−n} (exercise sheet 13). Find a_n and the sum.",a:["Sum = lim s_n = **3**. a₁ = s₁ = 2.5; for n ≥ 2, a_n = s_n − s_{n−1} = (n−1)/2^{n−1} − n/2ⁿ = **(n − 2)/2ⁿ**."]},
    {q:"A ball dropped from 10 m bounces to 3/4 of its previous height each time. Total distance?",a:["D = H(1 + r)/(1 − r) = 10 · 1.75/0.25 = **70 m**."]}
  ],
  real:"Repeating decimals, compound interest over infinitely many periods and the expected number of retries in a network protocol are all geometric series.",
  visual:[{fn:{f:[{e:"2",dash:1,c:3}],x:[0,10],y:[0,2.3],pts:[[1,1],[2,1.5],[3,1.75],[4,1.875],[5,1.938],[6,1.969],[7,1.984],[8,1.992],[9,1.996]],cap:"Partial sums of 1 + ½ + ¼ + …: s_n = 2 − 1/2^{n−1} approaches 2."}}]
},

{ id:"Q4", part:"Sequences and series", title:"Convergence tests: p-series, comparison, limit comparison, ratio, root",
  nutshell:"For series with positive terms: **p-series** Σ1/n^{p} converges iff **p > 1**. **Comparison**: smaller than a convergent series → converges; bigger than a divergent one → diverges. **Limit comparison**: if a_n/b_n → c with 0 < c < ∞, both behave the same. **Ratio test**: L = lim |a_{n+1}/a_n|; **root test**: L = lim |a_n|^{1/n}. **L < 1 converges, L > 1 diverges, L = 1 no conclusion.**",
  explain:[
    {h:"Which test? A quick chooser"},
    {table:{head:["The term looks like…","Try"],rows:[["does not go to 0","divergence test"],["arⁿ","geometric formula"],["1/n^{p}","p-series"],["rational in n, roots of n","limit comparison with 1/n^{p}, p = (degree of bottom) − (degree of top)"],["contains n!, cⁿ","ratio test"],["(something)ⁿ","root test"],["(−1)ⁿ b_n","alternating series test (next topic)"]]}},
    {h:"Limit comparison example (from the slides)"},
    "a_n = (n + 1)/(n³ + 1), b_n = 1/n². a_n/b_n = n²(n + 1)/(n³ + 1) → 1, and Σ1/n² converges (p = 2), so **Σa_n converges**.",
    {h:"Ratio test example"},
    "Σ 3ⁿ/n!: |a_{n+1}/a_n| = 3/(n + 1) → 0 < 1: **converges** (to e³ − 1 if it starts at n = 1).",
    {h:"Root test example"},
    "Σ (2n/(3n + 1))ⁿ: |a_n|^{1/n} = 2n/(3n + 1) → 2/3 < 1: **converges**.",
    {note:"Ratio and root tests give L = 1 for every p-series, so they say nothing about Σ1/n² or Σ1/n. Use p-series or comparison there."}
  ],
  example:[
    "Σ (2n + 5)/(n³ − n + 4). Highest powers: n/n³ = 1/n². Limit comparison with b_n = 1/n²: a_n/b_n = (2n³ + 5n²)/(n³ − n + 4) → 2, finite and positive. Σ1/n² converges, so the series **converges**."
  ],
  exercises:[
    {q:"Converge or diverge: Σ 1/√n; Σ 1/n^{1.01}; Σ n^{−3/2}.",a:["p = 1/2 ≤ 1: **diverges**. p = 1.01 > 1: **converges**. p = 3/2 > 1: **converges**."]},
    {q:"Use comparison: Σ 1/(n² + 5).",a:["0 < 1/(n² + 5) < 1/n² and Σ1/n² converges, so it **converges**."]},
    {q:"Use limit comparison: Σ (n² + 1)/(n⁴ + 2n).",a:["Compare with 1/n²: ratio → 1. **Converges**."]},
    {q:"Use the ratio test: Σ n²/2ⁿ.",a:["|a_{n+1}/a_n| = ((n+1)/n)² · 1/2 → 1/2 < 1: **converges**."]},
    {q:"Use the ratio test: Σ n!/10ⁿ.",a:["Ratio = (n + 1)/10 → ∞ > 1: **diverges**."]},
    {q:"Use the root test: Σ (n/(2n + 1))ⁿ.",a:["nth root = n/(2n + 1) → 1/2 < 1: **converges**."]},
    {q:"Why can't the ratio test decide Σ 1/(n² + 1)? What does?",a:["The ratio → 1 (inconclusive). Comparison with Σ1/n² shows it **converges**."]}
  ],
  real:"The cost of an algorithm that does 1 + 1/2 + 1/3 + … units of work grows without bound (like ln n); one doing 1 + 1/4 + 1/9 + … stays bounded. Convergence tests tell you which is which without adding anything up."
},

{ id:"Q5", part:"Sequences and series", title:"Alternating series, absolute vs conditional convergence, power series",
  nutshell:"**Leibniz criterion**: Σ(−1)^{n−1}b_n with b_n ≥ 0 converges if **b_n is decreasing and b_n → 0**. A series is **absolutely convergent** if Σ|a_n| converges (then it converges), and **conditionally convergent** if Σa_n converges but Σ|a_n| does not. A **power series** Σc_n(x − a)ⁿ converges for |x − a| < R (**radius of convergence**) and diverges for |x − a| > R; **check the endpoints separately**.",
  explain:[
    {h:"Alternating series"},
    "Σ(−1)^{n−1}/n = 1 − ½ + ⅓ − …: b_n = 1/n decreases to 0, so it **converges** (to ln 2). But Σ1/n diverges, so it is **conditionally** convergent. Σ(−1)^{n−1}/n² is **absolutely** convergent.",
    "If b_n does not → 0 (e.g. Σ(−1)^{n−1}·1), the series diverges.",
    {h:"Radius of convergence with the ratio test"},
    {ol:["Compute L(x) = lim |a_{n+1}/a_n| (it contains |x − a|).","Solve L(x) < 1 → |x − a| < R.","Test x = a − R and x = a + R by plugging in (they become ordinary series)."]},
    {table:{head:["Series","R","Interval of convergence"],rows:[["Σ xⁿ (geometric)","1","(−1, 1)"],["Σ xⁿ/n","1","[−1, 1) (alternating harmonic at −1, harmonic at 1)"],["Σ xⁿ/n!","∞","all real x (it is eˣ)"],["Σ n! xⁿ","0","only x = 0"],["Σ (x − 2)ⁿ/3ⁿ","3","(−1, 5)"]]}},
    {note:"The ratio test never decides the endpoints (L = 1 there). Plug each endpoint in and use p-series, comparison or the alternating test."}
  ],
  example:[
    "Σ_{n=1}^{∞} (x − 1)ⁿ/(n·2ⁿ). Ratio: |x − 1|/2 · n/(n + 1) → |x − 1|/2 < 1 ⇔ |x − 1| < 2, so **R = 2**, open interval (−1, 3). x = 3: Σ1/n diverges. x = −1: Σ(−1)ⁿ/n converges (Leibniz). Interval: **[−1, 3)**."
  ],
  exercises:[
    {q:"Does Σ (−1)^{n−1}/√n converge? Absolutely or conditionally?",a:["b_n = 1/√n decreases to 0: converges (Leibniz). Σ1/√n diverges (p = ½): **conditionally**."]},
    {q:"Does Σ (−1)ⁿ (n + 1)/n converge?",a:["b_n = (n + 1)/n → 1 ≠ 0: **diverges**."]},
    {q:"Classify Σ (−1)ⁿ/n³.",a:["Σ1/n³ converges (p = 3): **absolutely convergent**."]},
    {q:"Find the radius and interval of convergence of Σ xⁿ/(3ⁿ n²).",a:["Ratio → |x|/3 < 1: **R = 3**. At x = ±3: Σ(±1)ⁿ/n², both converge absolutely. Interval **[−3, 3]**."]},
    {q:"Find the radius of convergence of Σ n xⁿ/4ⁿ and test the endpoints.",a:["Ratio → |x|/4: **R = 4**. At x = ±4 the terms are n(±1)ⁿ, which do not → 0: both diverge. Interval **(−4, 4)**."]},
    {q:"Find the interval of convergence of Σ (x + 2)ⁿ/n.",a:["R = 1, centre −2: (−3, −1). x = −1: Σ1/n diverges. x = −3: Σ(−1)ⁿ/n converges. **[−3, −1)**."]}
  ],
  real:"Calculators compute sin, eˣ and ln with power series. The radius of convergence tells the programmer for which inputs the series can be trusted, and why ln(1 + x) needs a trick for large x.",
  visual:[{fn:{f:[{e:"1/(1-x)",c:0},{e:"1+x+x^2+x^3",c:1,dash:1}],x:[-1.5,1.5],y:[-1,6],vlines:[1],cap:"Σxⁿ = 1/(1 − x) only for |x| < 1. The partial sum 1 + x + x² + x³ (dashed) hugs it near 0 and drifts away near the edges."}}]
},

{ id:"F1", part:"Functions", title:"Functions, domain and range, the basic families",
  nutshell:"A **function** f assigns to each input x in its **domain** exactly **one** output f(x); the set of outputs is the **range**. Find the domain by excluding what is forbidden: **division by 0, even roots of negatives, logarithms of non-positive numbers**. The **vertical line test**: a curve is a function's graph iff every vertical line meets it at most once.",
  explain:[
    {h:"Ways to represent a function"},
    "Verbal description, table of values, formula, graph. The slides start with the linear function y = mx + b (slope m = Δy/Δx, intercept b) and move to nonlinear ones.",
    {table:{head:["Family","Example","Domain","Key facts"],rows:[["Polynomial","x³ − 2x + 1","ℝ","continuous everywhere"],["Rational","(x + 1)/(x − 2)","x ≠ 2","vertical asymptote where the bottom is 0"],["Root","√(x − 3)","x ≥ 3","even root needs ≥ 0"],["Exponential","aˣ, eˣ","ℝ","range (0, ∞)"],["Logarithm","ln x","x > 0","inverse of eˣ; ln(ab) = ln a + ln b"],["Trigonometric","sin x, cos x, tan x","tan: x ≠ π/2 + kπ","periodic; |sin x| ≤ 1"]]}},
    {h:"Symmetry"},
    "**Even**: f(−x) = f(x), symmetric about the y-axis (x², cos x). **Odd**: f(−x) = −f(x), symmetric about the origin (x³, sin x). Useful later: ∫_{−a}^{a} odd = 0.",
    {h:"Monotonic"},
    "Increasing on I if x₁ < x₂ ⇒ f(x₁) < f(x₂); decreasing the other way.",
    {note:"Domain trap: for √(x)/(x − 4) you need x ≥ 0 **and** x ≠ 4. Write [0, 4) ∪ (4, ∞)."}
  ],
  example:[
    "Domain of f(x) = ln(5 − x)/√(x + 1). Need 5 − x > 0 (x < 5) and x + 1 > 0 (strict, because it is in the denominator): **(−1, 5)**."
  ],
  exercises:[
    {q:"Find the domain of f(x) = √(4 − x²).",a:["4 − x² ≥ 0 ⇔ −2 ≤ x ≤ 2: **[−2, 2]**. Range: [0, 2]."]},
    {q:"Find the domain of g(x) = (x + 3)/(x² − 5x + 6).",a:["x² − 5x + 6 = (x − 2)(x − 3) ≠ 0: **ℝ \\ {2, 3}**."]},
    {q:"Even, odd or neither: x³ − x; x² + cos x; x + 1; x sin x.",a:["x³ − x: **odd**. x² + cos x: **even**. x + 1: **neither**. x sin x: **even** (odd · odd)."]},
    {q:"Find the range of f(x) = 3 − eˣ.",a:["eˣ takes every value in (0, ∞), so 3 − eˣ takes **(−∞, 3)**."]},
    {q:"Write the line through (1, 2) and (4, 11).",a:["m = (11 − 2)/(4 − 1) = 3; y − 2 = 3(x − 1): **y = 3x − 1**."]}
  ],
  real:"Every function in a program has a domain too: sqrt of a negative or log of zero gives NaN or −Infinity. Checking the domain first is the same habit as validating input.",
  visual:[{fn:{f:["x^2","x^3"],x:[-2,2],y:[-3,4],cap:"x² is even (mirror in the y-axis); x³ is odd (half-turn about the origin)."}}]
},

{ id:"F2", part:"Functions", title:"Transformations, composition and inverse functions",
  nutshell:"**Transformations** of y = f(x): f(x) + c shifts **up**, f(x − c) shifts **right**, c·f(x) stretches vertically, f(cx) compresses horizontally, −f(x) reflects in the x-axis, f(−x) in the y-axis. **Composition** (f ∘ g)(x) = f(g(x)). A function has an **inverse** f⁻¹ iff it is **one-to-one** (horizontal line test); then f⁻¹(f(x)) = x and the graph of f⁻¹ is the **mirror image in y = x**.",
  explain:[
    {table:{head:["Change","Effect on the graph"],rows:[["f(x) + c","up by c (down if c < 0)"],["f(x − c)","**right** by c (the sign feels backwards)"],["c·f(x), c > 1","vertical stretch"],["f(cx), c > 1","horizontal compression by c"],["−f(x)","reflect in the x-axis"],["f(−x)","reflect in the y-axis"],["|f(x)|","negative parts flipped up"]]}},
    {h:"Composition"},
    "f(x) = √x, g(x) = 2 − x: (f ∘ g)(x) = √(2 − x), domain x ≤ 2; (g ∘ f)(x) = 2 − √x, domain x ≥ 0. Composition is **not** commutative.",
    {h:"Finding an inverse"},
    {ol:["Check one-to-one (strictly monotone is enough).","Write y = f(x) and solve for x.","Swap the names: f⁻¹(x) = …","Domain of f⁻¹ = range of f."]},
    "Pairs to know: eˣ ↔ ln x; sin on [−π/2, π/2] ↔ arcsin on [−1, 1]; tan on (−π/2, π/2) ↔ arctan on ℝ; x² on [0, ∞) ↔ √x.",
    {note:"f⁻¹(x) means the inverse function, **not** 1/f(x). (sin⁻¹ x = arcsin x, not 1/sin x.)"}
  ],
  example:[
    "Inverse of f(x) = (2x + 1)/(x − 3). y(x − 3) = 2x + 1 → yx − 2x = 3y + 1 → x = (3y + 1)/(y − 2). So **f⁻¹(x) = (3x + 1)/(x − 2)**, domain x ≠ 2 (= the range of f)."
  ],
  exercises:[
    {q:"Describe how to get y = (x + 2)² − 3 from y = x².",a:["Shift **left 2**, then **down 3**. Vertex at (−2, −3)."]},
    {q:"f(x) = x² + 1, g(x) = 3x − 2. Find (f ∘ g)(x) and (g ∘ f)(1).",a:["f(g(x)) = (3x − 2)² + 1 = **9x² − 12x + 5**. g(f(1)) = g(2) = **4**."]},
    {q:"Find the inverse of f(x) = e^{2x} + 1 and its domain.",a:["y − 1 = e^{2x} → x = ½ ln(y − 1). **f⁻¹(x) = ½ ln(x − 1)**, domain x > 1."]},
    {q:"Is f(x) = x² one-to-one on ℝ? How can you make it invertible?",a:["No: f(−2) = f(2). Restrict to [0, ∞); then f⁻¹(x) = √x."]},
    {q:"Evaluate arcsin(½), arctan(1), arccos(−1).",a:["**π/6, π/4, π**."]}
  ],
  real:"Encryption and decoding, unit conversions (°C ↔ °F) and undo buttons are inverse functions; hashing is deliberately a function with no practical inverse.",
  visual:[{fn:{f:["e^x","ln(x)",{e:"x",dash:1,c:3}],x:[-3,4],y:[-3,4],cap:"eˣ and ln x are mirror images in the line y = x (dashed)."}}]
}
);
