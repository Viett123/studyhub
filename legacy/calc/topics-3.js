/* Calculus: applications of differentiation (Chapter 4) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"A1", part:"Applications of derivatives", title:"Related rates",
  nutshell:"When several quantities change with time and are linked by an equation, **differentiate the equation with respect to t** (chain rule on every variable) and solve for the unknown rate. Plug in the numbers **only after differentiating**.",
  explain:[
    {ol:["Draw a picture; name the variables (all depend on t).","Write the given rates and the wanted rate as derivatives (dr/dt = …, dV/dt = ?).","Write an equation linking the variables (geometry: V = (4/3)πr³, Pythagoras, similar triangles).","Differentiate both sides with respect to t.","Substitute the values at the moment asked, solve."]},
    {table:{head:["Shape","Formula","Differentiated"],rows:[["sphere","V = (4/3)πr³","dV/dt = 4πr² dr/dt"],["circle","A = πr²","dA/dt = 2πr dr/dt"],["cone (r = kh)","V = (1/3)πr²h","use r = kh first, then differentiate"],["ladder","x² + y² = L²","2x dx/dt + 2y dy/dt = 0"]]}},
    {note:"If you substitute a changing quantity (like r = 25) before differentiating, its derivative disappears and the answer becomes 0. Constants (the ladder length) can go in early."}
  ],
  example:[
    "Exercise sheet 42: air is pumped into a spherical balloon so the radius grows at 1/(25π) cm/s. How fast does the volume grow when the diameter is 50 cm? dV/dt = 4πr² dr/dt = 4π(25²)·1/(25π) = 4·25 = **100 cm³/s**."
  ],
  exercises:[
    {q:"A 10 m ladder slides down a wall. The foot moves away at 1 m/s. How fast does the top fall when the foot is 6 m from the wall?",a:["x² + y² = 100; x = 6 → y = 8. 2x x′ + 2y y′ = 0 → y′ = −x x′/y = −6/8 = **−0.75 m/s** (falling at 0.75 m/s)."]},
    {q:"A stone dropped in a pond makes a circular ripple whose radius grows at 0.5 m/s. How fast does the area grow when r = 4 m?",a:["dA/dt = 2πr dr/dt = 2π·4·0.5 = **4π ≈ 12.6 m²/s**."]},
    {q:"Water fills an inverted cone (radius 2 m at the top, height 4 m) at 2 m³/min. How fast does the water level rise when it is 3 m deep?",a:["r/h = 2/4 → r = h/2. V = (1/3)π(h/2)²h = πh³/12. dV/dt = (π/4)h² dh/dt → 2 = (π/4)(9) dh/dt → **dh/dt = 8/(9π) ≈ 0.283 m/min**."]},
    {q:"Two cars leave a crossroads, one north at 60 km/h, one east at 80 km/h. How fast is the distance between them growing after 1 hour?",a:["After 1 h: 60 and 80 km apart from the crossing, distance 100. z z′ = x x′ + y y′ → z′ = (80·80 + 60·60)/100 = **100 km/h**."]}
  ],
  real:"Radar speed checks and drone camera tracking are related-rates problems solved by software in real time: an angle changes, and the distance's rate is computed from it.",
  visual:[{blocks:{w:300,h:170,nodes:[{id:"w",label:"wall\ny = 8, y′ = ?",x:10,y:10,w:90,h:60},{id:"l",label:"ladder L = 10\n(constant)",x:110,y:60,w:100,h:44,hi:1},{id:"f",label:"foot\nx = 6, x′ = 1",x:200,y:118,w:96,h:44}],wires:[["l","w"],["l","f"]],cap:"Ladder problem: x² + y² = 100 links the two moving ends."}}]
},

{ id:"A2", part:"Applications of derivatives", title:"Maxima and minima, the closed interval method, optimisation",
  nutshell:"A **critical number** is c in the domain with **f′(c) = 0 or f′(c) undefined**. **Fermat**: a local extremum at an interior point where f′ exists has f′(c) = 0. **Weierstrass (extreme value) theorem**: a function continuous on a **closed interval [a, b]** has an absolute max and min. **Closed interval method**: evaluate f at the critical numbers in (a, b) **and at a and b**; the largest is the max, the smallest the min.",
  explain:[
    {h:"Closed interval method"},
    {ol:["Find the critical numbers of f in (a, b).","Evaluate f at those numbers.","Evaluate f(a) and f(b).","Compare all values."]},
    "f(x) = x³ + x² − 8x + 5 on [−1, 2]: f′ = 3x² + 2x − 8 = (3x − 4)(x + 2) → c = 4/3 (−2 is outside). f(−1) = 13, f(4/3) = −41/27 ≈ −1.52, f(2) = 1. **Max 13 at x = −1, min −41/27 at x = 4/3.**",
    {h:"Optimisation"},
    {ol:["Name the quantity to maximise or minimise and the variables.","Use the constraint to write it as a function of **one** variable, with its domain.","Find critical numbers; justify max/min (closed interval method, sign of f′, or second derivative).","Answer the question that was asked (the dimensions, not just the value)."]},
    {note:"f′(c) = 0 does not guarantee an extremum: x³ has f′(0) = 0 but no max or min at 0. And forgetting the endpoints is the most common lost point."}
  ],
  example:[
    "Exercise sheet 64: 1200 m² of material makes an open box with a square base. Base x, height h: x² + 4xh = 1200 → h = (1200 − x²)/(4x). V = x²h = (1200x − x³)/4. V′ = (1200 − 3x²)/4 = 0 → x = 20, h = 10. V″ < 0 there, so the maximum volume is **4000 m³**."
  ],
  exercises:[
    {q:"Find the critical numbers of f(x) = x³ + x² − x and classify them.",a:["f′ = 3x² + 2x − 1 = (3x − 1)(x + 1): x = −1 (f′ changes + to −: **local max**, f = 1) and x = 1/3 (− to +: **local min**, f = −5/27)."]},
    {q:"Find the absolute extrema of f(x) = 4 − x² on [−3, 1].",a:["f′ = −2x → c = 0. f(−3) = −5, f(0) = 4, f(1) = 3. **Max 4 at 0, min −5 at −3**."]},
    {q:"Critical numbers of f(x) = x^{2/3}(x + 2)?",a:["f = x^{5/3} + 2x^{2/3}, f′ = (5/3)x^{2/3} + (4/3)x^{−1/3} = (5x + 4)/(3x^{1/3}). **x = −4/5** (f′ = 0) and **x = 0** (f′ undefined)."]},
    {q:"Find the rectangle of area 1000 m² with the smallest perimeter.",a:["P = 2x + 2000/x, P′ = 2 − 2000/x² = 0 → x = √1000 ≈ 31.6. A **square of side √1000 ≈ 31.6 m**."]},
    {q:"Find the point on y = √x closest to (3, 0).",a:["Minimise d² = (x − 3)² + x; derivative 2(x − 3) + 1 = 0 → x = 5/2. Point **(5/2, √(5/2))**."]}
  ],
  real:"Choosing the price that maximises profit, the learning rate that minimises loss, the shape of a can that uses the least metal: all are optimisation with a derivative set to zero.",
  visual:[{fn:{f:["x^3+x^2-8x+5"],x:[-3.2,2.6],y:[-4,20],pts:[[-1,13,"max on [−1, 2]"],[1.333,-1.519,"min"],[2,1],[-2,17,"local max (outside)"]],vlines:[-1,2],cap:"On [−1, 2] the maximum is at the endpoint x = −1, the minimum at the critical number 4/3."}}]
},

{ id:"A3", part:"Applications of derivatives", title:"Rolle's theorem and the Mean Value Theorem",
  nutshell:"**Rolle**: f continuous on [a, b], differentiable on (a, b), **f(a) = f(b)** ⇒ some c ∈ (a, b) has **f′(c) = 0**. **Mean Value Theorem**: f continuous on [a, b], differentiable on (a, b) ⇒ some c ∈ (a, b) has **f′(c) = (f(b) − f(a))/(b − a)**: the tangent is parallel to the secant. Consequence: **f′ = 0 on an interval ⇒ f is constant there**.",
  explain:[
    "Geometric meaning: somewhere the instantaneous rate equals the average rate. If you drive 120 km in 1 hour, at some moment the speedometer showed exactly 120 km/h.",
    {h:"Finding c"},
    "f(x) = x² on [1, 3]: average slope (9 − 1)/2 = 4; f′(c) = 2c = 4 → **c = 2**.",
    {h:"When the hypotheses fail"},
    "f(x) = |x − 1| on [0, 3] (exercise sheet 71): f(3) − f(0) = 2 − 1 = 1, average slope 1/3, but f′ is only ±1. No c works — no contradiction, because f is **not differentiable at 1**.",
    {h:"Using the MVT to prove things"},
    {ul:["**At most one root**: if f′ ≠ 0 everywhere, two roots a < b would give f′(c) = 0 by Rolle. Contradiction.","**Fixed points** (exercise sheet 73): if f′(x) ≠ 1 everywhere, g(x) = f(x) − x has g′ ≠ 0, so at most one fixed point.","**Inequalities**: |sin a − sin b| = |cos c||a − b| ≤ |a − b|."]},
    {note:"\"f′ = 0 ⇒ constant\" needs an interval. f(x) = 1 for x > 0 and −1 for x < 0 has f′ = 0 on its domain but is not constant (exercise sheet 72): its domain has a gap."}
  ],
  example:[
    "Show x³ + 3x + 1 = 0 has exactly one real root. Existence: f(−1) = −3 < 0, f(0) = 1 > 0, IVT. Uniqueness: f′(x) = 3x² + 3 > 0 for all x; two roots would give f′(c) = 0 by Rolle, impossible. **Exactly one.**"
  ],
  exercises:[
    {q:"Find the number c given by the MVT for f(x) = √x on [0, 4].",a:["Average slope (2 − 0)/4 = 1/2; 1/(2√c) = 1/2 → **c = 1**."]},
    {q:"Verify Rolle's theorem for f(x) = x² − 4x + 1 on [0, 4] and find c.",a:["f(0) = f(4) = 1, polynomial so continuous and differentiable. f′ = 2x − 4 = 0 → **c = 2**."]},
    {q:"Use the MVT to show |sin a − sin b| ≤ |a − b|.",a:["sin a − sin b = cos c (a − b) for some c between them; |cos c| ≤ 1."]},
    {q:"f(1) = 10 and f′(x) ≥ 2 for 1 ≤ x ≤ 4. How small can f(4) be?",a:["f(4) − f(1) = f′(c)·3 ≥ 6, so **f(4) ≥ 16**."]}
  ],
  real:"Average-speed cameras on motorways use the MVT: if your average speed between two cameras was above the limit, you must have been above it at some instant.",
  visual:[{fn:{f:["x^2",{e:"4x-3",dash:1,c:3},{e:"4x-4",c:1,dash:1}],x:[0,4],y:[0,10],pts:[[1,1],[3,9],[2,4,"c = 2"]],cap:"MVT for x² on [1, 3]: the tangent at c = 2 is parallel to the secant through (1, 1) and (3, 9)."}}]
},

{ id:"A4", part:"Applications of derivatives", title:"Monotonicity, concavity, derivative tests and curve sketching",
  nutshell:"**f′ > 0 ⇒ increasing, f′ < 0 ⇒ decreasing.** **First derivative test**: f′ changes + → − at c ⇒ local max; − → + ⇒ local min. **f″ > 0 ⇒ concave up, f″ < 0 ⇒ concave down**; an **inflection point** is where concavity changes. **Second derivative test**: f′(c) = 0 and f″(c) < 0 ⇒ local max; f″(c) > 0 ⇒ local min; f″(c) = 0 ⇒ no conclusion.",
  explain:[
    {h:"Curve sketching checklist"},
    {ol:["Domain; intercepts; symmetry (even/odd).","Asymptotes: vertical (where it blows up), horizontal (limits at ±∞).","f′: sign table → intervals of increase/decrease, local max/min.","f″: sign table → concavity, inflection points.","Plot the key points and join them respecting the tables."]},
    {h:"Sign table for f(x) = x⁴ + 4x³"},
    {table:{head:["x","(−∞, −3)","−3","(−3, 0)","0","(0, ∞)"],rows:[["f′ = 4x²(x + 3)","−","0","+","0","+"],["f","↘","min −27","↗","flat, no extremum","↗"]]}},
    "f″ = 12x² + 24x = 12x(x + 2): zero at −2 and 0, sign + − +, so **inflection points at x = −2 (f = −16) and x = 0 (f = 0)**.",
    {note:"f″(c) = 0 does not make an inflection point: x⁴ has f″(0) = 0 and is concave up on both sides (exercise sheet 59). And an inflection point can exist where f″ is undefined: x|x| at 0 (exercise sheet 60)."}
  ],
  example:[
    "Sketch f(x) = x/(x − 1)². Domain x ≠ 1; vertical asymptote x = 1 (f → +∞ from both sides); horizontal asymptote y = 0. f′ = −(x + 1)/(x − 1)³: negative on (−∞, −1), positive on (−1, 1), negative on (1, ∞). **Local min at (−1, −1/4).** f″ = 2(x + 2)/(x − 1)⁴: inflection at **(−2, −2/9)**."
  ],
  exercises:[
    {q:"Find intervals of increase/decrease and local extrema of f(x) = x³ + 6x² + 9x.",a:["f′ = 3(x + 1)(x + 3). Increasing on (−∞, −3) and (−1, ∞), decreasing on (−3, −1). **Local max f(−3) = 0, local min f(−1) = −4**."]},
    {q:"Where is f(x) = x³ + 6x² + 9x concave up? Inflection point?",a:["f″ = 6x + 12: concave up for x > −2, down for x < −2. **Inflection (−2, −2)**."]},
    {q:"Use the second derivative test on f(x) = x⁴ − 2x².",a:["f′ = 4x(x² − 1) = 0 at 0, ±1. f″ = 12x² − 4: f″(0) = −4 → **local max at 0**; f″(±1) = 8 → **local min at ±1** (f = −1)."]},
    {q:"Show g(x) = x|x| has an inflection point at 0 although g″(0) does not exist.",a:["g = x² for x ≥ 0 (concave up), −x² for x < 0 (concave down). Concavity changes at 0, so (0, 0) is an inflection point; g″ jumps from −2 to 2, so g″(0) does not exist."]},
    {q:"Find the asymptotes and local extrema of f(x) = x²/(x² − 9).",a:["Vertical x = ±3, horizontal y = 1. f′ = −18x/(x² − 9)²: positive for x < 0, negative for x > 0 → **local max at (0, 0)**."]}
  ],
  real:"Data-visualisation libraries mark peaks and turning points automatically by looking for sign changes in the numerical first and second derivatives.",
  visual:[{fn:{f:["x^4+4x^3"],x:[-4.5,1.5],y:[-32,12],pts:[[-3,-27,"min"],[-2,-16,"inflection"],[0,0,"inflection, flat"]],cap:"x⁴ + 4x³: one minimum at −3, inflection points at −2 and 0 (a flat point that is not an extremum)."}}],
  tools:["graph"]
},

{ id:"A5", part:"Applications of derivatives", title:"L'Hospital's rule and indeterminate forms",
  nutshell:"If lim f/g gives **0/0 or ∞/∞**, then **lim f/g = lim f′/g′** (if the right side exists). Other indeterminate forms must be rewritten first: **0·∞** → f/(1/g); **∞ − ∞** → common denominator or conjugate; **1^{∞}, 0⁰, ∞⁰** → take ln, find the limit of the log, then exponentiate.",
  explain:[
    {table:{head:["Form","Rewrite","Example","Answer"],rows:[["0/0","use directly","(eˣ − 1)/x → eˣ/1","1"],["∞/∞","use directly","x³/e^{x} → 3x²/eˣ → 6x/eˣ → 6/eˣ","0"],["0·∞","x ln x = ln x/(1/x)","(1/x)/(−1/x²) = −x","0 (x → 0⁺)"],["∞ − ∞","1/sin x − 1/x = (x − sin x)/(x sin x)","apply twice","0"],["1^{∞}","y = (1 + 1/x)ˣ, ln y = x ln(1 + 1/x)","ln y → 1","e"]]}},
    "You may need to apply the rule several times; check the form is still 0/0 or ∞/∞ each time.",
    {note:"L'Hospital is **not** the quotient rule: differentiate top and bottom **separately**. And it only applies to 0/0 or ∞/∞; (x + 1)/x → 1 as x → ∞ is fine, but at x → 0⁺ it is 1/0 → ∞, not a L'Hospital case."}
  ],
  example:[
    "lim_{x→0} (√(1 + x) − 1 − x/2)/x² (exercise sheet 50g). 0/0: derivative ratio (1/(2√(1 + x)) − 1/2)/(2x), still 0/0; again: (−1/(4(1 + x)^{3/2}))/2 → **−1/8**."
  ],
  exercises:[
    {q:"lim_{x→0} (3x − sin x)/x.",a:["0/0: (3 − cos x)/1 → **2**."]},
    {q:"lim_{x→0} (e^{3x} − 1)/x.",a:["3e^{3x}/1 → **3**."]},
    {q:"lim_{x→0} (eˣ − 1 − x)/x².",a:["(eˣ − 1)/(2x) → eˣ/2 → **1/2**."]},
    {q:"lim_{x→π/4} (sin x − cos x)/(x − π/4).",a:["0/0: (cos x + sin x)/1 → √2/2 + √2/2 = **√2**."]},
    {q:"lim_{x→∞} (x − √(x² + x)).",a:["Conjugate: −x/(x + √(x² + x)) → **−1/2**."]},
    {q:"lim_{x→0⁺} x^{x}.",a:["ln y = x ln x → 0 (shown above), so y → e⁰ = **1**."]}
  ],
  real:"Comparing algorithm running times like n log n against n^{1.1} as n → ∞ is an ∞/∞ limit; L'Hospital shows which grows faster.",
  visual:[{fn:{f:["(e^x-1)/x",{e:"1",dash:1,c:3}],x:[-3,3],y:[0,4],pts:[[0,1,"limit 1","open"]],cap:"(eˣ − 1)/x is 0/0 at x = 0; L'Hospital gives the limit 1."}}]
},

{ id:"A6", part:"Applications of derivatives", title:"Newton's method",
  nutshell:"To solve f(x) = 0, start at x₀ and repeat **x_{n+1} = x_n − f(x_n)/f′(x_n)**: follow the tangent line down to the x-axis. Near a simple root it converges very fast (the number of correct digits roughly doubles each step). It **fails** if f′(x_n) = 0, or if the start is poor and the iterates jump away or cycle.",
  explain:[
    "Derivation: the tangent at x_n is y = f(x_n) + f′(x_n)(x − x_n). Set y = 0 and solve for x: x = x_n − f(x_n)/f′(x_n).",
    {table:{head:["n","x_n for x³ + 2x − 4 = 0, x₀ = 1","f(x_n)"],rows:[["0","1","−1"],["1","1 − (−1)/5 = 1.2","0.128"],["2","1.2 − 0.128/6.32 ≈ 1.1797","≈ 0.0006"],["3","≈ 1.17951","≈ 0"]]}},
    {h:"Roots of numbers"},
    "∛30 solves x³ − 30 = 0: x_{n+1} = x_n − (x_n³ − 30)/(3x_n²) = (2x_n + 30/x_n²)/3. From x₀ = 3: 3.11111, 3.10723, 3.10723…",
    {h:"Failures"},
    {ul:["x³ − 3x + 6 = 0 from x₁ = 1: f′(1) = 0, the tangent is horizontal and never meets the axis (exercise sheet 83).","∛x = 0 from any x₀ ≠ 0: x_{n+1} = x_n − 3x_n = −2x_n, the iterates double and swing away (exercise sheet 84)."]},
    {note:"Newton's method can also find **minima**: apply it to f′(x) = 0, so x_{n+1} = x_n − f′(x_n)/f″(x_n)."}
  ],
  example:[
    "Exercise sheet 79: the tangent to y = f(x) at x = 3 is y = 5x − 4. So f(3) = 11, f′(3) = 5, and x₂ = 3 − 11/5 = **0.8**. We cannot find x₃ without knowing f and f′ at 0.8."
  ],
  exercises:[
    {q:"Use Newton's method on x⁵ + 2 = 0 with x₀ = −1 to find x₂ to four decimals.",a:["f′ = 5x⁴. x₁ = −1 − (1)/5 = −1.2. x₂ = −1.2 − (−2.48832 + 2)/(5·2.0736) = −1.2 + 0.48832/10.368 ≈ **−1.1529**."]},
    {q:"Estimate π/2 as a root of cos x = 0 starting from x₀ = 1. Give x₁ and x₂.",a:["x_{n+1} = x_n + cos x_n/sin x_n = x_n + cot x_n. x₁ = 1 + cot 1 ≈ 1.6421; x₂ ≈ 1.6421 + cot 1.6421 ≈ **1.5707**."]},
    {q:"Write Newton's iteration for √a and do two steps for a = 10, x₀ = 3.",a:["f = x² − a: x_{n+1} = (x_n + a/x_n)/2. x₁ = (3 + 10/3)/2 = 3.1667, x₂ = (3.1667 + 3.1579)/2 ≈ **3.16228**."]},
    {q:"Why does Newton's method fail for x³ − 3x + 6 = 0 with x₁ = 1?",a:["f′(1) = 3 − 3 = 0: division by zero, the tangent is horizontal."]}
  ],
  real:"This is how computers calculate square roots and solve the equations inside engineering software; the famous \"fast inverse square root\" trick in old 3D games was one Newton step.",
  visual:[{fn:{f:["x^3+2x-4"],x:[0.6,1.8],y:[-2,5],tangent:[{x:1}],pts:[[1,-1,"x₀ = 1"],[1.2,0,"x₁ = 1.2"],[1.1795,0,"root"]],cap:"Newton's method: the tangent at x₀ = 1 meets the axis at x₁ = 1.2, already close to the root 1.1795."}}],
  tools:["graph"]
}
);
