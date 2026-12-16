/* Calculus: limits and continuity (Chapter 2b) and differentiation (Chapter 3) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"L1", part:"Limits and continuity", title:"The limit of a function and one-sided limits",
  nutshell:"lim_{x→a} f(x) = L means f(x) gets arbitrarily close to L when x is close to a (**x ≠ a**; the value f(a) does not matter). Formally: **for every ε > 0 there is δ > 0 such that 0 < |x − a| < δ ⇒ |f(x) − L| < ε**. The limit exists **iff both one-sided limits exist and are equal**: lim_{x→a⁻} f = lim_{x→a⁺} f = L.",
  explain:[
    {h:"Guessing a limit with a table"},
    "f(x) = (x − 1)/(x² − 1) is undefined at x = 1, but f(0.99) ≈ 0.50251, f(1.001) ≈ 0.49975: the values approach **0.5**. (Algebra confirms: (x − 1)/((x − 1)(x + 1)) = 1/(x + 1) → 1/2.) Tables suggest; algebra proves.",
    {h:"One-sided limits"},
    "Heaviside step H(x) = 0 for x < 0, 1 for x ≥ 0: lim_{x→0⁻} H = 0, lim_{x→0⁺} H = 1, so **lim_{x→0} H does not exist**. Same for x/|x| (−1 and +1).",
    {h:"An ε–δ proof"},
    "lim_{x→−2} (½x + 3) = 2. |f(x) − 2| = |½x + 1| = ½|x + 2|. Want < ε: choose **δ = 2ε**. Then 0 < |x + 2| < δ ⇒ |f(x) − 2| < ε.",
    "For x²→9 as x→3: if |x − 3| < 1 then |x + 3| < 7, so |x² − 9| = |x − 3||x + 3| < 7|x − 3|. Choose **δ = min(1, ε/7)**.",
    {note:"Limits that do not exist: a jump (left ≠ right), blow-up (1/x at 0) and wild oscillation (sin(π/x) at 0)."}
  ],
  example:[
    "g(x) = x + 1 for x < 2, (x − 2)² + 3 for x > 2, g(2) = 0 (exercise sheet 17). Left: 2 + 1 = 3. Right: 0 + 3 = 3. Equal, so **lim_{x→2} g(x) = 3** — even though g(2) = 0. (So g is not continuous at 2.)"
  ],
  exercises:[
    {q:"g(x) = −x for x ≤ −1, 1 − x² for −1 < x < 1, x − 1 for x ≥ 1 (exercise sheet 24). Find lim_{x→1⁺}, lim_{x→1⁻}, lim_{x→1}, and lim_{x→−1}.",a:["At 1: right 1 − 1 = 0, left 1 − 1 = 0, so lim = **0**.","At −1: left −(−1) = 1, right 1 − 1 = 0: different, **does not exist**."]},
    {q:"Find lim_{x→0⁺} (1/x − 1/|x|) and lim_{x→0⁻} (1/x − 1/|x|).",a:["x > 0: |x| = x, expression = 0, limit **0**. x < 0: |x| = −x, expression = 2/x → **−∞**."]},
    {q:"Give δ for lim_{x→1} (4x − 1) = 3 and ε = 0.02.",a:["|4x − 1 − 3| = 4|x − 1| < ε ⇔ |x − 1| < ε/4. δ = ε/4 = **0.005**."]},
    {q:"Why does lim_{x→0} sin(π/x) not exist?",a:["As x → 0, π/x runs through every multiple of π/2 infinitely often, so sin(π/x) keeps hitting 1 and −1 near 0: it never settles on one value."]}
  ],
  real:"\"What happens as the time step goes to zero?\" is how physics engines and numerical solvers are analysed: the limit is the exact answer the computer approximates.",
  visual:[{fn:{f:[{e:"(x-1)/(x^2-1)"}],x:[-0.5,3],y:[0,1.4],pts:[[1,0.5,"hole: f(1) undefined","open"]],cap:"(x − 1)/(x² − 1) has a hole at x = 1, but the limit there is 1/2."}}],
  tools:["limit","graph"]
},

{ id:"L2", part:"Limits and continuity", title:"Computing limits: laws, algebra tricks, sin x / x, squeeze",
  nutshell:"Try **direct substitution** first (it works for polynomials, rational functions where the bottom ≠ 0, roots, trig, exp, log inside their domains). If you get **0/0**, simplify: **factor and cancel**, **multiply by the conjugate**, combine fractions, or use **lim_{x→0} sin x / x = 1**. If f is trapped between two functions with the same limit, use the **squeeze theorem**.",
  explain:[
    {h:"Limit laws"},
    "If lim f = A and lim g = B: lim(f ± g) = A ± B, lim cf = cA, lim fg = AB, lim f/g = A/B (B ≠ 0), lim fⁿ = Aⁿ, lim ⁿ√f = ⁿ√A.",
    {table:{head:["0/0 type","Trick","Example"],rows:[["polynomials","factor, cancel","(x² + x − 12)/(x − 3) = x + 4 → **7** at x = 3"],["roots","conjugate","(√(1 + h) − 1)/h = 1/(√(1 + h) + 1) → **1/2**"],["fractions in fractions","common denominator","(1/(2 + x) − 1/2)/x = −1/(2(2 + x)) → **−1/4**"],["trig","sin u / u → 1","sin 4x / x = 4 · sin 4x/(4x) → **4**"]]}},
    {h:"Useful trig limits"},
    {ul:["lim sin x / x = 1, so lim sin(ax)/(bx) = a/b and lim sin ax / sin bx = a/b.","lim (1 − cos x)/x = 0 and lim (1 − cos x)/x² = 1/2.","lim tan x / x = 1."]},
    {h:"Squeeze and the zero-limit theorem"},
    "x² cos(20πx): −x² ≤ x² cos(20πx) ≤ x², both → 0, so the limit is **0**. In short: **(something → 0) × (something bounded) → 0**.",
    {note:"\"Plugging in gives 0/0\" is not an answer and not \"undefined\": it means \"simplify first\". c/0 with c ≠ 0 means look at one-sided limits (±∞)."}
  ],
  example:[
    "lim_{x→0} x / (√(1 + 3x) − 1). Multiply by the conjugate: x(√(1 + 3x) + 1)/((1 + 3x) − 1) = (√(1 + 3x) + 1)/3 → **2/3**."
  ],
  exercises:[
    {q:"lim_{x→3} (x² − 9)/(√(x² + 7) − 4) (exercise sheet 20h).",a:["Conjugate: (x² − 9)(√(x² + 7) + 4)/(x² + 7 − 16) = √(x² + 7) + 4 → 4 + 4 = **8**."]},
    {q:"lim_{x→−1} (x² − x − 2)/(x³ + 1).",a:["Factor: (x + 1)(x − 2)/((x + 1)(x² − x + 1)) = (x − 2)/(x² − x + 1) → −3/3 = **−1**."]},
    {q:"lim_{x→0} sin 3x / sin 5x and lim_{x→0} x cot x.",a:["**3/5**. x cot x = (x/sin x)·cos x → 1 · 1 = **1**."]},
    {q:"lim_{x→0} (1 − cos x)/(x sin x).",a:["Multiply by (1 + cos x): sin²x/(x sin x (1 + cos x)) = (sin x / x)/(1 + cos x) → **1/2**."]},
    {q:"lim_{x→0} √(x³ + x²) · sin(π/x).",a:["0 ≤ |…| ≤ √(x³ + x²) → 0 (squeeze): **0**."]},
    {q:"lim_{t→0} (1/t − 1/(t² + t)).",a:["= (t + 1 − 1)/(t(t + 1)) = 1/(t + 1) → **1**."]}
  ],
  real:"The derivative itself is a 0/0 limit, (f(x + h) − f(x))/h as h → 0, so every trick here is used again in the next chapter.",
  visual:[{fn:{f:[{e:"sin(x)/x"},{e:"1",dash:1,c:3}],x:[-10,10],y:[-0.4,1.2],pts:[[0,1,"(0, 1) missing","open"]],cap:"sin x / x approaches 1 as x → 0 even though it is undefined at 0."}}]
},

{ id:"L3", part:"Limits and continuity", title:"Infinite limits, limits at infinity and asymptotes",
  nutshell:"**lim_{x→a} f(x) = ±∞** (infinite limit) gives a **vertical asymptote** x = a. **lim_{x→±∞} f(x) = L** (limit at infinity) gives a **horizontal asymptote** y = L. For rational functions at ±∞, **compare degrees**: top < bottom → 0; equal → ratio of leading coefficients; top > bottom → ±∞ (no horizontal asymptote).",
  explain:[
    {h:"Vertical asymptotes"},
    "Look where the denominator is 0 **and** the numerator is not (after cancelling). (x² − 3x + 2)/(x³ − 4x) = (x − 1)(x − 2)/(x(x − 2)(x + 2)): x = 2 cancels (a hole), so the vertical asymptotes are **x = 0 and x = −2**.",
    "Sign of the blow-up: 1/(x − 3) → +∞ as x → 3⁺ and −∞ as x → 3⁻.",
    {h:"Limits at infinity"},
    {table:{head:["Function","x → ∞"],rows:[["(3x² + 1)/(2x² − x)","3/2"],["(x + 3)/(x² + 2)","0"],["(x² − 3)/(2x − 4)","∞ (slant asymptote y = x/2 + 1)"],["eˣ, ln x, xⁿ","→ ∞ (eˣ fastest, ln x slowest)"],["e^{−x}, 1/x","→ 0"],["arctan x","→ π/2 (and −π/2 as x → −∞)"]]}},
    {h:"∞ − ∞ with roots: conjugate"},
    "√(9x² + x) − 3x = x/(√(9x² + x) + 3x) = 1/(√(9 + 1/x) + 3) → **1/6** as x → ∞.",
    {note:"With √(x²) at −∞, remember √(x²) = |x| = −x. (√(4x² + 1))/x → 2 as x → +∞ but → −2 as x → −∞."}
  ],
  example:[
    "Asymptotes of f(x) = (2x² − 1)/(x² − 4). Horizontal: degrees equal, y = 2/1 = **2**. Vertical: x² − 4 = 0 at x = ±2, numerator 7 ≠ 0 there: **x = 2 and x = −2**."
  ],
  exercises:[
    {q:"Find all asymptotes of f(x) = (x + 3)/(x + 2).",a:["Vertical **x = −2**; horizontal **y = 1** (both directions)."]},
    {q:"lim_{x→∞} (5x³ − x)/(2x³ + 7x²) and lim_{x→−∞} (x² + 1)/(x − 4).",a:["**5/2**. Second: degree 2 over 1, ~ x → **−∞**."]},
    {q:"lim_{x→∞} (√(x² + x) − x).",a:["Conjugate: x/(√(x² + x) + x) = 1/(√(1 + 1/x) + 1) → **1/2**."]},
    {q:"True or false: if f is not defined at x = a, then x = a is a vertical asymptote (exercise sheet 26a).",a:["**False**. (x² − 1)/(x − 1) is undefined at 1 but has a hole there, limit 2, no asymptote."]},
    {q:"Can a function have three different horizontal asymptotes?",a:["**No**: there are only two directions, x → +∞ and x → −∞, so at most two. (It can have any number of vertical ones.)"]}
  ],
  real:"Response time of a server as the load approaches capacity, x/(1 − x), shoots to infinity at x = 1: that vertical asymptote is why systems are kept well below full load.",
  visual:[{fn:{f:[{e:"(2x^2-1)/(x^2-4)"}],x:[-6,6],y:[-6,8],vlines:[-2,2],hlines:[2],cap:"(2x² − 1)/(x² − 4): vertical asymptotes x = ±2, horizontal asymptote y = 2."}}],
  tools:["graph"]
},

{ id:"L4", part:"Limits and continuity", title:"Continuity and types of discontinuity",
  nutshell:"f is **continuous at a** if three things hold: **f(a) is defined, lim_{x→a} f(x) exists, and they are equal**. Discontinuities are **removable** (the limit exists but ≠ f(a) or f(a) undefined), **jump** (one-sided limits differ) or **infinite** (a vertical asymptote). Sums, products, quotients (bottom ≠ 0) and **compositions** of continuous functions are continuous.",
  explain:[
    {table:{head:["Type","What fails","Example at x = 1"],rows:[["Removable","limit exists, f(1) missing or wrong","(x² − 1)/(x − 1)"],["Jump","left limit ≠ right limit","1 − x² for x < 1 and 1/x for x ≥ 1: left limit 0, right limit 1"],["Infinite","limit is ±∞","1/(x − 1)²"]]}},
    "A removable discontinuity can be **fixed** by defining (or redefining) f(a) = lim f. (x² − 2x − 8)/(x + 2) = x − 4 for x ≠ −2, so g(x) = x − 4 removes the hole at −2.",
    {h:"Continuity on an interval"},
    "Continuous on (a, b) means at every point; on [a, b] also requires one-sided continuity at the ends. Polynomials, eˣ, sin, cos: continuous on ℝ. Rational functions, tan, ln, roots: continuous on their domains.",
    {h:"Making a piecewise function continuous"},
    "Set the two pieces equal at the break point (left limit = right limit = value).",
    {note:"Being defined everywhere is not enough: the sign function is defined at 0 but jumps there."}
  ],
  example:[
    "Find c so g(x) = x² − c² (x < 4), cx + 20 (x ≥ 4) is continuous on ℝ (exercise sheet 30). At 4: 16 − c² = 4c + 20 → c² + 4c + 4 = 0 → (c + 2)² = 0 → **c = −2**."
  ],
  exercises:[
    {q:"Classify the discontinuity at a: (a) (x³ + 64)/(x + 4), a = −4; (b) (x − 7)/|x − 7|, a = 7.",a:["(a) x³ + 64 = (x + 4)(x² − 4x + 16): limit 48, **removable**; fix with g(−4) = 48.","(b) left −1, right +1: **jump** (not removable)."]},
    {q:"f(x) = (3 − √(9 − x))/x (exercise sheet 31d). What happens at x = 9 and at x = 0?",a:["At x = 9: (3 − 0)/9 = 1/3, defined, but √(9 − x) only exists for x ≤ 9, so only the left limit exists; it equals 1/3. f is **continuous from the left** at 9 (the endpoint of its domain). The interesting point is a = 0: conjugate gives 1/(3 + √(9 − x)) → 1/6, a **removable** discontinuity."]},
    {q:"Find k so that f(x) = kx² for x ≤ 2 and 2x + k for x > 2 is continuous.",a:["4k = 4 + k → **k = 4/3**."]},
    {q:"True or false: if f and g are continuous at a, then f ∘ g is continuous at a.",a:["**False** as stated: you need g continuous at a **and f continuous at g(a)**. With that correction it is true."]}
  ],
  real:"Continuity is what lets a thermostat or a game physics step assume small input changes give small output changes; a jump discontinuity is a glitch the code must handle explicitly.",
  visual:[{fn:{f:[{e:"x+1"}],x:[-1,4],y:[0,5],pts:[[2,3,"limit 3","open"],[2,1,"g(2) = 1"]],cap:"Removable discontinuity: the limit at 2 is 3 but the value g(2) is 1."}}]
},

{ id:"L5", part:"Limits and continuity", title:"The Intermediate Value Theorem: proving a root exists",
  nutshell:"**IVT**: if f is **continuous on [a, b]** and N is any number between f(a) and f(b), then there is a c in (a, b) with **f(c) = N**. Main use: if f(a) and f(b) have **opposite signs**, f has a **root** in (a, b). Halving the interval repeatedly (**bisection**) narrows it down.",
  explain:[
    {h:"How to write the proof"},
    {ol:["Move everything to one side: f(x) = 0.","State that f is continuous on [a, b] (and why: polynomial, sum of continuous functions…).","Compute f(a) and f(b) and show the signs differ.","Conclude by the IVT that some c ∈ (a, b) has f(c) = 0."]},
    "Example: x³ = cos x. Let f(x) = x³ − cos x, continuous on [0, 1]. f(0) = −1 < 0, f(1) = 1 − cos 1 ≈ 0.46 > 0. So there is a root in (0, 1).",
    {h:"Bisection to an interval of length 0.2"},
    "f(0.8) ≈ 0.512 − 0.697 < 0 and f(1) > 0, so the root is in **(0.8, 1)**. (f(0.9) ≈ 0.729 − 0.622 > 0 → even (0.8, 0.9).)",
    {note:"Continuity is essential. 1/x is negative at −1 and positive at 1 but has no root: it is not continuous on [−1, 1]."}
  ],
  example:[
    "Is there a number exactly 1 more than its cube? (exercise sheet 34) We need x = x³ + 1, i.e. f(x) = x³ − x + 1 = 0. f is a polynomial, continuous. f(−2) = −5 < 0, f(−1) = 1 > 0. By the IVT there is such a number in **(−2, −1)** (about −1.3247)."
  ],
  exercises:[
    {q:"Show x⁵ − x² + 2x + 3 = 0 has a real root and find an interval of length 1 containing it.",a:["f is a polynomial, continuous. f(−1) = −1 − 1 − 2 + 3 = −1 < 0, f(0) = 3 > 0. Root in **(−1, 0)**."]},
    {q:"Show √(x − 5) = 1/(x + 3) has a solution.",a:["f(x) = √(x − 5) − 1/(x + 3), continuous on [5, 6]. f(5) = −1/8 < 0, f(6) = 1 − 1/9 > 0. Solution in **(5, 6)**."]},
    {q:"f is continuous on [−1, 1], f(−1) = 4, f(1) = 3. Must there be r with |r| < 1 and f(r) = π? (exercise sheet 32e)",a:["**Yes**: π ≈ 3.14 lies between 3 and 4, so the IVT gives r ∈ (−1, 1) with f(r) = π."]},
    {q:"Show the equation x² + 10 sin x = 1000 has a solution between 30 and 32.",a:["f(x) = x² + 10 sin x − 1000 is continuous. f(31) ≈ 961 + 10 sin 31 − 1000 ≈ 961 − 4.0 − 1000 < 0; f(32) ≈ 1024 + 5.5 − 1000 > 0. Root in **(31, 32)**."]}
  ],
  real:"Bisection is still used in software (for example git bisect finds the commit that broke a test by halving the range); its correctness argument is the IVT.",
  visual:[{fn:{f:["x^3-cos(x)"],x:[-0.5,1.5],y:[-1.5,2],pts:[[0,-1,"f(0) < 0"],[1,0.46,"f(1) > 0"],[0.8655,0,"root"]],cap:"f(x) = x³ − cos x changes sign on [0, 1], so it crosses zero (near 0.866)."}}]
},

{ id:"D1", part:"Derivatives", title:"Tangents, velocity and the definition of the derivative",
  nutshell:"The **derivative** of f at a is the slope of the tangent line: **f′(a) = lim_{h→0} (f(a + h) − f(a))/h** (equivalently lim_{x→a} (f(x) − f(a))/(x − a)). It is the **instantaneous rate of change** (velocity if f is position). Tangent line: **y = f(a) + f′(a)(x − a)**. **Differentiable ⇒ continuous**, but not the other way (|x| at 0).",
  explain:[
    {h:"From secants to the tangent"},
    "Average rate of change over [a, a + h] = slope of the secant = (f(a + h) − f(a))/h. Let h → 0 and the secant turns into the tangent.",
    {h:"Using the definition"},
    "f(x) = x² − x: (f(x + h) − f(x))/h = ((x + h)² − (x + h) − x² + x)/h = (2xh + h² − h)/h = 2x + h − 1 → **f′(x) = 2x − 1**.",
    "f(x) = 1/x: (1/(x + h) − 1/x)/h = −1/(x(x + h)) → **−1/x²**.",
    "f(x) = √x: multiply by the conjugate → 1/(√(x + h) + √x) → **1/(2√x)**.",
    {h:"Where derivatives fail to exist"},
    {ul:["a **corner**: |x| at 0 (left slope −1, right slope 1);","a **vertical tangent**: x^{1/3} at 0 (the quotient h^{1/3}/h → ∞);","a **discontinuity**;","x sin(1/x) at 0 (quotient sin(1/h) has no limit), while x² sin(1/x) **is** differentiable at 0 with derivative 0."]},
    {note:"In the definition the h stays until after you cancel it. Plugging h = 0 too early gives 0/0."}
  ],
  example:[
    "A particle has position s(t) = t³ − 12t² + 36t (exercise sheet 40). Velocity v(t) = s′(t) = 3t² − 24t + 36. After 3 s: v(3) = 27 − 72 + 36 = **−9 m/s** (moving backwards). At rest when 3(t − 2)(t − 6) = 0: **t = 2 s and t = 6 s**."
  ],
  exercises:[
    {q:"Use the definition to find f′(x) for f(x) = x³ − 3x + 5.",a:["(f(x + h) − f(x))/h = 3x² + 3xh + h² − 3 → **3x² − 3**."]},
    {q:"Use the definition to decide if f(x) = x^{2/3} is differentiable at 0.",a:["(h^{2/3} − 0)/h = h^{−1/3} → ±∞ (different signs from each side): **not differentiable** (a cusp)."]},
    {q:"Is f(x) = x² sin(1/x) (f(0) = 0) differentiable at 0?",a:["(h² sin(1/h))/h = h sin(1/h) → 0 by squeeze. **Yes, f′(0) = 0**."]},
    {q:"Find the tangent line to y = x³ + 3x² + x + 3 at x = −1, and the x-values with a horizontal tangent.",a:["y′ = 3x² + 6x + 1; y′(−1) = −2, y(−1) = 4: **y = 4 − 2(x + 1) = −2x + 2**.","Horizontal: 3x² + 6x + 1 = 0 → **x = −1 ± √6/3** (≈ −0.18 and −1.82)."]},
    {q:"The area of a circle is A = πr². How fast does A change with r when r = 10 m?",a:["A′(r) = 2πr = **20π ≈ 62.8 m² per metre**."]}
  ],
  real:"A car's speedometer shows the derivative of the odometer reading; a phone's step counter estimates speed the same way, from small differences in position over small times.",
  visual:[{fn:{f:["x^2/2"],x:[-1,4],y:[-1,6],tangent:[{x:2}],pts:[[2,2,"(2, 2), slope 2"]],cap:"The tangent to y = x²/2 at x = 2 has slope f′(2) = 2."}}],
  tools:["graph"]
},

{ id:"D2", part:"Derivatives", title:"Differentiation rules and the table of derivatives",
  nutshell:"**Power** (xⁿ)′ = nxⁿ⁻¹; **sum** and **constant multiple** rules; **product** (fg)′ = f′g + fg′; **quotient** (f/g)′ = (f′g − fg′)/g². Learn the table: (eˣ)′ = eˣ, (ln x)′ = 1/x, (sin x)′ = cos x, (cos x)′ = −sin x, (tan x)′ = sec²x, (aˣ)′ = aˣ ln a, (arctan x)′ = 1/(1 + x²), (arcsin x)′ = 1/√(1 − x²).",
  explain:[
    {table:{head:["f(x)","f′(x)","f(x)","f′(x)"],rows:[["c","0","sin x","cos x"],["xⁿ","nxⁿ⁻¹","cos x","−sin x"],["√x","1/(2√x)","tan x","sec²x = 1 + tan²x"],["1/x","−1/x²","cot x","−csc²x"],["eˣ","eˣ","arcsin x","1/√(1 − x²)"],["aˣ","aˣ ln a","arccos x","−1/√(1 − x²)"],["ln x","1/x","arctan x","1/(1 + x²)"],["log_a x","1/(x ln a)","arccot x","−1/(1 + x²)"]]}},
    {h:"Product and quotient"},
    "(x² sin x)′ = 2x sin x + x² cos x. ((x + 1)/(x² + 1))′ = ((x² + 1) − (x + 1)·2x)/(x² + 1)² = (1 − 2x − x²)/(x² + 1)².",
    "Memory hook for the quotient rule: \"low d-high minus high d-low, over the square of what's below\".",
    {note:"(fg)′ is **not** f′g′. And rewrite before differentiating when it helps: (t√t + √t)/t² = t^{−1/2} + t^{−3/2} is easier than the quotient rule."}
  ],
  example:[
    "y = eˣ(x² − 3x). Product rule: y′ = eˣ(x² − 3x) + eˣ(2x − 3) = **eˣ(x² − x − 3)**."
  ],
  exercises:[
    {q:"Differentiate y = 4x⁵ − 3/x² + 2√x.",a:["y = 4x⁵ − 3x⁻² + 2x^{1/2}: **y′ = 20x⁴ + 6x⁻³ + x^{−1/2}**."]},
    {q:"Differentiate y = x³ ln x.",a:["**y′ = 3x² ln x + x²**."]},
    {q:"Differentiate y = (2x − 1)/(x + 3).",a:["(2(x + 3) − (2x − 1))/(x + 3)² = **7/(x + 3)²**."]},
    {q:"Differentiate y = tan x / x.",a:["**y′ = (x sec²x − tan x)/x²**."]},
    {q:"Derive (tan x)′ from the quotient rule.",a:["(sin x/cos x)′ = (cos²x + sin²x)/cos²x = 1/cos²x = **sec²x**."]}
  ],
  real:"Automatic differentiation in machine-learning libraries applies exactly these rules mechanically to millions of operations to get gradients.",
  visual:[{fn:{f:["sin(x)",{e:"cos(x)",dash:1}],x:[-3.2,6.4],y:[-1.5,1.5],cap:"cos x (dashed) is the slope of sin x: zero at the peaks and troughs of sin x, largest where sin x crosses zero."}}]
},

{ id:"D3", part:"Derivatives", title:"The chain rule and logarithmic differentiation",
  nutshell:"**Chain rule**: if y = f(g(x)) then **y′ = f′(g(x)) · g′(x)** (dy/dx = dy/du · du/dx). Differentiate the outside, keep the inside, multiply by the derivative of the inside. **Logarithmic differentiation**: for products, quotients and powers like x^{x}, take ln of both sides first, differentiate, then multiply by y.",
  explain:[
    {table:{head:["Function","Outside · inside′","Derivative"],rows:[["√(3x + 2)","½(3x + 2)^{−1/2} · 3","3/(2√(3x + 2))"],["sin(2x + 5)","cos(2x + 5) · 2","2cos(2x + 5)"],["(x³ − 1)^{100}","100(x³ − 1)^{99} · 3x²","300x²(x³ − 1)^{99}"],["e^{x²}","e^{x²} · 2x","2x e^{x²}"],["ln(cos x)","(1/cos x) · (−sin x)","−tan x"]]}},
    "Nested chains peel one layer at a time: (sin(tan(cos x)))′ = cos(tan(cos x)) · sec²(cos x) · (−sin x).",
    {h:"Chain rule from tables and graphs"},
    "h(x) = f(g(x)) ⇒ h′(1) = f′(g(1)) · g′(1). Read g(1) first, then f′ **at that value**.",
    {h:"Logarithmic differentiation"},
    "y = x^{x} (x > 0): ln y = x ln x → y′/y = ln x + 1 → **y′ = x^{x}(ln x + 1)**. Neither the power rule nor the exponential rule applies directly.",
    {note:"The classic slip: (sin 3x)′ = cos 3x, forgetting the ×3. Always ask \"what is inside?\""}
  ],
  example:[
    "Exercise sheet 46: x = 1: f(1) = 3, g(1) = 2, f′(1) = 4, g′(1) = 6; x = 2: f(2) = 1, g(2) = 8, f′(2) = 5, g′(2) = 7. h(x) = f(g(x)): h′(1) = f′(g(1))·g′(1) = f′(2)·6 = 5·6 = **30**."
  ],
  exercises:[
    {q:"Differentiate y = 1/(t⁴ + 1)³.",a:["y = (t⁴ + 1)⁻³: **y′ = −12t³/(t⁴ + 1)⁴**."]},
    {q:"Differentiate y = ⁴√(1 + 2x + x³).",a:["**y′ = (2 + 3x²)/(4(1 + 2x + x³)^{3/4})**."]},
    {q:"h(x) = √(4 + 3g(x)), g(1) = 7, g′(1) = 4. Find h′(1).",a:["h′ = 3g′/(2√(4 + 3g)). h′(1) = 12/(2·5) = **6/5**."]},
    {q:"r(x) = f(g(h(x))), h(1) = 2, g(2) = 3, h′(1) = 4, g′(2) = 5, f′(3) = 6. Find r′(1).",a:["r′(1) = f′(3)·g′(2)·h′(1) = 6·5·4 = **120**."]},
    {q:"Use logarithmic differentiation on y = (x² + 1)(x + 3)^{1/2}/(x − 1).",a:["ln y = ln(x² + 1) + ½ln(x + 3) − ln(x − 1). **y′ = y[2x/(x² + 1) + 1/(2(x + 3)) − 1/(x − 1)]**."]},
    {q:"Find the tangent to y = sin x + sin²x at (0, 0).",a:["y′ = cos x + 2 sin x cos x; y′(0) = 1: **y = x**."]}
  ],
  real:"Backpropagation in neural networks (Introduction to CS, Week 7–8) is the chain rule applied layer after layer.",
  visual:[{fn:{f:["sin(2x)",{e:"2cos(2x)",dash:1}],x:[-3.2,3.2],y:[-2.4,2.4],cap:"sin 2x and its derivative 2cos 2x (dashed): the inner factor 2 doubles every slope."}}]
},

{ id:"D4", part:"Derivatives", title:"Implicit differentiation and derivatives of inverse functions",
  nutshell:"**Implicit differentiation**: when y is tied to x by an equation, differentiate both sides with respect to x, treating y as a function of x (so (y²)′ = 2y·y′), then solve for y′. **Inverse functions**: (f⁻¹)′(b) = **1/f′(a)** where b = f(a). This gives (ln x)′ = 1/x, (arcsin x)′ = 1/√(1 − x²), (arctan x)′ = 1/(1 + x²).",
  explain:[
    {h:"Folium of Descartes x³ + y³ = 6xy"},
    "Differentiate: 3x² + 3y²y′ = 6y + 6xy′ → y′(y² − 2x) = 2y − x² → **y′ = (2y − x²)/(y² − 2x)**. At (3, 3): y′ = (6 − 9)/(9 − 6) = −1, tangent **x + y = 6**. Horizontal tangent: 2y = x², with the curve → x = 2^{4/3}, y = 2^{5/3} ≈ (2.52, 3.17).",
    {h:"Inverse function rule"},
    "y = arctan x ⇔ tan y = x. Differentiate: sec²y · y′ = 1 → y′ = 1/sec²y = 1/(1 + tan²y) = **1/(1 + x²)**.",
    "Numeric version: f(x) = x³ + x, f(1) = 2, f′(1) = 4, so (f⁻¹)′(2) = **1/4**.",
    {h:"Parametric curves (exercise sheet 51–52)"},
    "x = x(t), y = y(t): **dy/dx = (dy/dt)/(dx/dt)**. x = 2t + 3, y = t² − 1: dy/dx = 2t/2 = t, so at t = 6 it is **6**.",
    {note:"Every term with y gets a factor y′ from the chain rule; terms like xy need the product rule: (xy)′ = y + xy′."}
  ],
  example:[
    "x³ + x²y + 4y² = 6. Differentiate: 3x² + 2xy + x²y′ + 8yy′ = 0 → **y′ = −(3x² + 2xy)/(x² + 8y)**."
  ],
  exercises:[
    {q:"Find y′ if x²y + xy² = 3x.",a:["2xy + x²y′ + y² + 2xyy′ = 3 → **y′ = (3 − 2xy − y²)/(x² + 2xy)**."]},
    {q:"Find the slope of x² + y² = 25 at (3, −4).",a:["2x + 2yy′ = 0 → y′ = −x/y = −3/(−4) = **3/4**."]},
    {q:"Derive (arcsin x)′.",a:["sin y = x → cos y · y′ = 1 → y′ = 1/cos y = 1/√(1 − sin²y) = **1/√(1 − x²)** (cos y ≥ 0 on [−π/2, π/2])."]},
    {q:"f(x) = 2x + eˣ. Find (f⁻¹)′(1).",a:["f(0) = 1, f′(x) = 2 + eˣ, f′(0) = 3: (f⁻¹)′(1) = **1/3**."]},
    {q:"Find the tangent to the ellipse x = a cos t, y = b sin t at t = π/4.",a:["dy/dx = (b cos t)/(−a sin t) = −b/a at π/4; point (a/√2, b/√2). **y − b/√2 = −(b/a)(x − a/√2)**, i.e. bx + ay = √2·ab."]}
  ],
  real:"Graphics engines find surface normals and lighting on shapes given by equations like x² + y² + z² = r² with implicit differentiation, without ever solving for y.",
  visual:[{fn:{f:["sqrt(25-x^2)","-sqrt(25-x^2)"],x:[-7,7],y:[-6,6],tangent:[{i:1,x:3}],pts:[[3,-4,"(3, −4), slope 3/4"]],cap:"The circle x² + y² = 25 is not one function, but implicit differentiation still gives y′ = −x/y at every point."}}]
},

{ id:"D5", part:"Derivatives", title:"Higher derivatives, Taylor polynomials and Maclaurin series",
  nutshell:"f″, f‴, …, f⁽ⁿ⁾ are derivatives of derivatives. **Taylor polynomial** of degree n at a: **Tₙ(x) = Σ_{k=0}^{n} f⁽ᵏ⁾(a)(x − a)ᵏ/k!**. **Taylor's theorem** (Lagrange remainder): f(x) = Tₙ(x) + Rₙ(x), Rₙ(x) = f⁽ⁿ⁺¹⁾(ξ)(x − a)ⁿ⁺¹/(n + 1)! for some ξ between a and x. With a = 0 it is a **Maclaurin** series.",
  explain:[
    {h:"Patterns for f⁽ⁿ⁾"},
    {table:{head:["f(x)","f⁽ⁿ⁾(x)"],rows:[["eˣ","eˣ"],["1/(1 − x)","n!/(1 − x)ⁿ⁺¹"],["ln(1 − x)","−(n − 1)!/(1 − x)ⁿ"],["sin x","sin(x + nπ/2)"],["cos x","cos(x + nπ/2)"],["1/(3 − 2x)","2ⁿ n!/(3 − 2x)ⁿ⁺¹"]]}},
    {h:"Maclaurin series to know by heart"},
    {table:{head:["Function","Series","Valid for"],rows:[["eˣ","1 + x + x²/2! + x³/3! + …","all x"],["sin x","x − x³/3! + x⁵/5! − …","all x"],["cos x","1 − x²/2! + x⁴/4! − …","all x"],["1/(1 − x)","1 + x + x² + x³ + …","|x| < 1"],["1/(1 + x)","1 − x + x² − x³ + …","|x| < 1"],["ln(1 + x)","x − x²/2 + x³/3 − …","−1 < x ≤ 1"],["arctan x","x − x³/3 + x⁵/5 − …","|x| ≤ 1"]]}},
    "Build new series by substitution: e^{−x²} = 1 − x² + x⁴/2! − …; 1/(1 − 3x) = Σ3ⁿxⁿ for |x| < 1/3.",
    {h:"Using series"},
    {ul:["**Sum a series** by recognising it: Σ(−1)ⁿ(π/6)^{2n}/(2n)! = cos(π/6) = √3/2.","**Limits**: (sin x − x + x³/6)/x⁵ → coefficient of x⁵ = 1/120.","**Error bounds**: |Rₙ| ≤ M|x − a|ⁿ⁺¹/(n + 1)! where |f⁽ⁿ⁺¹⁾| ≤ M."]},
    {note:"Do not forget the k! in the denominator, and that Tₙ uses derivatives **at a**, not at x."}
  ],
  example:[
    "T₂ of f(x) = ∛x at a = 8. f(8) = 2, f′(x) = ⅓x^{−2/3} → 1/12, f″(x) = −(2/9)x^{−5/3} → −1/144. T₂(x) = 2 + (x − 8)/12 − (x − 8)²/288. So ∛7 ≈ 2 − 1/12 − 1/288 ≈ **1.91319** (true 1.91293)."
  ],
  exercises:[
    {q:"Find the Maclaurin series of 1/(2 + 5x) and its interval of validity.",a:["1/(2(1 + 5x/2)) = ½Σ(−5x/2)ⁿ = **Σ(−1)ⁿ5ⁿxⁿ/2ⁿ⁺¹**, valid for |x| < 2/5."]},
    {q:"Find the sum Σ_{n=0}^{∞} 3ⁿ/(5ⁿ n!).",a:["Σ(3/5)ⁿ/n! = **e^{3/5}**."]},
    {q:"Use series to find lim_{x→0} (1 − cos x)/(1 + x − eˣ).",a:["Top ≈ x²/2, bottom ≈ −x²/2: limit **−1**."]},
    {q:"Write T₂ of eˣ at 0 and estimate e^{0.1}. How big can the error be?",a:["T₂ = 1 + x + x²/2 → 1.105. R₂ = e^{ξ}x³/6 ≤ e^{0.1}(0.001)/6 ≈ **0.000184** (true value 1.105171)."]},
    {q:"Find f⁽ⁿ⁾(x) for f(x) = 1/(1 − x)².",a:["f = (1 − x)⁻²: f′ = 2(1 − x)⁻³, f″ = 6(1 − x)⁻⁴, … **f⁽ⁿ⁾ = (n + 1)!/(1 − x)ⁿ⁺²**."]}
  ],
  real:"Your calculator and the C library compute sin, exp and log with polynomial approximations of exactly this kind, chosen so the remainder is below the last stored digit.",
  visual:[{fn:{f:["sin(x)",{e:"x",dash:1,c:1},{e:"x-x^3/6",dash:1,c:2},{e:"x-x^3/6+x^5/120",dash:1,c:3}],x:[-4,4],y:[-2,2],cap:"sin x with its Taylor polynomials of degree 1, 3 and 5: each extra term fits further from 0."}}],
  tools:["graph"]
},

{ id:"D6", part:"Derivatives", title:"Linear approximation and differentials",
  nutshell:"Near a, a differentiable function looks like its tangent line: **f(x) ≈ L(x) = f(a) + f′(a)(x − a)** (the **linearisation**). In differential form: **Δy ≈ dy = f′(x) dx**. Pick a = a nearby point where f is easy to compute.",
  explain:[
    {ol:["Choose f and a nice point a close to the target.","Compute f(a) and f′(a).","L(x) = f(a) + f′(a)(x − a); plug in the target."]},
    {table:{head:["Estimate","f, a","Result"],rows:[["(2.0001)⁵","x⁵, a = 2","32 + 80(0.0001) = **32.008**"],["(8.06)^{2/3}","x^{2/3}, a = 8","4 + (1/3)(0.06) = **4.02**"],["sin 5°","sin x, a = 0","5π/180 ≈ **0.0873**"],["√4.1","√x, a = 4","2 + 0.1/4 = **2.025**"]]}},
    "Standard linearisations at 0: (1 + x)ᵏ ≈ 1 + kx, eˣ ≈ 1 + x, ln(1 + x) ≈ x, sin x ≈ x.",
    "Concavity tells the direction of the error: if f″ > 0 (concave up) the tangent lies **below**, so L **underestimates**.",
    {note:"Angles must be in **radians**: sin 5° ≈ 5π/180, not 5."}
  ],
  example:[
    "The radius of a sphere is measured as 10 cm with a possible error of 0.05 cm. V = (4/3)πr³, dV = 4πr² dr = 4π(100)(0.05) = **20π ≈ 62.8 cm³** possible error in the volume (relative error 3·0.5% = 1.5%)."
  ],
  exercises:[
    {q:"Estimate (1.06)⁶ with a linear approximation.",a:["f = x⁶, a = 1: 1 + 6(0.06) = **1.36** (true ≈ 1.4185; the curve is concave up, so L underestimates)."]},
    {q:"Linearise f(x) = 1/(1 + 2x)⁴ at 0 and estimate f(0.0001).",a:["f(0) = 1, f′(x) = −8(1 + 2x)⁻⁵ → −8. L(x) = 1 − 8x; f(0.0001) ≈ **0.9992**."]},
    {q:"Linearise ∛(1 − x) at 0.",a:["(1 − x)^{1/3} ≈ **1 − x/3**."]},
    {q:"Use differentials: the side of a cube grows from 5 to 5.02 cm. Approximate the change in volume.",a:["dV = 3s² ds = 3(25)(0.02) = **1.5 cm³**."]}
  ],
  real:"Physics simulations and robotics controllers linearise nonlinear equations around the current state every frame; that is a tangent-line approximation repeated thousands of times per second.",
  visual:[{fn:{f:["sqrt(x)",{e:"2+(x-4)/4",dash:1,c:1}],x:[0,9],y:[0,3.5],pts:[[4,2,"a = 4"]],cap:"√x and its tangent at 4: near x = 4 the line is an excellent stand-in, √4.1 ≈ 2.025."}}]
}
);
