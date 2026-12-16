/* Calculus: integration (Chapter 5), applications of integration (Chapter 6), exam prep */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"I1", part:"Integration", title:"Antiderivatives, indefinite integrals and initial value problems",
  nutshell:"F is an **antiderivative** of f if **F′ = f**. All antiderivatives differ by a constant: **∫f(x) dx = F(x) + C**. Basic table: ∫xᵅ dx = xᵅ⁺¹/(α + 1) + C (α ≠ −1), **∫1/x dx = ln|x| + C**, ∫eˣ dx = eˣ + C, ∫aˣ dx = aˣ/ln a + C, ∫sin x dx = −cos x + C, ∫cos x dx = sin x + C, ∫sec²x dx = tan x + C, ∫1/(1 + x²) dx = arctan x + C.",
  explain:[
    {table:{head:["f(x)","∫f(x) dx","f(x)","∫f(x) dx"],rows:[["xᵅ (α ≠ −1)","xᵅ⁺¹/(α + 1)","sin x","−cos x"],["1/x","ln|x|","cos x","sin x"],["eˣ","eˣ","sec²x","tan x"],["aˣ","aˣ/ln a","csc²x","−cot x"],["1/(1 + x²)","arctan x","1/√(1 − x²)","arcsin x"],["e^{kx}","e^{kx}/k","sin kx","−cos(kx)/k"]]}},
    "Integrals are linear: ∫(af + bg) = a∫f + b∫g. There is **no** product rule for integrals; rewrite first: ∫(t√t + √t)/t² dt = ∫(t^{−1/2} + t^{−3/2}) dt = 2√t − 2/√t + C.",
    {h:"Initial value problems"},
    "Integrate, then use the given value to find C. With f″ given, integrate twice and use two conditions.",
    "Motion: a(t) → v(t) = ∫a dt + C₁ → s(t) = ∫v dt + C₂, with v(0) and s(0).",
    {note:"Always check by differentiating your answer. And never drop the + C in an indefinite integral."}
  ],
  example:[
    "Exercise sheet 89: a(t) = 6t + 4, v(0) = −6, s(0) = 9. v(t) = 3t² + 4t − 6. s(t) = t³ + 2t² − 6t + 9."
  ],
  exercises:[
    {q:"Find ∫(√x + ∛x) dx.",a:["**(2/3)x^{3/2} + (3/4)x^{4/3} + C**."]},
    {q:"Find all g with g′(x) = 4 sin x + (2x⁵ − √x)/x.",a:["g′ = 4 sin x + 2x⁴ − x^{−1/2}: **g = −4cos x + (2/5)x⁵ − 2√x + C**."]},
    {q:"Find f if f′(x) = x√x and f(1) = 2.",a:["f = (2/5)x^{5/2} + C; f(1) = 2/5 + C = 2 → C = 8/5. **f = (2/5)x^{5/2} + 8/5**."]},
    {q:"Find f if f″(x) = 12x² + 6x − 4, f(0) = 4, f(1) = 1.",a:["f′ = 4x³ + 3x² − 4x + C, f = x⁴ + x³ − 2x² + Cx + D. f(0) = D = 4; f(1) = 1 + 1 − 2 + C + 4 = 1 → C = −3. **f = x⁴ + x³ − 2x² − 3x + 4**."]},
    {q:"Find ∫ sin 2x dx and ∫ cos(x/2) dx.",a:["**−½cos 2x + C** and **2 sin(x/2) + C**."]}
  ],
  real:"A phone's accelerometer measures acceleration; integrating once gives velocity and twice gives position, which is how step counters and dead reckoning work (and why their errors drift: the constants pile up).",
  visual:[{fn:{f:["x^2/2","x^2/2+1","x^2/2-1"],x:[-2.5,2.5],y:[-1.5,4],cap:"All antiderivatives of x: the curves x²/2 + C are vertical shifts of each other, with the same slope at every x."}}]
},

{ id:"I2", part:"Integration", title:"Integration techniques: substitution, by parts, trig integrals, partial fractions",
  nutshell:"**Substitution** (reverse chain rule): if the integrand has g(x) and g′(x), put u = g(x), du = g′(x) dx: ∫f(g(x))g′(x) dx = ∫f(u) du. **By parts** (reverse product rule): **∫u dv = uv − ∫v du**; choose u by **LIATE** (Log, Inverse trig, Algebraic, Trig, Exponential — u is whichever comes first). **Partial fractions** split a rational function into simple pieces.",
  explain:[
    {h:"Substitution"},
    "∫x cos(x²) dx: u = x², du = 2x dx → ½∫cos u du = **½ sin(x²) + C**. ∫ eˣ/(1 + eˣ) dx: u = 1 + eˣ → **ln(1 + eˣ) + C**. ∫ tan x dx = ∫ sin x/cos x dx: u = cos x → **−ln|cos x| + C**.",
    "For definite integrals, **change the limits** to u-values (or go back to x before plugging in).",
    {h:"By parts"},
    {table:{head:["Integral","u","dv","Result"],rows:[["∫x eˣ dx","x","eˣ dx","xeˣ − eˣ + C"],["∫x sin x dx","x","sin x dx","−x cos x + sin x + C"],["∫ln x dx","ln x","dx","x ln x − x + C"],["∫x² eˣ dx","x² (twice)","eˣ dx","eˣ(x² − 2x + 2) + C"],["∫arctan x dx","arctan x","dx","x arctan x − ½ln(1 + x²) + C"]]}},
    "∫eˣ sin x dx: parts twice brings the same integral back; solve the equation: = **½eˣ(sin x − cos x) + C**.",
    {h:"Trig integrals"},
    "sin²x = (1 − cos 2x)/2, cos²x = (1 + cos 2x)/2. ∫sin²x dx = **x/2 − sin(2x)/4 + C**. Odd power of sin or cos: save one factor and substitute.",
    {h:"Partial fractions"},
    "∫ dx/(x² − 1) = ½∫(1/(x − 1) − 1/(x + 1)) dx = **½ ln|(x − 1)/(x + 1)| + C**.",
    {note:"Choosing u = eˣ in ∫xeˣ dx makes it worse (∫x²eˣ/2 appears). If the new integral is harder, swap u and dv."}
  ],
  example:[
    "∫₀¹ x e^{x²} dx. u = x², du = 2x dx, limits 0 → 0, 1 → 1: ½∫₀¹ eᵘ du = **½(e − 1) ≈ 0.859**."
  ],
  exercises:[
    {q:"∫ (2x + 3)⁵ dx.",a:["u = 2x + 3: **(2x + 3)⁶/12 + C**."]},
    {q:"∫ x/(x² + 4) dx.",a:["u = x² + 4: **½ ln(x² + 4) + C**."]},
    {q:"∫ x cos 3x dx.",a:["u = x, dv = cos 3x dx: **(x sin 3x)/3 + (cos 3x)/9 + C**."]},
    {q:"∫₁^{e} x ln x dx.",a:["u = ln x, dv = x dx: [x²ln x/2 − x²/4]₁^{e} = e²/2 − e²/4 + 1/4 = **(e² + 1)/4 ≈ 2.097**."]},
    {q:"∫ dx/(x² + 5x + 6).",a:["1/((x + 2)(x + 3)) = 1/(x + 2) − 1/(x + 3): **ln|(x + 2)/(x + 3)| + C**."]},
    {q:"∫₀^{π} cos²x dx.",a:["∫(1 + cos 2x)/2 = [x/2 + sin 2x/4]₀^{π} = **π/2**."]}
  ],
  real:"Computer algebra systems (and the integral button in WolframAlpha) try exactly this decision list — substitution, parts, partial fractions — before falling back to numerical methods.",
  visual:[{fn:{f:["x*e^(x^2)"],x:[-0.3,1.3],y:[-0.5,4],shade:[{a:0,b:1}],cap:"∫₀¹ x e^{x²} dx = (e − 1)/2 ≈ 0.859, found by the substitution u = x²."}}]
},

{ id:"I3", part:"Integration", title:"The definite integral: Riemann sums, definition, properties",
  nutshell:"Split [a, b] into n pieces of width **Δx = (b − a)/n** and pick sample points x_i*. The **Riemann sum** Σ f(x_i*)Δx approximates the **net area**. The **definite integral** is the limit: **∫_a^b f(x) dx = lim_{n→∞} Σ f(x_i*)Δx** (when it exists, f is **integrable**). Area above the axis counts +, below counts −.",
  explain:[
    {h:"Left, right, midpoint sums"},
    "Right endpoints xᵢ = a + iΔx; left xᵢ₋₁ = a + (i − 1)Δx; midpoints between them. For an **increasing** f, the left sum underestimates and the right sum overestimates (decreasing: the other way).",
    {table:{head:["Sum formula","Value"],rows:[["1 + 2 + … + n","n(n + 1)/2"],["1² + 2² + … + n²","n(n + 1)(2n + 1)/6"],["1³ + … + n³","[n(n + 1)/2]²"]]}},
    "∫₀¹ x² dx with right endpoints: Σ (i/n)²(1/n) = n(n + 1)(2n + 1)/(6n³) → **1/3**.",
    {h:"Properties"},
    {ul:["∫_a^b c dx = c(b − a); ∫_a^a f = 0; ∫_b^a f = −∫_a^b f.","∫_a^b (f ± g) = ∫f ± ∫g; ∫cf = c∫f.","∫_a^c f + ∫_c^b f = ∫_a^b f (split at c).","If f ≤ g on [a, b] then ∫f ≤ ∫g; |∫f| ≤ ∫|f|.","If m ≤ f ≤ M on [a, b]: m(b − a) ≤ ∫_a^b f ≤ M(b − a) (estimating integrals)."]},
    "Area thinking: ∫_{−2}^{2} √(4 − x²) dx is half a circle of radius 2: **2π**. ∫_{−1}^{2}|x| dx = ½ + 2 = **5/2**.",
    {note:"The Dirichlet function (1 on rationals, 0 on irrationals) from the review slides is **not integrable**: every interval contains both, so upper sums are always 1 and lower sums always 0."}
  ],
  example:[
    "Exercise sheet 4.1–2: speeds every 12 s are 30, 28, 25, 22, 24, 27 ft/s. Left endpoints: 12(30 + 28 + 25 + 22 + 24) = **1548 ft**. Right endpoints: 12(28 + 25 + 22 + 24 + 27) = **1512 ft**. Neither is guaranteed to be an upper or lower bound, because the speed is not monotonic."
  ],
  exercises:[
    {q:"∫₁²f = −4, ∫₁⁵f = 6, ∫₁⁵g = 8. Find ∫₂⁵ 3f and ∫₁⁵(4f − g).",a:["∫₂⁵f = 6 − (−4) = 10 → **30**. 4·6 − 8 = **16**."]},
    {q:"Express lim_{n→∞} Σ_{i=1}^{n} (i/n)⁴ (1/n) as an integral and evaluate it.",a:["**∫₀¹ x⁴ dx = 1/5**."]},
    {q:"Compute the right-endpoint sum R₄ for f(x) = x² on [0, 2].",a:["Δx = 0.5, points 0.5, 1, 1.5, 2: 0.5(0.25 + 1 + 2.25 + 4) = **3.75** (exact 8/3 ≈ 2.667; overestimate since f increases)."]},
    {q:"Show √2 ≤ ∫_{−1}^{1} √(1 + x²) dx ≤ 2√2 without evaluating it.",a:["On [−1, 1], 1 ≤ √(1 + x²) ≤ √2, so 2 ≤ ∫ ≤ 2√2. Since 2 ≥ √2, **√2 ≤ ∫ ≤ 2√2** holds (the left bound can even be 2)."]},
    {q:"Evaluate ∫₀¹⁰ |x − 5| dx using areas.",a:["Two triangles of base 5, height 5: 2 · 12.5 = **25**."]}
  ],
  real:"Numerical integration in software is a Riemann sum with a smart choice of points; cloud billing that charges \"per second of use\" is a left-endpoint sum of your usage.",
  visual:[{fn:{f:["x^2"],x:[-0.2,2.3],y:[-0.5,4.5],riemann:{a:0,b:2,n:6,rule:"right"},cap:"Right-endpoint Riemann sum for x² on [0, 2] with 6 rectangles: an overestimate because x² is increasing."}}],
  tools:["graph"]
},

{ id:"I4", part:"Integration", title:"The Fundamental Theorem of Calculus",
  nutshell:"**FTC part 1**: if f is continuous, **g(x) = ∫_a^x f(t) dt** has **g′(x) = f(x)**. With variable limits (Leibniz): d/dx ∫_{a}^{u(x)} f(t) dt = **f(u(x))·u′(x)**. **FTC part 2 (Newton–Leibniz)**: if F′ = f, then **∫_a^b f(x) dx = F(b) − F(a)**. Differentiation and integration undo each other.",
  explain:[
    {h:"Part 2: evaluating integrals"},
    "∫₁³ x² dx = [x³/3]₁³ = 9 − 1/3 = **26/3**. ∫₀^{π} sin x dx = [−cos x]₀^{π} = 1 + 1 = **2**.",
    {h:"Part 1 with variable limits"},
    {table:{head:["Function","Derivative"],rows:[["∫₁^{x} √(1 + t³) dt","√(1 + x³)"],["∫₁^{x²} sin t dt","sin(x²) · 2x"],["∫_{x}^{5} e^{t²} dt","−e^{x²} (flip the limits)"],["∫_{x}^{x³} ln t dt","ln(x³)·3x² − ln x"]]}},
    "**Net change theorem**: ∫_a^b F′(x) dx = F(b) − F(a). The integral of a rate is the total change (∫ velocity = displacement; ∫ |velocity| = distance).",
    {note:"Newton–Leibniz needs f continuous on [a, b]. ∫_{−1}^{1} 1/x² dx is **not** [−1/x]_{−1}^{1} = −2 (a negative area of a positive function!) — 1/x² blows up at 0; this is an improper integral and it diverges."}
  ],
  example:[
    "A particle moves with v(t) = t² − 2t (m/s) for 0 ≤ t ≤ 3. Displacement: ∫₀³(t² − 2t) dt = 9 − 9 = **0 m**. Distance: v < 0 on (0, 2), > 0 on (2, 3): ∫₀²(2t − t²) dt + ∫₂³(t² − 2t) dt = 4/3 + 4/3 = **8/3 m**."
  ],
  exercises:[
    {q:"Evaluate ∫₁⁴ (3√x − 1/x²) dx.",a:["[2x^{3/2} + 1/x]₁⁴ = (16 + 1/4) − (2 + 1) = **13.25**."]},
    {q:"Find d/dx ∫₀^{x} t²cos t dt and d/dx ∫₀^{sin x} √(1 + t²) dt.",a:["**x² cos x** and **√(1 + sin²x) · cos x**."]},
    {q:"Find d/dx ∫_{2x}^{x²} e^{t} dt.",a:["**e^{x²}·2x − e^{2x}·2**."]},
    {q:"Evaluate ∫₀^{π/4} sec²x dx.",a:["[tan x]₀^{π/4} = **1**."]},
    {q:"g(x) = ∫₀^{x} (t² − 4) dt. Where does g have a local minimum?",a:["g′(x) = x² − 4 = 0 at ±2; g′ changes − → + at x = 2: **local min at x = 2**."]}
  ],
  real:"Energy used by a device = ∫ power dt; your phone's battery percentage drop is the net change theorem applied to its power draw.",
  visual:[{fn:{f:["x^2"],x:[-0.5,3.5],y:[-1,10],shade:[{a:1,b:3}],cap:"∫₁³ x² dx = F(3) − F(1) = 9 − 1/3 = 26/3: the shaded area, computed without any rectangles."}}]
},

{ id:"I5", part:"Integration", title:"Approximate integration: midpoint, trapezoidal and Simpson's rules",
  nutshell:"With Δx = (b − a)/n and xᵢ = a + iΔx: **Midpoint** Mₙ = Δx Σ f(x̄ᵢ) (x̄ᵢ = midpoints); **Trapezoidal** Tₙ = (Δx/2)[f(x₀) + 2f(x₁) + … + 2f(xₙ₋₁) + f(xₙ)]; **Simpson** (n **even**) Sₙ = (Δx/3)[f(x₀) + 4f(x₁) + 2f(x₂) + 4f(x₃) + … + 4f(xₙ₋₁) + f(xₙ)]. Simpson is far more accurate for smooth functions.",
  explain:[
    {table:{head:["Rule","Shape used","Error bound (|f″| ≤ K, |f⁽⁴⁾| ≤ K₄)"],rows:[["Midpoint","rectangles at midpoints","K(b − a)³/(24n²)"],["Trapezoidal","trapezoids","K(b − a)³/(12n²)"],["Simpson","parabolas through 3 points","K₄(b − a)⁵/(180n⁴)"]]}},
    "Simpson's coefficients follow the pattern **1, 4, 2, 4, 2, …, 4, 1**. A useful identity: S₂ₘ = (2Mₘ + Tₘ)/3, a weighted average of the midpoint and trapezoidal sums.",
    "Concavity decides the sign of the error: for f concave up, the trapezoid lies above (Tₙ overestimates) and the midpoint below (Mₙ underestimates).",
    {note:"Simpson needs an **even** number of subintervals. With n = 5 you cannot use it."}
  ],
  example:[
    "∫₁² (1/x) dx = ln 2 ≈ 0.693147 with n = 4 (Δx = 0.25, points 1, 1.25, 1.5, 1.75, 2). T₄ = 0.125[1 + 2(0.8 + 0.6667 + 0.5714) + 0.5] ≈ **0.69702**. M₄ = 0.25[1/1.125 + 1/1.375 + 1/1.625 + 1/1.875] ≈ **0.69122**. S₄ = (0.25/3)[1 + 4(0.8) + 2(0.6667) + 4(0.5714) + 0.5] ≈ **0.69325**."
  ],
  exercises:[
    {q:"Use the trapezoidal rule with n = 4 for ∫₀² x² dx. Compare with the exact value.",a:["Δx = 0.5: 0.25[0 + 2(0.25 + 1 + 2.25) + 4] = **2.75**; exact 8/3 ≈ 2.667 (over, x² is concave up)."]},
    {q:"Use Simpson's rule with n = 4 for ∫₀² x² dx.",a:["(0.5/3)[0 + 4(0.25) + 2(1) + 4(2.25) + 4] = (1/6)(16) = **8/3**, exact (Simpson is exact for cubics)."]},
    {q:"Use the midpoint rule with n = 2 for ∫₀^{π} sin x dx.",a:["Δx = π/2, midpoints π/4, 3π/4: (π/2)(√2/2 + √2/2) = **π√2/2 ≈ 2.221** (exact 2)."]},
    {q:"How large must n be so the trapezoidal error for ∫₁² 1/x dx is below 0.0001? (|f″| = 2/x³ ≤ 2.)",a:["2·1³/(12n²) < 0.0001 → n² > 1666.7 → **n ≥ 41**."]}
  ],
  real:"When an integral has no formula (∫e^{−x²} in statistics, or data from sensors), software uses these rules; Simpson-type rules are inside every scientific library.",
  visual:[{fn:{f:["1/x"],x:[0.8,2.2],y:[0,1.3],riemann:{a:1,b:2,n:4,rule:"trap"},cap:"Trapezoidal rule for ∫₁² dx/x with n = 4. The trapezoids sit slightly above the curve (1/x is concave up)."}}],
  tools:["graph"]
},

{ id:"I6", part:"Integration", title:"Improper integrals: Type I and Type II",
  nutshell:"**Type I** (infinite interval): ∫_a^∞ f dx = **lim_{t→∞} ∫_a^t f dx**. **Type II** (f blows up at an endpoint or inside): ∫_a^b f dx = lim_{t→b⁻} ∫_a^t f dx. The integral **converges** if the limit is finite, otherwise **diverges**. Key facts: **∫₁^∞ dx/x^{p} converges iff p > 1**; **∫₀¹ dx/x^{p} converges iff p < 1**.",
  explain:[
    {table:{head:["Integral","Computation","Result"],rows:[["∫₁^∞ dx/x²","lim [−1/x]₁^{t} = 1","converges to 1"],["∫₁^∞ dx/x","lim ln t","diverges"],["∫₀^∞ e^{−x} dx","lim (1 − e^{−t})","1"],["∫₀¹ dx/√x","lim_{t→0⁺} [2√x]_t^1","2"],["∫₀¹ dx/x","lim (−ln t)","diverges"],["∫_{−∞}^{∞} dx/(1 + x²)","split at 0: π/2 + π/2","π"]]}},
    "**Comparison test**: if 0 ≤ f ≤ g, then ∫g convergent ⇒ ∫f convergent, and ∫f divergent ⇒ ∫g divergent. ∫₁^∞ e^{−x²} dx converges because e^{−x²} ≤ e^{−x} for x ≥ 1.",
    "If the trouble point is **inside** [a, b], split there; the whole integral converges only if **both** parts do.",
    {note:"∫_{−∞}^{∞} x dx is **divergent** (each half diverges), even though lim_{t→∞} ∫_{−t}^{t} x dx = 0. Always split and take separate limits."}
  ],
  example:[
    "∫₀^∞ x e^{−x} dx. By parts: ∫₀^{t} xe^{−x} dx = [−xe^{−x} − e^{−x}]₀^{t} = 1 − te^{−t} − e^{−t} → **1** (te^{−t} → 0 by L'Hospital)."
  ],
  exercises:[
    {q:"Evaluate ∫₂^∞ dx/x³.",a:["lim [−1/(2x²)]₂^{t} = 1/8: **converges to 1/8**."]},
    {q:"Does ∫₁^∞ dx/√x converge?",a:["p = 1/2 ≤ 1: **diverges** (2√t → ∞)."]},
    {q:"Evaluate ∫₀³ dx/∛((3 − x)²).",a:["u = 3 − x: ∫₀³ u^{−2/3} du = [3u^{1/3}]₀³ = **3∛3 ≈ 4.327**, converges."]},
    {q:"Evaluate ∫_{−1}^{1} dx/x². Explain why the naive answer is wrong.",a:["Split at 0: ∫₀¹ dx/x² = lim (1/t − 1) = ∞, so it **diverges**. The naive [−1/x] = −2 ignores the blow-up at 0."]},
    {q:"Use comparison: does ∫₁^∞ (1 + sin²x)/x² dx converge?",a:["0 ≤ (1 + sin²x)/x² ≤ 2/x², and ∫2/x² converges: **converges**."]}
  ],
  real:"Probability densities like the normal curve live on (−∞, ∞); \"total probability = 1\" is an improper integral that must converge.",
  visual:[{fn:{f:["1/x^2",{e:"1/x",dash:1,c:1}],x:[0.5,8],y:[0,2],shade:[{a:1,b:8}],cap:"∫₁^∞ dx/x² is finite (1) but ∫₁^∞ dx/x (dashed curve) is infinite, although both curves go to 0."}}]
},

{ id:"G1", part:"Applications of integration", title:"Areas between curves",
  nutshell:"Area between y = f(x) (top) and y = g(x) (bottom) for a ≤ x ≤ b: **A = ∫_a^b [f(x) − g(x)] dx**. Find a and b from the **intersection points**. If the curves cross inside, split and use **∫|f − g|**. Sometimes it is easier to integrate in y: **A = ∫_c^d [right(y) − left(y)] dy**.",
  explain:[
    {ol:["Sketch both curves.","Solve f(x) = g(x) for the intersection points.","On each piece decide which curve is on top (test a point).","Integrate top − bottom over each piece and add."]},
    "Slide example: y = x² and y = 2x − x². Intersections x² = 2x − x² ⇔ 2x(1 − x) = 0: x = 0, 1. Top is 2x − x²: A = ∫₀¹(2x − 2x²) dx = 1 − 2/3 = **1/3**.",
    {h:"Integrating in y"},
    "Region between x = y² and x = y + 2 (right curve y + 2): y² = y + 2 → y = −1, 2. A = ∫_{−1}^{2}(y + 2 − y²) dy = **9/2**. In x it would need two integrals.",
    {note:"A negative answer means you subtracted the wrong way round; an area is never negative."}
  ],
  example:[
    "Area enclosed by y = x³ and y = x. Intersections x = −1, 0, 1. On (0, 1) x is on top; on (−1, 0) x³ is on top. By symmetry A = 2∫₀¹(x − x³) dx = 2(1/2 − 1/4) = **1/2**."
  ],
  exercises:[
    {q:"Find the area between y = x² and y = 4.",a:["x = ±2: ∫_{−2}^{2}(4 − x²) dx = 16 − 16/3 = **32/3**."]},
    {q:"Find the area between y = eˣ and y = x on [0, 1].",a:["∫₀¹(eˣ − x) dx = e − 1 − 1/2 = **e − 3/2 ≈ 1.218**."]},
    {q:"Find the area between y = sin x and y = cos x from 0 to π/2.",a:["They cross at π/4. 2∫₀^{π/4}(cos x − sin x) dx = 2(√2 − 1) ≈ **0.828**."]},
    {q:"Find the area between x = y² and x = 2 − y².",a:["y² = 2 − y² → y = ±1. ∫_{−1}^{1}(2 − 2y²) dy = 4 − 4/3 = **8/3**."]}
  ],
  real:"The gap between two curves — revenue and cost, or a model's prediction and the true signal — integrated over time is the total profit or the total error.",
  visual:[{fn:{f:["2x-x^2","x^2"],x:[-0.5,1.5],y:[-0.5,1.5],shade:[{a:0,b:1,i:0,j:1}],cap:"Region between y = 2x − x² (top) and y = x² (bottom) on [0, 1]: area 1/3."}}],
  tools:["graph"]
},

{ id:"G2", part:"Applications of integration", title:"Volumes: disks, washers and cylindrical shells",
  nutshell:"Rotating a region about an axis: **disk** V = ∫ πR² dx (no hole); **washer** V = ∫ π(R² − r²) dx (outer radius R, inner r); **shells** (axis parallel to the slices): **V = ∫ 2π (radius)(height) dx**. In general V = ∫ A(x) dx where A(x) is the cross-section area.",
  explain:[
    {table:{head:["Method","When","Formula"],rows:[["Disk","slice ⟂ axis, region touches the axis","∫_a^b π[f(x)]² dx"],["Washer","slice ⟂ axis, gap to the axis","∫_a^b π([R(x)]² − [r(x)]²) dx"],["Shell","slice ∥ axis","∫_a^b 2πx·h(x) dx (about the y-axis)"]]}},
    "Sphere check: rotate y = √(r² − x²) about the x-axis: ∫_{−r}^{r} π(r² − x²) dx = **(4/3)πr³**.",
    "Rotating about a line other than an axis: measure radii from that line. About y = −1: R = f(x) + 1.",
    {note:"Washer: π(R² − r²), **not** π(R − r)². Square each radius first."}
  ],
  example:[
    "Rotate the region between y = x and y = x² about the x-axis. Outer R = x, inner r = x², 0 ≤ x ≤ 1: V = π∫₀¹(x² − x⁴) dx = π(1/3 − 1/5) = **2π/15**. About the y-axis with shells: V = ∫₀¹ 2πx(x − x²) dx = 2π(1/3 − 1/4) = **π/6**."
  ],
  exercises:[
    {q:"Rotate y = √x, 0 ≤ x ≤ 4, about the x-axis. Volume?",a:["π∫₀⁴ x dx = **8π**."]},
    {q:"Rotate y = x², 0 ≤ x ≤ 2, about the x-axis.",a:["π∫₀² x⁴ dx = **32π/5**."]},
    {q:"Rotate the region under y = 2x − x² (0 ≤ x ≤ 2) about the y-axis with shells.",a:["2π∫₀² x(2x − x²) dx = 2π(16/3 − 4) = **8π/3**."]},
    {q:"Find the volume of a cone of radius r and height h by rotating y = rx/h.",a:["π∫₀^{h} r²x²/h² dx = **πr²h/3**."]}
  ],
  real:"3D printers and CAD software compute the volume (and so the material and cost) of turned parts — bottles, vases, shafts — with exactly these integrals.",
  visual:[{fn:{f:["x","x^2"],x:[-0.2,1.3],y:[-0.2,1.3],shade:[{a:0,b:1,i:0,j:1}],cap:"Rotating this region about the x-axis gives a washer at each x: outer radius x, inner radius x²."}}]
},

{ id:"G3", part:"Applications of integration", title:"Arc length, average value and the Mean Value Theorem for integrals",
  nutshell:"**Arc length** of y = f(x), a ≤ x ≤ b: **L = ∫_a^b √(1 + [f′(x)]²) dx**. **Average value**: **f_avg = (1/(b − a)) ∫_a^b f(x) dx**. **MVT for integrals**: if f is continuous on [a, b], some c in [a, b] has **f(c) = f_avg**.",
  explain:[
    "Arc length comes from Pythagoras on tiny pieces: ds = √(dx² + dy²) = √(1 + (dy/dx)²) dx.",
    {table:{head:["Curve","f′","Length"],rows:[["y = x^{3/2}, 0 ≤ x ≤ 4","(3/2)x^{1/2}","∫₀⁴ √(1 + 9x/4) dx = (8/27)(10^{3/2} − 1) ≈ 9.073"],["y = cosh x, 0 ≤ x ≤ 1","sinh x","∫cosh x dx = sinh 1 ≈ 1.175"]]}},
    "Average value of sin x on [0, π]: (1/π)·2 = **2/π ≈ 0.637**. Average of x² on [0, 3]: (1/3)·9 = **3**, reached at c = √3 (MVT).",
    {note:"Most arc-length integrals have no simple formula; exams pick curves where √(1 + f′²) simplifies. If it does not, Simpson's rule is the way."}
  ],
  example:[
    "Length of y = (2/3)x^{3/2} from x = 0 to 3. f′ = x^{1/2}, 1 + f′² = 1 + x: L = ∫₀³ √(1 + x) dx = [(2/3)(1 + x)^{3/2}]₀³ = (2/3)(8 − 1) = **14/3**."
  ],
  exercises:[
    {q:"Find the average value of f(x) = 1 + x² on [−1, 2].",a:["(1/3)∫_{−1}^{2}(1 + x²) dx = (1/3)(3 + 3) = **2**."]},
    {q:"Find c from the MVT for integrals for f(x) = 1 + x² on [−1, 2].",a:["1 + c² = 2 → c = ±1; both lie in [−1, 2]: **c = 1 or c = −1**."]},
    {q:"Find the length of y = x^{3/2} from x = 0 to x = 4.",a:["**(8/27)(10√10 − 1) ≈ 9.073**."]},
    {q:"The temperature in a room is T(t) = 20 + 4 sin(πt/12) °C for 0 ≤ t ≤ 12 hours. Average temperature?",a:["(1/12)∫₀¹²(20 + 4 sin(πt/12)) dt = 20 + (1/12)(4·24/π) = **20 + 8/π ≈ 22.55 °C**."]}
  ],
  real:"GPS apps compute the length of a curved route with an arc-length sum; \"average speed\" and \"average CPU load\" on a dashboard are average values of a function over time.",
  visual:[{fn:{f:["x^2",{e:"3",dash:1,c:3}],x:[-0.3,3.3],y:[-0.5,9.5],shade:[{a:0,b:3}],pts:[[1.732,3,"c = √3"]],cap:"The average of x² on [0, 3] is 3: the rectangle of height 3 has the same area as the shaded region."}}]
},

{ id:"X1", part:"Exam prep", title:"Which technique? Decision charts and the formula sheet",
  nutshell:"The final is 90 minutes and only the final counts towards the grade, so speed in **choosing the method** matters as much as the algebra. This page gives decision charts for limits, series, derivatives and integrals, plus every formula from the course. Cover the right column and recall it before each practice exam.",
  explain:[
    {h:"Limits: which method?"},
    {table:{head:["You see","Do"],rows:[["plugging in works","done"],["0/0 with polynomials","factor and cancel"],["0/0 with roots","conjugate"],["0/0 with sin","sin u/u → 1, or L'Hospital"],["∞/∞ rational","divide by the highest power"],["0·∞, ∞ − ∞","rewrite as a fraction, then L'Hospital"],["1^{∞}, 0⁰, ∞⁰","take ln"],["bounded × (→ 0)","squeeze"]]}},
    {h:"Series: which test?"},
    {table:{head:["Term","Test"],rows:[["a_n ↛ 0","divergence test"],["arⁿ","geometric: a/(1 − r), |r| < 1"],["telescopes","partial fractions, partial sums"],["1/n^{p}, rational","p-series, (limit) comparison"],["n!, cⁿ","ratio test"],["( … )ⁿ","root test"],["(−1)ⁿ b_n","Leibniz; then absolute or conditional"],["Σc_n(x − a)ⁿ","ratio test for R, then the endpoints"]]}},
    {h:"Integrals: which technique?"},
    {table:{head:["Integrand","Technique"],rows:[["in the table","integrate directly"],["f(g(x))·g′(x)","substitution u = g(x)"],["polynomial × eˣ, sin, cos","by parts, u = polynomial"],["ln x, arctan x alone","by parts, dv = dx"],["sin², cos²","half-angle formulas"],["rational, factorable bottom","partial fractions"],["infinite limit or blow-up","improper: limit"],["no antiderivative","midpoint, trapezoidal, Simpson"]]}},
    {h:"Formulas"},
    {ul:["Tangent line y = f(a) + f′(a)(x − a); Newton x_{n+1} = x_n − f(x_n)/f′(x_n).","Taylor Tₙ(x) = Σ f⁽ᵏ⁾(a)(x − a)ᵏ/k!; Rₙ = f⁽ⁿ⁺¹⁾(ξ)(x − a)ⁿ⁺¹/(n + 1)!.","MVT f′(c) = (f(b) − f(a))/(b − a); f_avg = (1/(b − a))∫_a^b f.","Tₙ = (Δx/2)[f₀ + 2f₁ + … + 2fₙ₋₁ + fₙ]; Sₙ = (Δx/3)[f₀ + 4f₁ + 2f₂ + … + 4fₙ₋₁ + fₙ].","Area ∫(top − bottom); disk ∫πR²; washer ∫π(R² − r²); shell ∫2πrh; arc ∫√(1 + f′²)."]}
  ],
  example:[
    "Timing for 90 minutes: read the whole paper first (3 minutes), do the questions you can classify instantly, leave the longest proof (ε–δ, induction) for last, and keep 10 minutes to check signs and constants (+ C, limits of integration, endpoints of intervals)."
  ],
  exercises:[
    {q:"Name the method only (do not solve): (a) lim_{x→0} (1 − cos 3x)/x²; (b) Σ n³/3ⁿ; (c) ∫ x² ln x dx; (d) ∫ x/(x² + 9) dx; (e) lim_{x→∞} (1 + 2/x)ˣ.",a:["(a) L'Hospital twice or 1 − cos u ≈ u²/2 (answer 9/2). (b) ratio test (converges). (c) by parts, u = ln x. (d) substitution u = x² + 9. (e) take ln: 1^{∞} form (answer e²)."]},
    {q:"Name the method only: (a) Σ (−1)ⁿ/ln n; (b) ∫₁^∞ ln x/x² dx; (c) area between y = x² and y = x + 2; (d) the interval of convergence of Σ (x − 3)ⁿ/n.",a:["(a) Leibniz (converges conditionally). (b) improper, by parts (= 1). (c) intersections −1, 2, then ∫(x + 2 − x²) = 9/2. (d) ratio test R = 1, test x = 2 and x = 4: [2, 4)."]}
  ],
  real:"Spend the last days on full timed practice papers and the drills: retrieval under time pressure is what the exam measures."
}
);
