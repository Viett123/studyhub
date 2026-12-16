/* Algebra: number theory, groups and cryptography (lecture notes Number Theory, exercise sheets Number Theory and Group) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"T1", part:"Number theory", title:"Divisibility, the division algorithm and mod",
  nutshell:"**a | b** (a divides b) means b = a·k for some integer k. For any integer a and n > 0 there are unique q, r with **a = q·n + r and 0 ≤ r < n**; then **a mod n = r**, always between 0 and n − 1, even for negative a.",
  explain:[
    "**Congruence:** a ≡ b (mod n) means n | (a − b), i.e. a and b leave the same remainder.",
    "**Arithmetic rules:** you may reduce at every step: (a + b) mod n = ((a mod n) + (b mod n)) mod n, and the same for ·. This is how you compute huge powers by hand.",
    "**Negative numbers:** −11 mod 9: −11 = (−2)·9 + 7, so the answer is **7**, not −2. Add multiples of n until you land in 0 … n − 1.",
    "**Primes:** p > 1 is prime if its only positive divisors are 1 and p. Every integer > 1 is a product of primes in exactly one way (fundamental theorem of arithmetic). To test n, try primes up to √n.",
    "**Check digits:** ISBN-10 uses Σ i·xᵢ ≡ 0 (mod 11), with X standing for 10. A single wrong digit or a swap of two neighbours always breaks the sum."
  ],
  example:[
    "**2020 exam (t/f):** −2020 mod 7. 2020 = 288·7 + 4, so −2020 = −289·7 + 3 and **−2020 mod 7 = 3**. The claim \"= 4\" is **false**.",
    "**Sheet Q4:** 44 boxes of 113 cans into cases of 12: 113 ≡ 5 and 44 ≡ 8 (mod 12), so 44·113 ≡ 40 ≡ **4** cans left over."
  ],
  exercises:[
    {q:"Sheet Q2: find 14 mod 9, −1 mod 9, −11 mod 9, 21·38 mod 9 and 2²⁰¹⁶ mod 9.",a:["14 mod 9 = 5. −1 mod 9 = 8. −11 mod 9 = 7.","21·38 ≡ 3·2 = 6 (mod 9).","2⁶ = 64 ≡ 1 (mod 9) and 2016 = 6·336, so 2²⁰¹⁶ ≡ 1."]},
    {q:"Sheet Q3: find 7¹²¹ mod 13.",a:["By Fermat (topic T3), 7¹² ≡ 1 (mod 13). 121 = 12·10 + 1, so 7¹²¹ ≡ 7¹ = **7**."]},
    {q:"Sheet Q1(a): the last digit of 2403 + 791 + 688 + 4339.",a:["Last digit = sum mod 10: 3 + 1 + 8 + 9 = 21 ≡ **1**."]},
    {q:"Is 119 prime?",a:["Try primes up to √119 ≈ 10.9: 119 = 7·17, so **composite**."]}
  ],
  real:"Your bank card number, every ISBN and the VGU student ID check digit in the 2020 exam all use mod arithmetic to catch typing mistakes.",
  visual:[{digraph:{nodes:["0","1","2","3","4","5","6"],w:240,h:220,edges:[],mark:["3"],cap:"Mod 7 wraps around like a clock with 7 hours: −2020 lands on 3."}}]
},

{ id:"T2", part:"Number theory", title:"gcd, Euclid's algorithm and Bézout",
  nutshell:"**gcd(a, b)** is the largest number dividing both. **Euclid:** gcd(a, b) = gcd(b, a mod b), repeat until the remainder is 0. Running the steps **backwards** writes the gcd as **s·a + t·b** (extended Euclid / Bézout).",
  explain:[
    "From prime factorisations: take each prime to the **smaller** power for gcd and the **larger** power for lcm. Also gcd(a, b)·lcm(a, b) = a·b.",
    "a and b are **relatively prime** if gcd(a, b) = 1. A set is **pairwise** relatively prime if every pair is.",
    {h:"Euclid's algorithm"},
    {ol:["Divide the larger by the smaller: a = q·b + r.","Replace (a, b) by (b, r).","Stop when r = 0; the last non-zero remainder is the gcd."]},
    {h:"Extended Euclid (back-substitution)"},
    "Rewrite each line as r = a − q·b, start from the line giving the gcd, and substitute upwards until only the original two numbers remain."
  ],
  example:[
    "gcd(60, 7) and 7⁻¹ mod 60 (practice test):",
    {code:{text:"60 = 8·7 + 4\n 7 = 1·4 + 3\n 4 = 1·3 + 1     ← gcd = 1\n 3 = 3·1 + 0\n\n1 = 4 − 3\n  = 4 − (7 − 4)      = 2·4 − 7\n  = 2·(60 − 8·7) − 7 = 2·60 − 17·7",cap:"So −17·7 ≡ 1 (mod 60), and 7⁻¹ ≡ −17 ≡ 43 (mod 60)."}}
  ],
  exercises:[
    {q:"Sheet Q10: find gcd(108, 30), gcd(210, 126) and gcd(1000, 5040) with Euclid.",a:["108 = 3·30 + 18, 30 = 1·18 + 12, 18 = 1·12 + 6, 12 = 2·6: **6**.","210 = 1·126 + 84, 126 = 1·84 + 42, 84 = 2·42: **42**.","5040 = 5·1000 + 40, 1000 = 25·40: **40**."]},
    {q:"Sheet Q11: express gcd(21, 44) as a combination of 21 and 44.",a:["44 = 2·21 + 2, 21 = 10·2 + 1. So 1 = 21 − 10·2 = 21 − 10·(44 − 2·21) = **21·21 − 10·44**."]},
    {q:"Sheet Q9(b): gcd and lcm of 1000 and 625.",a:["1000 = 2³·5³, 625 = 5⁴. gcd = 5³ = **125**, lcm = 2³·5⁴ = **5000**."]},
    {q:"2022 exam (t/f): gcd(2023, 7) = 1?",a:["2023 = 7·289, so gcd = 7. **False**."]}
  ],
  real:"Euclid's algorithm is over 2000 years old and still runs inside every HTTPS connection, because RSA keys are made with it.",
  visual:[{chain:{steps:[["(108, 30)","108 = 3·30 + 18"],["(30, 18)","30 = 1·18 + 12"],["(18, 12)","18 = 1·12 + 6"],["(12, 6)","12 = 2·6 + 0"],["gcd = 6","last non-zero remainder"]],hi:[4],cap:"Each step replaces the pair by (smaller, remainder)."}}]
},

{ id:"T3", part:"Number theory", title:"Zₙ, inverses, Euler's φ and Fermat",
  nutshell:"In **Zₙ = {0, …, n − 1}**, a has a **multiplicative inverse** a⁻¹ (a·a⁻¹ ≡ 1) **exactly when gcd(a, n) = 1**; find it with extended Euclid. **Euler's φ(n)** counts those invertible elements, and **a^φ(n) ≡ 1 (mod n)** when gcd(a, n) = 1.",
  explain:[
    "**Zₙ×** (also written Zₙ*) = the invertible elements of Zₙ. Z₈× = {1, 3, 5, 7}; for a prime p, Zₚ× = {1, …, p − 1}.",
    {table:{head:["n","φ(n)"],rows:[["prime p","p − 1"],["pᵏ","pᵏ − pᵏ⁻¹"],["p·q (distinct primes)","(p − 1)(q − 1)"],["general","n·Π(1 − 1/p) over primes p | n"]]}},
    "φ is multiplicative: φ(ab) = φ(a)φ(b) when gcd(a, b) = 1.",
    "**Fermat's little theorem:** for prime p and p ∤ a, aᵖ⁻¹ ≡ 1 (mod p). **Euler's theorem** generalises it: a^φ(n) ≡ 1 (mod n).",
    "**Division in Zₙ:** b / a means b·a⁻¹. If gcd(a, n) > 1, there is no inverse."
  ],
  example:[
    "**Practice test:** φ(75) = φ(3)·φ(5²) = 2·(25 − 5) = **40**, so |Z₇₅×| = 40.",
    "**Practice test (t/f):** 11⁻¹ ≡ 13 (mod 16)? 11·13 = 143 = 8·16 + 15 ≢ 1. The real inverse is 3 (11·3 = 33 ≡ 1). **False**."
  ],
  exercises:[
    {q:"Sheet Q8: compute φ(4), φ(10), φ(13), and φ(1024) (practice test t/f claims 512).",a:["φ(4) = 2, φ(10) = 4, φ(13) = 12.","1024 = 2¹⁰: φ = 2¹⁰ − 2⁹ = **512**, so the claim is **true**."]},
    {q:"Sheet Q16: find 5⁻¹ in Z₁₁, 3⁻¹ in Z₁₀, and 2⁻¹ in Z₁₀.",a:["5·9 = 45 ≡ 1 (mod 11): **9**.","3·7 = 21 ≡ 1 (mod 10): **7**.","gcd(2, 10) = 2, so **no inverse** exists."]},
    {q:"Sheet Q18: what is 1 / 4 in Z₉?",a:["4⁻¹ mod 9: 4·7 = 28 ≡ 1, so 1/4 = **7**."]},
    {q:"Sheet Q17(b): solve 5·x = 8 in Z₁₁.",a:["x = 8·5⁻¹ = 8·9 = 72 ≡ **6** (mod 11). Check: 5·6 = 30 ≡ 8 ✓."]}
  ],
  real:"Fermat's little theorem is how computers quickly test whether a huge number is (probably) prime before using it in a key.",
  visual:[{groups:{whole:"Z₁₀",sets:[["invertible (Z₁₀×)","1, 3, 7, 9"],["not invertible","0, 2, 4, 5, 6, 8"]],cap:"φ(10) = 4: only the numbers coprime with 10 have inverses."}}]
},

{ id:"T4", part:"Number theory", title:"Classical ciphers: Caesar, multiplicative (Turing) and transposition",
  nutshell:"**Caesar:** shift every letter k places: c = (m + k) mod 26, and decrypt with m = (c − k) mod 26. **Turing's cipher v2 (multiplication mod n):** c = m·e mod n with **gcd(e, n) = 1**, and decrypt with m = c·e⁻¹ mod n. **Transposition:** permute the positions inside each block.",
  explain:[
    "Number the alphabet A = 0, B = 1, …, Z = 25. Encrypt letter by letter; spaces stay as they are.",
    "**Why gcd(e, n) = 1:** decryption needs e⁻¹ in Zₙ, which exists only then. The \"smallest valid non-trivial key\" is the smallest e > 1 with gcd(e, n) = 1.",
    "**Known-plaintext attack** on the multiplicative cipher: from one pair (m, c) with c ≡ m·e, the attacker solves e = c·m⁻¹ mod n.",
    "**Transposition with permutation σ:** in each block, the letter at position i moves to position σ(i). To decrypt, apply σ⁻¹."
  ],
  example:[
    "**2022 exam:** FRGH PRQNHB with a right shift of 3 for encryption. Shift each letter 3 back: **CODE MONKEY**.",
    "**Sheet Q22 (n = 30):** smallest valid key e = 7 (2, 3, 4, 5, 6 share a factor with 30). Encrypt 17: 17·7 = 119 ≡ **29**. Decrypt 19: 7⁻¹ ≡ 13 (7·13 = 91 ≡ 1), so 19·13 = 247 ≡ **7**."
  ],
  exercises:[
    {q:"2022 exam Q9: in Z₆₀ with c = x·k mod 60, find the smallest valid key k, its inverse, and decrypt y = 39.",a:["k must satisfy gcd(k, 60) = 1: the smallest k > 1 is **7**.","7⁻¹ mod 60 = **43** (7·43 = 301 = 5·60 + 1).","x = 39·43 mod 60 = 1677 mod 60 = **57**. Check: 57·7 = 399 ≡ 39 ✓."]},
    {q:"Sheet Q12: encrypt HERE IS A MESSAGE with a Caesar shift of 3.",a:["**KHUH LV D PHVVDJH**."]},
    {q:"2020 exam Q2(e): the ciphertext PHV CXII, \"each letter shifted 3 places to the right\".",a:["Decrypting the usual way (shift 3 back) gives MES ZUFF, which is not English.","Shifting the given letters 3 places **forward** gives **SKY FALL**, which is clearly the intended answer. On the exam, show which direction you used."]},
    {q:"2022 exam Q9(d) bonus: c = x·k with no modulus, k a large prime and x a large prime. The attacker has two ciphertexts c₁, c₂. What goes wrong?",a:["c₁ = x₁·k and c₂ = x₂·k share the factor k, so **gcd(c₁, c₂) = k** reveals the key immediately with Euclid's algorithm."]}
  ],
  real:"Caesar shifts are a toy, but the same mod-26 arithmetic powers ROT13 on forums, and multiplication ciphers are the stepping stone to RSA.",
  visual:[{code:{text:"C O D E   M O N K E Y\n↓+3 for encryption\nF R G H   P R Q N H B",cap:"Caesar with shift 3: decryption subtracts 3 (mod 26)."}}]
},

{ id:"T5", part:"Number theory", title:"RSA public-key cryptography",
  nutshell:"**Keys:** pick primes p, q; **n = p·q**, **φ(n) = (p − 1)(q − 1)**; choose **e** with **gcd(e, φ(n)) = 1**; compute **d = e⁻¹ mod φ(n)**. Public key (n, e), private key d. **Encrypt c = mᵉ mod n, decrypt m = cᵈ mod n.**",
  explain:[
    "Why it works: e·d ≡ 1 (mod φ(n)), so c^d = m^(ed) = m·(m^φ(n))ᵏ ≡ m (mod n) by Euler's theorem.",
    "Security: anyone knows n and e, but computing d needs φ(n), which needs the factors p and q. Factoring a 600-digit n is believed infeasible.",
    {note:"Exam trap (practice test t/f): e must satisfy gcd(e, **φ(n)**) = 1, not gcd(e, n) = 1. For n = 91, e = 7 is valid even though gcd(7, 91) = 7."},
    "**Fast exponentiation:** square repeatedly and reduce mod n at every step: x⁶⁰ = x³²·x¹⁶·x⁸·x⁴ needs only squarings and a few multiplications.",
    "**Dangerous messages:** if gcd(m, n) = p > 1, then gcd reveals p, so n is factored and d can be computed. For n with two 200-digit primes the chance of picking such m is about **1/10²⁰⁰**."
  ],
  example:[
    "**Sheet Q28 (n = 33):** p = 3, q = 11, φ = 20. The two smallest valid e are **3 and 7**.",
    "Encrypt x = 4 with e = 3: 4³ = 64 ≡ **31** (mod 33).",
    "Decrypt y = 31 with e = 7: d = 7⁻¹ mod 20 = 3 (7·3 = 21 ≡ 1), and 31³ mod 33 = **25**."
  ],
  exercises:[
    {q:"Practice test Q8(c, d): n = 77. Find the smallest valid e and the private exponent d.",a:["φ(77) = 6·10 = 60 = 2²·3·5. The smallest e > 1 coprime with 60 is **e = 7**.","Extended Euclid (topic T2) gives 7⁻¹ ≡ −17 ≡ **43** (mod 60). So d = 43."]},
    {q:"2020 exam Q10: n = 91 and e the \"non-trivial second smallest valid exponent\". Find φ(n), e, encrypt x = 87, and find d.",a:["91 = 7·13, φ = 6·12 = **72** = 2³·3².","Valid e: coprime with 72. Smallest 5, second smallest **e = 7**.","c = 87⁷ mod 91. Since 87 ≡ −4: (−4)² = 16, (−4)⁴ = 256 ≡ 74, (−4)⁶ = 16·74 = 1184 ≡ 1, so (−4)⁷ ≡ −4 ≡ **87**. (This x happens to be a fixed point.)","d = 7⁻¹ mod 72: 72 = 10·7 + 2, 7 = 3·2 + 1 → 1 = 7 − 3·(72 − 10·7) = 31·7 − 3·72, so **d = 31**."]},
    {q:"2020 exam Q10(e): what is the risk if the plaintext x is not coprime with n, and how would an attacker use it?",a:["Then gcd(x, n) is p or q. The attacker who sees x (or a ciphertext of a message sharing a factor) computes gcd with Euclid's algorithm, which is fast, obtains p, then q = n/p, φ(n) = (p − 1)(q − 1) and d = e⁻¹ mod φ(n)."]},
    {q:"2020 exam (t/f): \"e must satisfy gcd(e, φ(n)) = 1.\"",a:["**True.** It is needed for d = e⁻¹ mod φ(n) to exist."]}
  ],
  real:"Every padlock icon in your browser started with an RSA- or elliptic-curve-style key exchange; RSA keys today use n with about 617 decimal digits (2048 bits).",
  visual:[{blocks:{w:340,h:200,nodes:[{id:"b",label:"Bob: p, q\nn = pq, e, d",x:6,y:10,w:124,h:52},{id:"pub",label:"public key\n(n, e)",x:210,y:10,w:124,h:52},{id:"a",label:"Alice encrypts\nc = mᵉ mod n",x:210,y:136,w:124,h:52,hi:1},{id:"dec",label:"Bob decrypts\nm = cᵈ mod n",x:6,y:136,w:124,h:52}],wires:[["b","pub","publish"],["pub","a"],["a","dec","send c"]],cap:"Only Bob knows d, so only Bob can decrypt."}}]
},

{ id:"T6", part:"Number theory", title:"Groups: (Zₙ, +), (Zₙ×, ·), order and cyclic groups",
  nutshell:"A **group (G, ∗)** is a set with an operation that is **closed, associative**, has an **identity** e and an **inverse** for every element. **Zₙ** under + mod n and **Zₙ×** under · mod n are groups. The **order** of a is the smallest k > 0 with aᵏ = e; **⟨a⟩** is everything a generates; G is **cyclic** if some ⟨a⟩ = G.",
  explain:[
    "Basic facts (sheet Q1): the identity is unique, inverses are unique, a∗b = a∗c ⇒ b = c (cancellation), and (a∗b)⁻¹ = b⁻¹∗a⁻¹.",
    "**Subgroup:** a non-empty subset closed under ∗ and inverses. **Lagrange:** in a finite group, the order of a subgroup (and of every element) divides |G|.",
    "In (Zₙ, +) the identity is 0 and the inverse of a is n − a. In (Zₙ×, ·) the identity is 1 and |Zₙ×| = φ(n).",
    "Euler's theorem is Lagrange in disguise: the order of a divides φ(n), so a^φ(n) = 1."
  ],
  example:[
    "**Sheet Q2:** in (Z₁₅, +), ⟨3⟩ = {0, 3, 6, 9, 12}, so 3 has order **5**. ⟨10⟩ = {0, 10, 5}, so 10 has order **3**."
  ],
  exercises:[
    {q:"Sheet Q3: for (Z₁₂×, ·), find its order, the multiplication table and whether it is cyclic.",a:["Z₁₂× = {1, 5, 7, 11}, order **4** = φ(12).","5² = 25 ≡ 1, 7² = 49 ≡ 1, 11² = 121 ≡ 1: every element squares to 1.",{table:{cls:"mat",head:["·","1","5","7","11"],rows:[["1","1","5","7","11"],["5","5","1","11","7"],["7","7","11","1","5"],["11","11","7","5","1"]]}},"No element has order 4, so it is **not cyclic** (it is the Klein four-group)."]},
    {q:"Practice test Q8(a): list Z₈× and Z₁₁×.",a:["Z₈× = {1, 3, 5, 7}. Z₁₁× = {1, 2, …, 10}."]},
    {q:"Sheet Q11: |G| = 420, |K| = 42 and K ⊊ H ⊊ G. What can |H| be?",a:["By Lagrange, 42 | |H| and |H| | 420, with 42 < |H| < 420. Since 420 = 42·10, |H| = 42·m with m | 10 and 1 < m < 10: **|H| = 84 or 210**."]}
  ],
  real:"Groups are the language of modern cryptography: elliptic-curve crypto in WhatsApp and Signal works in a group of points on a curve.",
  visual:[{digraph:{nodes:["0","3","6","9","12"],w:230,h:210,edges:[["0","3"],["3","6"],["6","9"],["9","12"],["12","0"]],cap:"⟨3⟩ in Z₁₅: adding 3 cycles through 5 elements, so ord(3) = 5."}}]
}

);
